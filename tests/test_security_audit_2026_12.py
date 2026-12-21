"""Regressions for the 22 Dec 2026 security audit.

Each test pins one hole that was open on that date. If one fails, the hole is
back: fix the change, never this file.
"""
import re
from datetime import datetime, timedelta

import pytest

from backend.routes import auth, news_curate
from backend.utils import security

PASSWORD = "realPass99"
XSS = "<img src=x onerror=alert(1)>"


@pytest.fixture(autouse=True)
def fresh_counters():
    """The limit stores are process-global; never inherit another test's count."""
    def clear():
        security._hits.clear()
        security._daily.clear()
        auth._login_attempts.clear()
        auth._otp_attempts.clear()
    clear()
    yield
    clear()


@pytest.fixture()
def member(db_session):
    """make(email, **user columns) -> (users.id, bearer headers)."""
    from sqlalchemy import func

    from backend.database.db import (BazarComment, BazarFollow, BazarPost,
                                     NewsComment, NewsLike, User, UserProfile)
    from backend.utils.auth_utils import create_access_token, hash_password
    made = []

    def make(email, **kw):
        n = (db_session.query(func.max(UserProfile.id)).scalar() or 0) + 1
        columns = {"hashed_password": hash_password(PASSWORD), "is_verified": True, **kw}
        user = User(name="Asli Naam", email=email, user_id=n, **columns)
        db_session.add(user)
        db_session.commit()
        db_session.add(UserProfile(id=n, user_id=n, name="Asli Naam", village="Rampur",
                                   district="Hardoi", crops_grown="गेहूं",
                                   phone_number="9876543210"))
        db_session.commit()
        made.append((user.id, n))
        token = create_access_token(user.id, email, hashed_password=user.hashed_password)
        return user.id, {"Authorization": f"Bearer {token}"}

    yield make
    db_session.rollback()
    for uid, n in made:
        db_session.query(BazarFollow).filter(
            (BazarFollow.follower_id == uid) | (BazarFollow.following_id == uid)).delete()
        db_session.query(BazarComment).filter(BazarComment.users_id == uid).delete()
        db_session.query(BazarPost).filter(BazarPost.users_id == uid).delete()
        db_session.query(NewsComment).filter(NewsComment.users_id == uid).delete()
        db_session.query(NewsLike).filter(NewsLike.user_identifier == f"user-{uid}").delete()
        db_session.query(UserProfile).filter(UserProfile.id == n).delete()
        db_session.query(User).filter(User.id == uid).delete()
    db_session.commit()


def _post(db_session, uid, **kw):
    from backend.database.db import BazarPost
    post = BazarPost(users_id=uid, post_type="sell", crop="गेहूं", text="गेहूं बेचना है", **kw)
    db_session.add(post)
    db_session.commit()
    return post.id


# ── News comments ────────────────────────────────────────────

def test_news_hub_escapes_everything_a_stranger_typed(client):
    """A comment was put into innerHTML raw, so it ran as code in the browser
    of the next farmer who opened the drawer, with his login token in reach."""
    page = client.get("/krashi_news").text
    assert "function escHtml(" in page
    assert "${escHtml(c.author_name)}" in page
    assert "${escHtml(c.comment_text)}" in page
    assert not re.search(r"\$\{\s*(c\.\w+|b)\s*\}", page), "a raw value reaches innerHTML"


def test_a_news_headline_cannot_close_the_script_block(client, monkeypatch):
    from backend.routes import news_page
    story = {"id": "x1", "title": "Ram</script><script>alert(1)</script>",
             "excerpt": "x", "category": "crop", "bullets": ["</script>"]}
    monkeypatch.setattr(news_page, "get_published_posts", lambda: [story])
    page = client.get("/krashi_news").text
    assert "<script>alert(1)</script>" not in page


def test_comment_is_signed_with_the_accounts_own_name(client, member):
    """The name came from the request, so anyone could sign as KrashiMitra."""
    _, headers = member("news-name@example.com")
    r = client.post("/api/news/audit-n1/comment", headers=headers, json={
        "author_name": "KrashiMitra Official", "comment_text": XSS})
    assert r.status_code == 200, r.text
    assert r.json()["comment"]["author_name"] == "Asli Naam"
    shown = client.get("/api/news/audit-n1/social").json()["comments"]
    assert [c["author_name"] for c in shown] == ["Asli Naam"]


def test_comment_never_publishes_part_of_the_email(client, member, db_session):
    from backend.database.db import User, UserProfile
    uid, headers = member("secret.address@example.com")
    user = db_session.query(User).filter(User.id == uid).first()
    user.name = ""
    db_session.query(UserProfile).filter(UserProfile.user_id == user.user_id).update({"name": ""})
    db_session.commit()
    r = client.post("/api/news/audit-n2/comment", headers=headers, json={"comment_text": "अच्छा"})
    assert r.status_code == 200, r.text
    assert "secret" not in r.text


def test_comments_are_rate_limited_per_account(client, member):
    _, spammer = member("news-spam@example.com")
    _, other = member("news-other@example.com")

    def say(headers):
        return client.post("/api/news/audit-n3/comment", headers=headers,
                           json={"comment_text": "राय"}).status_code

    codes = [say(spammer) for _ in range(news_curate.COMMENTS_PER_WINDOW + 3)]
    assert codes == [200] * news_curate.COMMENTS_PER_WINDOW + [429] * 3
    assert say(other) == 200, "one farmer's limit must not silence another"


def test_blank_comment_is_refused(client, member):
    _, headers = member("news-blank@example.com")
    r = client.post("/api/news/audit-n4/comment", headers=headers, json={"comment_text": "   "})
    assert r.status_code == 400


def test_news_activity_is_exported_and_erased_with_the_account(client, member, db_session):
    from backend.database.db import AccountDeletion, NewsComment, NewsLike, User
    from backend.services import account_delete
    uid, headers = member("news-erase@example.com")
    keep, keep_headers = member("news-keep@example.com")
    for h in (headers, keep_headers):
        assert client.post("/api/news/audit-n5/comment", headers=h,
                           json={"comment_text": "मेरी राय"}).status_code == 200
        assert client.post("/api/news/audit-n5/like", headers=h,
                           json={"is_liked": True}).status_code == 200

    mine = client.get("/profile/export", headers=headers).json()
    assert [c["comment_text"] for c in mine["news_comments"]] == ["मेरी राय"]
    assert len(mine["news_likes"]) == 1

    db_session.expire_all()
    account_delete.erase(db_session, db_session.query(User).filter(User.id == uid).first(), "test")
    assert [c.users_id for c in db_session.query(NewsComment).filter(
        NewsComment.news_id == "audit-n5")] == [keep]
    assert [x.user_identifier for x in db_session.query(NewsLike).filter(
        NewsLike.news_id == "audit-n5")] == [f"user-{keep}"]
    db_session.query(AccountDeletion).filter(AccountDeletion.users_id == uid).delete()
    db_session.commit()


# ── Public profiles ──────────────────────────────────────────

PROFILE_PATHS = ["/bazar/users/{}", "/bazar/users/{}/followers", "/bazar/users/{}/following"]


@pytest.mark.parametrize("path", PROFILE_PATHS)
def test_a_member_who_never_posted_is_hidden(client, member, path):
    """Counting up through ids returned every member's name and village."""
    uid, own = member("hidden@example.com")
    _, stranger = member("stranger@example.com")
    url = path.format(uid)
    hidden, missing = client.get(url), client.get(path.format(99999999))
    assert hidden.status_code == missing.status_code == 404
    assert hidden.json() == missing.json(), "the two must look the same"
    assert client.get(url, headers=stranger).status_code == 404
    assert client.get(url, headers=own).status_code == 200


def test_posting_makes_the_profile_public_and_closing_hides_it(client, member, db_session):
    from backend.database.db import BazarPost
    uid, _ = member("seller@example.com")
    pid = _post(db_session, uid)
    assert client.get(f"/bazar/users/{uid}").json()["data"]["name"] == "Asli Naam"
    db_session.query(BazarPost).filter(BazarPost.id == pid).update({"status": "closed"})
    db_session.commit()
    assert client.get(f"/bazar/users/{uid}").status_code == 404


def test_farm_details_need_a_login(client, member, db_session):
    uid, _ = member("farm@example.com")
    _, viewer = member("farm-viewer@example.com")
    _post(db_session, uid)
    assert client.get(f"/bazar/users/{uid}").json()["data"]["crops_grown"] is None
    assert client.get(f"/bazar/users/{uid}", headers=viewer).json()["data"]["crops_grown"] == "गेहूं"


def test_following_cannot_expose_a_hidden_member(client, member, db_session):
    uid, _ = member("quiet@example.com")
    fan, headers = member("fan@example.com")
    _post(db_session, fan)
    assert client.post(f"/bazar/users/{uid}/follow", headers=headers).status_code == 404
    assert client.get(f"/bazar/users/{uid}").status_code == 404


def test_an_old_follow_can_still_be_undone(client, member, db_session):
    from backend.database.db import BazarFollow
    uid, _ = member("quiet2@example.com")
    fan, headers = member("fan2@example.com")
    db_session.add(BazarFollow(follower_id=fan, following_id=uid))
    db_session.commit()
    r = client.post(f"/bazar/users/{uid}/follow", headers=headers)
    assert r.json()["data"]["following"] is False


def test_profiles_cannot_be_read_in_bulk(client):
    codes = [client.get(f"/bazar/users/{9_000_000 + i}").status_code for i in range(65)]
    assert codes[:60] == [404] * 60 and codes[60:] == [429] * 5


# ── Which emails have an account ─────────────────────────────

def _login(client, email, password, ip="10.0.0.1"):
    return client.post("/login", json={"email": email, "password": password},
                       headers={"cf-connecting-ip": ip}).json()


def test_login_gives_every_wrong_try_the_same_answer(client, member):
    member("has-pw@example.com")
    member("google-only@example.com", hashed_password="GOOGLE_OAUTH")
    member("no-hash@example.com", hashed_password="")
    member("unverified@example.com", is_verified=False)
    answers = [_login(client, e, "wrongPass1") for e in (
        "nobody@example.com", "has-pw@example.com", "google-only@example.com",
        "no-hash@example.com", "unverified@example.com")]
    for a in answers:
        a["data"].pop("retry_after_seconds")          # a clock, not an answer
    assert all(a == answers[0] for a in answers), answers


def test_unknown_email_costs_the_same_password_check(client, monkeypatch):
    """Skipping bcrypt answered in 5 ms instead of 300, which gave it away."""
    checked = []
    monkeypatch.setattr(auth, "verify_password", lambda p, h: checked.append(h) or False)
    _login(client, "nobody-here@example.com", "x")
    assert len(checked) == 1 and checked[0].startswith("$2")


def test_the_dummy_hash_never_logs_anyone_in(client, member, monkeypatch):
    member("sentinel@example.com", hashed_password="GOOGLE_OAUTH")
    monkeypatch.setattr(auth, "verify_password", lambda p, h: True)
    assert _login(client, "sentinel@example.com", "x")["success"] is False
    assert _login(client, "nobody-at-all@example.com", "x")["success"] is False


def test_the_right_password_still_logs_in(client, member):
    member("good@example.com")
    member("good-unverified@example.com", is_verified=False)
    assert _login(client, "good@example.com", PASSWORD)["data"]["token"]
    r = _login(client, "good-unverified@example.com", PASSWORD)
    assert r["success"] is False and "verify" in r["message"]


def test_reset_password_does_not_say_who_is_registered(client, member):
    soon, past = (datetime.utcnow() + timedelta(minutes=m) for m in (9, -9))
    member("r-none@example.com")
    member("r-live@example.com", otp="123456", otp_expiry=soon)
    member("r-old@example.com", otp="123456", otp_expiry=past)

    def tries(email, otp):
        return [client.post("/reset-password", headers={"cf-connecting-ip": email}, json={
            "email": email, "otp": otp, "new_password": "NayaPass99"}).json() for _ in range(6)]

    unknown = tries("r-nobody@example.com", "०००000")
    assert unknown == tries("r-none@example.com", "०००000")
    assert unknown == tries("r-live@example.com", "०००000")
    assert unknown == tries("r-old@example.com", "123456")


def test_forgot_password_gives_one_answer_and_mails_only_a_real_account(client, member, monkeypatch):
    sent = []
    # False = the mail server refused. That must not change the answer either.
    monkeypatch.setattr(auth, "send_otp_email", lambda to, otp, purpose: sent.append(to) or False)
    member("f-real@example.com")
    member("f-unverified@example.com", is_verified=False)
    answers = [client.post("/forgot-password", json={"email": e}).json() for e in (
        "f-nobody@example.com", "f-real@example.com", "f-unverified@example.com")]
    assert answers[0] == answers[1] == answers[2]
    assert sent == ["f-real@example.com"]


def test_a_mailed_reset_code_still_works(client, member, monkeypatch):
    codes = []
    monkeypatch.setattr(auth, "send_otp_email", lambda to, otp, purpose: codes.append(otp) or True)
    member("f-flow@example.com")
    client.post("/forgot-password", json={"email": "f-flow@example.com"})
    r = client.post("/reset-password", json={"email": "f-flow@example.com", "otp": codes[0],
                                             "new_password": "NayaPass99"}).json()
    assert r["success"] is True, r
    assert _login(client, "f-flow@example.com", "NayaPass99")["success"] is True


# ── Lockout ──────────────────────────────────────────────────

def test_a_stranger_cannot_lock_the_owner_out(client, member):
    member("target@example.com")
    for _ in range(auth.MAX_LOGIN_ATTEMPTS):
        _login(client, "target@example.com", "wrongPass1", ip="6.6.6.6")
    assert _login(client, "target@example.com", PASSWORD, ip="6.6.6.6")["data"]["locked"] is True
    assert _login(client, "target@example.com", PASSWORD, ip="7.7.7.7")["success"] is True


def test_many_networks_together_are_still_stopped(client, member):
    member("botnet@example.com")
    for i in range(auth.MAX_LOGIN_ATTEMPTS_ALL_IPS):
        _login(client, "botnet@example.com", "wrongPass1", ip=f"6.6.{i}.1")
    assert _login(client, "botnet@example.com", PASSWORD, ip="7.7.7.7")["data"]["locked"] is True


# ── API docs, headers, package limits ────────────────────────

def test_api_docs_do_not_exist_in_production():
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    live = TestClient(FastAPI(**security.api_docs_urls(is_prod=True)))
    local = TestClient(FastAPI(**security.api_docs_urls(is_prod=False)))
    for path in ("/docs", "/redoc", "/openapi.json"):
        assert live.get(path).status_code == 404
        assert local.get(path).status_code == 200


def test_the_app_is_built_with_that_switch(repo_root):
    assert "**api_docs_urls()" in (repo_root / "backend/main.py").read_text(encoding="utf-8")


def test_pages_carry_a_content_security_policy(client):
    policy = client.get("/krashi_news").headers["content-security-policy"]
    for rule in ("object-src 'none'", "base-uri 'self'", "frame-ancestors 'self'"):
        assert rule in policy
    # A script-src here would block AdSense and every inline onclick.
    assert "script-src" not in policy and "default-src" not in policy
    assert "content-security-policy" not in client.get("/health").headers


def test_every_package_has_an_upper_limit(repo_root):
    lines = (repo_root / "requirements.txt").read_text(encoding="utf-8").splitlines()
    packages = [x.strip() for x in lines if x.strip() and not x.startswith("#")]
    # pytz is a dated copy of the timezone table: newer is the point of it.
    loose = [p for p in packages if "<" not in p and "==" not in p and p != "pytz"]
    assert packages and not loose, f"no upper limit: {loose}"
