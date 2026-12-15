# -*- coding: utf-8 -*-
# KrashiMitra article — ट्रैक्टर रजिस्ट्रेशन और RC ट्रांसफर (tractor guides).
# Hub: tractor_kitne_hp_ka_le.py. Form numbers are the central CMVR 1989 forms;
# fees and road tax are state-set, so the page prints none and sends the reader
# to the RTO / parivahan.gov.in. We are not an agent and file nothing.

from backend.services.legal import MACHINE_GUIDE_NOTE

SITE = "https://krashimitra.in"

BODY = r"""
  <!-- INTRODUCTION -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📖</span>
      <h2>भूमिका</h2>
    </div>
    <p>
      <strong>ट्रैक्टर का रजिस्ट्रेशन (RC)</strong> उतना ही ज़रूरी है जितना कार या मोटरसाइकिल
      का। सड़क पर चलने वाला हर ट्रैक्टर मोटर वाहन अधिनियम के दायरे में आता है — बिना RC,
      बीमा और लाइसेंस के चलाने पर चालान हो सकता है, और हादसे की हालत में मुश्किल कई गुना
      बढ़ जाती है।
    </p>
    <p>
      सबसे ज़्यादा परेशानी पुराना ट्रैक्टर खरीदने के बाद होती है, जब RC सालों तक पुराने
      मालिक के नाम पड़ी रहती है। इस लेख में नए ट्रैक्टर का रजिस्ट्रेशन, पुराने का
      <strong>RC ट्रांसफर</strong>, गिरवी हटवाना, दूसरे राज्य का NOC और ट्रॉली का रजिस्ट्रेशन —
      सब फॉर्म नंबर और कागज़ों के साथ है।
    </p>
    <div class="tip-box info">
      <span class="tip-icon">ℹ️</span>
      <div class="tip-content">
        कृषि मित्र एक निजी वेबसाइट है — किसी RTO या परिवहन विभाग से जुड़ी नहीं, और हम कोई आवेदन
        नहीं भरते। ऑनलाइन सेवाएँ भारत सरकार के परिवहन पोर्टल
        <a href="https://parivahan.gov.in/" rel="nofollow noopener" target="_blank">parivahan.gov.in</a>
        पर हैं; फ़ीस और रोड टैक्स आपके राज्य के नियम से तय होते हैं।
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

  <!-- FORMS TABLE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📋</span>
      <h2>कौन सा फॉर्म किस काम का — एक तालिका में</h2>
    </div>
    <p>ये फॉर्म केंद्रीय मोटर वाहन नियम, 1989 के हैं और लगभग हर राज्य में यही नंबर चलते हैं:</p>
    <table class="article-table">
      <thead><tr><th>फॉर्म</th><th>किस काम का</th><th>कौन भरता है</th></tr></thead>
      <tbody>
        <tr><td><strong>फॉर्म 20</strong></td><td>नए वाहन के रजिस्ट्रेशन का आवेदन</td><td>खरीदार (आम तौर पर डीलर भरवाता है)</td></tr>
        <tr><td><strong>फॉर्म 21</strong></td><td>बिक्री प्रमाण पत्र (सेल सर्टिफ़िकेट)</td><td>डीलर</td></tr>
        <tr><td><strong>फॉर्म 22</strong></td><td>सड़क-योग्यता और मानकों का प्रमाण</td><td>कंपनी / डीलर</td></tr>
        <tr><td><strong>फॉर्म 29</strong></td><td>मालिकाना बदलने की सूचना</td><td>बेचने वाला (खरीदार के भी दस्तख़त)</td></tr>
        <tr><td><strong>फॉर्म 30</strong></td><td>RC ट्रांसफर का आवेदन</td><td>बेचने वाला और खरीदार दोनों</td></tr>
        <tr><td><strong>फॉर्म 28</strong></td><td>दूसरे राज्य / RTO ले जाने का NOC</td><td>मालिक, पुराने RTO में</td></tr>
        <tr><td><strong>फॉर्म 34</strong></td><td>RC पर कर्ज़ (हाइपोथिकेशन) चढ़वाना</td><td>मालिक और बैंक</td></tr>
        <tr><td><strong>फॉर्म 35</strong></td><td>कर्ज़ चुकने पर गिरवी हटवाना</td><td>मालिक, बैंक के दस्तख़त के साथ</td></tr>
      </tbody>
    </table>
  </section>

  <hr class="section-divider" />

  <!-- NEW REGISTRATION -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🆕</span>
      <h2>नए ट्रैक्टर का रजिस्ट्रेशन</h2>
    </div>
    <p>
      नया ट्रैक्टर लेने पर रजिस्ट्रेशन का काम आम तौर पर डीलर ही करवाता है। फिर भी आपको पता
      होना चाहिए कि फ़ाइल में क्या जाता है, ताकि कोई कागज़ छूटे नहीं:
    </p>
    <ul>
      <li><strong>फॉर्म 20, 21 और 22:</strong> आवेदन, डीलर का बिक्री प्रमाण पत्र और कंपनी का
        सड़क-योग्यता प्रमाण।</li>
      <li><strong>बीमा:</strong> कम से कम थर्ड-पार्टी बीमा, जो सड़क पर चलाने के लिए क़ानूनन ज़रूरी है।</li>
      <li><strong>पते का प्रमाण:</strong> RTO जो पहचान और पते के कागज़ मानता है, उनमें से कोई।</li>
      <li><strong>PAN या फॉर्म 60:</strong> जिनके पास PAN नहीं, उनके लिए फॉर्म 60।</li>
      <li><strong>कर्ज़ से खरीदा है तो:</strong> बैंक का नाम RC पर हाइपोथिकेशन के रूप में चढ़ता है।</li>
    </ul>
    <div class="tip-box tip">
      <span class="tip-icon">🎯</span>
      <div class="tip-content">
        डिलीवरी के समय डीलर से <strong>RTO में जमा फ़ाइल की रसीद और अस्थायी नंबर</strong> लिखित
        में लीजिए, और पूछिए कि स्थायी RC कब तक आएगी। बिल पर इंजन नंबर, चेसिस नंबर और बनने का
        महीना-साल ज़रूर मिलाइए — RC पर यही चढ़ेंगे।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- TRANSFER -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🔁</span>
      <h2>पुराने ट्रैक्टर का RC ट्रांसफर — क्रम से</h2>
    </div>
    <ol>
      <li><strong>कागज़ जाँचिए:</strong> असली RC, चालू बीमा, और RC पर गिरवी तो नहीं। गिरवी
        हो तो पहले बेचने वाला फॉर्म 35 से गिरवी हटवाए।</li>
      <li><strong>फॉर्म 29 और 30 भरिए:</strong> दोनों पर बेचने वाले और खरीदार के दस्तख़त। फॉर्म
        29 की दो प्रतियाँ लगती हैं।</li>
      <li><strong>कागज़ जोड़िए:</strong> असली RC, बीमा, प्रदूषण प्रमाण पत्र (PUC), खरीदार के पते
        का प्रमाण, और दोनों के पहचान पत्र।</li>
      <li><strong>आवेदन:</strong> परिवहन पोर्टल पर ऑनलाइन, या उस RTO में जहाँ ट्रैक्टर दर्ज है।
        फ़ीस राज्य के हिसाब से।</li>
      <li><strong>बीमा भी ट्रांसफर:</strong> RC बदलने के बाद बीमा कंपनी को सूचना देकर पॉलिसी
        अपने नाम कराइए।</li>
    </ol>
    <div class="tip-box warning">
      <span class="tip-icon">⏱️</span>
      <div class="tip-content">
        <strong>ट्रांसफर की समय-सीमा क़ानून में तय है।</strong> मोटर वाहन अधिनियम की धारा 50 के तहत
        बेचने वाले को एक ही राज्य में बिक्री पर 14 दिन के भीतर, और दूसरे राज्य में 45 दिन के भीतर
        RTO को सूचना देनी होती है, और खरीदार को 30 दिन के भीतर ट्रांसफर के लिए आवेदन करना होता
        है। देर पर जुर्माना लग सकता है। ताज़ा नियम और फ़ीस अपने RTO या परिवहन पोर्टल पर देख लें।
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

  <!-- TRANSFER DONE vs NOT -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">⚖️</span>
      <h2>ट्रांसफर कराया बनाम टाला — फ़र्क कहाँ पड़ता है</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>हालात</th><th>✅ RC आपके नाम</th><th>❌ RC पुराने मालिक के नाम</th></tr></thead>
      <tbody>
        <tr><td>हादसा या बीमा दावा</td><td class="healthy">बीमा और दावा आपके नाम, साफ़ रिकॉर्ड</td><td class="diseased">दावे में उलझन, ज़िम्मेदारी पर विवाद</td></tr>
        <tr><td>चालान</td><td class="healthy">आपको सूचना, आप भरते हैं</td><td class="diseased">पुराने मालिक के पास जाता है, झगड़े की जड़</td></tr>
        <tr><td>आगे बेचना</td><td class="healthy">सीधा ट्रांसफर</td><td class="diseased">पुराने मालिक को ढूँढकर दस्तख़त कराने पड़ते हैं</td></tr>
        <tr><td>सब्सिडी / सरकारी काम</td><td class="healthy">आपके नाम का सबूत</td><td class="diseased">मालिकाना साबित करना मुश्किल</td></tr>
        <tr><td>कर्ज़ लेना</td><td class="healthy">ट्रैक्टर आपकी संपत्ति के रूप में दर्ज</td><td class="diseased">बैंक नहीं मानता</td></tr>
      </tbody>
    </table>
  </section>

  <hr class="section-divider" />

  <!-- NOC, TROLLEY, USE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚛</span>
      <h2>दूसरे राज्य का ट्रैक्टर, ट्रॉली और व्यावसायिक इस्तेमाल</h2>
    </div>
    <ul>
      <li><strong>दूसरे राज्य से लाया ट्रैक्टर:</strong> पुराने RTO से फॉर्म 28 वाला NOC लेना
        होता है, फिर नए राज्य में दोबारा रजिस्ट्रेशन। कई राज्य इस पर अपना रोड टैक्स भी लेते हैं।</li>
      <li><strong>ट्रॉली का अलग रजिस्ट्रेशन:</strong> ट्रॉली (ट्रेलर) भी वाहन मानी जाती है और
        उसका अलग नंबर होता है। पीछे रिफ़्लेक्टर और लाल निशान रात में हादसे से बचाते हैं।</li>
      <li><strong>खेती का काम बनाम किराये की ढुलाई:</strong> अपने खेत के काम के लिए ट्रैक्टर
        गैर-व्यावसायिक श्रेणी में दर्ज होता है। दूसरों का माल किराये पर ढोना हो, जैसे ईंट-रेत,
        तो कई राज्यों में व्यावसायिक (ट्रांसपोर्ट) रजिस्ट्रेशन और परमिट चाहिए। अपने राज्य का नियम
        RTO से पूछिए।</li>
      <li><strong>ड्राइविंग लाइसेंस:</strong> सड़क पर ट्रैक्टर चलाने वाले के पास वैध लाइसेंस होना
        ज़रूरी है। किस श्रेणी का लाइसेंस चाहिए, यह अपने RTO से पुष्टि करें।</li>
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
      <li><strong>सिर्फ़ "दस्तख़त किए फॉर्म" लेकर बैठ जाना</strong> — फॉर्म 29-30 जमा न हुए तो
        RC बदली ही नहीं।</li>
      <li><strong>गिरवी वाला ट्रैक्टर फॉर्म 35 के बिना लेना</strong> — ट्रांसफर अटक जाएगा।</li>
      <li><strong>दलाल को असली RC सौंप देना</strong> — रसीद के बिना कोई असली कागज़ किसी को न दें।</li>
      <li><strong>बीमा ट्रांसफर भूल जाना</strong> — RC बदलने के बाद बीमा भी अपने नाम कराइए।</li>
      <li><strong>ट्रॉली बिना नंबर और रिफ़्लेक्टर के सड़क पर</strong> — चालान और रात के हादसे,
        दोनों का खतरा।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- SAFETY + NO LIABILITY (text from backend/services/legal.py) -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🛡️</span>
      <h2>ज़रूरी सूचना</h2>
    </div>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">__MACHINE_GUIDE_NOTE__ नियम, फॉर्म और फ़ीस बदल सकते हैं — अंतिम जानकारी आपके RTO और परिवहन विभाग की ही है।</div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- CONCLUSION -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">✅</span>
      <h2>निष्कर्ष</h2>
    </div>
    <p>
      याद रखिए: नए ट्रैक्टर पर <strong>फॉर्म 20-21-22 और बीमा</strong>, पुराने पर
      <strong>फॉर्म 29-30 और समय-सीमा के भीतर आवेदन</strong>, और गिरवी हो तो
      <strong>फॉर्म 35</strong> पहले।
    </p>
    <p><strong>ट्रैक्टर तब तक पूरी तरह आपका नहीं, जब तक RC पर आपका नाम नहीं।</strong></p>
  </section>
""".replace("__MACHINE_GUIDE_NOTE__", MACHINE_GUIDE_NOTE)

FAQS = [
    ("ट्रैक्टर का RC ट्रांसफर कैसे करें?",
     "<strong>फॉर्म 29 और फॉर्म 30</strong> पर बेचने वाले और खरीदार के दस्तख़त करवाकर, असली RC, बीमा, PUC और पते के प्रमाण के साथ परिवहन पोर्टल पर ऑनलाइन या उस RTO में आवेदन करें जहाँ ट्रैक्टर दर्ज है। गिरवी हो तो पहले फॉर्म 35 से गिरवी हटवाएँ।"),
    ("ट्रैक्टर ट्रांसफर के लिए कौन-कौन से कागज़ लगते हैं?",
     "आम तौर पर <strong>फॉर्म 29 (दो प्रति), फॉर्म 30, असली RC, चालू बीमा, PUC, खरीदार के पते का प्रमाण</strong> और दोनों के पहचान पत्र लगते हैं। गिरवी वाले ट्रैक्टर पर बैंक का NOC और फॉर्म 35, और दूसरे राज्य के ट्रैक्टर पर फॉर्म 28 वाला NOC भी।"),
    ("ट्रैक्टर बेचने के बाद कितने दिन में ट्रांसफर कराना होता है?",
     "मोटर वाहन अधिनियम की धारा 50 के तहत बेचने वाले को <strong>एक ही राज्य में 14 दिन</strong> और दूसरे राज्य में 45 दिन के भीतर RTO को सूचना देनी होती है, और खरीदार को 30 दिन के भीतर आवेदन करना होता है। ताज़ा नियम अपने RTO से पुष्टि करें।"),
    ("नए ट्रैक्टर के रजिस्ट्रेशन में कौन से फॉर्म लगते हैं?",
     "नए ट्रैक्टर पर <strong>फॉर्म 20 (आवेदन), फॉर्म 21 (डीलर का बिक्री प्रमाण पत्र) और फॉर्म 22 (सड़क-योग्यता प्रमाण)</strong> लगते हैं, साथ में बीमा, पते का प्रमाण और PAN या फॉर्म 60। आम तौर पर यह काम डीलर करवाता है।"),
    ("ट्रैक्टर से गिरवी (हाइपोथिकेशन) कैसे हटवाएँ?",
     "कर्ज़ पूरा चुकाने के बाद बैंक से <strong>NOC और दस्तख़त किया फॉर्म 35</strong> लेकर RTO या परिवहन पोर्टल पर आवेदन करें। इसके बाद RC से बैंक का नाम हट जाता है।"),
    ("क्या ट्रैक्टर ट्रॉली का अलग रजिस्ट्रेशन होता है?",
     "हाँ, <strong>ट्रॉली (ट्रेलर) का अलग रजिस्ट्रेशन और नंबर</strong> होता है। किराये पर दूसरों का माल ढोना हो तो कई राज्यों में व्यावसायिक रजिस्ट्रेशन और परमिट भी चाहिए — अपने RTO से पूछें।"),
    ("दूसरे राज्य का ट्रैक्टर खरीदा है, क्या करें?",
     "पुराने RTO से <strong>फॉर्म 28 वाला NOC</strong> लेकर अपने राज्य में दोबारा रजिस्ट्रेशन कराएँ। कई राज्य इस पर अपना रोड टैक्स लेते हैं, इसलिए सौदे से पहले यह खर्च भी पूछ लें।"),
]

ARTICLE = {
    "slug": "tractor-registration-rc-transfer",
    "date": "2026-12-10",
    "date_label": "दिसंबर 2026",
    "read_time": 8,
    "word_count": 1700,
    "lang": "hi",

    "section": "कृषि यंत्र",
    "cat_label": "जानकारी",
    "cat_query": "jankari",
    "breadcrumb_leaf": "ट्रैक्टर RC ट्रांसफर",

    "title": "ट्रैक्टर RC ट्रांसफर कैसे करें? फॉर्म 29, 30 और कागज़ (2026)",
    "description": "पुराने ट्रैक्टर का RC ट्रांसफर: फॉर्म 29-30, असली RC, बीमा, PUC; खरीदार 30 दिन में आवेदन करे। नया रजिस्ट्रेशन (फॉर्म 20-22), गिरवी हटाना (फॉर्म 35)।",
    "keywords": "ट्रैक्टर RC ट्रांसफर, ट्रैक्टर रजिस्ट्रेशन, tractor rc transfer kaise kare, tractor registration documents, form 29 form 30, form 35 hypothecation, ट्रैक्टर ट्रॉली रजिस्ट्रेशन, ट्रैक्टर NOC फॉर्म 28",

    "og_title": "ट्रैक्टर RC ट्रांसफर — फॉर्म 29, 30 और कागज़ | KrashiMitra.in",
    "og_desc": "नया रजिस्ट्रेशन, पुराने का ट्रांसफर, गिरवी हटाना और दूसरे राज्य का NOC — फॉर्म नंबर के साथ।",

    "hero_image": ("images/articles/tractor-registration-rc-transfer.webp",
                   "पंजाब में खेत के किनारे ट्रॉलियाँ खींचता एक ट्रैक्टर",
                   "पंजाब में खेत के किनारे कई ट्रॉलियाँ खींचता ट्रैक्टर — ट्रैक्टर और ट्रॉली, दोनों का अपना रजिस्ट्रेशन होता है।"),

    "headline": "ट्रैक्टर रजिस्ट्रेशन और RC ट्रांसफर — फॉर्म 20, 29, 30, 35 और ज़रूरी कागज़",
    "headline_en": "Tractor registration and RC transfer in India: forms and documents",
    "schema_desc": "नए ट्रैक्टर का रजिस्ट्रेशन (फॉर्म 20-22), पुराने का RC ट्रांसफर (फॉर्म 29-30), गिरवी हटाना (फॉर्म 35), दूसरे राज्य का NOC (फॉर्म 28) और ट्रॉली रजिस्ट्रेशन।",
    "schema_keywords": ["ट्रैक्टर RC", "RC ट्रांसफर", "फॉर्म 29", "फॉर्म 30", "फॉर्म 35", "RTO"],

    "h1": "ट्रैक्टर रजिस्ट्रेशन और RC ट्रांसफर",
    "h1_en": "Tractor registration and RC transfer &mdash; forms and documents",
    "share_title": "ट्रैक्टर RC ट्रांसफर कैसे करें — फॉर्म और कागज़ की पूरी लिस्ट",
    "hero_excerpt": "पुराना ट्रैक्टर खरीदा, पर RC सालों से पुराने मालिक के नाम? हादसे, चालान और बीमे में यही उलझन बनती है। फॉर्म नंबर के साथ पूरा तरीका।",
    "lede_h2": "एक नज़र में — तीन फॉर्म जो सबसे ज़्यादा काम आते हैं",

    "badges": [("badge-disease", "📄 RTO के कागज़"),
               ("badge-season", "⏱️ 30 दिन के भीतर"),
               ("badge-location", "📍 पूरे भारत के लिए")],

    "quick_facts": [("warn", "🔁", "फॉर्म 29-30", "पुराने ट्रैक्टर का ट्रांसफर"),
                    ("", "🆕", "फॉर्म 20-22", "नए ट्रैक्टर का रजिस्ट्रेशन"),
                    ("danger", "🏦", "फॉर्म 35", "कर्ज़ चुकने पर गिरवी हटाना")],

    "body": BODY,
    "faqs": FAQS,
    "bhav_links": [],

    "card": {
        "emoji": "📄",
        "bg": "#eff6ff",
        "accent": "#1d4ed8",
        "tag": "ट्रैक्टर गाइड",
        "tag_bg": "#dbeafe",
        "tag_color": "#1d4ed8",
        "title": "ट्रैक्टर RC ट्रांसफर — फॉर्म 29, 30 और कागज़",
        "cats": "jankari",
        "keywords": "ट्रैक्टर RC ट्रांसफर रजिस्ट्रेशन RTO फॉर्म 20 29 30 35 28 NOC गिरवी हाइपोथिकेशन ट्रॉली परिवहन",
    },

    "related": [
        (f"{SITE}/articles/tractor-kitne-hp-ka-le", "#b91c1c", "🚜", "ट्रैक्टर · गाइड",
         "कितने HP का ट्रैक्टर लें? औज़ार के हिसाब से"),
        (f"{SITE}/articles/purana-tractor-kharidne-se-pehle-janch", "#b91c1c", "🔍", "ट्रैक्टर · पुराना",
         "पुराना ट्रैक्टर खरीदने से पहले 25 जाँच"),
        (f"{SITE}/articles/tractor-servicing-dekhbhal", "#0f766e", "🛠️", "ट्रैक्टर · देखभाल",
         "ट्रैक्टर की सर्विसिंग और रोज़ की देखभाल"),
        (f"{SITE}/articles/krishi-yantra-subsidy", "#ca8a04", "🏛️", "योजना · यंत्र",
         "कृषि यंत्र सब्सिडी (SMAM) — आवेदन का सही क्रम"),
    ],
}
