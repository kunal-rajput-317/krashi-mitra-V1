"""Pages report prices. They do not tell a farmer when to sell or hold.

LEGAL_RULES §1: no buy/sell signals, "mandi prices are shown as information
only"; §3: never promise a saving or income. On 24 Dec 2026 five older guides
still did both. The UP wheat page had a month-by-month "✅ बेचें / ⏳ रुकें /
होल्ड" table and called holding 60% until September "the best strategy"; our own
Agmarknet history shows the top month was January or February, and that in
2025-26 waiting was worth ₹90, not the ₹200-400 it promised.
"""

import re
from html import unescape
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

# A month or a season joined to an order to sell, a hold/sell badge, or a
# promised rise for waiting.
MONTH = r"(?:जनवरी|फ़?रवरी|मार्च|अप्रैल|मई|जून|जुलाई|अगस्त|सितंबर|अक्टूबर|नवंबर|दिसंबर)"
CALLS = re.compile("|".join((
    MONTH + r"\s*(?:में|तक)\s*(?:ही\s*)?(?:बेचें|बेच दें|रखें और बेचें)",
    r"(?:तक|में)\s+रोककर\s+बेच(?:ने|ें)",
    r"🤔\s*होल्ड|⏳\s*रुकें|✅\s*बेचें",
    r"बेचने का (?:सबसे )?(?:सही|अच्छा|सर्वोत्तम) समय",
    r"₹[\d,–-]+(?:/क्विंटल)?\s*(?:अधिक|ज़्?यादा) भाव मिल सकता",
    r"अभी (?:न बेचें|बेच दें|होल्ड)",
)))
# "When is the right time to sell?" is a fair question for a page to answer
# with facts; these pages were read and do.
ALLOWED = {
    # Goats: says demand peaks around festivals and to sell by weight. No month,
    # no price, no promise of a rise.
    "bakri-palan-rajasthan.html",
}


def _visible(html: str) -> str:
    html = re.sub(r"(?s)<style.*?</style>", " ", html)
    html = re.sub(r"(?s)<script(?![^>]*ld\+json).*?</script>", " ", html)
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", html)))


@pytest.mark.parametrize("path", sorted((ROOT / "frontend/articles").glob("*.html")),
                         ids=lambda p: p.stem)
def test_no_article_says_when_to_sell(path):
    if path.name in ALLOWED:
        return
    text = _visible(path.read_text(encoding="utf-8"))
    hits = [text[max(0, m.start() - 40):m.end() + 30] for m in CALLS.finditer(text)]
    assert not hits, f"{path.name}: {hits[:3]}"


@pytest.mark.parametrize("text", [
    "सितंबर में बेचें", "जनवरी-फरवरी में बेचें — 50–80% अधिक कीमत",
    "मई–जून तक रोककर बेचने पर", "🤔 होल्ड",
    "UP में गेहूं बेचने का सबसे अच्छा समय कौन सा है?",
])
def test_the_pattern_catches_what_was_there(text):
    assert CALLS.search(text), text


@pytest.mark.parametrize("text", [
    "मई से जनवरी तक भाव चारों सीजन में बढ़ा", "ताज़ा आंवला मंडी में बेचें",
    "क्या गेहूं रोककर बेचने से ज़्यादा दाम मिलता है?", "4–5 दिन रुकें",
])
def test_the_pattern_leaves_facts_alone(text):
    assert not CALLS.search(text), text
