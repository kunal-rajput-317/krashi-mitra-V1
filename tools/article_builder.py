# ============================================================
# KrashiMitra — article builder
#
# An article page is ~1,780 lines, of which ~1,500 are the shared page shell,
# the inline CSS and three JSON-LD blocks. Hand-writing that per article does
# not scale and it drifts: hand-written FAQ schema had already gone out of sync
# with the visible FAQ on eleven pages, and four articles shipped without their
# _redirects rule, so their .html form stayed live as a duplicate URL.
#
# So the boilerplate is not authored any more — it is DERIVED. An author (human
# or AI) writes one content module: metadata, body HTML, FAQ list, card. This
# builder produces the page and wires it into the site:
#
#   python tools/article_builder.py tools/articles/my_article.py
#   python tools/article_builder.py --all        # re-emit every article
#   python tools/article_builder.py --check      # validate, write nothing
#
# What it does, so no step can be forgotten:
#   1. renders the page from the shell + CSS of SHELL_SOURCE (a real article, so
#      the template can never fall behind the live site design)
#   2. generates the FAQPage JSON-LD *from the visible FAQ markup* — one source,
#      so the two cannot disagree
#   3. inserts/updates the card in frontend/articles/index.html
#   4. rebuilds the article 301 block in frontend/_redirects from disk
#   5. validates the result and fails loudly rather than shipping a broken page
#
# sitemap.xml, llms.txt and /articles/meta already enumerate the articles
# directory at request time, so they need nothing here.
#
# See tools/ARTICLE-TEMPLATE.md for the authoring rules and the content schema.
# ============================================================

from __future__ import annotations

import argparse
import html as htmllib
import importlib.util
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

from article_advisory import (ADVISORY_MARK, advisory_html, find_doses,
                              needs_advisory, sweep as advisory_sweep)
from article_cards import sweep as card_date_sweep, sweep_news as news_date_sweep
from article_scheme_notice import (SCHEME_MARK, is_scheme_article, page_is_scheme,
                                   scheme_notice_html, sweep as scheme_sweep)
from article_journey import (restyle as journey_restyle,
                             sweep as journey_sweep,
                             unplaceable as journey_stuck)
import yojana_hub

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
# The site's link graph. Pure functions, no FastAPI and no DB import, so the
# builder can render the "आगे क्या करें" strip from the command line without
# booting the app — see the contract note at the top of that module.
from backend.services import ecosystem  # noqa: E402

FRONTEND = ROOT / "frontend"
ARTICLES = FRONTEND / "articles"
INDEX = ARTICLES / "index.html"
REDIRECTS = FRONTEND / "_redirects"
CONTENT_DIR = Path(__file__).resolve().parent / "articles"

SITE = "https://krashimitra.in"

# The page whose shell + CSS every generated article inherits. It is a real,
# live article on purpose: change the site design there and every article
# rebuilt afterwards picks it up. If you retire this file, point this at
# another article and run --all.
SHELL_SOURCE = ARTICLES / "tomato-leaf-curl.html"

REQUIRED_KEYS = (
    "slug date date_label read_time word_count section cat_label cat_query "
    "breadcrumb_leaf title description keywords og_title og_desc "
    "headline headline_en schema_desc schema_keywords h1 h1_en share_title "
    "hero_excerpt lede_h2 badges quick_facts body faqs bhav_links related card"
).split()

REQUIRED_CARD_KEYS = "emoji bg accent tag tag_bg tag_color title cats keywords".split()

# Where an article with no photograph of its own falls back to. Used for
# og:image only — it is deliberately NOT rendered on the page, because a
# generic site banner sitting where the subject should be is worse than no
# image at all.
FALLBACK_OG = f"{SITE}/images/og-banner.jpg"

# ── The दुकान promo, and which articles earn it ────────────────────────────
#
# frontend/dukan-promo.js renders "अपनी दुकान किसानों तक पहुंचाएं" wherever it
# finds a <div data-dukan-promo>. It is the site's only supply-side ask, and on
# /bhav it sits directly under the price because the question that follows a
# rate is "खाद-बीज कहां से लूं?". An article earns it on the same test, not on
# traffic: does the reader, having finished this page, now need to BUY
# something from a village shop?
#
# So it goes on pest, disease, fertiliser, seed, weed and crop-guide pages —
# where the article's own advice ends in a product — and stays off the rest.
# A सरकारी योजना reader wants a subsidy, not a dealer. A पशुपालन reader needs a
# vet or a feed supplier, which is not who this sells to. पेड़ व वानिकी runs on
# a ten-year cycle. मंडी और बिक्री is the selling side, the opposite trade.
# जैविक व प्राकृतिक खेती is left out on purpose: that article's whole argument
# is that you can make your inputs at home, and a खाद-बीज ad under it argues
# with the page it is printed on.
#
# Matched on the exact `section` string rather than keywords, and unlisted
# sections simply do not get it. That is the safe direction for an ad: a new
# article silently missing the promo costs a little reach, while a keyword rule
# quietly matching "पशुपालन ... रोग" would put a fertiliser pitch under an
# article about a sick goat.
DUKAN_PROMO_SECTIONS = frozenset({
    "फसल कीट", "फसल रोग", "फसल गाइड", "फसल प्रबंधन",
    "सब्जी कीट", "सब्जी रोग", "सब्ज़ी की खेती", "सब्ज़ी फसल",
    "फल रोग", "फल बाग़",
    "खाद व उर्वरक", "खाद और पोषण",
    "अनाज व दलहन", "दलहन फसल",
    "खरपतवार नियंत्रण", "कटाई के बाद प्रबंधन", "कृषि तकनीक",
})


def wants_dukan_promo(a: dict) -> bool:
    """Hindi-only, and only on a section whose reader ends up needing a shop.

    The language half is not a nicety: dukan-promo.js ships one hardcoded Hindi
    string set, and /dukanlisting behind its button is Hindi-only too (see
    routes/sitemap.py::CORE). Dropping that block onto the Kannada or Tamil
    articles would put an untranslated ad on a page whose whole point is that it
    is written in the reader's own language."""
    return a.get("lang", "hi") == "hi" and a.get("section", "") in DUKAN_PROMO_SECTIONS


# Everything on the page that has to agree about what language it is in.
#
# The builder used to hardcode Hindi in five separate places — <html lang>,
# hreflang, og:locale, schema inLanguage and the breadcrumb words. The two
# Kannada Karnataka articles predate the builder and set all five by hand,
# which is the only reason they were right; anything built here would have
# declared itself Hindi while showing Kannada, and a page whose declared
# language contradicts its text is not eligible for the query family it was
# written for. So the five are one table, keyed by ARTICLE["lang"].
#
# `fonts` is the Google Fonts family list: a Devanagari webfont does not carry
# Kannada glyphs, so a kn page without this falls back to whatever the phone
# happens to have.
LOCALES = {
    "hi": {
        "fonts": "family=Noto+Serif+Devanagari:wght@400;600;700",
        "home": "मुख्य", "articles": "लेख", "all_prices": "सभी फसलों के भाव →",
        "read": "मिनट पढ़ें", "share": "शेयर", "print": "प्रिंट",
        "copied": "लिंक कॉपी हो गया!", "ad": "विज्ञापन",
        "faq_h2": "अक्सर पूछे जाने वाले सवाल",
        "cta_h3": "KrashiMitra.in — आपका विश्वसनीय कृषि साथी",
        "cta_p": "मंडी भाव, सरकारी योजनाएं, बीज-खाद की जानकारी और फसल रोग उपचार — सब कुछ हिंदी में।",
        "cta_a": "KrashiMitra.in पर जाएं →",
        "related_h": "संबंधित लेख", "all_articles": "सभी लेख देखें →",
        "bhav_h2": "📊 आज का ताज़ा मंडी भाव",
        "wa_share": "📲 यह लेख WhatsApp पर भेजें",
    },
    "kn": {
        "fonts": "family=Tiro+Kannada&family=Noto+Serif+Kannada:wght@400;600;700",
        "home": "ಮುಖ್ಯ", "articles": "ಲೇಖನಗಳು", "all_prices": "ಎಲ್ಲಾ ಬೆಳೆಗಳ ದರ →",
        "read": "ನಿಮಿಷ ಓದು", "share": "ಹಂಚಿ", "print": "ಮುದ್ರಿಸಿ",
        "copied": "ಲಿಂಕ್ ನಕಲಾಗಿದೆ!", "ad": "ಜಾಹೀರಾತು",
        "faq_h2": "ಪದೇ ಪದೇ ಕೇಳುವ ಪ್ರಶ್ನೆಗಳು",
        "cta_h3": "KrashiMitra.in — ನಿಮ್ಮ ವಿಶ್ವಾಸಾರ್ಹ ಕೃಷಿ ಸಂಗಾತಿ",
        "cta_p": "ಮಾರುಕಟ್ಟೆ ದರ, ಸರ್ಕಾರಿ ಯೋಜನೆಗಳು, ಬಿತ್ತನೆ ಬೀಜ ಮತ್ತು ಗೊಬ್ಬರದ ಮಾಹಿತಿ, ಬೆಳೆ ರೋಗ ಚಿಕಿತ್ಸೆ — ಎಲ್ಲವೂ ಕನ್ನಡದಲ್ಲಿ.",
        "cta_a": "KrashiMitra.in ಗೆ ಹೋಗಿ →",
        "related_h": "ಸಂಬಂಧಿತ ಲೇಖನಗಳು", "all_articles": "ಎಲ್ಲಾ ಲೇಖನಗಳು →",
        "bhav_h2": "📊 ಇಂದಿನ ಮಾರುಕಟ್ಟೆ ದರ",
        "wa_share": "📲 ಈ ಲೇಖನವನ್ನು WhatsApp ನಲ್ಲಿ ಕಳುಹಿಸಿ",
    },
    "ta": {
        "fonts": "family=Noto+Serif+Tamil:wght@400;600;700",
        "home": "முகப்பு", "articles": "கட்டுரைகள்",
        "all_prices": "அனைத்துப் பயிர் விலைகள் →",
        "read": "நிமிடம் படிக்க", "share": "பகிர்", "print": "அச்சிடு",
        "copied": "இணைப்பு நகலெடுக்கப்பட்டது!", "ad": "விளம்பரம்",
        "faq_h2": "அடிக்கடி கேட்கப்படும் கேள்விகள்",
        "cta_h3": "KrashiMitra.in — உங்கள் நம்பகமான வேளாண் நண்பன்",
        "cta_p": "சந்தை விலை, அரசுத் திட்டங்கள், விதை-உரத் தகவல், பயிர் நோய்க்கான தீர்வு — அனைத்தும் தமிழில்.",
        "cta_a": "KrashiMitra.in-க்குச் செல்லுங்கள் →",
        "related_h": "தொடர்புடைய கட்டுரைகள்", "all_articles": "அனைத்துக் கட்டுரைகள் →",
        "bhav_h2": "📊 இன்றைய சந்தை விலை",
        "wa_share": "📲 இந்தக் கட்டுரையை WhatsApp-இல் அனுப்பு",
    },
    # October 2026: one state's own crops per language, three articles each.
    # `copied` lands inside a single-quoted JS alert(), so no apostrophes there.
    # The CTA line says "all in one place", not "all in <language>": most of
    # the site is still Hindi, and the kn/ta wording would be untrue here.
    "mr": {
        "fonts": "family=Noto+Serif+Devanagari:wght@400;600;700",
        "home": "मुख्यपृष्ठ", "articles": "लेख", "all_prices": "सर्व पिकांचे बाजारभाव →",
        "read": "मिनिटे वाचन", "share": "शेअर", "print": "प्रिंट",
        "copied": "लिंक कॉपी झाली!", "ad": "जाहिरात",
        "faq_h2": "वारंवार विचारले जाणारे प्रश्न",
        "cta_h3": "KrashiMitra.in — तुमचा विश्वासू शेती सोबती",
        "cta_p": "बाजारभाव, सरकारी योजना, बियाणे-खतांची माहिती आणि पीक रोगांवर उपाय — सर्व एकाच ठिकाणी.",
        "cta_a": "KrashiMitra.in वर जा →",
        "related_h": "संबंधित लेख", "all_articles": "सर्व लेख →",
        "bhav_h2": "📊 आजचे बाजारभाव",
        "wa_share": "📲 हा लेख WhatsApp वर पाठवा",
    },
    "bn": {
        "fonts": "family=Noto+Serif+Bengali:wght@400;600;700",
        "home": "হোম", "articles": "প্রবন্ধ", "all_prices": "সব ফসলের বাজারদর →",
        "read": "মিনিট পড়া", "share": "শেয়ার", "print": "প্রিন্ট",
        "copied": "লিঙ্ক কপি হয়েছে!", "ad": "বিজ্ঞাপন",
        "faq_h2": "প্রায়ই জিজ্ঞাসিত প্রশ্ন",
        "cta_h3": "KrashiMitra.in — আপনার বিশ্বস্ত কৃষি সাথী",
        "cta_p": "মান্ডির দর, সরকারি প্রকল্প, বীজ-সারের তথ্য আর ফসলের রোগের সমাধান — সব এক জায়গায়।",
        "cta_a": "KrashiMitra.in-এ যান →",
        "related_h": "সম্পর্কিত প্রবন্ধ", "all_articles": "সব প্রবন্ধ →",
        "bhav_h2": "📊 আজকের বাজারদর",
        "wa_share": "📲 এই প্রবন্ধটি WhatsApp-এ পাঠান",
    },
    "te": {
        "fonts": "family=Noto+Serif+Telugu:wght@400;600;700",
        "home": "హోమ్", "articles": "వ్యాసాలు", "all_prices": "అన్ని పంటల ధరలు →",
        "read": "నిమిషాల చదువు", "share": "షేర్", "print": "ప్రింట్",
        "copied": "లింక్ కాపీ అయింది!", "ad": "ప్రకటన",
        "faq_h2": "తరచుగా అడిగే ప్రశ్నలు",
        "cta_h3": "KrashiMitra.in — మీ నమ్మకమైన వ్యవసాయ నేస్తం",
        "cta_p": "మార్కెట్ ధరలు, ప్రభుత్వ పథకాలు, విత్తనాలు-ఎరువుల సమాచారం, పంట తెగుళ్లకు పరిష్కారం — అన్నీ ఒకే చోట.",
        "cta_a": "KrashiMitra.in కి వెళ్ళండి →",
        "related_h": "సంబంధిత వ్యాసాలు", "all_articles": "అన్ని వ్యాసాలు →",
        "bhav_h2": "📊 నేటి మార్కెట్ ధరలు",
        "wa_share": "📲 ఈ వ్యాసాన్ని WhatsApp లో పంపండి",
    },
    "gu": {
        "fonts": "family=Noto+Serif+Gujarati:wght@400;600;700",
        "home": "મુખ્ય", "articles": "લેખ", "all_prices": "બધા પાકના ભાવ →",
        "read": "મિનિટ વાંચન", "share": "શેર", "print": "પ્રિન્ટ",
        "copied": "લિંક કોપી થઈ ગઈ!", "ad": "જાહેરાત",
        "faq_h2": "વારંવાર પૂછાતા પ્રશ્નો",
        "cta_h3": "KrashiMitra.in — તમારો વિશ્વાસુ ખેતી સાથી",
        "cta_p": "બજાર ભાવ, સરકારી યોજનાઓ, બિયારણ-ખાતરની માહિતી અને પાકના રોગનો ઉપાય — બધું એક જ જગ્યાએ.",
        "cta_a": "KrashiMitra.in પર જાઓ →",
        "related_h": "સંબંધિત લેખ", "all_articles": "બધા લેખ →",
        "bhav_h2": "📊 આજના બજાર ભાવ",
        "wa_share": "📲 આ લેખ WhatsApp પર મોકલો",
    },
    "or": {
        "fonts": "family=Noto+Serif+Oriya:wght@400;600;700",
        "home": "ମୁଖ୍ୟ", "articles": "ପ୍ରବନ୍ଧ", "all_prices": "ସବୁ ଫସଲର ଦର →",
        "read": "ମିନିଟ୍ ପଢ଼ା", "share": "ସେୟାର", "print": "ପ୍ରିଣ୍ଟ",
        "copied": "ଲିଙ୍କ କପି ହୋଇଗଲା!", "ad": "ବିଜ୍ଞାପନ",
        "faq_h2": "ବାରମ୍ବାର ପଚରାଯାଉଥିବା ପ୍ରଶ୍ନ",
        "cta_h3": "KrashiMitra.in — ଆପଣଙ୍କ ବିଶ୍ୱସ୍ତ କୃଷି ସାଥୀ",
        "cta_p": "ମଣ୍ଡି ଦର, ସରକାରୀ ଯୋଜନା, ବିହନ-ସାର ତଥ୍ୟ ଓ ଫସଲ ରୋଗର ସମାଧାନ — ସବୁ ଗୋଟିଏ ଜାଗାରେ।",
        "cta_a": "KrashiMitra.in କୁ ଯାଆନ୍ତୁ →",
        "related_h": "ସମ୍ବନ୍ଧିତ ପ୍ରବନ୍ଧ", "all_articles": "ସବୁ ପ୍ରବନ୍ଧ →",
        "bhav_h2": "📊 ଆଜିର ବଜାର ଦର",
        "wa_share": "📲 ଏହି ପ୍ରବନ୍ଧ WhatsApp ରେ ପଠାନ୍ତୁ",
    },
    "ml": {
        "fonts": "family=Noto+Serif+Malayalam:wght@400;600;700",
        "home": "ഹോം", "articles": "ലേഖനങ്ങൾ", "all_prices": "എല്ലാ വിളകളുടെയും വില →",
        "read": "മിനിറ്റ് വായന", "share": "ഷെയർ", "print": "പ്രിന്റ്",
        "copied": "ലിങ്ക് പകർത്തി!", "ad": "പരസ്യം",
        "faq_h2": "പതിവായി ചോദിക്കുന്ന ചോദ്യങ്ങൾ",
        "cta_h3": "KrashiMitra.in — നിങ്ങളുടെ വിശ്വസ്ത കാർഷിക കൂട്ടുകാരൻ",
        "cta_p": "വിപണി വില, സർക്കാർ പദ്ധതികൾ, വിത്ത്-വള വിവരങ്ങൾ, വിളരോഗ പരിഹാരം — എല്ലാം ഒരിടത്ത്.",
        "cta_a": "KrashiMitra.in സന്ദർശിക്കൂ →",
        "related_h": "ബന്ധപ്പെട്ട ലേഖനങ്ങൾ", "all_articles": "എല്ലാ ലേഖനങ്ങളും →",
        "bhav_h2": "📊 ഇന്നത്തെ വിപണി വില",
        "wa_share": "📲 ഈ ലേഖനം WhatsApp-ൽ അയയ്ക്കൂ",
    },
    "pa": {
        "fonts": "family=Noto+Serif+Gurmukhi:wght@400;600;700",
        "home": "ਮੁੱਖ", "articles": "ਲੇਖ", "all_prices": "ਸਾਰੀਆਂ ਫ਼ਸਲਾਂ ਦੇ ਭਾਅ →",
        "read": "ਮਿੰਟ ਪੜ੍ਹਨ", "share": "ਸ਼ੇਅਰ", "print": "ਪ੍ਰਿੰਟ",
        "copied": "ਲਿੰਕ ਕਾਪੀ ਹੋ ਗਿਆ!", "ad": "ਇਸ਼ਤਿਹਾਰ",
        "faq_h2": "ਅਕਸਰ ਪੁੱਛੇ ਜਾਣ ਵਾਲੇ ਸਵਾਲ",
        "cta_h3": "KrashiMitra.in — ਤੁਹਾਡਾ ਭਰੋਸੇਮੰਦ ਖੇਤੀ ਸਾਥੀ",
        "cta_p": "ਮੰਡੀ ਭਾਅ, ਸਰਕਾਰੀ ਸਕੀਮਾਂ, ਬੀਜ-ਖਾਦ ਦੀ ਜਾਣਕਾਰੀ ਅਤੇ ਫ਼ਸਲੀ ਰੋਗਾਂ ਦਾ ਹੱਲ — ਸਭ ਇੱਕ ਥਾਂ।",
        "cta_a": "KrashiMitra.in ਉੱਤੇ ਜਾਓ →",
        "related_h": "ਸੰਬੰਧਿਤ ਲੇਖ", "all_articles": "ਸਾਰੇ ਲੇਖ →",
        "bhav_h2": "📊 ਅੱਜ ਦੇ ਮੰਡੀ ਭਾਅ",
        "wa_share": "📲 ਇਹ ਲੇਖ WhatsApp ਉੱਤੇ ਭੇਜੋ",
    },
}


# ── shared chunks, lifted from the live shell source ────────────────────────

def _chunk(text: str, start: str, end: str, keep_end: bool = True) -> str:
    try:
        i = text.index(start)
        j = text.index(end, i)
    except ValueError:  # pragma: no cover - only when SHELL_SOURCE changes shape
        raise SystemExit(
            f"article_builder: could not find {start!r}…{end!r} in "
            f"{SHELL_SOURCE.name}. The shell source changed shape — update the "
            f"markers in article_builder.py."
        )
    return text[i:j + (len(end) if keep_end else 0)]


def _load_shell() -> dict:
    if not SHELL_SOURCE.is_file():
        raise SystemExit(f"article_builder: SHELL_SOURCE missing: {SHELL_SOURCE}")
    t = SHELL_SOURCE.read_text(encoding="utf-8")
    return {
        "style": _chunk(t, "  <style>\n    :root {", "  </style>"),
        "header": _chunk(t, "<!-- ══ CANONICAL HEADER",
                         '<div class="topbar-spacer" id="topbar-spacer"></div>'),
        # NO "cta" chunk any more. It used to lift a hardcoded three-link block
        # (chat/shop/weather, pointing at the .html forms that 301) out of the
        # shell source and stamp it, identical, onto all 176 articles. It is
        # replaced by the "आगे क्या करें" strip, which is generated per article
        # from backend/services/ecosystem.py — so the marker it was cut on no
        # longer exists in the shell source, and looking for it would abort
        # every build.
        "tail": t[t.index("<!-- ══ CANONICAL FOOTER"):],
    }


# ── helpers ────────────────────────────────────────────────────────────────

def _plain(s: str) -> str:
    """Visible text of a fragment — what the JSON-LD twin must say."""
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def _j(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2)


def _canonical(slug: str) -> str:
    # sitemap.py serves every article at f.stem.lower(); the canonical must match
    # it exactly or the two disagree about which URL is the real one.
    return f"{SITE}/articles/{slug.lower()}"


# ── hero image ─────────────────────────────────────────────────────────────
#
# One optional key, `hero_image`, feeds all four places an article's picture has
# to appear: the <figure> on the page, og:image, the Article schema image, and
# the card on /articles/. They used to be independent, which is how 44 articles
# ended up declaring the generic site banner as their og:image while showing no
# picture at all and rendering an emoji on the index.
#
#   "hero_image": ("images/articles/foo.webp", "alt text", "caption"),
#
# The path is frontend-relative and must exist on disk: a missing static file is
# served as the 200-HTML fallback, not a 404, so a typo would fail silently.

def _hero(a: dict) -> tuple[str, str, str] | None:
    h = a.get("hero_image")
    if not h:
        return None
    if isinstance(h, str):
        h = (h, a.get("h1_en") or a.get("h1", ""), "")
    path, alt, caption = (list(h) + ["", ""])[:3]
    path = path.lstrip("/")
    if not (FRONTEND / path).is_file():
        raise SystemExit(f"article_builder: {a['slug']} hero_image not on disk: "
                         f"frontend/{path}")
    return path, alt, caption


def _card_cut(rel: str) -> str:
    """The 480px variant of a hero, when fetch_article_images.py made one.

    Mirrors routes/articles.py::_card_cut — the card in the markup and the card
    the runtime sync swaps in have to resolve to the same file, or every view
    would replace one with the other.
    """
    stem, dot, ext = rel.rpartition(".")
    if not stem:
        return rel
    # Test the candidate rather than the stem's spelling: "kisan-credit-card"
    # ends in "-card" and is not a card cut, and a stem-based guard silently
    # left that article (and mitti-jaanch-soil-health-card) on the 1200px file.
    cut = f"{stem}-card{dot}{ext}"
    return cut if cut != rel and (FRONTEND / cut).is_file() else rel


def _og_image(a: dict) -> str:
    """og:image — the hero if there is one, else the site banner."""
    hero = _hero(a)
    if hero:
        return f"{SITE}/{hero[0]}"
    return a.get("og_image") or FALLBACK_OG


def _og_dims(og_image: str) -> tuple[int, int]:
    """The og:image's real pixel size, read from disk.

    This used to be hard-coded 1200x630 while the heroes are actually 960x540
    or 1200x675, so every article told WhatsApp and Facebook the wrong shape.
    Those clients lay out the preview card from the declared size before the
    image arrives, and a mismatch shows up as a cropped or letterboxed card on
    the share path this site lives on. 1200x630 stays only as the fallback for
    an image that is not on disk (validate() fails that page anyway)."""
    try:
        from PIL import Image
        with Image.open(FRONTEND / og_image.replace(f"{SITE}/", "")) as im:
            return im.size
    except Exception:
        return 1200, 630


# ── page rendering ─────────────────────────────────────────────────────────

def render(a: dict) -> str:
    missing = [k for k in REQUIRED_KEYS if k not in a]
    if missing:
        raise SystemExit(f"article_builder: {a.get('slug', '?')} is missing "
                         f"required key(s): {', '.join(missing)}")
    missing = [k for k in REQUIRED_CARD_KEYS if k not in a["card"]]
    if missing:
        raise SystemExit(f"article_builder: {a['slug']} card is missing "
                         f"key(s): {', '.join(missing)}")
    if a["slug"] != a["slug"].lower():
        raise SystemExit(f"article_builder: slug must be lowercase: {a['slug']}")

    lang = a.get("lang", "hi")
    if lang not in LOCALES:
        raise SystemExit(f"article_builder: {a['slug']} has lang={lang!r}, which "
                         f"has no entry in LOCALES (have: {', '.join(LOCALES)}). "
                         f"Add one rather than letting the page declare Hindi.")
    loc = LOCALES[lang]

    shell = _load_shell()
    url = _canonical(a["slug"])
    faqs = a["faqs"]
    hero = _hero(a)
    og_image = _og_image(a)

    if hero:
        path, alt, caption = hero
        figure = (
            '\n  <!-- FEATURED IMAGE -->\n'
            '  <figure class="featured-image">\n'
            f'    <img src="../{path}" alt="{alt}" width="1200" height="675" '
            'loading="eager" fetchpriority="high" decoding="async" />\n'
            + (f'    <figcaption>{caption}</figcaption>\n' if caption else '')
            + '  </figure>\n'
        )
    else:
        figure = ""

    # The visible markup and the schema come from the same list, in the same
    # pass. There is no way to change one without the other.
    faq_markup = "\n".join(
        f'    <div class="faq-item">\n'
        f'      <div class="faq-q"><span class="num">{i}</span>{q}</div>\n'
        f'      <div class="faq-a">{ans}</div>\n'
        f'    </div>'
        for i, (q, ans) in enumerate(faqs, 1))

    faq_schema = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": _plain(q),
                        "acceptedAnswer": {"@type": "Answer", "text": _plain(ans)}}
                       for q, ans in faqs],
    }

    article_schema = {
        "@context": "https://schema.org", "@type": "Article",
        "headline": a["headline"], "alternativeHeadline": a["headline_en"],
        "description": a["schema_desc"], "image": og_image, "url": url,
        "inLanguage": lang,
        "datePublished": a["date"], "dateModified": a.get("date_modified", a["date"]),
        "author": {"@type": "Person", "@id": f"{SITE}/about#kunal-rajput",
                   "name": "Kunal Rajput", "url": f"{SITE}/about"},
        "publisher": {"@type": "Organization", "name": "KrashiMitra", "url": SITE,
                      "logo": {"@type": "ImageObject",
                               "url": f"{SITE}/assets/krashimitra_logo.png"}},
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "keywords": a["schema_keywords"], "articleSection": a["section"],
        "wordCount": a["word_count"],
    }

    breadcrumb_schema = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": loc["home"], "item": SITE},
            {"@type": "ListItem", "position": 2, "name": loc["articles"],
             "item": f"{SITE}/articles/"},
            {"@type": "ListItem", "position": 3, "name": a["cat_label"],
             "item": f"{SITE}/articles/?cat={a['cat_query']}"},
            {"@type": "ListItem", "position": 4, "name": a["breadcrumb_leaf"]},
        ],
    }

    badges = "\n      ".join(f'<span class="badge {c}">{t}</span>'
                             for c, t in a["badges"])

    facts = "\n    ".join(
        f'<div class="fact-card{(" " + c) if c else ""}">\n'
        f'      <div class="f-icon">{icon}</div>\n'
        f'      <div class="f-val">{val}</div>\n'
        f'      <div class="f-label">{label}</div>\n'
        f'    </div>'
        for c, icon, val, label in a["quick_facts"])

    chips = "".join(
        f'<a href="{SITE}/bhav/{s}" style="display:inline-block;background:#fff;'
        f'border:1px solid #cfe3cf;border-radius:16px;padding:4px 12px;'
        f'margin:3px 6px 3px 0;text-decoration:none;color:#1b7a3d">{label}</a>'
        for s, label in a["bhav_links"])
    chips += (f'<a href="{SITE}/bhav/" style="display:inline-block;background:#1b7a3d;'
              f'border-radius:16px;padding:4px 12px;margin:3px 6px 3px 0;'
              f'text-decoration:none;color:#fff">{loc["all_prices"]}</a>')

    wa = quote(f"{a['share_title']} | KrashiMitra\n{url}", safe="")

    related = "\n".join(
        f'      <a class="article-card" href="{href}" style="--rc-accent:{accent}">\n'
        f'        <div class="card-thumb">{thumb}</div>\n'
        f'        <div class="card-body">\n'
        f'          <div class="card-tag">{tag}</div>\n'
        f'          <div class="card-title">{title}</div>\n'
        f'        </div>\n'
        f'        <span class="card-arrow">›</span>\n'
        f'      </a>\n'
        for href, accent, thumb, tag, title in a["related"])

    # The दुकान promo: a placeholder and the script that fills it, or neither.
    # It sits between the body and the ad slot — the reader has just been told
    # which spray or which fertiliser he needs, which is the moment "कहां से
    # लूं?" occurs to him, and the same moment the /bhav placement is chosen
    # for. dukan-promo.js self-guards and no-ops when it finds no placeholder,
    # but the <script> is emitted only alongside one anyway: an article that
    # does not carry the block should not pay for the request either.
    if wants_dukan_promo(a):
        dukan_promo = ('\n  <!-- दुकान promo — markup + styles from '
                       '../dukan-promo.js -->\n  <div data-dukan-promo></div>\n')
        dukan_promo_js = '<script src="../dukan-promo.js" defer></script>\n'
    else:
        dukan_promo = ""
        dukan_promo_js = ""

    # The strip's links are server-authored and crawlable as rendered; this only
    # deepens the ones carrying data-km-place once the reader's own district is
    # known from an earlier page. See frontend/km-journey.js.
    journey_js = '<script src="../km-journey.js" defer></script>\n'

    # The spray/dose advisory. Decided from what the AUTHOR wrote — body, quick
    # facts and FAQ answers all carry doses — never from the rendered page,
    # which also contains other articles' titles. It sits directly under the
    # body, immediately after the sentence that named the chemical, and above
    # the दुकान promo: the reader must be told to check the label before he is
    # told where to buy. validate() fails the build if this is ever missing.
    # Every authored field, not a hand-picked few: the first version read body
    # + quick facts + FAQs and missed a "200 लीटर / एकड़" sitting in `badges`,
    # which then failed the build it was supposed to satisfy. `related` is the
    # one exclusion — those are other articles' titles, not this page's claims,
    # and validate() cuts the same block before re-testing.
    def _flat(v):
        if isinstance(v, str):
            return [v]
        if isinstance(v, (list, tuple)):
            return [s for x in v for s in _flat(x)]
        return []

    authored = " ".join(s for k, v in a.items() if k != "related"
                        for s in _flat(v))
    advisory = (advisory_html(lang)
                if a.get("advisory") or needs_advisory(authored) else "")

    # A scheme (सरकारी योजना) page says it is a PRIVATE website, at the top of
    # the article, before any scheme detail — LEGAL_RULES §1/§3. Decided by
    # the article's section; see tools/article_scheme_notice.py.
    private_notice = scheme_notice_html(lang) if is_scheme_article(a) else ""

    # ── the "आगे क्या करें" strip — backend/services/ecosystem.py ──────────
    #
    # It REPLACES the old three-link CTA lifted from the shell source, which
    # was the same chat/shop/weather block on all 176 articles regardless of
    # subject, and pointed at the .html forms that 301. This one is built from
    # what the article is about and lands in four different sections.
    #
    # `have` is what the page already links to well, and both entries are
    # earned: the related-articles grid sits directly above this block, and the
    # price chips directly below it. Offering either again would spend a slot
    # restating a link the reader can already see, when the whole point is the
    # sections he currently has no route to at all — /pashupalan, /rental,
    # /sawal, /naksha.
    #
    # The crop is the author's FIRST price chip. article_builder requires every
    # bhav_links slug to resolve, so it is a verified /bhav address rather than
    # a guess, and the first one is the article's own subject.
    _chips = a.get("bhav_links") or []
    _crop = _chips[0][0] if _chips else ""
    _have = {"articles"} | ({"bhav"} if _chips else set())
    journey = ecosystem.journey_html(ecosystem.parse(
        url,
        section="articles",
        crop=_crop,
        crop_hi=ecosystem.family_hi(ecosystem.family(_crop)),
        topics=ecosystem.topics(a.get("section", ""), a.get("cat_label", ""),
                                a["card"].get("tag", ""), a.get("h1", "")),
        lang=lang,
        have=_have,
    ))

    og_w, og_h = _og_dims(og_image)

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />

  <!-- SEO -->
  <title>{a['title']}</title>
  <link rel="icon" type="image/png" href="{SITE}/assets/krashimitra_logo.png">
  <meta name="description" content="{a['description']}" />
  <meta name="keywords" content="{a['keywords']}" />
  <meta name="author" content="Kunal Rajput — KrashiMitra" />
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1" />
  <link rel="canonical" href="{url}" />
  <link rel="alternate" hreflang="{lang}" href="{url}" />
  <link rel="alternate" hreflang="x-default" href="{url}" />
  <meta name="theme-color" content="#1a4d2e" />

  <!-- Open Graph -->
  <meta property="og:title" content="{a['og_title']}" />
  <meta property="og:description" content="{a['og_desc']}" />
  <meta property="og:type" content="article" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{og_image}" />
  <meta property="og:image:width" content="{og_w}" />
  <meta property="og:image:height" content="{og_h}" />
  <meta property="og:image:alt" content="{a['og_title']}" />
  <meta property="og:locale" content="{lang}_IN" />
  <meta property="og:site_name" content="KrashiMitra" />
  <meta property="article:published_time" content="{a['date']}" />
  <meta property="article:modified_time" content="{a.get('date_modified', a['date'])}" />
  <meta property="article:section" content="{htmllib.escape(a['section'])}" />

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{a['og_title']}" />
  <meta name="twitter:description" content="{a['og_desc']}" />
  <meta name="twitter:image" content="{og_image}" />
  <meta name="twitter:image:alt" content="{a['og_title']}" />

  <!-- Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?{loc['fonts']}&family=Poppins:wght@400;500;600;700&family=DM+Sans:wght@400;500;700&display=swap">

  <!-- Universal page shell (header / drawer / blue bar / footer) -->
  <link rel="stylesheet" href="../km-shell.css">

  <!-- Google Analytics -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-493H1PDP64"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-493H1PDP64');</script>

  <!-- Structured Data: Article -->
  <script type="application/ld+json">
{_j(article_schema)}
  </script>

  <!-- Structured Data: BreadcrumbList -->
  <script type="application/ld+json">
{_j(breadcrumb_schema)}
  </script>

{shell['style']}

  <!-- Structured Data: FAQPage — generated from the visible .faq-item markup below -->
  <script type="application/ld+json">
{_j(faq_schema)}
  </script>
</head>
<body>

{shell['header']}

<!-- Breadcrumb -->
<div class="breadcrumb">
  <a href="{SITE}">🏠 {loc['home']}</a>
  <span class="sep">›</span>
  <a href="{SITE}/articles/">📰 {loc['articles']}</a>
  <span class="sep">›</span>
  <a href="{SITE}/articles/?cat={a['cat_query']}">{a['cat_label']}</a>
  <span class="sep">›</span>
  <span class="current">{a['breadcrumb_leaf']}</span>
</div>

<!-- ════════════════════════════════════════
     HERO
════════════════════════════════════════ -->
<div class="hero">
  <div class="hero-inner">
    <div class="hero-badges">
      {badges}
    </div>

    <h1>
      {a['h1']}
      <span class="en-title">{a['h1_en']}</span>
    </h1>

    <p class="hero-excerpt">
      {a['hero_excerpt']}
    </p>

    <div class="hero-meta">
      <span>✍️ <a href="/about" style="color:inherit;">Kunal Rajput</a> — KrashiMitra</span>
      <span class="read-time">⏱️ {a['read_time']} {loc['read']}</span>
      <span>📅 {a['date_label']}</span>
      <div class="hero-share">
        <button class="share-btn" onclick="if(navigator.share){{navigator.share({{title:'{a['share_title']}',url:window.location.href}})}}else{{navigator.clipboard.writeText(window.location.href);alert('{loc["copied"]}')}}">
          📤 {loc['share']}
        </button>
        <button class="share-btn" onclick="window.print()">🖨️ {loc['print']}</button>
      </div>
    </div>
  </div>
</div>

<!-- ════════════════════════════════════════
     ARTICLE CONTENT
════════════════════════════════════════ -->
<div class="article-wrapper">
{figure}
  <div class="section-heading"></div>
  <h2>{a['lede_h2']}</h2>

  <!-- QUICK FACTS -->
  <div class="quick-facts">
    {facts}
  </div>

{private_notice}
{a['body']}
{advisory}{dukan_promo}
  <!-- ── AD SLOT : before FAQ ── -->
  <div class="ad-slot responsive" aria-label="{loc['ad']}">
    <div class="ad-slot-label">{loc['ad']}</div>
    <div class="ad-slot-inner">
      <div class="km-ad-slot" data-slot="7350859053" data-format="auto"></div>
    </div>
  </div>

  <!-- FAQ -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">❓</span>
      <h2>{loc['faq_h2']}</h2>
    </div>
{faq_markup}
  </section>

  <!-- CTA -->
  <div class="cta-block">
    <div class="cta-icon">🌾</div>
    <h3>{loc['cta_h3']}</h3>
    <p>{loc['cta_p']}</p>
    <a href="{SITE}">{loc['cta_a']}</a>
  </div>

  <!-- ════════════════════════════════════════
       RELEVANT ARTICLES
  ════════════════════════════════════════ -->
  <div class="relevant-articles">
    <div class="section-title">
      <span class="title-icon">📰</span>
      {loc['related_h']}
      <a href="{SITE}/articles/">{loc['all_articles']}</a>
    </div>

    <div class="articles-grid">

{related}
    </div>
  </div>

</div><!-- /article-wrapper -->

<!-- आगे क्या करें — backend/services/ecosystem.py -->
<div style="max-width:860px;margin:0 auto 32px;padding:0 16px">{journey}</div>

<!-- bhav-links: live mandi-price pages + share -->
<section class="bhav-links" style="max-width:860px;margin:28px auto;padding:18px 20px;background:#f0f7f0;border:1px solid #cfe3cf;border-radius:12px;font-family:inherit">
  <h2 style="font-size:1.05rem;margin:0 0 10px;color:#1b5a2d">{loc['bhav_h2']}</h2>
  <p style="margin:0 0 12px;line-height:2">{chips}</p>
  <a href="https://wa.me/?text={wa}" style="display:inline-block;background:#25d366;color:#fff;font-weight:700;padding:9px 16px;border-radius:22px;text-decoration:none">{loc['wa_share']}</a>
</section>
{dukan_promo_js}{journey_js}{shell['tail']}"""


# ── site wiring ────────────────────────────────────────────────────────────

def sync_index_card(a: dict) -> str:
    """Insert or refresh this article's card in frontend/articles/index.html.

    Newest first, so a new card goes to the top of #articles-list. Re-running
    the builder replaces the existing card rather than adding a second one.
    """
    c, slug = a["card"], a["slug"]
    hero = _hero(a)
    # The card's date is the same value the page's JSON-LD reports as
    # dateModified, so a card can never contradict the page Google indexed.
    # The baked label is only the offline fallback: articles/index.html
    # recomputes "आज / कल / N दिन पहले" at view time, because a baked "आज"
    # is wrong by the next morning.
    card_date = a.get("date_modified", a["date"])
    # The emoji stays in the markup either way — it is the layered fallback the
    # band reveals if the image 404s, not an alternative to having one.
    if hero:
        media = (
            f'      <div class="article-media" style="background:{c["bg"]}">\n'
            f'        <img src="../{_card_cut(hero[0])}" alt="{hero[1] or c["title"]}" '
            f'loading="lazy" decoding="async" onerror="this.closest'
            f"('.article-media').classList.add('noimg');this.remove()\">\n"
            f'        <span class="article-media-emoji">{c["emoji"]}</span>\n'
            f'      </div>\n'
        )
    else:
        media = (
            f'      <div class="article-media noimg" style="background:{c["bg"]}">\n'
            f'        <span class="article-media-emoji">{c["emoji"]}</span>\n'
            f'      </div>\n'
        )
    card = (
        f'    <!-- {c["title"]} -->\n'
        f'    <a class="article-card" href="{slug}" data-cat="{c["cats"]}" '
        f'data-lang="{a.get("lang", "hi")}" data-title="{c["keywords"]}" '
        f'style="--accent:{c["accent"]}">\n'
        f'{media}'
        f'      <div class="article-body">\n'
        f'        <span class="article-tag" style="background:{c["tag_bg"]};'
        f'color:{c["tag_color"]}">{c["tag"]}</span>\n'
        f'        <div class="article-title">{c["title"]}</div>\n'
        f'        <div class="article-footer">\n'
        f'          <div class="article-meta">⏱️ {a["read_time"]} मिनट '
        f'<span class="meta-dot" style="display:inline-block;width:3px;height:3px;'
        f'border-radius:50%;background:currentColor;margin:0 2px;"></span> '
        f'<time class="article-date" datetime="{card_date}">{a["date_label"]}</time>'
        f'</div>\n'
        f'          <div class="article-views"></div>\n'
        f'        </div>\n'
        f'      </div>\n'
        f'    </a>\n'
    )

    doc = INDEX.read_text(encoding="utf-8")
    # Match the canonical extensionless href and the legacy "<slug>.html" one,
    # so a card written before the switch is replaced rather than duplicated.
    existing = re.search(
        rf'[ \t]*<!--[^\n]*-->\n[ \t]*<a class="article-card" '
        rf'href="{re.escape(slug)}(?:\.html)?".*?</a>\n',
        doc, re.S)
    if existing:
        doc = doc[:existing.start()] + card + doc[existing.end():]
        action = "updated"
    else:
        anchor = '<div class="articles-list" id="articles-list">\n'
        i = doc.index(anchor) + len(anchor)
        doc = doc[:i] + "\n" + card + doc[i:]
        action = "inserted"
    doc = _sync_index_count(doc)
    INDEX.write_text(doc, encoding="utf-8")
    return action


def _sync_index_count(doc: str) -> str:
    """Keep the "N+ विशेषज्ञ कृषि लेख" claim in the index metadata truthful.

    It was hand-written, so it still said 31+ at 59 articles. Rounding down to
    the nearest 5 keeps the claim true for the next few articles instead of
    going stale the moment one is added.
    """
    n = sum(1 for f in ARTICLES.glob("*.html") if f.name not in {"index.html"})
    claim = f"{n // 5 * 5}+"
    return re.sub(r"\d+\+(?= विशेषज्ञ कृषि लेख)", claim, doc)


def sync_redirects() -> list[str]:
    """Rebuild the article 301 block in _redirects from the files on disk.

    Netlify reads _redirects as a static file, so unlike sitemap.xml this cannot
    be generated per request — but it uses sitemap.py's slug rule (stem.lower()),
    so the two cannot disagree. No wildcards: Netlify placeholders match whole
    path segments only, so /articles/:slug.html emits a literal ":slug".
    """
    head = "# Canonical article URLs: 301 old .html forms to extensionless"
    lines = REDIRECTS.read_text(encoding="utf-8").split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith(head))
    end = next(i for i in range(start, len(lines)) if lines[i].strip() == "")

    block = [lines[start], lines[start + 1],
             "/articles/index.html   /articles/   301!"]
    # plain-string sort: WindowsPath compares case-folded, which would reshuffle
    # the whole block against the committed ASCII order.
    for f in sorted(ARTICLES.glob("*.html"), key=lambda p: p.name):
        if f.name == "index.html":
            continue
        block.append(f"/articles/{f.name}   /articles/{f.stem.lower()}   301!")

    before = {l for l in lines[start:end] if l.startswith("/articles/")}
    after = {l for l in block if l.startswith("/articles/")}
    if before != after:
        REDIRECTS.write_text("\n".join(lines[:start] + block + lines[end:]),
                             encoding="utf-8")
    return sorted(after - before)


# ── validation ─────────────────────────────────────────────────────────────

def _visible(doc: str) -> str:
    t = re.sub(r"<script\b.*?</script>", " ", doc, flags=re.S | re.I)
    t = re.sub(r"<style\b.*?</style>", " ", t, flags=re.S | re.I)
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", t)))


def validate(path: Path) -> list[str]:
    """Every rule this site has learned the hard way, asserted on one page."""
    doc = path.read_text(encoding="utf-8")
    vis = _visible(doc)
    bad: list[str] = []

    def check(cond, msg):
        if not cond:
            bad.append(msg)

    check(doc.count("<h1>") == 1, f"expected 1 <h1>, got {doc.count('<h1>')}")
    check(path.stem == path.stem.lower(), "filename not lowercase — sitemap slug would differ")

    want = _canonical(path.stem)
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', doc)
    check(canon and canon.group(1) == want, "canonical != sitemap slug URL")
    ogu = re.search(r'<meta property="og:url" content="([^"]+)"', doc)
    check(ogu and ogu.group(1) == want, "og:url != canonical")
    mid = re.search(r'"@id": "(https://krashimitra\.in/articles/[^"]+)"', doc)
    check(mid and mid.group(1) == want, "mainEntityOfPage @id != canonical")

    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', doc, re.S)
    check(len(blocks) == 3, f"expected 3 JSON-LD blocks, got {len(blocks)}")
    parsed = []
    for i, b in enumerate(blocks):
        try:
            parsed.append(json.loads(b))
        except Exception as e:
            bad.append(f"JSON-LD block {i} invalid: {e}")

    # FAQ schema must mirror the visible markup — Google suppresses rich results
    # for mismatched FAQPage markup and can issue a manual action.
    faq = next((p for p in parsed if p.get("@type") == "FAQPage"), None)
    check(faq is not None, "no FAQPage schema")
    if faq:
        norm = lambda s: re.sub(r"\s+", " ", htmllib.unescape(
            re.sub(r"<[^>]+>", "", s))).strip()
        vq = [norm(m) for m in re.findall(
            r'<div class="faq-q"><span class="num">\d+</span>(.*?)</div>', doc, re.S)]
        va = [norm(m) for m in re.findall(r'<div class="faq-a">(.*?)</div>', doc, re.S)]
        check(vq == [e["name"] for e in faq["mainEntity"]],
              "FAQ questions differ between schema and visible markup")
        check(va == [e["acceptedAnswer"]["text"] for e in faq["mainEntity"]],
              "FAQ answers differ between schema and visible markup")
        squash = lambda s: re.sub(r"\s+", "", s)
        vis_sq = squash(vis)
        for e in faq["mainEntity"]:
            check(squash(e["acceptedAnswer"]["text"]) in vis_sq,
                  f"schema answer not visible on page: {e['name'][:40]}")
        check(len(faq["mainEntity"]) >= 5,
              f"only {len(faq['mainEntity'])} FAQs (want 6-8)")

    # A missing static file is served as the 200-HTML fallback, never a 404 —
    # broken asset paths fail silently in production, so assert on disk.
    og = re.search(r'<meta property="og:image" content="([^"]+)"', doc)
    if og:
        rel = og.group(1).replace(f"{SITE}/", "")
        check((FRONTEND / rel).is_file(), f"og:image not on disk: {rel}")
        # The generic banner as og:image means no picture was ever sourced. It
        # went unnoticed on 44 articles at once, so it fails the build now.
        check(og.group(1) != FALLBACK_OG,
              "og:image is the generic site banner — set hero_image")
        if (FRONTEND / rel).is_file():
            w = re.search(r'<meta property="og:image:width" content="(\d+)"', doc)
            h = re.search(r'<meta property="og:image:height" content="(\d+)"', doc)
            real = _og_dims(og.group(1))
            check(w and h and (int(w.group(1)), int(h.group(1))) == real,
                  f"og:image:width/height do not match the file ({real[0]}x{real[1]})")
    check('class="featured-image"' in doc, "no hero <figure> on the page")
    for m in re.findall(r'(?:src|href)="\.\./([^"?#]+)"', doc):
        check((FRONTEND / m).is_file(), f"missing relative asset ../{m}")
    for m in set(re.findall(
            r'href="(?:https://krashimitra\.in)?/articles/([a-z0-9_\-]+)"', doc)):
        check(any(p.stem.lower() == m for p in ARTICLES.glob("*.html")),
              f"internal link has no file: /articles/{m}")

    # An unclosed div inside the desktop-only .top-utility-bar swallows the whole
    # page on mobile while desktop still looks fine.
    for t in ("section", "table", "div"):
        o, c = len(re.findall(rf"<{t}[\s>]", doc)), len(re.findall(rf"</{t}>", doc))
        check(o == c, f"<{t}> unbalanced: {o} open vs {c} close")

    for needle in ("km-shell.css", "drawer-menu.js", "bottomnav.js",
                   "header-scroll.js", "km-ad-slot", 'class="header-wrapper"',
                   "km-footer"):
        check(needle in doc, f"missing shell piece: {needle}")

    t = re.search(r"<title>(.*?)</title>", doc, re.S)
    d = re.search(r'<meta name="description" content="([^"]+)"', doc)
    # Google truncates titles ~60 chars and descriptions ~160 — longer copy
    # shows chopped in the SERP and kills CTR.
    check(t and 30 < len(t.group(1)) <= 68, "title length outside 30-68")
    check(d and 70 < len(d.group(1)) <= 162, "description length outside 70-162")

    check(len(vis.split()) >= 1200, f"only {len(vis.split())} words (want 2000+)")
    check("{{" not in doc, "unrendered template placeholder")

    # A page that names a pesticide or prints a dose must carry the advisory.
    # These articles were generated, not written by an agronomist, so the page
    # may not say where the number came from — but it must say the label is the
    # authority. Tested on the article's own prose: the related-articles strip
    # is other pages' titles, and the advisory's own copy would otherwise be
    # able to satisfy the rule it is being checked against.
    own = re.split(r'<div class="relevant-articles">', doc)[0]
    own = re.sub(r'<div class="km-advisory".*?</div>', " ", own, flags=re.S)
    if needs_advisory(_visible(own)):
        check(ADVISORY_MARK in doc,
              "names a chemical or a dose but carries no spray/dose advisory")
    # We never author a pesticide, fertiliser or veterinary dose (LEGAL_RULES
    # §2) — not even with the advisory under it. The page names the product and
    # the timing; the amount lives on the label, the Soil Health Card or with
    # the KVK / vet. A seed rate is not a dose, but say it without a per-unit
    # number ("एक एकड़ में 40 किलो बीज") so the detector can stay strict.
    doses = find_doses(_visible(own))
    check(not doses, f"prints a dose ({doses[0] if doses else ''}) — LEGAL_RULES §2: "
                     "send the farmer to the label / Soil Health Card / KVK instead")
    # A scheme page must say we are a private website (LEGAL_RULES §1/§3).
    if page_is_scheme(doc):
        check(SCHEME_MARK in doc, "scheme page without the private-website notice")
    return bad


# ── CLI ────────────────────────────────────────────────────────────────────

def _load_content(path: Path) -> dict:
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if not hasattr(mod, "ARTICLE"):
        raise SystemExit(f"article_builder: {path.name} defines no ARTICLE dict")
    return mod.ARTICLE


def build_one(content_path: Path, write: bool = True) -> tuple[Path, list[str]]:
    a = _load_content(content_path)
    out = ARTICLES / f"{a['slug']}.html"
    html_text = render(a)
    if write:
        out.write_text(html_text, encoding="utf-8")
        card = sync_index_card(a)
        added = sync_redirects()
        print(f"  page      {out.relative_to(ROOT)}  "
              f"({len(html_text.splitlines())} lines)")
        print(f"  index     card {card}")
        # A scheme guide is listed on /sarkari_yojana — tools/yojana_hub.py.
        if is_scheme_article(a) and yojana_hub.sync():
            print(f"  hub       {yojana_hub.HUB.relative_to(ROOT)} updated")
        for l in added:
            print(f"  redirect  + {l}")
    return out, validate(out) if out.is_file() else ["not built"]


def main() -> int:
    p = argparse.ArgumentParser(description="Build a KrashiMitra article from a content module.")
    p.add_argument("content", nargs="*", type=Path,
                   help="tools/articles/<name>.py (omit with --all)")
    p.add_argument("--all", action="store_true",
                   help="rebuild every content module in tools/articles/")
    p.add_argument("--check", action="store_true",
                   help="validate the built pages, write nothing")
    args = p.parse_args()

    if args.all:
        targets = sorted(f for f in CONTENT_DIR.glob("*.py")
                         if not f.name.startswith("_"))
    else:
        targets = args.content
    if not targets:
        p.error("give a content module, or --all")

    failed = False
    for t in targets:
        if not t.is_file():
            print(f"✗ {t}: no such file")
            failed = True
            continue
        print(f"{t.name}")
        _, problems = build_one(t, write=not args.check)
        if problems:
            failed = True
            print(f"  ✗ {len(problems)} problem(s):")
            for x in problems:
                print(f"      - {x}")
        else:
            print("  ✓ all checks passed")

    # 36 article pages predate this builder and have no content module, so
    # render() can never reach them — and they carry MORE chemistry than the
    # generated ones. --all sweeps them too, rather than leaving a "remember to
    # also run the other tool" step that will be forgotten exactly once.
    if args.all:
        # Legacy scheme pages (no content module) get the private-website notice.
        noticed = scheme_sweep(ARTICLES, write=not args.check)
        if noticed:
            verb = "missing private-website notice on" if args.check else "notice added to"
            print()
            print(f"legacy scheme pages — {verb} {len(noticed)}: {', '.join(noticed)}")
            failed = failed or args.check
        hit = advisory_sweep(ARTICLES, write=not args.check)
        if hit:
            verb = "missing advisory on" if args.check else "advisory added to"
            print(f"\nlegacy pages — {verb} {len(hit)}:")
            for s in hit:
                print(f"  {s}")
            failed = failed or args.check

        # Same story for the card dates: 36 cards are hand-written and no
        # rebuild reaches them, and theirs were the frozen "2 दिन पहले" ones.
        dated = card_date_sweep(write=not args.check) + news_date_sweep(write=not args.check)
        if dated:
            verb = "stale date on" if args.check else "date refreshed on"
            print(f"\ncards — {verb} {len(dated)}")
            failed = failed or args.check

        # And the same for the ecosystem strip. A legacy page with no onward
        # links is the exact cul-de-sac services/ecosystem.py exists to end,
        # and it is 36 of the 175 live articles — a fifth of the section.
        walked = journey_sweep(ARTICLES, write=not args.check)
        if walked:
            verb = "missing strip on" if args.check else "strip added to"
            print(f"\nlegacy pages — {verb} {len(walked)}")
            failed = failed or args.check
        # And bring every baked strip up to the current look (CSS + section
        # photos) — see article_journey.restyle().
        restyled = journey_restyle(ARTICLES, write=not args.check)
        if restyled:
            verb = "outdated strip look on" if args.check else "strip look refreshed on"
            print(f"\nstrip — {verb} {len(restyled)}")
            failed = failed or args.check
        # Reported even when nothing was written: a page with no anchor to hang
        # the strip on is silently left out of the ecosystem, and silence is
        # how it would stay that way.
        stuck = journey_stuck(ARTICLES)
        if stuck:
            print(f"\nno place for the strip on {len(stuck)} page(s):")
            for s in stuck:
                print(f"  {s}")

    # The /sarkari_yojana hub lists every scheme guide (tools/yojana_hub.py).
    # Its sync also fails the build for a scheme article with no "state".
    if args.all:
        try:
            stale = yojana_hub.sync(write=not args.check)
        except ValueError as e:
            print(f"\n✗ yojana hub: {e}")
            failed = True
        else:
            if stale:
                print(f"\nyojana hub — {'out of date' if args.check else 'rewritten'}")
                failed = failed or args.check

    # The strip is BAKED INTO A FILE here, unlike on a server page where a
    # failed lookup costs one step of one render. A build with no reachable
    # database resolves no /sawal crops, so every article is rewritten without
    # its Q&A link and the diff looks deliberate. Say so loudly and fail,
    # rather than letting a rebuild silently prune the ecosystem.
    lost = ecosystem.degraded()
    if lost:
        print(f"\n✗ the link graph could not reach: {', '.join(sorted(lost))}")
        print("  The strip was written WITHOUT those sections. Fix the "
              "connection and re-run before committing this.")
        failed = True

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
