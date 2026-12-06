"""The /bhav district board prints only what was reported on its own date.

Reproduces /bhav/wheat/uttar-pradesh/lucknow as it served on 7 Dec 2026:

    board date        2 दिसंबर 2026
    आम भाव            ₹2,706   = (Dara ₹2,850 from 30 Nov + Mill Quality ₹2,562
                                  from 2 Dec) / 2 — a rate nobody traded
    अधिकतम            ₹2,850   (the 30 Nov lot, under "2 दिसंबर")
    कल से             -0.2%    (nothing was reported on 1 Dec)
    🟢 बेचने के लिए अच्छा दिन   (a sell call, LEGAL_RULES §1, resting on the
                                 carried 30 Nov lot)

Same shape here: one mandi, two varieties; Dara last reported two days
before the board's date, after an 11% jump; Mill Quality reported on it.
"""

from datetime import date, datetime

import pytest

from backend.routes import bhav

STATE, DISTRICT = "Uttar Pradesh", "Samedinpur"
# (variety, [(date, modal), ...]) — newest last. No report on 1 Dec.
FEED = [
    ("Dara",         [(date(2026, 11, 26), 2560), (date(2026, 11, 27), 2558),
                      (date(2026, 11, 30), 2850)]),
    ("Mill Quality", [(date(2026, 11, 26), 2584), (date(2026, 11, 27), 2578),
                      (date(2026, 11, 30), 2575), (date(2026, 12, 2), 2562)]),
]


@pytest.fixture()
def page(db_session, client):
    from backend.database.db import MandiPrice, MandiPriceHistory, MandiLastSeen

    def _wipe():
        for model in (MandiPrice, MandiPriceHistory, MandiLastSeen):
            db_session.query(model).filter(model.district == DISTRICT).delete()
        db_session.commit()

    _wipe()
    for variety, points in FEED:
        for d, modal in points:
            db_session.add(MandiPriceHistory(
                state=STATE, district=DISTRICT, market="Banthara APMC", commodity="Wheat",
                variety=variety, grade="FAQ", min_price=str(modal), max_price=str(modal),
                modal_price=str(modal), arrival_date=d.strftime("%d/%m/%Y"),
                arrival_dt=d, group_key=f"bt|{variety}", row_key=f"bt|{variety}|{d}"))
        last_d, last = points[-1]
        db_session.add(MandiPrice(
            state=STATE, district=DISTRICT, market="Banthara APMC", commodity="Wheat",
            variety=variety, grade="FAQ", min_price=str(last), max_price=str(last),
            modal_price=str(last), arrival_date=last_d.strftime("%d/%m/%Y"),
            fetched_at=datetime.utcnow()))
    db_session.add(MandiLastSeen(
        group_key="same-day-test-wheat", commodity="Wheat", state=STATE, district=DISTRICT,
        market="Banthara APMC", min_price="2562", max_price="2562", modal_price="2562",
        arrival_date="02/12/2026", arrival_dt=date(2026, 12, 2)))
    db_session.commit()
    bhav._index, bhav._index_ts = {}, 0.0
    bhav._hist_cache.clear()
    try:
        yield client.get(f"/bhav/wheat/uttar-pradesh/{DISTRICT.lower()}").text
    finally:
        _wipe()
        bhav._index, bhav._index_ts = {}, 0.0
        bhav._hist_cache.clear()


def _board(page: str) -> str:
    start = page.index('<section class="kb"')
    return page[start:page.index("</section>", start)]


def test_board_numbers_are_the_boards_own_day(page):
    board = _board(page)
    assert "2 दिसंबर 2026" in board
    assert "₹2,562<small>" in board                  # the one 2 Dec report
    assert "₹2,706" not in board, "a 30 Nov rate is back in the 2 Dec average"
    assert "₹2,850" not in board, "the 30 Nov lot is back as the 2 Dec maximum"


def test_board_says_older_rates_are_left_out(page):
    assert "1 पुराने भाव इसमें नहीं जोड़े" in _board(page)
    # ...and the card below still shows that rate, with its own date.
    assert "30 नवंबर का भाव" in page


def test_move_is_dated_from_the_real_previous_report(page):
    """Mill Quality's own move, ₹2,575 → ₹2,562, measured from 30 Nov."""
    board = _board(page)
    assert '<span class="k">30 नव से</span>' in board
    assert "▼ -0.5%" in board
    assert '<span class="k">कल से</span>' not in board


def test_no_sell_call(page):
    """The note beside the rate states the record, never a call. (The tray's
    "खरीदें/बेचें" button opens Krashi Bazar and is not part of the note.)"""
    board = _board(page)
    note = board[board.index('<div class="kb-note">'):]
    note = note[:note.index('<div class="kb-tray">')]
    for banned in ("बेचने के लिए", "बेचें", "खरीदें", "अच्छा दिन"):
        assert banned not in note, banned
    assert "बेचने के लिए अच्छा दिन" not in page
    # Mill Quality against its own week (2584, 2578, 2575): within 2.5%.
    assert "पिछले 7 दिन जैसा" in note


def test_history_row_matches_the_board(page):
    card = page[page.index('id="km-trend"'):]
    assert "<td>2 दिस</td><td>₹2,562</td>" in card
    assert "<td>1 दिस</td><td class=\"gap\" colspan=\"2\">रिपोर्ट नहीं</td>" in card
    # 30 Nov is the average of what was reported that day.
    assert f"<td>30 नव</td><td>₹{round((2850 + 2575) / 2):,}</td>" in card
