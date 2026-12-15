"""स्मार्ट खोज — a farmer's price question gets a card that leads to the page.

"aaj ka gehu bhav lucknow" matched no crop name as a substring, so /find said
"कोई परिणाम नहीं मिला" and khoj.html showed farming Q&As instead of a price.
services/bhav_ask reads the question; routes/smart_search answers it with a
teaser card that links to the right /bhav page.

What these tests hold:
  * the reading — Roman Hindi, Devanagari, English, nicknames, one-letter
    slips, a market name, a district name two states share;
  * THE CARD NEVER SHOWS A RUPEE RATE — the rate stays on the /bhav page,
    which is what earns (owner, 9 Dec 2026). The move (▲/▼ %) is the hook,
    and it is the same move the page prints;
  * a question with no crop and no place gets no card, never a guess;
  * /bhav/api/ask is not swallowed by /bhav/{crop}/{state};
  * nothing on the card claims to be AI (owner's rule; LEGAL_RULES §3 spirit).
"""

from datetime import date, datetime

import pytest

TODAY = date.today()
DMY = TODAY.strftime("%d/%m/%Y")

# (state, district, market, commodity, modal)
PRICES = [
    ("Uttar Pradesh", "Lucknow",    "Lucknow",     "Wheat",  "2500"),
    ("Uttar Pradesh", "Lucknow",    "Banthara",    "Wheat",  "2600"),
    ("Uttar Pradesh", "Pratapgarh", "Pratapgarh",  "Wheat",  "2450"),
    ("Rajasthan",     "Pratapgarh", "Pratapgarh",  "Garlic", "9000"),
    ("Rajasthan",     "Jaipur",     "Jaipur (F&V)", "Wheat", "2700"),
    ("Maharashtra",   "Nashik",     "Lasalgaon",   "Onion",  "1800"),
    ("Maharashtra",   "Nashik",     "Pimpalgaon",  "Onion",  "2000"),
]
LUCKNOW_WHEAT_AVG = 2550
CHANGE = {"Lucknow": 2.0, "Banthara": 1.0}       # Lucknow wheat moves +1.5%


@pytest.fixture(scope="module", autouse=True)
def seeded(request, db_engine):
    from backend.database.db import MandiLastSeen, MandiPrice, SessionLocal
    from backend.routes import bhav, smart_search

    db = SessionLocal()
    made = []
    for state, district, market, commodity, modal in PRICES:
        made.append(MandiPrice(
            state=state, district=district, market=market, commodity=commodity,
            variety="FAQ", grade="FAQ", min_price=modal, max_price=modal,
            modal_price=modal, arrival_date=DMY, fetched_at=datetime.utcnow(),
            change_pct=CHANGE.get(market) if commodity == "Wheat" and district == "Lucknow" else None))
        made.append(MandiLastSeen(
            group_key=f"ask-{state}-{district}-{market}-{commodity}".lower(),
            commodity=commodity, state=state, district=district, market=market,
            min_price=modal, max_price=modal, modal_price=modal,
            arrival_date=DMY, arrival_dt=TODAY))
    for r in made:
        db.add(r)
    db.commit()

    def reset():
        bhav._index, bhav._index_ts = {}, 0.0
        bhav._place_rates = {}
        smart_search._vocab_cache = (None, None)

    reset()
    bhav._get_index()

    def _cleanup():
        for r in made:
            db.delete(r)
        db.commit()
        db.close()
        reset()

    request.addfinalizer(_cleanup)


def _ask(client, q, **extra):
    r = client.get("/bhav/api/ask", params={"q": q, **extra})
    assert r.status_code == 200
    return r


# ── the reading ──────────────────────────────────────────────

class TestReading:
    @pytest.mark.parametrize("q", [
        "aaj ka gehu bhav lucknow",
        "लखनऊ गेहूं का भाव",
        "आज का गेहूँ का भाव लखनऊ मंडी में",
        "wheat price in lucknow today",
        "Gehun Rate LKO",
        "gehu lakhnau",
        "gehu luckow",                      # one letter missing
    ])
    def test_every_way_of_asking_lands_on_lucknow_wheat(self, q):
        from backend.routes import smart_search
        from backend.services import bhav_ask

        v, _idx = smart_search._vocab()
        a = bhav_ask.parse(q, v)
        assert (a.crop, a.state, a.district) == ("wheat", "uttar-pradesh", "lucknow")

    def test_a_market_name_finds_its_district(self):
        from backend.routes import smart_search
        from backend.services import bhav_ask

        a = bhav_ask.parse("pyaj rate lasalgaon", smart_search._vocab()[0])
        assert (a.crop, a.district, a.market) == ("onion", "nashik", "Lasalgaon")

    def test_a_shared_district_name_picks_the_one_that_trades_the_crop(self):
        """Pratapgarh is in UP and in Rajasthan; only Rajasthan's sells garlic."""
        from backend.routes import smart_search
        from backend.services import bhav_ask

        a = bhav_ask.parse("lahsun pratapgarh", smart_search._vocab()[0])
        assert (a.crop, a.state, a.district) == ("garlic", "rajasthan", "pratapgarh")
        assert len(a.places) == 2

    @pytest.mark.parametrize("q", ["kya hai", "aaj ka bhav", "hello world", ""])
    def test_no_crop_and_no_place_means_no_answer(self, client, q):
        assert _ask(client, q).json() == {"ok": False}

    def test_fold_joins_the_spellings_people_type(self):
        from backend.services.bhav_ask import fold

        assert fold("gehu") == fold("Gehoo") == fold("gehuu")
        assert fold("गेहूं") == fold("गेहूँ") == fold("गेहू")
        assert fold("bhav") == fold("bhaav") == fold("Bhaav")


# ── the answers ──────────────────────────────────────────────

class TestAnswers:
    def test_crop_and_district(self, client):
        d = _ask(client, "aaj ka gehu bhav lucknow").json()
        assert d["ok"] and d["kind"] == "district"
        assert d["url"] == "/bhav/wheat/uttar-pradesh/lucknow"
        assert "लखनऊ" in d["html"] and "गेहूं" in d["html"]
        assert "Banthara" in d["html"] and "2 मंडियों से भाव आया" in d["html"]

    def test_the_rate_stays_on_the_page(self, client):
        """The card leads; the page answers. The page has the figure, the card must not."""
        d = _ask(client, "gehu lucknow").json()
        assert f"₹{LUCKNOW_WHEAT_AVG:,}" not in d["html"]
        assert f"₹{LUCKNOW_WHEAT_AVG:,}" in client.get(d["url"]).text

    def test_the_card_and_the_page_print_the_same_move(self, client):
        d = _ask(client, "gehu lucknow").json()
        assert "+1.5%" in d["html"] and 'class="ask-move up"' in d["html"]
        assert "+1.5%" in client.get(d["url"]).text

    def test_a_market_question_leads_with_that_market(self, client):
        d = _ask(client, "pyaj rate lasalgaon").json()
        assert d["kind"] == "district" and d["url"] == "/bhav/onion/maharashtra/nashik"
        assert "Lasalgaon मंडी में प्याज का भाव" in d["html"]
        assert d["html"].index("Lasalgaon</span>") < d["html"].index("Pimpalgaon")

    def test_crop_and_state(self, client):
        d = _ask(client, "gehu up").json()
        assert d["kind"] == "state" and d["url"] == "/bhav/wheat/uttar-pradesh"
        assert 'href="/bhav/wheat/uttar-pradesh/lucknow"' in d["html"]

    def test_crop_alone_points_to_the_crop_and_asks_for_a_district(self, client):
        d = _ask(client, "gehu ka bhav").json()
        assert d["kind"] == "crop" and d["url"] == "/bhav/wheat"
        assert "ज़िले का नाम भी लिखें" in d["html"]

    def test_crop_alone_with_a_shared_location_shows_the_nearest_mandi(self, client, monkeypatch):
        from backend.services import district_geo

        def fake_nearest(rows, lat, lon, key):
            row = next(r for r in rows if r["district"] == "Lucknow")
            return row, 12.0
        monkeypatch.setattr(district_geo, "nearest", fake_nearest)
        r = _ask(client, "gehu", lat="26.85", lon="80.95")
        d = r.json()
        assert d["kind"] == "district" and "आपके पास" in d["html"]
        assert r.headers["cache-control"] == "no-store"      # personal → never cached

    def test_place_alone(self, client):
        d = _ask(client, "nashik mandi bhav").json()
        assert d["kind"] == "place" and d["url"] == "/bhav/rajya/maharashtra/nashik"
        assert 'href="/bhav/onion/maharashtra/nashik"' in d["html"]

    def test_crop_not_traded_there_says_so_and_offers_the_way_on(self, client):
        d = _ask(client, "lahsun lucknow").json()
        assert d["kind"] == "missing"
        assert "नहीं मिला" in d["html"]
        assert 'href="/bhav/rajya/uttar-pradesh/lucknow"' in d["html"]

    def test_the_same_district_in_another_state_is_offered(self, client):
        d = _ask(client, "gehu pratapgarh").json()
        assert d["url"] == "/bhav/wheat/uttar-pradesh/pratapgarh"
        assert 'href="/bhav/rajya/rajasthan/pratapgarh"' in d["html"]

    @pytest.mark.parametrize("q", ["gehu lucknow", "pyaj rate lasalgaon", "gehu up",
                                   "gehu", "nashik", "rajasthan", "lahsun lucknow",
                                   "gehu pratapgarh"])
    def test_no_card_ever_prints_a_rate(self, client, q):
        """Every kind of card: no rupee figure, however it is written."""
        import re

        html = _ask(client, q).json()["html"]
        assert not re.search(r"₹\s*\d", html), html
        for _s, _d, _m, _c, modal in PRICES:
            assert f"{int(modal):,}" not in html and modal not in html

    @pytest.mark.parametrize("q", ["gehu lucknow", "gehu up", "gehu", "nashik", "lahsun lucknow"])
    def test_every_card_names_its_source_and_never_claims_ai(self, client, q):
        html = _ask(client, q).json()["html"]
        assert "data.gov.in" in html
        assert "AI" not in html and "एआई" not in html

    def test_a_query_is_html_escaped_nowhere_because_it_is_never_echoed(self, client):
        d = _ask(client, "gehu lucknow <script>alert(1)</script>").json()
        assert "<script>" not in d["html"]


# ── wiring ───────────────────────────────────────────────────

class TestWiring:
    def test_the_route_is_not_swallowed_by_the_crop_state_page(self, client):
        r = client.get("/bhav/api/ask", params={"q": "gehu lucknow"})
        assert r.headers["content-type"].startswith("application/json")

    def test_find_shows_the_card_instead_of_no_results(self, client):
        html = client.get("/find", params={"q": "aaj ka gehu bhav lucknow"}).text
        assert 'class="ask-card"' in html
        assert "कोई परिणाम नहीं मिला" not in html
        assert "bhav-ask.css" in html

    def test_find_still_says_no_results_for_nonsense(self, client):
        html = client.get("/find", params={"q": "qwxz"}).text
        assert "कोई परिणाम नहीं मिला" in html

    def test_khoj_loads_the_card_style_and_calls_the_endpoint(self, repo_root):
        page = (repo_root / "frontend" / "khoj.html").read_text(encoding="utf-8")
        assert 'href="bhav-ask.css"' in page
        assert "/bhav/api/ask?" in page
        assert (repo_root / "frontend" / "bhav-ask.css").is_file()
