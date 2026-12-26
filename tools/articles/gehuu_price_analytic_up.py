# -*- coding: utf-8 -*-
# ============================================================
# UP में गेहूं का भाव — पाँच साल का महीनेवार रेट और MSP से तुलना
#
# Rebuilt 24 Dec 2026. The page at this address was hand-written in June and
# had three faults, so it was replaced rather than patched:
#   · a month-by-month "✅ बेचें / ⏳ रुकें / होल्ड" table and "60% सितंबर तक रखें
#     — यही सर्वोत्तम रणनीति" (LEGAL_RULES §1: prices are information only);
#   · district prices and a monthly trend with no source;
#   · MSP ₹2,425 as the floor, and a "MSP से अंतर" column worked out on it, when
#     the wheat in those May 2026 mandis was already under ₹2,585.
# Its main claim was also wrong: it promised the year's top price in September
# and ₹200-400 for waiting 2-4 months. The figures below say otherwise.
#
# Sources:
#   · Prices: our own copy of the Agmarknet feed (data.gov.in, Government Open
#     Data Licence), table mandi_price_monthly: one median per district per
#     month, UP + Wheat, 55-64 districts a month. Every cell in MONTHS is the
#     median of those districts, read from the 16 Dec 2026 dump. Sep-Nov 2026
#     has 23, 4 and 1 districts, so it is left out and the page says so.
#   · "मई से जनवरी": the median of each district's own change, same districts at
#     both ends (59, 59, 60, 55 districts).
#   · 1-16 Dec 2026: mandi_price_history, 160 mandis in 67 districts.
#   · District gaps: each district's median distance from that month's UP figure
#     over the 60 months from Sep 2021, districts with 50+ months only.
#   · MSP: backend/data/msp_rates.json, each season with its PIB release.
#
# Not claimed: why a year moved the way it did, what prices will do next, or
# when to sell. The 9% and 1% in the storage sum are marked as an example.
# ============================================================

SITE = "https://krashimitra.in"

MONTHS = [  # अप्रैल … मार्च
    ("अप्रैल",  2020, 2140, 2330, 2450, 2430),
    ("मई",      2030, 2150, 2320, 2455, 2450),
    ("जून",     2030, 2250, 2380, 2500, 2450),
    ("जुलाई",   2040, 2260, 2430, 2500, 2450),
    ("अगस्त",   2232, 2285, 2460, 2530, 2481),
    ("सितंबर",  2280, 2312, 2545, 2548, None),
    ("अक्टूबर", 2312, 2340, 2662, 2540, None),
    ("नवंबर",   2430, 2440, 2745, 2550, None),
    ("दिसंबर",  2570, 2460, 2765, 2530, 2600),
    ("जनवरी",   2685, 2500, 2850, 2550, None),
    ("फ़रवरी",  2600, 2500, 2870, 2472, None),
    ("मार्च",   2232, 2458, 2830, 2425, None),
]
_TOP = [max(r[i] for r in MONTHS if r[i]) for i in range(1, 5)]


# Six columns have to fit a 390px phone, so the cells are tighter than the
# shared table style; newest season first, so the one that may scroll off is
# the oldest.
_PAD = 'style="padding:9px 5px;font-size:13px;white-space:nowrap"'


def _cell(v, i):
    if v is None:
        return f"<td {_PAD}>—</td>"
    top = i < 4 and v == _TOP[i]
    star = "*" if i == 4 and v == 2600 else ""
    return (f'<td class="healthy" {_PAD}><strong>₹{v:,}</strong></td>' if top
            else f"<td {_PAD}>₹{v:,}{star}</td>")


MONTH_ROWS = "\n".join(
    f"        <tr><td {_PAD}><strong>{r[0]}</strong></td>"
    + "".join(_cell(r[i + 1], i) for i in range(4, -1, -1)) + "</tr>"
    for r in MONTHS)
MONTH_HEAD = "".join(f"<th {_PAD}>{h}</th>" for h in (
    "महीना", "2026-27", "2025-26", "2024-25", "2023-24", "2022-23"))

WAIT = [("2022-23", 630), ("2023-24", 340), ("2024-25", 520), ("2025-26", 90)]
WAIT_ROWS = "\n".join(
    f'        <tr><td style="white-space:nowrap;width:78px"><strong>{y}</strong></td>'
    f'<td><span style="display:block;height:20px;border-radius:0 4px 4px 0;background:#2d6a4f;width:{v / 630 * 100:.0f}%"></span></td>'
    f'<td style="white-space:nowrap;width:74px;text-align:right"><strong>+₹{v}</strong></td></tr>'
    for y, v in WAIT)

HIGH = [("meerut", "मेरठ", 62), ("ghaziabad", "गाज़ियाबाद", 56), ("shamli", "शामली", 55),
        ("saharanpur", "सहारनपुर", 52), ("muzaffarnagar", "मुज़फ्फरनगर", 50), ("agra", "आगरा", 30),
        ("bulandshahar", "बुलंदशहर", 26), ("varanasi", "वाराणसी", 22), ("lucknow", "लखनऊ", 19)]
LOW = [("siddharth-nagar", "सिद्धार्थनगर", 52), ("maharajganj", "महाराजगंज", 38), ("sitapur", "सीतापुर", 30),
       ("khiri-lakhimpur", "लखीमपुर खीरी", 28), ("raebarelli", "रायबरेली", 25), ("mainpuri", "मैनपुरी", 24),
       ("gorakhpur", "गोरखपुर", 20), ("deoria", "देवरिया", 17), ("bareilly", "बरेली", 15)]
DIST_ROWS = "\n".join(
    f'        <tr><td><a href="{SITE}/bhav/wheat/uttar-pradesh/{a[0]}">{a[1]}</a></td><td>₹{a[2]} ऊपर</td>'
    f'<td><a href="{SITE}/bhav/wheat/uttar-pradesh/{b[0]}">{b[1]}</a></td><td>₹{b[2]} नीचे</td></tr>'
    for a, b in zip(HIGH, LOW))

BODY = r"""
  <!-- INTRODUCTION -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📖</span>
      <h2>भूमिका</h2>
    </div>
    <p>
      "गेहूं अभी बेच दूँ या रोक लूँ?" इस सवाल पर हर किसी की अपनी राय है। इस लेख में राय नहीं, <strong>आँकड़े</strong> हैं: उत्तर प्रदेश की मंडियों में पिछले पाँच साल में गेहूं किस महीने किस भाव बिका, वह सरकारी न्यूनतम समर्थन मूल्य (MSP) से कितना ऊपर या नीचे रहा, और किन ज़िलों में भाव आमतौर पर ज़्यादा या कम रहता है।
    </p>
    <p>
      1 से 16 दिसंबर 2026 के बीच UP के 67 ज़िलों की 160 मंडियों ने गेहूं का भाव दर्ज कराया, और बीच का भाव <strong>₹2,600 प्रति क्विंटल</strong> रहा। अपने ज़िले का ताज़ा भाव <a href="{{SITE}}/bhav/wheat/uttar-pradesh">UP के गेहूं भाव वाले पेज</a> पर रोज़ बदलता है।
    </p>
    <div class="tip-box info">
      <span class="tip-icon">📐</span>
      <div class="tip-content">
        <strong>"बीच का भाव" यानी क्या?</strong> सारे ज़िलों के भाव छोटे से बड़े क्रम में रखें तो जो ठीक बीच में आए। औसत के उलट, एक-दो मंडियों की ग़लत एंट्री से यह नहीं बिगड़ता। सभी भाव ₹ प्रति क्विंटल हैं और सरकार के Agmarknet (data.gov.in) पर मंडियों की दर्ज रिपोर्टों से हैं।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- ── AD SLOT 1 ── -->
  <div class="ad-slot leaderboard" aria-label="विज्ञापन">
    <div class="ad-slot-label">विज्ञापन</div>
    <div class="ad-slot-inner">
      <div class="km-ad-slot" data-slot="3367685932" data-format="auto"></div>
    </div>
  </div>

  <!-- MONTH TABLE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📅</span>
      <h2>UP में गेहूं का महीनेवार भाव, 2022 से 2026</h2>
    </div>
    <p>
      हर खाना उस महीने UP के ज़िलों का बीच का भाव है। सीजन अप्रैल से मार्च तक गिना है, क्योंकि नई फसल अप्रैल में आती है। गहरे अक्षर वाला भाव उस सीजन का सबसे ऊँचा महीना है।
    </p>
    <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
    <table class="article-table" style="font-variant-numeric:tabular-nums">
      <thead>
        <tr>{{MONTH_HEAD}}</tr>
      </thead>
      <tbody>
{{MONTH_ROWS}}
      </tbody>
    </table>
    </div>
    <p>
      <small>* दिसंबर 2026 का भाव 1 से 16 तारीख तक का है। सितंबर से नवंबर 2026 की रिपोर्टें हमारे पास बहुत कम ज़िलों की हैं, इसलिए वे खाने खाली छोड़े हैं। बाकी हर महीने में 55 से 64 ज़िलों की रिपोर्ट है।</small>
    </p>
    <h3 class="sub-heading">तालिका से क्या दिखता है</h3>
    <ul>
      <li><strong>अप्रैल–मई सबसे सस्ता समय रहा।</strong> कटाई के साथ आवक बढ़ती है और 2022 से 2024 तक तीनों सीजन की शुरुआत साल के सबसे नीचे भाव से हुई।</li>
      <li><strong>सबसे ऊँचा भाव सितंबर में नहीं, सर्दियों में आया।</strong> 2022-23 में जनवरी (₹2,685), 2023-24 में जनवरी–फ़रवरी (₹2,500) और 2024-25 में फ़रवरी (₹2,870) सबसे ऊपर रहे।</li>
      <li><strong>2025-26 अलग निकला।</strong> अप्रैल से जनवरी तक भाव ₹2,450 से ₹2,550 के बीच ही रहा, और मार्च 2026 में गिरकर ₹2,425 पर आ गया, यानी सीजन की शुरुआत से भी नीचे।</li>
      <li><strong>नई फसल आते ही भाव उतरता है।</strong> फ़रवरी 2025 का ₹2,870 अप्रैल 2025 में ₹2,450 रह गया, और फ़रवरी 2023 का ₹2,600 अप्रैल 2023 में ₹2,140।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- WAITING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">⏳</span>
      <h2>मई से जनवरी तक भाव कितना बदला?</h2>
    </div>
    <p>
      यहाँ हर ज़िले के मई के भाव की तुलना उसी ज़िले के अगले जनवरी के भाव से की है, और फिर सब ज़िलों का बीच का बदलाव लिया है। चारों सीजन में भाव बढ़ा, पर <strong>कितना बढ़ा, यह हर साल बिल्कुल अलग रहा</strong>:
    </p>
    <table style="width:100%;border-collapse:separate;border-spacing:0 6px;font-variant-numeric:tabular-nums">
      <tbody>
{{WAIT_ROWS}}
      </tbody>
    </table>
    <p>
      जिसने मई 2022 का गेहूं जनवरी 2023 तक रखा, उसके ज़िले में भाव करीब ₹630 ऊपर गया। जिसने मई 2025 का गेहूं जनवरी 2026 तक रखा, उसके ज़िले में सिर्फ़ ₹90। अगला सीजन इनमें से किसके जैसा होगा, यह पहले से कोई नहीं बता सकता।
    </p>
    <h3 class="sub-heading">रखने का ख़र्च भी जोड़िए</h3>
    <p>
      भाव का पूरा फ़र्क जेब में नहीं आता। गेहूं रखने पर तीन ख़र्च लगते हैं: <strong>गोदाम या बोरी का ख़र्च, फँसे पैसे का ब्याज और वज़न का घटना</strong>। हिसाब ऐसे लगता है:
    </p>
    <table class="article-table">
      <thead><tr><th>ख़र्च</th><th>कैसे निकालें</th><th>उदाहरण (₹2,450 का गेहूं, 8 महीने)</th></tr></thead>
      <tbody>
        <tr><td>फँसे पैसे का ब्याज</td><td>भाव × सालाना ब्याज × महीने ÷ 12</td><td>9% मानें तो ₹147</td></tr>
        <tr><td>वज़न का घटना</td><td>भाव × जितना प्रतिशत घटा</td><td>1% मानें तो करीब ₹25</td></tr>
        <tr><td>गोदाम, बोरी, ढुलाई</td><td>जो आपसे लिया जाए</td><td>अपना ख़र्च जोड़ें</td></tr>
      </tbody>
    </table>
    <p>
      इस उदाहरण में गोदाम का किराया जोड़ने से पहले ही करीब <strong>₹172 प्रति क्विंटल</strong> का ख़र्च बैठता है। 9% और 1% सिर्फ़ समझाने के लिए माने गए हैं; अपने असली आँकड़े रखकर देखिए।
    </p>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        <strong>यह जानकारी है, बेचने या रोकने की सलाह नहीं।</strong> पिछले सालों का भाव आने वाले साल की गारंटी नहीं होता। फ़ैसला अपनी ज़रूरत, रखने की जगह और अपनी मंडी का ताज़ा भाव देखकर लीजिए।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- MSP -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🏛️</span>
      <h2>मंडी का भाव MSP से ऊपर रहा या नीचे?</h2>
    </div>
    <p>
      MSP वह दर है जिस पर सरकारी क्रय केंद्र गेहूं खरीदते हैं। नीचे हर सीजन का MSP और उसी सीजन के अप्रैल का UP का बीच का भाव है, क्योंकि कटाई के बाद की बिक्री तभी शुरू होती है:
    </p>
    <table class="article-table" style="font-variant-numeric:tabular-nums">
      <thead><tr><th>सीजन</th><th>MSP</th><th>अप्रैल में मंडी</th><th>फ़र्क</th></tr></thead>
      <tbody>
        <tr><td>2023-24</td><td>₹2,125</td><td>₹2,140</td><td class="healthy">₹15 ऊपर</td></tr>
        <tr><td>2024-25</td><td>₹2,275</td><td>₹2,330</td><td class="healthy">₹55 ऊपर</td></tr>
        <tr><td>2025-26</td><td>₹2,425</td><td>₹2,450</td><td class="healthy">₹25 ऊपर</td></tr>
        <tr><td><strong>2026-27</strong></td><td><strong>₹2,585</strong></td><td><strong>₹2,430</strong></td><td class="diseased"><strong>₹155 नीचे</strong></td></tr>
      </tbody>
    </table>
    <p>
      यानी इस सीजन में तस्वीर पलट गई। <strong>अप्रैल से अगस्त 2026 तक हर महीने UP का बीच का भाव MSP से ₹104 से ₹155 नीचे रहा।</strong> दिसंबर के पहले पखवाड़े में यह ₹2,600 पर पहुँचा, जो MSP से ₹15 ऊपर है। जिन किसानों ने अप्रैल–जून में पंजीकरण कराकर क्रय केंद्र पर तौल कराई, उन्हें मंडी के बीच के भाव से ज़्यादा दर मिली।
    </p>
    <p>
      अगली फसल के लिए दर घोषित हो चुकी है: <strong>रबी विपणन सीजन 2027-28 में गेहूं का MSP ₹2,610</strong> होगा, जो 1 अप्रैल 2027 से लागू है। हर साल की दर और बाकी राज्यों की तुलना <a href="{{SITE}}/msp/wheat">गेहूं के MSP पेज</a> पर है।
    </p>
    <h3 class="sub-heading">क्रय केंद्र पर बेचने के लिए</h3>
    <ul>
      <li>पहले से <strong>पंजीकरण</strong> ज़रूरी है। UP की पूरी प्रक्रिया, पोर्टल और कागज़ <a href="{{SITE}}/articles/up-gehun-kharid-panjikaran">गेहूं खरीद पंजीकरण गाइड</a> में हैं।</li>
      <li>गेहूं सूखा और साफ़ होना चाहिए। तय सीमा से ज़्यादा नमी पर केंद्र दाम काट सकता है या माल लौटा सकता है।</li>
      <li>MSP कोई कानूनी गारंटी नहीं है। खरीद सरकार की तय तारीखों में, खुले केंद्रों पर और तय गुणवत्ता वाले माल की ही होती है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- ── AD SLOT 2 ── -->
  <div class="ad-slot responsive" aria-label="विज्ञापन">
    <div class="ad-slot-label">विज्ञापन</div>
    <div class="ad-slot-inner">
      <div class="km-ad-slot" data-slot="4489195916" data-format="auto"></div>
    </div>
  </div>

  <!-- DISTRICTS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📍</span>
      <h2>किन ज़िलों में भाव ज़्यादा, किनमें कम?</h2>
    </div>
    <p>
      सितंबर 2021 से अब तक के हर महीने में हर ज़िले का भाव UP के बीच के भाव से मिलाया। नीचे वे ज़िले हैं जहाँ फ़र्क सबसे टिकाऊ रहा। ज़िले के नाम पर टैप करने से वहाँ का ताज़ा भाव खुलता है:
    </p>
    <table class="article-table">
      <thead><tr><th>ज़्यादा भाव वाले</th><th>UP के बीच के भाव से</th><th>कम भाव वाले</th><th>UP के बीच के भाव से</th></tr></thead>
      <tbody>
{{DIST_ROWS}}
      </tbody>
    </table>
    <p>
      पश्चिमी UP के मेरठ, गाज़ियाबाद, शामली, सहारनपुर और मुज़फ्फरनगर लगातार ऊपर रहे: मेरठ में 60 में से 54 महीने भाव UP के बीच के भाव से ज़्यादा था। नेपाल सीमा के पास सिद्धार्थनगर और महाराजगंज सबसे नीचे रहे।
    </p>
    <p>
      फिर भी फ़र्क उतना बड़ा नहीं जितना सुनने में आता है। सबसे महँगे और सबसे सस्ते ज़िले के बीच आमतौर पर <strong>₹110 से ₹120 प्रति क्विंटल</strong> का अंतर रहा। दूर की मंडी ले जाने से पहले ढुलाई, पल्लेदारी और एक दिन का ख़र्च इसमें से घटाकर देखिए। <a href="{{SITE}}/bhav">अपनी और पड़ोस की मंडी का भाव</a> एक साथ देखना सबसे आसान तरीका है।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- STORAGE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📦</span>
      <h2>घर में रखना हो तो</h2>
    </div>
    <ul>
      <li><strong>पहले सुखाइए:</strong> तेज़ धूप में दो-तीन दिन फैलाकर सुखाइए और शाम को ढक दीजिए। दाना दाँत से काटने पर कड़क टूटे, तभी बोरी में भरिए।</li>
      <li><strong>ज़मीन से ऊपर रखिए:</strong> बोरियाँ लकड़ी के पट्टों पर और दीवार से थोड़ी दूर रखिए, ताकि सीलन न चढ़े।</li>
      <li><strong>हर पखवाड़े देखिए:</strong> बोरी में हाथ डालकर गर्मी, बदबू या घुन जाँचिए। गर्म लगे तो तुरंत निकालकर धूप दिखाइए।</li>
      <li><strong>गैस वाली गोली खुद मत डालिए:</strong> एल्युमिनियम फॉस्फाइड (Celphos) जानलेवा गैस बनाता है। यह काम सिर्फ़ लाइसेंस वाले पेस्ट-कंट्रोल ऑपरेटर या वेयरहाउस से कराइए।</li>
    </ul>
    <p>
      घुन से बचाव के तरीके और गोदाम की रसीद की जानकारी <a href="{{SITE}}/articles/bhandaran-ghun-keet">भंडारण गाइड</a> में है।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- SUMMARY -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">✅</span>
      <h2>मुख्य बातें</h2>
    </div>
    <ul>
      <li>दिसंबर 2026 के पहले पखवाड़े में UP की मंडियों में गेहूं का बीच का भाव ₹2,600 रहा, MSP ₹2,585 है।</li>
      <li>अप्रैल से अगस्त 2026 तक भाव हर महीने MSP से नीचे रहा; उससे पहले के तीन सीजन में अप्रैल का भाव MSP से थोड़ा ऊपर था।</li>
      <li>मई से जनवरी तक भाव चारों सीजन में बढ़ा, पर बढ़ोतरी ₹90 से ₹630 के बीच रही। रखने का ख़र्च इसमें से घटता है।</li>
      <li>मेरठ–सहारनपुर पट्टी में भाव UP के बीच के भाव से ₹50 से ₹60 ऊपर, और नेपाल सीमा के ज़िलों में ₹40 से ₹50 नीचे रहता आया है।</li>
      <li>1 अप्रैल 2027 से गेहूं का MSP ₹2,610 होगा।</li>
    </ul>
  </section>
""".replace("{{SITE}}", SITE).replace("{{MONTH_HEAD}}", MONTH_HEAD).replace("{{MONTH_ROWS}}", MONTH_ROWS).replace(
    "{{WAIT_ROWS}}", WAIT_ROWS).replace("{{DIST_ROWS}}", DIST_ROWS)

FAQS = [
    ("UP में गेहूं का MSP 2026-27 में कितना है?",
     "रबी विपणन सीजन 2026-27 के लिए गेहूं का MSP <strong>₹2,585 प्रति क्विंटल</strong> है, जो 31 मार्च 2027 तक चलेगा। 1 अप्रैल 2027 से शुरू होने वाले सीजन 2027-28 के लिए ₹2,610 घोषित है।"),
    ("UP में गेहूं का भाव किस महीने सबसे ज़्यादा रहता है?",
     "पिछले सालों की मंडी रिपोर्टों में सबसे ऊँचा महीना जनवरी या फ़रवरी रहा: जनवरी 2023 में ₹2,685, जनवरी–फ़रवरी 2024 में ₹2,500 और फ़रवरी 2025 में ₹2,870। 2025-26 में भाव पूरे साल लगभग बराबर रहा। यह पिछला रिकॉर्ड है, आगे का अनुमान नहीं।"),
    ("क्या गेहूं रोककर बेचने से ज़्यादा दाम मिलता है?",
     "मई से जनवरी तक भाव पिछले चारों सीजन में बढ़ा, पर बढ़ोतरी हर साल अलग रही: ₹630, ₹340, ₹520 और ₹90 प्रति क्विंटल। इसमें से गोदाम, ब्याज और वज़न घटने का ख़र्च निकलता है। किसी साल यह ख़र्च बढ़ोतरी से ज़्यादा भी हो सकता है।"),
    ("क्या 2026 में गेहूं MSP से नीचे बिका?",
     "हाँ। अप्रैल से अगस्त 2026 तक UP की मंडियों का बीच का भाव ₹2,430 से ₹2,481 रहा, जबकि MSP ₹2,585 था। दिसंबर 2026 के पहले पखवाड़े में भाव ₹2,600 दर्ज हुआ।"),
    ("UP के किन ज़िलों में गेहूं का भाव ज़्यादा मिलता है?",
     "सितंबर 2021 से अब तक मेरठ, गाज़ियाबाद, शामली, सहारनपुर और मुज़फ्फरनगर में भाव UP के बीच के भाव से ₹50 से ₹62 ऊपर रहा। सिद्धार्थनगर, महाराजगंज और सीतापुर में ₹30 से ₹52 नीचे रहा।"),
    ("MSP पर गेहूं बेचने के लिए क्या करना होता है?",
     "पहले राज्य के खरीद पोर्टल पर पंजीकरण, फिर तय तारीख पर क्रय केंद्र पर तौल। ज़मीन के कागज़, पहचान पत्र और अपने नाम का बैंक खाता साथ रखें। माल सूखा और साफ़ होना चाहिए। खरीद सिर्फ़ उन्हीं तारीखों में होती है जो राज्य सरकार तय करती है।"),
    ("ये भाव कहाँ से लिए गए हैं?",
     "भारत सरकार के Agmarknet (data.gov.in) पर मंडियों की दर्ज रिपोर्टों से, और MSP की दरें PIB की विज्ञप्तियों से। कृषि मित्र एक निजी वेबसाइट है, सरकारी नहीं। आपकी मंडी का भाव दाने की गुणवत्ता और नमी के हिसाब से अलग हो सकता है।"),
]

ARTICLE = {
    "slug": "gehuu-price-analytic-up",
    "date": "2026-06-30",
    "date_modified": "2026-12-24",
    "date_label": "दिसंबर 2026",
    "read_time": 7,
    "word_count": 1700,
    "lang": "hi",

    "section": "मंडी व MSP",
    "cat_label": "मंडी व MSP",
    "cat_query": "jankari",
    "breadcrumb_leaf": "UP में गेहूं का भाव",

    "title": "UP में गेहूं का भाव 2026-27 — मंडी रेट, MSP और 5 साल का ट्रेंड",
    "description": "UP में गेहूं का महीनेवार मंडी भाव 2022 से 2026 तक, MSP ₹2,585 से तुलना और ज़िलेवार फ़र्क। 60 से ज़्यादा ज़िलों की Agmarknet रिपोर्टों से बनी तालिका।",
    "keywords": "UP में गेहूं का भाव, गेहूं मंडी भाव उत्तर प्रदेश, गेहूं MSP 2026-27, गेहूं का भाव 5 साल, gehu ka bhav UP, wheat price Uttar Pradesh, gehun mandi bhav UP, wheat price trend UP",

    "og_title": "UP में गेहूं का भाव — 5 साल का महीनेवार रेट | KrashiMitra.in",
    "og_desc": "किस महीने कितना भाव रहा, MSP से कितना ऊपर या नीचे, और किन ज़िलों में ज़्यादा।",

    "hero_image": ("images/articles/gehuu-price-analytic-up.webp",
                   "खेत में गेहूं की कटाई करती महिला",
                   "गेहूं की कटाई, रायसेन ज़िला, मध्य प्रदेश।"),

    "headline": "UP में गेहूं का भाव 2026-27 — मंडी रेट, MSP और पाँच साल का महीनेवार ट्रेंड",
    "headline_en": "Wheat price in Uttar Pradesh: five years of monthly mandi rates against MSP",
    "schema_desc": "उत्तर प्रदेश की मंडियों में गेहूं का महीनेवार बीच का भाव 2022 से 2026, MSP से तुलना, मई से जनवरी तक का बदलाव और ज़िलेवार फ़र्क। स्रोत: Agmarknet और PIB।",
    "schema_keywords": ["UP में गेहूं का भाव", "गेहूं मंडी भाव", "गेहूं MSP 2026-27", "wheat price Uttar Pradesh"],

    "h1": "UP में गेहूं का भाव: 5 साल का महीनेवार रेट",
    "h1_en": "Wheat price in Uttar Pradesh, month by month, against MSP",
    "share_title": "UP में गेहूं का भाव: 5 साल का महीनेवार रेट और MSP से तुलना",
    "hero_excerpt": "किस महीने गेहूं किस भाव बिका, MSP से कितना ऊपर या नीचे रहा, और किन ज़िलों में भाव ज़्यादा रहता है। 60 से ज़्यादा ज़िलों की सरकारी मंडी रिपोर्टों से।",
    "lede_h2": "UP में गेहूं का भाव एक नज़र में",

    "badges": [("badge-season", "📅 अप्रैल 2022 से दिसंबर 2026"),
               ("badge-location", "📍 उत्तर प्रदेश"),
               ("badge-disease", "📊 स्रोत: Agmarknet")],

    "quick_facts": [("", "🌾", "₹2,600", "UP का बीच का भाव, 1–16 दिसंबर 2026"),
                    ("warn", "🏛️", "₹2,585", "MSP 2026-27 / क्विंटल"),
                    ("danger", "📉", "₹155 नीचे", "MSP से, अप्रैल 2026 में")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("wheat", "गेहूं का भाव"), ("mustard", "सरसों का भाव"),
                   ("bengal-gram-gram-whole", "चने का भाव"), ("paddy-common", "धान का भाव")],

    "card": {
        "emoji": "📈",
        "bg": "#fef9c3",
        "accent": "#ca8a04",
        "tag": "गेहूं भाव",
        "tag_bg": "#fef9c3",
        "tag_color": "#ca8a04",
        "title": "UP में गेहूं का भाव — 5 साल का महीनेवार रेट और MSP से तुलना",
        "cats": "anaaj jankari",
        "keywords": "UP gehu bhav vishleshan wheat price analysis mandi MSP mahinewar 5 saal",
    },

    "related": [
        (f"{SITE}/articles/up-gehun-kharid-panjikaran", "#1b7a3d", "🏛️", "गेहूं · MSP खरीद",
         "UP में गेहूं की सरकारी खरीद — पंजीकरण कैसे करें"),
        (f"{SITE}/articles/rabi-msp-2027-28", "#ca8a04", "📢", "MSP · 2027-28",
         "रबी MSP 2027-28: छह फसलों के नए रेट"),
        (f"{SITE}/articles/bhandaran-ghun-keet", "#7c5c2a", "📦", "भंडारण · घुन",
         "अनाज का भंडारण — घुन और कीट से बचाव"),
        (f"{SITE}/articles/enam-online-fasal-bechna", "#1b7a3d", "🏪", "मंडी · e-NAM",
         "e-NAM पर फसल ऑनलाइन कैसे बेचें"),
        (f"{SITE}/bhav/wheat/uttar-pradesh", "#1b7a3d", "💰", "मंडी · ताज़ा भाव",
         "UP में गेहूं का मंडी भाव — ज़िलेवार"),
        (f"{SITE}/msp/wheat", "#2e7d32", "⚖️", "MSP · हिसाब",
         "गेहूं का MSP — हर साल की दर और राज्यवार तुलना"),
    ],
}
