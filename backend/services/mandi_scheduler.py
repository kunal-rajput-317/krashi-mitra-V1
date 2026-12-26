# ============================================================
# backend/services/mandi_scheduler.py
# KrashiMitra — Mandi Price Scheduler
# APScheduler — daily fetch from data.gov.in into PostgreSQL.
# Mirrors the weather_scheduler pattern (separate singleton).
# ============================================================

import logging
import os
import pytz
from datetime import datetime

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron      import CronTrigger
from apscheduler.triggers.interval  import IntervalTrigger
from apscheduler.triggers.combining import OrTrigger
from apscheduler.events            import EVENT_JOB_EXECUTED, EVENT_JOB_ERROR

logger = logging.getLogger("krishi.mandi_scheduler")

IST = pytz.timezone("Asia/Kolkata")

# Module-level singleton — one mandi scheduler for the whole app
scheduler = AsyncIOScheduler(timezone=IST)


def _on_job_executed(event):
    logger.info(f"✅ Mandi job done | id={event.job_id}")

def _on_job_error(event):
    logger.error(f"❌ Mandi job FAILED | id={event.job_id} | error={event.exception}")

scheduler.add_listener(_on_job_executed, EVENT_JOB_EXECUTED)
scheduler.add_listener(_on_job_error,    EVENT_JOB_ERROR)


# ── When the fetch runs ──────────────────────────────────────
# data.gov.in refuses servers outside India (Oct 2026), so every fetch from
# Render goes through the India relay (DATA_GOV_RELAY_URL), and since 23 Oct
# 2026 it runs ONCE a night, at 23:00 IST, when the day's feed is complete.
#
# ROLLBACK: when data.gov.in accepts Render again, set MANDI_FETCH_ALL_DAY=true
# in Render's settings (then "Save, rebuild and deploy"). That restores the old
# six runs a day, and the /bhav "next update" line, edge-cache timing and
# /health thresholds all follow it. No code change needed either way.
ALL_DAY = os.getenv("MANDI_FETCH_ALL_DAY", "false").lower() == "true"

_ALL_DAY_SLOTS = ((8, 0), (10, 0), (13, 0), (16, 0), (20, 0), (23, 11))
_NIGHTLY_SLOTS = ((23, 0),)
FETCH_SLOTS_IST = _ALL_DAY_SLOTS if ALL_DAY else _NIGHTLY_SLOTS
SLOTS_LABEL = " / ".join(f"{h:02d}:{m:02d}" for h, m in FETCH_SLOTS_IST)

# All day: < 24 so a daily-ish refresh window is never missed. Nightly: > 24,
# or the watchdog would fire extra fetches every evening before the real run;
# at 26h it only steps in when the 23:00 run was actually missed.
STALE_AFTER_HOURS = 20 if ALL_DAY else 26


def _snapshot_stale_reason():
    """Return why the snapshot needs a refresh ('empty' / 'stale Xh'), or None if fresh."""
    from datetime import timedelta, timezone as _tz
    from sqlalchemy import func
    from backend.database.db import SessionLocal, MandiPrice

    db = SessionLocal()
    try:
        newest = db.query(func.max(MandiPrice.fetched_at)).scalar()
    finally:
        db.close()

    if newest is None:
        return "snapshot empty"
    if newest.tzinfo is None:  # column stores naive UTC
        newest = newest.replace(tzinfo=_tz.utc)
    age = datetime.now(_tz.utc) - newest
    if age > timedelta(hours=STALE_AFTER_HOURS):
        return f"snapshot stale ({age.total_seconds() / 3600:.1f}h old)"
    return None


def _refresh_if_stale():
    """
    Trigger an immediate fetch when the snapshot is empty or stale.
    Routes through the registered job (job.modify) instead of calling
    fetch_and_store directly so max_instances=1 still prevents overlap
    with the daily cron run.
    """
    try:
        reason = _snapshot_stale_reason()
        if not reason:
            return False
        job = scheduler.get_job("mandi_price_refresh")
        if job:
            now_ist = datetime.now(IST)
            job.modify(next_run_time=now_ist)
            logger.info(f"⚡ {reason} — immediate fetch at {now_ist:%H:%M:%S IST}")
        return True
    except Exception as e:
        logger.error(f"Mandi staleness check failed: {e}")
        return False


def _fetch_and_notify():
    """fetch_and_store + IndexNow ping. When a fetch actually stored rows,
    every /bhav page's content changed — tell Bing/Yandex/etc. so the 1300+
    price pages recrawl within hours instead of weeks (Google doesn't do
    IndexNow; it gets the same freshness via /bhav/sitemap.xml lastmod).
    The ping is best-effort and must never fail the fetch itself."""
    from backend.services.mandi_fetch_service import fetch_and_store

    summary = fetch_and_store()

    # /bhav pages read prices from an in-memory copy (services/mandi_memory.py)
    # instead of Postgres. New rows are in, so reload it now, while the DB is
    # awake anyway. Must never fail the fetch.
    try:
        if summary.get("fetched"):
            from backend.services import mandi_memory
            mandi_memory.reload_now()
    except Exception as e:
        logger.error(f"mandi memory reload failed (non-fatal): {e}")

    try:
        if summary.get("fetched"):
            from backend.utils.indexnow import ping_bhav
            ping_bhav()
    except Exception as e:
        logger.error(f"IndexNow ping failed (non-fatal): {e}")

    # Keep the /bhav "nearest mandi" centroids complete as new districts appear
    # in the feed. Best-effort and bounded; must never fail the fetch itself.
    try:
        from backend.services.district_geo import backfill_missing
        backfill_missing()
    except Exception as e:
        logger.error(f"district centroid backfill failed (non-fatal): {e}")

    # 🔔 Push today's bhav to farmers who turned the bell on for a crop+mandi.
    # Prices have just been merged, so this is the moment the alert is true.
    # Best-effort and bounded; a push outage must never fail the fetch.
    try:
        from backend.services.push_service import run_mandi_alerts
        run_mandi_alerts()
    except Exception as e:
        logger.error(f"mandi push alerts failed (non-fatal): {e}")

    # 🔔 "SAP घोषित होते ही बताएं" (/ganna). Rides this daily job for the same
    # reason: DB already awake, same quiet hours and kill switch.
    try:
        from backend.services.ganna_alerts import run_ganna_alerts
        run_ganna_alerts()
    except Exception as e:
        logger.error(f"ganna SAP alerts failed (non-fatal): {e}")

    # 📅 Build a few of the seasonality summaries that /bhav pages asked for.
    # Deliberately ridden along here rather than given its own timer: this
    # job already has the DB awake, and an independent schedule would add
    # exactly the round-the-clock Neon traffic the staleness watchdog was
    # widened to 3h to avoid. Best-effort and bounded (DRAIN_BATCH slices).
    # Skipped when the fetch just found data.gov.in down: the archive sits
    # behind the same gateway.
    try:
        if not summary.get("api_down"):
            from backend.services.mandi_season_service import drain_queue
            drain_queue()
    except Exception as e:
        logger.error(f"season summary drain failed (non-fatal): {e}")

    return summary


def _db_write_check():
    """Probe that the database still accepts writes. Its own job, not a step
    inside the price fetch — when writes are refused the fetch is exactly what
    fails, so a canary living inside it would go down with the ship."""
    try:
        from backend.services.db_health_service import run_check
        return run_check()
    except Exception as e:
        logger.error(f"DB write check failed (non-fatal): {e}")
        return None


def _bandwidth_flush():
    try:
        from backend.services.bandwidth_meter import flush
        return flush()
    except Exception as e:
        logger.error(f"Bandwidth flush failed (non-fatal): {e}")


def _infra_check():
    """Read the free-tier meters and mail only if one is about to run out.

    The Infra & Credits page has had these numbers since 17 Aug 2026, but a
    page has to be opened to help, and this one was not being opened. Every
    outage this site has had was a quota outage, so the check runs whether or
    not anyone is looking; on a normal day it logs one line and sends nothing.
    """
    _msp_reminder()
    try:
        from backend.services.infra_service import run_check
        return run_check()
    except Exception as e:
        logger.error(f"Infra check failed (non-fatal): {e}")
        return None


def _msp_reminder(today=None):
    """Mail the owner, on Mondays only, while an MSP season has lapsed or is
    about to with no next rate in msp_rates.json. New rates are a Cabinet
    announcement twice a year and nothing publishes them as data, so a person
    has to add them; this is what tells that person. Mondays rather than a
    "sent already" flag because the process restarts on every deploy and would
    forget the flag. Returns the subject it mailed, or None."""
    try:
        from datetime import date
        from backend.services import msp
        from backend.services.infra_service import _mail
        today = today or date.today()
        p = msp.pending(today)
        gone = p["expired"] + p["unverified"]
        if today.weekday() != 0 or not (gone or p["ending"]):
            return None
        hi = lambda keys: ", ".join((msp.crop(k) or {}).get("hi", k) for k in keys)
        lines = []
        if gone:
            lines.append(f"इन फसलों का MSP साइट पर नहीं दिख रहा (सीजन खत्म): {hi(gone)}")
        if p["ending"]:
            lines.append(f"इनका सीजन {msp.WARN_DAYS} दिन के अंदर खत्म हो रहा है: {hi(p['ending'])}")
        lines += ["", "नई दरें PIB की प्रेस विज्ञप्ति (CCEA) से लें और "
                      "backend/data/msp_rates.json में नया सीजन जोड़ें।"]
        subject = ("KrashiMitra: MSP की दरें पुरानी हो गईं" if gone
                   else "KrashiMitra: MSP की अगली दरें जोड़नी हैं")
        _mail(subject, "\n".join(lines))
        return subject
    except Exception as e:
        logger.error(f"MSP reminder failed (non-fatal): {e}")
        return None


def _purge_deleted_accounts():
    """IT Rules 2021 r.3(1)(h) make us hold a deleted account's registration
    details for 180 days — and nothing beyond that justifies keeping them. This
    is the "and then erase" half; see services/account_delete.purge_expired."""
    try:
        from backend.database.db import SessionLocal
        from backend.services import account_delete
        db = SessionLocal()
        try:
            return account_delete.purge_expired(db)
        finally:
            db.close()
    except Exception as e:
        logger.error(f"Account-deletion purge failed (non-fatal): {e}")
        return None


def _retention_sweep():
    """Delete AI chats past 90 days and blank old orders' contact details;
    see services/retention.py."""
    try:
        from backend.database.db import SessionLocal
        from backend.services import retention
        db = SessionLocal()
        try:
            return retention.sweep(db)
        finally:
            db.close()
    except Exception as e:
        logger.error(f"Retention sweep failed (non-fatal): {e}")
        return None


def _expire_badges():
    """Take the blue tick off sellers whose verification window has run out.

    Rides along here rather than starting a scheduler of its own — it is one
    cheap UPDATE a day. It has to be on a timer at all because the badge is a
    published claim: krashi_bajar renders it on every card and share.py puts it
    in the WhatsApp preview, and neither goes near the row that knows the window
    has ended. Without this, "verified" would keep being asserted until the
    seller happened to open his own /verify page.
    """
    try:
        from backend.database.db import SessionLocal
        from backend.services import seller_verify
        db = SessionLocal()
        try:
            return seller_verify.expire_due(db)
        finally:
            db.close()
    except Exception as e:
        logger.error(f"Badge expiry sweep failed (non-fatal): {e}")
        return None


def _register_job():
    """
    Register the mandi refresh job. data.gov wipes the daily feed overnight
    and refills it as mandis report through the day (2 rows at 06:30 IST,
    ~half by ~09:30, ~10k by 11:30, full ~18k by evening). The hours are
    FETCH_SLOTS_IST (see ALL_DAY above):
      nightly (default) — 23:00 IST only: the day's feed is complete and the
                  overnight wipe hasn't happened yet
      all day (MANDI_FETCH_ALL_DAY=true) — the original six runs:
      08:00 IST — today's early reporters start flowing in
      10:00 IST — late-morning top-up
      13:00 IST — feed mostly full
      16:00 IST — afternoon top-up
      20:00 IST — evening sweep — most mandis have reported by now
      23:11 IST — final end-of-day sweep before the overnight wipe, so pre-dawn
                  users always see yesterday's complete final prices
    (Slots on different minutes can't share one cron, so each slot is its own
    CronTrigger, OR-combined into this one job.)
    All runs are idempotent AND safe at any feed level: the snapshot is
    MERGED per market identity (never wholesale-deleted), history dedupes by
    row_key, and the sparse guard rejects near-empty results.
    Every successful fetch also pings IndexNow (see _fetch_and_notify);
    _refresh_if_stale routes through this same job, so the watchdog path
    pings too.
    """
    scheduler.add_job(
        func               = _fetch_and_notify,
        trigger            = OrTrigger([
            CronTrigger(hour=h, minute=m, timezone=IST) for h, m in FETCH_SLOTS_IST
        ]),
        id                 = "mandi_price_refresh",
        name               = f"Nationwide Mandi Prices — Daily {SLOTS_LABEL} IST",
        replace_existing   = True,
        max_instances      = 1,
        coalesce           = True,
        misfire_grace_time = None,   # run whenever noticed, however late (laptop/instance slept)
    )

    # Watchdog: the 06:30 cron is routinely missed when the host is asleep at
    # that moment, and a startup-only catch-up leaves data stale for days when
    # the process stays alive. Re-check staleness periodically instead.
    #
    # Interval is 3h, not 30 min, because this check is the app's ONLY
    # round-the-clock database traffic: at 30 min it kept Neon's compute awake
    # 24/7 (~730 compute-hours/month against a ~192h free allowance), which
    # quota-blocked the database late every month and took the whole site down
    # with it. At 3h the DB idles between scheduled fetches instead.
    # Detection stays close to STALE_AFTER_HOURS, so a genuinely stale
    # snapshot is still caught long before a user could notice it.
    scheduler.add_job(
        func               = _refresh_if_stale,
        trigger            = IntervalTrigger(hours=3),
        id                 = "mandi_stale_watchdog",
        name               = "Mandi Snapshot Staleness Watchdog — every 3 hours",
        replace_existing   = True,
        max_instances      = 1,
        coalesce           = True,
    )
    # Write canary every 3 hours. A read-only database is invisible from
    # outside — reads all succeed — so without this the first symptom is a
    # farmer telling us signup failed, or nobody telling us at all.
    scheduler.add_job(
        func               = _db_write_check,
        trigger            = CronTrigger(hour="*/3", timezone=IST),
        id                 = "db_write_canary",
        name               = "Database write canary — every 3h",
        replace_existing   = True,
        max_instances      = 1,
        coalesce           = True,
        misfire_grace_time = None,
    )

    # Free-tier runway, once a day. Daily and not hourly because these are
    # rate-limited billing APIs and the thing being watched moves over days;
    # 09:10 IST, clear of every fetch slot.
    scheduler.add_job(
        func               = _infra_check,
        trigger            = CronTrigger(hour=9, minute=10, timezone=IST),
        id                 = "infra_runway_check",
        name               = "Free-tier runway check — daily 09:10 IST",
        replace_existing   = True,
        max_instances      = 1,
        coalesce           = True,
        misfire_grace_time = None,
    )

    # Bandwidth meter → Postgres, hourly. See services/bandwidth_meter.py for
    # why hourly and not per request (Neon's write-churn read-only episodes).
    scheduler.add_job(
        func               = _bandwidth_flush,
        trigger            = IntervalTrigger(hours=1),
        id                 = "bandwidth_meter_flush",
        name               = "Bandwidth meter flush — hourly",
        replace_existing   = True,
        max_instances      = 1,
        coalesce           = True,
        misfire_grace_time = None,
    )

    # Deleted accounts: erase the registration details held for 180 days.
    scheduler.add_job(
        func               = _purge_deleted_accounts,
        trigger            = CronTrigger(hour=4, minute=25, timezone=IST),
        id                 = "account_deletion_purge",
        name               = "Deleted-account 180-day hold purge — daily 04:25 IST",
        replace_existing   = True,
        max_instances      = 1,
        coalesce           = True,
        misfire_grace_time = None,
    )

    # Old chats and old orders' contact details. See _retention_sweep.
    scheduler.add_job(
        func               = _retention_sweep,
        trigger            = CronTrigger(hour=4, minute=30, timezone=IST),
        id                 = "personal_data_retention",
        name               = "Chat 90-day / order-contact 2-year sweep — daily 04:30 IST",
        replace_existing   = True,
        max_instances      = 1,
        coalesce           = True,
        misfire_grace_time = None,
    )

    # Blue-tick expiry, once a day. See _expire_badges.
    scheduler.add_job(
        func               = _expire_badges,
        trigger            = CronTrigger(hour=4, minute=20, timezone=IST),
        id                 = "seller_badge_expiry",
        name               = "Seller blue-tick expiry sweep — daily 04:20 IST",
        replace_existing   = True,
        max_instances      = 1,
        coalesce           = True,
        misfire_grace_time = None,
    )

    logger.info(f"📅 Mandi jobs registered | daily @ {SLOTS_LABEL} IST + 3-hourly staleness watchdog + 3-hourly DB write canary + daily badge expiry")


async def start_scheduler():
    """
    Start the scheduler and run an immediate staleness catch-up. The
    watchdog job repeats that check every 3 hours so a missed cron
    (sleeping laptop, spun-down free-tier instance) can't leave the
    snapshot days old. Called from FastAPI startup.
    """
    _register_job()
    scheduler.start()
    logger.info("🟢 Mandi APScheduler started | timezone=Asia/Kolkata")

    # Probe the data.gov key on boot so a 403 shows up immediately in the logs
    # (instead of only when the daily/watchdog fetch quietly fails).
    from backend.services.mandi_fetch_service import check_api_key
    check_api_key()

    if not _refresh_if_stale():
        logger.info(f"Mandi snapshot fresh — next scheduled fetch at {SLOTS_LABEL} IST")


async def stop_scheduler():
    """Graceful shutdown. Called from FastAPI teardown."""
    if scheduler.running:
        scheduler.shutdown(wait=False)
        logger.info("🔴 Mandi APScheduler stopped")
