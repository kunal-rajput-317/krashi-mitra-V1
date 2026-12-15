# ============================================================
# services/bhav_ask.py
# स्मार्ट खोज — reads a farmer's price question the way he types or says it.
#
#   "aaj ka gehu bhav lucknow"      → crop गेहूं, district Lucknow
#   "लखनऊ गेहूं का भाव"              → the same
#   "pyaj rate lasalgaon"           → crop प्याज, market Lasalgaon (Nashik)
#   "sarso bhav rajasthan"          → crop सरसों, state Rajasthan
#
# Pure word-matching over the names the site already has: the crop and place
# names in the /bhav index, their Hindi names, and a small table of the ways
# crops are written in Roman Hindi. No AI, no database, nothing to download —
# the price itself is always read from the mandi data by the caller, never
# produced here, so a wrong guess can only open the wrong page, never invent
# a number.
#
# The vocabulary is built from whatever index it is given, so a crop or a
# district that starts reporting tomorrow is searchable tomorrow with no list
# to update by hand.
# ============================================================

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field

# Words that carry no crop or place: the "aaj ka … bhav kya hai" around the
# question. Matched AFTER fold(), so every spelling that folds alike is covered
# (bhav / bhaw / bhao, kimat / keemat, ...).
_STOP_WORDS = """
aaj aj ajj aaja kal abhi today todays latest live now
ka ki ke ko me mein main mai mei se par pe hai he hain h kya kyaa kitna kitni kitne
bhav bhaw bhao bhau bhaav bhavv rate rates ret price prices pric daam dam dham
kimat keemat kimmat qimat value
mandi mandee mandiyo mandiyon market markets bazar bazaar apmc
quintal kuntal qtl kg kilo per prati
the of in at for what is whats how much tell me please plz pls batao bataiye bataye
dikhao dekho chal raha rha rhe rahe hua
mera meri mere hamara hamare apna apne yaha yahan
आज कल अभी का की के को में मे से पर पे है हैं क्या कितना कितनी कितने
भाव भाओ रेट दाम कीमत मूल्य मंडी मण्डी मंडियों बाजार बाज़ार
क्विंटल प्रति किलो बताओ बताइए दिखाओ चल रहा रही मेरा मेरी अपना यहां यहाँ ताजा ताज़ा
"""

# How farmers write crop names in Roman Hindi (and a few regional words),
# keyed by the Hindi name bhav._hindi_name() gives the commodity. A crop the
# index does not carry is simply skipped, so this table can only add matches.
ROMAN_CROPS: dict[str, tuple[str, ...]] = {
    "गेहूं": ("gehu", "gehun", "gehoon", "gehoo", "gahu", "gaihu", "geun", "kanak", "wheat"),
    "धान": ("dhan", "dhaan", "paddy", "jhona", "jhone"),
    "चावल": ("chawal", "chaval", "chamal", "rice"),
    "बासमती धान": ("basmati",),
    "प्याज": ("pyaj", "pyaz", "pyaaj", "pyaaz", "piyaj", "piyaz", "kanda", "onion"),
    "आलू": ("aloo", "alu", "aalu", "batata", "potato"),
    "टमाटर": ("tamatar", "tamater", "tomato", "tomatar"),
    "मक्का": ("makka", "makki", "makai", "bhutta", "maize", "corn"),
    "सोयाबीन": ("soyabean", "soybean", "soya", "soyabin"),
    "चना": ("chana", "channa", "chhana", "gram", "harbhara"),
    "सरसों": ("sarson", "sarso", "sarsoo", "sarsu", "rai", "mustard"),
    "लहसुन": ("lahsun", "lehsun", "lasun", "lahsan", "lasan", "garlic"),
    "मिर्च": ("mirch", "mirchi", "chilli", "chili"),
    "हरी मिर्च": ("hari mirch", "hari mirchi"),
    "लाल मिर्च": ("lal mirch", "lal mirchi"),
    "हल्दी": ("haldi", "turmeric"),
    "मूंगफली": ("mungfali", "moongfali", "mungphali", "moongphali", "shengdana", "groundnut"),
    "अरहर": ("arhar", "tur", "toor", "tuar", "tuvar"),
    "उड़द": ("urad", "udad", "urd"),
    "मूंग": ("moong", "mung"),
    "मसूर": ("masoor", "masur", "lentil"),
    "कपास": ("kapas", "narma", "cotton"),
    "मटर": ("matar", "mattar", "peas"),
    "हरी मटर": ("hari matar",),
    "बैंगन": ("baingan", "bengan", "baigan", "brinjal"),
    "अदरक": ("adrak", "adarak", "ginger"),
    "भिंडी": ("bhindi", "bhendi", "okra"),
    "केला": ("kela", "banana"),
    "करेला": ("karela", "karla"),
    "खीरा": ("kheera", "khira", "cucumber"),
    "लौकी": ("lauki", "ghiya", "dudhi"),
    "पत्तागोभी": ("patta gobhi", "pattagobhi", "band gobhi", "bandh gobhi", "cabbage"),
    "पत्ता गोभी": ("patta gobhi", "pattagobhi", "band gobhi", "bandh gobhi", "cabbage"),
    "फूलगोभी": ("phool gobhi", "phoolgobhi", "fool gobhi", "gobhi", "cauliflower"),
    "कद्दू": ("kaddu", "pumpkin"),
    "आम": ("aam", "mango"),
    "नींबू": ("nimbu", "neembu", "limbu", "lemon"),
    "गाजर": ("gajar", "carrot"),
    "धनिया": ("dhaniya", "dhania", "coriander"),
    "मूली": ("mooli", "muli", "radish"),
    "पपीता": ("papita", "papaya"),
    "शिमला मिर्च": ("shimla mirch", "shimla mirchi", "capsicum"),
    "सेब": ("seb", "sev", "apple"),
    "अमरूद": ("amrud", "amrood", "guava"),
    "बाजरा": ("bajra", "bajri"),
    "ज्वार": ("jowar", "jwar", "juwar"),
    "जौ": ("jau", "barley"),
    "जीरा": ("jeera", "jira", "cumin"),
    "नारियल": ("nariyal", "coconut"),
    "तरबूज": ("tarbuj", "tarbooz", "watermelon"),
    "अंगूर": ("angoor", "angur", "grapes"),
    "अनार": ("anar", "pomegranate"),
    "संतरा": ("santra", "santara", "orange"),
    "पालक": ("palak", "spinach"),
    "मेथी": ("methi",),
    "गुड़": ("gud", "gur", "jaggery"),
    "तिल": ("til", "sesame"),
    "ग्वार": ("guar", "gwar"),
    "अलसी": ("alsi", "linseed"),
    "सौंफ": ("saunf", "sonf", "fennel"),
    "अजवाइन": ("ajwain", "ajwan"),
    "रागी": ("ragi", "nachni", "mandua"),
    "मखाना": ("makhana",),
    "तोरई": ("torai", "turai", "tori"),
    "परवल": ("parwal", "parval"),
    "अरबी": ("arbi", "arvi"),
    "शकरकंद": ("shakarkand", "shakarkandi"),
    "चुकंदर": ("chukandar", "beetroot"),
    "टिंडा": ("tinda",),
    "कटहल": ("kathal",),
    "सहजन": ("sahjan", "drumstick"),
    "मशरूम": ("mushroom",),
    "चीनी": ("chini", "sugar"),
}

# Places written in ways the feed never uses: city nicknames and old names.
# Each maps to the feed's spelling, which is then looked up like any other
# name; a target the index does not hold is ignored.
PLACE_ALIASES: dict[str, tuple[str, ...]] = {
    "lko": ("lucknow",), "lakhnau": ("lucknow",), "lakhnou": ("lucknow",),
    "banaras": ("varanasi",), "benaras": ("varanasi",), "kashi": ("varanasi",),
    "allahabad": ("prayagraj",), "prayagraj": ("allahabad",), "prayag": ("prayagraj", "allahabad"),
    "gurugram": ("gurgaon",), "gurgaon": ("gurugram",),
    "bangalore": ("bengaluru",), "bengaluru": ("bangalore",),
    "bombay": ("mumbai",), "calcutta": ("kolkata",), "madras": ("chennai",),
    "baroda": ("vadodara",), "poona": ("pune",),
    "aurangabad": ("chattrapati sambhajinagar", "aurangabad"),
    "sambhajinagar": ("chattrapati sambhajinagar",),
    "ahmednagar": ("ahilyanagar",), "osmanabad": ("dharashiv",),
    "kheri": ("khiri",), "lakhimpur kheri": ("lakhimpur", "khiri"),
    "faizabad": ("ayodhya",), "ayodhya": ("faizabad",),
    "kanpur": ("kanpur nagar",),
}

# Short state names farmers type. Folded on use, like everything else.
STATE_SHORT: dict[str, tuple[str, ...]] = {
    "up": ("uttar pradesh",), "mp": ("madhya pradesh",),
    "hp": ("himachal pradesh",), "ap": ("andhra pradesh",),
    "uk": ("uttarakhand", "uttrakhand"), "wb": ("west bengal",),
    "tn": ("tamil nadu",), "jk": ("jammu and kashmir",),
    "cg": ("chattisgarh", "chhattisgarh"), "mh": ("maharashtra",),
    "delhi": ("nct of delhi",), "दिल्ली": ("nct of delhi",),
    "bengal": ("west bengal",), "kerala": ("keralam", "kerala"),
}

# Words that describe a market rather than name it ("Bharuch APMC",
# "Azadpur (F&V)") — dropped before a market name becomes a key.
_MARKET_NOISE = re.compile(r"\b(apmc|mandi|market|krishi upaj|upaj|samiti|f&v|fruit|veg|vegetable|yard|sub ?yard|grain)\b", re.I)

_MAX_NGRAM = 3
_MAX_QUERY = 120


# ── folding ──────────────────────────────────────────────────
# One loose key per spelling, so "gehu" / "gehoo" / "Gehun" and "गेहूं" / "गेहूँ"
# / "गेहू" each meet their own kind. The Latin rules are bhav._dist_key's (the
# same ones that already join "Pillibhit" to "Pilibhit"); the Devanagari ones
# drop what people leave out when they type fast: the nasal dot, the nukta,
# and the long-vs-short vowel sign.
_LATIN_PAIRS = (("ee", "i"), ("oo", "u"), ("aa", "a"), ("bh", "b"), ("dh", "d"),
                ("kh", "k"), ("gh", "g"), ("ph", "f"), ("th", "t"), ("sh", "s"),
                ("z", "j"), ("w", "v"), ("y", "i"), ("q", "k"))
_DEVA_DROP = dict.fromkeys(map(ord, "ँंः़‌‍"), None)
_DEVA_SAME = str.maketrans({"ी": "ि", "ू": "ु", "ई": "इ",
                            "ऊ": "उ", "ॠ": "ऋ", "ृ": "ु"})


def fold(text: str) -> str:
    """A loose matching key for one word or phrase ('' for nothing usable)."""
    s = unicodedata.normalize("NFC", (text or "")).lower()
    s = unicodedata.normalize("NFD", s) if re.search(r"[ऀ-ॿ]", s) else s
    s = re.sub(r"[^a-z0-9ऀ-ॿ]+", "", s)
    if not s:
        return ""
    s = s.translate(_DEVA_DROP).translate(_DEVA_SAME)
    for a, b in _LATIN_PAIRS:
        s = s.replace(a, b)
    s = s.replace("h", "")
    return re.sub(r"(.)\1+", r"\1", s)


def words(query: str) -> list[str]:
    """The query's words, as typed (punctuation and digits split them)."""
    q = unicodedata.normalize("NFC", (query or "")[:_MAX_QUERY])
    return [w for w in re.split(r"[^a-zA-Zऀ-ॿ]+", q) if w]


_STOP = {fold(w) for w in _STOP_WORDS.split()} - {""}


def _edits(a: str, b: str, cap: int) -> int:
    """Levenshtein distance, giving up (returns cap+1) once it must exceed cap."""
    if abs(len(a) - len(b)) > cap:
        return cap + 1
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i] + [0] * len(b)
        for j, cb in enumerate(b, 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb))
        if min(cur) > cap:
            return cap + 1
        prev = cur
    return prev[-1]


def _drop_brackets(name: str) -> str:
    return re.sub(r"\(.*?\)", " ", name or "")


# Bracket words that describe a grade, not a crop or a place ("Paddy(Common)",
# "Bengal Gram(Gram)(Whole)"). On their own they would turn "whole" or "green"
# into a crop name.
_GENERIC = set("""whole common raw dry green local other desi red white
black big small split dal seed seeds fresh new old hybrid fine medium bold faq
veg oil powder leaves leaf pods pod rural urban city""".split())


def _pieces(name: str) -> set[str]:
    """Every way one feed name can be typed: the whole name without its
    brackets, the bracket contents, and each slash-separated synonym."""
    whole = _drop_brackets(name).strip()
    out = set(re.findall(r"\((.*?)\)", name or ""))
    for part in list(out) + [whole]:
        out.update(part.split("/"))
    out = {p.strip() for p in out if p.strip()}
    out = {p for p in out if p.lower() not in _GENERIC and len(fold(p)) >= 3}
    if whole:
        out.add(whole)
    return out


# ── the vocabulary ───────────────────────────────────────────

@dataclass
class Vocab:
    """Every name a query word can be matched against, built once per index.

    crops:   folded key → {crop slug}
    states:  folded key → {state slug}
    dists:   folded key → {(state slug, district slug)}
    markets: folded key → {(state slug, district slug, market name)}
    weight:  crop slug → number of districts it is reported in (the tie-break
             between spellings of one crop: the one most mandis report wins)
    where:   {(crop slug, state slug, district slug)} and {(crop slug, state
             slug)} — so "pratapgarh lahsun" picks the Pratapgarh that
             actually trades garlic
    """
    crops: dict = field(default_factory=dict)
    states: dict = field(default_factory=dict)
    dists: dict = field(default_factory=dict)
    markets: dict = field(default_factory=dict)
    weight: dict = field(default_factory=dict)
    dist_weight: dict = field(default_factory=dict)
    where: set = field(default_factory=set)


def _add(table: dict, text: str, value) -> None:
    k = fold(text)
    if k and k not in _STOP:
        table.setdefault(k, set()).add(value)


def build_vocab(idx: dict, *, hindi_crop, hindi_state, hindi_district,
                is_crop=lambda c: True, markets=()) -> Vocab:
    """The vocabulary for one /bhav index.

    hindi_crop(commodity), hindi_state(state) and hindi_district(state,
    district) are bhav.py's own name functions, passed in so the Hindi a
    farmer types is the Hindi the pages print. `markets` is an iterable of
    (market, state, district) feed strings."""
    v = Vocab()
    hi_to_cs: dict[str, set] = {}
    for cs, commodity in (idx.get("crops") or {}).items():
        if not is_crop(commodity):
            continue
        n = sum(len(d) for d in (idx.get("dists", {}).get(cs) or {}).values())
        v.weight[cs] = n
        names = set((idx.get("raws") or {}).get(cs) or ()) | {commodity}
        for raw in names:
            for piece in _pieces(raw):
                _add(v.crops, piece, cs)
            hi = hindi_crop(raw)
            if hi and hi != raw:
                _add(v.crops, hi, cs)
                hi_to_cs.setdefault(hi, set()).add(cs)
        _add(v.crops, cs.replace("-", " "), cs)
    for hi, spellings in ROMAN_CROPS.items():
        for cs in hi_to_cs.get(hi, ()):
            for sp in spellings:
                _add(v.crops, sp, cs)

    state_slugs: dict[str, str] = {}
    for smap in (idx.get("states") or {}).values():
        state_slugs.update(smap)
    for ss, state in state_slugs.items():
        _add(v.states, state, ss)
        _add(v.states, hindi_state(state), ss)
    by_state_name = {fold(name): ss for ss, name in state_slugs.items()}
    for short, targets in STATE_SHORT.items():
        for t in targets:
            ss = by_state_name.get(fold(t))
            if ss:
                v.states.setdefault(fold(short) or short, set()).add(ss)

    for cs, smap in (idx.get("dists") or {}).items():
        if cs not in v.weight:
            continue
        for ss, dmap in smap.items():
            state = state_slugs.get(ss, "")
            for ds, district in dmap.items():
                v.dist_weight[(ss, ds)] = v.dist_weight.get((ss, ds), 0) + 1
                v.where.add((cs, ss, ds))
                v.where.add((cs, ss))
                for piece in _pieces(district):
                    _add(v.dists, piece, (ss, ds))
                _add(v.dists, hindi_district(state, district), (ss, ds))
    for alias, targets in PLACE_ALIASES.items():
        for t in targets:
            for place in v.dists.get(fold(t), ()):
                v.dists.setdefault(fold(alias), set()).add(place)

    for market, state, district in markets:
        ss, ds = _slug(state), _slug(district)
        if (ss, ds) not in v.dist_weight:
            continue
        name = _MARKET_NOISE.sub(" ", _drop_brackets(market or ""))
        k = fold(name)
        if len(k) >= 4 and k not in v.dists and k not in v.crops and k not in v.states:
            v.markets.setdefault(k, set()).add((ss, ds, market))
    return v


def _slug(text: str) -> str:
    """bhav._slugify's rule, repeated here so this module needs no import."""
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")


# ── the reading ──────────────────────────────────────────────

@dataclass
class Ask:
    """What a query asked for. Slugs are the /bhav URL parts.

    places holds every (state, district) the place word could mean, best
    first — "pratapgarh" is a district of both UP and Rajasthan, and the
    answer shows the first while offering the rest."""
    crop: str = ""
    state: str = ""
    district: str = ""
    market: str = ""
    places: list = field(default_factory=list)
    unknown: list = field(default_factory=list)

    @property
    def found(self) -> bool:
        return bool(self.crop or self.state or self.district)


def _fuzzy(word: str, table: dict) -> set:
    """The entry one or two typing slips away from `word`, if exactly one is."""
    if len(word) < 4:
        return set()
    cap = 1 if len(word) < 7 else 2
    best, hits = cap + 1, []
    for k, vals in table.items():
        if abs(len(k) - len(word)) > cap or k[0] != word[0]:
            continue
        d = _edits(word, k, cap)
        if d < best:
            best, hits = d, [vals]
        elif d == best:
            hits.append(vals)
    if best > cap:
        return set()
    merged = set().union(*hits)
    # Two different crops (or places) equally close is a guess, not a match.
    return merged if len(hits) == 1 or len({frozenset(h) for h in hits}) == 1 else set()


def parse(query: str, v: Vocab) -> Ask:
    ask = Ask()
    toks = [(w, fold(w)) for w in words(query)]
    toks = [(w, k) for w, k in toks if k and k not in _STOP]

    crop_hits: set = set()
    state_hits: set = set()
    dist_hits: set = set()
    market_hits: set = set()
    left: list[tuple[str, str]] = []

    i = 0
    while i < len(toks):
        for n in range(min(_MAX_NGRAM, len(toks) - i), 0, -1):
            key = fold("".join(w for w, _k in toks[i:i + n]))
            if not crop_hits and key in v.crops:
                crop_hits = set(v.crops[key])
            elif not state_hits and key in v.states:
                state_hits = set(v.states[key])
            elif not dist_hits and key in v.dists:
                dist_hits = set(v.dists[key])
            elif not market_hits and not dist_hits and key in v.markets:
                market_hits = set(v.markets[key])
            elif n == 1 and key in v.crops:
                pass                    # a second crop word: the first one stands
            else:
                if n == 1:
                    left.append(toks[i])
                continue
            i += n
            break
        else:
            i += 1

    # Second pass: words that matched nothing get one typing slip of slack.
    for w, k in left:
        if not crop_hits and (got := _fuzzy(k, v.crops)):
            crop_hits = got
        elif not dist_hits and not market_hits and (got := _fuzzy(k, v.dists)):
            dist_hits = got
        elif not state_hits and (got := _fuzzy(k, v.states)):
            state_hits = got
        else:
            ask.unknown.append(w)

    # A market names its district.
    if market_hits and not dist_hits:
        if state_hits:
            market_hits = {m for m in market_hits if m[0] in state_hits} or market_hits
        best = sorted(market_hits, key=lambda m: -v.dist_weight.get((m[0], m[1]), 0))[0]
        ask.market = best[2]
        dist_hits = {(m[0], m[1]) for m in market_hits if m[2] == best[2]}

    if dist_hits and state_hits:
        dist_hits = {p for p in dist_hits if p[0] in state_hits} or dist_hits

    # The crop spelling reported where asked, then the one most districts
    # report; the place that trades the crop, then the busiest one.
    def crop_rank(cs):
        here = (any((cs, *p) in v.where for p in dist_hits)
                or any((cs, ss) in v.where for ss in state_hits))
        return (not here, -v.weight.get(cs, 0), cs)

    if crop_hits:
        ask.crop = sorted(crop_hits, key=crop_rank)[0]

    if dist_hits:
        ask.places = sorted(dist_hits, key=lambda p: (
            bool(ask.crop) and (ask.crop, *p) not in v.where,
            -v.dist_weight.get(p, 0), p))
        ask.state, ask.district = ask.places[0]
    elif state_hits:
        ask.state = sorted(state_hits, key=lambda ss: (
            bool(ask.crop) and (ask.crop, ss) not in v.where, ss))[0]
    return ask
