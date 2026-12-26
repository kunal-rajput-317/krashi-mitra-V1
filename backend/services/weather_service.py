# ============================================================
# backend/services/weather_service.py
# KrashiMitra — Weather Service
# ============================================================
# CHANGED IN THIS STEP:
#   + refresh_all_districts()  — called by scheduler every 2h
#   + _fetch_one()             — fetches ONE district from OWM (no DB)
#   + _store()                 — saves the whole run in one transaction
#   + get_farming_tip()        — unchanged, kept here
#   + fetch_weather()          — now reads from DB only (stub;
#                                fully wired in Response 5)
# NO direct OWM calls happen during user requests.
# ============================================================

import os
import logging
import asyncio
import httpx

from datetime import datetime, timedelta

from backend.database.db import (
    SessionLocal,
    WeatherCache,
    WeatherHistory,
    UP_DISTRICT_CITY_MAP,
    UP_DISTRICT_COORDS,
)
from backend.services.sync_log_service import record_sync

logger = logging.getLogger("krishi.weather_service")


# ── Farming Tip Logic (unchanged) ───────────────────────────

def get_farming_tip(temp: float, humidity: float, wind: float, desc: str) -> str:
    """Return a farming tip based on current weather conditions."""
    desc_lower = desc.lower()
    if "rain" in desc_lower or "drizzle" in desc_lower:
        return "🌧️ बारिश की संभावना — आज कीटनाशक छिड़काव न करें।"
    elif "storm" in desc_lower or "thunder" in desc_lower:
        return "⛈️ आंधी-तूफान — खेत में काम न करें, सुरक्षित रहें।"
    elif "snow" in desc_lower:
        return "❄️ बर्फबारी — फसलों को ढकें, पाले से बचाएं।"
    elif temp > 42:
        return "🔥 अत्यधिक गर्मी — सिंचाई दोगुनी करें, दोपहर में काम न करें।"
    elif temp > 35:
        return "🌡️ बहुत गर्म — सिंचाई की आवृत्ति बढ़ाएं।"
    elif temp < 5:
        return "🥶 पाले का खतरा — फसलों को रात में ढकें।"
    elif temp < 10:
        return "🧊 ठंड अधिक — फसलों को पाले से बचाएं।"
    elif humidity > 85:
        return "💧 अधिक नमी — फफूंद रोग का खतरा, निगरानी रखें।"
    elif humidity > 75:
        return "🍄 उच्च आर्द्रता — फसल में फंगस की जांच करें।"
    elif wind > 30:
        return "💨 तेज़ हवाएं — खाद और स्प्रे छिड़काव न करें।"
    elif wind > 20:
        return "🌬️ हवा तेज़ है — उर्वरक छिड़काव से बचें।"
    else:
        return "✅ खेती के लिए अच्छा मौसम — सामान्य कार्य जारी रखें।"


# ── Single District Fetch (network only) ────────────────────

# Statuses where asking again at once cannot help: bad key, quota used up.
_NO_RETRY = {401, 429}


async def _fetch_one(
    district: str,
    city: str,
    api_key: str,
    client: httpx.AsyncClient,
) -> tuple[dict | None, bool]:
    """
    Fetch weather for ONE district from OWM, by the district HQ's
    coordinates (see UP_DISTRICT_COORDS). `city` is only the human
    label stored on the row.
    Returns (row, retry): row is None on failure, and retry says whether
    a second attempt is worth making. Never touches the database.
    """
    coords = UP_DISTRICT_COORDS.get(district)
    if not coords:
        logger.error(f"❌ No coordinates for district: {district}")
        return None, False

    lat, lon = coords
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "lat":   lat,
        "lon":   lon,
        "appid": api_key,
        "units": "metric",
    }

    try:
        res  = await client.get(url, params=params, timeout=12)
        data = res.json()

        if data.get("cod") != 200:
            logger.warning(
                f"⚠️  OWM rejected {district} ({lat},{lon}) — "
                f"cod={data.get('cod')} {data.get('message', '')}"
            )
            return None, res.status_code not in _NO_RETRY

        temp      = data["main"]["temp"]
        humidity  = data["main"]["humidity"]
        wind      = data["wind"]["speed"]
        desc      = data["weather"][0]["description"].title()
        icon_code = data["weather"][0]["icon"]

        return {
            "district":          district,
            "city":              city,
            "temperature":       temp,
            "feels_like":        data["main"]["feels_like"],
            "humidity":          humidity,
            "wind_speed":        wind,
            # rain key only present when it actually rains
            "rainfall":          data.get("rain", {}).get("1h", 0.0),
            "weather_condition": desc,
            "icon_url":          f"https://openweathermap.org/img/wn/{icon_code}@2x.png",
            "farming_tip":       get_farming_tip(temp, humidity, wind, desc),
            "fetched_at":        datetime.utcnow(),
        }, False

    except httpx.TimeoutException:
        logger.error(f"⏱️  Timeout fetching {district} ({city})")
        return None, True

    except Exception as e:
        logger.error(f"❌ Error fetching {district}: {e}")
        return None, True


async def _fetch_all(districts: list, api_key: str) -> dict:
    """Fetch (district, city) pairs, 10 at a time with a 1 s pause between
    batches, then try the failed ones once more. Returns {district: row}."""
    batch_size = 10
    rows: dict = {}
    todo = districts
    async with httpx.AsyncClient() as client:
        for attempt in (1, 2):
            again = []
            for i in range(0, len(todo), batch_size):
                if i or attempt > 1:
                    await asyncio.sleep(1)
                batch   = todo[i : i + batch_size]
                results = await asyncio.gather(*[
                    _fetch_one(district, city, api_key, client)
                    for district, city in batch
                ])
                for pair, (row, retry) in zip(batch, results):
                    if row:
                        rows[pair[0]] = row
                    elif retry:
                        again.append(pair)
            if not again:
                break
            if attempt == 1:
                logger.info(f"🔁 Retrying {len(again)} district(s) once")
            todo = again
    return rows


# ── Save a whole run ─────────────────────────────────────────

def _store(rows: dict, failed: list) -> int:
    """
    Save one run in ONE transaction: upsert weather_cache, append to the
    7-day history, mark `failed` districts stale (their old values are still
    served, with a warning) and purge history older than 7 days. Returns the
    number of history rows purged.

    Blocking, so call it through asyncio.to_thread. Until 26 Dec 2026 every
    district committed separately on the web server's event loop. The engine
    uses NullPool, so that was 75 new Neon connections per run, each one
    pausing every visitor's request.
    """
    db = SessionLocal()
    try:
        cached = {r.district: r for r in db.query(WeatherCache).all()}
        now    = datetime.utcnow()

        for district, data in rows.items():
            row = cached.get(district)
            if row is None:
                row = WeatherCache(state="Uttar Pradesh")
                db.add(row)
            for field, value in data.items():
                setattr(row, field, value)
            row.updated_at = now
            row.is_stale   = False
            db.add(WeatherHistory(state="Uttar Pradesh", **data))

        for district in failed:
            if district in cached:
                cached[district].is_stale   = True
                cached[district].updated_at = now

        purged = (
            db.query(WeatherHistory)
            .filter(WeatherHistory.fetched_at < now - timedelta(days=7))
            .delete(synchronize_session=False)
        )
        db.commit()
        return purged
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


# ── Scheduler Entry Point ────────────────────────────────────

async def refresh_all_districts():
    """
    Called by APScheduler every 2 hours, on the web server's event loop.
    Fetches all 75 UP districts first (async, no database), then saves them
    together on a worker thread, so visitors are never kept waiting.
    """
    start_time = datetime.utcnow()

    api_key = os.getenv("OPENWEATHER_API_KEY", "")
    if not api_key:
        logger.error("❌ OPENWEATHER_API_KEY not set — skipping weather refresh")
        await asyncio.to_thread(
            record_sync, "weather", "failed", 0,
            "OPENWEATHER_API_KEY not set — refresh skipped", start_time)
        return

    districts = list(UP_DISTRICT_CITY_MAP.items())   # list of (district, city)
    total     = len(districts)
    logger.info(f"🌦️  Starting weather refresh — {total} districts")

    rows: dict = {}
    try:
        rows   = await _fetch_all(districts, api_key)
        failed = [d for d, _ in districts if d not in rows]
        purged = await asyncio.to_thread(_store, rows, failed)
        if purged:
            logger.info(f"🗑️  Purged {purged} history rows older than 7 days")
    except Exception as e:
        logger.error(f"❌ Weather refresh crashed: {e}")
        # The save is all or nothing, so a crash means 0 districts updated.
        await asyncio.to_thread(
            record_sync, "weather", "failed", 0,
            f"refresh crashed, nothing saved ({len(rows)}/{total} fetched): {e}",
            start_time)
        raise

    elapsed = (datetime.utcnow() - start_time).total_seconds()
    logger.info(
        f"🏁 Weather refresh complete — "
        f"✅ {len(rows)} ok | ❌ {len(failed)} failed | "
        f"⏱️  {elapsed:.0f}s elapsed"
    )

    # Record this run so the admin panel shows when weather last synced.
    status = "success" if not failed else ("partial" if rows else "failed")
    await asyncio.to_thread(
        record_sync, "weather", status, len(rows),
        f"{len(rows)}/{total} districts updated"
        + (f", {len(failed)} failed" if failed else ""),
        start_time,
    )


# ── DB-first fetch (used by route — fully wired in Response 5) ──

async def fetch_weather(district: str) -> dict:
    """
    Serve weather entirely from DB — no OWM call.
    Fully implemented in Response 5 (weather.py route update).
    This stub preserves compatibility so the app stays runnable.
    """
    db = SessionLocal()
    try:
        row = db.query(WeatherCache).filter(
            WeatherCache.district == district
        ).first()

        if not row:
            return {
                "success": False,
                "message": f"'{district}' का मौसम डेटा अभी उपलब्ध नहीं — कृपया कुछ देर बाद पुनः प्रयास करें।",
                "data":    {}
            }

        return {
            "success": True,
            "message": "stale" if row.is_stale else "",
            "data": {
                "district":         row.district,
                "temperature":      row.temperature,
                "feels_like":       row.feels_like,
                "humidity":         row.humidity,
                "wind_speed":       row.wind_speed,
                "rainfall":         row.rainfall,
                "weather_condition":row.weather_condition,
                "icon_url":         row.icon_url,
                "farming_tip":      row.farming_tip,
                "fetched_at":       row.fetched_at.isoformat() if row.fetched_at else None,
                "is_stale":         row.is_stale,
            }
        }
    finally:
        db.close()