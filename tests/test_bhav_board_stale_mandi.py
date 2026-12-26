"""A tier-4 board over an old report never calls it today's price.

User report, 17 Dec 2026: /bhav/sugar/uttar-pradesh/muzaffarnagar read

    आज का चीनी भाव — मुज़फ्फरनगर मंडी
    📅 21 अक्टूबर 2026 …
    🕗 नया भाव रोज़ रात 11 बजे के बाद …

The mandi had not reported sugar for 57 days. The date was right, but the
headline called the price today's, and the note promised a new one tonight.
Tiers 2-3 already dropped "आज का" unless _is_current(); tier 4 did not.
"""

from datetime import date, datetime, timedelta

import pytest

from backend.routes import bhav

STATE, DISTRICT = "Uttar Pradesh", "Staletestpur"


def _seed(db_session, day: date):
    from backend.database.db import MandiPrice, MandiPriceHistory, MandiLastSeen
    ds = day.strftime("%d/%m/%Y")
    db_session.add(MandiPriceHistory(
        state=STATE, district=DISTRICT, market="Staletestpur", commodity="Sugar",
        variety="Sugar", grade="FAQ", min_price="4500", max_price="4500",
        modal_price="4500", arrival_date=ds, arrival_dt=day,
        group_key="st|Sugar", row_key=f"st|Sugar|{day}"))
    db_session.add(MandiPrice(
        state=STATE, district=DISTRICT, market="Staletestpur", commodity="Sugar",
        variety="Sugar", grade="FAQ", min_price="4500", max_price="4500",
        modal_price="4500", arrival_date=ds, fetched_at=datetime.utcnow()))
    db_session.add(MandiLastSeen(
        group_key="stale-test-sugar", commodity="Sugar", state=STATE, district=DISTRICT,
        market="Staletestpur", min_price="4500", max_price="4500", modal_price="4500",
        arrival_date=ds, arrival_dt=day))
    db_session.commit()


def _wipe(db_session):
    from backend.database.db import MandiPrice, MandiPriceHistory, MandiLastSeen
    for model in (MandiPrice, MandiPriceHistory, MandiLastSeen):
        db_session.query(model).filter(model.district == DISTRICT).delete()
    db_session.commit()
    bhav._index, bhav._index_ts = {}, 0.0
    bhav._hist_cache.clear()


@pytest.fixture()
def render(db_session, client):
    def _go(day: date) -> str:
        _wipe(db_session)
        _seed(db_session, day)
        bhav._index, bhav._index_ts = {}, 0.0
        page = client.get(f"/bhav/sugar/uttar-pradesh/{DISTRICT.lower()}").text
        start = page.index('<section class="kb"')
        return page[start:page.index("</section>", start)]
    try:
        yield _go
    finally:
        _wipe(db_session)


def _h1(board: str) -> str:
    return board[board.index("<h1>"):board.index("</h1>")]


def test_old_report_is_not_called_todays(render):
    board = render(date.today() - timedelta(days=57))
    assert "आज का" not in _h1(board)
    assert "आज का" not in board[:board.index(">")], "aria-label calls it today's"
    assert "नया भाव" not in board, "promises a nightly price this mandi does not send"
    assert "कोई सरकारी रिपोर्ट नहीं आई" in board
    assert "आज का नहीं" in board


def test_history_card_names_the_old_date():
    from datetime import date as _d
    end = date.today() - timedelta(days=57)
    card = bhav._history_card(crop_hi="चीनी", place_hi="X", daily=None, months=[],
                              facts={"last_year": ("2025-10", 3000)},
                              today_avg=4500, end=end)
    assert "आज · औसत" not in card
    assert f"{bhav._hi_day(end)} · औसत" in card
    fresh = bhav._history_card(crop_hi="चीनी", place_hi="X", daily=None, months=[],
                               facts={"last_year": ("2025-10", 3000)},
                               today_avg=4500, end=_d.today())
    assert "आज · औसत" in fresh


def test_current_report_keeps_todays_wording(render):
    board = render(date.today())
    assert "आज का" in _h1(board)
    assert "कोई सरकारी रिपोर्ट नहीं आई" not in board


# ── the other tiers (checked on the live site 18 Dec 2026) ──────────────
# State pages said "मेघालय में केला का भाव आज" over 15 Sep prices, and the
# place hubs "तिरुवारूर मंडी भाव आज" + "हर फसल का आज का भाव है" over 25 Sep.
# A made-up state keeps every real row in the test database out of these
# pages' freshness, which is the newest date of anything in the state.
H_STATE, H_DIST = "Staletestland", "Oldtown"


@pytest.fixture()
def stale_state(db_session, client):
    from backend.database.db import MandiPrice, MandiPriceHistory, MandiLastSeen

    def _wipe():
        for model in (MandiPrice, MandiPriceHistory, MandiLastSeen):
            db_session.query(model).filter(model.state == H_STATE).delete()
        db_session.commit()
        bhav._index, bhav._index_ts = {}, 0.0
        bhav._hist_cache.clear()

    _wipe()
    day = date.today() - timedelta(days=84)
    ds = day.strftime("%d/%m/%Y")
    for crop in ("Potato", "Onion"):
        db_session.add(MandiPriceHistory(
            state=H_STATE, district=H_DIST, market="Oldtown APMC", commodity=crop,
            variety="Other", grade="FAQ", min_price="900", max_price="1100",
            modal_price="1000", arrival_date=ds, arrival_dt=day,
            group_key=f"ot|{crop}", row_key=f"ot|{crop}|{day}"))
        db_session.add(MandiPrice(
            state=H_STATE, district=H_DIST, market="Oldtown APMC", commodity=crop,
            variety="Other", grade="FAQ", min_price="900", max_price="1100",
            modal_price="1000", arrival_date=ds, fetched_at=datetime.utcnow()))
        db_session.add(MandiLastSeen(
            group_key=f"stale-state-{crop}", commodity=crop, state=H_STATE,
            district=H_DIST, market="Oldtown APMC", min_price="900", max_price="1100",
            modal_price="1000", arrival_date=ds, arrival_dt=day))
    db_session.commit()
    bhav._index, bhav._index_ts = {}, 0.0
    try:
        yield client
    finally:
        _wipe()


def _get(client, url):
    r = client.get(url)
    assert r.status_code == 200, (url, r.status_code)
    return r.text


def _visible_h1(page: str) -> str:
    import re
    m = re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S)
    return re.sub(r"<[^>]+>", "", m.group(1)) if m else ""


def test_state_crop_page_drops_today_over_old_prices(stale_state):
    page = _get(stale_state, "/bhav/potato/staletestland")
    assert "आज" not in _visible_h1(page)


def test_place_hubs_drop_today_over_old_prices(stale_state):
    page = _get(stale_state, "/bhav/rajya/staletestland")
    assert "आज" not in _visible_h1(page)
    page = _get(stale_state, "/bhav/rajya/staletestland/oldtown")
    assert "आज" not in _visible_h1(page)
    assert "हर फसल का आज का भाव है" not in page
    assert "मंडियों का आज का न्यूनतम" not in page
    assert "· 0 फसलें" not in page


def test_stale_h1_strips_marathi_today():
    assert bhav._stale_h1("पुणे बाजार भाव आजचे", False) == "पुणे बाजार भाव"
    assert bhav._stale_h1("पुणे बाजार भाव आजचे", True) == "पुणे बाजार भाव आजचे"
