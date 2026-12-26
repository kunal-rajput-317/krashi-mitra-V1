"""A map page may only send a farmer to HIS state's land records.

Until 22 Dec 2026 a state with no portal listed fell back to upbhulekh.gov.in,
so 18 states and territories (Kerala, Assam, Goa, Delhi …) linked to Uttar
Pradesh's records from the state page and every district page. Village pages
outside UP also promised "<district> का मौसम", which /weather does not have.
"""

import re
from pathlib import Path

import pytest

from backend.routes import naksha

ARTICLES = Path(__file__).resolve().parent.parent / "frontend" / "articles"
KEYS = sorted(naksha._states())


def _state(key: str) -> str:
    return naksha._state_page(key, f"https://krashimitra.in/naksha/{key}").body.decode()


def _district(key: str) -> str:
    return naksha._district_page(key, next(iter(naksha._dindex(key)))).body.decode()


@pytest.mark.parametrize("key", KEYS)
def test_no_state_links_to_another_states_portal(db_engine, key):
    own = naksha._BHULEKH.get(key, ("",))[0]
    others = {url for k, (url, _) in naksha._BHULEKH.items() if k != key} - {own}
    for html in (_state(key), _district(key)):
        wrong = [u for u in others if f'"{u}"' in html]
        assert not wrong, f"/naksha/{key} sends its farmers to {wrong}"
        assert "https://bhulekh.gov.in" not in html, "that address does not exist"
        if own:
            assert f'href="{own}"' in html


@pytest.mark.parametrize("key", KEYS)
def test_weather_is_promised_only_where_we_have_it(db_engine, key):
    for html in (_state(key), _district(key)):
        assert ('id="nk-drawer-weather"' in html) == (key == "uttar-pradesh")


def test_portals_are_government_addresses():
    # Punjab's records are run by the state's own Land Records Society.
    for key, (url, label) in naksha._BHULEKH.items():
        host = url.split("/")[2]
        assert label and (host.endswith((".gov.in", ".nic.in")) or host == "plrs.org.in"), (key, url)


def test_land_guides_exist_and_are_linked(db_engine):
    assert naksha._LAND_GUIDES
    for key, (slug, _) in naksha._LAND_GUIDES.items():
        assert (ARTICLES / f"{slug}.html").exists(), slug
        for html in (_state(key), _district(key)):
            assert f'href="/articles/{slug}"' in html
    assert naksha._land_guide("goa") == ""


def _village(key: str) -> str:
    dslug = next(iter(naksha._dindex(key)))
    v = {"slug": "rampur", "name": "Rampur", "hi": "रामपुर", "lat": 25.0, "lon": 80.0,
         "place": "village", "t": "village"}
    return naksha._village_page(key, dslug, v, [v]).body.decode()


def test_village_page_makes_no_weather_promise_outside_up(db_engine):
    assert re.search(r'nk-btn plain" href="/weather"', _village("uttar-pradesh"))
    bihar = _village("bihar")
    assert not re.search(r'nk-btn plain" href="/weather"', bihar)
    assert "/articles/bihar-jamabandi-dakhil-kharij" in bihar


def test_every_layout_class_has_a_rule(db_engine):
    """The Sep 2026 redesign deleted rules the pages still used."""
    dslug = next(iter(naksha._dindex("bihar")))
    pages = [_state("bihar"), _district("bihar"), _village("bihar"),
             naksha._jile_page("bihar").body.decode(),
             naksha._gaon_page("bihar", dslug).body.decode()]
    # Names that are only text or script hooks; the parent carries the look.
    hooks = {"nk-compact-name", "nk-fab-label", "nk-fab-opt-label", "nk-mandi-btn-text", "nk-mhud-close-btn", "nk-sn"}
    for html in pages:
        css = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S))
        body = re.sub(r"(?s)<(script|style).*?</\1>", "", html)
        used = {c for v in re.findall(r'class="([^"]*)"', body) for c in v.split()
                if c.startswith("nk-")}
        bare = {c for c in used - hooks if f".{c}" not in css}
        assert not bare, f"used with no CSS rule: {sorted(bare)}"
