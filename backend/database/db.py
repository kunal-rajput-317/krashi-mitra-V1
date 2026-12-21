# ============================================================
# backend/database/db.py
# KrashiMitra — Database Configuration
# ============================================================

from sqlalchemy import create_engine, Column, Integer, BigInteger, String, DateTime, Date, Text, Boolean, Float, LargeBinary, text, UniqueConstraint, ForeignKey, Index, select
from sqlalchemy.orm import sessionmaker, declarative_base, deferred
from sqlalchemy.pool import NullPool
from datetime import datetime
import os
from pathlib import Path, PurePosixPath
from dotenv import load_dotenv
import logging

log = logging.getLogger(__name__)

load_dotenv()

# ── Database Connection ──────────────────────────────────────
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL environment variable is not set!")

# An AI coding tool never gets a live connection — see utils/ai_db_guard.py.
from backend.utils.ai_db_guard import refuse_live_db_for_ai  # noqa: E402
refuse_live_db_for_ai(DATABASE_URL)

# Fix postgres:// → postgresql:// (Neon/Heroku style)
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

# Name the driver. SQLAlchemy 2.1 switched the bare `postgresql://` default from
# psycopg2 to psycopg 3, which is not installed — Render crashed on boot with
# "No module named 'psycopg'" the day 2.1 was released (2026-09-25).
if DATABASE_URL.startswith("postgresql://"):
    DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+psycopg2://", 1)

# Ensure SSL for Neon/Postgres URLs only
if DATABASE_URL.startswith("postgresql") and "sslmode" not in DATABASE_URL:
    separator = "&" if "?" in DATABASE_URL else "?"
    DATABASE_URL += f"{separator}sslmode=require"

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")

# ── Connection lifetime, and why there is no pool ────────────
# Neon suspends a compute only when it has ZERO open connections. SQLAlchemy's
# default QueuePool never closes an idle connection in the background —
# `pool_recycle` is evaluated at checkout, not on a timer — so the pool alone
# held the compute awake around the clock. The arithmetic that settles it: the
# minimum compute is 0.25 CU and 0.25 x 24h = 6.0 CU-hrs/day, against a free
# allowance of 100/month = 3.3/day. The burn was idle-awake time, not query
# load, which is why trimming rows never helped and why no fresh free account
# ever survived more than ~15 days (100 / 6.5).
#
# NullPool closes the connection when the Session is closed, so between
# requests nothing holds the compute up and it can actually scale to zero.
#
# The cost is a fresh TCP + TLS + auth handshake per session. That is what
# `_pooler_url` below is for: Neon's PgBouncer endpoint keeps its own warm
# server-side connections, so our connect stays cheap while the compute is
# still free to suspend. psycopg2 uses no server-side prepared statements, so
# transaction-mode pooling is safe for this app.
#
# Set KM_DB_DIRECT=1 to bypass the pooler (session-level features, or if a
# migration ever needs a dedicated backend); the NullPool behaviour stays.
def _pooler_url(url: str) -> str:
    """Point a Neon URL at its `-pooler` twin. Any other host is unchanged.

    `ep-foo-123.us-east-2.aws.neon.tech` -> `ep-foo-123-pooler.us-east-2.aws.neon.tech`
    Split on the LAST "@" so a password containing one cannot break the parse.
    """
    if "@" not in url:
        return url
    head, tail = url.rsplit("@", 1)
    cut = min((i for i in (tail.find("/"), tail.find("?")) if i != -1),
              default=len(tail))
    hostport, rest = tail[:cut], tail[cut:]
    host, colon, port = hostport.partition(":")
    if not host.endswith(".neon.tech"):
        return url
    label, dot, domain = host.partition(".")
    if not dot or label.endswith("-pooler"):
        return url
    return f"{head}@{label}-pooler.{domain}{colon}{port}{rest}"


_engine_kwargs: dict = {"poolclass": NullPool}

if DATABASE_URL.startswith("postgresql"):
    if os.getenv("KM_DB_DIRECT", "") not in ("1", "true", "yes"):
        DATABASE_URL = _pooler_url(DATABASE_URL)
    # A suspended Neon compute resumes in a few seconds; without a timeout a
    # cold start can hang a request until the proxy gives up on it instead.
    _engine_kwargs["connect_args"] = {
        "connect_timeout": 15,
        "application_name": "krashimitra",
    }

# Log host only — never the credentials (they were leaking into Render logs).
# Printed after the rewrite above, so it names the host actually dialled.
_safe_host = DATABASE_URL.split("@")[-1].split("?")[0] if "@" in DATABASE_URL else "local"
log.info(f"[DB] connecting to: ...@{_safe_host} (NullPool)")

engine       = create_engine(DATABASE_URL, **_engine_kwargs)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base         = declarative_base()


# ── Read-only database detection ─────────────────────────────
# Neon flips a compute to read-only when the project trips a plan limit. Reads
# keep working perfectly, so the site looks healthy — /bhav, /mandi, articles
# all serve fine — while every write fails with SQLSTATE 25006. Handlers that
# turn this into a generic 500 make it indistinguishable from an application
# bug: the schema, sequences and triggers all inspect clean and the hunt goes
# nowhere. Name it explicitly so it is one glance in the logs instead.
_READ_ONLY_SQLSTATE = "25006"   # read_only_sql_transaction


def is_read_only_error(exc: BaseException) -> bool:
    """True when a write failed because the database refused writes.

    Checks the SQLSTATE off the wrapped DBAPI error (SQLAlchemy stores it on
    `.orig`), falling back to the message so a driver that does not surface
    pgcode still matches.
    """
    orig = getattr(exc, "orig", None) or exc
    if getattr(orig, "pgcode", None) == _READ_ONLY_SQLSTATE:
        return True
    return "read-only transaction" in str(exc).lower()



# ── BAZAR MEDIA (interim store while R2 is deferred) ─────────
# Cloudflare R2 is the intended home for listing photos and the code for it is
# finished — but R2 will not activate without a payment method, which the owner
# does not have (deferred 2026-09-17). Meanwhile _save_media() REFUSES uploads
# in production rather than write to Render's disk, which is wiped on redeploy.
# So since 14 Sep 2026 a farmer simply cannot attach a photo to a listing.
#
# This table is the stopgap: the bytes live in Postgres, like avatars already
# do (routes/profile.py). The objection to that has always been that Neon's
# metered compute is the tightest ceiling here and a photo is read on every
# feed render — which is why /bazar/media/{key} serves an immutable
# Cache-Control, so Cloudflare answers repeat reads at the edge and Postgres
# sees roughly one read per photo per cache period.
#
# Images only, and capped (see services/media_db.py): Neon's free tier allows
# 0.5 GB for the WHOLE database, and filling it flips the compute read-only
# across the entire site, not just the bazar.
#
# When the card arrives: set the five R2_* vars and new uploads route to R2
# automatically. Rows here keep serving, so nothing has to be migrated at once.
class BazarMedia(Base):
    __tablename__ = "bazar_media"

    key          = Column(String(80),  primary_key=True)    # "<uuid>.webp"
    content_type = Column(String(60),  nullable=False)
    # deferred: the feed and the size-accounting queries must never drag the
    # blob back with them — only the /media/{key} handler wants the bytes.
    data         = deferred(Column(LargeBinary, nullable=False))
    bytes        = Column(Integer,     nullable=False)
    created_at   = Column(DateTime,    default=datetime.utcnow, nullable=False)


# ── WEATHER CACHE MODEL ──────────────────────────────────────

class WeatherCache(Base):
    __tablename__ = "weather_cache"

    id                = Column(Integer,  primary_key=True, index=True)
    district          = Column(String,   nullable=False, unique=True, index=True)
    city              = Column(String,   nullable=False)
    state             = Column(String,   default="Uttar Pradesh", nullable=False)
    temperature       = Column(Float,    nullable=True)
    feels_like        = Column(Float,    nullable=True)
    humidity          = Column(Integer,  nullable=True)
    wind_speed        = Column(Float,    nullable=True)
    rainfall          = Column(Float,    default=0.0, nullable=True)
    weather_condition = Column(String,   nullable=True)
    icon_url          = Column(String,   nullable=True)
    farming_tip       = Column(Text,     nullable=True)
    fetched_at        = Column(DateTime, nullable=True)
    updated_at        = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_stale          = Column(Boolean,  default=False)


# ── WEATHER HISTORY MODEL ────────────────────────────────────

class WeatherHistory(Base):
    """One row per fetch per district — retains last 7 days, auto-purged."""
    __tablename__ = "weather_history"

    id                = Column(Integer,  primary_key=True, index=True)
    district          = Column(String,   nullable=False, index=True)
    city              = Column(String,   nullable=False)
    state             = Column(String,   default="Uttar Pradesh", nullable=False)
    temperature       = Column(Float,    nullable=True)
    feels_like        = Column(Float,    nullable=True)
    humidity          = Column(Integer,  nullable=True)
    wind_speed        = Column(Float,    nullable=True)
    rainfall          = Column(Float,    default=0.0, nullable=True)
    weather_condition = Column(String,   nullable=True)
    icon_url          = Column(String,   nullable=True)
    farming_tip       = Column(Text,     nullable=True)
    fetched_at        = Column(DateTime, nullable=False, index=True)


# ── DISTRICT → OWM CITY MAP (ALL 75 UP DISTRICTS) ───────────

UP_DISTRICT_CITY_MAP = {
    "Agra":          "Agra,IN",
    "Firozabad":     "Firozabad,IN",
    "Mainpuri":      "Mainpuri,IN",
    "Mathura":       "Mathura,IN",
    "Aligarh":       "Aligarh,IN",
    "Etah":          "Etah,IN",
    "Hathras":       "Hathras,IN",
    "Kasganj":       "Kasganj,IN",
    "Prayagraj":     "Allahabad,IN",
    "Fatehpur":      "Fatehpur,IN",
    "Kaushambi":     "Kaushambi,IN",
    "Pratapgarh":    "Pratapgarh,IN",
    "Ayodhya":       "Faizabad,IN",
    "Ambedkar Nagar":"Akbarpur,IN",
    "Amethi":        "Amethi,IN",
    "Barabanki":     "Barabanki,IN",
    "Sultanpur":     "Sultanpur,IN",
    "Azamgarh":      "Azamgarh,IN",
    "Ballia":        "Ballia,IN",
    "Mau":           "Mau,IN",
    "Bareilly":      "Bareilly,IN",
    "Badaun":        "Badaun,IN",
    "Pilibhit":      "Pilibhit,IN",
    "Shahjahanpur":  "Shahjahanpur,IN",
    "Basti":         "Basti,IN",
    "Sant Kabir Nagar": "Khalilabad,IN",
    "Siddharthnagar":"Siddharthnagar,IN",
    "Banda":         "Banda,IN",
    "Chitrakoot":    "Karwi,IN",
    "Hamirpur":      "Hamirpur,IN",
    "Mahoba":        "Mahoba,IN",
    "Bahraich":      "Bahraich,IN",
    "Balrampur":     "Balrampur,IN",
    "Gonda":         "Gonda,IN",
    "Shravasti":     "Bhinga,IN",
    "Gorakhpur":     "Gorakhpur,IN",
    "Deoria":        "Deoria,IN",
    "Kushinagar":    "Kushinagar,IN",
    "Maharajganj":   "Maharajganj,IN",
    "Jhansi":        "Jhansi,IN",
    "Jalaun":        "Orai,IN",
    "Lalitpur":      "Lalitpur,IN",
    "Kanpur Nagar":  "Kanpur,IN",
    "Kanpur Dehat":  "Akbarpur,IN",
    "Etawah":        "Etawah,IN",
    "Farrukhabad":   "Fatehgarh,IN",
    "Auraiya":       "Auraiya,IN",
    "Kannauj":       "Kannauj,IN",
    "Lucknow":       "Lucknow,IN",
    "Hardoi":        "Hardoi,IN",
    "Lakhimpur Kheri":"Lakhimpur,IN",
    "Raebareli":     "Raebareli,IN",
    "Sitapur":       "Sitapur,IN",
    "Unnao":         "Unnao,IN",
    "Meerut":        "Meerut,IN",
    "Baghpat":       "Baghpat,IN",
    "Bulandshahr":   "Bulandshahr,IN",
    "Ghaziabad":     "Ghaziabad,IN",
    "Gautam Buddha Nagar": "Noida,IN",
    "Hapur":         "Hapur,IN",
    "Mirzapur":      "Mirzapur,IN",
    "Bhadohi":       "Bhadohi,IN",
    "Sonbhadra":     "Robertsganj,IN",
    "Moradabad":     "Moradabad,IN",
    "Amroha":        "Amroha,IN",
    "Bijnor":        "Bijnor,IN",
    "Rampur":        "Rampur,IN",
    "Sambhal":       "Sambhal,IN",
    "Saharanpur":    "Saharanpur,IN",
    "Muzaffarnagar": "Muzaffarnagar,IN",
    "Shamli":        "Shamli,IN",
    "Varanasi":      "Varanasi,IN",
    "Chandauli":     "Chandauli,IN",
    "Jaunpur":       "Jaunpur,IN",
    "Ghazipur":      "Ghazipur,IN",
}


# ── DISTRICT → LAT/LON (district HQ) ─────────────────────────
# Weather is fetched by coordinate, NOT by city name. OWM's name
# geocoding (q=Gorakhpur,IN) is ambiguous across states and silently
# returned the wrong town for Gorakhpur (matched Haryana), Pratapgarh
# (Rajasthan), Kaushambi (Delhi NCR) and Kanpur Dehat (Ambedkar Nagar's
# Akbarpur) — and had no entry at all for Siddharthnagar.
# Coordinates always resolve, so every district gets real data.
UP_DISTRICT_COORDS = {
    "Agra":            (27.18, 78.02),
    "Firozabad":       (27.15, 78.42),
    "Mainpuri":        (27.23, 79.02),
    "Mathura":         (27.50, 77.68),
    "Aligarh":         (27.88, 78.08),
    "Etah":            (27.63, 78.67),
    "Hathras":         (27.60, 78.05),
    "Kasganj":         (27.82, 78.65),
    "Prayagraj":       (25.45, 81.85),
    "Fatehpur":        (25.93, 80.80),
    "Kaushambi":       (25.53, 81.38),   # Manjhanpur (HQ) — was matching Delhi NCR
    "Pratapgarh":      (25.90, 81.95),   # Bela (HQ) — was matching Rajasthan
    "Ayodhya":         (26.78, 82.13),
    "Ambedkar Nagar":  (26.42, 82.55),   # Akbarpur (HQ)
    "Amethi":          (26.15, 81.82),
    "Barabanki":       (26.93, 81.19),
    "Sultanpur":       (26.27, 82.07),
    "Azamgarh":        (26.06, 83.19),
    "Ballia":          (25.76, 84.15),
    "Mau":             (25.95, 83.55),
    "Bareilly":        (28.35, 79.42),
    "Badaun":          (28.05, 79.12),
    "Pilibhit":        (28.63, 79.80),
    "Shahjahanpur":    (27.88, 79.92),
    "Basti":           (26.80, 82.72),
    "Sant Kabir Nagar":(26.77, 83.07),   # Khalilabad (HQ)
    "Siddharthnagar":  (27.28, 83.09),   # Naugarh (HQ) — OWM has no city by this name
    "Banda":           (25.48, 80.33),
    "Chitrakoot":      (25.22, 80.92),   # Karwi (HQ)
    "Hamirpur":        (25.95, 80.15),
    "Mahoba":          (25.28, 79.87),
    "Bahraich":        (27.58, 81.60),
    "Balrampur":       (27.43, 82.18),
    "Gonda":           (27.13, 81.93),
    "Shravasti":       (27.72, 81.93),   # Bhinga (HQ)
    "Gorakhpur":       (26.76, 83.37),   # was matching Gorakhpur, Haryana
    "Deoria":          (26.50, 83.79),
    "Kushinagar":      (26.74, 83.92),
    "Maharajganj":     (27.13, 83.57),
    "Jhansi":          (25.43, 78.58),
    "Jalaun":          (25.98, 79.47),   # Orai (HQ)
    "Lalitpur":        (24.68, 78.42),
    "Kanpur Nagar":    (26.47, 80.35),
    "Kanpur Dehat":    (26.43, 79.98),   # Akbarpur/Mati (HQ) — was matching Ambedkar Nagar
    "Etawah":          (26.78, 79.02),
    "Farrukhabad":     (27.37, 79.63),   # Fatehgarh (HQ)
    "Auraiya":         (26.47, 79.52),
    "Kannauj":         (27.05, 79.92),
    "Lucknow":         (26.85, 80.92),
    "Hardoi":          (27.42, 80.12),
    "Lakhimpur Kheri": (27.95, 80.77),
    "Raebareli":       (26.22, 81.23),
    "Sitapur":         (27.57, 80.68),
    "Unnao":           (26.53, 80.50),
    "Meerut":          (28.98, 77.70),
    "Baghpat":         (28.95, 77.22),
    "Bulandshahr":     (28.40, 77.85),
    "Ghaziabad":       (28.67, 77.43),
    "Gautam Buddha Nagar": (28.58, 77.33),
    "Hapur":           (28.72, 77.78),
    "Mirzapur":        (25.15, 82.58),
    "Bhadohi":         (25.42, 82.57),
    "Sonbhadra":       (24.70, 83.07),   # Robertsganj (HQ)
    "Moradabad":       (28.83, 78.78),
    "Amroha":          (28.92, 78.47),
    "Bijnor":          (29.37, 78.13),
    "Rampur":          (28.82, 79.03),
    "Sambhal":         (28.58, 78.55),
    "Saharanpur":      (29.97, 77.55),
    "Muzaffarnagar":   (29.47, 77.68),
    "Shamli":          (29.45, 77.32),
    "Varanasi":        (25.33, 83.00),
    "Chandauli":       (25.27, 83.27),
    "Jaunpur":         (25.73, 82.68),
    "Ghazipur":        (25.58, 83.57),
}


# ── AUTH MODEL ───────────────────────────────────────────────

class User(Base):
    __tablename__ = "users"

    id                 = Column(Integer,  primary_key=True, index=True)
    # The account number — its own column (not just an alias for `id`) so
    # other tables/tools can key off "user_id" the same way they do on every
    # other table in this schema. Kept in sync automatically by DB triggers,
    # see _ensure_postgres_columns() — never set this by hand.
    #
    # It is NOT unconditionally a copy of `id`. A row here on its own is only
    # a signup attempt; the account exists once it has a user_profiles row, so
    # that is when the number is handed out — and it is taken back if the
    # profile row ever goes away. Rows without a profile keep user_id NULL.
    user_id            = Column(Integer,  unique=True, index=True)
    name               = Column(String,   nullable=False)
    email              = Column(String,   unique=True, nullable=False, index=True)
    hashed_password    = Column(String,   nullable=False)
    is_verified        = Column(Boolean,  default=False, nullable=False)
    otp                = Column(String,   nullable=True)
    otp_expiry         = Column(DateTime, nullable=True)
    preferred_language = Column(String,   default="hindi", nullable=True)
    auth_provider      = Column(String,   default="email", nullable=True)  # "email" | "google"
    google_id          = Column(String,   nullable=True, index=True)        # Google's permanent sub
    village            = Column(String,   nullable=True)
    district           = Column(String,   nullable=True)
    primary_crop       = Column(String,   nullable=True)  # NULL until the user actually picks a crop
    # avatar_url lives ONLY on user_profiles — the users mirror was dropped
    # (see the DROP COLUMN migration in _ensure_postgres_columns)
    # Blue-tick for Krashi Bazar sellers — toggled manually by admin in DB
    seller_verified    = Column(Boolean,  default=False, nullable=True)
    created_at         = Column(DateTime, default=datetime.utcnow)


# ── OTHER MODELS ─────────────────────────────────────────────

class UserProfile(Base):
    __tablename__ = "user_profiles"

    # Core
    id                   = Column(Integer,  primary_key=True, index=True)
    # THE ACCOUNT NUMBER, AND ALWAYS EQUAL TO `id` ABOVE.
    #
    # Note the FK target: users.user_id, NOT users.id. That is deliberate and
    # it is what makes `id == user_id` hold here. users.id is a raw serial with
    # gaps in it — every unverified signup burns one and never earns a profile
    # — so a gapless column in THIS table can never match it. users.user_id is
    # the gapless account number, allocated by this very row (see
    # ensure_user_profile()), which is why the two line up and stay lined up.
    #
    # Consequence worth remembering: user_profiles is the ONLY child table
    # keyed on users.user_id. orders, bazar_posts, mandi_alerts, carts and the
    # rest all key on users.id, so joining a profile to any of them needs a hop
    # through users — see the helper in backend/routes/profile.py.
    #
    # UNIQUE + NOT NULL: exactly one profile row per account, and only for an
    # account whose is_verified is true — both enforced in the DB itself
    # (user_profiles_user_id_uidx + trg_profile_requires_verified_user), because
    # app-level "insert if not exists" checks had already let a duplicate through.
    user_id              = Column(Integer,
                                  ForeignKey("users.user_id", ondelete="CASCADE",
                                             onupdate="CASCADE",
                                             name="fk_user_profiles_user_id"),
                                  nullable=False, unique=True, index=True)

    # Personal
    name                 = Column(String,   nullable=False)
    phone_number         = Column(String,   nullable=True)
    whatsapp_number      = Column(String,   nullable=True)
    occupation           = Column(String,   nullable=True)   # व्यवसाय — who the customer is (farmer/trader/dealer/…)
    farming_experience   = Column(String,   nullable=True)
    avatar_url           = Column(String,   nullable=True)
    # Last time `name` actually changed value, added 2026-09-14. The display
    # name is stamped onto every Krashi Bazar card the user has ever posted,
    # so a name that changes weekly makes a seller unidentifiable to the buyer
    # who spoke to him yesterday. NULL = never renamed since signup.
    name_changed_at      = Column(DateTime, nullable=True)

    # Location (manually entered address)
    state                = Column(String,   nullable=True)
    district             = Column(String,   nullable=True)
    tehsil               = Column(String,   nullable=True)
    village              = Column(String,   nullable=True)
    pin_code             = Column(String,   nullable=True)
    nearest_mandi        = Column(String,   nullable=True)

    # Auto-detected device location (browser Geolocation API → reverse-geocoded).
    # Kept SEPARATE from the address fields above: this is "where the phone is
    # right now", not "where the farm is registered".
    geo_lat              = Column(Float,    nullable=True)
    geo_lon              = Column(Float,    nullable=True)
    geo_location         = Column(String,   nullable=True)   # readable "जिला, राज्य"
    geo_updated_at       = Column(DateTime, nullable=True)   # last time the device shared it

    # Farm — farm_size/farm_size_unit retired 2026-10-24 (_RETIREMENTS below)

    # Equipment (checkboxes)

    # Crops
    primary_crop         = Column(String,   nullable=True)  # NULL until the user actually picks a crop
    crops_grown          = Column(String,   nullable=True)
    farming_type         = Column(String,   nullable=True)

    # Schemes & Finance

    # Preferences
    language             = Column(String,   default="hindi")

    # Notifications
    notif_weather        = Column(Boolean,  default=False)
    notif_mandi          = Column(Boolean,  default=False)
    notif_scheme         = Column(Boolean,  default=False)
    notif_pest           = Column(Boolean,  default=False)
    notif_tips           = Column(Boolean,  default=False)
    notif_none           = Column(Boolean,  default=False)

    created_at           = Column(DateTime, default=datetime.utcnow)
    updated_at           = Column(DateTime, default=datetime.utcnow)


def acct(users_id):
    """The account number for a users.id, as a SQL expression.

    user_profiles is the ONE child table keyed on users.user_id (the gapless
    account number) instead of users.id — see UserProfile.user_id for why. So
    a users.id can never be compared to user_profiles.user_id directly; it has
    to be translated, and this is the translation:

        db.query(UserProfile).filter(UserProfile.user_id == acct(user_id))

    `users_id` may be a plain int (a JWT's user_id) or a column expression
    (MandiAlert.user_id, BazarPost.users_id, …), so the same call works for
    scalar lookups and for joins across the sibling tables.

    Returns NULL for an unverified account, which has no number yet — and a
    comparison against NULL matches nothing, which is the correct answer: an
    unverified account has no profile either.
    """
    return select(User.user_id).where(User.id == users_id).scalar_subquery()


def accts(users_ids):
    """Same translation for a batch — use with .in_() when fanning out over a
    list of users.id (feed authors, alert owners)."""
    return select(User.user_id).where(User.id.in_(users_ids))


class ChatHistory(Base):
    __tablename__ = "chat_history"
    id         = Column(Integer,  primary_key=True, index=True)
    # A log worth keeping — deleting the account detaches the rows, not deletes
    # them. NULL also means "anonymous visitor", which this table always allowed.
    user_id    = Column(Integer,
                        ForeignKey("users.id", ondelete="SET NULL",
                                   name="fk_chat_history_user_id"),
                        nullable=True)
    crop       = Column(String,   nullable=True)
    district   = Column(String,   nullable=True)
    role       = Column(String,   nullable=False)
    message    = Column(Text,     nullable=False)
    language   = Column(String,   default="english")
    created_at = Column(DateTime, default=datetime.utcnow)


class MandiPrice(Base):
    """Latest snapshot — MERGED every fetch (upsert per market identity).
    Markets that haven't reported today keep their last known price until
    they report again (aged out after ~7 days unrefreshed)."""
    __tablename__ = "mandi_prices"
    id               = Column(Integer,  primary_key=True, index=True)
    state            = Column(String,   nullable=True, index=True)
    commodity        = Column(String,   nullable=False, index=True)
    district         = Column(String,   nullable=True, index=True)
    market           = Column(String,   nullable=True)
    variety          = Column(String,   nullable=True)
    grade            = Column(String,   nullable=True)
    min_price        = Column(String,   nullable=True)
    max_price        = Column(String,   nullable=True)
    modal_price      = Column(String,   nullable=True)
    prev_modal_price = Column(String,   nullable=True)   # last recorded modal before this date
    change_pct       = Column(Float,    nullable=True)   # % change vs prev_modal_price
    spark            = Column(String,   nullable=True)   # comma-joined last ~8 modal prices (chronological)
    arrival_date     = Column(String,   nullable=True)
    fetched_at       = Column(DateTime, default=datetime.utcnow)


class MandiLastSeen(Base):
    """The last price we ever saw for each (mandi × crop) — one row, forever.

    Exists so that trimming mandi_price_history is safe. Two things used to
    read the whole history table and would silently degrade as retention got
    shorter:

    1. **The page index** (routes/bhav._get_index) — every crop×state×district
       we have ever had data for, plus the date it last moved. That set decides
       which /bhav URLs exist and what <lastmod> the sitemap claims. Built from
       a trimmed history, districts that went quiet would drop out and URLs the
       sitemap advertises would start 404-ing — the exact regression fixed on
       18 Jul 2026.
    2. **The stale-district rescue** (routes/bhav._rows_for_district) — a
       district that stops reporting still shows its last known prices instead
       of an empty page.

    Neither needs *history*; both need only the latest row per combination.
    That is ~31k rows and, unlike history, it does not grow with time — only
    when a genuinely new mandi/crop/variety appears. So retention can now be
    set by what the 15-day chart needs, not by what SEO needs.

    Keyed by group_key (the same md5 the snapshot and history use), so a row
    here is shaped exactly like a snapshot row and renders through the same
    _row_to_dict path. Deliberately NO index=True on the primary key: that is
    what produced the duplicate id indexes on the older mandi tables.
    """
    __tablename__ = "mandi_last_seen"
    id           = Column(Integer,  primary_key=True)
    group_key    = Column(String,   nullable=False, unique=True)  # md5(state|district|market|commodity|variety|grade)
    state        = Column(String,   nullable=True)
    district     = Column(String,   nullable=True)
    market       = Column(String,   nullable=True)
    commodity    = Column(String,   nullable=False)
    variety      = Column(String,   nullable=True)
    grade        = Column(String,   nullable=True)
    min_price    = Column(String,   nullable=True)
    max_price    = Column(String,   nullable=True)
    modal_price  = Column(String,   nullable=True)
    arrival_date = Column(String,   nullable=True)   # original DD/MM/YYYY
    arrival_dt   = Column(Date,     nullable=True)   # parsed — "when this page last moved"
    updated_at   = Column(DateTime, default=datetime.utcnow)

    # One composite index serves both readers (index build + district rescue).
    __table_args__ = (
        Index("mandi_last_seen_csd_idx", "commodity", "state", "district"),
    )


class MandiPriceHistory(Base):
    """Append-only daily history, deduped by row_key. Trimmed after each
    fetch to the last MANDI_HISTORY_DAYS days (default 15) — powers prev-price
    deltas, sparklines and the trend chart, and nothing else. Anything that
    needs "has this page ever had data" reads MandiLastSeen instead."""
    __tablename__ = "mandi_price_history"
    id           = Column(Integer,  primary_key=True, index=True)
    state        = Column(String,   nullable=True, index=True)
    district     = Column(String,   nullable=True, index=True)
    market       = Column(String,   nullable=True)
    commodity    = Column(String,   nullable=False, index=True)
    variety      = Column(String,   nullable=True)
    grade        = Column(String,   nullable=True)
    min_price    = Column(String,   nullable=True)
    max_price    = Column(String,   nullable=True)
    modal_price  = Column(String,   nullable=True)
    arrival_date = Column(String,   nullable=True)          # original DD/MM/YYYY from API
    arrival_dt   = Column(Date,     nullable=True, index=True)  # parsed for ordering
    group_key    = Column(String,   nullable=True, index=True)  # md5(state|district|market|commodity|variety|grade)
    row_key      = Column(String,   nullable=True, unique=True, index=True)  # group_key + arrival_date — dedup
    fetched_at   = Column(DateTime, default=datetime.utcnow)


class MandiPriceMonthly(Base):
    """Multi-year monthly SUMMARY per (state, district, commodity) — the
    seasonality / "पिछले साल इसी समय" layer.

    Deliberately stores only the aggregate, never the raw daily rows. There
    are ~10k (district × crop) pairs nationwide; keeping their raw history
    would be ~150M rows, which is exactly why MandiPriceHistory is capped at
    MANDI_HISTORY_DAYS. One row per month per pair is ~60 rows/pair for 5
    years — the whole country fits in tens of MB.

    Built from data.gov's never-wiped archive resource by
    backend/services/mandi_season_service.py. Old months never change, so
    rows are written once and simply kept.
    """
    __tablename__ = "mandi_price_monthly"
    id           = Column(Integer,  primary_key=True, index=True)
    state        = Column(String,   nullable=True)
    district     = Column(String,   nullable=True)
    commodity    = Column(String,   nullable=False)
    ym           = Column(String,   nullable=False)          # "2025-03"
    year         = Column(Integer,  nullable=True)
    # Deliberately unindexed: every read is "WHERE slice_key = :k ORDER BY ym"
    # and the seasonal shape is pivoted in Python. On a table this narrow an
    # extra index costs about as much as the data it indexes.
    month        = Column(Integer,  nullable=True)
    median_modal = Column(Integer,  nullable=True)           # ₹/quintal
    min_modal    = Column(Integer,  nullable=True)
    max_modal    = Column(Integer,  nullable=True)
    n_rows       = Column(Integer,  nullable=True)           # daily rows behind the median
    slice_key    = Column(String,   nullable=True, index=True)  # md5(state|district|commodity)
    row_key      = Column(String,   nullable=True, unique=True, index=True)  # slice_key|ym — dedup
    built_at     = Column(DateTime, default=datetime.utcnow)


class MandiSeasonSlice(Base):
    """Work log for the seasonality backfill: one row per (state, district,
    commodity) pair we have been asked for.

    A /bhav page view enqueues its own pair and renders without the block;
    the scheduler drains the queue afterwards. That keeps data.gov calls out
    of the request path entirely — user traffic can never burn the API quota
    the daily price fetch depends on.
    """
    __tablename__ = "mandi_season_slices"
    id           = Column(Integer,  primary_key=True, index=True)
    slice_key    = Column(String,   nullable=False, unique=True, index=True)
    state        = Column(String,   nullable=True)
    district     = Column(String,   nullable=True)
    commodity    = Column(String,   nullable=True)
    status       = Column(String,   default="queued", index=True)  # queued|done|empty|error
    months       = Column(Integer,  default=0)      # months of summary stored
    rows_seen    = Column(Integer,  default=0)      # archive rows aggregated
    hits         = Column(Integer,  default=1)      # times a page asked for it
    attempts     = Column(Integer,  default=0)
    note         = Column(String,   nullable=True)
    requested_at = Column(DateTime, default=datetime.utcnow)
    built_at     = Column(DateTime, nullable=True)


# ── अंडे का रेट (NECC) ───────────────────────────────────────

class PoultryRate(Base):
    """Latest egg rate per zone — one row per zone, upserted every fetch.

    The /pashupalan/anda-rate snapshot. Shaped like MandiPrice and kept for the same
    reason: a page must be able to answer "what is the rate" with one indexed
    read, without walking history. Unlike mandi there is no aging-out rule —
    NECC publishes ~34 zones every single day, so a zone that goes quiet is
    news rather than noise, and `rate_date` says exactly how stale it is.

    prev_paise/change_paise/spark are derived at write time from the month
    sheet we already hold in memory, so rendering a delta or a sparkline costs
    the page nothing.
    """
    __tablename__ = "poultry_rates"
    id           = Column(Integer,  primary_key=True)
    zone_slug    = Column(String,   nullable=False, unique=True)  # our URL slug
    zone_name    = Column(String,   nullable=False)   # NECC's own label, verbatim
    section      = Column(String,   nullable=False, index=True)  # necc | prevailing
    paise        = Column(Integer,  nullable=False)   # paise per egg (550 = Rs 5.50)
    rate_date    = Column(Date,     nullable=False, index=True)
    prev_paise   = Column(Integer,  nullable=True)    # previous reported day
    change_paise = Column(Integer,  nullable=True)    # paise - prev_paise
    spark        = Column(String,   nullable=True)    # comma-joined last ~15, oldest first
    month_avg    = Column(Integer,  nullable=True)    # NECC's own month-to-date average
    fetched_at   = Column(DateTime, default=datetime.utcnow)


class PoultryRateHistory(Base):
    """Append-only daily egg rate, deduped by row_key.

    Deliberately NOT trimmed the way mandi history is. One fetch returns a
    whole month for every zone, so a year of the entire country is ~34 x 365
    = 12.4k rows — three orders of magnitude below the mandi feed that forced
    a 15-day cap, and small enough that "इस समय पिछले साल" needs no separate
    monthly summary table. Retention is set by POULTRY_HISTORY_DAYS in the
    service so the ceiling is a decision someone made, not an accident.
    """
    __tablename__ = "poultry_rate_history"
    id         = Column(Integer,  primary_key=True)
    zone_slug  = Column(String,   nullable=False, index=True)
    section    = Column(String,   nullable=True)
    paise      = Column(Integer,  nullable=False)
    rate_date  = Column(Date,     nullable=False, index=True)
    row_key    = Column(String,   nullable=False, unique=True)  # zone_slug|YYYY-MM-DD
    fetched_at = Column(DateTime, default=datetime.utcnow)

    # Every read is "this zone, ordered by date" — the composite serves the
    # zone page's trend, the last-year lookup and the hub's delta in one.
    __table_args__ = (
        Index("poultry_hist_zone_date_idx", "zone_slug", "rate_date"),
    )


# ── किसान कॉल सेंटर सवाल-जवाब (KCC) ──────────────────────────

class KccQA(Base):
    """Curated question/answer pairs from the Government of India's Kisan Call
    Centre transcripts (data.gov resource cef25fe2-…, ~48M rows).

    UNUSED since 2026-09-28: /sawal, the only reader, was removed and its
    harvest (services/kcc_service.py) deleted — the stored answers still
    carried doses and banned pesticides (routes/sawal.py says which). The
    model stays only so the existing table matches the migrations; nothing
    reads or writes it. The history below is why it existed.

    The source is genuinely messy: ~50% of it is throwaway weather chatter, the
    questions are staff-typed English/Hinglish shorthand, and about 2% of
    answers give advice for a DIFFERENT crop than the one the row is filed
    under (paddy answers under wheat, etc.). Since these answers carry
    pesticide names and doses, publishing them unfiltered could put wrong-crop
    spray advice in front of a farmer. The service therefore keeps only
    answers that name their own crop in Hindi, and this table is the
    already-safe subset.
    """
    __tablename__ = "kcc_qa"
    id         = Column(Integer,  primary_key=True, index=True)
    crop_key   = Column(String,   nullable=False, index=True)   # our slug: "wheat"
    crop       = Column(String,   nullable=True)                # KCC's own label
    topic      = Column(String,   nullable=True)                # normalised QueryType
    question   = Column(Text,     nullable=True)                # original (English/Hinglish)
    answer     = Column(Text,     nullable=False)               # Hindi, crop-verified
    district   = Column(String,   nullable=True)
    state      = Column(String,   nullable=True)
    year       = Column(Integer,  nullable=True)
    month      = Column(Integer,  nullable=True)
    ans_key    = Column(String,   nullable=True, unique=True, index=True)  # dedup hash
    built_at   = Column(DateTime, default=datetime.utcnow)


class KccCropBuild(Base):
    """Per-crop build log for the KCC harvest, so a crop with no usable rows
    is not re-fetched on every scheduler pass."""
    __tablename__ = "kcc_crop_builds"
    id         = Column(Integer,  primary_key=True, index=True)
    crop_key   = Column(String,   nullable=False, unique=True, index=True)
    status     = Column(String,   default="queued", index=True)  # queued|done|empty|error
    n_qa       = Column(Integer,  default=0)      # rows kept
    n_seen     = Column(Integer,  default=0)      # rows examined
    attempts   = Column(Integer,  default=0)
    note       = Column(String,   nullable=True)
    built_at   = Column(DateTime, nullable=True)


# ── CROP CALENDAR (मेरी फसल) ─────────────────────────────────

class UserCrop(Base):
    """A crop a farmer is growing this season — crop_key references
    backend/data/crop_stages.json; the timeline itself is computed
    from sowing_date, never stored."""
    __tablename__ = "crop_calendar"

    id          = Column(Integer,  primary_key=True, index=True)
    user_id     = Column(Integer,
                         ForeignKey("users.id", ondelete="CASCADE",
                                    name="fk_crop_calendar_user_id"),
                         nullable=False, index=True)             # users.id
    crop_key    = Column(String,   nullable=False)               # "wheat" | "paddy" | ...
    sowing_date = Column(Date,     nullable=False)               # day-0 (sowing/transplanting)
    area        = Column(String,   nullable=True)                # free text, e.g. "2"
    area_unit   = Column(String,   default="acres")
    status      = Column(String,   default="active", index=True) # active | done
    created_at  = Column(DateTime, default=datetime.utcnow)
    updated_at  = Column(DateTime, default=datetime.utcnow)


# ── PRICE ALERTS (Web Push) ──────────────────────────────────

class PushSubscription(Base):
    """One browser/device Web Push endpoint. A row is the *device*; the account
    it belongs to is user_id, which is set the moment a signed-in visitor
    subscribes (and back-filled by /auth/claim-guest for endpoints created
    before the login gate existed). A user with three phones has three rows —
    that is how an alert reaches every device they own."""
    __tablename__ = "push_subscriptions"

    id         = Column(Integer,  primary_key=True, index=True)
    endpoint   = Column(Text,     nullable=False, unique=True, index=True)
    p256dh     = Column(String,   nullable=False)              # client public key
    auth       = Column(String,   nullable=False)              # client auth secret
    # The browser endpoint outlives the account — deleting the user unlinks the
    # device (back to anonymous) rather than throwing the subscription away.
    user_id    = Column(Integer,
                        ForeignKey("users.id", ondelete="SET NULL",
                                   name="fk_push_subscriptions_user_id"),
                        nullable=True, index=True)             # users.id, when logged in
    user_agent = Column(String,   nullable=True)
    active     = Column(Boolean,  default=True, index=True)    # false once push service 404/410s
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)


class MandiAlert(Base):
    """A "notify me about this mandi bhav" subscription.

    Turning the bell on now requires a login, so a new row belongs to an
    *account* (user_id) and is delivered to every active device that account
    owns — a farmer who clears his browser or buys a new phone keeps his alert.
    subscription_id records the device the alert was created from; it stays the
    delivery target only for legacy rows created before the gate, which have
    user_id NULL and are still honoured so nobody silently loses an alert they
    opted into.

    Evaluated after each mandi fetch run; last_notified_on + last_price dedupe
    so the same price is never pushed twice."""
    __tablename__ = "mandi_alerts"

    id               = Column(Integer,  primary_key=True, index=True)
    subscription_id  = Column(Integer,
                              ForeignKey("push_subscriptions.id", ondelete="CASCADE",
                                         name="fk_mandi_alerts_subscription_id"),
                              nullable=False, index=True)  # push_subscriptions.id
    # CASCADE, not SET NULL: a NULL user_id means "legacy device-only alert" and
    # keeps firing forever, so a deleted account must take its alerts with it.
    user_id          = Column(Integer,
                              ForeignKey("users.id", ondelete="CASCADE",
                                         name="fk_mandi_alerts_user_id"),
                              nullable=True,  index=True)  # users.id; NULL = legacy device-only alert
    # Farmer's display name, copied from user_profiles.name so the raw table is
    # readable in a DB GUI without joining. A convenience copy, NOT the source of
    # truth — it is rewritten on every subscribe/claim, but a profile rename in
    # between leaves it stale. For a guaranteed-current name use GET /admin/alerts,
    # which joins user_profiles live.
    user_name        = Column(String,   nullable=True)
    commodity        = Column(String,   nullable=False, index=True)
    state            = Column(String,   nullable=True,  index=True)
    district         = Column(String,   nullable=True,  index=True)
    active           = Column(Boolean,  default=True, index=True)
    last_notified_on = Column(Date,     nullable=True)   # dedupe key: one push per new price
    last_price       = Column(String,   nullable=True)
    created_at       = Column(DateTime, default=datetime.utcnow)
    updated_at       = Column(DateTime, default=datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("subscription_id", "commodity", "state", "district",
                         name="uq_mandi_alert_target"),
    )


class AppSetting(Base):
    """Operator-editable settings, so a switch can be thrown without a deploy.

    Values are JSON text under a dotted key ("alerts.enabled"). A missing row
    means "use the code's default" — never "off" — so a fresh database, a failed
    read or a rolled-back migration can only ever leave the shipped behaviour in
    place, not silently disable a feature nobody knows how to re-enable.

    Postgres rather than a file on disk because Render wipes the disk on every
    deploy, which would reset an operator's choice without telling anyone."""
    __tablename__ = "app_settings"

    key        = Column(String,   primary_key=True)
    value      = Column(Text,     nullable=False)     # JSON
    updated_at = Column(DateTime, default=datetime.utcnow)
    updated_by = Column(String,   nullable=True)


class BandwidthUsage(Base):
    """Bytes this origin sent, per day × site section × requester.

    Render suspends the workspace at 5 GB/month of outbound bandwidth and its
    own graph is a single line for the whole service, so this is the only place
    that can answer "which pages, and to whom". Written hourly by
    services/bandwidth_meter.flush() — one UPSERT per key, never per request."""
    __tablename__ = "bandwidth_usage"

    day      = Column(Date,    primary_key=True)
    grp      = Column(String,  primary_key=True)     # bhav, images/articles, js/css, 404…
    agent    = Column(String,  primary_key=True)     # googlebot, gptbot, human…
    requests = Column(Integer, nullable=False, default=0)
    bytes    = Column(BigInteger, nullable=False, default=0)   # int4 tops out at 2 GB


class PushBroadcast(Base):
    """One hand-written notification sent to farmers, kept forever.

    A broadcast cannot be recalled once it reaches a lock screen, so the only
    protection against sending the same thing twice — or against nobody being
    able to answer "what did we tell them, and when?" weeks later — is a
    record written at send time. Stored even when delivery fails, because a
    failed send to 70 devices is itself something to know about."""
    __tablename__ = "push_broadcasts"

    id         = Column(Integer,  primary_key=True, index=True)
    title      = Column(String,   nullable=False)
    body       = Column(Text,     nullable=False)
    url        = Column(String,   nullable=True)
    # What was targeted, as sent — kept as text rather than joined to anything,
    # so the record still reads correctly after a crop is renamed or an alert
    # is deleted.
    audience   = Column(String,   nullable=True)      # 'all' | 'alerts'
    commodity  = Column(String,   nullable=True)
    state      = Column(String,   nullable=True)
    district   = Column(String,   nullable=True)
    devices    = Column(Integer,  default=0)          # how many were tried
    sent       = Column(Integer,  default=0)          # how many accepted
    sent_by    = Column(String,   nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)


# ── DATA SYNC LOG ────────────────────────────────────────────

class SyncLog(Base):
    """
    One row per data-sync run (mandi / weather). An audit trail of *when*
    external data was last fetched, whether it succeeded, and how much came
    in — surfaced in the admin panel so a silently-stale feed is obvious.
    """
    __tablename__ = "sync_log"

    id          = Column(Integer,  primary_key=True, index=True)
    source      = Column(String,   nullable=False, index=True)   # "mandi" | "weather"
    status      = Column(String,   nullable=False)               # "success" | "partial" | "failed"
    rows        = Column(Integer,  default=0)                     # rows fetched / districts updated
    detail      = Column(String,   nullable=True)                # short human-readable summary
    duration_ms = Column(Integer,  nullable=True)                # wall-clock run time
    started_at  = Column(DateTime, nullable=True)
    finished_at = Column(DateTime, default=datetime.utcnow, index=True)


# ── KRASHI BAZAR (social crop marketplace) ──────────────────

class BazarPost(Base):
    """A sell/buy listing in the Krashi Bazar feed (image/video optional)."""
    __tablename__ = "bazar_posts"

    id             = Column(Integer,  primary_key=True, index=True)
    # Named users_id, not user_id, because that is literally what it holds — a
    # users.id. The column used to be called user_id, which read as "the account
    # number" (users.user_id) and is NOT that: post 8 carries 113 here while its
    # author's account number is 102. Account numbers are also renumbered by the
    # compaction pass (see _FOREIGN_KEYS), so they could never have been safe to
    # store here anyway.
    users_id       = Column(Integer,
                            ForeignKey("users.id", ondelete="CASCADE",
                                       name="fk_bazar_posts_user_id"),
                            nullable=False, index=True)
    post_type      = Column(String,   default="sell", nullable=False)  # "sell" | "buy"
    crop           = Column(String,   nullable=True, index=True)
    text           = Column(Text,     nullable=True)
    media_url      = Column(String,   nullable=True)   # /uploads/bazar/<file>
    media_type     = Column(String,   nullable=True)   # "image" | "video"
    price          = Column(Float,    nullable=True)   # asking price
    old_price      = Column(Float,    nullable=True)   # struck-through previous price
    quantity       = Column(Float,    nullable=True)
    unit           = Column(String,   default="क्विंटल")
    location       = Column(String,   nullable=True)   # denormalized "village, district"
    # ── Where the crop actually IS, added 2026-09-17 with the composer's
    # location block. Until then a listing inherited the poster's profile
    # address, which most farmers never fill, so cards showed no place at all
    # and the /bhav district slice below was always empty. `village` is his own
    # spelling of the smallest place he would name; lat/lon are the map pin,
    # the only one of the three a buyer can actually navigate to. All nullable:
    # a row written before today genuinely has none of them, and a backfill
    # would be a guess about someone else's field.
    village        = Column(String,   nullable=True)
    lat            = Column(Float,    nullable=True)
    lon            = Column(Float,    nullable=True)
    # ── Structured place/crop, added 2026-07-28 so /bhav can serve a district
    # slice of this feed at /bhav/{crop}/{state}/{district}/kharidar.
    # `location` cannot do that job: it is one free-text "village, district"
    # string, so filtering on it means a substring match that (a) mis-hits when a
    # village name contains a district name and (b) merges the four district
    # names that exist in two states each — bilaspur, hamirpur, pratapgarh,
    # balrampur — the exact collision the /bhav URL scheme was restructured to
    # fix. crop_slug is the /bhav slug ("wheat"), not the typed `crop` ("गेहूं"),
    # so the join is exact instead of an ilike on whatever the farmer wrote.
    state          = Column(String,   nullable=True, index=True)
    district       = Column(String,   nullable=True, index=True)
    crop_slug      = Column(String,   nullable=True, index=True)
    source         = Column(String,   nullable=True)   # "bazar" | "bhav" — which surface posted it
    status         = Column(String,   default="active", index=True)  # active | sold | closed
    likes_count    = Column(Integer,  default=0)
    comments_count = Column(Integer,  default=0)
    created_at     = Column(DateTime, default=datetime.utcnow, index=True)
    # ── Edit bookkeeping, added 2026-09-14 with PATCH /bazar/posts/{id}.
    # A listing is editable (a farmer who typed 900 for 9000 should fix it, not
    # delete and repost), but editing is rate-limited: each edit is a write to
    # Neon and a re-render of a page we pay bandwidth for, and a price that
    # changes hourly is not a price a buyer can act on.
    #
    # The window is a rolling 24h stamped on the FIRST edit of a window rather
    # than a calendar day, so the limit cannot be doubled by editing at 23:59
    # and again at 00:01. NULL edit_window_start = never edited.
    updated_at        = Column(DateTime, nullable=True)
    edit_count        = Column(Integer,  default=0)
    edit_window_start = Column(DateTime, nullable=True)


class BazarMediaChange(Base):
    """One row per photo replacement — the ledger behind the 3-a-day cap.

    Added 2026-09-22 with `POST /bazar/posts/{id}/media`. The cap deliberately
    counts per USER and not per post, unlike `BazarPost.edit_count` above: a
    per-post counter lets one account spend thirty uploads a day across ten
    listings, and an upload is the most expensive thing a farmer can do here —
    it is a Class A write against R2's 1M/month and, when R2 is off, bytes into
    the 60 MB Postgres fallback that shares Neon's 0.5 GB ceiling with all 22
    tables.

    A counter per user cannot live on a post row, and `user_profiles` is off
    limits (it is the identity root), so it lives here instead: append-only,
    three small columns, and rows are read back over a rolling 24h window the
    same way `edit_window_start` works — a calendar day would let the limit be
    doubled across midnight.

    ON DELETE CASCADE on the post would let a farmer reset his own counter by
    deleting the listing he just changed, so `post_id` is a plain integer with
    no foreign key. The ledger outlives the post it describes, which is the
    point of a ledger.
    """
    __tablename__ = "bazar_media_changes"

    id         = Column(Integer,  primary_key=True, index=True)
    users_id   = Column(Integer,  nullable=False, index=True)   # users.id — see BazarPost
    post_id    = Column(Integer,  nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)


class BazarLike(Base):
    __tablename__ = "bazar_likes"
    __table_args__ = (UniqueConstraint("post_id", "users_id", name="bazar_like_uidx"),)

    id         = Column(Integer,  primary_key=True, index=True)
    post_id    = Column(Integer,
                        ForeignKey("bazar_posts.id", ondelete="CASCADE",
                                   name="fk_bazar_likes_post_id"),
                        nullable=False, index=True)
    users_id   = Column(Integer,                       # users.id — see BazarPost
                        ForeignKey("users.id", ondelete="CASCADE",
                                   name="fk_bazar_likes_user_id"),
                        nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class BazarComment(Base):
    """Comments and price offers ('kind' distinguishes them) on a post."""
    __tablename__ = "bazar_comments"

    id           = Column(Integer,  primary_key=True, index=True)
    post_id      = Column(Integer,
                          ForeignKey("bazar_posts.id", ondelete="CASCADE",
                                     name="fk_bazar_comments_post_id"),
                          nullable=False, index=True)
    users_id     = Column(Integer,                     # users.id — see BazarPost
                          ForeignKey("users.id", ondelete="CASCADE",
                                     name="fk_bazar_comments_user_id"),
                          nullable=False, index=True)
    kind         = Column(String,   default="comment")  # "comment" | "offer"
    text         = Column(Text,     nullable=True)
    offer_amount = Column(Float,    nullable=True)      # set when kind == "offer"
    # A reply points at the comment it answers. Exactly ONE level deep — a
    # reply to a reply is stored against the same top-level parent, because a
    # thread that indents forever is unreadable on a 390px phone.
    parent_id    = Column(Integer,
                          ForeignKey("bazar_comments.id", ondelete="CASCADE",
                                     name="fk_bazar_comments_parent_id"),
                          nullable=True, index=True)
    likes_count  = Column(Integer,  default=0)
    created_at   = Column(DateTime, default=datetime.utcnow)


class BazarCommentLike(Base):
    """One row per (user, comment). The unique constraint is what makes a
    double-tap idempotent rather than a second like."""
    __tablename__ = "bazar_comment_likes"

    id         = Column(Integer, primary_key=True, index=True)
    comment_id = Column(Integer,
                        ForeignKey("bazar_comments.id", ondelete="CASCADE",
                                   name="fk_bazar_comment_likes_comment_id"),
                        nullable=False, index=True)
    users_id   = Column(Integer,                       # users.id — see BazarPost
                        ForeignKey("users.id", ondelete="CASCADE",
                                   name="fk_bazar_comment_likes_user_id"),
                        nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("comment_id", "users_id", name="uq_bazar_comment_like"),
    )


class SellerVerification(Base):
    """One farmer's membership in the blue tick, and the money behind it.

    The badge itself is still `users.seller_verified` — this table is the
    paperwork behind it, not a second source of truth. That split matters: the
    tick is read on every feed render and by share.py, and none of those want a
    join.

    THE TICK IS A PAID MEMBERSHIP (changed 2026-09-18). It used to mean
    "KrashiMitra checked this person by phone", and the fee bought that check.
    It no longer claims anything about the seller — it means he pays for
    KrashiMitra प्रीमियम, the same thing X's blue check means. So payment IS the
    grant: `record_payment()` sets the flag, because that is now the whole
    truth of the badge and no human review stands between the two.

    WHICH MOVES THE LEGAL GUARD, IT DOES NOT REMOVE IT. The old rule protected
    a claim about a person. The new rule protects the absence of one: nothing
    the site publishes may read the tick as verification, identity or a
    guarantee of the crop, the price or the deal. tests/test_seller_verification
    sweeps the user-facing copy for exactly that.

    `payment_claimed_at` is the farmer saying he sent the money, not the money
    arriving. A upi:// hand-off reports nothing back, so a claim only moves the
    row up the admin queue; a human who saw the bank credit writes `paid_at`.
    """
    __tablename__ = "seller_verifications"

    id          = Column(Integer, primary_key=True, index=True)
    user_id     = Column(Integer,
                         ForeignKey("users.id", ondelete="CASCADE",
                                    name="fk_seller_verifications_user_id"),
                         nullable=False, unique=True, index=True)
    # The thread tying a bank credit back to this row, exactly as a dealer's
    # slug does: it is the UPI `tr` reference AND the key in the /verify URL.
    ref         = Column(String, nullable=False, unique=True, index=True)
    # applied → paid → approved | rejected; approved → expired when the window
    # runs out. Never skips to approved without a human.
    status      = Column(String, default="applied", index=True)

    # What he says about himself. Checked on the call, never trusted on arrival.
    full_name   = Column(String, nullable=True)
    phone       = Column(String, nullable=True)
    village     = Column(String, nullable=True)
    district    = Column(String, nullable=True)
    state       = Column(String, nullable=True)
    id_kind     = Column(String, nullable=True)   # आधार / KCC / दुकान लाइसेंस …
    note        = Column(Text,   nullable=True)

    # Which term he bought: "m1" (1 month) or "m3" (3). NULL on rows written
    # before the price table existed, and seller_verify.plan() reads NULL as
    # the monthly plan — which is what every one of those rows actually was.
    plan        = Column(String, nullable=True)

    # Money. Only a human who saw the credit in the bank app writes these.
    fee_amount  = Column(Integer,  nullable=True)
    paid_at     = Column(DateTime, nullable=True)
    paid_ref    = Column(String,   nullable=True)
    refunded_at = Column(DateTime, nullable=True)
    # He says he sent it. Written from his own phone, so it grants nothing —
    # it only tells the admin queue which row to confirm first.
    payment_claimed_at = Column(DateTime, nullable=True)

    # The review. Only a human writes these too.
    reviewed_at   = Column(DateTime, nullable=True)
    reviewed_by   = Column(String,   nullable=True)
    reject_reason = Column(String,   nullable=True)

    # The badge window. An expiring tick keeps the claim current — a seller
    # checked once in 2026 is not still "verified" three years later — and it
    # is what creates the renewal conversation.
    approved_at = Column(DateTime, nullable=True)
    valid_until = Column(DateTime, nullable=True, index=True)

    created_at  = Column(DateTime, default=datetime.utcnow)
    updated_at  = Column(DateTime, default=datetime.utcnow)


class BazarFollow(Base):
    __tablename__ = "bazar_follows"
    __table_args__ = (UniqueConstraint("follower_id", "following_id", name="bazar_follow_uidx"),)

    id           = Column(Integer,  primary_key=True, index=True)
    follower_id  = Column(Integer,
                          ForeignKey("users.id", ondelete="CASCADE",
                                     name="fk_bazar_follows_follower_id"),
                          nullable=False, index=True)
    following_id = Column(Integer,
                          ForeignKey("users.id", ondelete="CASCADE",
                                     name="fk_bazar_follows_following_id"),
                          nullable=False, index=True)
    created_at   = Column(DateTime, default=datetime.utcnow)


class Order(Base):
    __tablename__ = "orders"
    __table_args__ = {"extend_existing": True}

    id            = Column(Integer,  primary_key=True, autoincrement=True)
    tracking_code = Column(String,   nullable=False, unique=True, index=True)
    # SET NULL, never CASCADE — a real transaction stays in the books even if the
    # account goes away; user_email/user_name below keep the row readable.
    user_id       = Column(Integer,
                           ForeignKey("users.id", ondelete="SET NULL",
                                      name="fk_orders_user_id"),
                           nullable=True, index=True)   # links to users.id (NULL for guests)
    user_email    = Column(String,   nullable=True)                # stored for easy lookup
    user_name     = Column(String,   nullable=True)                # stored for easy lookup
    session_id    = Column(String,   nullable=True, index=True)   # guest identifier
    is_guest      = Column(Boolean,  default=True)
    product_name  = Column(String,   nullable=False)
    product_id    = Column(Integer,  nullable=True)
    quantity      = Column(Integer,  default=1)
    unit_price    = Column(Float,    nullable=False)
    total         = Column(Float,    nullable=False)
    phone         = Column(String,   nullable=False)
    source        = Column(String,   default="shop")   # "shop" / "mandi" / "prebook"
    status        = Column(String,   default="Pending")  # Pending / Booked / Quoted / Purchased / Delivered
    created_at    = Column(DateTime, default=datetime.utcnow)

    # ── Pre-book (RFQ) fields ─────────────────────────────────
    # Farmer pre-books → owner sources a local dealer → sends a quote back (seen via the 🔔 bell)
    pincode       = Column(String,   nullable=True)   # farmer delivery pincode (demand map + dealer match)
    customer_name = Column(String,   nullable=True)   # name from the pre-book form
    quote_total   = Column(Float,    nullable=True)   # full quoted price incl. delivery + our commission
    delivery_info = Column(String,   nullable=True)   # dealer + delivery details sent to the farmer
    dealer_name   = Column(String,   nullable=True)   # local dealer fulfilling the order
    quote_note    = Column(String,   nullable=True)   # optional free-text note in the quote
    quoted_at     = Column(DateTime, nullable=True)   # when the quote was sent (drives the 🔔 badge)


# ── CROP APPEAL (बेचना/खरीदना है — intent captured on /bhav) ──

class CropAppeal(Base):
    """A "मुझे यह फसल बेचनी/खरीदनी है" appeal raised from a /bhav district page.

    The price pages answer *what is the rate* and then dead-end. This row is the
    farmer's (or trader's) next sentence — "I have 40 quintals of wheat in Hardoi,
    who will buy it?" — captured at the exact moment the intent exists.

    Login-gated (decided 2026-07-28; the first cut was open). An appeal is only
    worth acting on if we can get back to whoever raised it, and the reply lands
    in KrashiBook, which needs an account to exist. So every new row carries a
    user_id; routes/appeal.py enforces it with a 401, not just the UI.

    name + description are the required pair. Everything else is context copied
    off the page the appeal was raised from (crop, state, district), so a row is
    actionable on its own without reconstructing where it came from.

    phone is optional on purpose: making it mandatory would cost more appeals
    than the missing numbers are worth at this stage. For a signed-in farmer the
    client pre-fills it from his profile, so the common case still carries one.
    """
    __tablename__ = "crop_appeals"

    id          = Column(Integer,  primary_key=True, index=True)
    kind        = Column(String,   nullable=False, index=True)   # "sell" (बेचना है) | "buy" (खरीदना है)
    # The required pair.
    name        = Column(String,   nullable=False)
    description = Column(String,   nullable=False)               # pre-written in the panel, farmer edits
    phone       = Column(String,   nullable=True)                # optional; how the buyer/seller is reached
    # SET NULL, not CASCADE — same reasoning as Order: a lead we may have already
    # acted on stays in the books even if the account is deleted. `name` and
    # `phone` are stored on the row, so it stays readable without the account.
    user_id     = Column(Integer,
                         ForeignKey("users.id", ondelete="SET NULL",
                                    name="fk_crop_appeals_user_id"),
                         nullable=True, index=True)              # NULL only after the account is deleted
    # Context, copied from the page. Indexed on the two axes the buyer/dealer
    # directory will query by: "who wants to sell wheat in Hardoi".
    commodity   = Column(String,   nullable=False, index=True)
    state       = Column(String,   nullable=True)
    district    = Column(String,   nullable=True,  index=True)
    quantity    = Column(String,   nullable=True)                # free text ("40 क्विंटल") — farmers don't think in one unit
    page_url    = Column(String,   nullable=True)                # exact page the appeal came from
    status      = Column(String,   default="new", index=True)    # new / contacted / matched / closed
    created_at  = Column(DateTime, default=datetime.utcnow, index=True)


class AdminTask(Base):
    """One line of the owner's 31-Aug-2026 checklist (admin panel → Farmer Locator).

    Two kinds of row live here, told apart by `custom`:

    * **seeded** — the curated checklist in `data/deadline_checklist.json`. The
      JSON owns the wording, section, order and notes; this table owns nothing
      but `done`/`done_at`. So a row exists only once the task has been touched,
      and rewording a task in the JSON can never lose a tick, because the tick
      is keyed on the stable `slug`, not on the text.
    * **custom** — tasks the owner adds from the panel. These have no JSON
      counterpart, so the row carries its own title/section and is the only
      copy; deleting it is the only way it disappears.

    That asymmetry is the whole design: the file is the plan, the table is the
    progress, and neither can clobber the other.

    Writes here are the first thing to fail if the Neon compute flips read-only
    — see is_read_only_error(); routes/admin.py surfaces that as its own message
    rather than a generic 500, because "my checkbox won't tick" is otherwise an
    impossible symptom to diagnose.
    """
    __tablename__ = "admin_tasks"

    id         = Column(Integer,  primary_key=True, index=True)
    slug       = Column(String,   nullable=False, unique=True, index=True)  # JSON task id, or "mine-<n>" for custom
    done       = Column(Boolean,  default=False, nullable=False)
    done_at    = Column(DateTime, nullable=True)
    # Only meaningful for custom rows — seeded rows read these from the JSON.
    custom     = Column(Boolean,  default=False, nullable=False, index=True)
    title      = Column(String,   nullable=True)
    section    = Column(String,   nullable=True)   # section key the task belongs to
    note       = Column(String,   nullable=True)
    sort       = Column(Integer,  default=0)
    created_at = Column(DateTime, default=datetime.utcnow)


class Buyer(Base):
    """One खरीदार / डीलर listing behind /bhav/.../kharidar.

    **Why this is a table and not just data/buyers.json.** The JSON came first
    and still ships as the committed seed — services/buyers.py reads both and
    merges them. But the file cannot be the place new dealers land: Render's
    free plan has no persistent disk (see render.yaml — no `disk:` block), so
    anything written to data/buyers.json survives until the next deploy or
    dyno sleep and then silently reverts. A dealer signed up in a mandi on
    Tuesday would be gone by Thursday, and the failure looks like nothing at
    all — the page still renders, just without him.

    Same split as AdminTask, for the same reason: the file is the curated plan,
    the table is what changes at runtime, and neither clobbers the other. A row
    here whose `slug` matches a JSON id overrides it, so a seeded listing can be
    corrected from the admin panel without a deploy.

    **`slug`, not `id`, is the public identity.** /kharidar/go/<slug> and
    LeadClick.target_id both quote it, and LeadClick deliberately keeps no
    foreign key here (a listing may be dropped; its click history still has to
    read correctly). Stable across edits — renaming a firm keeps its stats.

    **active/verified are ours to set, never the dealer's.** Both default False
    and routes/dukanlisting.py cannot raise them: a public signup is a request to be
    listed, not a listing. `verified` is a claim we make to a farmer about a
    stranger's phone number, so it costs one real phone call — the rule
    data/buyers.json states in its own note, enforced here in the schema rather
    than in a convention someone has to remember.
    """
    __tablename__ = "buyers"

    id         = Column(Integer,  primary_key=True, index=True)
    slug       = Column(String,   nullable=False, unique=True, index=True)  # public id; JSON id for overrides
    # The gate. services/buyers.py::_usable() renders nothing without active +
    # name + district + a number, so a pending signup is invisible by default.
    active     = Column(Boolean,  default=False, nullable=False, index=True)
    verified   = Column(Boolean,  default=False, nullable=False)   # the blue tick — only after a call
    featured   = Column(Boolean,  default=False, nullable=False)   # the paid slot; sorts first
    name       = Column(String,   nullable=False)
    kind       = Column(String,   default="trader", nullable=False)  # trader|dealer|fpo|processor
    state      = Column(String,   nullable=True)
    district   = Column(String,   nullable=True,  index=True)      # the unit a listing is sold by
    market     = Column(String,   nullable=True)                   # mandi name, shown under the firm
    # Comma-separated crop slugs. Empty means "buys everything" — the common
    # case for an आढ़तिया — and services/buyers.py treats it as matching every
    # crop rather than none.
    commodities = Column(String,  nullable=True)
    phone      = Column(String,   nullable=True)
    whatsapp   = Column(String,   nullable=True)
    note       = Column(String,   nullable=True)
    # "admin" — the owner added it. "signup" — it arrived through the public
    # form and nobody has called yet. The admin panel queues on this.
    source     = Column(String,   default="admin", nullable=False, index=True)
    status     = Column(String,   default="new", index=True)   # new / called / listed / rejected
    since      = Column(String,   nullable=True)               # free text ("2019 से") — dealers don't think in dates
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # ── Outreach, i.e. the 31-Aug test itself ──
    # The dealer row IS the call-tracking row. A separate tracker (a sheet, a
    # second table) would need every name, number and district kept in sync with
    # this one, and the two would disagree on the day it mattered — mid-call.
    #
    # These columns answer the question deadline_checklist.json says decides a
    # failed test: did the market say no, or were the calls never made? That is
    # unreadable from `status` alone, because a listing that was never rung and
    # one that was rung and refused both sit at "not live".
    # Unindexed on purpose, unlike `district`/`active` above: those are filtered
    # on a farmer-facing render path, these are read only by the admin panel,
    # which loads every row anyway. It also keeps a freshly created table and an
    # ALTER-patched one identical — ADD COLUMN brings no index with it.
    called_at    = Column(DateTime, nullable=True)              # last call; NULL = never rung
    call_result  = Column(String,   nullable=True)              # see dealers.CALL_RESULTS
    call_count   = Column(Integer,  default=0, nullable=False)  # a no-answer is worth retrying, not forgetting
    # ── Money ──
    # Written by hand from the owner's bank app, never by a payment callback: a
    # upi:// link hands off to the dealer's own app and reports nothing back
    # (see services/upi.py). `paid_at` set is the only definition of paid we
    # have, and it means a human saw the money arrive.
    paid_at      = Column(DateTime, nullable=True)
    paid_amount  = Column(Integer,  nullable=True)              # whole rupees
    payment_ref  = Column(String,   nullable=True)              # UPI txn reference, typed from the statement
    paid_until   = Column(DateTime, nullable=True)              # end of the paid month — what "still paying" means
    # ── /dukanlisting: paid, login-gated, multi-district listings ──
    # NULL for every row created before this — the old anonymous /dukan/signup
    # and every admin-typed row have no account behind them. Set once, from the
    # authenticated user's id, never from client input (routes/dukanlisting.py stamps
    # it; _apply() copies whatever the route already decided, same as any other
    # field — there is nothing here for a dealer to forge).
    #
    # Rows sharing the same owner_user_id are one dealer's account: the district
    # picker can create several, one payment (services/dealers.py::record_payment)
    # renews all of them together, and services/buyers.py::for_bhav_panel groups
    # them by state to decide who gets a state-level Tier-3 slot.
    owner_user_id = Column(Integer,  nullable=True, index=True)
    # ── What he asked to buy ──
    # WHICH TIER HE REQUESTED, not what he was given. A signup is a request; the
    # placement that actually earns money is created later by the admin, on the
    # call, in services/placements.py. This column is the bridge between the two:
    # without it the owner picks up the phone not knowing whether he is quoting
    # ₹499 or ₹12,999, and the /dukanlisting price readout can only ever guess.
    #
    # "metered" (the self-serve form) or "custom" (hand-sold single page) — see
    # services/placements.py::PLANS. NULL on every row created before this and
    # on every admin-typed one; those read as metered, which is what they were.
    plan          = Column(String,   nullable=True)
    # WHICH CROP PAGES HE IS PAYING FOR, comma-separated slugs. This is half the
    # bill (₹50 each) and not a description of his trade — `commodities` above
    # is what he buys and sells, this is what he bought advertising on, and the
    # two are routinely different: a dealer who trades everything may only want
    # to appear on wheat. Charged once per account, so every row of one account
    # carries the same list; services/dealers.py::crops_of() is the only place
    # that assumption is turned back into a number.
    plan_crops    = Column(String,   nullable=True)
    # Which of the ≤3 Tier-3 bhav-panel slots this row holds for its state — 1/2/3
    # or NULL. Admin-only (see the `trusted` gate in _apply()), and deliberately
    # RETIRED, and deliberately not dropped. It held ONE rank for a whole
    # state, so a wheat dealer at rank 1 blocked a rice dealer who could
    # never have shared his page, and it could not express "district page
    # only" at all — which is the ₹199 product. DealerPlacement below
    # replaced it. Nothing reads this column now; it stays so a value the
    # old panel wrote is still recoverable.
    bhav_rank     = Column(Integer,  nullable=True)

    # ── Firm credentials ──
    # ADMIN-ONLY, every one of them. services/dealers.py::listing() hands these
    # to the panel; services/buyers.py::as_dict() deliberately does NOT carry
    # them, so nothing on a farmer-facing page can render one by accident.
    #
    # They exist to make `verified` mean something specific rather than "we rang
    # a number once". A khad-beej dealer is legally required to hold a fertilizer
    # /seed licence, so `license_no` is the single strongest thing we can check
    # about that kind — and the blue tick is a claim we make to a farmer about a
    # stranger, which is exactly the claim these back up.
    #
    # Nullable and unvalidated on purpose: a trader reading his GST number off a
    # certificate over a bad phone line is not a form-validation problem, and
    # refusing the row would lose the listing rather than improve the data.
    gstin       = Column(String, nullable=True)   # 15-char GSTIN, as read out
    license_no  = Column(String, nullable=True)   # fertilizer / seed / mandi licence
    email       = Column(String, nullable=True)   # receipts; rarely given
    address     = Column(String, nullable=True)   # shop address for the receipt

    # The dealer's own words about what he deals in — written by him on
    # /dukanlisting and shown to farmers on the kharidar page.
    #
    # This is NOT `note`, and the split is the point. `note` is the private call
    # log: services/dealers.py::log_call appends "[04 Aug] wants a discount" to
    # it after every call. `note` was also the field the public kharidar card
    # rendered, so every internal remark about a dealer's haggling was being
    # published to farmers under his own name. Separating them is what stops
    # that; the card now renders this column and `note` never leaves the panel.
    description = Column(String, nullable=True)


class Payment(Base):
    """Every rupee that came in (or went back out), one row per payment.

    APPEND-ONLY, on purpose. The per-feature tables (buyers, dukan_shops,
    rental_providers, seller_verifications, sponsors) each keep only their
    LATEST payment in paid_at/paid_amount, so a renewal overwrote the one
    before it and the history was gone. This table is the history — what a CA
    files the ITR and GST return from. A mistake is voided (voided_at + reason),
    never deleted or edited, so the record of what was keyed in survives.

    A refund is a row with a NEGATIVE amount, not an edit of the original.
    See services/ledger.py.
    """
    __tablename__ = "payments"

    id          = Column(Integer,  primary_key=True, index=True)
    received_at = Column(DateTime, nullable=False, index=True)   # when the money landed (UTC)
    amount      = Column(Integer,  nullable=False)               # whole rupees INTO THE BANK; negative = refund
    # Income tax the payer deducted and paid to the government on our behalf
    # (it shows in Form 26AS / AIS). Income = amount + tds; see ledger.gross().
    tds         = Column(Integer,  nullable=False, default=0, server_default="0")
    source      = Column(String,   nullable=False, index=True)   # ledger.SOURCES key
    source_key  = Column(String,   nullable=True,  index=True)   # slug / ref of the row it paid for
    payer       = Column(String,   nullable=True)                # who paid
    contact     = Column(String,   nullable=True)                # phone / email, admin-only
    ref         = Column(String,   nullable=True)                # UPI / UTR / bank reference
    method      = Column(String,   nullable=True)                # upi / bank / other
    note        = Column(Text,     nullable=True)
    origin      = Column(String,   default="live", nullable=False)  # live / manual / backfill
    voided_at   = Column(DateTime, nullable=True)
    void_reason = Column(String,   nullable=True)
    created_at  = Column(DateTime, default=datetime.utcnow, nullable=False)


class BazarReport(Base):
    """A reader's complaint about a कृषि बाज़ार post — the "रिपोर्ट करें" button.

    Krashi Bazar publishes what users write, which makes the site an
    intermediary under the IT Rules 2021: a complaint must be acknowledged
    within 24 hours and acted on within 15 days (unlawful content faster).
    This is the queue that makes that possible — the admin sees it under
    🚩 बाज़ार शिकायतें and the first report on a post emails the owner.
    One row per (post, reporter): reporting twice does not count twice.
    """
    __tablename__ = "bazar_reports"
    __table_args__ = (UniqueConstraint("post_id", "users_id", name="bazar_report_uidx"),)

    id         = Column(Integer,  primary_key=True, index=True)
    post_id    = Column(Integer,  nullable=False, index=True)   # no FK: the report outlives a removed post
    users_id   = Column(Integer,  nullable=False, index=True)   # reporter (users.id)
    reason     = Column(String,   nullable=False)
    note       = Column(Text,     nullable=True)
    status     = Column(String,   default="open", nullable=False, index=True)  # open | removed | dismissed
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    handled_at = Column(DateTime, nullable=True)


class AccountDeletion(Base):
    """One row per account its owner deleted — the proof, and the 180-day hold.

    A separate table ON PURPOSE: the deleted marker could have been a column on
    `users`, but users/user_profiles are the identity root (see the
    never-touch-users-tables rule) and a new table is the contained change. The
    users row itself stays — anonymised — so every FK in 13 tables keeps
    pointing at something and the gapless account numbers never renumber.

    reg_* hold what the person registered with, for 180 days, because the IT
    (Intermediary Guidelines) Rules 2021, r.3(1)(h), require an intermediary to
    keep registration details that long after an account is cancelled. Admin-
    only, and a daily sweep (services/account_delete.purge_expired) NULLs them
    at purge_after. What stays forever is only the date, how it was confirmed,
    the optional reason and the counts — proof the request was honoured.
    """
    __tablename__ = "account_deletions"

    id          = Column(Integer,  primary_key=True, index=True)
    users_id    = Column(Integer,  nullable=False, index=True)   # users.id (row kept, anonymised)
    account_no  = Column(Integer,  nullable=True)                # users.user_id at deletion
    deleted_at  = Column(DateTime, nullable=False, default=datetime.utcnow)
    verified_by = Column(String,   nullable=False)               # "password+otp" / "otp"
    reason      = Column(String,   nullable=True)
    erased      = Column(Text,     nullable=True)                # JSON counts, no personal data
    reg_name    = Column(String,   nullable=True)                # held 180 days, then NULL
    reg_email   = Column(String,   nullable=True)
    reg_phone   = Column(String,   nullable=True)
    purge_after = Column(DateTime, nullable=False, index=True)
    purged_at   = Column(DateTime, nullable=True)


class Sponsor(Base):
    """One site-wide sponsor — the brand tier sold on /sponsor.

    **A DIFFERENT PRODUCT FROM DealerPlacement.** That table sells one dealer a
    slot on one /bhav crop page and resolves overlaps by geographic
    specificity; this is one brand buying the whole site for one category.
    Merging them would let a ₹199 district listing and a ₹25,000 category
    partnership compete for the same render, and the cheaper one would
    sometimes win.

    **Why a table as well as data/sponsors.json** — the same reason as Buyer
    above: Render's free plan has no persistent disk, so a sponsor typed into
    the admin panel and written to the JSON would silently revert on the next
    deploy. The file stays the committed seed; this table is what changes at
    runtime; a row whose `slug` matches a JSON id overrides it.

    **`until` is the product, not a note.** services/sponsors.py refuses to
    render a row once it passes, because over-delivering is the failure mode
    that costs money here: a brand whose month ran out and whose logo is still
    up has no reason to send the next payment, and learns we do not track what
    we sold.

    **`category` is what exclusivity was sold on**, and two live sponsors may
    never share one — enforced in services/sponsors.py::active() and pinned by
    tests/test_sponsor.py. It is the thing that makes a site this size worth
    brand money, and it voids silently if it is ever allowed to double up.

    **paid_at is set by a human who saw the credit.** Same rule as every other
    money surface here: a upi:// hand-off reports nothing back, so nothing may
    infer payment from a tapped link.
    """
    __tablename__ = "sponsors"

    id         = Column(Integer, primary_key=True, index=True)
    slug       = Column(String,  nullable=False, unique=True, index=True)  # public id; /go/s/<slug>
    # The gate. services/sponsors.py renders nothing without active + name +
    # category + url + a future `until`, so a half-filled row stays invisible.
    active     = Column(Boolean, default=False, nullable=False, index=True)
    name       = Column(String,  nullable=False)
    category   = Column(String,  nullable=False, index=True)   # exclusivity key
    line       = Column(String,  nullable=True)                # brand's own one-liner
    url        = Column(String,  nullable=False)               # rel="nofollow sponsored"
    logo       = Column(String,  nullable=True)                # self-hosted path
    # "" / NULL means every section; otherwise a JSON list of path prefixes.
    sections   = Column(Text,    nullable=True)
    states     = Column(Text,    nullable=True)
    crops      = Column(Text,    nullable=True)
    since      = Column(String,  nullable=True)                # YYYY-MM-DD
    until      = Column(String,  nullable=True)                # YYYY-MM-DD; expiry is enforced
    amount     = Column(Integer, nullable=True)                # what they actually paid, ₹
    tier       = Column(String,  nullable=True)                # RATE_CARD id
    contact    = Column(String,  nullable=True)                # admin-only
    notes      = Column(Text,    nullable=True)                # admin-only
    paid_at    = Column(DateTime, nullable=True)               # only a human sets this
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow,
                        nullable=False)


class DealerProduct(Base):
    """One item a paying dealer sells, rendered as a product card on /bhav.

    This is what /dukanlisting is named after. A `Buyer` row answers "who buys
    here and how do I reach him"; this answers "what is he selling, and at what
    price" — the thing a farmer is actually scanning a listing for, and the
    reason a dealer pays to be on the page at all.

    SHAPE MATCHES THE SHOP ON PURPOSE. name_hi / name_en / price / mrp / unit_hi
    are the same fields backend/routes/product.py renders in `_hub_card()`, so a
    dealer's card and a KrashiMitra catalogue card are the same object to a
    farmer's eye — one design language, one discount calculation, no second
    visual vocabulary to maintain. `mrp` is what makes "20% off" possible and is
    optional: a trader quoting a loose rate has no MRP to strike through.

    ATTACHED TO THE ACCOUNT, NOT ONE DISTRICT. `owner_user_id` is copied from
    the Buyer at creation, so a dealer who pays for three districts types his
    catalogue once and it shows in all three. `buyer_slug` is kept as the
    fallback for admin-created rows, which have no account behind them.

    THE IMAGE LIVES HERE, not on the dealer. It is a picture of a 5kg seed bag,
    not of a firm. Stored in Postgres as a base64 WebP for the reason
    routes/profile.py already learned with avatars — Render's free tier wipes
    uploads/ on restart — and deferred() so the ~15KB blob never loads on a
    /bhav render; the card points at /dukanlisting/product-image/<id>.webp instead.
    """
    __tablename__ = "dealer_products"

    id         = Column(Integer, primary_key=True, index=True)
    buyer_slug = Column(String, nullable=False, index=True)
    # NULL for an admin-typed dealer; set for every /dukanlisting account.
    owner_user_id = Column(Integer, nullable=True, index=True)

    name_hi = Column(String, nullable=False)            # "गेहूं बीज HD-2967"
    name_en = Column(String, nullable=True)             # "Wheat Seeds HD-2967"
    price   = Column(Integer, nullable=False)           # whole rupees, ₹280
    mrp     = Column(Integer, nullable=True)            # struck through, ₹350
    unit_hi = Column(String, nullable=True)             # "5 kg बैग"
    # Free text, e.g. "बीज" / "खाद" — shown as the pill on the photo.
    badge   = Column(String, nullable=True)

    image_data = deferred(Column(Text, nullable=True))  # base64 WebP
    image_mime = Column(String, nullable=True)          # cheap presence flag

    # Dealers may list a product before we have called them; `active` is what
    # the render path checks, and it follows the parent listing's own gating.
    active     = Column(Boolean, default=True, nullable=False)
    sort_order = Column(Integer, default=0, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class DealerPlacement(Base):
    """One paid slot: this dealer, on this /bhav page, at this rank.

    **This is the thing that is actually sold.** A `Buyer` row says a shop
    exists and its subscription is current; that is eligibility, not placement.
    Being *shown* is a separate decision with a separate price:

        /bhav/{crop}/{state}/{district}   ₹199/month, +₹50 per extra district
        /bhav/{crop}/{state}             ₹999/month, +₹999 per extra state

    **Why a table and not `Buyer.bhav_rank`.** That column held one rank for a
    whole state, so giving a wheat dealer rank 1 took rank 1 from a rice dealer
    who could never have appeared on the same page — and it could not express
    "district page only" at all, which is the ₹199 product. One row per (page,
    rank) is the only shape that lets both products be sold at once.

    **`district_slug` is "" for a state page, never NULL.** Postgres treats
    NULLs as distinct in a UNIQUE constraint, so a nullable column would let
    two dealers both hold rank 1 on the same state page — the exact collision
    the constraint exists to prevent.

    **Placement never publishes anyone by itself.** The render path resolves
    each slug through services/buyers.py, which drops a dealer who is unpaid,
    unverified or hidden. A lapsed subscription therefore empties his slots
    without anything having to remember to clear this table.
    """
    __tablename__ = "dealer_placements"

    id            = Column(Integer, primary_key=True, index=True)
    buyer_slug    = Column(String,  nullable=False, index=True)   # Buyer.slug, the public id
    crop_slug     = Column(String,  nullable=False)               # "wheat", "gur-jaggery"
    state_slug    = Column(String,  nullable=False)               # "uttar-pradesh"
    district_slug = Column(String,  nullable=False, default="")   # "" = the state page
    rank          = Column(Integer, nullable=False)               # 1 (top) … 3
    # What was agreed for this slot, in whole rupees. A snapshot, not a lookup:
    # the list price will change and a dealer already on the wall keeps the
    # number he actually said yes to.
    price         = Column(Integer, nullable=True)
    created_at    = Column(DateTime, default=datetime.utcnow)
    updated_at    = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        # One holder per slot, and one slot per dealer per page. Both are
        # enforced here rather than only in the service, because "two dealers
        # at rank 1" is invisible until a farmer sees the page.
        UniqueConstraint("crop_slug", "state_slug", "district_slug", "rank",
                         name="uq_placement_slot"),
        UniqueConstraint("crop_slug", "state_slug", "district_slug", "buyer_slug",
                         name="uq_placement_one_per_dealer"),
        Index("ix_placement_page", "crop_slug", "state_slug", "district_slug"),
    )


class LeadClick(Base):
    """One outbound click on a link we could charge for.

    Two surfaces feed this table, told apart by `kind`: the किसान-सेवा offers on
    /bhav (`/go/<id>`, services/leads.py) and the खरीदार WhatsApp hops
    (`/kharidar/go/<id>`, services/buyers.py). Both were logger.info lines plus a
    GA4 event — Render rotates its logs and GA4 is a report someone has to
    remember to run, so the one number a dealer will actually be quoted ("this
    district sent you N enquiries last month") lived nowhere durable.

    The row is a snapshot, not a join: `label`, `category` and `district` are
    copied from the JSON config at click time. Offers and buyers are file-backed
    and hand-edited, so an id can be reworded or dropped entirely — history has
    to keep reading correctly after that, which a foreign key could not promise.

    Written from a background task that swallows every error (see
    services/lead_clicks.py). A farmer's redirect must never wait on Neon waking
    up, and must never break because the compute went read-only.
    """
    __tablename__ = "lead_clicks"

    id         = Column(Integer,  primary_key=True, index=True)
    kind       = Column(String,   nullable=False, index=True)   # "offer" | "buyer"
    target_id  = Column(String,   nullable=False, index=True)   # offer id / buyer id at click time
    label      = Column(String,   nullable=True)                # its title then, so a rename can't orphan the row
    category   = Column(String,   nullable=True,  index=True)   # offer category / buyer kind
    district   = Column(String,   nullable=True,  index=True)   # the unit a listing is sold by
    referer    = Column(String,   nullable=True)                # page the click came from
    created_at = Column(DateTime, default=datetime.utcnow, index=True)

    # The report is always "this kind, this month" — one index instead of an
    # index scan plus a filter on every admin panel load.
    __table_args__ = (Index("ix_lead_clicks_kind_created", "kind", "created_at"),)


# ── कृषि दुकान (/krashi_dukan) — the local shop directory ────
#
# A DIFFERENT BUSINESS FROM /dukanlisting, ON PURPOSE. Buyer/DealerProduct
# above sell an *advertisement* on a /bhav price page: the dealer pays to be
# seen next to a crop rate. These three tables are a *directory*: real shops
# near the farmer, their real stock, their real counter price. Nothing here
# touches /shop or /product either — that catalogue stays exactly as it is.
#
# The split that makes the whole section work is DukanCatalog (what a thing
# *is*) against DukanItem (what one shop charges for it). Merging them is what
# would turn twelve shops selling urea into twelve near-identical pages; kept
# apart, it is one page with twelve rows and price comparison is the feature.


class DukanCatalog(Base):
    """One canonical product — यूरिया 45kg, गेहूं बीज HD-2967.

    WE OWN THIS LIST, SHOPS DO NOT. A shop cannot invent "Urea 45 Kg Bag" as
    free text the way DealerProduct lets it, because then no two shops would
    ever group onto one page and /krashi_dukan/urea could not exist. The admin
    picks a catalogue row when entering a shop's stock, adding a new one only
    when the product genuinely is new.

    `slug` IS THE URL and therefore the join key — DukanItem points at it by
    string rather than by id so a row read straight out of the DB is already
    enough to build a link, and so re-seeding the catalogue can never silently
    re-point a shop's price at a different product.

    THE IMAGE HAS TWO SOURCES because the two ways it arrives are both real.
    `image_url` is for a file already committed under frontend/images (what
    shop.html's PRODUCTS array has always used); `image_data` is a base64 WebP
    for one typed in from the admin panel, stored in Postgres for the reason
    profile.py's avatars already learned — Render's free tier wipes uploads/ on
    restart. deferred() so the blob never loads on a listing render.
    """
    __tablename__ = "dukan_catalog"

    id       = Column(Integer, primary_key=True, index=True)
    slug     = Column(String,  nullable=False, unique=True, index=True)  # "urea", "wheat-seed-hd-2967"
    cat      = Column(String,  nullable=False, index=True)               # matches product.py's CAT_LABELS keys
    emoji    = Column(String,  nullable=True)                            # "🧪" — the card's leading glyph
    name_hi  = Column(String,  nullable=False)                           # "यूरिया खाद"
    name_en  = Column(String,  nullable=True)                            # "Urea Fertilizer"
    unit_hi  = Column(String,  nullable=True)                            # "45 kg बैग"
    desc_hi  = Column(Text,    nullable=True)

    image_url  = Column(String, nullable=True)                  # /images/... or an absolute URL
    image_data = deferred(Column(Text, nullable=True))          # base64 WebP, admin upload
    image_mime = Column(String, nullable=True)                  # cheap presence flag

    active     = Column(Boolean, default=True,  nullable=False, index=True)
    sort_order = Column(Integer, default=0,     nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class ShopProduct(Base):
    """One product on /product/<slug> — the KrashiMitra catalogue, editable.

    NOT DukanCatalog, on purpose. That table is the *shops'* price-comparison
    catalogue: a generic product a dukan lists its own rate against, with no
    price and no affiliate link of its own. This one is the /product family —
    an editorial estimate, an Amazon/Flipkart link, and a page that ranks for
    "<product> की कीमत". Same reason DukanShop copies Buyer rather than sharing
    it: one business must not surface inside the other because the columns
    happened to look alike.

    POSTGRES IS THE SOURCE OF TRUTH, shop.html IS THE BASELINE. Until now the
    catalogue existed only as a `const PRODUCTS = [...]` literal inside
    frontend/shop.html, so adding a product meant hand-editing a 94-entry JS
    array and shipping a deploy. Rows here are merged OVER that array by
    services/shop_catalog.py: a row whose slug matches replaces the committed
    entry, a row whose slug is new is an addition, and `active=False` hides one.
    Nothing is migrated and nothing is deleted — if this table is empty, or the
    database is asleep, /product renders exactly what it rendered before.

    THE IMAGE HAS TWO SOURCES, like DukanCatalog and for the same reason.
    `image_url` points at a file already committed under frontend/images (what
    PRODUCTS has always used); `image_data` is a base64 WebP typed in from the
    panel, in Postgres because Render's free tier wipes the disk on restart.
    That second path is what finally lets the wrong photos be fixed: 19 of the
    24 products the /bhav affiliate shelf can surface currently show a picture
    of a different product.

    NO `rating` COLUMN. PRODUCTS carries one and nothing renders it — a ⭐ score
    nobody ever collected is a claim, and tests/test_product_price_claims.py
    exists to keep it off these pages. A column would be an invitation.
    """
    __tablename__ = "shop_products"

    id   = Column(Integer, primary_key=True, index=True)
    slug = Column(String, nullable=False, unique=True, index=True)   # IS the URL
    cat  = Column(String, nullable=False, index=True)                # product.py CAT_LABELS key

    emoji       = Column(String, nullable=True)   # the card glyph — and the affiliate shelf's icon
    badge       = Column(String, nullable=True)   # "bestseller" | "organic" | "new-badge"
    badge_class = Column(String, nullable=True)

    name_hi = Column(String, nullable=False)
    name_en = Column(String, nullable=False)      # the slug is derived from this
    name_kn = Column(String, nullable=True)
    desc_hi = Column(Text,   nullable=True)
    desc_en = Column(Text,   nullable=True)
    desc_kn = Column(Text,   nullable=True)
    unit_hi = Column(String, nullable=True)
    unit_en = Column(String, nullable=True)
    unit_kn = Column(String, nullable=True)

    # An editorial estimate of what a local shop charges — explicitly NOT the
    # Amazon price, which is why the page prints "रेट किसका — दुकानदार का" and
    # why the affiliate shelf prints no rupee figure at all. Amazon's own price
    # may only be displayed live via their API, never hand-copied into a field.
    price = Column(Integer, nullable=True)
    mrp   = Column(Integer, nullable=True)

    image_url  = Column(String, nullable=True)
    image_data = deferred(Column(Text, nullable=True))    # base64 WebP, panel upload
    image_mime = Column(String, nullable=True)            # cheap presence flag

    affil_amazon   = Column(String, nullable=True)
    affil_flipkart = Column(String, nullable=True)

    active     = Column(Boolean, default=True, nullable=False, index=True)
    sort_order = Column(Integer, default=0,    nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class DukanShop(Base):
    """One physical shop in the directory.

    ONE SLOT PER SHOP, MANY ITEMS UNDER IT. There is deliberately no second row
    per district or per product: the shop is the account, and everything it
    sells hangs off `slug` in DukanItem. That is the difference from Buyer,
    where a dealer buying three districts genuinely owns three rows.

    THE COLUMN SET COPIES Buyer BECAUSE Buyer'S SURVIVED REAL DEALERS —
    verified/active/status, the called_at/call_count/call_result trio that the
    call sheet reads, and the paid_at/paid_amount/payment_ref/paid_until block
    that services/upi.py collects against. Copying rather than sharing keeps
    the two businesses from leaking into each other: a crop trader must never
    surface on a fertiliser page just because both live in `buyers`.

    `plan` IS SET BY THE ADMIN, NEVER BY THE SHOP. "season" is a flat fee for a
    season; "commission" is a percentage of what the farmer actually spends.
    Both buy exactly the same listing — same items, same photos, same position
    — because the moment paying moves a shop up the list, the price comparison
    stops being trustworthy and there is nothing left worth selling.

    `lat`/`lon` are the district centroid from services/district_geo.py unless
    someone types something better. They exist so the product page can rank
    shops by distance from the farmer, which is the *only* thing ranking is
    ever allowed to depend on.
    """
    __tablename__ = "dukan_shops"

    id            = Column(Integer, primary_key=True, index=True)
    slug          = Column(String,  nullable=False, unique=True, index=True)  # the URL segment
    name          = Column(String,  nullable=False)
    owner_user_id = Column(Integer, nullable=True, index=True)   # set if the owner ever gets a login

    state    = Column(String, nullable=True)
    district = Column(String, nullable=True, index=True)
    address  = Column(String, nullable=True)
    lat      = Column(Float,  nullable=True)
    lon      = Column(Float,  nullable=True)

    phone     = Column(String, nullable=True)
    whatsapp  = Column(String, nullable=True)
    # Mandatory in practice (services/krashi_dukan.py enforces it), nullable in
    # the schema so an older row can never block a migration. "Only a connector"
    # is a sound legal position and a worthless social one: if a listed shop
    # sells a fake input, we wear it in that district whatever the disclaimer
    # says. The licence number is the one cheap check that makes that unlikely,
    # and it is printed on the listing where the farmer can read it.
    license_no = Column(String, nullable=True)
    gstin      = Column(String, nullable=True)
    since      = Column(String, nullable=True)   # free text ("2016 से") — shopkeepers don't think in dates
    note       = Column(String, nullable=True)

    plan           = Column(String,  default="season", nullable=False)  # "season" | "commission"
    commission_pct = Column(Float,   nullable=True)                     # only meaningful when plan=="commission"
    # HOW LONG ONE PAYMENT BUYS, IN MONTHS. Per shop, not global, because the
    # length is part of what was agreed on the call — a shop that would not pay
    # for a season will often pay for a month, and one that trusts us takes the
    # year. It is the default `record_payment` extends by, so a renewal never
    # has to re-litigate the term; the admin may still override it per payment.
    # A commission shop has one too: the percentage says what is owed, this says
    # how long the listing survives without a settlement.
    plan_months    = Column(Integer, default=3, nullable=False)

    verified = Column(Boolean, default=False, nullable=False)            # only after a call
    active   = Column(Boolean, default=False, nullable=False, index=True)  # what the render path checks
    status   = Column(String,  default="new",  nullable=False, index=True) # new/called/listed/rejected

    called_at   = Column(DateTime, nullable=True)
    call_count  = Column(Integer,  default=0, nullable=False)
    call_result = Column(String,   nullable=True)

    paid_at     = Column(DateTime, nullable=True)
    paid_amount = Column(Integer,  nullable=True)     # whole rupees
    payment_ref = Column(String,   nullable=True)     # UPI txn ref, typed from the statement
    paid_until  = Column(DateTime, nullable=True)     # end of the paid season

    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class DukanItem(Base):
    """One shop's price for one catalogue product.

    `(shop_slug, product_slug)` IS UNIQUE. A shop quoting urea twice is a typo,
    not a second offer, and the product page would render it as two rows from
    the same counter at different prices — which reads as a bug to the one
    person the page exists for.

    `price` IS THE COUNTER PRICE, not ours. We never mark it up, never take a
    cut inside it, and never show a number the shop would not honour. `mrp` is
    optional because a shop quoting a loose rate has no MRP to strike through
    — same reasoning as DealerProduct.mrp.

    `active` is checked on every render alongside the parent shop's own gating,
    so a shop going unpaid or unverified empties its rows without anything
    having to remember to walk this table.
    """
    __tablename__ = "dukan_items"

    id           = Column(Integer, primary_key=True, index=True)
    shop_slug    = Column(String,  nullable=False, index=True)   # DukanShop.slug
    product_slug = Column(String,  nullable=False, index=True)   # DukanCatalog.slug

    price        = Column(Integer, nullable=False)   # whole rupees, what the farmer pays at the counter
    mrp          = Column(Integer, nullable=True)    # struck through when higher than price
    unit_hi      = Column(String,  nullable=True)    # overrides the catalogue unit when this shop sells another size
    in_stock     = Column(Boolean, default=True,  nullable=False)
    active       = Column(Boolean, default=True,  nullable=False, index=True)
    note         = Column(String,  nullable=True)    # "बोरी पर ₹20 कम, 10 बोरी से ऊपर"
    sort_order   = Column(Integer, default=0, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("shop_slug", "product_slug", name="dukan_item_uidx"),
        # Every product page runs exactly this filter: "active rows for this
        # product". One index instead of a scan plus a filter per render.
        Index("ix_dukan_items_product_active", "product_slug", "active"),
    )


class RentalProvider(Base):
    """One machine owner, CHC or FPO that hires equipment out — /rental's supply.

    THE COLUMN SET COPIES DukanShop BECAUSE DukanShop'S SURVIVED REAL SHOPS —
    verified/active/status, the called_at/call_count/call_result trio the call
    sheet reads, and the paid_at/paid_amount/payment_ref/paid_until block that
    services/upi.py collects against. Copying rather than sharing keeps the two
    businesses from leaking into each other: a fertiliser shop must never
    surface on a tractor-hire page because both happen to be "listings".

    NO LICENCE COLUMN, unlike DukanShop. A fertiliser shop needs one because
    selling a fake input is the risk that licence check exists to price. Hiring
    a tractor out needs no licence in any state, so demanding one would exclude
    every genuine owner and prove nothing. `verified` — a human rang the number
    — is the trust signal this directory actually has.

    `lat`/`lon` are the district centroid from services/district_geo.py unless
    someone types something better. They exist so the equipment page can rank
    owners by distance from the farmer, which is the *only* thing ranking is
    ever allowed to depend on.
    """
    __tablename__ = "rental_providers"

    id            = Column(Integer, primary_key=True, index=True)
    slug          = Column(String,  nullable=False, unique=True, index=True)
    name          = Column(String,  nullable=False)
    owner_user_id = Column(Integer, nullable=True, index=True)

    # What kind of supplier this is. It is shown to the farmer because it
    # changes what he should expect: a government CHC has published rates and a
    # counter, a neighbour with a tractor has neither.
    kind     = Column(String, default="owner", nullable=False)  # owner | chc | fpo | dealer

    state    = Column(String, nullable=True)
    district = Column(String, nullable=True, index=True)
    address  = Column(String, nullable=True)
    lat      = Column(Float,  nullable=True)
    lon      = Column(Float,  nullable=True)

    phone     = Column(String, nullable=True)
    whatsapp  = Column(String, nullable=True)
    since     = Column(String, nullable=True)   # free text ("2016 से")
    note      = Column(String, nullable=True)

    plan           = Column(String,  default="season", nullable=False)
    commission_pct = Column(Float,   nullable=True)
    plan_months    = Column(Integer, default=3, nullable=False)

    verified = Column(Boolean, default=False, nullable=False)
    active   = Column(Boolean, default=False, nullable=False, index=True)
    status   = Column(String,  default="new",  nullable=False, index=True)

    called_at   = Column(DateTime, nullable=True)
    call_count  = Column(Integer,  default=0, nullable=False)
    call_result = Column(String,   nullable=True)

    paid_at     = Column(DateTime, nullable=True)
    paid_amount = Column(Integer,  nullable=True)
    payment_ref = Column(String,   nullable=True)
    paid_until  = Column(DateTime, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class RentalListing(Base):
    """One owner's hire rate for one machine.

    `(provider_slug, equipment_slug)` IS UNIQUE, for DukanItem's reason: an
    owner quoting a tractor twice is a typo, and the page would render it as
    two rows from the same yard at different rates.

    `equipment_slug` POINTS AT THE JSON REGISTRY, NOT A TABLE. The equipment
    catalogue lives in backend/data/rental_equipment.json because those rows
    are editorial — a machine carries a summary, a "क्या जाँचें" checklist and
    tips, which are content to be written, not data to be typed into a form.
    That is the one deliberate difference from DukanItem→DukanCatalog, and it
    means services/rental.py validates the slug against the registry on write.

    `rate` IS THE OWNER'S RATE, not ours. We never mark it up and never take a
    cut inside it. `rate_unit_hi` travels with it always: "₹1800" is a
    different deal per hour than per acre, and the registry's own ranges are
    quoted in whichever unit that machine is normally hired by.

    `with_operator` / `fuel_included` are the two terms every hire argument is
    actually about — the tractor page's own checklist opens with "किराये में
    डीज़ल शामिल है या नहीं — यही सबसे बड़ा झगड़ा है". Storing them as flags
    rather than leaving them to free text is what makes two quotes comparable.
    """
    __tablename__ = "rental_listings"

    id             = Column(Integer, primary_key=True, index=True)
    provider_slug  = Column(String,  nullable=False, index=True)   # RentalProvider.slug
    equipment_slug = Column(String,  nullable=False, index=True)   # rental_equipment.json slug

    rate          = Column(Integer, nullable=False)   # whole rupees
    rate_unit_hi  = Column(String,  nullable=False)   # "प्रति घंटा" / "प्रति एकड़"
    min_charge    = Column(Integer, nullable=True)    # minimum booking, e.g. 2 घंटे worth
    with_operator = Column(Boolean, default=True,  nullable=False)
    fuel_included = Column(Boolean, default=False, nullable=False)
    available     = Column(Boolean, default=True,  nullable=False)  # free right now?
    active        = Column(Boolean, default=True,  nullable=False, index=True)
    note          = Column(String,  nullable=True)
    sort_order    = Column(Integer, default=0, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("provider_slug", "equipment_slug", name="rental_listing_uidx"),
        # Every equipment page runs exactly this filter.
        Index("ix_rental_listings_equipment_active", "equipment_slug", "active"),
    )


class PublishedArticle(Base):
    """An article written in the admin panel instead of committed to git.

    THE ROW IS THE ORIGINAL, THE FILE IS A COPY. frontend/articles/<slug>.html
    is what every reader and every crawler actually gets, and it is also the
    first thing Render throws away: the free tier replaces the filesystem with
    a fresh checkout on each restart. So the page is re-laid from this table at
    boot (services/article_publish.py::restore_all), for the same reason
    profile avatars stopped living in uploads/ and moved into Postgres.

    `payload` IS THE SOURCE, `html` IS THE LAST GOOD RENDER. Keeping the short
    authoring payload means an admin article picks up a change to the shared
    page shell on its next render, exactly like the committed ones do when
    tools/article_builder.py --all runs. Keeping the rendered HTML as well
    means a page that fails to re-render serves its previous self instead of
    404ing — one release out of date beats gone.

    The image is base64 WebP in two cuts, 1200×675 and 480×270, matching what
    tools/fetch_article_images.py writes so /articles/meta's card-cut lookup
    finds the small one. deferred() so listing the panel never drags the blobs
    across the wire.

    `problems` records what the builder's validator complained about when a
    page was published with force. A forced page is allowed; a silently forced
    page is not.
    """
    __tablename__ = "published_articles"

    id   = Column(Integer, primary_key=True, index=True)
    slug = Column(String, nullable=False, unique=True, index=True)  # the URL segment, lowercase

    title      = Column(String, nullable=True)
    cat        = Column(String, nullable=True, index=True)   # a filter chip on /articles/
    word_count = Column(Integer, nullable=True)

    payload = deferred(Column(Text, nullable=True))   # JSON — what the panel submitted
    html    = deferred(Column(Text, nullable=True))   # last successfully rendered page

    image_data      = deferred(Column(Text, nullable=True))   # base64 WebP 1200×675
    image_card_data = deferred(Column(Text, nullable=True))   # base64 WebP 480×270
    image_mime      = Column(String, nullable=True)           # cheap presence flag

    status   = Column(String, default="live", nullable=False, index=True)  # "live" | "draft"
    problems = deferred(Column(Text, nullable=True))          # JSON list, set when force-published

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# ── DB Helpers ───────────────────────────────────────────────

_TABLE_RENAMES = [
    ("user_crops", "crop_calendar"),
]


def _ensure_table_renames():
    """Pick up table renames on an existing Neon DB without losing data.

    Must run before create_all(): if the old name still exists and the new
    one doesn't, RENAME *is* the migration — it carries over every row,
    index and constraint. No-op on every startup after the first, and a
    no-op on a brand-new DB (create_all() just creates the new name).
    """
    if engine.dialect.name != "postgresql":
        return
    with engine.begin() as conn:
        for old, new in _TABLE_RENAMES:
            old_exists = conn.execute(text("SELECT to_regclass(:t)"), {"t": f"public.{old}"}).scalar()
            new_exists = conn.execute(text("SELECT to_regclass(:t)"), {"t": f"public.{new}"}).scalar()
            if old_exists and not new_exists:
                conn.execute(text(f'ALTER TABLE "{old}" RENAME TO "{new}"'))
                log.info(f"🔤 renamed table {old} → {new}")
            elif old_exists and new_exists:
                # A reload can race this: create_all() sees the model's new
                # __tablename__ and creates it fresh before this function ever
                # runs, leaving the old table stranded alongside it. Only safe
                # to clean up automatically when the leftover is empty — a
                # non-empty one needs a human to decide how to merge it.
                old_count = conn.execute(text(f'SELECT count(*) FROM "{old}"')).scalar()
                if old_count == 0:
                    conn.execute(text(f'DROP TABLE "{old}"'))
                    log.info(f"🧹 dropped empty leftover table {old} (already renamed to {new})")
                else:
                    log.warning(f"⚠️  both {old} and {new} exist and {old} has {old_count} row(s) — needs manual merge")


# The guard behind trg_profile_requires_verified_user, kept out here because
# _ensure_postgres_columns() has to install it TWICE in one boot: once before
# the one-time account-number conversion, which needs a guard that already
# reads user_id as an account number, and once at its own step 4 where the
# whole 1:1 rule is declared. One definition, so the two can never drift.
_PROFILE_GUARD_FN = """
    CREATE OR REPLACE FUNCTION profile_requires_verified_user() RETURNS trigger AS $$
    BEGIN
        IF NEW.user_id IS NULL THEN
            RAISE EXCEPTION
                'user_profiles.user_id cannot be NULL — a profile must belong to an account';
        END IF;
        IF NOT EXISTS (
            SELECT 1 FROM users u WHERE u.user_id = NEW.user_id AND u.is_verified
        ) THEN
            RAISE EXCEPTION
                'account number % has no verified users row — user_profiles rows exist only for verified accounts',
                NEW.user_id;
        END IF;
        -- INSERT only. The compaction pass drives its renumber from
        -- users.user_id and lets ON UPDATE CASCADE carry it down here,
        -- which unavoidably lands user_id before id catches up; that
        -- transient mismatch is repaired two statements later.
        IF TG_OP = 'INSERT' AND NEW.id <> NEW.user_id THEN
            RAISE EXCEPTION
                'user_profiles.id (%) must equal user_id (%) — the account number is one number in two columns',
                NEW.id, NEW.user_id;
        END IF;

        IF TG_OP = 'INSERT'
           AND EXISTS (SELECT 1 FROM user_profiles WHERE user_id = NEW.user_id) THEN
            RAISE EXCEPTION
                'users.id % already has a user_profiles row — UPDATE it instead of inserting a second (caller must db.flush() before it checks; SessionLocal has autoflush=False)',
                NEW.user_id;
        END IF;

        RETURN NEW;
    END;
    $$ LANGUAGE plpgsql;
"""


def _ensure_postgres_columns():
    """Add columns that older Neon tables may be missing."""
    if engine.dialect.name != "postgresql":
        return

    # ── bazar_*.user_id → users_id (2026-09-16) ──────────────
    # Every one of these columns holds a users.id, but "user_id" reads in THIS
    # schema as the account number (users.user_id) — a genuinely different number
    # for the same person: bazar post 8 carries 113 here while its author's
    # account number is 102. The name was the entire defect. No value changes,
    # and RENAME COLUMN carries the FK, indexes and NOT NULL across untouched.
    #
    # Runs before schema_patches below so the add-column pass can never see the
    # old name and helpfully re-add it as an empty duplicate.
    #
    # Guarded on BOTH sides — old present AND new absent — so it no-ops on every
    # later startup, and never fires on a fresh DB where create_all() already
    # emitted the column under the new name.
    #
    # `users` and `user_profiles` are deliberately NOT in this list. Their
    # user_id column IS the account number, so it is named correctly, and those
    # two tables are the identity root that 13 others hang off.
    with engine.begin() as conn:
        for _t in ("bazar_posts", "bazar_likes", "bazar_comments",
                   "bazar_comment_likes"):
            conn.execute(text(f"""
                DO $$
                BEGIN
                    IF EXISTS (SELECT 1 FROM information_schema.columns
                                WHERE table_schema = 'public'
                                  AND table_name   = '{_t}'
                                  AND column_name  = 'user_id')
                   AND NOT EXISTS (SELECT 1 FROM information_schema.columns
                                WHERE table_schema = 'public'
                                  AND table_name   = '{_t}'
                                  AND column_name  = 'users_id')
                    THEN
                        ALTER TABLE {_t} RENAME COLUMN user_id TO users_id;
                    END IF;
                END $$;
            """))

    schema_patches = {
        "users": [
            ("user_id", "INTEGER"),
            ("hashed_password", "VARCHAR"),
            ("is_verified", "BOOLEAN DEFAULT FALSE"),
            ("otp", "VARCHAR"),
            ("otp_expiry", "TIMESTAMP"),
            ("preferred_language", "VARCHAR DEFAULT 'hindi'"),
            ("auth_provider", "VARCHAR DEFAULT 'email'"),
            ("google_id",     "VARCHAR"),
            ("village", "VARCHAR"),
            ("district", "VARCHAR"),
            ("primary_crop", "VARCHAR DEFAULT 'Sugarcane'"),
            # avatar_url intentionally omitted — profile pic lives only on
            # user_profiles now; the old users.avatar_url column is dropped below
            ("seller_verified", "BOOLEAN DEFAULT FALSE"),
            ("created_at", "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"),
        ],
        "user_profiles": [
            ("user_id",              "INTEGER"),
            # Personal
            ("phone_number",         "VARCHAR"),
            ("whatsapp_number",      "VARCHAR"),
            ("occupation",           "VARCHAR"),
            ("farming_experience",   "VARCHAR"),
            ("avatar_url",           "VARCHAR"),
            # Added 2026-09-14 with the rename cooldown. NULL on every existing
            # row says "never renamed", which starts everyone with a free change
            # rather than locking out an account for a rename it never made.
            ("name_changed_at",      "TIMESTAMP"),
            # Location
            ("state",                "VARCHAR"),
            ("district",             "VARCHAR"),
            ("tehsil",               "VARCHAR"),
            ("village",              "VARCHAR"),
            ("pin_code",             "VARCHAR"),
            ("nearest_mandi",        "VARCHAR"),
            # Auto-detected device location (see UserProfile model)
            ("geo_lat",              "FLOAT"),
            ("geo_lon",              "FLOAT"),
            ("geo_location",         "VARCHAR"),
            ("geo_updated_at",       "TIMESTAMP"),
            # Farm — farm_size/farm_size_unit retired 2026-10-24, see _RETIREMENTS
            # Equipment
            # Crops
            ("primary_crop",         "VARCHAR DEFAULT 'Sugarcane'"),
            ("crops_grown",          "VARCHAR"),
            ("farming_type",         "VARCHAR"),
            # Schemes
            # Preferences
            ("language",             "VARCHAR DEFAULT 'hindi'"),
            # Notifications
            ("notif_weather",        "BOOLEAN DEFAULT FALSE"),
            ("notif_mandi",          "BOOLEAN DEFAULT FALSE"),
            ("notif_scheme",         "BOOLEAN DEFAULT FALSE"),
            ("notif_pest",           "BOOLEAN DEFAULT FALSE"),
            ("notif_tips",           "BOOLEAN DEFAULT FALSE"),
            ("notif_none",           "BOOLEAN DEFAULT FALSE"),
            ("created_at",           "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"),
            ("updated_at",           "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"),
        ],
        "weather_cache": [
            ("city", "VARCHAR"),
            ("state", "VARCHAR DEFAULT 'Uttar Pradesh'"),
            ("temperature", "FLOAT"),
            ("feels_like", "FLOAT"),
            ("humidity", "INTEGER"),
            ("wind_speed", "FLOAT"),
            ("rainfall", "FLOAT DEFAULT 0"),
            ("weather_condition", "TEXT"),
            ("icon_url", "VARCHAR"),
            ("farming_tip", "TEXT"),
            ("fetched_at", "TIMESTAMP"),
            ("updated_at", "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"),
            ("is_stale", "BOOLEAN DEFAULT FALSE"),
        ],
        "chat_history": [
            ("user_id", "INTEGER"),
            ("crop", "VARCHAR"),
            ("district", "VARCHAR"),
            ("language", "VARCHAR DEFAULT 'english'"),
            ("created_at", "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"),
        ],
        "mandi_prices": [
            ("state", "VARCHAR"),
            ("commodity", "VARCHAR"),
            ("district", "VARCHAR"),
            ("market", "VARCHAR"),
            ("variety", "VARCHAR"),
            ("grade", "VARCHAR"),
            ("min_price", "VARCHAR"),
            ("max_price", "VARCHAR"),
            ("modal_price", "VARCHAR"),
            ("prev_modal_price", "VARCHAR"),
            ("change_pct", "FLOAT"),
            ("spark", "VARCHAR"),
            ("arrival_date", "VARCHAR"),
            ("fetched_at", "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"),
        ],
        "mandi_price_history": [
            ("state", "VARCHAR"),
            ("district", "VARCHAR"),
            ("market", "VARCHAR"),
            ("commodity", "VARCHAR"),
            ("variety", "VARCHAR"),
            ("grade", "VARCHAR"),
            ("min_price", "VARCHAR"),
            ("max_price", "VARCHAR"),
            ("modal_price", "VARCHAR"),
            ("arrival_date", "VARCHAR"),
            ("arrival_dt", "DATE"),
            ("group_key", "VARCHAR"),
            ("row_key", "VARCHAR"),
            ("fetched_at", "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"),
        ],
        "crop_calendar": [
            ("user_id", "INTEGER"),
            ("crop_key", "VARCHAR"),
            ("sowing_date", "DATE"),
            ("area", "VARCHAR"),
            ("area_unit", "VARCHAR DEFAULT 'acres'"),
            ("status", "VARCHAR DEFAULT 'active'"),
            ("created_at", "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"),
            ("updated_at", "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"),
        ],
        "sync_log": [
            ("source", "VARCHAR"),
            ("status", "VARCHAR"),
            ("rows", "INTEGER DEFAULT 0"),
            ("detail", "VARCHAR"),
            ("duration_ms", "INTEGER"),
            ("started_at", "TIMESTAMP"),
            ("finished_at", "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"),
        ],
        "carts": [
            ("id", "INTEGER"),
            ("user_id", "INTEGER"),
            ("product_id", "INTEGER"),
            ("quantity", "INTEGER DEFAULT 1"),
            ("updated_at", "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"),
            ("session_id", "VARCHAR"),
        ],
        "orders": [
            ("tracking_code", "VARCHAR NOT NULL"),
            ("user_id", "INTEGER"),
            ("user_email", "VARCHAR"),
            ("user_name", "VARCHAR"),
            ("session_id", "VARCHAR"),
            ("is_guest", "BOOLEAN DEFAULT TRUE"),
            ("product_name", "VARCHAR NOT NULL"),
            ("product_id", "INTEGER"),
            ("quantity", "INTEGER DEFAULT 1"),
            ("unit_price", "FLOAT"),
            ("total", "FLOAT"),
            ("phone", "VARCHAR"),
            ("source", "VARCHAR DEFAULT 'shop'"),
            ("status", "VARCHAR DEFAULT 'Pending'"),
            ("created_at", "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"),
            ("pincode", "VARCHAR"),
            ("customer_name", "VARCHAR"),
            ("quote_total", "FLOAT"),
            ("delivery_info", "VARCHAR"),
            ("dealer_name", "VARCHAR"),
            ("quote_note", "VARCHAR"),
            ("quoted_at", "TIMESTAMP"),
        ],
        # 🔔 mandi alerts moved from device-scoped to account-scoped when the
        # login gate went in — existing rows keep user_id NULL and are still
        # delivered to their original device.
        "push_subscriptions": [
            ("user_id", "INTEGER"),
        ],
        "mandi_alerts": [
            ("user_id", "INTEGER"),
            ("user_name", "VARCHAR"),
        ],
        # Structured place/crop so /bhav can serve a district slice of the Bazar
        # feed. Nullable on purpose: every row written before 2026-07-28 has only
        # the free-text `location`, and backfilling it would mean guessing which
        # comma-separated part was the district.
        "bazar_posts": [
            ("state", "VARCHAR"),
            ("district", "VARCHAR"),
            ("crop_slug", "VARCHAR"),
            ("source", "VARCHAR"),
            # Added 2026-09-14 with the edit endpoint. edit_count DEFAULTs to 0
            # because a row written before today has genuinely never been
            # edited; updated_at and edit_window_start stay NULL for the same
            # reason — a backfilled timestamp would claim an edit happened.
            ("updated_at",        "TIMESTAMP"),
            ("edit_count",        "INTEGER DEFAULT 0"),
            ("edit_window_start", "TIMESTAMP"),
            # Added 2026-09-17 with the composer's location block. NULL on every
            # existing row is the honest answer — those listings were posted
            # with no way to say where the crop was.
            ("village",           "VARCHAR"),
            ("lat",               "FLOAT"),
            ("lon",               "FLOAT"),
        ],
        # Added 2026-09-15 with replies and comment likes. parent_id stays NULL
        # on every existing row, which is correct — they are all top-level — and
        # likes_count DEFAULTs to 0 rather than NULL so the counter can be
        # incremented without a coalesce at every call site.
        "bazar_comments": [
            ("parent_id",   "INTEGER"),
            ("likes_count", "INTEGER DEFAULT 0"),
        ],
        # Outreach + payment tracking, added 2026-08-03. The `buyers` table
        # itself predates this by days, so create_all() already made it without
        # these — and create_all() never alters an existing table. Nullable on
        # purpose: a row written before today was genuinely never rung, and
        # NULL says that honestly where a 0/false would claim a call happened.
        "buyers": [
            ("called_at",   "TIMESTAMP"),
            ("call_result", "VARCHAR"),
            ("call_count",  "INTEGER DEFAULT 0"),
            ("paid_at",     "TIMESTAMP"),
            ("paid_amount", "INTEGER"),
            ("payment_ref", "VARCHAR"),
            ("paid_until",  "TIMESTAMP"),
            ("owner_user_id", "INTEGER"),
            ("bhav_rank",     "INTEGER"),
            ("gstin",         "VARCHAR"),
            ("license_no",    "VARCHAR"),
            ("email",         "VARCHAR"),
            ("address",       "VARCHAR"),
            ("description",   "VARCHAR"),
            # Added 2026-08-08 with the five-tier rate card. NULL says "this row
            # was never a plan request" honestly, which is true of every
            # admin-typed listing and everything created before that date —
            # defaulting them to the cheapest tier would invent a request the
            # dealer never made and put a wrong number in front of the caller.
            ("plan",          "VARCHAR"),
            ("plan_crops",    "VARCHAR"),
        ],
        # Added 2026-08-23 with the plan-validity control. Every dukan_shops row
        # written before it was implicitly on the 3-month season, so the DEFAULT
        # backfills the truth rather than inventing a term nobody agreed to.
        "dukan_shops": [
            ("plan_months", "INTEGER DEFAULT 3"),
        ],
        # Added 2026-09-18 with the paid-membership tick. NULL on every existing
        # row is the truth: nobody had a "I have sent the money" button to press
        # before this, so no historical application ever made that claim.
        "seller_verifications": [
            ("payment_claimed_at", "TIMESTAMP"),
            ("plan",               "VARCHAR"),
        ],
        # Added 2026-09-26: TDS a payer deducted. Existing rows get 0 because
        # TDS was never asked for before; if one of them did have TDS, void it
        # and enter it again with the TDS filled in.
        "payments": [
            ("tds", "INTEGER NOT NULL DEFAULT 0"),
        ],
        # Added 2026-12-22: NULL on old rows, whose author was never recorded.
        "news_comments": [
            ("users_id", "INTEGER"),
        ],
    }

    with engine.begin() as conn:
        for table_name, columns in schema_patches.items():
            for column_name, column_type in columns:
                conn.execute(text(
                    f'ALTER TABLE "{table_name}" '
                    f'ADD COLUMN IF NOT EXISTS "{column_name}" {column_type}'
                ))

        # ADD COLUMN brings no index with it, and the kharidar page filters on
        # all three at once on a server-rendered request — one composite index
        # rather than three single-column ones, in the order the query narrows.
        conn.execute(text(
            'CREATE INDEX IF NOT EXISTS ix_bazar_posts_place '
            'ON bazar_posts (crop_slug, state, district, status)'
        ))

        # Same reason: dealers.for_owner() and the admin panel's per-account
        # grouping both filter buyers by owner_user_id.
        conn.execute(text(
            'CREATE INDEX IF NOT EXISTS ix_buyers_owner_user_id '
            'ON buyers (owner_user_id)'
        ))
        conn.execute(text(
            'CREATE INDEX IF NOT EXISTS ix_news_comments_users_id '
            'ON news_comments (users_id)'
        ))

        conn.execute(text("""
            CREATE SEQUENCE IF NOT EXISTS carts_id_seq OWNED BY carts.id;
            ALTER TABLE carts ALTER COLUMN id SET DEFAULT nextval('carts_id_seq');
            UPDATE carts SET id = nextval('carts_id_seq') WHERE id IS NULL;
            ALTER TABLE carts ALTER COLUMN id SET NOT NULL;
        """))
        conn.execute(text("""
            DO $$
            DECLARE
                pk_name text;
                pk_cols text[];
            BEGIN
                SELECT c.conname, array_agg(a.attname ORDER BY u.ordinality)
                INTO pk_name, pk_cols
                FROM pg_constraint c
                JOIN unnest(c.conkey) WITH ORDINALITY AS u(attnum, ordinality) ON true
                JOIN pg_attribute a
                  ON a.attrelid = c.conrelid
                 AND a.attnum = u.attnum
                WHERE c.conrelid = 'carts'::regclass
                  AND c.contype = 'p'
                GROUP BY c.conname;

                IF pk_name IS NOT NULL AND pk_cols <> ARRAY['id'] THEN
                    EXECUTE format('ALTER TABLE carts DROP CONSTRAINT %I', pk_name);
                    pk_name := NULL;
                END IF;

                IF pk_name IS NULL THEN
                    ALTER TABLE carts ADD CONSTRAINT carts_pkey PRIMARY KEY (id);
                END IF;
            END $$;
        """))
        conn.execute(text("""
            CREATE UNIQUE INDEX IF NOT EXISTS carts_user_product_uidx
            ON carts(user_id, product_id)
            WHERE user_id IS NOT NULL;
        """))
        conn.execute(text("""
            CREATE UNIQUE INDEX IF NOT EXISTS carts_session_product_uidx
            ON carts(session_id, product_id)
            WHERE session_id IS NOT NULL AND user_id IS NULL;
        """))
        # mandi_history_row_key_uidx used to be created here. It moved to
        # _ensure_conflict_arbiters(), which runs in its own transaction: this
        # whole function is ONE transaction, so any statement above failing
        # would silently skip it and leave the mandi fetch with no arbiter.
        # mandi_history_group_dt_idx used to be created here. It is superseded
        # by mandi_history_csd_dt_idx below and is now in _DEAD_INDEXES, so
        # creating it here only had it rebuilt and re-dropped on every single
        # startup — 13MB of write churn per boot against the storage cap.
        # ── bhav page performance: covering indexes for the two heaviest queries ──
        # _rows_for() filters by commodity+state+district with lower(); this
        # composite expression index turns a full table scan into an index lookup.
        conn.execute(text("""
            CREATE INDEX IF NOT EXISTS mandi_prices_csd_lower_idx
            ON mandi_prices(lower(commodity), lower(state), lower(district));
        """))
        # _get_index() does GROUP BY (commodity, state, district) + max(arrival_dt)
        # on the history table. Without a covering index, Postgres has to scan the
        # entire 30-day table (hundreds of thousands of rows) on cold start.
        conn.execute(text("""
            CREATE INDEX IF NOT EXISTS mandi_history_csd_dt_idx
            ON mandi_price_history(commodity, state, district, arrival_dt DESC);
        """))

        # 🔔 alerts are now looked up by account, not just by device — both on
        # subscribe (find this user's existing alert for the crop) and on the
        # push pass (fan an alert out to every device the account owns).
        conn.execute(text("""
            CREATE INDEX IF NOT EXISTS mandi_alerts_user_idx
            ON mandi_alerts(user_id) WHERE user_id IS NOT NULL;
        """))
        conn.execute(text("""
            CREATE INDEX IF NOT EXISTS push_subs_user_active_idx
            ON push_subscriptions(user_id) WHERE user_id IS NOT NULL;
        """))

        # ── users.user_id — the account number ───────────────────
        # THE TWO COLUMNS ARE NOT THE SAME THING, and this is the whole point:
        #
        #   users.id       raw serial. HAS GAPS. Every signup burns one, and a
        #                  signup that never verifies keeps its id forever
        #                  while never becoming an account.
        #   users.user_id  the account number. NULL until verified, then
        #                  GAPLESS 1..N, because it is allocated by the
        #                  user_profiles row rather than copied off `id`.
        #
        # That gaplessness is what lets user_profiles hold `id = user_id` — a
        # gapless column in that table could never have matched users.id.
        # user_profiles.user_id is therefore an FK to users.user_id; see the
        # UserProfile model and _FOREIGN_KEYS.
        #
        # The unique index below is what makes users.user_id a legal FK target,
        # so it is not optional. NULLs are distinct in a Postgres unique index,
        # so any number of unverified signups can coexist under it.
        conn.execute(text("""
            CREATE UNIQUE INDEX IF NOT EXISTS users_user_id_uidx ON users(user_id);
        """))
        # A brand-new row never carries an account number, whatever the caller
        # passed: the number is issued by ensure_user_profile() below, once
        # there is a profile to issue it to. Forcing NULL here (rather than
        # trusting the INSERT) keeps a hand-written INSERT in the Neon GUI from
        # minting an account number that no profile backs.
        conn.execute(text("""
            CREATE OR REPLACE FUNCTION sync_users_user_id() RETURNS trigger AS $$
            BEGIN
                NEW.user_id := NULL;
                RETURN NEW;
            END;
            $$ LANGUAGE plpgsql;
        """))
        conn.execute(text("DROP TRIGGER IF EXISTS trg_sync_users_user_id ON users;"))
        conn.execute(text("""
            CREATE TRIGGER trg_sync_users_user_id
                BEFORE INSERT ON users
                FOR EACH ROW
                EXECUTE FUNCTION sync_users_user_id();
        """))
        # Losing the profile row surrenders the account number. Written as
        # "WHERE user_id = OLD.user_id" because OLD.user_id IS the account
        # number now, not a users.id.
        #
        # Skipped when the account itself is going away: the FK is ON DELETE
        # CASCADE, so a users DELETE reaches here with the parent already gone
        # and the UPDATE would match nothing anyway.
        conn.execute(text("""
            CREATE OR REPLACE FUNCTION release_user_id_with_profile() RETURNS trigger AS $$
            BEGIN
                UPDATE users u
                   SET user_id = NULL
                 WHERE u.user_id = OLD.user_id
                   AND NOT EXISTS (SELECT 1 FROM user_profiles p
                                    WHERE p.user_id = OLD.user_id);
                RETURN NULL;
            END;
            $$ LANGUAGE plpgsql;
        """))
        conn.execute(text("DROP TRIGGER IF EXISTS trg_sync_user_id_from_profile ON user_profiles;"))
        conn.execute(text("DROP TRIGGER IF EXISTS trg_release_user_id_with_profile ON user_profiles;"))
        conn.execute(text("""
            CREATE TRIGGER trg_release_user_id_with_profile
                AFTER DELETE ON user_profiles
                FOR EACH ROW
                EXECUTE FUNCTION release_user_id_with_profile();
        """))
        # Dropping the trigger left its function sitting in pg_proc, still
        # reading user_id as a users.id. Nothing calls it — but a function that
        # believes the old meaning is precisely what broke this boot once
        # already, so it goes too rather than waiting to be re-attached by hand.
        conn.execute(text("DROP FUNCTION IF EXISTS sync_user_id_from_profile();"))
        # Fresh-start numbering: an empty users table means the next signup is
        # account #1, not #5. A Postgres sequence never rewinds on its own, so
        # after a wipe the ids would otherwise resume from wherever the deleted
        # rows left off. Safe precisely because the table is empty — there is no
        # row left for a recycled id to collide with, and no child row left
        # pointing at one (every FK below is CASCADE or SET NULL).
        conn.execute(text("""
            DO $$
            BEGIN
                IF NOT EXISTS (SELECT 1 FROM users) THEN
                    PERFORM setval(pg_get_serial_sequence('users', 'id'), 1, false);
                END IF;
            END $$;
        """))

        # ── users ↔ user_profiles 1:1 guarantee ──────────────────
        # The app-level _ensure_profile() (auth.py) only runs on the OTP-verify
        # and Google-login flows. Flipping is_verified = TRUE by hand in the DB
        # GUI — or any future code path — bypassed it, leaving verified users
        # with no user_profiles row. This DB trigger closes that gap: a profile
        # is created automatically no matter HOW is_verified becomes true.
        #
        # It is also the ALLOCATOR for the account number. Order is forced by
        # the FK: user_profiles.user_id references users.user_id, so the number
        # has to land on the users row BEFORE the profile row that carries it.
        #
        #   1. take the next number off user_profiles' own id sequence
        #   2. UPDATE users SET user_id = n   ← parent value now exists
        #   3. INSERT the profile with id = n AND user_id = n
        #
        # Step 3 is where "id = user_id, always" comes from — one number, two
        # columns, written in the same statement. Taking it from the sequence
        # rather than max(id)+1 is what keeps two simultaneous verifications
        # from claiming the same number; the compaction pass further down closes
        # any gap a later profile deletion opens.
        conn.execute(text("""
            CREATE OR REPLACE FUNCTION ensure_user_profile() RETURNS trigger AS $$
            DECLARE n integer;
            BEGIN
                IF NEW.user_id IS NOT NULL
                   AND EXISTS (SELECT 1 FROM user_profiles WHERE user_id = NEW.user_id) THEN
                    RETURN NEW;                      -- already has both
                END IF;

                n := nextval(pg_get_serial_sequence('user_profiles', 'id'));

                UPDATE users SET user_id = n WHERE id = NEW.id;

                INSERT INTO user_profiles (id, user_id, name, language)
                VALUES (n, n, NEW.name, COALESCE(NEW.preferred_language, 'hindi'));

                RETURN NEW;
            END;
            $$ LANGUAGE plpgsql;
        """))
        conn.execute(text("DROP TRIGGER IF EXISTS trg_ensure_user_profile ON users;"))
        conn.execute(text("""
            CREATE TRIGGER trg_ensure_user_profile
                AFTER INSERT OR UPDATE OF is_verified ON users
                FOR EACH ROW
                WHEN (NEW.is_verified)
                EXECUTE FUNCTION ensure_user_profile();
        """))
        # ── ONE-TIME: user_profiles.user_id changes MEANING ──────
        # Until now it held a users.id. It now holds the account number, and
        # the FK moved from users.id to users.user_id with it. Every predicate
        # below this point reads it the new way, so the data has to be
        # converted here, before any of them run — a debris sweep that still
        # believed the old meaning would delete every profile in the table.
        #
        # Self-guarding on the FK's actual target column, so it runs exactly
        # once ever, and is skipped on a brand-new DB where create_all() already
        # emitted the constraint pointing at users.user_id.
        #
        # The old FK has to go first: it still points at users.id and would
        # reject the new values. _ensure_foreign_keys() reinstalls the correct
        # one later in the same boot.
        #
        # And the GUARD has to be re-taught first, for the same reason the FK
        # does. trg_profile_requires_verified_user is already on the table from
        # an earlier generation, and its function still reads user_id as a
        # users.id: mid-conversion it looked up account number 14 as if it were
        # users.id 14 — an unverified signup — and raised, aborting the whole
        # boot transaction. Step 4 below installs the same function where the
        # rule it enforces is actually declared; this call is here purely for
        # ordering, so the conversion runs under a guard that reads the new
        # meaning.
        conn.execute(text(_PROFILE_GUARD_FN))
        conn.execute(text("""
            DO $$
            DECLARE pcol text;
            BEGIN
                SELECT pa.attname INTO pcol
                  FROM pg_constraint c
                  JOIN pg_attribute a  ON a.attrelid  = c.conrelid  AND a.attnum  = c.conkey[1]
                  JOIN pg_attribute pa ON pa.attrelid = c.confrelid AND pa.attnum = c.confkey[1]
                 WHERE c.contype = 'f'
                   AND c.conrelid  = 'user_profiles'::regclass
                   AND c.confrelid = 'users'::regclass
                   AND a.attname = 'user_id';

                IF pcol IS DISTINCT FROM 'id' THEN
                    RETURN;                       -- already migrated, or new DB
                END IF;

                EXECUTE 'ALTER TABLE user_profiles DROP CONSTRAINT '
                        || quote_ident((SELECT conname FROM pg_constraint
                                         WHERE conrelid = 'user_profiles'::regclass
                                           AND contype = 'f'
                                           AND confrelid = 'users'::regclass
                                         LIMIT 1));

                -- The account number each profile is about to take: gapless,
                -- ordered by the profile row that earns it.
                CREATE TEMP TABLE _acct ON COMMIT DROP AS
                SELECT p.id       AS old_profile_id,
                       p.user_id  AS owner_users_id,
                       row_number() OVER (ORDER BY p.id) AS n
                  FROM user_profiles p
                 WHERE p.user_id IS NOT NULL
                   AND EXISTS (SELECT 1 FROM users u
                                WHERE u.id = p.user_id AND u.is_verified);

                -- Clear first: users.user_id is UNIQUE, and the old values
                -- (copies of id) overlap the new ones.
                UPDATE users SET user_id = NULL WHERE user_id IS NOT NULL;
                UPDATE users u SET user_id = a.n
                  FROM _acct a WHERE u.id = a.owner_users_id;

                -- Two passes, offset out of the way, so a row never collides
                -- with an id the renumbering has not moved yet.
                UPDATE user_profiles SET id = id + 1000000;
                UPDATE user_profiles p
                   SET id = a.n, user_id = a.n
                  FROM _acct a
                 WHERE p.id = a.old_profile_id + 1000000;

                -- Anything left in the 1000000+ range had no verified owner:
                -- debris the sweep below would have deleted anyway.
                DELETE FROM user_profiles WHERE id > 1000000;

                PERFORM setval(pg_get_serial_sequence('user_profiles', 'id'),
                               GREATEST((SELECT count(*) FROM user_profiles), 1),
                               (SELECT count(*) FROM user_profiles) > 0);

                RAISE NOTICE 'user_profiles.user_id migrated to account numbers (% rows)',
                             (SELECT count(*) FROM user_profiles);
            END $$;
        """))

        # Backfill for accounts verified before the trigger existed. Goes
        # through the users table so the allocator above issues the number —
        # a direct INSERT here could not know what account number to use.
        conn.execute(text("""
            DO $$
            DECLARE u record; n integer;
            BEGIN
                FOR u IN
                    SELECT us.id, us.name, us.preferred_language
                      FROM users us
                     WHERE us.is_verified
                       AND (us.user_id IS NULL
                            OR NOT EXISTS (SELECT 1 FROM user_profiles p
                                            WHERE p.user_id = us.user_id))
                     ORDER BY us.id
                LOOP
                    n := nextval(pg_get_serial_sequence('user_profiles', 'id'));
                    UPDATE users SET user_id = n WHERE id = u.id;
                    INSERT INTO user_profiles (id, user_id, name, language)
                    VALUES (n, n, u.name, COALESCE(u.preferred_language, 'hindi'));
                END LOOP;
            END $$;
        """))

        # ── EXACTLY ONE profile row, and only for a VERIFIED account ──
        # The 1:1 above was only ever half-enforced: the trigger and the app's
        # _ensure_profile() both guard with "insert if not exists", but nothing
        # stopped BOTH from firing inside the same transaction. On OTP verify the
        # app sets is_verified = TRUE and queues its own profile INSERT; SQLAlchemy
        # flushes the users UPDATE first, the trigger inserts a profile, and the
        # app's INSERT then lands a SECOND one. That is how user 1 ended up with
        # profile rows 3 and 4. auth._ensure_profile() now flushes before it looks,
        # and the unique index below makes the double-write impossible regardless
        # of which code path (or GUI edit) tries it next.

        # 1. Debris first — an owner-less profile, or one whose account is not
        #    verified, is not a customer record. (Unverified = a signup attempt
        #    that cannot even log in; see users.user_id above.)
        conn.execute(text("""
            DELETE FROM user_profiles p
             WHERE p.user_id IS NULL
                OR NOT EXISTS (
                    SELECT 1 FROM users u
                     WHERE u.user_id = p.user_id AND u.is_verified
                );
        """))

        # 2. Fold duplicates into one row instead of just deleting the extras:
        #    the richest row (most filled-in columns) wins every field it has,
        #    and its twins only fill the holes it left, so nothing the farmer
        #    ever typed is thrown away. jsonb keeps this column-list-free, so it
        #    keeps working when user_profiles grows new columns.
        conn.execute(text("""
            DO $$
            DECLARE
                dup    record;
                row_j  jsonb;
                merged jsonb;
            BEGIN
                FOR dup IN
                    SELECT user_id FROM user_profiles
                     WHERE user_id IS NOT NULL
                     GROUP BY user_id HAVING count(*) > 1
                LOOP
                    merged := NULL;
                    FOR row_j IN
                        SELECT to_jsonb(p) FROM user_profiles p
                         WHERE p.user_id = dup.user_id
                         ORDER BY (SELECT count(*) FROM jsonb_each(to_jsonb(p)) e
                                    WHERE e.value <> 'null'::jsonb) DESC, p.id ASC
                    LOOP
                        IF merged IS NULL THEN
                            merged := row_j;
                        ELSE
                            merged := row_j || jsonb_strip_nulls(merged);
                        END IF;
                    END LOOP;

                    DELETE FROM user_profiles WHERE user_id = dup.user_id;
                    INSERT INTO user_profiles
                    SELECT * FROM jsonb_populate_record(NULL::user_profiles, merged);
                END LOOP;
            END $$;
        """))

        # 3. Now the invariant can be declared, not just hoped for.
        conn.execute(text("""
            CREATE UNIQUE INDEX IF NOT EXISTS user_profiles_user_id_uidx
            ON user_profiles(user_id);
        """))
        conn.execute(text("""
            DO $$
            BEGIN
                IF NOT EXISTS (SELECT 1 FROM user_profiles WHERE user_id IS NULL) THEN
                    ALTER TABLE user_profiles ALTER COLUMN user_id SET NOT NULL;
                END IF;
            END $$;
        """))

        # 4. Guard the gap the other way round: no INSERT, and no re-pointing of
        #    an existing row, may attach a profile to an unverified account.
        #
        #    It also names the duplicate for what it is. The bare unique-index
        #    violation says nothing about the cause, which here is always the
        #    same one: SessionLocal runs with autoflush=False, so a caller's
        #    "does a row exist?" SELECT can run BEFORE its own pending
        #    `is_verified = TRUE` UPDATE is emitted — it cannot see the row
        #    trg_ensure_user_profile is about to create, and inserts a second.
        #    (That is how user 1 got rows 3 and 4.) The cure is db.flush() before
        #    the check, which auth._ensure_profile() now does. Silently dropping
        #    the second INSERT instead is not an option: SQLAlchemy needs the
        #    RETURNING row back, so a skipped insert only trades this error for a
        #    more cryptic FlushError.
        conn.execute(text(_PROFILE_GUARD_FN))
        conn.execute(text("DROP TRIGGER IF EXISTS trg_profile_requires_verified_user ON user_profiles;"))
        conn.execute(text("""
            CREATE TRIGGER trg_profile_requires_verified_user
                BEFORE INSERT OR UPDATE OF user_id ON user_profiles
                FOR EACH ROW
                EXECUTE FUNCTION profile_requires_verified_user();
        """))

        # 5. And the last hole: un-verifying an account in the Neon GUI would
        #    strand its profile row on an unverified user. Blocked, not
        #    auto-deleted — a mis-click in a table editor must never silently
        #    wipe a farmer's phone, farm and location data. Delete the profile
        #    row (or the whole account, which CASCADEs) first, deliberately.
        conn.execute(text("""
            CREATE OR REPLACE FUNCTION block_unverify_with_profile() RETURNS trigger AS $$
            BEGIN
                IF OLD.is_verified AND NOT NEW.is_verified
                   AND OLD.user_id IS NOT NULL
                   AND EXISTS (SELECT 1 FROM user_profiles WHERE user_id = OLD.user_id) THEN
                    RAISE EXCEPTION
                        'users.id % (account no. %) has a user_profiles row — delete that row (or the account) before un-verifying',
                        OLD.id, OLD.user_id;
                END IF;
                RETURN NEW;
            END;
            $$ LANGUAGE plpgsql;
        """))
        conn.execute(text("DROP TRIGGER IF EXISTS trg_block_unverify_with_profile ON users;"))
        conn.execute(text("""
            CREATE TRIGGER trg_block_unverify_with_profile
                BEFORE UPDATE OF is_verified ON users
                FOR EACH ROW
                EXECUTE FUNCTION block_unverify_with_profile();
        """))

        # 6. NO GAPS. This is what makes the account number an account number
        #    rather than a second copy of users.id — deleting a profile leaves
        #    a hole in the run, and this closes it so the column stays 1..N.
        #
        #    Direction matters. users.user_id is the FK PARENT now, so the
        #    renumber is driven from there and ON UPDATE CASCADE drags
        #    user_profiles.user_id along; only then is user_profiles.id pulled
        #    back into line with it. Doing it child-first would hit the FK.
        #
        #    Two passes, offset out of the way, because a single renumbering
        #    UPDATE can transiently collide with a number it has not moved yet.
        conn.execute(text("""
            DO $$
            DECLARE n bigint;
            BEGIN
                SELECT count(*) INTO n FROM user_profiles;
                IF n > 0
                   AND (SELECT max(user_id) FROM user_profiles) <> n
                   AND (SELECT max(user_id) FROM user_profiles) < 1000000 THEN

                    UPDATE users SET user_id = user_id + 1000000
                     WHERE user_id IS NOT NULL;
                    UPDATE users u
                       SET user_id = s.rn
                      FROM (SELECT user_id, row_number() OVER (ORDER BY user_id) AS rn
                              FROM users WHERE user_id IS NOT NULL) s
                     WHERE u.user_id = s.user_id;

                    RAISE NOTICE 'account numbers compacted to 1..%', n;
                END IF;

                -- id follows user_id, always. Same offset dance.
                IF EXISTS (SELECT 1 FROM user_profiles WHERE id <> user_id) THEN
                    UPDATE user_profiles SET id = id + 1000000;
                    UPDATE user_profiles SET id = user_id;
                    RAISE NOTICE 'user_profiles.id realigned to user_id';
                END IF;

                PERFORM setval(pg_get_serial_sequence('user_profiles', 'id'),
                               GREATEST(n, 1), n > 0);
            END $$;
        """))

        # ── Profile pic lives ONLY on user_profiles ──────────────
        # users.avatar_url was a duplicated mirror (double storage). Preserve
        # any avatar that somehow exists only on users, then drop the column.
        # Self-guarding: the branch only runs while the column still exists, so
        # it's a safe no-op on every startup after the first.
        conn.execute(text("""
            DO $$
            BEGIN
                IF EXISTS (
                    SELECT 1 FROM information_schema.columns
                    WHERE table_name = 'users' AND column_name = 'avatar_url'
                ) THEN
                    UPDATE user_profiles p
                    SET avatar_url = u.avatar_url
                    FROM users u
                    WHERE p.user_id = u.user_id
                      AND (p.avatar_url IS NULL OR p.avatar_url = '')
                      AND u.avatar_url IS NOT NULL AND u.avatar_url <> '';

                    ALTER TABLE users DROP COLUMN avatar_url;
                END IF;
            END $$;
        """))


def _ensure_users_column_order():
    """Physically move users.user_id to sit right after users.id.

    Postgres has no ALTER TABLE ... position-column form — the only way to
    actually reorder a column on disk is to rebuild the table: drop every FK
    pointing at users, recreate users with the new column order, copy the
    rows back, reinstall its own indexes/triggers, then let
    _ensure_foreign_keys() (called right after this in init_db()) reinstall
    the FKs it already knows how to build.

    Self-guarding: skipped once user_id is already column 2, so this is a
    no-op on every startup after the first — and a no-op on a brand-new DB,
    where create_all() already emits the model's declared order.
    """
    if engine.dialect.name != "postgresql":
        return

    with engine.begin() as conn:
        pos = conn.execute(text("""
            SELECT ordinal_position FROM information_schema.columns
            WHERE table_name = 'users' AND column_name = 'user_id'
        """)).scalar()
        if pos is None or pos == 2:
            return  # column not created yet, or already in place

        fks = conn.execute(text("""
            SELECT conname, conrelid::regclass::text
            FROM pg_constraint
            WHERE confrelid = 'users'::regclass AND contype = 'f'
        """)).fetchall()
        for conname, child in fks:
            conn.execute(text(f'ALTER TABLE "{child}" DROP CONSTRAINT "{conname}"'))

        conn.execute(text("ALTER TABLE users RENAME TO users_old"))
        conn.execute(text("""
            CREATE TABLE users (
                id                  INTEGER PRIMARY KEY DEFAULT nextval('users_id_seq'),
                user_id             INTEGER,
                name                VARCHAR NOT NULL,
                email               VARCHAR NOT NULL,
                hashed_password     VARCHAR NOT NULL,
                is_verified         BOOLEAN NOT NULL,
                otp                 VARCHAR,
                otp_expiry          TIMESTAMP,
                preferred_language  VARCHAR,
                auth_provider       VARCHAR,
                google_id           VARCHAR,
                village             VARCHAR,
                district            VARCHAR,
                primary_crop        VARCHAR,
                seller_verified     BOOLEAN,
                created_at          TIMESTAMP
            )
        """))
        conn.execute(text("""
            INSERT INTO users (id, user_id, name, email, hashed_password, is_verified,
                                otp, otp_expiry, preferred_language, auth_provider,
                                google_id, village, district, primary_crop,
                                seller_verified, created_at)
            SELECT id, user_id, name, email, hashed_password, is_verified,
                   otp, otp_expiry, preferred_language, auth_provider,
                   google_id, village, district, primary_crop,
                   seller_verified, created_at
            FROM users_old
        """))
        # Reassign the sequence to the new id column BEFORE dropping
        # users_old — it's still OWNED BY the old column, and an owned
        # sequence is dropped along with its owner, which would otherwise
        # rip out the new table's DEFAULT too.
        conn.execute(text("ALTER SEQUENCE users_id_seq OWNED BY users.id"))
        # users_old still holds the OLD copies of these index names (a table
        # RENAME does not rename its indexes) — drop it so the names are
        # free for the new table to reclaim.
        conn.execute(text("DROP TABLE users_old"))
        # users_old also held the OLD "users_pkey" constraint name, so
        # CREATE TABLE above had to auto-suffix the new one (e.g.
        # "users_pkey1") — now that the name is free, reclaim it.
        conn.execute(text("""
            DO $$
            DECLARE pk text;
            BEGIN
                SELECT conname INTO pk FROM pg_constraint
                WHERE conrelid = 'users'::regclass AND contype = 'p';
                IF pk <> 'users_pkey' THEN
                    EXECUTE format('ALTER TABLE users RENAME CONSTRAINT %I TO users_pkey', pk);
                END IF;
            END $$;
        """))
        conn.execute(text("CREATE INDEX ix_users_google_id ON users(google_id)"))
        conn.execute(text("CREATE INDEX ix_users_id ON users(id)"))
        conn.execute(text("CREATE UNIQUE INDEX ix_users_email ON users(email)"))
        conn.execute(text("CREATE UNIQUE INDEX users_user_id_uidx ON users(user_id)"))
        conn.execute(text("""
            CREATE TRIGGER trg_sync_users_user_id
                BEFORE INSERT ON users
                FOR EACH ROW
                EXECUTE FUNCTION sync_users_user_id()
        """))
        conn.execute(text("""
            CREATE TRIGGER trg_ensure_user_profile
                AFTER INSERT OR UPDATE OF is_verified ON users
                FOR EACH ROW
                WHEN (NEW.is_verified)
                EXECUTE FUNCTION ensure_user_profile()
        """))
        log.info("🔀 rebuilt users table with user_id as column 2")


# ── REFERENTIAL INTEGRITY ────────────────────────────────────
# (child_table, child_column, parent_table, parent_column, ON DELETE rule
#  [, ON UPDATE rule — defaults to NO ACTION])
#
# Every one of these columns is documented as "users.id" / "push_subscriptions.id"
# in the models above, but until now not one of them was actually declared as a
# foreign key — the schema had zero. Postgres therefore never checked that the id
# resolved, and never cleaned up when the parent row went away, so deleting an
# account by hand in the Neon GUI left its profile, crops, alerts, cart and posts
# behind pointing at an id that no longer exists. (That is how user_profiles ended
# up with a "Gate Probe" row for a users.id 2 that isn't there.) Worse, the debris
# is *claimable*: reset or roll back the users id sequence and the next signup
# silently inherits the previous owner's profile, alerts and order history.
#
# CASCADE where the row is meaningless without its owner; SET NULL where the row
# is a record worth keeping (orders, chat log) or a device that outlives the
# account (push endpoint). Deliberately NOT deleting orders — a real transaction
# stays in the books, just detached; user_email/user_name on the row keep it
# readable.
#
# Order matters: a parent is cleaned before the children that hang off it, so a
# bazar_post removed with its owner takes its likes and comments with it.
_FOREIGN_KEYS = [
    # The odd one out, deliberately: this points at users.user_id (the gapless
    # account number), not users.id. See UserProfile.user_id for why. ON UPDATE
    # CASCADE because the compaction pass renumbers account numbers to close
    # gaps, and the profile row has to follow its account.
    ("user_profiles",      "user_id",         "users",         "user_id", "CASCADE", "CASCADE"),
    ("crop_calendar",      "user_id",         "users",              "id", "CASCADE"),
    ("carts",              "user_id",         "users",              "id", "CASCADE"),
    ("chat_history",       "user_id",         "users",              "id", "SET NULL"),
    ("orders",             "user_id",         "users",              "id", "SET NULL"),
    ("push_subscriptions", "user_id",         "users",              "id", "SET NULL"),
    ("mandi_alerts",       "user_id",         "users",              "id", "CASCADE"),
    ("mandi_alerts",       "subscription_id", "push_subscriptions", "id", "CASCADE"),
    ("bazar_posts",        "users_id",        "users",              "id", "CASCADE"),
    ("bazar_likes",        "users_id",        "users",              "id", "CASCADE"),
    ("bazar_likes",        "post_id",         "bazar_posts",        "id", "CASCADE"),
    ("bazar_comments",     "users_id",        "users",              "id", "CASCADE"),
    ("bazar_comments",     "post_id",         "bazar_posts",        "id", "CASCADE"),
    ("bazar_follows",      "follower_id",     "users",              "id", "CASCADE"),
    ("bazar_follows",      "following_id",    "users",              "id", "CASCADE"),
    ("news_comments",      "users_id",        "users",              "id", "CASCADE"),
]


# ── ON CONFLICT arbiters ─────────────────────────────────────
# An "upsert" is only as reliable as the unique index Postgres can infer as its
# arbiter. Drop that index and the INSERT does not fall back to a plain insert —
# it raises InvalidColumnReference and takes the whole job down. That is exactly
# what happened on 30 Jul 2026: an index-storage cleanup dropped the full unique
# index on mandi_price_history.row_key, and every mandi fetch failed for two days
# because the only survivor was PARTIAL and the INSERT did not repeat its
# predicate.
#
# So each arbiter is declared here, once, as (table, column, index name,
# predicate). Two invariants are enforced from this list at startup:
#   1. _ensure_conflict_arbiters() creates the index if it is missing, in its
#      own transaction so no unrelated DDL failure can skip it.
#   2. _drop_dead_indexes() refuses to drop an index that would leave one of
#      these columns with no unique index at all.
# The writer must repeat `predicate` in its ON CONFLICT ... WHERE clause; a
# partial index is not inferable without it. See _append_history in
# backend/services/mandi_fetch_service.py.
_CONFLICT_ARBITERS = [
    ("mandi_price_history", "row_key", "mandi_history_row_key_uidx",
     "row_key IS NOT NULL"),
]


def _unique_indexes_on(conn, table: str, column: str) -> set:
    """Names of every UNIQUE index whose sole key column is `column`."""
    return {r[0] for r in conn.execute(text("""
        SELECT c.relname
        FROM pg_index i
        JOIN pg_class c ON c.oid = i.indexrelid
        JOIN pg_attribute a
          ON a.attrelid = i.indrelid AND a.attnum = i.indkey[0]
        WHERE i.indrelid = to_regclass('public.' || :t)
          AND i.indisunique
          AND i.indnatts = 1
          AND a.attname = :c
    """), {"t": table, "c": column})}


def _sole_arbiter_for(name: str, lookup):
    """"table(column)" if dropping index `name` would leave a declared arbiter
    with no unique index at all — otherwise None.

    `lookup(table, column)` returns the set of unique index names currently on
    that column. Split out from _drop_dead_indexes so the decision can be
    tested without a live Postgres.

    Note the `name in found` test comes first: an EMPTY set means the arbiter
    is already missing, which is not something this drop is about to cause. A
    plain "is found a subset of {name}" would treat that as a block and refuse
    to drop every unrelated index on the list.
    """
    for table, column, _index, _predicate in _CONFLICT_ARBITERS:
        found = lookup(table, column)
        if name in found and len(found) == 1:
            return f"{table}({column})"
    return None


def _ensure_conflict_arbiters():
    """Guarantee every _CONFLICT_ARBITERS index exists. Idempotent, and each
    one runs in its own transaction so a failure on one cannot skip the rest."""
    if engine.dialect.name != "postgresql":
        return
    for table, column, index, predicate in _CONFLICT_ARBITERS:
        try:
            with engine.begin() as conn:
                if not conn.execute(text("SELECT to_regclass('public.' || :t)"),
                                    {"t": table}).scalar():
                    continue                      # table not created yet
                conn.execute(text(
                    f'CREATE UNIQUE INDEX IF NOT EXISTS "{index}" '
                    f'ON {table}({column}) WHERE {predicate}'
                ))
        except Exception as e:
            # Loud: an upsert with no arbiter fails every run, and the symptom
            # (InvalidColumnReference deep in a fetch) points nowhere near here.
            log.error(f"❌ ON CONFLICT arbiter {index} on {table}({column}) "
                      f"could not be ensured — upserts into {table} will fail: {e}")


def _has_column(conn, table: str, column: str) -> bool:
    return bool(conn.execute(text("""
        SELECT 1 FROM information_schema.columns
        WHERE table_schema = 'public' AND table_name = :t AND column_name = :c
    """), {"t": table, "c": column}).scalar())


def _ensure_foreign_keys():
    """Install the FKs in _FOREIGN_KEYS, sweeping pre-existing orphans first.

    ADD CONSTRAINT refuses to run while a single violating row exists, so each
    pass applies its own ON DELETE rule by hand to rows that are already
    orphaned — exactly what Postgres would have done had the constraint been
    there — and only then installs it.

    Idempotent and self-guarding: missing tables/columns are skipped, so are
    constraints already present, which makes this a no-op on every startup after
    the first. Each FK runs in its own transaction so one unexpected failure
    can't roll back the others.
    """
    if engine.dialect.name != "postgresql":
        return

    for fk in _FOREIGN_KEYS:
        child, col, parent, pcol, on_delete = fk[:5]
        on_update = fk[5] if len(fk) > 5 else "NO ACTION"
        name = f"fk_{child}_{col}"
        try:
            with engine.begin() as conn:
                if not (_has_column(conn, child, col) and _has_column(conn, parent, pcol)):
                    continue
                # Matched by (child column → parent table → parent COLUMN), not
                # by name: on a brand-new DB create_all() has already emitted the
                # constraint from the model, and Postgres would happily accept a
                # second, identical one under a different name.
                #
                # The parent column is part of the match because retargeting one
                # is a real migration — user_profiles.user_id moved from
                # users.id to users.user_id — and a table-only match would see
                # the stale constraint, call it "already there", and leave the
                # schema silently one release behind forever.
                current = conn.execute(text("""
                    SELECT c.conname, pa.attname
                    FROM pg_constraint c
                    JOIN pg_attribute a
                      ON a.attrelid = c.conrelid AND a.attnum = c.conkey[1]
                    JOIN pg_attribute pa
                      ON pa.attrelid = c.confrelid AND pa.attnum = c.confkey[1]
                    WHERE c.contype  = 'f'
                      AND c.conrelid  = to_regclass('public.' || :child)
                      AND c.confrelid = to_regclass('public.' || :parent)
                      AND array_length(c.conkey, 1) = 1
                      AND a.attname   = :col
                """), {"child": child, "parent": parent, "col": col}).fetchone()
                if current and current[1] == pcol:
                    continue
                if current:
                    conn.execute(text(
                        f'ALTER TABLE "{child}" DROP CONSTRAINT "{current[0]}"'
                    ))
                    log.info(f"🔁 {child}.{col}: retargeting {parent}.{current[1]} "
                             f"→ {parent}.{pcol}")

                orphan_filter = (
                    f'WHERE c."{col}" IS NOT NULL '
                    f'AND NOT EXISTS (SELECT 1 FROM "{parent}" p WHERE p."{pcol}" = c."{col}")'
                )
                if on_delete == "CASCADE":
                    swept = conn.execute(text(
                        f'DELETE FROM "{child}" AS c {orphan_filter}'
                    )).rowcount
                    action = "deleted"
                else:
                    swept = conn.execute(text(
                        f'UPDATE "{child}" AS c SET "{col}" = NULL {orphan_filter}'
                    )).rowcount
                    action = "detached"
                if swept:
                    log.info(f"🧹 {child}.{col}: {action} {swept} orphan row(s) "
                          f"pointing at a missing {parent}.{pcol}")

                conn.execute(text(
                    f'ALTER TABLE "{child}" ADD CONSTRAINT "{name}" '
                    f'FOREIGN KEY ("{col}") REFERENCES "{parent}"("{pcol}") '
                    f'ON DELETE {on_delete} ON UPDATE {on_update}'
                ))
                log.info(f"🔗 {name} → {parent}.{pcol} "
                         f"ON DELETE {on_delete} ON UPDATE {on_update}")
        except Exception as e:
            log.warning(f"⚠️  Foreign key {name} skipped: {e}")


# Indexes that cost storage and buy nothing. Each is either an exact duplicate
# of another index on the same column, or measured at near-zero scans against
# hundreds of thousands on its twin (checked 2026-07-29 via pg_stat_user_indexes).
# On the Free plan they were 64% of mandi_price_history's size — 65MB of index
# on 36MB of data — and every one of them also multiplies write-time change
# history, which is what the 512MB branch cap actually measures.
#
#   mandi_history_row_key_uidx      13MB, 3 scans      — UNIQUE dup of ix_..._row_key
#   mandi_history_group_dt_idx      13MB, 3 scans      — superseded by csd_dt
#   ix_mandi_price_history_id      3.9MB, 5 scans      — dup of the primary key
#   ix_mandi_price_history_district 1.6MB, 3 scans     — covered by csd_dt
#   ix_mandi_price_history_state   1.2MB, 5 scans      — covered by csd_dt
#   ix_mandi_prices_id             4.7MB, 277 scans    — dup of the primary key
#   ix_mandi_prices_state          1.2MB, 4 scans      — covered by csd_lower
#
# NOTE row_key: the ON CONFLICT dedup needs a unique index on row_key, so the
# UNIQUE one is what we keep — ix_mandi_price_history_row_key is the redundant
# twin, even though the planner had been picking it. A unique index answers the
# same lookups.
# The two are NOT interchangeable for ON CONFLICT, though: the survivor,
# mandi_history_row_key_uidx, is PARTIAL (WHERE row_key IS NOT NULL), and
# Postgres only infers a partial index as the arbiter when the INSERT repeats
# that predicate. Dropping the full index here without repeating it in the
# insert is what broke every mandi fetch on 30 Jul 2026 with
# ── KRASHI NEWS COMMUNITY MODELS (LIKES & COMMENTS) ─────────

class NewsComment(Base):
    __tablename__ = "news_comments"

    id           = Column(Integer,  primary_key=True, index=True)
    news_id      = Column(String(64), nullable=False, index=True)
    # Who wrote it, so deleting the account deletes the comment. NULL on every
    # row written before 22 Dec 2026: those never recorded an author.
    users_id     = Column(Integer,
                          ForeignKey("users.id", ondelete="CASCADE",
                                     name="fk_news_comments_users_id"),
                          nullable=True, index=True)
    author_name  = Column(String(80), nullable=False)
    location     = Column(String(100), nullable=True)
    comment_text = Column(Text, nullable=False)
    created_at   = Column(DateTime, default=datetime.utcnow, index=True)
    is_approved  = Column(Boolean, default=True)


class NewsLike(Base):
    __tablename__ = "news_likes"

    id              = Column(Integer, primary_key=True, index=True)
    news_id         = Column(String(64), nullable=False, index=True)
    user_identifier = Column(String(128), nullable=False)
    created_at      = Column(DateTime, default=datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("news_id", "user_identifier", name="uq_news_user_like"),
    )


# ── No Aadhaar numbers in user-typed text (LEGAL_RULES §4a) ──
# Every column a person types freely into. Masked on the way IN, at the ORM,
# so no route can forget it — see services/pii_guard.py for what "Aadhaar-
# like" means and why phone numbers survive. A new free-text column that a
# user fills belongs in this list.
from sqlalchemy import event                              # noqa: E402
from backend.services.pii_guard import mask_aadhaar       # noqa: E402

_FREE_TEXT = {
    ChatHistory:        ("message",),
    BazarPost:          ("text",),
    BazarComment:       ("text",),
    SellerVerification: ("note",),
    CropAppeal:         ("description",),
    BazarReport:        ("note",),
    AccountDeletion:    ("reason",),
    NewsComment:        ("comment_text",),
    Buyer:              ("description",),
}


def _mask_free_text(mapper, connection, target):
    for col in _FREE_TEXT[mapper.class_]:
        value = getattr(target, col, None)
        masked = mask_aadhaar(value)
        if masked is not value:
            setattr(target, col, masked)


for _model in _FREE_TEXT:
    event.listen(_model, "before_insert", _mask_free_text)
    event.listen(_model, "before_update", _mask_free_text)


_DEAD_INDEXES = [
    "ix_mandi_price_history_row_key",
    "mandi_history_group_dt_idx",
    "ix_mandi_price_history_id",
    "ix_mandi_price_history_district",
    "ix_mandi_price_history_state",
    "ix_mandi_prices_id",
    "ix_mandi_prices_state",
]


def _drop_dead_indexes():
    """Drop the redundant mandi indexes. Idempotent — IF EXISTS, so this is a
    no-op on every startup after the first and on a fresh database.

    Never drops the last unique index backing an ON CONFLICT arbiter: judging
    an index "a redundant duplicate" by its columns alone is what broke the
    mandi fetch on 30 Jul 2026. See _CONFLICT_ARBITERS.
    """
    if engine.dialect.name != "postgresql":
        return
    dropped = []
    for name in _DEAD_INDEXES:
        try:
            with engine.begin() as conn:
                exists = conn.execute(text("SELECT to_regclass(:n)"),
                                      {"n": f"public.{name}"}).scalar()
                if not exists:
                    continue

                keep = _sole_arbiter_for(
                    name, lambda t, c: _unique_indexes_on(conn, t, c))
                if keep:
                    log.warning(
                        f"🛑 refusing to drop {name}: it is the only unique "
                        f"index left on {keep}, and dropping it would make "
                        f"every ON CONFLICT upsert there fail.")
                    continue

                # CONCURRENTLY would need autocommit; these are small enough
                # that a plain DROP is a sub-second exclusive lock.
                conn.execute(text(f'DROP INDEX IF EXISTS "{name}"'))
                dropped.append(name)
        except Exception as e:
            log.warning(f"⚠️  could not drop index {name}: {e}")
    if dropped:
        log.info(f"🗑️  dropped {len(dropped)} redundant mandi index(es): {', '.join(dropped)}")


def _backfill_last_seen():
    """Seed mandi_last_seen from the history still on disk.

    Runs once (skipped as soon as the table has rows) and must happen BEFORE
    the first trim at the new retention, or pages whose only record is an old
    history row would lose it. DISTINCT ON keeps the newest row per group_key.

    Only mandi_price_history is read: it is the superset (every fetched row is
    appended to it, and the snapshot is built from the same rows), and it is
    the only one of the two that carries group_key — mandi_prices does not.
    """
    if engine.dialect.name != "postgresql":
        return
    try:
        with engine.begin() as conn:
            if not conn.execute(text("SELECT to_regclass('public.mandi_price_history')")).scalar():
                return
            if conn.execute(text("SELECT 1 FROM mandi_last_seen LIMIT 1")).scalar():
                return                      # already seeded
            res = conn.execute(text("""
                INSERT INTO mandi_last_seen
                    (group_key, state, district, market, commodity, variety,
                     grade, min_price, max_price, modal_price, arrival_date,
                     arrival_dt, updated_at)
                SELECT DISTINCT ON (group_key)
                    group_key, state, district, market, commodity, variety,
                    grade, min_price, max_price, modal_price, arrival_date,
                    arrival_dt, now()
                FROM mandi_price_history
                WHERE group_key IS NOT NULL AND commodity IS NOT NULL
                ORDER BY group_key, arrival_dt DESC NULLS LAST
                ON CONFLICT (group_key) DO NOTHING
            """))
            if res.rowcount:
                log.info(f"🌱 mandi_last_seen seeded with {res.rowcount:,} rows")
    except Exception as e:
        log.warning(f"⚠️  mandi_last_seen backfill skipped: {e}")


def _clear_dead_bazar_media():
    """Null the media pointers that point at Render's wiped disk.

    Before object storage existed, `_save_media()` wrote a listing photo to
    `uploads/bazar/` and stored `/uploads/bazar/<uuid>.jpg` on the row. Render's
    free tier wipes that directory on every redeploy, so the bytes were gone
    within days while the row went on claiming a photo nobody can fetch. Three
    listings from 3–10 Sep 2026 still carry such a pointer.

    The feed already survives it — the card's `onerror` drops the media block
    rather than rendering a black bar — but every render still spends a request
    discovering the file is missing, and a row that says "this post has a photo"
    when it has none is false data every future consumer has to learn to
    distrust. `share.py`'s og:image is one of them.

    Idempotent, and safe in development: a pointer is cleared only when the file
    is genuinely absent from disk, so a developer's local uploads keep working
    while the same code clears production on its next boot. Nothing can create a
    dead pointer again — in production `_save_media()` has not written to that
    disk since 14 Sep 2026.
    """
    try:
        upload_dir = Path(__file__).resolve().parents[2] / "uploads" / "bazar"
        with engine.begin() as conn:
            rows = conn.execute(text(
                "SELECT id, media_url, text FROM bazar_posts "
                "WHERE media_url LIKE '/uploads/%'"
            )).fetchall()
            dead, textless = [], []
            for pid, url, body in rows:
                if (upload_dir / PurePosixPath(url).name).exists():
                    continue                 # dev machine: the file is really there
                dead.append(pid)
                if not (body or "").strip():
                    textless.append(pid)
            if not dead:
                return
            conn.execute(
                text("UPDATE bazar_posts SET media_url = NULL, media_type = NULL "
                     "WHERE id = ANY(:ids)"),
                {"ids": dead},
            )
        log.info(f"🧹 cleared {len(dead)} dead bazar media pointer(s): "
                 f"{', '.join(str(i) for i in dead)}")
        if textless:
            # Said out loud rather than repaired. These listings were media-only,
            # so clearing the pointer leaves a card carrying only its crop, price
            # and place — which is already what the feed shows for them, the photo
            # having been unfetchable for weeks. Deleting another person's listing
            # is not a repair this function gets to make.
            log.info(f"   …of which {len(textless)} had no text either "
                     f"({', '.join(str(i) for i in textless)}); they now render "
                     f"from crop, price and place alone.")
    except Exception as e:
        log.warning(f"⚠️  dead bazar media sweep skipped: {e}")


# ── Retired user_profiles fields (2026-09-25) ────────────────────────────
#
# Collected by the profile form, used by nothing: date of birth, gender,
# education, family size, bank name, income, khasra, Aadhaar-linked, PM-Kisan,
# KCC, crop insurance, special needs (health), land type, and the unused farm
# details. Data that is not stored cannot leak (DPDP Act: collect only what the
# purpose needs). Removed on the owner's instruction, confirmed three times.
#
# TWO STEPS, because the live site reads the same Neon database as a local
# `--reload` uvicorn, and the OLD code still maps these columns — drop them
# while it runs and every logged-in page 500s:
#   1. ERASE the values, every boot, anywhere. Harmless to old code, and
#      idempotent: the WHERE matches only rows still holding something, so
#      after the first run it rewrites nothing (no write churn on Neon).
#   2. DROP the columns — only on Render, and only on a boot at least an hour
#      after this code first booted there, so no instance of the old code can
#      still be serving. Automatic: Render restarts on its own.
RETIRED_PROFILE_FIELDS = (
    "dob", "gender", "education", "family_size", "bank_name", "annual_income",
    "khasra_number", "aadhaar_linked", "pm_kisan_registered", "has_kcc",
    "fasal_bima", "special_needs", "land_ownership", "soil_type",
    "irrigation_type", "yield_per_acre", "crop_problems", "farming_season",
    "advisory_type", "eq_tractor", "eq_pump", "eq_thresher", "eq_sprayer",
    "eq_harvester", "eq_none",
)
# 2026-10-24: farm size — shown on the profile card, used by no feature.
# Owner's instruction, confirmed three times.
RETIRED_PROFILE_FIELDS_2026_10_24 = ("farm_size", "farm_size_unit")

# Each batch keeps its OWN one-hour clock in schema_retirements. A new batch
# must get a new name: under an old one the hour has long passed, and the
# columns would drop on the first boot while the old code is still serving.
_RETIREMENTS = (
    ("user_profiles_2026_09_25", RETIRED_PROFILE_FIELDS),
    ("user_profiles_2026_10_24", RETIRED_PROFILE_FIELDS_2026_10_24),
)
_RETIRE_DROP_AFTER_SECONDS = 3600


def _retire_profile_fields():
    if engine.dialect.name != "postgresql":
        return
    try:
        with engine.begin() as conn:
            types = dict(conn.execute(text("""
                SELECT column_name, data_type FROM information_schema.columns
                 WHERE table_name = 'user_profiles'
            """)).all())
            for name, fields in _RETIREMENTS:
                cols = [c for c in fields if c in types]
                if not cols:
                    continue
                # A FALSE tick box holds nothing; only TRUE or a value is personal.
                held = " OR ".join(
                    f"{c} IS TRUE" if types.get(c) == "boolean" else f"{c} IS NOT NULL"
                    for c in cols)
                n = conn.execute(text(
                    f"UPDATE user_profiles SET {', '.join(f'{c} = NULL' for c in cols)} "
                    f"WHERE {held}")).rowcount
                if n:
                    log.info(f"🧹 retired profile fields ({name}) erased on {n} profile(s)")

                if not os.getenv("RENDER"):
                    continue
                conn.execute(text("""
                    CREATE TABLE IF NOT EXISTS schema_retirements (
                        name TEXT PRIMARY KEY, first_seen TIMESTAMP NOT NULL)
                """))
                conn.execute(text("""
                    INSERT INTO schema_retirements (name, first_seen)
                    VALUES (:name, now())
                    ON CONFLICT (name) DO NOTHING
                """), {"name": name})
                age = conn.execute(text("""
                    SELECT EXTRACT(EPOCH FROM now() - first_seen)
                      FROM schema_retirements WHERE name = :name
                """), {"name": name}).scalar() or 0
                if age < _RETIRE_DROP_AFTER_SECONDS:
                    continue
                conn.execute(text(
                    "ALTER TABLE user_profiles "
                    + ", ".join(f"DROP COLUMN IF EXISTS {c}" for c in cols)))
                log.info(f"🗑️ retired profile columns dropped: {', '.join(cols)}")
    except Exception as e:
        log.warning(f"retiring profile fields skipped: {e}")


def _backfill_payment_ledger():
    """Copy each feature row's last recorded payment into `payments`, once.
    Idempotent (see services/ledger.backfill) and never fatal to startup."""
    try:
        from backend.services import ledger
        db = SessionLocal()
        try:
            n = ledger.backfill(db)
            if n:
                log.info(f"💰 payment ledger: {n} earlier payment(s) copied in")
        finally:
            db.close()
    except Exception as e:
        log.warning(f"payment ledger backfill skipped: {e}")


def init_db():
    try:
        _ensure_table_renames()
        Base.metadata.create_all(bind=engine)
        _ensure_postgres_columns()
        _retire_profile_fields()
        _ensure_conflict_arbiters()
        _ensure_users_column_order()
        _ensure_foreign_keys()
        _backfill_last_seen()
        _drop_dead_indexes()
        _clear_dead_bazar_media()
        _backfill_payment_ledger()
        log.info("✅ Database tables created successfully!")
    except Exception as e:
        log.warning(f"⚠️  Database error: {e}")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
