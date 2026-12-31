"""Auto ads must never be able to silence frontend/ads.js again.

ads.js owns ad placement for the whole site, but it deliberately stands down on
the handful of pages that were laid out by hand (index, weather,
sarkari_yojana, the /articles index). It used to detect those pages by asking
"does this document already contain an <ins class=adsbygoogle>?".

That test was wrong in a way that only shows up in a real browser. init() runs
at window load plus a settle loop, and by then AdSense Auto ads — an account
setting, invisible in the repo — has usually injected units of its own. ads.js
read Google's injected markup as the page's own deliberate layout and placed
nothing.

Measured on the live site 2026-09-05 at 390px after a full scroll:
/krashi_news is a 25,320px document, comfortably the MAX budget of 3, and
carried zero ads.js units. The /bhav hub placed 2 where it should place 3. That
is the missing coverage behind a site-wide 1.06 ads per pageview. It is a race,
so it looked random rather than broken.

The fix is an attribute Google cannot forge: a unit WE authored says so with
data-km-ad="page". These tests keep the two halves of that contract in step —
if someone adds a hand-placed unit without the attribute, ads.js will stack its
own units on top of it; if someone removes the attribute from an existing one,
the page silently loses its deliberate layout.
"""

import re
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
FRONTEND = REPO / "frontend"
ADS_JS = FRONTEND / "ads.js"

PUB = "ca-pub-2792326360609634"

# Every <ins class="adsbygoogle"> written into a source file, with its attrs.
INS_RE = re.compile(r"<ins\b[^>]*\bclass=\"[^\"]*\badsbygoogle\b[^\"]*\"[^>]*>", re.S)


def html_files():
    return sorted(p for p in FRONTEND.rglob("*.html") if p.is_file())


def authored_units():
    """(path, tag) for every hand-written ad unit in the repo."""
    for path in html_files():
        text = path.read_text(encoding="utf-8", errors="replace")
        for m in INS_RE.finditer(text):
            yield path, m.group(0)


def test_authored_units_are_found_by_attribute_not_by_tag():
    """Auto ads must never be mistakable for a page's own deliberate layout.

    ads.js used to bail out entirely on finding any <ins class="adsbygoogle">,
    which is exactly what Auto ads injects at runtime — so /krashi_news, a
    25,320px page, placed zero units. It no longer stands down at all: authored
    units are counted against the page budget and the remainder is filled
    around them. Either way the detection must key on an attribute we write and
    Google cannot forge.
    """
    src = ADS_JS.read_text(encoding="utf-8")
    assert 'ins.adsbygoogle[data-km-ad="page"]' in src, (
        "ads.js no longer identifies hand-placed units by data-km-ad. Whatever "
        "replaced it will mistake Auto ads' injected markup for the page's own."
    )
    # A bare selector anywhere in placement logic reintroduces the bug.
    bare = re.findall(r"querySelector(?:All)?\('ins\.adsbygoogle'\)", src)
    assert not bare, (
        f"ads.js queries a bare ins.adsbygoogle ({len(bare)}x). Auto ads "
        "injects exactly that tag, so this cannot distinguish our markup from "
        'Google\'s - always qualify with [data-km-ad="page"].'
    )


def test_authored_units_count_against_the_budget():
    """A hand-laid-out page earns to its length, not to whatever it shipped with."""
    src = ADS_JS.read_text(encoding="utf-8")
    assert "authored.length" in src, (
        "hand-placed units are no longer counted against the page budget — "
        "index.html (9,370px) would go back to earning from just the 2 units "
        "someone added by hand years ago."
    )


def test_every_authored_unit_declares_itself():
    """A hand-placed unit ads.js cannot see is a unit it will double up on."""
    missing = [f"{p.relative_to(REPO)}: {tag[:70]}..."
               for p, tag in authored_units() if 'data-km-ad="page"' not in tag]
    assert not missing, (
        "These hand-written ad units lack data-km-ad=\"page\", so ads.js will "
        "not recognise the page as hand-laid-out and will add its own units on "
        "top of them:\n  " + "\n  ".join(missing)
    )


def test_no_placeholder_publisher_id():
    """A unit with a placeholder client can never fill.

    frontend/sarkari_yojana.html shipped three units on
    data-ad-client="ca-pub-XXXXXXXXXXXXXXXX" — every one of them dead, on a
    page carrying real traffic.
    """
    bad = []
    for path in html_files() + [ADS_JS]:
        text = path.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"ca-pub-[A-Za-z0-9]+", text):
            if m.group(0) != PUB:
                bad.append(f"{path.relative_to(REPO)}: {m.group(0)}")
    assert not bad, (
        "Ad markup referencing a publisher ID that is not ours — these slots "
        "cannot fill:\n  " + "\n  ".join(sorted(set(bad)))
    )


def test_units_keep_clear_of_tap_targets():
    """The rule that was missing when AdSense limited the account.

    ads.js had rules for the distance between two units, the fold, and the
    page's own CTA — none of which knew where a thumb was going. Measured at
    390px on 5 Sept, a /krashi_news unit sat 36px below the sub-filter pills:
    one missed tap from a click nobody meant. A 3.2% CTR (3-6x normal display)
    is what that looks like in the reports, and invalid-traffic limiting is
    what it looks like in the Policy centre.
    """
    src = ADS_JS.read_text(encoding="utf-8")
    assert "clearOfTaps" in src, (
        "ads.js no longer measures distance from tap targets. That check is "
        "the reason the account was limited on 4 Sept 2026 — do not remove it."
    )
    assert re.search(r"var CLEAR\s*=\s*\d+", src), "the CLEAR constant is gone"
    assert re.search(r"var CLEAR_MIN\s*=\s*\d+", src), (
        "CLEAR_MIN is gone. Without the relaxed floor, a card grid where every "
        "card has its own button (/krashi_news) places zero units and the page "
        "earns nothing."
    )
    # The clearance filter must actually gate placement, not just exist.
    assert "clearOfTaps(g.y)" in src, "clearance is computed but never applied"


def _loader_body(src):
    body = src[src.index("function loader()"):]
    return body[:body.index("\n  }\n")]


def test_only_ads_js_loads_adsense():
    """AdSense limited the account for invalid traffic on 4 Sept and 30 Oct 2026.

    ads.js keeps bots and automated browsers away from AdSense, but only on
    pages where ads.js is what loads it. Until 17 Nov 2026 six pages (index,
    about, weather, sarkari_yojana, krashi_news, the articles index) loaded
    adsbygoogle.js in their own <head>, so every crawler that landed on the
    homepage got Auto ads and the checks never ran. Their inline push({})
    calls are fine: without the script they only queue.
    """
    tag = re.compile(r"<script[^>]*src=[\"'][^\"']*adsbygoogle\.js", re.I)
    sources = list(html_files())
    for d in ("backend", "tools"):
        sources += sorted((REPO / d).rglob("*.py"))
    bad = [str(p.relative_to(REPO)) for p in sources
           if tag.search(p.read_text(encoding="utf-8", errors="replace"))]
    assert not bad, (
        "These load adsbygoogle.js themselves, past ads.js's bot and human "
        "checks. Remove the tag; ads.js loads it:\n  " + "\n  ".join(bad)
    )


def test_adsense_waits_for_a_person():
    """No ad request until a scroll, tap or key press, and never for a bot."""
    src = ADS_JS.read_text(encoding="utf-8")
    body = _loader_body(src)
    assert "automated()" in body, "loader() no longer refuses automated browsers"
    assert "whenHuman(inject)" in body, "loader() no longer waits for a person"
    assert "whenHuman(lazy)" in src, (
        "units are requested before anyone interacts; watch() would then "
        "collapse boxes the script fills later, while hidden"
    )
    events = re.search(r"var HUMAN_EVENTS = \[([^\]]*)\]", src)
    assert events, "HUMAN_EVENTS is gone"
    listed = set(re.findall(r"'([a-z]+)'", events.group(1)))
    for ev in ("touchstart", "pointerdown", "wheel", "keydown"):
        assert ev in listed, f"a real reader's {ev} no longer counts"
    # A page scrolls itself (#section links, ?tool= links, scroll restoration,
    # focus()), so 'scroll' would let a bot that never touched it through.
    assert "scroll" not in listed, "'scroll' is not proof of a person"
    assert "e.isTrusted !== true" in src, "script-made events must not count"
    # The one place the script is created must sit behind those checks.
    assert src.count("adsbygoogle.js?client=") == 1
    assert "function inject()" in src


def _js_regex(src, name):
    m = re.search(r"var " + name + r" = /(.*)/(i?);", src)
    assert m, f"{name} is gone from ads.js"
    return re.compile(m.group(1).replace(r'\/', "/"), re.I if m.group(2) else 0)


def test_ads_only_on_the_real_site():
    """No ad request from localhost, the bare Render address or a mirror.

    Found 24 Nov 2026, during the second invalid-traffic limitation: ads.js ran
    on any host. VS Code Live Server reloads the open page on every file save,
    so local editing sent a stream of ad requests from one IP, and
    krashi-mitra-v1.onrender.com served /bhav with the full page to scanners.
    """
    src = ADS_JS.read_text(encoding="utf-8")
    hosts = _js_regex(src, "HOSTS")
    for h in ("krashimitra.in", "www.krashimitra.in"):
        assert hosts.search(h), f"{h} would get no ads"
    for h in ("localhost", "127.0.0.1", "192.168.1.5",
              "krashi-mitra-v1.onrender.com", "krashimitra.netlify.app",
              "krashimitra.in.example.com", "xkrashimitra.in",
              "krashimitra-in.translate.goog"):
        assert not hosts.search(h), f"{h} would request ads"
    body = _loader_body(src)
    assert "!liveHost()" in body, "loader() no longer checks the host"
    assert "location.protocol === 'https:'" in src


def test_owner_devices_never_request_ads():
    """The owner's own page views and stray taps are invalid traffic too."""
    src = ADS_JS.read_text(encoding="utf-8")
    assert "ownerDevice()" in _loader_body(src), "loader() ignores the owner flag"
    assert "localStorage.getItem('km_noads') === '1'" in src
    admin = (REPO / "admin" / "index.html").read_text(encoding="utf-8")
    assert "localStorage.setItem('km_noads', '1')" in admin, (
        "opening /admin/ no longer marks the owner's browser as ad-free"
    )


def test_speed_and_uptime_tools_are_bots():
    """Lighthouse ran on seven live pages on 21-22 Oct 2026, eight days before
    the second limitation, and nothing kept ads from it."""
    src = ADS_JS.read_text(encoding="utf-8")
    bot = _js_regex(src, "BOT")
    for ua in (
        "Mozilla/5.0 (Linux; Android 11; moto g power (2022)) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/119.0 Mobile Safari/537.36 Chrome-Lighthouse",
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 HeadlessChrome/120.0",
        "Mozilla/5.0 (compatible; GTmetrix https://gtmetrix.com/)",
        "Mozilla/5.0 (compatible; UptimeRobot/2.0; http://www.uptimerobot.com/)",
        "Mozilla/5.0 (compatible; Pingdom.com_bot_version_1.4)",
        "Mozilla/5.0 (Linux; Android 10) Chrome/120.0 Mobile Safari/537.36 PTST/240101",
    ):
        assert bot.search(ua), f"treated as a reader: {ua}"
    for ua in (
        "Mozilla/5.0 (Linux; Android 13; SM-A145F) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
        "Mozilla/5.0 (Linux; Android 10; Cubot X30) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/118.0 Mobile Safari/537.36",
        "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
        "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1",
    ):
        assert not bot.search(ua), f"a real phone gets no ads: {ua}"


def test_placement_never_creeps_up():
    """Both limitations followed ads moving closer to the reader's thumb.

    4 Sept: Auto ads overlays and units beside controls, and a click rate
    several times the normal one. 30 Oct: six
    days after the first unit was moved up the page and a unit was put inside
    the tappable /naksha district list. These floors are where the account
    has been safe; loosening any of them is the owner's decision, not a tidy-up.
    """
    src = ADS_JS.read_text(encoding="utf-8")

    def num(name):
        m = re.search(r"var " + name + r"\s*=\s*([0-9.]+)", src)
        assert m, f"{name} is gone from ads.js"
        return float(m.group(1))

    assert num("FOLD") >= 1.05, "the first unit may not move up into the first screen"
    assert num("BHAV_FOLD") >= 1.55, "the first /bhav unit may not move up"
    assert num("MIN_GAP") >= 450, "units may not crowd closer together"
    assert num("CLEAR") >= 80, "units may not move closer to buttons and chips"
    assert num("MAX") <= 6, "no more units per page"
    # Owner, 1 Jan 2027: long /bhav pages and articles may hold up to 9, each
    # unit past the sixth with more than a phone screen of content around it.
    assert num("MAX_LONG") <= 9, "no more units on a long page"
    assert num("EXTRA_GAP") >= 900, "units past the sixth may not crowd closer"
    long_pages = _js_regex(src, "LONG")
    for path in ("/bhav", "/bhav/wheat/uttar-pradesh", "/articles/mentha-ki-kheti"):
        assert long_pages.search(path), path
    for path in ("/", "/articles/", "/bhavishya", "/product/x", "/naksha/bihar"):
        assert not long_pages.search(path), f"{path} may not take extra units"


def test_top_up_only_adds_below_and_never_in_a_tap_list():
    """1 Jan 2027: ads.js fills its own budget so the site needs no Auto ads.

    The extra pass may not move a page's first unit up, use a gap between two
    tappable rows or cards (what preceded the 30 Oct 2026 limitation), or put a
    unit under the footer, where it is requested and never seen.
    """
    src = ADS_JS.read_text(encoding="utf-8")
    body = src[src.index("function topUp("):]
    body = body[:body.index("\n  }\n")]
    assert "!g.list" in body, "extra units may land inside a list of tap targets"
    assert "g.y >= floor" in body and "g.y >= first" in body, (
        "extra units may be placed above the page's first unit"
    )
    assert "panelsLoading() ? tries > 25" in src, (
        "ads.js measures /bhav before its lazy panels arrive, or waits forever"
    )
    # /bhav alone may add above its first unit, from two full screens down.
    assert "2 * (window.innerHeight || 800)" in body and "BHAV.test(" in body
    assert "g.deep ? CLEAR : CLEAR_MIN" in body, "extra units skip the tap clearance"
    assert "spread(" in body, "extra units skip the MIN_GAP spacing"
    assert "list: tapList(prev, el)" in src
    assert "return g.y <= foot;" in src, "units may be placed below the footer"


def test_monitor_watches_the_live_ad_code():
    """22-23 Nov 2026: a Render switch put 4 Oct ad code back live during the
    limitation, and every check stayed green because pages still answered 200."""
    wf = (REPO / ".github" / "workflows" / "monitor.yml").read_text(encoding="utf-8")
    src = ADS_JS.read_text(encoding="utf-8")
    m = re.search(r'for mark in ((?:"[^"]+" ?)+); do', wf)
    assert m, "monitor.yml no longer checks the live ads.js"
    marks = re.findall(r'"([^"]+)"', m.group(1))
    assert len(marks) >= 3
    for mark in marks:
        assert mark in src, f"monitor looks for {mark!r}, which ads.js no longer has"
    assert "pagead/js/adsbygoogle.js" in wf, "monitor no longer checks the homepage"
    assert '"https://krashimitra.in/ads.js$v" ' in wf and "drawer-menu\\.js\\?v=" in wf, (
        "monitor must check the ads.js address visitors' pages name, not only "
        "the origin's cache-busted copy"
    )
    assert "if: always()" in wf.split("Live ad code is the guarded version")[1][:200]


@pytest.mark.parametrize("path", ["/ads.js", "/drawer-menu.js", "/sw.js"])
def test_ad_scripts_reach_visitors_soon_after_a_deploy(client, path):
    """26 Nov 2026: the guarded ads.js was deployed, and Cloudflare went on
    serving the 4 Oct copy (no bot check) to every page but /bhav, because
    every .js carried a 7-day edge lifetime. These three must refresh within
    the hour; ordinary scripts keep the long one. Not much shorter either:
    Render's bandwidth cap is 5 GB/month (see _SHELL_CACHE in backend/main.py)."""
    r = client.get(path)
    assert r.status_code == 200
    cdn = r.headers.get("cdn-cache-control", "")
    m = re.search(r"max-age=(\d+)", cdn)
    assert m and 600 <= int(m.group(1)) <= 3600, f"{path} edge lifetime is off: {cdn!r}"
    assert "immutable" not in cdn


# Static core pages, an article, the articles list, news, server-rendered /bhav.
# /articles/credits is not here: PhotoCreditMiddleware skips it, and its shell
# already names both scripts by their modified time.
@pytest.mark.parametrize("path", ["/", "/weather", "/sarkari_yojana", "/help",
                                  "/articles/", "/articles/tamatar-ki-kheti",
                                  "/krashi_news", "/msp",
                                  "/bhav", "/naksha", "/product", "/krashi_dukan"])
def test_every_page_names_the_current_ad_scripts(client, path):
    """1 Jan 2027: Cloudflare held a 21 Oct ads.js at the bare address for the
    third time, and the owner cannot purge it. A page that names the scripts by
    a hash of their contents never meets an old copy."""
    from backend.utils.script_versions import script_version
    html = client.get(path).text
    srcs = re.findall(r'<script\b[^>]*\bsrc="([^"]*(?:drawer-menu|/ads)\.js[^"]*)"', html)
    assert srcs, f"{path} loads no ad script"
    for src in srcs:
        assert src.endswith(f".js?v={script_version()}"), f"{path} names {src}"


def test_versioned_ad_scripts_are_cached_long_only_at_their_own_address(client):
    from backend.utils.script_versions import script_version
    for name in ("ads.js", "drawer-menu.js"):
        own = client.get(f"/{name}?v={script_version()}")
        assert "max-age=604800" in own.headers["cdn-cache-control"]
        other = client.get(f"/{name}?v=1234567890")
        assert "max-age=3600" in other.headers["cdn-cache-control"]
    js = (FRONTEND / "drawer-menu.js").read_text(encoding="utf-8")
    assert "new URL('ads.js', me.src).href + new URL(me.src).search" in js


def test_ordinary_scripts_keep_their_long_edge_cache(client):
    r = client.get("/api-config.js")
    assert r.status_code == 200
    assert "max-age=604800" in r.headers.get("cdn-cache-control", "")

