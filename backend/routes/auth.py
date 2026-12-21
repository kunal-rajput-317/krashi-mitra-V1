# ============================================================
# backend/routes/auth.py
# KrashiMitra — Auth + Profile Router
# ============================================================
# COMPATIBILITY FIX:
#   All `X | None` replaced with Optional[X] — works on
#   Python 3.8, 3.9, 3.10, 3.11, 3.12
#
# ENDPOINTS:
#   POST /signup
#   POST /login
#   POST /verify-otp
#   POST /resend-otp
#   POST /forgot-password
#   POST /reset-password
#   POST /auth/google
#   GET  /auth/status    (are signups open? closed unless SIGNUP_OPEN=true)
#
# Profile endpoints (GET/POST/PUT /profile) live in routes/profile.py.
# The unauthenticated legacy CRUD (POST /user, GET|PUT /user/{id}, GET /users)
# was removed — see the note at the bottom of this file.
# ============================================================

import logging
import os
import secrets
import httpx

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Request, Response, status
from pydantic import BaseModel, EmailStr
from sqlalchemy import func
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import Optional

from backend.database.db import (
    MandiAlert, Order, PushSubscription, User, UserProfile, get_db,
    is_read_only_error,
)
from backend.utils.auth_utils import (
    hash_password,
    verify_password,
    validate_password_strength,
    generate_otp,
    otp_expiry_time,
    is_otp_expired,
    send_otp_email,
    create_access_token,
    get_current_user,
)
from backend.routes.alerts import display_name
from backend.utils.security import check_daily_limit, client_ip, rate_limit

logger = logging.getLogger(__name__)

router = APIRouter()

# Per-IP caps. The OTP endpoints each send an email on success, so without a
# limit anyone can use /signup, /resend-otp or /forgot-password to mailbomb a
# third party through our Resend account (and burn its quota). The verify
# endpoints are capped per-IP as well as per-email so a spread-out brute force
# can't sidestep the per-email counter.
_LIMIT_SEND   = rate_limit("otp_send",   5,  15 * 60)   # 5 emails / 15 min / IP
_LIMIT_VERIFY = rate_limit("otp_verify", 20, 15 * 60)   # 20 tries / 15 min / IP
_LIMIT_LOGIN  = rate_limit("login",      20, 15 * 60)   # 20 logins / 15 min / IP

# The OAuth client id is public — every page ships it in api-config.js — so a
# default here is not a secret fallback. It has to have one: with the variable
# unset (it is in neither render.yaml nor .env) the audience check below was
# skipped, and an id_token Google minted for ANY other website was accepted as
# a login here. Matched against `aud` on every login, never optional.
GOOGLE_CLIENT_ID = (os.getenv("GOOGLE_CLIENT_ID", "").strip()
                    or "235912622385-faavoh67rvg0m126bj5af8ot3n2k0shd.apps.googleusercontent.com")


# ── New accounts are closed ──────────────────────────────────
# Owner's decision, 19 Nov 2026. Every account is personal data the DPDP Act
# makes us guard, and what people come for (mandi prices, maps, articles)
# needs no account. Existing accounts still log in: their owners keep what
# they paid for, and can still export or delete their data from /profile,
# which the privacy policy promises.
#
# Closed is the default, so an unset variable can never quietly reopen it.
# SIGNUP_OPEN=true in Render's settings reopens signups without a code change.
def signup_open() -> bool:
    return os.getenv("SIGNUP_OPEN", "").strip().lower() in ("1", "true", "yes")


def _signup_closed() -> dict:
    return {
        "success": False,
        "message": "नए खाते अभी बंद हैं। मंडी भाव, नक्शे और लेख बिना खाते के पूरे खुले हैं।",
        "data": {"signup_closed": True},
    }

# Auth handlers used to return `detail=f"Login failed: {e}"`, putting the raw
# exception — SQLAlchemy errors naming tables/columns, driver messages, file
# paths — in the HTTP response where an attacker reads it for free. Log the
# detail where we can see it; tell the caller nothing.
_GENERIC_500 = "कुछ गड़बड़ हो गई। कृपया थोड़ी देर बाद दोबारा कोशिश करें।"

# A database that refuses writes is not an application fault, and reporting it
# as one costs hours: signup and verify-otp both 500 with the message above
# while every read still succeeds, so the site looks healthy and the bug looks
# like ours. Separate it out — the caller gets an honest "try again shortly"
# and the log says exactly what happened.
_READ_ONLY_503 = "सेवा अभी कुछ देर के लिए उपलब्ध नहीं है। कृपया थोड़ी देर बाद दोबारा कोशिश करें।"


def _log_error(label: str, exc: Exception) -> None:
    logger.exception("[auth] %s failed: %s", label, exc)


def _fail(label: str, exc: Exception) -> HTTPException:
    """Map a handler exception to the response it deserves. Always raised, never returned bare."""
    if is_read_only_error(exc):
        # Not logger.exception: the traceback is noise here, the cause is known.
        logger.error(
            "[auth] %s blocked — DATABASE IS READ-ONLY (SQLSTATE 25006). "
            "Writes are being refused by the server; check the database plan/quota.",
            label,
        )
        return HTTPException(
            status_code = status.HTTP_503_SERVICE_UNAVAILABLE,
            detail      = _READ_ONLY_503,
            headers     = {"Retry-After": "120"},
        )
    _log_error(label, exc)
    return HTTPException(status_code=500, detail=_GENERIC_500)


# Wrong passwords are counted per email AND per network. Counted per email alone,
# five junk tries by a stranger locked the owner out of their own account. The
# second, higher limit covers one email attacked from many networks at once.
MAX_LOGIN_ATTEMPTS = 5
MAX_LOGIN_ATTEMPTS_ALL_IPS = 50
LOGIN_WINDOW_MINUTES = 15
_login_attempts = {}

# Wrong-OTP tries allowed per email before the OTP is burned. A 6-digit code is
# only 1,000,000 possibilities — with no cap, an attacker could call
# /forgot-password for any known email and brute-force the reset code inside
# its 10-minute window. Five tries makes that a 1-in-200,000 shot per code.
MAX_OTP_ATTEMPTS = 5
_otp_attempts = {}

# Successful password changes allowed per account per IST day. /reset-password
# is the only path that rewrites a password, and every hit of it costs an OTP
# email; capping the changes themselves stops an account being churned through
# passwords all day (by its owner or by someone holding the mailbox) and keeps
# the login history readable. Keyed by email, not IP — the account is what is
# being protected, and the counter must follow it across networks.
MAX_PASSWORD_CHANGES_PER_DAY = 5

# Both dicts are keyed by caller-supplied email, so bound them: an attacker
# posting a million unique addresses would otherwise grow them until the Render
# instance OOMs. At the cap we drop the oldest half rather than clear outright,
# so a flood can't wipe an in-progress lockout on a real account.
_MAX_TRACKED_EMAILS = 10_000


def _login_key(email: str) -> str:
    return (email or "").strip().lower()


def _bound(store: dict) -> None:
    if len(store) > _MAX_TRACKED_EMAILS:
        for key in list(store)[: len(store) // 2]:
            store.pop(key, None)


def _otp_attempts_exceeded(email: str) -> bool:
    """Count a wrong-OTP try. True once this email is over the cap."""
    key = _login_key(email)
    _bound(_otp_attempts)
    count = _otp_attempts.get(key, 0) + 1
    _otp_attempts[key] = count
    return count >= MAX_OTP_ATTEMPTS


def _clear_otp_attempts(email: str) -> None:
    _otp_attempts.pop(_login_key(email), None)


def _burn_otp(db: Session, user: Optional[User], email: str) -> dict:
    """Too many wrong guesses — invalidate the code so the window closes."""
    if user:
        user.otp        = None
        user.otp_expiry = None
        db.commit()
    _clear_otp_attempts(email)
    return {
        "success": False,
        "message": "बहुत बार गलत OTP डाला गया। नया OTP मांगें।",
        "data": {"otp_invalidated": True},
    }


def _norm_email(email: str) -> str:
    """Canonical form for storing/comparing emails: trimmed + lowercased."""
    return (email or "").strip().lower()


def _ensure_profile(db: Session, user: User):
    """Every verified account gets a user_profiles row (created lazily here,
    prefilled from signup data). Farm fields stay NULL until the farmer fills
    them — this just guarantees the users ↔ user_profiles 1:1 for verified
    accounts. Caller commits."""
    # Flush the caller's pending `is_verified = TRUE` write FIRST — this is not
    # optional. SessionLocal is built with autoflush=False, so the SELECT below
    # does NOT trigger a flush of its own: it ran while the users UPDATE was
    # still sitting in the session, i.e. before the DB trigger
    # trg_ensure_user_profile had a chance to create the row. The check came back
    # empty, this function inserted profile #2, and the account ended up with two
    # (user 1 → rows 3 and 4). Flushing emits the UPDATE, lets the trigger run,
    # and makes its row visible here — so this stays the no-op it was meant to be.
    db.flush()
    # The flush is what creates the row: trg_ensure_user_profile fires on
    # is_verified going true and inserts it. This function no longer inserts
    # anything itself, and must not — that trigger is also the ALLOCATOR of the
    # account number (users.user_id), and user_profiles.user_id is a foreign key
    # to it. An INSERT from here would have to invent a number the DB has not
    # issued, and would collide the moment two accounts verified at once.
    #
    # Refresh so the number the trigger just assigned is visible on the ORM
    # object; callers read user.user_id straight after this.
    db.refresh(user)
    if user.user_id is not None:
        return

    # Fallback for SQLite, which has none of those triggers — the test suite
    # runs on it, and without this no test account would ever get a profile.
    # max+1 is safe here in a way it would NOT be on Postgres: SQLite takes a
    # write lock for the whole transaction, so there is no concurrent verify to
    # race against.
    if db.bind is not None and db.bind.dialect.name == "postgresql":
        logger.warning(
            "no account number for users.id=%s after verify — "
            "trg_ensure_user_profile did not fire", user.id,
        )
        return

    n = (db.query(func.max(UserProfile.id)).scalar() or 0) + 1
    user.user_id = n
    db.flush()
    db.add(UserProfile(
        id       = n,
        user_id  = n,
        name     = user.name,
        language = user.preferred_language or "hindi",
    ))
    db.flush()


def _find_user_by_email(db: Session, email: str) -> Optional[User]:
    """Case-insensitive email lookup.

    Emails were historically stored with whatever casing the user typed, so
    `User.email == body.email` missed `VPS@Gmail.com` vs `vps@gmail.com` —
    login failed and re-signup created a duplicate account. Match
    case-insensitively and, if legacy duplicates exist for the same address,
    prefer the verified (real) account over an unverified husk.
    """
    return (
        db.query(User)
        .filter(func.lower(User.email) == _norm_email(email))
        .order_by(User.is_verified.desc(), User.id.asc())
        .first()
    )


def _login_buckets(email: str, ip: str) -> list:
    """[(store key, limit)] that one login try counts against."""
    key = _login_key(email)
    return [((key, ip), MAX_LOGIN_ATTEMPTS), ((key, "*"), MAX_LOGIN_ATTEMPTS_ALL_IPS)]


def _attempt_state(key: tuple) -> dict:
    now = datetime.utcnow()
    _bound(_login_attempts)
    state = _login_attempts.get(key)
    if not state or state["reset_at"] <= now:
        state = {"count": 0, "reset_at": now + timedelta(minutes=LOGIN_WINDOW_MINUTES)}
        _login_attempts[key] = state
    return state


def _seconds_left(state: dict) -> int:
    return max(1, int((state["reset_at"] - datetime.utcnow()).total_seconds()))


def _blocked_login_response(email: str, ip: str) -> Optional[dict]:
    full = [state for key, limit in _login_buckets(email, ip)
            if (state := _attempt_state(key))["count"] >= limit]
    if not full:
        return None
    retry_after = max(_seconds_left(state) for state in full)
    return {
        "success": False,
        "message": f"Too many wrong attempts. Please try again after {retry_after // 60 + 1} minutes or reset password.",
        "data": {
            "locked": True,
            "forgot_available": True,
            "retry_after_seconds": retry_after,
        },
    }


def _record_failed_login(email: str, ip: str) -> dict:
    states = []
    for key, limit in _login_buckets(email, ip):
        state = _attempt_state(key)
        state["count"] += 1
        states.append((max(0, limit - state["count"]), state))
    remaining, state = min(states, key=lambda s: s[0])
    return {
        "attempts_remaining": remaining,
        "forgot_available": True,
        "locked": remaining == 0,
        "retry_after_seconds": _seconds_left(state),
    }


def _clear_failed_login(email: str):
    """The owner just proved who they are, so every counter on the email goes."""
    email = _login_key(email)
    for key in [k for k in list(_login_attempts) if k[0] == email]:
        _login_attempts.pop(key, None)


# ── One answer for "no such account" and "wrong details" ─────
# Any difference between the two, in words or in time taken, lets a stranger
# test which emails have an account here.
_LOGIN_WRONG = ("Email या password गलत है। 'Password भूल गए?' से नया password बनाएं, "
                "या Google से login करें।")
_OTP_WRONG = "OTP गलत है या expire हो गया है। दोबारा check करें या नया OTP मंगाएँ।"
_OTP_SENT  = "अगर यह email registered है तो OTP भेज दिया गया है।"

# Checked when there is no real hash, so a missing account costs the same
# bcrypt time as a wrong password.
_DUMMY_HASH = hash_password(secrets.token_urlsafe(24))


def _password_ok(user: Optional[User], password: str) -> bool:
    stored = (user.hashed_password or "") if user else ""
    real = stored.startswith("$2")
    return verify_password(password, stored if real else _DUMMY_HASH) and real


def _reject_reset_otp(db: Session, user: Optional[User], email: str) -> dict:
    """A reset try that did not match. Counted for unknown emails too, so the
    "too many tries" answer does not give a real account away."""
    if not _otp_attempts_exceeded(email):
        return {"success": False, "message": _OTP_WRONG, "data": {}}
    return _burn_otp(db, user, email)


def _send_reset_otp(email: str, otp: str) -> None:
    if not send_otp_email(email, otp, purpose="reset"):
        logger.error("[auth] password-reset OTP email could not be sent")


# ── Request Models ───────────────────────────────────────────

class SignupRequest(BaseModel):
    name:     str
    email:    EmailStr
    password: str
    confirm_password: Optional[str] = None

class LoginRequest(BaseModel):
    # Plain str, not EmailStr, on purpose: a strict EmailStr rejects addresses the
    # client-side regex lets through (e.g. "a..b@gmail.com") with a 422, and the
    # login form then shows a misleading "check your password". Login only needs to
    # look the email up — a bad/unknown address falls through to the normal
    # "email or password wrong" message. Signup/forgot keep EmailStr (OTP delivery).
    email:    str
    password: str

class VerifyOtpRequest(BaseModel):
    email:    EmailStr
    otp:      str
    # The password typed on the signup form, sent again with the OTP so the
    # account is verified only with the password its inbox owner chose.
    # Optional so an old page gets a "refresh" message instead of a 422.
    password: Optional[str] = None

class ResendOtpRequest(BaseModel):
    email: EmailStr

class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    email:        EmailStr
    otp:          str
    new_password: str
    confirm_password: Optional[str] = None

class GoogleAuthRequest(BaseModel):
    id_token: str

class ProfileUpdateRequest(BaseModel):
    """Matches exactly what frontend saveProfile() sends."""
    full_name:          Optional[str] = None
    phone_number:       Optional[str] = None
    state:              Optional[str] = None
    village:            Optional[str] = None
    district:           Optional[str] = None
    crops_grown:        Optional[str] = None
    preferred_language: Optional[str] = None


# (Profile-building helpers were removed along with the duplicate /profile
#  handlers — the canonical profile logic lives in routes/profile.py.)


# ── AUTH ENDPOINTS ───────────────────────────────────────────

@router.get("/auth/status")
def auth_status(response: Response):
    """What the login page needs before it draws: can a new account be made?"""
    response.headers["Cache-Control"] = "no-store"
    return {"success": True, "message": "", "data": {"signup_open": signup_open()}}


@router.post("/signup", dependencies=[Depends(_LIMIT_SEND)])
def signup(body: SignupRequest, db: Session = Depends(get_db)):
    if not signup_open():
        return _signup_closed()
    try:
        if body.confirm_password is not None and body.password != body.confirm_password:
            return {"success": False, "message": "Password और Confirm Password match नहीं कर रहे।", "data": {}}

        # Validate password strength first
        err = validate_password_strength(body.password)
        if err:
            return {"success": False, "message": err, "data": {}}

        existing = _find_user_by_email(db, body.email)
        if existing:
            if existing.is_verified:
                return {"success": False, "message": "यह email पहले से registered है।", "data": {}}
            # Unverified means nobody has proved they own this inbox yet — the
            # row may be someone else's squat on the address. Keeping its
            # password let them sign up first with a victim's email and log in
            # once the victim verified. The newest signup's password and name
            # win; the OTP that proves the inbox is issued with them.
            existing.hashed_password = hash_password(body.password)
            existing.name            = body.name
            otp                 = generate_otp()
            existing.otp        = otp
            existing.otp_expiry = otp_expiry_time()
            db.commit()
            _clear_otp_attempts(body.email)   # fresh code → fresh 5 tries
            email_sent = send_otp_email(body.email, otp, purpose="verification")
            return {
                "success": True,
                "message": "OTP दोबारा भेजा गया। कृपया email verify करें।",
                "data":    {"email_sent": email_sent}
            }

        otp      = generate_otp()
        new_user = User(
            name               = body.name,
            email              = _norm_email(body.email),
            hashed_password    = hash_password(body.password),
            is_verified        = False,
            otp                = otp,
            otp_expiry         = otp_expiry_time(),
            preferred_language = "hindi",
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        # Email failure must NEVER cause 500 — user is already saved
        try:
            email_sent = send_otp_email(body.email, otp, purpose="verification")
        except Exception:
            email_sent = False

        if not email_sent:
            # Dev mode: OTP is printed to terminal — check uvicorn console
            return {
                "success": True,
                "message": "Account बना दिया गया। OTP terminal में print हुआ है (SMTP not configured)।",
                "data":    {"email_sent": False}
            }
        return {"success": True, "message": "OTP sent", "data": {}}

    except Exception as e:
        raise _fail("Signup", e)


@router.post("/login", dependencies=[Depends(_LIMIT_LOGIN)])
def login(body: LoginRequest, request: Request, db: Session = Depends(get_db)):
    try:
        ip = client_ip(request)
        blocked = _blocked_login_response(body.email, ip)
        if blocked:
            return blocked

        # Unknown email, wrong password and Google-only account all get the same
        # answer; it names both ways back in, so nobody real is left stuck.
        user = _find_user_by_email(db, body.email)
        if not _password_ok(user, body.password):
            data = _record_failed_login(body.email, ip)
            return {"success": False, "message": _LOGIN_WRONG, "data": data}
        # Only someone who knows the password learns that it is unverified.
        if not user.is_verified:
            return {"success": False, "message": "कृपया पहले अपना email verify करें।", "data": {}}

        _clear_failed_login(body.email)
        token = create_access_token(user_id=user.id, email=user.email,
                                    hashed_password=user.hashed_password)
        return {"success": True, "message": "Login successful", "data": {"token": token}}

    except Exception as e:
        raise _fail("Login", e)


@router.post("/verify-otp", dependencies=[Depends(_LIMIT_VERIFY)])
def verify_otp(body: VerifyOtpRequest, db: Session = Depends(get_db)):
    # Verifying is what turns a signup row into a usable account, so a signup
    # started just before the lock must not finish after it.
    if not signup_open():
        return _signup_closed()
    try:
        user = _find_user_by_email(db, body.email)
        if not user:
            return {"success": False, "message": "Email registered नहीं है।", "data": {}}
        if user.is_verified:
            return {"success": True, "message": "Email पहले से verified है। Login करें।", "data": {}}
        if not user.otp or not user.otp_expiry:
            return {"success": False, "message": "OTP नहीं मिला। Signup दोबारा करें।", "data": {}}
        if is_otp_expired(user.otp_expiry):
            return {"success": False, "message": "OTP expire हो गया। Signup दोबारा करें।", "data": {}}
        if not secrets.compare_digest(user.otp, body.otp.strip()):
            if _otp_attempts_exceeded(body.email):
                return _burn_otp(db, user, body.email)
            return {"success": False, "message": "OTP गलत है। दोबारा check करें।", "data": {}}

        # The OTP proves the inbox; this proves the password on the row is the
        # one the inbox owner typed. Without it a squatter could sign up again
        # inside the owner's OTP window, swap their own password in, and have
        # the owner's OTP verify the account with it.
        if not body.password:
            return {"success": False,
                    "message": "पेज पुराना है। कृपया पेज refresh करके दोबारा signup करें।",
                    "data": {}}
        if not ((user.hashed_password or "").startswith("$2")
                and verify_password(body.password, user.hashed_password)):
            return {"success": False,
                    "message": "इसी email से किसी और ने भी signup किया है। "
                               "सुरक्षा के लिए दोबारा signup करें और नया OTP डालें।",
                    "data": {}}

        user.is_verified = True
        user.otp         = None
        user.otp_expiry  = None
        _clear_otp_attempts(body.email)
        _ensure_profile(db, user)   # verified user → profile row exists
        db.commit()
        return {"success": True, "message": "Email verify हो गया। अब login करें।", "data": {}}

    except Exception as e:
        raise _fail("OTP verification", e)


@router.post("/resend-otp", dependencies=[Depends(_LIMIT_SEND)])
def resend_otp(body: ResendOtpRequest, db: Session = Depends(get_db)):
    if not signup_open():
        return _signup_closed()
    try:
        user = _find_user_by_email(db, body.email)
        if not user:
            return {"success": True, "message": "अगर यह email registered है तो OTP भेज दिया गया है।", "data": {}}
        if user.is_verified:
            return {"success": False, "message": "यह email पहले से verified है। Login करें।", "data": {}}

        otp             = generate_otp()
        user.otp        = otp
        user.otp_expiry = otp_expiry_time()
        db.commit()
        _clear_otp_attempts(body.email)   # fresh code → fresh 5 tries

        email_sent = send_otp_email(body.email, otp, purpose="verification")
        if not email_sent:
            return {"success": False, "message": "OTP email नहीं पहुंची। थोड़ी देर बाद दोबारा try करें।", "data": {}}
        return {"success": True, "message": "अगर यह email registered है तो OTP भेज दिया गया है।", "data": {}}

    except Exception as e:
        raise _fail("Resend OTP", e)


@router.post("/forgot-password", dependencies=[Depends(_LIMIT_SEND)])
def forgot_password(body: ForgotPasswordRequest, background: BackgroundTasks,
                    db: Session = Depends(get_db)):
    try:
        user = _find_user_by_email(db, body.email)
        if user and user.is_verified:
            otp             = generate_otp()
            user.otp        = otp
            user.otp_expiry = otp_expiry_time()
            db.commit()
            _clear_otp_attempts(body.email)   # fresh code → fresh 5 tries
            # After the reply: waiting for the mail server would make a real
            # account answer a second slower than an unknown one.
            background.add_task(_send_reset_otp, body.email, otp)
        return {"success": True, "message": _OTP_SENT, "data": {}}

    except Exception as e:
        raise _fail("Forgot password", e)


@router.post("/reset-password", dependencies=[Depends(_LIMIT_VERIFY)])
def reset_password(body: ResetPasswordRequest, db: Session = Depends(get_db)):
    try:
        if body.confirm_password is not None and body.new_password != body.confirm_password:
            return {"success": False, "message": "New password और Confirm Password match नहीं कर रहे।", "data": {}}

        user = _find_user_by_email(db, body.email)
        if (not user or not user.otp or is_otp_expired(user.otp_expiry)
                or not secrets.compare_digest(user.otp.encode(), body.otp.strip().encode())):
            return _reject_reset_otp(db, user, body.email)

        err = validate_password_strength(body.new_password)
        if err:
            return {"success": False, "message": err, "data": {}}

        # Counted only once the change is otherwise certain to go through, so a
        # wrong OTP or a weak password never eats one of the day's five.
        if check_daily_limit(
            f"pwchange:{_login_key(body.email)}", MAX_PASSWORD_CHANGES_PER_DAY
        ) is not None:
            return {
                "success": False,
                "message": (
                    f"एक दिन में सिर्फ़ {MAX_PASSWORD_CHANGES_PER_DAY} बार password बदला जा सकता है। "
                    "कृपया कल दोबारा कोशिश करें।"
                ),
                "data": {},
            }

        user.hashed_password = hash_password(body.new_password)
        user.otp             = None
        user.otp_expiry      = None
        db.commit()
        _clear_otp_attempts(body.email)
        _clear_failed_login(body.email)
        return {"success": True, "message": "Password reset हो गया। अब login करें।", "data": {}}

    except Exception as e:
        raise _fail("Reset password", e)


# ── GOOGLE OAUTH ─────────────────────────────────────────────

@router.post("/auth/google")
def google_login(body: GoogleAuthRequest, db: Session = Depends(get_db)):
    """Verify a Google id_token, then find-or-create user and return a JWT."""
    try:
        resp = httpx.get(
            "https://oauth2.googleapis.com/tokeninfo",
            params={"id_token": body.id_token},
            timeout=10,
        )
        if resp.status_code != 200:
            return {"success": False, "message": "Google login verify नहीं हो पाया। दोबारा try करें।", "data": {}}

        info = resp.json()

        # Ensure token was issued for our application
        if info.get("aud") != GOOGLE_CLIENT_ID:
            return {"success": False, "message": "Google token mismatch। सही account से try करें।", "data": {}}

        email     = (info.get("email") or "").strip().lower()
        google_id = (info.get("sub")   or "").strip()

        if not email:
            return {"success": False, "message": "Google account से email नहीं मिली।", "data": {}}
        # tokeninfo sends every value as a STRING, so an unverified address
        # arrives as "false" — which is truthy. `not info.get(...)` let it
        # through, and the email lookup below then logged it into whichever
        # account already owned that address.
        if str(info.get("email_verified", "")).lower() != "true":
            return {"success": False, "message": "Google email verified नहीं है।", "data": {}}

        name = info.get("name") or email.split("@")[0]

        # Look up by google_id first (handles email-change edge case), fallback to email
        user = None
        if google_id:
            user = db.query(User).filter(User.google_id == google_id).first()
        if not user:
            user = _find_user_by_email(db, email)

        # Signups closed: Google may still sign in an account that already
        # exists, but must not make a new one, or finish verifying a
        # half-made one, which comes to the same thing.
        if not signup_open() and (user is None or not user.is_verified):
            return _signup_closed()

        if not user:
            user = User(
                name               = name,
                email              = email,
                hashed_password    = "GOOGLE_OAUTH",  # sentinel — bcrypt never matches this
                is_verified        = True,
                auth_provider      = "google",
                google_id          = google_id,
                preferred_language = "hindi",
            )
            db.add(user)
            db.commit()
            db.refresh(user)
            _ensure_profile(db, user)   # Google users are verified from the start
            db.commit()
        else:
            # Patch any missing fields on returning Google user
            if not user.google_id and google_id:
                user.google_id = google_id
            if not user.is_verified:
                user.is_verified = True
                # Google has just proved the inbox; the password on this row
                # was never proved by anyone and may be a squatter's. Drop it —
                # the owner can set one later through "Password भूल गए?".
                user.hashed_password = "GOOGLE_OAUTH"
            # `or ""` guards legacy rows whose hashed_password is NULL — the old
            # Neon migration added the column as a nullable VARCHAR, so pre-existing
            # accounts can have None here, and None.startswith() would 500.
            if user.auth_provider != "google" and not (user.hashed_password or "").startswith("$2"):
                user.auth_provider = "google"
            _ensure_profile(db, user)   # verified user → profile row exists
            db.commit()

        _clear_failed_login(email)
        token = create_access_token(user_id=user.id, email=user.email,
                                    hashed_password=user.hashed_password)
        return {"success": True, "message": "Google login successful", "data": {"token": token}}

    except httpx.TimeoutException:
        return {"success": False, "message": "Google server से response नहीं मिला। दोबारा try करें।", "data": {}}
    except Exception as e:
        raise _fail("Google login", e)


# ── POST /auth/claim-guest ───────────────────────────────────

class ClaimGuestRequest(BaseModel):
    endpoint:   Optional[str] = None   # this browser's Web Push endpoint
    session_id: Optional[str] = None   # this browser's guest order id


@router.post("/auth/claim-guest")
def claim_guest(
    body:         ClaimGuestRequest,
    db:           Session = Depends(get_db),
    current_user: dict    = Depends(get_current_user),
):
    """Adopt the work this browser did before it had an account.

    Orders and 🔔 alerts both require a login now, but plenty of farmers already
    pre-booked or turned a bell on as a guest. Those rows are reachable only via
    a localStorage session_id or a push endpoint — one cache-clear from being
    orphaned forever. Called right after a successful login, this walks them
    over to the account so history and alerts survive.

    Only rows that belong to nobody (user_id IS NULL) are claimed, so this can
    never take an order or an alert away from another user."""
    uid = current_user["user_id"]
    claimed = {"orders": 0, "alerts": 0, "devices": 0}

    session_id = (body.session_id or "").strip()
    if session_id:
        user = db.query(User).filter(User.id == uid).first()
        claimed["orders"] = (
            db.query(Order)
              .filter(Order.session_id == session_id, Order.user_id.is_(None))
              .update({"user_id":    uid,
                       "is_guest":   False,
                       "session_id": None,
                       "user_email": user.email if user else None,
                       "user_name":  user.name  if user else None},
                      synchronize_session=False)
        )

    endpoint = (body.endpoint or "").strip()
    if endpoint:
        sub = (db.query(PushSubscription)
                 .filter(PushSubscription.endpoint == endpoint)
                 .first())
        if sub and sub.user_id is None:
            sub.user_id    = uid
            sub.updated_at = datetime.utcnow()
            claimed["devices"] = 1
        if sub:
            # Targets the account already watches from another phone. Claiming
            # blindly would leave two active rows for one crop+mandi and push
            # the same price twice, so a duplicate is retired instead of moved.
            owned = {
                (a.commodity, a.state, a.district)
                for a in db.query(MandiAlert).filter(MandiAlert.user_id == uid,
                                                     MandiAlert.active.is_(True))
            }
            now  = datetime.utcnow()
            name = display_name(db, uid)
            for alert in db.query(MandiAlert).filter(
                    MandiAlert.subscription_id == sub.id,
                    MandiAlert.user_id.is_(None)):
                target = (alert.commodity, alert.state, alert.district)
                if target in owned:
                    alert.active = False
                else:
                    alert.user_id   = uid
                    alert.user_name = name
                    owned.add(target)
                    claimed["alerts"] += 1
                alert.updated_at = now

    db.commit()
    return {"success": True, "message": "", "data": claimed}


# ── /profile and /me ─────────────────────────────────────────
# Intentionally NOT defined in this router. The dedicated full-field
# profile router (backend/routes/profile.py, prefix="/profile") owns
# GET/POST/PUT /profile, so every farmer-profile field is persisted and
# returned. Earlier this file registered its own /profile handlers that —
# because auth_router is included before profile_router — shadowed the real
# ones and silently dropped most fields on save. They were removed to fix
# that. Do not re-add /profile here.


# ── LEGACY PROFILE CRUD — REMOVED ────────────────────────────
# POST /user, GET /user/{id}, PUT /user/{id} and GET /users used to live here.
# All four were unauthenticated: GET /users dumped every farmer's name,
# district and crop to anonymous callers, and PUT /user/{id} let anyone rewrite
# anyone else's profile by guessing an integer. Nothing in frontend/ or admin/
# called them — they were dead code with a live IDOR. The authenticated
# equivalents live in routes/profile.py (prefix="/profile"), which reads the
# user from the JWT. Do not re-add these.

logger.info("✅ auth.py loaded successfully")
