# ============================================================
# backend/utils/photo_credits.py
# KrashiMitra — every photograph credited on the page that shows it
#
# The article, crop and rental photographs are Wikimedia Commons files under
# CC BY / CC BY-SA, which ask for the author, the licence and the source to be
# stated with the work. All of them are listed on /articles/credits; since
# 21 Dec 2026 each page also names the photographs it shows.
#
# It works for every page at once, without touching a template: it reads each
# HTML page on its way out, finds every credited photograph the page shows, and
# writes that photograph's credit (title, author, licence, source, "resized")
# into the page itself, at the top of the page footer. A new photograph is
# credited the moment its CREDITS.json entry exists. A new page type needs
# nothing either.
#
# Placement: inside <footer>, because ads.js never places a unit inside the
# footer, and these are links. Putting them in the content would add tappable
# text next to wherever the end-of-content ad lands. Pages without a footer
# (the /articles/ list) take the block right after their existing credits line.
# A page whose footer is hidden on phones and whose photographs are drawn in the
# browser (मेरी फसल) carries its own hand-placed class="km-photo-credits" line
# beside them; that line stands in for the generic crop-photo sentence here.
#
# The same pass gives replaced pictures their new address on pages, scripts
# and JSON (backend/utils/image_versions.py), and the ad scripts theirs
# (backend/utils/script_versions.py).
#
# Must sit INSIDE ConditionalGetMiddleware (added before it in main.py), so the
# ETag is a hash of the page as it is actually sent.
# ============================================================

import re
from html import escape

from backend.utils.image_versions import version_images
from backend.utils.script_versions import version_scripts

# Licences that ask for nothing: no credit line is owed, so none is written.
_NO_ATTRIBUTION = ("public domain", "cc0", "pd")

# A photograph reference anywhere in the page: <img src>, srcset, og:image,
# preload, inline JSON. Thumbs and tiles are cuts of the same file.
_IMG_RE = re.compile(
    r"/images/(articles|crops|rental)/(?:(?:thumbs|tiles)/)?"
    r"([A-Za-z0-9_\-]+)\.(?:webp|jpe?g|png)")

# The 96px section icons (backend/services/ecosystem.py) are cut from credited
# photographs, so each owes its source's credit wherever it is shown. Matched
# by pixel comparison on 21 Dec 2026. chat and naksha match no photograph and
# are not listed; dukan's source is CC0 and needs no line. A NEW icon cut from
# a photograph must be added here.
_JOURNEY_RE = re.compile(r"/images/journey/([a-z]+)\.webp")
_JOURNEY_SOURCE = {
    "articles":   ("articles", "body-wheat-close-up"),
    "bazar":      ("articles", "uzhavar-sandhai-tamil-nadu"),
    "bhav":       ("articles", "batata-aloo-vashi-mandi"),
    "dukan":      ("articles", "apmc-bahar-seedhi-bikri"),
    "fasal":      ("articles", "dhan-nursery-ropai"),
    "ganna":      ("articles", "body-sugarcane"),
    "khoj":       ("articles", "body-paddy-field"),
    "news":       ("articles", "up-dhan-kharid-panjikaran"),
    "pashupalan": ("articles", "dairy-farming-doodh-utpadan"),
    "shop":       ("articles", "anaaj-dal-vashi-masala"),
    "weather":    ("articles", "body-cumulus-clouds-panorama"),
    "yojana":     ("articles", "body-solar-powered-water-pump"),
    "rental":     ("rental", "tractor"),
}

# Pages that build crop photo URLs in the browser (homepage mandi rows, मेरी
# फसल). The server cannot know which crops will be drawn, so it states the
# source and links the full list.
_DYNAMIC_CROPS = ('"/images/crops/" +', "`/images/crops/${")

_FOOTER_RE = re.compile(r"<footer\b[^>]*>", re.I)
_CREDITS_LINK_RE = re.compile(r'href="/articles/credits"[^>]*>.*?</p>', re.S)

# The full list renders every photograph; crediting it again would be 400 lines.
_SKIP_PREFIXES = ("/articles/credits", "/admin")

_MAX_BUFFER = 3 * 1024 * 1024

_index: dict = {"rows_id": None, "map": {}}


def _credit_map() -> dict:
    """(set, name) -> credit row, rebuilt whenever /articles/credits re-reads
    its files. One source of truth: the same rows that page renders."""
    from backend.routes.credits import _rows  # lazy: routes import late
    rows = _rows()
    if id(rows) != _index["rows_id"]:
        sets = {"लेख": "articles", "फसल चित्र": "crops",
                "किराये की मशीनें": "rental"}
        m = {}
        for r in rows:
            s = sets.get(r.get("section"))
            if s:
                m[(s, r["name"])] = r
        _index.update(rows_id=id(rows), map=m)
    return _index["map"]


def _needs_credit(row: dict) -> bool:
    lic = (row.get("licence") or "").strip().lower()
    return bool(lic) and not lic.startswith(_NO_ATTRIBUTION)


def _title(row: dict) -> str:
    f = row.get("file") or row.get("name") or ""
    return re.sub(r"\.(jpe?g|png|tiff?|gif|webp|svg)$", "", f, flags=re.I).replace("_", " ")


def credits_for(html: str) -> list[dict]:
    """The credit rows for the photographs this page shows, in page order."""
    cmap = _credit_map()
    seen, out = set(), []

    def _add(s, row):
        if row is None or not _needs_credit(row):
            return
        key = (s, row["name"])
        if key not in seen:
            seen.add(key)
            out.append(row)

    for m in _IMG_RE.finditer(html):
        s, name = m.group(1), m.group(2)
        row = cmap.get((s, name))
        # Article card cuts are "<slug>-card.webp" and carry no entry of their
        # own. Look the full name up FIRST: kisan-credit-card is a slug.
        if row is None and name.endswith("-card"):
            row = cmap.get((s, name[:-5]))
        _add(s, row)
    for m in _JOURNEY_RE.finditer(html):
        src = _JOURNEY_SOURCE.get(m.group(1))
        if src:
            _add(src[0], cmap.get(src))
    return out


def _block(rows: list[dict], dynamic_crops: bool) -> str:
    parts = []
    for r in rows:
        title = escape(_title(r))
        if r.get("source"):
            title = (f'<a href="{escape(r["source"])}" rel="nofollow noopener" '
                     f'target="_blank" style="color:inherit">{title}</a>')
        lic = escape(r.get("licence", ""))
        if r.get("licence_url"):
            lic = (f'<a href="{escape(r["licence_url"])}" rel="license nofollow noopener" '
                   f'target="_blank" style="color:inherit">{lic}</a>')
        parts.append(f'{title} — {escape(r.get("author") or "unknown")}, {lic}')
    lines = []
    if parts:
        lines.append('<b>इस पेज की तस्वीरें:</b> ' + "; ".join(parts) +
                     '। (Wikimedia Commons से; आकार बदला गया व WebP में परिवर्तित)')
    if dynamic_crops:
        lines.append('<b>फसलों की तस्वीरें:</b> Wikimedia Commons के फ़ोटोग्राफ़र, '
                     'CC BY / CC BY-SA लाइसेंस, आकार बदला गया।')
    lines.append('<a href="/articles/credits" rel="nofollow" style="color:inherit">'
                 'हर तस्वीर का स्रोत, फ़ोटोग्राफ़र और लाइसेंस →</a>')
    return ('<div class="km-photo-credits" data-km-credits="page" '
            'style="max-width:900px;margin:0 auto;'
            'padding:12px 16px 6px;font-size:12px;line-height:1.65;opacity:.85;'
            'text-align:left;overflow-wrap:anywhere">' + "<br>".join(lines) + "</div>")


def add_credits(html: str) -> str:
    """The page with its photo credits written in. Unchanged if it shows no
    photograph that needs one, or already carries the block."""
    if 'data-km-credits="page"' in html:
        return html
    rows = credits_for(html)
    # A hand-placed credit line (मेरी फसल) already speaks for the photos the
    # browser draws; the page's own static photographs are still listed.
    dynamic = (any(d in html for d in _DYNAMIC_CROPS)
               and 'class="km-photo-credits"' not in html)
    if not rows and not dynamic:
        return html
    block = _block(rows, dynamic)
    m = _FOOTER_RE.search(html)
    if m:
        return html[:m.end()] + block + html[m.end():]
    m = _CREDITS_LINK_RE.search(html)
    if m:
        return html[:m.end()] + block + html[m.end():]
    i = html.rfind("</body>")
    if i != -1:
        return html[:i] + block + html[i:]
    return html + block


# Scripts and JSON are rewritten too, but only for image addresses (they get
# no credit block): the shop, the news feed and the dukan promo name product
# pictures from inside JavaScript and JSON.
_TEXT_TYPES = (b"application/javascript", b"text/javascript", b"application/json")


def _kind(message):
    """'html', 'text' (script or JSON) or None for a response left alone."""
    if message.get("status") != 200:
        return None
    ctype = b""
    for k, v in message.get("headers") or []:
        k = k.lower()
        if k == b"content-type":
            ctype = v.lower()
        elif k == b"content-encoding":
            return None
    if ctype.startswith(b"text/html"):
        return "html"
    if ctype.startswith(_TEXT_TYPES):
        return "text"
    return None


def rewrite(text: str, kind: str) -> str:
    text = version_images(text)
    return add_credits(version_scripts(text)) if kind == "html" else text


class PhotoCreditMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if (scope["type"] != "http" or scope["method"] != "GET"
                or scope.get("path", "").startswith(_SKIP_PREFIXES)):
            await self.app(scope, receive, send)
            return

        start = None
        kind = None
        chunks: list[bytes] = []
        size = 0
        passthrough = False

        async def _flush_raw(extra=None):
            nonlocal passthrough
            passthrough = True
            await send(start)
            if chunks:
                await send({"type": "http.response.body",
                            "body": b"".join(chunks), "more_body": True})
            if extra is not None:
                await send(extra)

        async def _send(message):
            nonlocal start, kind, size, passthrough
            if passthrough:
                await send(message)
                return
            t = message["type"]
            if t == "http.response.start":
                kind = _kind(message)
                if kind is None:
                    passthrough = True
                    await send(message)
                    return
                start = message
                return
            if start is None:
                await send(message)
                return
            if t != "http.response.body":
                # e.g. http.response.pathsend: nothing to rewrite, send as is.
                await _flush_raw(message)
                return
            body = message.get("body", b"")
            chunks.append(body)
            size += len(body)
            if size > _MAX_BUFFER:  # not one of our pages; stop buffering
                more = message.get("more_body", False)
                await _flush_raw()
                if not more:
                    await send({"type": "http.response.body", "body": b""})
                return
            if message.get("more_body", False):
                return

            raw = b"".join(chunks)
            try:
                new = rewrite(raw.decode("utf-8"), kind).encode("utf-8")
            except Exception:  # never let a credit line break a page
                new = raw
            headers = [(k, v) for k, v in start.get("headers") or []
                       if k.lower() not in (b"content-length", b"etag")
                       or new == raw]
            if new != raw:
                headers.append((b"content-length", str(len(new)).encode()))
            await send({**start, "headers": headers})
            await send({"type": "http.response.body", "body": new})

        await self.app(scope, receive, _send)
