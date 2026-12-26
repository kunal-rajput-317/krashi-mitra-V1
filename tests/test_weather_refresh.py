"""The 2-hourly weather refresh — services/weather_service.py.

Until 26 Dec 2026 each of the 75 districts was saved with its own commit on
the web server's event loop. Every commit was a new Neon connection (NullPool),
so visitors waited while it ran. Pinned here:
  * nothing in the run touches the database on the event loop thread;
  * a run is one save, not one per district;
  * a failed district is tried once more, keeps its old values and is marked
    stale if it fails again; a bad key or used-up quota is not retried.
"""
import asyncio
import threading
from datetime import datetime, timedelta

import httpx
import pytest

from backend.services import weather_service as ws

TOTAL = len(ws.UP_DISTRICT_CITY_MAP)
OK = {
    "cod": 200, "main": {"temp": 21.5, "feels_like": 21, "humidity": 60},
    "wind": {"speed": 2.5}, "weather": [{"description": "clear sky", "icon": "01d"}],
}


@pytest.fixture()
def run(db_engine, monkeypatch):
    """run(handler) -> (sync-log calls, OWM calls per district, saves)."""
    def wipe():
        db = ws.SessionLocal()
        db.query(ws.WeatherCache).delete()
        db.query(ws.WeatherHistory).delete()
        db.commit()
        db.close()

    wipe()
    monkeypatch.setenv("OPENWEATHER_API_KEY", "test-key")
    by_coord = {(str(la), str(lo)): d for d, (la, lo) in ws.UP_DISTRICT_COORDS.items()}
    real_client, real_store, real_sleep = httpx.AsyncClient, ws._store, asyncio.sleep
    monkeypatch.setattr(ws.asyncio, "sleep", lambda s: real_sleep(0))

    def go(handler):
        calls, logs, saves = {}, [], []

        def respond(request):
            q = request.url.params
            d = by_coord[(q["lat"], q["lon"])]
            calls[d] = calls.get(d, 0) + 1
            return handler(d, calls[d])

        def store(rows, failed):
            saves.append(threading.current_thread())
            return real_store(rows, failed)

        def log(*a):
            logs.append((a, threading.current_thread()))

        monkeypatch.setattr(ws.httpx, "AsyncClient", lambda: real_client(
            transport=httpx.MockTransport(respond)))
        monkeypatch.setattr(ws, "_store", store)
        monkeypatch.setattr(ws, "record_sync", log)
        asyncio.run(ws.refresh_all_districts())
        return logs, calls, saves

    yield go
    wipe()


def ok(d, n):
    return httpx.Response(200, json=OK)


def _cache():
    db = ws.SessionLocal()
    try:
        return {r.district: (r.temperature, r.is_stale) for r in db.query(ws.WeatherCache)}
    finally:
        db.close()


def test_one_save_for_all_districts_and_never_on_the_event_loop(run):
    logs, calls, saves = run(ok)
    assert len(saves) == 1
    assert saves[0] is not threading.main_thread()
    assert logs[0][1] is not threading.main_thread()
    assert logs[0][0][1:4] == ("success", TOTAL, f"{TOTAL}/{TOTAL} districts updated")
    assert set(calls.values()) == {1} and len(calls) == TOTAL
    assert len(_cache()) == TOTAL
    assert set(_cache().values()) == {(21.5, False)}


def test_second_run_updates_rows_and_purges_old_history(run):
    run(ok)
    db = ws.SessionLocal()
    old = db.query(ws.WeatherHistory).first()
    old.fetched_at = datetime.utcnow() - timedelta(days=8)
    db.commit()
    db.close()
    run(ok)
    assert len(_cache()) == TOTAL
    db = ws.SessionLocal()
    assert db.query(ws.WeatherHistory).count() == 2 * TOTAL - 1
    db.close()


def test_a_timeout_is_tried_once_more(run):
    def flaky(d, n):
        if d == "Agra" and n == 1:
            raise httpx.ReadTimeout("slow")
        return ok(d, n)

    logs, calls, _ = run(flaky)
    assert calls["Agra"] == 2 and sum(calls.values()) == TOTAL + 1
    assert logs[0][0][1] == "success"


def test_a_district_that_fails_twice_keeps_its_old_weather_marked_stale(run):
    run(ok)
    logs, calls, _ = run(lambda d, n: httpx.Response(500, json={"cod": 500})
                         if d == "Agra" else ok(d, n))
    assert calls["Agra"] == 2
    assert logs[0][0][1:4] == ("partial", TOTAL - 1,
                               f"{TOTAL - 1}/{TOTAL} districts updated, 1 failed")
    cache = _cache()
    assert cache.pop("Agra") == (21.5, True)
    assert set(cache.values()) == {(21.5, False)}


@pytest.mark.parametrize("code", [401, 429])
def test_bad_key_or_used_up_quota_is_not_retried(run, code):
    logs, calls, _ = run(lambda d, n: httpx.Response(code, json={"cod": code}))
    assert set(calls.values()) == {1}
    assert logs[0][0][1:3] == ("failed", 0)


def test_a_failed_save_is_logged_as_failed(monkeypatch):
    logs = []

    async def fetched(districts, key):
        return {"Agra": {}}

    def broken(rows, failed):
        raise RuntimeError("db down")

    monkeypatch.setenv("OPENWEATHER_API_KEY", "test-key")
    monkeypatch.setattr(ws, "_fetch_all", fetched)
    monkeypatch.setattr(ws, "_store", broken)
    monkeypatch.setattr(ws, "record_sync", lambda *a: logs.append(a))
    with pytest.raises(RuntimeError):
        asyncio.run(ws.refresh_all_districts())
    assert logs[0][1:3] == ("failed", 0)
