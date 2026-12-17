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
