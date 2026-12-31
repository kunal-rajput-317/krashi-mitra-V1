# ============================================================
# backend/utils/script_versions.py
# KrashiMitra: a new ad script reaches every page without a cache purge
#
# drawer-menu.js loads ads.js on every page. Most pages name it by a bare
# address, and Cloudflare keeps what it first saw there. Three times (26 Nov,
# 4 Dec and 29 Dec 2026) that was an old copy without the bot checks, held for
# up to 7 days, and the owner cannot purge Cloudflare (1 Jan 2027).
#
# So every page names both scripts as "?v=<hash of their contents>", added on
# the way out by PhotoCreditMiddleware. New contents are a new address, which
# is a cache miss everywhere. drawer-menu.js hands its own ?v= on to ads.js.
# ============================================================

import hashlib
import re
from pathlib import Path

_FRONTEND = Path(__file__).resolve().parents[2] / "frontend"
SCRIPTS = ("drawer-menu.js", "ads.js")

_cache: dict = {"key": None, "version": ""}


def script_version() -> str:
    """One hash for both files, re-read only when either changes on disk."""
    files = [_FRONTEND / n for n in SCRIPTS]
    key = tuple((s.st_mtime_ns, s.st_size) for s in (f.stat() for f in files))
    if key != _cache["key"]:
        h = hashlib.blake2b(digest_size=6)
        for f in files:
            h.update(f.read_bytes().replace(b"\r\n", b"\n"))
        _cache.update(key=key, version=h.hexdigest())
    return _cache["version"]


# Any <script src> naming one of the two, whatever its path or old ?v=.
_SRC_RE = re.compile(
    r"""(<script\b[^>]*?\bsrc=(["'])(?:[^"'?]*/)?(?:drawer-menu|ads)\.js)(?:\?[^"']*)?(?=\2)""",
    re.I)


def version_scripts(html: str) -> str:
    if "drawer-menu.js" not in html and "ads.js" not in html:
        return html
    v = script_version()
    return _SRC_RE.sub(lambda m: f"{m.group(1)}?v={v}", html)
