"""MSP — /msp and /msp/{crop}.

The government's floor price for the 22 mandated crops, next to what mandis
actually paid this week. Lists of MSP figures are everywhere; what a farmer
cannot find anywhere is "is my mandi paying it?", and the site already holds
that answer in the mandi snapshot.

Everything numeric comes from two places and nowhere else:
* the rates: backend/data/msp_rates.json through services/msp.py, every season
  with its PIB release (see the guards there);
* the mandi side: the Agmarknet snapshot in services/mandi_memory.

Honesty rules for these pages:
* The comparison is dated by the reports it was built from, never "आज".
* A mandi counts once, by the median of what it reported on its own newest
  day, so a mandi that lists nine varieties does not count nine times. Prices
  outside 0.3x-3x of MSP are dropped as unit mistakes in the feed.
* "MSP से नीचे" is stated as a fact with the reason it can happen (moisture,
  quality). There is no advice to sell or hold (LEGAL_RULES §1) and no promise
  that anyone will buy at MSP.
* A crop whose MSP question an article already answers (paddy) has no page
  here; /msp/paddy sends the reader to that article instead of competing.
* The calculator runs in the page. Nothing is sent or stored.
"""

import json
import re
import time
from datetime import date, timedelta
from html import escape
from statistics import median

from fastapi import APIRouter
from fastapi.responses import HTMLResponse, RedirectResponse

from backend.routes.bhav import (
    SITE, _crumb_ld, _doc, _faq, _fit, _get_index, _hindi_date, _hindi_state,
    _ld, _not_found, _num, _row_date_iso, _rows_nationwide, _slugify, _tier_head)
from backend.services import mandi_memory, msp

router = APIRouter()

CANON = f"{SITE}/msp"
DEFAULT_CROP = "wheat"
DEFAULT_QTY = 10

_FOOTER_NOTE = ("MSP की दरें PIB (भारत सरकार) की प्रेस विज्ञप्तियों से, मंडी भाव data.gov.in "
                "(Agmarknet) से। कृषि मित्र एक निजी वेबसाइट है, सरकारी नहीं।")

# How old the newest mandi report may be before the comparison is dropped. The
# snapshot keeps a week; past this the feed itself has stopped.
_MAX_AGE_DAYS = 10
_WINDOW_DAYS = 7

# Article slug → (link text, the crops it is about). Guides that already exist
# on the site and answer "how do I sell at MSP here"; a test checks each file.
GUIDES = [
    ("up-gehun-kharid-panjikaran", "उत्तर प्रदेश: गेहूं खरीद का पंजीकरण", {"wheat"}),
    ("up-dhan-kharid-panjikaran", "उत्तर प्रदेश: धान खरीद का पंजीकरण", {"paddy"}),
    ("up-bajra-makka-jowar-kharid", "उत्तर प्रदेश: बाजरा, मक्का, ज्वार की खरीद",
     {"bajra", "maize", "jowar"}),
    ("mp-e-uparjan-panjiyan", "मध्य प्रदेश: ई-उपार्जन पंजीयन",
     {"wheat", "paddy", "gram", "masur", "mustard", "jowar", "bajra"}),
    ("punjab-dhan-kharid", "पंजाब: धान की खरीद", {"paddy"}),
    ("haryana-dhan-kharid", "हरियाणा: धान की खरीद", {"paddy"}),
    ("chhattisgarh-dhan-kharidi", "छत्तीसगढ़: धान खरीदी", {"paddy"}),
    ("bihar-dhan-adhiprapti", "बिहार: धान अधिप्राप्ति", {"paddy"}),
    ("rabi-msp-2027-28", "रबी 2027-28: छह फसलों के नए MSP का पूरा हिसाब",
     {"wheat", "mustard", "gram", "masur", "barley", "safflower"}),
]

# Who buys which crop at MSP. From the PIB backgrounder of 29 Oct 2026 (PRID
# 2329868) for cereals, pulses, oilseeds and copra; PRID 2163101 for cotton
# (CCI and its Kapas Kisan app); PRID 2232109 for jute (JCI).
_CEREALS = {"wheat", "barley", "paddy", "maize", "bajra", "jowar", "ragi"}
_BUYERS = {
    "cereal": ("अनाज की सरकारी खरीद भारतीय खाद्य निगम (FCI) और राज्य की एजेंसियाँ करती हैं। "
               "पंजीकरण राज्य के खरीद पोर्टल पर होता है, और खरीद की तारीखें राज्य सरकार तय करती है।",
               []),
    "pss": ("यह खरीद मूल्य समर्थन योजना (PSS) में NAFED और NCCF करती हैं। यह तब चलती है जब कटाई के "
            "समय मंडी का भाव MSP से नीचे चला जाए और राज्य सरकार खरीद की माँग करे। उपज उन्हीं किसानों "
            "से ली जाती है जिन्होंने पहले से पंजीकरण कराया हो और जिनके पास ज़मीन के कागज़ हों।",
            [("https://esamridhi.in", "NAFED ई-समृद्धि"),
             ("https://esamyukti.in", "NCCF ई-संयुक्ति")]),
    "cotton": ("कपास की सरकारी खरीद भारतीय कपास निगम (CCI) करता है, जब बाज़ार का भाव MSP से नीचे जाए। "
               "पंजीकरण और स्लॉट की बुकिंग CCI के Kapas Kisan ऐप पर होती है।",
               []),
    "jute": ("कच्चे जूट की सरकारी खरीद भारतीय जूट निगम (JCI) करता है। हर श्रेणी का MSP अलग होता है; "
             "यहाँ दी गई दर TD-3 श्रेणी की है।",
             []),
}


def _buyer(key: str) -> tuple:
    if key in _CEREALS:
        return _BUYERS["cereal"]
    return _BUYERS.get(key) or _BUYERS["pss"]


def _inr(n) -> str:
    """₹ with Indian digit grouping: 258500 → '₹2,58,500'."""
    s = str(int(round(n)))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        s = re.sub(r"(?<=\d)(?=(\d\d)+$)", ",", head) + "," + tail
    return f"₹{s}"


# ── the mandi side ───────────────────────────────────────────

_LIVE_TTL = 600
_live_cache: dict = {}


def _live(key: str, db: bool = False) -> dict | None:
    """This week's mandi reports for one crop, read against its MSP, or None.

    `db` lets a single crop page fall back to one query while the in-memory
    snapshot is still loading; the hub never does, because it would be twenty.
    """
    now = time.time()
    hit = _live_cache.get(key)
    if hit and now - hit[0] < _LIVE_TTL:
        return hit[1]
    c = msp.crop(key) or {}
    m = msp.msp_for(key)
    if not m or not m["comparable"] or not c.get("feed"):
        return None
    rows = mandi_memory.rows_for(c["feed"])
    if rows is None:
        if not db:
            return None
        rows = _rows_nationwide(c["feed"])
    out = _summarise(rows, m["msp"])
    _live_cache[key] = (now, out)
    return out


def _summarise(rows: list, floor: int, today: date | None = None) -> dict | None:
    today = today or date.today()
    per: dict = {}                       # mandi → {iso day: [modal, ...]}
    for r in rows or []:
        v, iso = _num(r.get("modal_price")), _row_date_iso(r.get("date") or "")
        if not v or not iso or not r.get("market"):
            continue
        if not 0.3 * floor <= v <= 3 * floor:
            continue
        per.setdefault((r.get("state") or "", r.get("district") or "", r["market"]),
                       {}).setdefault(iso, []).append(v)
    newest = max((max(d) for d in per.values()), default="")
    if not newest or (today - date.fromisoformat(newest)).days > _MAX_AGE_DAYS:
        return None
    start = (date.fromisoformat(newest) - timedelta(days=_WINDOW_DAYS - 1)).isoformat()

    prices, states, oldest = [], {}, newest
    for (state, _dist, _mkt), days in per.items():
        day = max(days)
        if day < start:
            continue
        oldest = min(oldest, day)
        v = median(days[day])
        prices.append(v)
        states.setdefault(state, []).append(v)
    if not prices:
        return None
    # "below" uses compare()'s ±0.5% band, so a mandi at ₹2,584 against ₹2,585
    # is level with MSP here exactly as it is on its own /bhav page.
    below = lambda vs: sum((msp.compare(v, floor) or {}).get("side") == "below" for v in vs)
    return {
        "n": len(prices), "below": below(prices), "mid": round(median(prices)),
        "from": date.fromisoformat(oldest), "to": date.fromisoformat(newest),
        "states": sorted(({"state": s, "n": len(v), "below": below(v),
                           "mid": round(median(v))} for s, v in states.items()),
                         key=lambda r: (-r["n"], r["state"])),
    }


def _span(live: dict) -> str:
    """'10 से 16 दिसंबर 2026' — the days the reports came from."""
    a, b = live["from"], live["to"]
    if a == b:
        return _hindi_date(b)
    if (a.month, a.year) == (b.month, b.year):
        return f"{a.day} से {_hindi_date(b)}"
    return f"{_hindi_date(a)} से {_hindi_date(b)}"


def _below_txt(n: int, below: int) -> str:
    if not below:
        return f"{n} में से किसी मंडी में MSP से नीचे नहीं" if n > 1 else "MSP से नीचे नहीं"
    if below == n:
        return f"सभी {n} मंडियों में MSP से नीचे" if n > 1 else "MSP से नीचे"
    return f"{n} में से {below} {'मंडी' if below == 1 else 'मंडियों'} में MSP से नीचे"


# ── the calculator ───────────────────────────────────────────

def _calc_data() -> dict:
    """Every rate the picker offers, a crop's second grade included."""
    out: dict = {}
    for key in msp.crop_keys():
        c = msp.crop(key) or {}
        for vk in [""] + list(c.get("variants") or {}):
            hist = msp.history(key, vk)
            today = date.today()
            cur = next((r for r in hist if r["from"] <= today <= r["until"]), None)
            nxt = next((r for r in hist if r["from"] > today), None)
            if not cur:
                continue
            hi = (c["variants"][vk]["hi"] if vk else c["hi"])
            out[f"{key}:{vk}" if vk else key] = {
                "hi": hi, "msp": cur["msp"], "s": cur["short"],
                "nm": nxt["msp"] if nxt else 0, "ns": nxt["short"] if nxt else ""}
    return out


def _calc_html(selected: str) -> str:
    data = _calc_data()
    if not data:
        return ""
    if selected not in data:
        selected = DEFAULT_CROP if DEFAULT_CROP in data else next(iter(data))
    d = data[selected]
    opts = "".join(
        f'<option value="{escape(k)}"{" selected" if k == selected else ""}>'
        f'{escape(v["hi"])} — ₹{v["msp"]:,}</option>' for k, v in data.items())
    nxt = (f'<div class="mp-line"><span>{escape(d["ns"])} की दर पर</span>'
           f'<b>{_inr(d["nm"] * DEFAULT_QTY)}</b></div>' if d["nm"] else "")
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return f"""<section class="mp-calc" id="hisab" aria-label="MSP कैलकुलेटर">
<h2>अपनी उपज का हिसाब लगाएँ</h2>
<label class="mp-f"><span>फसल</span><select id="mp-crop">{opts}</select></label>
<div class="mp-two">
<label class="mp-f"><span>कितने क्विंटल</span><input id="mp-q" type="number" inputmode="decimal" min="0" step="any" value="{DEFAULT_QTY}"></label>
<label class="mp-f"><span>मंडी का भाव ₹/क्विंटल</span><input id="mp-b" type="number" inputmode="decimal" min="0" step="any" placeholder="चाहें तो भरें"></label>
</div>
<div class="mp-out" id="mp-out" aria-live="polite">
<div class="mp-line big"><span>MSP पर ({escape(d["s"])})</span><b>{_inr(d["msp"] * DEFAULT_QTY)}</b></div>{nxt}
</div>
<p class="mp-fine">यह सिर्फ़ गुणा-भाग है, भुगतान का वादा नहीं। असल रकम तौल, नमी और गुणवत्ता की जाँच पर टिकी है।</p>
</section>
<script type="application/json" id="mp-data">{blob}</script>
<script>{_CALC_JS}</script>"""


_CALC_JS = """
(function(){
var D=JSON.parse(document.getElementById('mp-data').textContent),
    c=document.getElementById('mp-crop'),q=document.getElementById('mp-q'),
    b=document.getElementById('mp-b'),o=document.getElementById('mp-out');
function inr(n){return '\\u20b9'+Math.round(n).toLocaleString('en-IN');}
function line(l,v,k){var d=document.createElement('div'),s=document.createElement('span'),
  t=document.createElement('b');d.className='mp-line'+(k?' '+k:'');
  s.textContent=l;t.textContent=v;d.appendChild(s);d.appendChild(t);o.appendChild(d);}
function show(){
  var d=D[c.value],n=Math.max(0,parseFloat(q.value)||0),m=Math.max(0,parseFloat(b.value)||0);
  o.textContent='';
  line('MSP पर ('+d.s+')',inr(d.msp*n),'big');
  if(d.nm)line(d.ns+' की दर पर',inr(d.nm*n));
  if(m>0){
    line('मंडी के भाव पर',inr(m*n));
    var g=(m-d.msp)*n;
    line(g<0?'मंडी में MSP से कम':(g>0?'मंडी में MSP से ज़्यादा':'मंडी और MSP'),
         g?inr(Math.abs(g)):'बराबर',g<0?'low':(g>0?'high':''));
  }
}
c.addEventListener('change',show);q.addEventListener('input',show);b.addEventListener('input',show);
if(c.value!==c.querySelector('option[selected]').value||q.value!=='10'||b.value)show();
})();
"""


# ── page pieces ──────────────────────────────────────────────

_CSS = """
.mp h2{margin:22px 0 8px}
.mp-board{background:var(--white);border:1px solid var(--border);border-radius:var(--radius-md);
padding:18px 16px;box-shadow:var(--shadow-sm);margin:12px 0 16px;text-align:center}
.mp-now{font-size:13px;color:var(--text-mid);font-weight:600}
.mp-big{font-size:42px;line-height:1.15;font-weight:800;color:var(--green-dark);letter-spacing:-1px;
font-variant-numeric:tabular-nums;margin:2px 0}
.mp-big small{font-size:14px;font-weight:600;color:var(--text-soft);letter-spacing:0;margin-left:4px}
.mp-sub{font-size:13px;color:var(--text-mid);line-height:1.55}
.mp-next{margin-top:12px;padding-top:12px;border-top:1px dashed var(--border);font-size:14.5px;
line-height:1.55;color:var(--text-mid)}
.mp-next b{color:var(--green-mid);font-weight:800;font-variant-numeric:tabular-nums}
.mp-list{list-style:none;margin:0;padding:0;background:var(--white);border:1px solid var(--border);
border-radius:var(--radius-md);box-shadow:var(--shadow-sm);overflow:hidden}
.mp-list li+li{border-top:1px solid var(--border)}
.mp-row{display:grid;grid-template-columns:1fr auto;gap:2px 12px;align-items:baseline;padding:12px 14px;
text-decoration:none;color:inherit}
.mp-row:hover,.mp-row:focus-visible{background:var(--green-pale)}
.mp-row b{font-size:15.5px;font-weight:700;color:var(--text-dark)}
.mp-row .v{font-size:17px;font-weight:800;color:var(--green-dark);font-variant-numeric:tabular-nums;
text-align:right;white-space:nowrap}
.mp-row small{font-size:12px;color:var(--text-mid);line-height:1.45}
.mp-row small.r{text-align:right;white-space:nowrap}
.mp-when{font-size:12.5px;color:var(--text-mid);margin:0 0 8px;line-height:1.55}
.mp-when a,.mp-fine a{color:var(--green-mid)}
.mp-calc{background:var(--white);border:1px solid var(--border);border-radius:var(--radius-md);
padding:14px 16px 12px;box-shadow:var(--shadow-sm);margin:16px 0}
.mp-calc h2{margin:0 0 10px;font-size:17px}
.mp-f{display:block;margin-bottom:10px}
.mp-f span{display:block;font-size:12.5px;font-weight:600;color:var(--text-mid);margin-bottom:4px}
.mp-f select,.mp-f input{font:inherit;font-size:16px;width:100%;box-sizing:border-box;height:46px;
padding:0 12px;border:1.5px solid var(--border);border-radius:12px;background:var(--cream);color:var(--text-dark)}
.mp-f select:focus,.mp-f input:focus{outline:2px solid var(--green-light);outline-offset:1px}
.mp-two{display:grid;grid-template-columns:1fr 1fr;gap:10px;align-items:end}
.mp-line{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:8px 0;
border-top:1px solid var(--border);font-size:14px;color:var(--text-mid)}
.mp-line b{font-size:16px;font-weight:800;color:var(--text-dark);font-variant-numeric:tabular-nums;white-space:nowrap}
.mp-line.big b{font-size:22px;color:var(--green-dark)}
.mp-line.low b{color:#9a6407}
.mp-line.high b{color:var(--green-mid)}
.mp-fine{font-size:12px;color:var(--text-mid);line-height:1.55;margin:8px 0 0}
.mp-tw{overflow-x:auto;-webkit-overflow-scrolling:touch;background:var(--white);border:1px solid var(--border);
border-radius:var(--radius-md);box-shadow:var(--shadow-sm)}
.mp-t{border-collapse:collapse;width:100%;font-size:14px}
.mp-t th,.mp-t td{padding:10px 12px;text-align:left;border-bottom:1px solid var(--border)}
.mp-t tr:last-child td{border-bottom:0}
.mp-t th{font-size:12px;color:var(--text-mid);font-weight:700;background:var(--cream)}
.mp-t .n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.mp-t a{color:var(--green-mid);font-weight:700;text-decoration:none}
.mp-t .low{color:#9a6407;font-weight:700}
.mp-t .high{color:var(--green-mid);font-weight:700}
.mp-h{width:100%;border-collapse:collapse;font-size:14px}
.mp-h td{padding:5px 0;vertical-align:middle}
.mp-h .y{width:66px;color:var(--text-mid);font-size:13px;white-space:nowrap}
.mp-h .a{width:104px;text-align:right;font-weight:800;color:var(--text-dark);
font-variant-numeric:tabular-nums;white-space:nowrap}
.mp-h .a small{display:block;font-size:11.5px;font-weight:600;color:var(--text-mid)}
.mp-bar{display:block;height:20px;border-radius:0 4px 4px 0;background:#2d6a4f}
.mp-bar.next{background:repeating-linear-gradient(45deg,#2d6a4f 0 5px,#79a892 5px 10px)}
.mp-links{display:grid;gap:8px;margin:8px 0 0;padding:0;list-style:none}
.mp-links a{display:block;background:var(--white);border:1px solid var(--border);border-radius:12px;
padding:12px 14px;font-size:14.5px;font-weight:700;color:var(--green-dark);text-decoration:none}
.mp-links a:hover{border-color:var(--green-light)}
.mp-chips{display:flex;flex-wrap:wrap;gap:8px}
.mp-chips a{background:var(--white);border:1px solid var(--border);border-radius:20px;padding:8px 14px;
font-size:13.5px;font-weight:600;color:var(--green-dark);text-decoration:none}
.mp p.t{font-size:14.5px;line-height:1.7;color:var(--text-mid)}
.mp p.t a{color:var(--green-mid);font-weight:700}
.mp-list+.mp-when,.mp-tw+.mp-when{margin-top:10px}
@media(min-width:760px){.mp{max-width:760px;margin:0 auto}}
"""


def _href(key: str) -> str:
    return (msp.crop(key) or {}).get("page") or f"/msp/{key}"


def _hub_rows(group: str) -> str:
    out = []
    for key in msp.crop_keys(group):
        m = msp.msp_for(key)
        if not m:
            continue
        live = _live(key)
        left = _below_txt(live["n"], live["below"]) if live else ""
        # Under the rate: next season's if it is out, else the rise on last.
        nxt = ""
        if m["next"]:
            nxt = f'{m["next"]["year"]} में ₹{m["next"]["msp"]:,}'
        elif m["prev"]:
            d = m["msp"] - m["prev"]["msp"]
            nxt = f'पिछले साल से {"+" if d >= 0 else "−"}₹{abs(d):,}'
        out.append(
            f'<li><a class="mp-row" href="{escape(_href(key))}">'
            f'<b>{escape(m["hi"])}</b><span class="v">₹{m["msp"]:,}</span>'
            f'<small>{escape(left)}</small>'
            f'<small class="r">{escape(nxt)}</small></a></li>')
        for v in (msp.crop(key).get("variants") or {}):
            h = next((r for r in msp.history(key, v) if r["season_key"] == m["season_key"]), None)
            if h:
                out.append(f'<li><a class="mp-row" href="{escape(_href(key))}">'
                           f'<b>{escape(msp.crop(key)["variants"][v]["hi"])}</b>'
                           f'<span class="v">₹{h["msp"]:,}</span></a></li>')
    return f'<ul class="mp-list">{"".join(out)}</ul>' if out else ""


def _season_line(group: str) -> str:
    """'खरीफ 2026-27 · 1 अक्टूबर 2026 से 30 सितंबर 2027 · PIB …' for the hub."""
    for key in msp.crop_keys(group):
        m = msp.msp_for(key)
        if not m:
            continue
        cur = next(r for r in msp.history(key) if r["season_key"] == m["season_key"])
        s = (f'{escape(cur["short"])}: {_hindi_date(cur["from"])} से {_hindi_date(cur["until"])} तक। '
             f'<a href="{escape(cur["source_url"])}" rel="nofollow noopener" target="_blank">'
             f'PIB की विज्ञप्ति</a>')
        n = m["next"]
        if n:
            s += (f'। {escape(n["short"])} की नई दरें {_hindi_date(n["from"])} से लागू होंगी '
                  f'(<a href="{escape(n["source_url"])}" rel="nofollow noopener" target="_blank">'
                  f'PIB</a>)')
        return f'<p class="mp-when">{s}। दरें ₹ प्रति क्विंटल में।</p>'
    return ""


def _guides_html(key: str = "") -> str:
    hits = [(s, t) for s, t, crops in GUIDES if not key or key in crops]
    if not hits:
        return ""
    return ('<ul class="mp-links">' + "".join(
        f'<li><a href="/articles/{s}">{escape(t)} →</a></li>' for s, t in hits) + "</ul>")


_WHY_LOW = ("मंडी में दाम नमी, दाने की सफ़ाई और किस्म से भी घटता-बढ़ता है, जबकि MSP तय गुणवत्ता "
            "(FAQ) वाली उपज का रेट है।")

_WHAT = ("MSP यानी न्यूनतम समर्थन मूल्य वह रेट है जिस पर सरकार की एजेंसियाँ किसान से फसल खरीदती हैं। "
         "मंडी में व्यापारी का दाम इससे कम या ज़्यादा हो सकता है। MSP पर बेचने के लिए पहले से पंजीकरण, "
         "ज़मीन के कागज़ और तय गुणवत्ता वाली उपज चाहिए, और खरीद तभी होती है जब राज्य में केंद्र खुले हों।")


@router.get("/msp", response_class=HTMLResponse)
def msp_hub():
    keys = [k for k in msp.crop_keys() if msp.msp_for(k)]
    if not keys:
        return _not_found()
    m = {k: msp.msp_for(k) for k in keys}
    kh = next((m[k] for k in msp.crop_keys("kharif") if k in m), None)
    year = (kh or next(iter(m.values())))["season_label"].rsplit(" ", 1)[-1]

    def one(k):
        r = m.get(k)
        if not r:
            return ""
        n = f' (अगले सीजन ₹{r["next"]["msp"]:,})' if r["next"] else ""
        return f'{r["hi"]} ₹{r["msp"]:,}{n}'

    bits = [b for b in (one("wheat"), one("paddy"), one("mustard"), one("gram"),
                        one("soybean")) if b]
    by_key = {k: _live(k) for k in keys}
    lives = [x for x in by_key.values() if x]
    live_note = ""
    if lives:
        span = _span({"from": min(x["from"] for x in lives), "to": max(x["to"] for x in lives)})
        live_note = (f'<p class="mp-when">"MSP से नीचे" वाली गिनती {span} की मंडी रिपोर्टों '
                     f'(Agmarknet) से है। {_WHY_LOW}</p>')

    # The crops a farmer is most likely losing on this week: at least 20 mandis
    # reporting (fewer is anecdote) and two in three of them below MSP.
    low = sorted((k for k, x in by_key.items()
                  if x and x["n"] >= 20 and x["below"] * 3 >= x["n"] * 2),
                 key=lambda k: -by_key[k]["below"] / by_key[k]["n"])[:5]
    low_html = ""
    if low:
        low_html = ('<h2>इन फसलों का भाव ज़्यादातर मंडियों में MSP से नीचे</h2>'
                    '<ul class="mp-list">' + "".join(
                        f'<li><a class="mp-row" href="{escape(_href(k))}"><b>{escape(m[k]["hi"])}</b>'
                        f'<span class="v">₹{by_key[k]["mid"]:,}</span>'
                        f'<small>{escape(_below_txt(by_key[k]["n"], by_key[k]["below"]))}</small>'
                        f'<small class="r">बीच का भाव · MSP ₹{m[k]["msp"]:,}</small></a></li>'
                        for k in low) + "</ul>")

    groups = [("kharif", "खरीफ फसलों का MSP"), ("rabi", "रबी फसलों का MSP"),
              ("other", "खोपरा और जूट का MSP")]
    # In the months when rabi is being sold, rabi comes first.
    if date.today().month in (3, 4, 5, 6):
        groups = [groups[1], groups[0], groups[2]]
    sections = "".join(
        f"<h2>{t}</h2>{_season_line(g)}{_hub_rows(g)}" for g, t in groups if _hub_rows(g))

    faqs = [
        (f"{year} में MSP कितना है?",
         f"{', '.join(bits)} प्रति क्विंटल। बाकी फसलों की दरें ऊपर की सूची में हैं।"),
        ("MSP क्या होता है?", _WHAT),
        ("कितनी फसलों पर MSP मिलता है?",
         f"केंद्र सरकार {len(msp.crop_keys())} फसलों का MSP घोषित करती है: 14 खरीफ, 6 रबी, और खोपरा व कच्चा जूट। "
         "गन्ने का MSP नहीं, FRP और राज्यों का SAP होता है। बासमती धान की MSP पर खरीद नहीं होती।"),
        ("नया MSP कब से लागू होता है?",
         "खरीफ फसलों की दर 1 अक्टूबर से और रबी फसलों की दर 1 अप्रैल से शुरू होने वाले विपणन सीजन पर लागू होती है। "
         "दर बुवाई से पहले घोषित हो जाती है, इसलिए रबी में अगले सीजन की दर पहले से दिखती है।"),
        ("क्या यह सरकारी वेबसाइट है?",
         "नहीं। कृषि मित्र एक निजी वेबसाइट है। हम न खरीद करते हैं, न पंजीकरण। दरें भारत सरकार की PIB "
         "विज्ञप्तियों से ली गई हैं और हर सीजन के साथ उसका लिंक दिया है।"),
    ]
    faq_html, faq_ld = _faq(faqs)
    ld = _ld(faq_ld, _crumb_ld([("कृषि मित्र", f"{SITE}/"), ("मंडी भाव", f"{SITE}/bhav"),
                                ("MSP", CANON)]))
    body = f"""<div class="mp">
{_tier_head(f"MSP {escape(year)}: {len(keys)} फसलों का सरकारी रेट", "न्यूनतम समर्थन मूल्य, ₹ प्रति क्विंटल · स्रोत: PIB, भारत सरकार")}
{_calc_html(DEFAULT_CROP)}
{low_html}
{live_note}
{sections}
<h2>MSP क्या है और किसे मिलता है</h2>
<p class="t">{_WHAT}</p>
<h2>राज्यवार खरीद और पंजीकरण</h2>
{_guides_html()}
<h2>गन्ने का रेट</h2>
<p class="t">गन्ने पर MSP नहीं, केंद्र का FRP और राज्यों का SAP लागू होता है। <a href="/ganna">राज्यवार गन्ना रेट देखें</a>।</p>
<h2>अक्सर पूछे जाने वाले सवाल</h2>
{faq_html}
</div>"""
    title = _fit(f"MSP List {year}: गेहूं, धान, सरसों समेत {len(keys)} फसलों का सरकारी रेट",
                 f"MSP List {year}: {len(keys)} फसलों का सरकारी रेट")
    tail = ("साथ में देखें कितनी मंडियों में भाव MSP से नीचे है।" if lives
            else "साथ में अपनी उपज का हिसाब।")
    desc = _fit(f"MSP {year} की पूरी लिस्ट, ₹/क्विंटल: {', '.join(bits)}। {tail}",
                f"MSP {year} की पूरी लिस्ट, ₹/क्विंटल: {', '.join(bits[:3])}। {tail}",
                f"MSP {year}: {len(keys)} फसलों का सरकारी रेट, ₹ प्रति क्विंटल। {tail}",
                f"MSP {year}: {len(keys)} फसलों का सरकारी रेट, ₹ प्रति क्विंटल।", limit=162)
    crumbs = (f'<a href="{SITE}/">कृषि मित्र</a> › <a href="{SITE}/bhav">मंडी भाव</a> › MSP')
    return _doc(title, desc, CANON, crumbs, body, ld, active="", extra_css=_CSS,
                updated=max((x["to"] for x in lives), default=_announced()).isoformat(),
                footer_note=_FOOTER_NOTE)


def _announced(key: str = "") -> date:
    """The newest day any shown rate was announced: what the page's
    dateModified falls back to when there is no mandi data to date it by."""
    days = [r["announced"] for k in ([key] if key else msp.crop_keys())
            for r in msp.history(k) if r["announced"]]
    return max(days, default=date(2026, 12, 24))


def _history_html(key: str) -> str:
    """Five seasons as bars from zero, each with its own figure, so it reads
    as a table with no script. An announced season is hatched and says so."""
    hist = msp.history(key)
    if len(hist) < 2:
        return ""
    top = max(r["msp"] for r in hist)
    today = date.today()
    rows = []
    for r in hist:
        nxt = r["from"] > today
        diff = "" if r["diff"] is None else (
            f'<small>{"+" if r["diff"] >= 0 else "−"}₹{abs(r["diff"]):,}</small>')
        tip = f'{r["short"]}: ₹{r["msp"]:,}/क्विंटल'
        rows.append(
            f'<tr title="{escape(tip)}"><td class="y">{escape(r["year"])}</td>'
            f'<td><span class="mp-bar{" next" if nxt else ""}" '
            f'style="width:{r["msp"] / top * 100:.1f}%"></span></td>'
            f'<td class="a">₹{r["msp"]:,}{diff}</td></tr>')
    first, last = hist[0], hist[-1]
    up = last["msp"] - first["msp"]
    lead = (f'{first["year"]} से {last["year"]} के बीच MSP ₹{first["msp"]:,} से ₹{last["msp"]:,} हुआ, '
            f'यानी ₹{up:,} ({up / first["msp"] * 100:.0f}%) की बढ़ोतरी।')
    hatch = (' धारीदार पट्टी अगले सीजन की घोषित दर है।'
             if any(r["from"] > today for r in hist) else "")
    return (f'<h2>पिछले सालों का MSP</h2><p class="t">{lead}{hatch}</p>'
            f'<div class="card-w"><table class="mp-h"><tbody>{"".join(rows)}</tbody></table></div>')


def _live_html(key: str, m: dict, live: dict, cs: str, idx: dict) -> str:
    known = idx.get("states", {}).get(cs, {})
    rows = []
    for r in live["states"]:
        ss = _slugify(r["state"])
        name = escape(_hindi_state(r["state"]))
        if ss in known:
            name = f'<a href="/bhav/{cs}/{ss}">{name}</a>'
        c = msp.compare(r["mid"], m["msp"])
        gap = ("बराबर" if c["side"] == "at" else
               f'₹{c["abs_diff"]:,} {"ऊपर" if c["side"] == "above" else "नीचे"}')
        cls = {"above": "high", "below": "low"}.get(c["side"], "")
        rows.append(f'<tr><td>{name}</td><td class="n">{r["n"]}</td>'
                    f'<td class="n">₹{r["mid"]:,}</td><td class="n {cls}">{gap}</td></tr>')
    lead = (f'{_span(live)} की रिपोर्टों में {m["hi"]} {_below_txt(live["n"], live["below"])} बिका। '
            if live["below"] and live["n"] > 1 else
            f'{_span(live)} की रिपोर्टों में {live["n"]} मंडियों का भाव मिला, और किसी में MSP से नीचे नहीं था। '
            if not live["below"] else f'{_span(live)} की रिपोर्ट {live["n"]} मंडी की है। ')
    return (f'<h2>मंडियों में {escape(m["hi"])} का भाव MSP से ऊपर है या नीचे?</h2>'
            f'<p class="t">{escape(lead)}बीच का भाव ₹{live["mid"]:,} प्रति क्विंटल रहा, यानी आधी मंडियाँ '
            f'इससे ऊपर और आधी नीचे। {_WHY_LOW}</p>'
            '<div class="mp-tw"><table class="mp-t"><thead><tr><th>राज्य</th><th class="n">मंडियाँ</th>'
            '<th class="n">बीच का भाव</th><th class="n">MSP से</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>')


@router.get("/msp/{key}", response_class=HTMLResponse)
def msp_crop(key: str):
    c = msp.crop(key.lower())
    if not c:
        return _not_found()
    if key != key.lower():
        return RedirectResponse(f"/msp/{key.lower()}", status_code=301)
    if c.get("page"):
        # 302, not 301: which page answers this crop is our choice for now.
        return RedirectResponse(c["page"], status_code=302)
    m = msp.msp_for(key)
    if not m:
        return RedirectResponse("/msp", status_code=302)

    hi, en, cur_y = m["hi"], c["en"], ""
    hist = msp.history(key)
    cur = next(r for r in hist if r["season_key"] == m["season_key"])
    cur_y, nxt = cur["year"], m["next"]
    canon = f"{CANON}/{key}"
    idx = _get_index()
    cs = _slugify(c.get("feed", ""))
    in_feed = cs in idx.get("crops", {})
    live = _live(key, db=True)
    bhav = f"/bhav/{cs}" if in_feed else "/bhav"

    sub = [f'₹{m["msp"] / 100:,.2f} प्रति किलो']
    if m["prev"]:
        d = m["msp"] - m["prev"]["msp"]
        sub.append(f'पिछले सीजन से {"+" if d >= 0 else "−"}₹{abs(d):,}')
    nxt_html = ""
    if nxt:
        rise = nxt["msp"] - m["msp"]
        nxt_html = (f'<div class="mp-next">{escape(nxt["short"])} के लिए <b>₹{nxt["msp"]:,}</b> घोषित '
                    f'({"+" if rise >= 0 else "−"}₹{abs(rise):,})। यह दर {_hindi_date(nxt["from"])} से '
                    f'शुरू होने वाले सीजन में लागू होगी।</div>')
    note = f'<p class="mp-fine">{escape(m["note"])}</p>' if m["note"] else ""
    board = f"""<section class="mp-board">
<div class="mp-now">{escape(cur["label"])}</div>
<div class="mp-big">₹{m["msp"]:,}<small>/क्विंटल</small></div>
<div class="mp-sub">{" · ".join(sub)}</div>
<div class="mp-sub">{_hindi_date(cur["from"])} से {_hindi_date(cur["until"])} तक</div>
{note}{nxt_html}</section>"""

    cost_html = ""
    if m["cost"]:
        pct = (m["msp"] / m["cost"] - 1) * 100
        cost_html = (f'<h2>लागत के मुक़ाबले MSP</h2><p class="t">सरकार ने {escape(cur["short"])} के लिए {escape(hi)} की '
                     f'लागत ₹{m["cost"]:,} प्रति क्विंटल मानी है, यानी MSP उससे करीब {pct:.0f}% ऊपर है। इस लागत में बीज, '
                     f'खाद, मज़दूरी, सिंचाई जैसे खर्च और घर के लोगों की मेहनत गिनी जाती है। यह पूरे देश का औसत है, '
                     f'आपके खेत की लागत अलग हो सकती है।</p>')

    buy_txt, buy_links = _buyer(key)
    portals = ("<ul class=\"mp-links\">" + "".join(
        f'<li><a href="{u}" rel="nofollow noopener" target="_blank">{escape(t)} (आधिकारिक साइट) ↗</a></li>'
        for u, t in buy_links) + "</ul>") if buy_links else ""

    faqs = [(f"{hi} का MSP {cur_y} कितना है?",
             f"{cur['label']} के लिए {hi} का न्यूनतम समर्थन मूल्य ₹{m['msp']:,} प्रति क्विंटल है, "
             f"यानी ₹{m['msp'] / 100:,.2f} प्रति किलो।" + (f" {m['note']}" if m["note"] else ""))]
    if nxt:
        faqs.append((f"{hi} का MSP {nxt['year']} कितना है?",
                     f"{nxt['label']} के लिए ₹{nxt['msp']:,} प्रति क्विंटल घोषित है। यह {_hindi_date(nxt['from'])} "
                     f"से शुरू होने वाले सीजन में लागू होगा।"))
    if live:
        faqs.append((f"क्या मंडी में {hi} MSP से नीचे बिक रहा है?",
                     f"{_span(live)} की रिपोर्टों में {_below_txt(live['n'], live['below'])} भाव रहा। "
                     f"बीच का भाव ₹{live['mid']:,} प्रति क्विंटल था। {_WHY_LOW}"))
    faqs += [(f"MSP पर {hi} कौन खरीदता है?", buy_txt),
             ("क्या यह सरकारी वेबसाइट है?",
              "नहीं। कृषि मित्र एक निजी वेबसाइट है। हम न खरीद करते हैं, न पंजीकरण। दरें PIB की विज्ञप्ति से हैं।")]
    faq_html, faq_ld = _faq(faqs)
    ld = _ld(faq_ld, _crumb_ld([("कृषि मित्र", f"{SITE}/"), ("MSP", CANON), (hi, canon)]))

    src = " · ".join(
        f'<a href="{escape(r["source_url"])}" rel="nofollow noopener" target="_blank">'
        f'{escape(r["short"])}: PIB</a>' for r in ([cur] + ([nxt] if nxt else [])))
    chips = "".join(f'<a href="{escape(_href(k))}">{escape(msp.crop(k)["hi"])}</a>'
                    for k in msp.crop_keys() if k != key and msp.msp_for(k))
    g = _guides_html(key)
    body = f"""<div class="mp">
{_tier_head(f"{escape(hi)} का MSP {escape(cur_y)}", "न्यूनतम समर्थन मूल्य · स्रोत: PIB, भारत सरकार")}
{board}
{_live_html(key, m, live, cs, idx) if live else ""}
<p class="mp-when"><a href="{bhav}">{escape(hi)} का मंडी भाव अपने जिले में देखें →</a></p>
{_calc_html(key)}
{_history_html(key)}
{cost_html}
<h2>MSP पर कौन खरीदता है</h2>
<p class="t">{escape(buy_txt)}</p>
{portals}
{g}
<h2>अक्सर पूछे जाने वाले सवाल</h2>
{faq_html}
<p class="mp-fine">स्रोत: {src}</p>
<h2>दूसरी फसलों का MSP</h2>
<div class="mp-chips"><a href="/msp">पूरी लिस्ट</a>{chips}</div>
</div>"""
    title = _fit(
        *([f"{hi} का MSP {cur_y}: ₹{m['msp']:,}, {nxt['year']}: ₹{nxt['msp']:,} — {en} MSP",
           f"{hi} का MSP {cur_y}: ₹{m['msp']:,}, {nxt['year']}: ₹{nxt['msp']:,}"] if nxt else []),
        f"{hi} का MSP {cur_y}: ₹{m['msp']:,} प्रति क्विंटल — {en} MSP Rate",
        f"{hi} का MSP {cur_y}: ₹{m['msp']:,} — {en} MSP",
        f"{hi} का MSP {cur_y}: ₹{m['msp']:,}")
    head = f"{cur['short']} में {hi} का MSP ₹{m['msp']:,}/क्विंटल"
    if nxt:
        head += f", {nxt['short']} में ₹{nxt['msp']:,}"
    mid = (f" {_below_txt(live['n'], live['below'])} बिका।" if live and live["below"] and live["n"] > 1 else "")
    # Only what this page really carries: jute and copra have no mandi
    # comparison, and nobody has one while the feed is down.
    versus = "राज्यवार मंडी भाव से तुलना और " if live else ""
    desc = _fit(f"{head}।{mid} पिछले {len(hist)} सीजन की दरें, {versus}अपनी उपज का हिसाब।",
                f"{head}। पिछले {len(hist)} सीजन की दरें, {versus}अपनी उपज का हिसाब।",
                f"{head}। पिछले सीजन की दरें और अपनी उपज का हिसाब।",
                f"{head}।", limit=162)
    crumbs = (f'<a href="{SITE}/">कृषि मित्र</a> › <a href="{CANON}">MSP</a> › {escape(hi)}')
    return _doc(title, desc, canon, crumbs, body, ld, active="", extra_css=_CSS,
                crop=cs if in_feed else "",
                updated=(live["to"] if live else _announced(key)).isoformat(),
                footer_note=_FOOTER_NOTE)


def sitemap_urls() -> list[tuple[str, str]]:
    """(path, lastmod) for every page here that answers 200 itself. The date is
    the announcement of the newest rate, not the mandi feed's: the comparison
    moves every day, the page's subject does not."""
    out = [("/msp", _announced().isoformat())]
    out += [(f"/msp/{k}", _announced(k).isoformat()) for k in msp.crop_keys()
            if not (msp.crop(k) or {}).get("page") and msp.msp_for(k)]
    return out
