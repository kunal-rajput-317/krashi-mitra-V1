# ============================================================
# routes/smart_search.py
# स्मार्ट खोज — the answer card for a price question.
#
#   GET /bhav/api/ask?q=aaj ka gehu bhav lucknow[&lat=..&lon=..]
#     → {"ok": true, "kind": "district", "url": "/bhav/wheat/uttar-pradesh/lucknow",
#        "html": "<section class=\"ask-card\">…"}
#
# services/bhav_ask reads the question (crop, district, state, market); this
# module answers with a card that points at the right /bhav page.
#
# THE CARD NEVER PRINTS THE RATE (owner, 9 Dec 2026). It is a teaser: crop,
# place, which mandis reported, the date, and which way the price moved — the
# same move, from the same function (bhav._board_move), that the page prints.
# The rupee figure stays on the /bhav page, because the page is what earns
# and a card that answers in full leaves no reason to open it. This is the
# site's standing teaser rule: hide the value, not the layout. No ₹ amount may
# appear in a card; tests/test_smart_search.py enforces it.
#
# Used by khoj.html (the homepage search lands there) and by /find.
#
# Not AI and not called AI (LEGAL_RULES / owner's rule: no "AI-powered"
# claims). Nothing is stored: the query is read and forgotten. lat/lon are
# only ever the spot the farmer already chose to share on the site (km_geo),
# used for "nearest mandi" exactly as /bhav/nearest uses them, and the reply
# is then no-store.
#
# Registered in main.py BEFORE routes/bhav: bhav's /bhav/{c_slug}/{x_slug}
# would otherwise swallow /bhav/api/ask.
# ============================================================

import logging
from html import escape

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from backend.database.db import MandiLastSeen, SessionLocal
from backend.routes import bhav as B
from backend.services import bhav_ask, district_geo

logger = logging.getLogger("krishi.smart_search")
router = APIRouter()

_MARKETS_SHOWN = 4      # mandi rows on a district card
_PLACES_SHOWN = 4       # district rows on a state card
_CROPS_SHOWN = 6        # crop rows on a place card

_SOURCE = ('<p class="ask-src">स्रोत: भारत सरकार का data.gov.in (Agmarknet) · '
           'भाव सिर्फ जानकारी के लिए हैं</p>')


# ── vocabulary, rebuilt whenever the /bhav index is ──────────
_vocab_cache: tuple = (None, None)      # (Vocab, bhav._index_ts it was built from)


def _markets() -> list:
    """(market, state, district) for every mandi ever reported — mandi_last_seen
    keeps one permanent row per combination, so a quiet market stays findable."""
    db = SessionLocal()
    try:
        return (db.query(MandiLastSeen.market, MandiLastSeen.state, MandiLastSeen.district)
                  .distinct().all())
    except Exception:                               # search still works without markets
        logger.warning("smart search: market names unavailable", exc_info=True)
        return []
    finally:
        db.close()


def _vocab():
    global _vocab_cache
    idx = B._get_index()
    v, built_from = _vocab_cache
    if v is None or built_from != B._index_ts:
        v = bhav_ask.build_vocab(
            idx, hindi_crop=B._hindi_name, hindi_state=B._hindi_state,
            hindi_district=B._hindi_district, is_crop=B._is_crop, markets=_markets())
        _vocab_cache = (v, B._index_ts)
    return v, idx


# ── small pieces ─────────────────────────────────────────────

def _thumb(commodity: str) -> str:
    none = '<span class="ask-thumb ask-thumb-none" aria-hidden="true">🌾</span>'
    src = B._crop_thumb(commodity)
    if not src:
        return none
    # A photo that fails to load turns into the 🌾 tile, never a broken-image box.
    return (f'<img class="ask-thumb" src="{escape(src)}" alt="" width="48" height="48" '
            f'loading="lazy" onerror="this.outerHTML=\'{none.replace(chr(34), "&quot;")}\'">')


def _move_badge(pct, since: str) -> str:
    """The hook in place of the rate: which way the price went, not what it is."""
    if pct:
        up = pct > 0
        return (f'<div class="ask-move {"up" if up else "dn"}">{"▲" if up else "▼"} '
                f'{"+" if up else ""}{pct:g}%<span>{escape(since)}</span></div>')
    return '<div class="ask-move flat">✅ भाव आ गया</div>'


# The rate itself stays on the /bhav page (owner, 9 Dec 2026: a card that
# answers in full leaves no reason to open the page, and the page is what
# earns). Same rule as the /bhav teasers: hide the value, not the layout.
_LOCKED = ('<div class="ask-lock" aria-label="भाव पूरे पेज पर">'
           '<b>₹ ●,●●●</b><span>/क्विंटल · पूरा भाव पेज पर</span></div>')
_SEE = "भाव देखें ›"


def _date_bits(rows: list) -> tuple[str, str]:
    """('📅 7 दिसंबर', '4 दिन पुराना भाव' or '') for the rows a card speaks of."""
    raw = B._newest_row_date(rows)
    if raw in ("", "-"):
        return "", ""
    return f"📅 {B._hindi_data_date(raw)}", B._age_note(B._row_date_iso(raw))


def _card(*, kind: str, url: str, thumb: str, where: str, title: str, status: str = "",
          locked: bool = True, meta: str = "", age: str = "", body: str = "",
          go: str = "पूरा भाव देखें →", extra: str = "") -> dict:
    age_html = f'<p class="ask-age">⏳ {escape(age)}</p>' if age else ""
    meta_html = f'<p class="ask-meta">{meta}</p>' if meta else ""
    html = (f'<section class="ask-card" data-kind="{kind}">'
            f'<div class="ask-top">{thumb}<div class="ask-head">'
            f'<p class="ask-where">{where}</p><h2 class="ask-title">{title}</h2></div></div>'
            f'{status}{_LOCKED if locked else ""}{meta_html}{age_html}{body}'
            f'<a class="ask-go" href="{escape(url)}">{go}</a>'
            f'{extra}{_SOURCE}</section>')
    return {"kind": kind, "url": url, "html": html}


def _row_list(items: list) -> str:
    """[(label, href, note)] → the tappable list inside a card. Every row
    opens a page; none carries a rate."""
    if not items:
        return ""

    def li(label, href, note):
        small = f"<small>{escape(note)}</small>" if note else ""
        return (f'<li><a href="{escape(href)}"><span class="ask-li-name">{escape(label)}{small}'
                f'</span><b>{_SEE}</b></a></li>')
    return f'<ul class="ask-list">{"".join(li(*it) for it in items)}</ul>'


def _other_places(idx: dict, ask, cs: str) -> str:
    """"दूसरा प्रतापगढ़" — the same district name in another state."""
    links = []
    for ss, ds in ask.places[1:3]:
        state = B._state_name(idx, ss)
        district = B._dist_name(idx, ss, ds)
        if not (state and district):
            continue
        has_crop = cs and ds in idx.get("dists", {}).get(cs, {}).get(ss, {})
        href = f"/bhav/{cs}/{ss}/{ds}" if has_crop else f"/bhav/rajya/{ss}/{ds}"
        links.append(f'<a href="{href}">{escape(B._hindi_district(state, district))}, '
                     f'{escape(B._hindi_state(state))} →</a>')
    return f'<p class="ask-also">यह भी: {" ".join(links)}</p>' if links else ""


# ── the answers ──────────────────────────────────────────────

def _crop_in_district(idx: dict, ask, cs: str, ss: str, ds: str, near_km=None) -> dict | None:
    commodity = idx["crops"][cs]
    state = idx.get("states", {}).get(cs, {}).get(ss)
    district = idx.get("dists", {}).get(cs, {}).get(ss, {}).get(ds)
    if not (state and district):
        return _not_reported(idx, ask, cs, ss, ds)
    prices = (B._rows_for(commodity, state=state, district=district)
              or B._rows_for_district(idx, cs, ss, ds))
    if not prices:
        return _not_reported(idx, ask, cs, ss, ds)

    hi, d_hi, s_hi = B._hindi_name(commodity), B._hindi_district(state, district), B._hindi_state(state)
    url = f"/bhav/{cs}/{ss}/{ds}"

    # Each mandi's own newest report — one row per mandi in the list.
    latest: dict = {}
    for p in prices:
        m = p.get("market") or "-"
        iso = B._row_date_iso(p.get("date") or "")
        if m not in latest or iso > latest[m][0]:
            latest[m] = (iso, [p])
        elif iso == latest[m][0]:
            latest[m][1].append(p)

    focus = ask.market if ask.market in latest else ""
    if focus:
        # One mandi asked for: its own rows' move against their last report.
        head_rows = latest[focus][1]
        pct, since = B._board_move(None, head_rows)
        title = f"{escape(focus)} मंडी में {escape(hi)} का भाव"
    else:
        # The district board's own move — the same function the page calls,
        # on the same inputs, so the card and the page print one number.
        head_rows = B._newest_day_rows(prices)
        st = B._stats(head_rows)
        daily = B._district_daily(prices, B._row_date_iso(B._newest_row_date(prices))
                                  or B._fresh_iso(idx, cs, ss, ds), st["avg"])
        pct, since = B._board_move(daily, head_rows)
        title = f"{escape(hi)} का भाव"
    when, age = _date_bits(head_rows)

    newest = max(v[0] for v in latest.values())
    order = sorted(latest.items(), key=lambda kv: (kv[0] != focus, kv[1][0] != newest, kv[0]))
    items = [(market, url, (f"{B._hindi_data_date(rows[0].get('date') or '')} की रिपोर्ट"
                            if iso and iso != newest else ""))
             for market, (iso, rows) in order[:_MARKETS_SHOWN]]

    n = len(latest)
    where = f"📍 {escape(d_hi)}, {escape(s_hi)}"
    if near_km is not None:
        where = f"📍 आपके पास · {escape(d_hi)} (करीब {B._fmt_km(near_km)})"
    meta = " · ".join(x for x in (f"{B._mandis_gen(n)} से भाव आया", when) if x)
    return _card(kind="district", url=url, thumb=_thumb(commodity), where=where, title=title,
                 status=_move_badge(pct, since), meta=meta, age=age,
                 body=_row_list(items), go=f"{escape(d_hi)} का पूरा भाव देखें →",
                 extra=_other_places(idx, ask, cs))


def _not_reported(idx: dict, ask, cs: str, ss: str, ds: str) -> dict:
    """The crop is known, the district is known, the pair never reported."""
    commodity = idx["crops"][cs]
    hi = B._hindi_name(commodity)
    state = B._state_name(idx, ss)
    district = B._dist_name(idx, ss, ds) if ds else ""
    place_hi = (B._hindi_district(state, district) if district else B._hindi_state(state))
    links = []
    if ss in idx.get("states", {}).get(cs, {}):
        links.append((f"{B._hindi_state(state)} में {hi} का भाव", f"/bhav/{cs}/{ss}", ""))
    if district:
        links.append((f"{place_hi} की दूसरी फसलों का भाव", f"/bhav/rajya/{ss}/{ds}", ""))
    return _card(kind="missing", url=f"/bhav/{cs}", thumb=_thumb(commodity),
                 where=f"📍 {escape(place_hi)}",
                 title=f"{escape(place_hi)} में {escape(hi)} का भाव नहीं मिला", locked=False,
                 meta=f"यहां की मंडियों से {escape(hi)} की सरकारी रिपोर्ट नहीं आती।",
                 body=_row_list(links), go=f"सभी राज्यों में {escape(hi)} का भाव →")


def _crop_in_state(idx: dict, ask, cs: str, ss: str) -> dict:
    commodity = idx["crops"][cs]
    state = idx.get("states", {}).get(cs, {}).get(ss)
    if not state:
        return _not_reported(idx, ask, cs, ss, "")
    prices = B._rows_for(commodity, state=state)
    hi, s_hi = B._hindi_name(commodity), B._hindi_state(state)
    url = f"/bhav/{cs}/{ss}"
    when, age = _date_bits(prices) if prices else ("", "")

    # The districts that report the most mandis, each a link to its page.
    by_dist: dict = {}
    for p in prices:
        by_dist.setdefault(p.get("district") or "", set()).add(p.get("market") or "")
    items = []
    for district, mkts in sorted(by_dist.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        ds = B._slugify(district)
        if ds and ds in idx.get("dists", {}).get(cs, {}).get(ss, {}):
            items.append((B._hindi_district(state, district), f"{url}/{ds}", B._mandis(len(mkts))))
        if len(items) >= _PLACES_SHOWN:
            break
    n_dist = len(idx.get("dists", {}).get(cs, {}).get(ss, {}))
    tip = (f'<p class="ask-tip">💡 अपने ज़िले का भाव: ज़िले का नाम भी लिखें, '
           f'जैसे “{escape(hi)} {escape(items[0][0])}”</p>' if items else "")
    meta = " · ".join(x for x in (f"{n_dist} {'ज़िले' if n_dist == 1 else 'ज़िलों'} का भाव", when) if x)
    return _card(kind="state", url=url, thumb=_thumb(commodity),
                 where=f"📍 {escape(s_hi)}", title=f"{escape(hi)} का भाव",
                 meta=meta, age=age, body=_row_list(items) + tip,
                 go=f"{escape(s_hi)} के सभी ज़िलों का भाव →")


def _crop_anywhere(idx: dict, ask, cs: str, lat, lon) -> dict | None:
    commodity = idx["crops"][cs]
    if lat is not None and lon is not None and -90 <= lat <= 90 and -180 <= lon <= 180:
        rows = [r for r in B._rows_nationwide(commodity) if B._num(r.get("modal_price"))]
        res = district_geo.nearest(rows, lat, lon, lambda r: B._num(r.get("modal_price")))
        if res:
            row, km = res
            ss, ds = B._slugify(row.get("state", "")), B._slugify(row.get("district", ""))
            card = _crop_in_district(idx, ask, cs, ss, ds, near_km=km)
            if card and card["kind"] == "district":
                return card

    hi = B._hindi_name(commodity)
    n_states = len(idx.get("states", {}).get(cs, {}))
    as_of = B._as_of_hi(B._fresh_iso_crop(idx, cs))
    tip = (f'<p class="ask-tip">💡 अपने ज़िले का भाव देखने के लिए ज़िले का नाम भी लिखें, '
           f'जैसे “{escape(hi)} लखनऊ” या “{escape(hi)} भाव जयपुर”</p>')
    return _card(kind="crop", url=f"/bhav/{cs}", thumb=_thumb(commodity),
                 where="📍 पूरा भारत", title=f"{escape(hi)} का भाव",
                 meta=(f"{n_states} {'राज्य' if n_states == 1 else 'राज्यों'} की मंडियों का भाव"
                       f" · 📅 {as_of} तक"),
                 body=tip, go="राज्य और ज़िले के हिसाब से देखें →")


def _place(idx: dict, ss: str, ds: str = "") -> dict | None:
    state = B._state_name(idx, ss)
    district = B._dist_name(idx, ss, ds) if ds else ""
    if not state or (ds and not district):
        return None
    place_hi = B._hindi_district(state, district) if district else B._hindi_state(state)
    rates = B._rates_in(idx, ss, ds)            # only to know which crops priced today
    crops = B._crops_in(idx, ss, ds)
    priced = [cs for cs in sorted(crops, key=lambda c: (B._tile_rank(crops[c]), c))
              if (rates.get(cs) or {}).get("avg")]
    items = [(B._hindi_name(crops[cs]), f"/bhav/{cs}/{ss}/{ds}" if ds else f"/bhav/{cs}/{ss}", "")
             for cs in priced[:_CROPS_SHOWN]]
    url = f"/bhav/rajya/{ss}/{ds}" if ds else f"/bhav/rajya/{ss}"
    as_of = B._as_of_hi(B._fresh_iso_place(idx, ss, ds))
    where = f"📍 {escape(place_hi)}" + (f", {escape(B._hindi_state(state))}" if ds else "")
    return _card(kind="place", url=url,
                 thumb='<span class="ask-thumb ask-thumb-none" aria-hidden="true">🏪</span>',
                 where=where, title=f"{escape(place_hi)} मंडी भाव", locked=False,
                 meta=(f"{len(priced)} {'फसल' if len(priced) == 1 else 'फसलों'} का भाव आया"
                       f" · 📅 {as_of} तक" if priced
                       else "आज इस जगह का कोई भाव नहीं आया"),
                 body=_row_list(items), go="सभी फसलों का भाव देखें →")


def answer(q: str, lat: float | None = None, lon: float | None = None) -> dict | None:
    """The card for a question, or None when it names no crop and no place."""
    q = (q or "").strip()
    if not q:
        return None
    v, idx = _vocab()
    ask = bhav_ask.parse(q, v)
    if not ask.found:
        return None
    if ask.crop and ask.crop not in idx.get("crops", {}):
        return None
    if ask.crop and ask.district:
        return _crop_in_district(idx, ask, ask.crop, ask.state, ask.district)
    if ask.crop and ask.state:
        return _crop_in_state(idx, ask, ask.crop, ask.state)
    if ask.crop:
        return _crop_anywhere(idx, ask, ask.crop, lat, lon)
    return _place(idx, ask.state, ask.district)


@router.get("/bhav/api/ask")
def api_ask(q: str = "", lat: float | None = None, lon: float | None = None):
    personal = lat is not None and lon is not None
    try:
        card = answer(q[:200], lat, lon)
    except Exception:
        logger.exception("smart search failed for a query")
        card = None
    headers = ({"Cache-Control": "no-store"} if personal else
               {"Cache-Control": "public, max-age=300", "CDN-Cache-Control": "public, max-age=300"})
    if not card:
        return JSONResponse({"ok": False}, headers=headers)
    return JSONResponse({"ok": True, "kind": card["kind"], "url": card["url"],
                         "html": card["html"]}, headers=headers)
