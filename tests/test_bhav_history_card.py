"""The /bhav district page's "भाव का इतिहास" card (6 Dec 2026).

What it must never do:
  • print a carried-forward rate as if it were traded on a day no mandi
    reported — that day reads "रिपोर्ट नहीं";
  • invent months the monthly record does not hold, or hide where it stops;
  • state anything in the FAQ schema the card does not visibly show;
  • sound like a forecast or a buy/sell call (LEGAL_RULES §1).
"""

from datetime import date, datetime

import pytest

from backend.routes import bhav

STATE, DISTRICT = "Uttar Pradesh", "Histtestpur"
# Two mandis. Nobody reports on 4 Nov (a gap day inside the window).
FEED = [
    ("Alpha APMC", "Dara", [(1, 2500), (2, 2510), (3, 2520), (5, 2540), (6, 2560)]),
    ("Beta APMC",  "Dara", [(1, 2480), (3, 2490), (5, 2500), (6, 2520)]),
]
# Monthly record built "in September": it stops at 2026-09.
MONTHS = [(y, m, 2000 + (y - 2023) * 100 + m * 10)
          for y in (2023, 2024, 2025, 2026) for m in range(1, 13)
          if not (y == 2026 and m > 9)]


@pytest.fixture()
def page(db_session, client):
    from backend.database.db import (MandiPrice, MandiPriceHistory, MandiLastSeen,
                                     MandiPriceMonthly)
    from backend.services.mandi_season_service import slice_key

    def _wipe():
        for model in (MandiPrice, MandiPriceHistory, MandiLastSeen, MandiPriceMonthly):
            db_session.query(model).filter(model.district == DISTRICT).delete()
        db_session.commit()

    _wipe()
    for market, variety, points in FEED:
        for day, modal in points:
            db_session.add(MandiPriceHistory(
                state=STATE, district=DISTRICT, market=market, commodity="Wheat",
                variety=variety, grade="FAQ", min_price=str(modal), max_price=str(modal),
                modal_price=str(modal), arrival_date=f"0{day}/11/2026",
                arrival_dt=date(2026, 11, day), group_key=f"{market}|{variety}",
                row_key=f"{market}|{variety}|{day}"))
        last_day, last = points[-1]
        db_session.add(MandiPrice(
            state=STATE, district=DISTRICT, market=market, commodity="Wheat",
            variety=variety, grade="FAQ", min_price=str(last), max_price=str(last),
            modal_price=str(last), arrival_date=f"0{last_day}/11/2026",
            fetched_at=datetime.utcnow()))
    sk = slice_key(STATE, DISTRICT, "Wheat")
    for y, m, v in MONTHS:
        db_session.add(MandiPriceMonthly(
            state=STATE, district=DISTRICT, commodity="Wheat", ym=f"{y}-{m:02d}",
            year=y, month=m, median_modal=v, min_modal=v - 50, max_modal=v + 50,
            n_rows=30, slice_key=sk, row_key=f"{sk}|{y}-{m:02d}"))
    db_session.add(MandiLastSeen(
        group_key="hist-test-wheat", commodity="Wheat", state=STATE, district=DISTRICT,
        market="Alpha APMC", min_price="2560", max_price="2560", modal_price="2560",
        arrival_date="06/11/2026", arrival_dt=date(2026, 11, 6)))
    db_session.commit()
    bhav._index, bhav._index_ts = {}, 0.0
    bhav._hist_cache.clear()
    try:
        yield client.get(f"/bhav/wheat/uttar-pradesh/{DISTRICT.lower()}").text
    finally:
        _wipe()
        bhav._index, bhav._index_ts = {}, 0.0
        bhav._hist_cache.clear()


def _card(page: str) -> str:
    start = page.index('id="km-trend"')
    return page[start:page.index("</section>", start)]


def test_card_is_there_with_three_views(page):
    card = _card(page)
    assert "गेहूं भाव का इतिहास" in card
    for t in ('data-t="d"', 'data-t="m"', 'data-t="y"'):
        assert t in card, t


def test_a_day_nobody_reported_is_not_given_a_price(page):
    """4 Nov: no mandi filed. The chart carries the 3 Nov rate across it; the
    table must not print that rate as 4 Nov's."""
    card = _card(page)
    assert "<td>4 नव</td><td class=\"gap\" colspan=\"2\">रिपोर्ट नहीं</td>" in card
    assert "<td>5 नव</td><td>₹" in card


def test_months_stop_where_the_record_stops(page):
    card = _card(page)
    assert "रिकॉर्ड सितंबर 2026 तक" in card
    assert "अक्टू 26" not in card and "नव 26" not in card   # never invented
    # the year table shows a dash, not a number, for a month not on record
    row = card[card.index("<td>अक्टूबर</td>"):]
    row = row[:row.index("</tr>")]
    assert row.endswith('<td class="gap">—</td>')


def test_comparisons_come_from_the_record(page):
    card = _card(page)
    # last year's November median from the month table
    nov_2025 = 2000 + 2 * 100 + 11 * 10
    assert "पिछले साल नवंबर" in card and f"₹{nov_2025:,}" in card
    # last month (October 2026) is not on record, so it is not offered
    assert "पिछला महीना" not in card


def test_faq_states_only_what_the_card_shows(page):
    nov_2025 = 2000 + 2 * 100 + 11 * 10
    assert "पिछले साल नवंबर में" in page
    assert f"नवंबर 2025 में" in page and f"₹{nov_2025:,} प्रति क्विंटल था" in page
    # yesterday (5 Nov) was a reported day, so the कल question is answered
    assert "कल " in page and "5 नवंबर 2026 को" in page


def test_no_forecast_or_trading_call(page):
    card = _card(page)
    assert "आगे के भाव का अनुमान नहीं" in card
    for banned in ("बेचें", "खरीदें", "अनुमानित भाव", "भविष्य", "होगा"):
        assert banned not in card, banned
