# ============================================================
# services/msp.py
# MSP (न्यूनतम समर्थन मूल्य) lookup + "MSP से कितना ऊपर/नीचे" comparison.
#
# A mandi price on its own doesn't tell a farmer the one thing the government
# already promised him: the floor. "गेहूं ₹2,410" means nothing until you know
# MSP is ₹2,585 — that gap is the difference between selling at the mandi and
# taking the crop to a procurement centre. Agmarknet reports modal_price in
# ₹/quintal and MSP is declared in ₹/quintal, so the two subtract directly.
#
# Pure functions, no FastAPI/DB import. Rates live in data/msp_rates.json, read
# live and cached by mtime.
#
# THREE GUARDS, enforced here rather than left to discipline, because a wrong
# MSP is worse than no MSP (a farmer could sell below the floor believing he is
# above it):
#   1. no source_url on the season → its figures never render. A rate we cannot
#      point to on pib.gov.in is a rate we do not have.
#   2. season past valid_until → it stops being the current rate, so a stale MSP
#      cannot outlive its marketing season.
#   3. season before valid_from → it is only ever "अगले सीजन की दर". Wheat's
#      ₹2,610 was announced on 30 Sep 2026 but is not paid until RMS 2027-28.
#
# Rates are kept per season (24 Dec 2026). They used to be one number per crop,
# overwritten by hand, and nobody overwrote it: every kharif MSP lapsed on
# 30 Sep 2026 and the block was missing from all paddy, maize, soybean and
# cotton pages for the whole selling season, although the new rates had been
# public since May. With the next season already in the file the switch happens
# by itself, and pending()["ending"] says so BEFORE a gap opens.
#
# Matching is EXACT on the alias list, never a keyword contains(). The keyword
# approach is what puts wheat's MSP on "Wheat Atta" and mustard's on "Mustard
# Oil" — the same class of bug routes/bhav.py already documents for crop names.
# ============================================================
import json
import re
from datetime import date, timedelta
from pathlib import Path

_PATH = Path(__file__).resolve().parents[1] / "data" / "msp_rates.json"

# How long before a crop's current season ends we start asking for the next
# rate. The Cabinet announces kharif rates in May/June (season opens 1 Oct) and
# rabi in Sept/Oct (opens 1 April), so at 60 days the figure is normally out.
WARN_DAYS = 60

_cache: dict | None = None
_mtime: float = -1.0
_alias_idx: dict[str, tuple[str, str]] = {}   # normalised alias → (crop, variant)


def _norm(s: str) -> str:
    """Lowercase, collapse whitespace, drop spaces around brackets/slashes so
    'Bengal Gram (Gram) (Whole)' and 'bengal gram(gram)(whole)' are one key."""
    s = (s or "").strip().lower()
    s = re.sub(r"\s+", " ", s)
    return re.sub(r"\s*([(),/])\s*", r"\1", s)


def _load() -> dict:
    global _cache, _mtime, _alias_idx
    try:
        m = _PATH.stat().st_mtime
    except OSError:
        return {"crops": {}, "seasons": {}}
    if _cache is None or m != _mtime:
        try:
            data = json.loads(_PATH.read_text(encoding="utf-8"))
        except Exception:
            data = {"crops": {}, "seasons": {}}
        # Rebuild the alias index with the file. Built once per edit, not per
        # request — these pages render ~14k URLs.
        idx: dict[str, tuple[str, str]] = {}
        for key, c in (data.get("crops") or {}).items():
            for vk, v in (c.get("variants") or {}).items():
                for a in (v.get("aliases") or []):
                    idx[_norm(a)] = (key, vk)
            for a in (c.get("aliases") or []):
                idx[_norm(a)] = (key, "")
            idx.setdefault(_norm(key), (key, ""))
        _cache, _alias_idx, _mtime = data, idx, m
    return _cache


def _d(s) -> date | None:
    try:
        return date.fromisoformat(s or "")
    except (TypeError, ValueError):
        return None


def _season(key: str) -> dict | None:
    """The season, or None when it may not be shown: unknown, undated, or with
    no official release to point at."""
    s = (_load().get("seasons") or {}).get(key) or {}
    if not s.get("source_url") or not _d(s.get("valid_from")) or not _d(s.get("valid_until")):
        return None
    return s


def _series(rates: dict) -> list[dict]:
    """One dict per season with a usable figure, oldest first."""
    out = []
    for sk, v in (rates or {}).items():
        s = _season(sk)
        try:
            msp = int(v or 0)
        except (TypeError, ValueError):
            continue
        if s and msp > 0:
            out.append({"season_key": sk, "msp": msp, "label": s.get("label", ""),
                        "short": s.get("short") or s.get("label", ""),
                        "year": s.get("year", ""), "from": _d(s["valid_from"]),
                        "until": _d(s["valid_until"]), "announced": _d(s.get("announced")),
                        "source_url": s["source_url"]})
    out.sort(key=lambda r: r["from"])
    return out


def _pick(rates: dict, today: date) -> tuple[dict | None, dict | None, dict | None]:
    """(last season, current season, next announced season) for one rate table."""
    series = _series(rates)
    cur = next((r for r in reversed(series) if r["from"] <= today <= r["until"]), None)
    nxt = next((r for r in series if r["from"] > today), None)
    prev = None
    if cur:
        prev = next((r for r in reversed(series) if r["until"] < cur["from"]), None)
    return prev, cur, nxt


def _variant_note(c: dict, season_key: str) -> str:
    """'धान (ग्रेड A) का MSP ₹2,461/क्विंटल है।' — built from the figures, so
    the sentence cannot go stale beside an updated rate (the old hand-typed
    note did)."""
    bits = [f'{v.get("obl") or v["hi"]} का MSP ₹{int(v["rates"][season_key]):,}/क्विंटल'
            for v in (c.get("variants") or {}).values()
            if (v.get("rates") or {}).get(season_key)]
    head = (f'यह दर {c["rate_for"]} की है। ' if c.get("rate_for") else "")
    return (head + (", ".join(bits) + " है।" if bits else "")).strip()


def msp_for(commodity: str, today: date | None = None) -> dict | None:
    """MSP record for an Agmarknet commodity name (or our own crop key), or
    None when we have no sourced, in-season figure for it. Callers can render
    unconditionally."""
    today = today or date.today()
    data = _load()
    hit = _alias_idx.get(_norm(commodity))
    if not hit:
        return None
    key, vk = hit
    c = (data.get("crops") or {}).get(key) or {}
    src = (c.get("variants") or {}).get(vk) or {} if vk else c
    prev, cur, nxt = _pick(src.get("rates") or {}, today)
    if not cur:
        return None
    cost = (c.get("cost") or {}).get(cur["season_key"]) if not vk else None
    return {
        "key": key,
        "variant": vk,
        "hi": src.get("hi") or key,
        "en": c.get("en", ""),
        "group": c.get("group", ""),
        "feed": src.get("feed", ""),
        "msp": cur["msp"],
        "note": "" if vk else _variant_note(c, cur["season_key"]),
        "season_key": cur["season_key"],
        "season_label": cur["label"],
        "season_short": cur["short"],
        "valid_until": cur["until"],
        "source_label": data.get("source_label", ""),
        "source_url": cur["source_url"],
        "prev": prev,
        "next": nxt,
        "cost": int(cost) if cost else None,
        # False when the MSP is for one grade the mandi feed does not separate
        # (jute TD-3, milling copra): a gap against it would compare two things.
        "comparable": c.get("compare", True) is not False,
        # Where this crop's own page is; an article when one already answers it.
        "href": c.get("page") or f"/msp/{key}",
    }


def crop(key: str) -> dict | None:
    """The raw record for one of our crop keys (exact, no aliases)."""
    return (_load().get("crops") or {}).get(key)


def crop_keys(group: str = "") -> list[str]:
    """Our crop keys in file order (the order a farmer reaches for them)."""
    return [k for k, c in (_load().get("crops") or {}).items()
            if not group or c.get("group") == group]


def history(key: str, variant: str = "") -> list[dict]:
    """Every sourced season for a crop, oldest first, announced ones included.
    `diff` is the rise over the season before it, None for the first."""
    c = crop(key) or {}
    src = (c.get("variants") or {}).get(variant) or {} if variant else c
    out = _series(src.get("rates") or {})
    for i, r in enumerate(out):
        r["diff"] = r["msp"] - out[i - 1]["msp"] if i else None
    return out


def compare(modal_per_q, msp_per_q) -> dict | None:
    """Today's price against the floor. `side` is 'above' | 'below' | 'at'
    ('at' inside ±0.5%, where the difference is noise, not a signal)."""
    try:
        modal = float(modal_per_q or 0)
        msp = float(msp_per_q or 0)
    except (TypeError, ValueError):
        return None
    if modal <= 0 or msp <= 0:
        return None
    diff = modal - msp
    pct = diff / msp * 100
    side = "at" if abs(pct) < 0.5 else ("above" if diff > 0 else "below")
    return {"diff": int(round(diff)), "abs_diff": int(round(abs(diff))),
            "pct": round(pct, 1), "side": side}


def pending(today: date | None = None) -> dict[str, list[str]]:
    """What the guards are holding back, and what they are about to.
      unverified — no sourced figure at all
      expired    — had one, but no season covers today: the block is missing
                   from that crop's pages right now
      ending     — current season ends within WARN_DAYS and the next rate is
                   not in the file yet
    Read by the /health page (health_service._chk_msp), the Monday reminder
    mail (mandi_scheduler._msp_reminder) and the boot log. The boot log alone
    was not enough: it printed the lapsed kharif list on every deploy from
    30 Sep to 24 Dec 2026 and nobody reads that log."""
    today = today or date.today()
    out: dict[str, list[str]] = {"unverified": [], "expired": [], "ending": []}
    for key, c in (_load().get("crops") or {}).items():
        rates = c.get("rates") or {}
        _prev, cur, nxt = _pick(rates, today)
        if not _series(rates):
            out["unverified"].append(key)
        elif not cur:
            out["expired"].append(key)
        elif not nxt and cur["until"] - today <= timedelta(days=WARN_DAYS):
            out["ending"].append(key)
    return {k: sorted(v) for k, v in out.items()}
