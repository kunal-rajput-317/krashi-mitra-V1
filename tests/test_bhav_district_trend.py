"""The /bhav district page must quote ONE number, not three.

Reproduces /bhav/wheat/uttar-pradesh/bijnor exactly as it served on 6 Aug 2026,
where the price panel and the chart under it disagreed in front of the farmer:

    headline          ₹2,615   (average of 4 rows across 3 mandis)
    ▲ +0.9% कल से              (unweighted mean of the per-row change_pct)
    4-दिन औसत ₹2,651           (Bijnaur APMC's "Other" variety, alone)
    chart, last point ₹2,650   (the same single variety)

Three different row sets, three different bases, three different answers to
"what is wheat worth in Bijnor today". The chart was `max(sparks, key=len)` —
whichever single mandi+variety had reported most often — drawn under a heading
naming the whole district, with an axis that counted data points and called
them days.

The fixture below keeps every property that made the live page wrong:
  • the longest-spark row (Bijnaur/Other, 2650) is NOT the district average;
  • two rows tie on report count, so the old code's tie-break was list order;
  • the mandis report on different days, and one (Nagina) reported once, days
    ago — so index-aligning the sparks would compare Monday to Thursday.
"""

from datetime import date, datetime

import pytest

from backend.routes import bhav

STATE, DISTRICT = "Uttar Pradesh", "Trendtestpur"
END_ISO = "2026-08-06"

# (market, variety, [(day-of-August, modal), ...]) — newest last.
FEED = [
    ("Bijnaur APMC", "Other",  [(3, 2675), (4, 2690), (5, 2590), (6, 2650)]),
    ("Haldaur APMC", "Medium", [(4, 2610), (5, 2600), (6, 2620)]),
    ("Bijnaur APMC", "Dara",   [(3, 2599), (4, 2585), (5, 2593), (6, 2585)]),
    ("Nagina APMC",  "Other",  [(2, 2605)]),
]
HEADLINE = round((2650 + 2620 + 2585 + 2605) / 4)   # 2615, as the live page read
# Since 7 Dec 2026 the board averages only the rows reported on its own date
# (6 Aug). Nagina last reported on 2 Aug, so it stays a dated card below the
# board and is not in the number printed beside "6 अगस्त".
SAME_DAY = round((2650 + 2620 + 2585) / 3)          # 2618


@pytest.fixture()
def district(db_session):
    """The snapshot the page renders, plus the history the trend is built from.

    Both tables, because that is the real shape: mandi_prices holds one merged
    row per line-item (a mandi that went quiet keeps its last rate) and
    mandi_price_history holds the dated rows behind it.
    """
    from backend.database.db import MandiPrice, MandiPriceHistory

    def _wipe():
        for model in (MandiPrice, MandiPriceHistory):
            db_session.query(model).filter(model.district == DISTRICT).delete()
        db_session.commit()

    _wipe()
    for market, variety, points in FEED:
        for day, modal in points:
            db_session.add(MandiPriceHistory(
                state=STATE, district=DISTRICT, market=market, commodity="Wheat",
                variety=variety, grade="FAQ",
                min_price=str(modal), max_price=str(modal), modal_price=str(modal),
                arrival_date=f"0{day}/08/2026", arrival_dt=date(2026, 8, day),
                group_key=f"{market}|{variety}", row_key=f"{market}|{variety}|{day}",
            ))
        last_day, last_modal = points[-1]
        db_session.add(MandiPrice(
            state=STATE, district=DISTRICT, market=market, commodity="Wheat",
            variety=variety, grade="FAQ",
            min_price=str(last_modal), max_price=str(last_modal),
            modal_price=str(last_modal),
            spark=",".join(str(m) for _, m in points),
            arrival_date=f"0{last_day}/08/2026", fetched_at=datetime.utcnow(),
        ))
    db_session.commit()
    yield
    _wipe()


@pytest.fixture()
def prices(district):
    rows = bhav._rows_for("Wheat", state=STATE, district=DISTRICT)
    assert len(rows) == len(FEED), "fixture did not load"
    return rows


def test_headline_is_still_the_district_average(prices):
    """_stats itself still averages whatever it is given."""
    assert bhav._stats(prices)["avg"] == HEADLINE


def test_board_averages_only_its_own_day(prices):
    """The number printed beside the date is built from that date's reports.
    Nagina's 2 Aug ₹2,605 is four days old and must not be in it."""
    today = bhav._newest_day_rows(prices)
    assert {p["market"] for p in today} == {"Bijnaur APMC", "Haldaur APMC"}
    assert bhav._stats(today)["avg"] == SAME_DAY


def test_chart_ends_on_the_headline_price(prices):
    """The one guarantee the whole fix exists for: the last point of the trend
    line IS the big number above it. It used to be ₹2,650 under a ₹2,615."""
    series = bhav._district_series(prices, END_ISO, SAME_DAY)

    assert series, "a district with four reporting days must draw a chart"
    assert series[-1] == SAME_DAY


def test_trend_is_the_district_not_its_chattiest_mandi(prices):
    """The old series was one mandi+variety's spark. Assert we did not simply
    reproduce it under a new name."""
    sparks = [[v for v in (bhav._num(x) for x in (p.get("spark") or [])) if v]
              for p in prices]
    old = max(sparks, key=len)
    series = bhav._district_series(prices, END_ISO, SAME_DAY)

    assert old[-1] == 2650, "fixture no longer reproduces the reported bug"
    assert series != old
    assert series[-1] != old[-1]


def test_one_point_per_calendar_day(prices):
    """Points are days, not reports.

    The window opens on the district's earliest reported day (2 Aug, Nagina)
    and closes on the page's own data date (6 Aug) — five consecutive days,
    even though no single mandi filed on all five.
    """
    series = bhav._district_series(prices, END_ISO, SAME_DAY)

    assert len(series) == (date(2026, 8, 6) - date(2026, 8, 2)).days + 1 == 5


def test_each_day_is_what_was_reported_that_day(prices):
    """A day's point is the average of the rates REPORTED that day — no rate
    carried in from another day (7 Dec 2026: Lucknow wheat's "2 दिसंबर ₹2,706"
    held a 30 Nov lot). 2 Aug is Nagina alone because Nagina alone reported."""
    series = bhav._district_series(prices, END_ISO, SAME_DAY)

    assert series == [2605,
                      round((2675 + 2599) / 2),
                      round((2690 + 2610 + 2585) / 3),
                      round((2590 + 2600 + 2593) / 3),
                      SAME_DAY]


def test_day_move_is_like_for_like(prices):
    """The move compares the mandis that reported on 6 Aug with THEIR OWN
    5 Aug reports, so a change in which mandis reported cannot show up as a
    price move. All three last reported on 5 Aug, so it is "कल से"."""
    d = bhav._district_daily(prices, END_ISO, SAME_DAY)
    rupees, pct, prev = d["moves"][date(2026, 8, 6)]

    assert rupees == round((2650 + 2620 + 2585 - 2590 - 2600 - 2593) / 3)   # +24
    assert pct == round((7855 - 7783) / 7783 * 100, 1)
    assert prev == date(2026, 8, 5)
    assert bhav._move_label(prev, date(2026, 8, 6)) == "कल से"


def test_move_after_a_gap_names_the_real_date():
    """A previous report two days back is not "कल"."""
    assert bhav._move_label(date(2026, 11, 30), date(2026, 12, 2)) == "30 नव से"
    assert bhav._move_label(None, date(2026, 12, 2)) == "पिछली रिपोर्ट से"


def test_single_reporting_day_draws_nothing(db_session, district):
    """One day of history is not a trend. Better no chart than a straight line
    presented as one — the per-mandi sparklines still carry the movement."""
    from backend.database.db import MandiPriceHistory

    db_session.query(MandiPriceHistory).filter(
        MandiPriceHistory.district == DISTRICT,
        MandiPriceHistory.arrival_dt < date(2026, 8, 6)).delete()
    db_session.commit()

    rows = bhav._rows_for("Wheat", state=STATE, district=DISTRICT)
    assert bhav._district_series(rows, END_ISO, SAME_DAY) == []


def test_no_reported_date_draws_nothing(prices):
    """Without a date to end on there is no window, and dead-reckoning one from
    the clock would date the line by the visit instead of by the data."""
    assert bhav._district_series(prices, "", SAME_DAY) == []


def test_axis_counts_days_not_points():
    """N daily points span N-1 days. The label used to print N."""
    svg = bhav._chart([2600, 2610, 2590, 2620, 2615])

    assert "4 दिन पहले" in svg
    assert "5 दिन पहले" not in svg


# ── the whole panel, rendered ────────────────────────────────

@pytest.fixture()
def page(district, db_session, client):
    """The real tier-4 HTML. The index is rebuilt off mandi_last_seen, which is
    also what dates the page (_fresh_iso) — so the chart's window closes on the
    same day the sitemap's <lastmod> claims."""
    from backend.database.db import MandiLastSeen

    seen = MandiLastSeen(
        group_key="trend-test-wheat", commodity="Wheat", state=STATE,
        district=DISTRICT, market="Bijnaur APMC",
        min_price="2585", max_price="2650", modal_price="2650",
        arrival_date="06/08/2026", arrival_dt=date(2026, 8, 6))
    db_session.add(seen)
    db_session.commit()
    bhav._index, bhav._index_ts = {}, 0.0
    try:
        yield client.get(f"/bhav/wheat/uttar-pradesh/{DISTRICT.lower()}").text
    finally:
        db_session.delete(seen)
        db_session.commit()
        bhav._index, bhav._index_ts = {}, 0.0


def test_rendered_panel_quotes_one_number(page):
    """End to end: the headline, the week note and the chart heading are the
    three places the page used to contradict itself."""
    assert "₹2,618<small>" in page
    assert "₹2,615<small>" not in page, "a 2 Aug rate is back in the 6 Aug average"
    # Like-for-like move, as its own board row: "कल से ······ ▲ +0.9%".
    assert ('<span class="k">कल से</span><span class="dt"></span>'
            '<span class="v"><span class="up">▲ +0.9%</span></span>') in page
    # The same three mandis against their own previous 7 days; no advice.
    assert "पिछले 7 दिन जैसा" in page
    assert "इन्हीं मंडियों का 7 दिन का औसत ₹2,616" in page
    assert "बेचने के लिए" not in page
    assert "1 पुराने भाव इसमें नहीं जोड़े" in page
    # The history card (6 Dec 2026) took over the trend card; the day count
    # sits in the caption under the daily line.
    assert "गेहूं भाव का इतिहास" in page
    assert "पिछले 5 दिन ·" in page
    assert "4 दिन पहले" in page


def test_rendered_chart_line_ends_on_the_headline(page):
    """Read the ₹ gridline labels back out of the SVG: the panel's ₹2,615 has to
    be inside the range the line is drawn against, and the old ₹2,651 four-day
    average must be gone."""
    import re

    chart = page[page.index("गेहूं भाव का इतिहास"):]
    chart = chart[:chart.index("</svg>")]
    labels = [int(v.replace(",", ""))
              for v in re.findall(r'text-anchor="end">₹([\d,]+)</text>', chart)]

    assert labels, "chart lost its rupee gridlines"
    assert min(labels) <= 2615 <= max(labels)
    assert "₹2,651" not in page, "the single-variety average is back"
