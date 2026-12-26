"""MSP: the right season on the right day, and the /msp pages built on it.

On 24 Dec 2026 every kharif MSP had been missing from the paddy, maize, bajra,
soybean and cotton pages for twelve weeks. The file held one number per crop,
the season on it ended on 30 Sep, and the only thing that said so was a line in
the boot log. These tests hold the parts that stop a repeat: rates kept per
season, a switch that happens by date, and a warning before the gap opens.
"""

import json
import re
from datetime import date, timedelta
from html import unescape
from pathlib import Path

import pytest

from backend.routes import bhav, msp as page
from backend.services import msp

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "backend/data/msp_rates.json").read_text(encoding="utf-8"))
TODAY = date(2026, 12, 24)
CROPS = [k for k, c in DATA["crops"].items() if not c.get("page")]


class _Pinned(date):
    @classmethod
    def today(cls):
        return cls(TODAY.year, TODAY.month, TODAY.day)


@pytest.fixture(autouse=True)
def _on_24_december_2026(monkeypatch):
    """Rates are seasonal, so without this the page tests would start failing
    on 1 Oct 2027 for a reason that has nothing to do with the change under
    test. Lapsed seasons have their own warning (msp.pending)."""
    monkeypatch.setattr(msp, "date", _Pinned)
    monkeypatch.setattr(page, "date", _Pinned)


def _text(html: str) -> str:
    html = re.sub(r"(?s)<(script|style).*?</\1>", " ", html)
    return unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)))


# ── the data file ────────────────────────────────────────────

def test_every_season_points_at_an_official_release():
    for key, s in DATA["seasons"].items():
        assert re.match(r"https://(www\.)?pib\.gov\.in/", s["source_url"]), key
        assert date.fromisoformat(s["valid_from"]) < date.fromisoformat(s["valid_until"]), key


def test_seasons_of_a_group_neither_overlap_nor_leave_a_gap():
    """A gap of one day is a day with no MSP on any page of that crop."""
    for c in DATA["crops"].values():
        spans = sorted((DATA["seasons"][k]["valid_from"], DATA["seasons"][k]["valid_until"])
                       for k in c["rates"])
        for (_, end), (start, _) in zip(spans, spans[1:]):
            assert date.fromisoformat(end) + timedelta(days=1) == date.fromisoformat(start), c["hi"]


def test_all_mandated_crops_are_there():
    groups = [c["group"] for c in DATA["crops"].values()]
    assert (groups.count("kharif"), groups.count("rabi"), groups.count("other")) == (14, 6, 2)


@pytest.mark.parametrize("key,season,rise", [
    # The increases PIB prints beside the rates, so a mistyped figure on either
    # side of the subtraction shows. PRID 2316941 (rabi) and 2260617 (kharif).
    ("wheat", "rabi-2027-28", 25), ("mustard", "rabi-2027-28", 413),
    ("gram", "rabi-2027-28", 83), ("masur", "rabi-2027-28", 390),
    ("barley", "rabi-2027-28", 136), ("safflower", "rabi-2027-28", 675),
    ("paddy", "kharif-2026-27", 72), ("maize", "kharif-2026-27", 10),
    ("bajra", "kharif-2026-27", 125), ("soybean", "kharif-2026-27", 380),
    ("cotton", "kharif-2026-27", 557), ("sunflower", "kharif-2026-27", 622),
])
def test_rise_matches_the_release(key, season, rise):
    assert next(r["diff"] for r in msp.history(key) if r["season_key"] == season) == rise


# ── which season applies ─────────────────────────────────────

@pytest.mark.parametrize("day,now,then", [
    (date(2027, 3, 31), 2585, 2610),
    (date(2027, 4, 1), 2610, None),
])
def test_wheat_changes_over_by_itself(day, now, then):
    m = msp.msp_for("Wheat", day)
    assert m["msp"] == now
    assert (m["next"] or {}).get("msp") == then


def test_paddy_today_is_this_seasons_rate():
    m = msp.msp_for("Paddy(Common)", TODAY)
    assert (m["msp"], m["season_label"]) == (2441, "खरीफ विपणन सीजन 2026-27")
    assert "2,461" in m["note"]


def test_a_lapsed_season_shows_nothing_rather_than_an_old_rate():
    assert msp.msp_for("Maize", date(2027, 10, 1)) is None


def test_a_season_without_a_release_never_renders(tmp_path, monkeypatch):
    d = json.loads(json.dumps(DATA))
    d["seasons"]["rabi-2026-27"]["source_url"] = ""
    f = tmp_path / "msp.json"
    f.write_text(json.dumps(d), encoding="utf-8")
    monkeypatch.setattr(msp, "_PATH", f)
    monkeypatch.setattr(msp, "_cache", None)
    assert msp.msp_for("Wheat", TODAY) is None
    assert msp.msp_for("Paddy(Common)", TODAY)["msp"] == 2441


# ── matching: exact or nothing ───────────────────────────────

@pytest.mark.parametrize("feed", [
    "Wheat Atta", "Mustard Oil", "Masur Dal", "Paddy(Basmati)", "Basumathi",
    "Bengal Gram Dal (Chana Dal)", "Groundnut Oil", "Maida Atta", "Rice", "",
])
def test_a_products_page_never_gets_the_crops_msp(feed):
    assert msp.msp_for(feed, TODAY) is None


@pytest.mark.parametrize("key", list(DATA["crops"]))
def test_each_crops_feed_name_finds_it(key):
    """The names Agmarknet really uses. Sunflower's is 'Sunflower/Sunflower
    Seed', and it had matched nothing since the box was built."""
    assert msp.msp_for(DATA["crops"][key]["feed"], TODAY)["key"] == key


# ── saying so before it lapses ───────────────────────────────

def test_nothing_is_lapsed_or_missing_now():
    p = msp.pending(TODAY)
    assert p["expired"] == [] and p["unverified"] == []


def test_the_warning_comes_before_the_gap():
    p = msp.pending(date(2027, 8, 10))
    assert "paddy" in p["ending"] and "paddy" not in p["expired"]
    assert "paddy" in msp.pending(date(2027, 10, 1))["expired"]


def test_the_owner_is_mailed_on_mondays_only(monkeypatch):
    from backend.services import infra_service, mandi_scheduler
    sent = []
    monkeypatch.setattr(infra_service, "_mail", lambda s, b: sent.append((s, b)))
    assert mandi_scheduler._msp_reminder(date(2026, 12, 21)) is None     # Monday, all fine
    assert mandi_scheduler._msp_reminder(date(2027, 10, 5)) is None      # lapsed, a Tuesday
    assert mandi_scheduler._msp_reminder(date(2027, 10, 4))              # lapsed, Monday
    assert len(sent) == 1 and "धान" in sent[0][1]


def test_health_page_warns_but_never_calls_the_site_down(monkeypatch):
    from backend.services import health_service
    monkeypatch.setattr(msp, "pending", lambda today=None: {
        "unverified": [], "expired": ["paddy"], "ending": []})
    assert health_service._chk_msp(None, True)["status"] == "warn"


# ── the mandi comparison ─────────────────────────────────────

def _row(mkt, price, day=TODAY, state="Uttar Pradesh", variety="x"):
    return {"state": state, "district": "D", "market": mkt, "variety": variety,
            "modal_price": str(price), "date": day.strftime("%d/%m/%Y")}


def test_a_mandi_counts_once_and_by_its_newest_day():
    rows = [_row("A", 2000, TODAY - timedelta(days=3)),
            _row("A", 2700), _row("A", 2800, variety="y"), _row("A", 2900, variety="z"),
            _row("B", 2300)]
    r = page._summarise(rows, 2585, TODAY)
    assert (r["n"], r["below"]) == (2, 1)
    assert r["states"][0]["mid"] == round((2800 + 2300) / 2)


def test_unit_mistakes_are_dropped():
    r = page._summarise([_row("A", 26), _row("B", 260000), _row("C", 2600)], 2585, TODAY)
    assert (r["n"], r["below"]) == (1, 0)


def test_level_with_msp_is_not_below_it():
    assert page._summarise([_row("A", 2584)], 2585, TODAY)["below"] == 0


def test_no_comparison_once_the_feed_has_stopped():
    old = TODAY - timedelta(days=page._MAX_AGE_DAYS + 1)
    assert page._summarise([_row("A", 2600, old)], 2585, TODAY) is None
    assert page._summarise([], 2585, TODAY) is None


# ── the pages ────────────────────────────────────────────────

@pytest.fixture()
def live(monkeypatch):
    """A week of made-up mandi reports: three in four below MSP."""
    def rows_for(feed):
        m = msp.msp_for(feed)
        day = TODAY - timedelta(days=1)
        return [_row(f"M{i}", m["msp"] * (1.1 if i % 4 == 0 else 0.9), day)
                for i in range(24)] if m else []
    monkeypatch.setattr(page.mandi_memory, "rows_for", rows_for)
    page._live_cache.clear()
    yield
    page._live_cache.clear()


@pytest.fixture()
def bare(monkeypatch):
    """No mandi data at all: the feed is down or the process just started."""
    monkeypatch.setattr(page.mandi_memory, "rows_for", lambda feed: None)
    monkeypatch.setattr(page, "_rows_nationwide", lambda feed: [])
    page._live_cache.clear()
    yield
    page._live_cache.clear()


def _check(html: str, path: str):
    title = unescape(re.search(r"<title>(.*?)</title>", html).group(1))
    desc = unescape(re.search(r'<meta name="description" content="(.*?)"', html).group(1))
    assert len(title) <= 68, (path, len(title), title)
    assert len(desc) <= 162, (path, len(desc), desc)
    assert f'<link rel="canonical" href="https://krashimitra.in{path}"' in html
    assert html.count("<h1") == 1
    body = _text(html)
    assert "निजी वेबसाइट" in body                     # LEGAL_RULES §1
    # A price is a fact here, never a call on what to do with the crop.
    for call in ("अभी बेचें", "रोककर रखें", "बेचने का सही समय", "भाव बढ़ेगा", "भाव गिरेगा"):
        assert call not in body, (path, call)
    for blob in re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>', html):
        json.loads(blob)
    assert '"Offer"' not in html
    return body


@pytest.mark.parametrize("path", ["/msp"] + [f"/msp/{k}" for k in CROPS])
def test_pages_with_mandi_data(client, live, path):
    r = client.get(path)
    assert r.status_code == 200
    _check(r.text, path)


@pytest.mark.parametrize("path", ["/msp"] + [f"/msp/{k}" for k in CROPS])
def test_pages_without_mandi_data_claim_no_comparison(client, bare, path):
    r = client.get(path)
    assert r.status_code == 200
    body = _check(r.text, path)
    desc = unescape(re.search(r'<meta name="description" content="(.*?)"', r.text).group(1))
    assert "राज्यवार" not in desc and "कितनी मंडियों" not in desc
    assert "में से" not in desc
    assert "की रिपोर्ट" not in body


def test_hub_lists_every_crop_with_its_rate(client, live):
    body = _text(client.get("/msp").text)
    for key in msp.crop_keys():
        m = msp.msp_for(key)
        assert m["hi"] in body and f'₹{m["msp"]:,}' in body, key


def test_crop_page_names_the_mandis_that_paid_less(client, live):
    body = _text(client.get("/msp/masur").text)
    assert "24 में से 18 मंडियों में MSP से नीचे" in body


def test_ungraded_crops_are_not_compared(client, live):
    """Jute's MSP is for TD-3 and copra's for milling grade; the feed does not
    say which grade it is quoting."""
    for key in ("jute", "copra"):
        assert "से नीचे है?" not in _text(client.get(f"/msp/{key}").text)


def test_addresses(client, bare):
    r = client.get("/msp/paddy", follow_redirects=False)
    assert (r.status_code, r.headers["location"]) == (302, DATA["crops"]["paddy"]["page"])
    r = client.get("/msp/WHEAT", follow_redirects=False)
    assert (r.status_code, r.headers["location"]) == (301, "/msp/wheat")
    assert client.get("/msp/not-a-crop").status_code == 404


def test_every_guide_and_article_it_links_exists():
    for slug, _t, crops in page.GUIDES:
        assert (ROOT / f"frontend/articles/{slug}.html").exists(), slug
        assert crops <= set(DATA["crops"]), slug
    for c in DATA["crops"].values():
        if c.get("page"):
            assert (ROOT / f"frontend{c['page']}.html").exists(), c["page"]


def test_the_pages_can_be_found():
    urls = [u for u, _ in page.sitemap_urls()]
    assert "/msp" in urls and "/msp/wheat" in urls and "/msp/paddy" not in urls
    assert "/msp" in (ROOT / "frontend/drawer-menu.js").read_text(encoding="utf-8")
    assert "/msp" in (ROOT / "frontend/_redirects").read_text(encoding="utf-8")
    assert "/msp" in str(bhav._DRAWER_ITEMS)


# ── the box on /bhav ─────────────────────────────────────────

def test_bhav_box_dates_the_price_it_compares():
    """The box said "आज का औसत भाव" over a report that could be weeks old."""
    html = bhav._msp_html("Wheat", 2850, "15 दिसंबर 2026")
    assert "15 दिसंबर 2026 का औसत मंडी भाव" in html
    assert "आज" not in _text(html)
    assert 'href="/msp/wheat"' in html


def test_bhav_box_is_back_on_the_kharif_crops():
    for feed in ("Paddy(Common)", "Maize", "Bajra(Pearl Millet/Cumbu)", "Soyabean", "Cotton"):
        assert "₹" in bhav._msp_html(feed), feed


def test_bhav_box_stays_off_products():
    assert bhav._msp_html("Wheat Atta") == ""
