# -*- coding: utf-8 -*-
# ============================================================
# KrashiMitra article — UP गन्ना मूल्य (SAP) 2026-27
#
# WHY NOW. The CM announced UP's State Advised Price for पेराई सत्र 2026-27 on
# Thursday 3 Dec 2026 in Lucknow. The 8 Dec GSC read showed /ganna impressions
# up 57% with clicks flat ("ganna rate in up" at 0.3% CTR) because every page
# on the site still says 2025-26. This page answers the news query; the /ganna
# hub's number (backend/data/ganna_sap.json) is the owner's call because
# changing it fires ganna_alerts pushes.
#
# Sources (read 10 Dec 2026):
#   • Rural Voice, 3 Dec 2026 (Ajeet Singh) — announced by CM Yogi Adityanath
#     at a meeting of farmers' organisations in Lucknow; early 400→450,
#     general 390→430, rejected 355→380.
#   • IndiAgri, 4 Dec 2026 — same three rates ("unsuitable" varieties); 2026-27
#     crushing season.
#   • Free Press Journal / BW Businessworld headlines — same ₹450 early rate.
#   • FRP 2026-27 ₹365 at 10.25% recovery, ₹3.56 per 0.1%, floor 9.5% → ₹338.30,
#     from 1 Oct 2026: CCEA 6 May 2026, as recorded in backend/data/ganna_sap.json.
#   • 2025-26 SAP 400/390/355, payment-in-14-days rule, eGANNA, enquiry.caneup.in
#     and the 1800-121-3203 helpline: tools/articles/ganna_satta_parchi_up.py.
#   No source found for a cabinet note or a written शासनादेश yet, so the page
#   says "घोषणा", not "अधिसूचना", and does not claim when the difference on cane
#   already weighed this season will be paid.
#
# LEGAL_RULES §3: the rate is the state's, not ours; worked examples are
# arithmetic on an assumed weight, never a promise of income or a payment date.
# ============================================================

SITE = "https://krashimitra.in"

BODY = r"""
  <!-- INTRODUCTION -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📖</span>
      <h2>भूमिका</h2>
    </div>
    <p>
      उत्तर प्रदेश ने पेराई सत्र 2026-27 के लिए <strong>गन्ने का राज्य परामर्शित
      मूल्य (SAP)</strong> बढ़ा दिया है। मुख्यमंत्री योगी आदित्यनाथ ने
      <strong>3 दिसंबर 2026</strong> को लखनऊ में किसान संगठनों की बैठक में यह
      घोषणा की। अब <strong>अगेती किस्म ₹450</strong>, <strong>सामान्य किस्म
      ₹430</strong> और <strong>अनुपयुक्त (अस्वीकृत) किस्म ₹380 प्रति
      क्विंटल</strong> है।
    </p>
    <p>
      पिछले सत्र (2025-26) में यही दाम ₹400, ₹390 और ₹355 थे। यानी बढ़ोतरी हर
      किस्म पर बराबर नहीं है: अगेती पर ₹50, सामान्य पर ₹40 और अनुपयुक्त किस्म पर
      सिर्फ़ ₹25। इस लेख में नया और पुराना दाम एक तालिका में है। साथ में पर्ची
      का हिसाब, केंद्र के FRP से अंतर, और भुगतान अपने फ़ोन पर जाँचने का तरीका भी
      है।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- ── AD SLOT 1 ── -->
  <div class="ad-slot leaderboard" aria-label="विज्ञापन">
    <div class="ad-slot-label">विज्ञापन</div>
    <div class="ad-slot-inner">
      <div class="km-ad-slot" data-slot="3367685932" data-format="auto"></div>
    </div>
  </div>

  <!-- RATE TABLE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📊</span>
      <h2>नया गन्ना मूल्य 2026-27 — पुराने दाम से तुलना</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>किस्म की श्रेणी</th><th>2025-26 (पुराना)</th><th>2026-27 (नया)</th><th>बढ़ोतरी</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>अगेती किस्म</strong></td><td class="diseased">₹400</td>
          <td class="healthy">₹450</td><td>+₹50</td></tr>
        <tr><td><strong>सामान्य किस्म</strong></td><td class="diseased">₹390</td>
          <td class="healthy">₹430</td><td>+₹40</td></tr>
        <tr><td><strong>अनुपयुक्त / अस्वीकृत किस्म</strong></td><td class="diseased">₹355</td>
          <td class="healthy">₹380</td><td>+₹25</td></tr>
      </tbody>
    </table>
    <p>सभी दाम <strong>प्रति क्विंटल</strong> हैं और मिल गेट या क्रय केंद्र पर तौले गए गन्ने पर लागू होते हैं।</p>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>अगेती और सामान्य में अब ₹20 का फ़र्क है</strong>, पहले यह ₹10 था।
        अनुपयुक्त किस्म और अगेती किस्म का फ़र्क भी ₹45 से बढ़कर ₹70 हो गया है।
        यानी अब किस्म का चुनाव पहले से ज़्यादा पैसे का सवाल है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- SAP vs FRP -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🔍</span>
      <h2>SAP और FRP में क्या अंतर है?</h2>
    </div>
    <p>
      गन्ने के दो सरकारी दाम होते हैं, और किसान को अक्सर दोनों के बारे में
      अलग-अलग खबरें सुनाई देती हैं:
    </p>
    <ul>
      <li><strong>FRP (उचित एवं लाभकारी मूल्य):</strong> यह केंद्र सरकार तय करती
        है और पूरे देश में न्यूनतम दाम है। पेराई सत्र 2026-27 के लिए FRP
        <strong>₹365 प्रति क्विंटल</strong> है, 10.25% रिकवरी पर। यह 1 अक्टूबर
        2026 से लागू है।</li>
      <li><strong>SAP (राज्य परामर्शित मूल्य):</strong> यह राज्य सरकार तय करती है।
        उत्तर प्रदेश, हरियाणा और पंजाब जैसे राज्य FRP से ऊँचा SAP घोषित करते
        हैं। <strong>UP की मिलें SAP के हिसाब से भुगतान करती हैं</strong>, FRP के
        हिसाब से नहीं।</li>
      <li><strong>रिकवरी का असर:</strong> FRP में 10.25% से ऊपर हर 0.1% रिकवरी पर
        ₹3.56 जुड़ते हैं। रिकवरी 9.5% से कम हो तो भी FRP ₹338.30 से कम नहीं होता। UP
        का SAP रिकवरी पर नहीं, किस्म की श्रेणी पर तय होता है।</li>
    </ul>
    <table class="article-table">
      <thead>
        <tr><th>बात</th><th>FRP</th><th>UP का SAP</th></tr>
      </thead>
      <tbody>
        <tr><td>कौन तय करता है</td><td>केंद्र सरकार</td><td>उत्तर प्रदेश सरकार</td></tr>
        <tr><td>2026-27 का दाम</td><td>₹365 (10.25% रिकवरी पर)</td><td>₹450 / ₹430 / ₹380</td></tr>
        <tr><td>किस पर निर्भर</td><td>चीनी रिकवरी</td><td>किस्म की श्रेणी</td></tr>
        <tr><td>UP में भुगतान किस पर</td><td>न्यूनतम सीमा</td><td>यही दाम मिलता है</td></tr>
      </tbody>
    </table>
  </section>

  <hr class="section-divider" />

  <!-- WORKED EXAMPLE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🧮</span>
      <h2>अपनी पर्ची का हिसाब ख़ुद कैसे लगाएँ</h2>
    </div>
    <p>
      हिसाब सीधा है: <strong>तौल (क्विंटल) × आपकी किस्म का दाम = कुल रकम</strong>।
      नीचे सिर्फ़ समझाने के लिए 100 क्विंटल की तौल मानी गई है। आपकी असली रकम
      आपकी तौल पर्ची और किस्म पर निर्भर करेगी।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>किस्म (100 क्विंटल तौल)</th><th>पुराने दाम पर</th><th>नए दाम पर</th><th>अंतर</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>अगेती</strong></td><td>₹40,000</td><td>₹45,000</td><td>₹5,000</td></tr>
        <tr><td><strong>सामान्य</strong></td><td>₹39,000</td><td>₹43,000</td><td>₹4,000</td></tr>
        <tr><td><strong>अनुपयुक्त</strong></td><td>₹35,500</td><td>₹38,000</td><td>₹2,500</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>एक ट्रॉली का हिसाब:</strong> अगर एक पर्ची पर 60 क्विंटल अगेती
        गन्ना तौला गया, तो 60 × 450 = ₹27,000 बनते हैं।</li>
      <li><strong>कटौती:</strong> अगर आपने समिति से खाद, बीज या कोई और सामान उधार
        लिया है, तो उसकी कटौती भुगतान से हो सकती है। इसलिए खाते में आई रकम हिसाब
        से कम दिखे, तो पहले भुगतान का ब्योरा देखें।</li>
      <li><strong>किस्म की श्रेणी:</strong> आपकी किस्म अगेती, सामान्य या अनुपयुक्त
        में से किसमें गिनी जाएगी, यह गन्ना विभाग की उस सत्र की सूची तय करती है।
        अपने सट्टे में दर्ज किस्म देखें, और शक हो तो गन्ना पर्यवेक्षक या समिति
        से पूछें।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        ऊपर की रकम सिर्फ़ गुणा का उदाहरण है, कमाई का वादा नहीं। दाम की घोषणा
        3 दिसंबर 2026 को हुई। जो गन्ना उससे पहले इसी सत्र में तौला जा चुका है,
        उस पर नया दाम कब और कैसे जुड़ेगा, यह सरकार के लिखित आदेश से तय होगा।
        इसकी पुष्टि अपनी गन्ना समिति या गन्ना विभाग से करें। KrashiMitra एक
        निजी वेबसाइट है, सरकारी नहीं।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- ── AD SLOT 2 ── -->
  <div class="ad-slot responsive" aria-label="विज्ञापन">
    <div class="ad-slot-label">विज्ञापन</div>
    <div class="ad-slot-inner">
      <div class="km-ad-slot" data-slot="4489195916" data-format="auto"></div>
    </div>
  </div>

  <!-- CHECK PAYMENT -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📱</span>
      <h2>गन्ना भुगतान कैसे जाँचें</h2>
    </div>
    <p>
      दाम बढ़ने का फ़ायदा तभी है जब पैसा समय पर खाते में आए। तौल, पर्ची और
      भुगतान तीनों आप घर बैठे देख सकते हैं:
    </p>
    <ol>
      <li><strong>eGANNA ऐप:</strong> अपना किसान कोड डालकर सट्टा, पर्ची, तौल और
        बकाया भुगतान देखें।</li>
      <li><strong>enquiry.caneup.in:</strong> यही जानकारी कंप्यूटर या मोबाइल
        ब्राउज़र पर मिलती है। अपनी फ़ैक्टरी, समिति और गाँव चुनकर रिकॉर्ड खोलें।</li>
      <li><strong>तौल पर्ची उसी दिन मिलाएँ:</strong> मिल गेट या क्रय केंद्र पर
        जो वज़न लिखा गया, वही ऐप पर दिखना चाहिए।</li>
      <li><strong>14 दिन का नियम:</strong> तौल के बाद 14 दिन के भीतर भुगतान होना
        चाहिए। इससे ज़्यादा देर हो, तो अपनी गन्ना समिति में लिखित शिकायत दें।</li>
      <li><strong>टोल-फ़्री हेल्पलाइन:</strong> गन्ना विभाग का नंबर
        <strong>1800-121-3203</strong> है।</li>
    </ol>
    <div class="tip-box tip">
      <span class="tip-icon">📝</span>
      <div class="tip-content">
        हर तौल पर्ची की फ़ोटो फ़ोन में रख लें। भुगतान में गड़बड़ हो, तो तारीख़,
        वज़न और पर्ची नंबर वाली फ़ोटो से शिकायत जल्दी सुलझती है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- WHAT IT MEANS FOR VARIETY CHOICE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌱</span>
      <h2>अगली बुवाई पर इसका क्या असर है</h2>
    </div>
    <p>
      नए दाम में अगेती और अनुपयुक्त किस्म का फ़र्क ₹70 प्रति क्विंटल हो गया है।
      अगर आपके खेत में ऐसी किस्म है जो सूची से बाहर हो चुकी है, तो हर क्विंटल पर
      यह घाटा बढ़ गया है।
    </p>
    <ul>
      <li><strong>बसंतकालीन बुवाई (फ़रवरी–मार्च) से पहले:</strong> अपने क्षेत्र के
        लिए स्वीकृत अगेती किस्मों की सूची समिति या गन्ना शोध संस्थान से लें।</li>
      <li><strong>बीज स्वस्थ हो:</strong> लाल सड़न जैसे रोग वाली पुरानी किस्म का
        बीज न लगाएँ, चाहे वह मुफ़्त या सस्ता मिले।</li>
      <li><strong>पेड़ी का फ़ैसला:</strong> जिस खेत में अनुपयुक्त किस्म की पेड़ी
        है, वहाँ अगली बार नई बुवाई पर विचार करें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- MISTAKES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚫</span>
      <h2>ये गलतियाँ कभी न करें</h2>
    </div>
    <ul>
      <li><strong>दलाल को पर्ची न बेचें</strong>: बढ़ा हुआ दाम उसी किसान को मिलता
        है जिसके नाम सट्टा और पर्ची है।</li>
      <li><strong>कोल्हू या खांडसारी के भाव से तुलना न करें</strong>: वहाँ का भाव
        सरकारी नहीं होता और रोज़ बदलता है। SAP सिर्फ़ चीनी मिल को दिए गन्ने पर
        लागू है।</li>
      <li><strong>"दाम बढ़ाने" या "जल्दी भुगतान" के नाम पर किसी को पैसे न
        दें</strong>: भुगतान सीधे आपके बैंक खाते में आता है, किसी एजेंट से
        नहीं।</li>
      <li><strong>OTP या बैंक डिटेल किसी को न बताएँ</strong>: गन्ना विभाग फ़ोन पर
        यह नहीं माँगता।</li>
      <li><strong>सोशल मीडिया पर फैले दाम पर भरोसा न करें</strong>: "₹500 हो गया"
        जैसे संदेश अक्सर मांग होते हैं, घोषणा नहीं। घोषित दाम ऊपर की तालिका
        में है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>पेराई सत्र 2026-27 — कब क्या</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>क्या हुआ / क्या करें</th></tr></thead>
      <tbody>
        <tr><td><strong>6 मई 2026</strong></td><td>केंद्र ने FRP ₹365 तय किया</td></tr>
        <tr><td><strong>1 अक्टूबर 2026</strong></td><td>नया FRP लागू, चीनी सत्र 2026-27 शुरू</td></tr>
        <tr><td><strong>3 दिसंबर 2026</strong></td><td>UP ने SAP ₹450 / ₹430 / ₹380 घोषित किया</td></tr>
        <tr><td><strong>दिसंबर – मार्च</strong></td><td>पर्ची, कटाई, तौल; हर पर्ची का भुगतान ऐप पर जाँचें</td></tr>
        <tr><td><strong>फ़रवरी – मार्च</strong></td><td>बसंतकालीन बुवाई; स्वीकृत अगेती किस्म चुनें</td></tr>
      </tbody>
    </table>
  </section>

  <hr class="section-divider" />

  <!-- CONCLUSION -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">✅</span>
      <h2>निष्कर्ष</h2>
    </div>
    <p>
      UP में 2026-27 का गन्ना मूल्य <strong>अगेती ₹450, सामान्य ₹430 और
      अनुपयुक्त ₹380 प्रति क्विंटल</strong> है। बढ़ोतरी अगेती किस्म पर सबसे ज़्यादा
      है, इसलिए <strong>किस्म का चुनाव</strong> अब पहले से ज़्यादा मायने रखता है।
      भुगतान <strong>eGANNA या enquiry.caneup.in</strong> पर ख़ुद जाँचते रहें।
    </p>
    <p><strong>दाम सरकार तय करती है; पर्ची, तौल और भुगतान पर नज़र रखना आपका काम है।</strong></p>
  </section>
"""

FAQS = [
    ("UP में गन्ने का रेट 2026-27 में कितना है?",
     "पेराई सत्र 2026-27 के लिए UP में गन्ने का दाम <strong>अगेती किस्म ₹450, सामान्य किस्म ₹430 और अनुपयुक्त किस्म ₹380 प्रति क्विंटल</strong> है। यह घोषणा मुख्यमंत्री ने 3 दिसंबर 2026 को की।"),
    ("गन्ने का दाम कितना बढ़ा है?",
     "<strong>अगेती पर ₹50, सामान्य पर ₹40 और अनुपयुक्त किस्म पर ₹25 प्रति क्विंटल</strong> बढ़ा है। 2025-26 में ये दाम ₹400, ₹390 और ₹355 थे।"),
    ("गन्ने का FRP 2026-27 कितना है?",
     "केंद्र सरकार ने 2026-27 के लिए FRP <strong>₹365 प्रति क्विंटल</strong> तय किया है, 10.25% रिकवरी पर। UP में मिलें इससे ऊँचे राज्य दाम (SAP) पर भुगतान करती हैं।"),
    ("SAP और FRP में क्या फ़र्क है?",
     "<strong>FRP केंद्र सरकार का न्यूनतम दाम है, SAP राज्य सरकार का दाम है।</strong> UP में SAP, FRP से ऊँचा है और भुगतान उसी पर होता है।"),
    ("क्या नया रेट दिसंबर से पहले तौले गए गन्ने पर भी मिलेगा?",
     "<strong>यह सरकार के लिखित आदेश से तय होगा।</strong> नया दाम पूरे पेराई सत्र 2026-27 के लिए घोषित हुआ है, पर पहले तौले गए गन्ने का अंतर कब और कैसे मिलेगा, इसकी पुष्टि अपनी गन्ना समिति से करें।"),
    ("गन्ने का भुगतान कैसे चेक करें?",
     "<strong>eGANNA ऐप या enquiry.caneup.in</strong> पर किसान कोड से पर्ची, तौल और बकाया भुगतान देखा जा सकता है। हेल्पलाइन नंबर <strong>1800-121-3203</strong> है।"),
    ("गन्ने का भुगतान कितने दिन में आना चाहिए?",
     "<strong>तौल के 14 दिन के भीतर</strong> भुगतान होना चाहिए। इससे ज़्यादा देर हो, तो अपनी गन्ना समिति में लिखित शिकायत दें।"),
]

ARTICLE = {
    "slug": "up-ganna-mulya-2026-27",
    "date": "2026-12-10",
    "date_label": "दिसंबर 2026",
    "read_time": 7,
    "word_count": 1700,
    "lang": "hi",

    "section": "गन्ना",
    "cat_label": "गन्ना",
    "cat_query": "ganna",
    "breadcrumb_leaf": "गन्ना मूल्य 2026-27",

    "title": "UP गन्ना मूल्य 2026-27: अगेती ₹450, सामान्य ₹430 प्रति क्विंटल",
    "description": "UP में 2026-27 का गन्ना रेट: अगेती ₹450, सामान्य ₹430, अनुपयुक्त ₹380 प्रति क्विंटल, ₹25 से ₹50 तक बढ़ा। FRP ₹365, पर्ची का हिसाब और भुगतान जाँचने का तरीका।",
    "keywords": "UP गन्ना मूल्य 2026-27, गन्ने का रेट 2026, गन्ना मूल्य 450, गन्ने का नया रेट, ganna rate up 2026-27, ganne ka rate kitna hai, ganna mulya 2026, UP sugarcane price 2026-27, sugarcane SAP UP, गन्ना FRP 2026-27",

    "og_title": "UP गन्ना मूल्य 2026-27: अगेती ₹450, सामान्य ₹430, अनुपयुक्त ₹380 | KrashiMitra.in",
    "og_desc": "पुराने और नए दाम की तालिका, FRP से अंतर, पर्ची का हिसाब और भुगतान जाँचने का तरीका।",

    "hero_image": ("images/articles/up-ganna-mulya-2026-27.webp",
                   "उत्तर प्रदेश के राजा का सहसपुर की चीनी मिल, सड़क के पार से",
                   "राजा का सहसपुर (मुरादाबाद) की चीनी मिल। UP में गन्ने का घोषित दाम मिल गेट और क्रय केंद्र पर तौले गए गन्ने पर लागू होता है।"),

    "headline": "UP गन्ना मूल्य 2026-27: अगेती ₹450, सामान्य ₹430, अनुपयुक्त ₹380 प्रति क्विंटल",
    "headline_en": "Uttar Pradesh sugarcane price (SAP) 2026-27: ₹450 early, ₹430 general, ₹380 unsuitable varieties",
    "schema_desc": "उत्तर प्रदेश में पेराई सत्र 2026-27 का गन्ना राज्य परामर्शित मूल्य (SAP): अगेती, सामान्य और अनुपयुक्त किस्म के नए और पुराने दाम, केंद्र के FRP ₹365 से अंतर, पर्ची की रकम का हिसाब और eGANNA पर भुगतान जाँचने का तरीका।",
    "schema_keywords": ["UP गन्ना मूल्य 2026-27", "गन्ने का रेट", "गन्ना SAP",
                        "गन्ना FRP", "UP sugarcane price", "sugarcane SAP 2026-27"],

    "h1": "UP गन्ना मूल्य 2026-27",
    "h1_en": "Uttar Pradesh sugarcane price (SAP) for the 2026-27 crushing season",
    "share_title": "UP गन्ना मूल्य 2026-27: अगेती ₹450, सामान्य ₹430, अनुपयुक्त ₹380 — पूरी तालिका",
    "hero_excerpt": "उत्तर प्रदेश ने 3 दिसंबर 2026 को गन्ने का नया दाम घोषित किया। जानिए आपकी किस्म पर कितना बढ़ा और अपनी पर्ची का हिसाब कैसे लगाएँ।",
    "lede_h2": "गन्ने का नया दाम एक नज़र में",

    "badges": [("badge-disease", "💰 नया गन्ना मूल्य"),
               ("badge-season", "🗓️ पेराई सत्र 2026-27"),
               ("badge-location", "📍 उत्तर प्रदेश")],

    "quick_facts": [("", "🎋", "₹450", "अगेती किस्म, प्रति क्विंटल"),
                    ("warn", "🌾", "₹430", "सामान्य किस्म, प्रति क्विंटल"),
                    ("danger", "⚠️", "₹380", "अनुपयुक्त किस्म, प्रति क्विंटल")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("sugar", "चीनी का भाव"),
                   ("khandsari-desi-khand", "खांडसारी का भाव")],

    "card": {
        "emoji": "🎋",
        "bg": "#fff9e6",
        "accent": "#ca8a04",
        "tag": "गन्ना · मूल्य",
        "tag_bg": "#fff4e0",
        "tag_color": "#ca8a04",
        "title": "UP गन्ना मूल्य 2026-27: अगेती ₹450, सामान्य ₹430, अनुपयुक्त ₹380",
        "cats": "ganna",
        "keywords": "ganna rate up 2026-27 sap frp 450 430 380 ganne ka naya rate sugarcane price uttar pradesh",
    },

    "related": [
        (f"{SITE}/articles/ganna-satta-parchi-up", "#15803d", "🎋", "गन्ना · सट्टा",
         "गन्ना सट्टा और पर्ची कैलेंडर 2026-27 — UP में कैसे देखें"),
        (f"{SITE}/articles/ganna-pricing-analytics-up", "#ca8a04", "💹", "गन्ना · मूल्य",
         "UP गन्ना मूल्य — SAP, FRP और मंडी भाव विश्लेषण"),
        (f"{SITE}/articles/ganna-pedi-prabandhan", "#15803d", "🌾", "गन्ना · पेड़ी",
         "गन्ने की पेड़ी — कटाई के बाद देखभाल"),
        (f"{SITE}/articles/ganna-rog", "#c0392b", "🦠", "गन्ना · रोग",
         "गन्ने का लाल सड़न रोग — पहचान, बचाव और इलाज"),
        (f"{SITE}/bhav/sugar", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "चीनी का आज का मंडी भाव — राज्यवार LIVE रेट"),
        (f"{SITE}/chat", "#2e7d32", "🤖", "AI · सहायता",
         "गन्ने का कोई भी सवाल पूछें — हिंदी में तुरंत जवाब"),
    ],
}
