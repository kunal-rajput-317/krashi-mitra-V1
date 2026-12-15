# -*- coding: utf-8 -*-
# KrashiMitra article — पुराना ट्रैक्टर खरीदने से पहले जाँच (tractor guides).
# Hub: tractor_kitne_hp_ka_le.py. No brand, model or price (LEGAL_RULES §1/§3);
# no loan tool. Machine notice comes from backend/services/legal.py.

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
      <strong>पुराना (सेकंड हैंड) ट्रैक्टर</strong> नए से काफ़ी सस्ता मिल जाता है, और सही चुना
      जाए तो सालों अच्छा काम देता है। लेकिन यही वह सौदा है जिसमें किसान सबसे ज़्यादा ठगे जाते
      हैं — रंग-रोगन से छिपा टूटा चेसिस, घुमाया हुआ घंटा-मीटर, बैंक में गिरवी पड़ा ट्रैक्टर, या
      ऐसा इंजन जो ठंडी सुबह स्टार्ट ही नहीं होता।
    </p>
    <p>
      इस लेख में वे जाँच हैं जो आप खुद, बिना औज़ार के, एक घंटे में कर सकते हैं — इंजन,
      हाइड्रोलिक, क्लच-गियर, टायर, चेसिस और सबसे ज़रूरी, <strong>कागज़</strong>। इनमें से कोई
      भी जाँच फ़ेल हो, तो या तो कीमत उसी हिसाब से कम कराइए, या सौदा छोड़ दीजिए। HP कैसे तय
      करें, यह <a href="https://krashimitra.in/articles/tractor-kitne-hp-ka-le">कितने HP का ट्रैक्टर लें</a>
      गाइड में है।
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

  <!-- PAPERS FIRST -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📄</span>
      <h2>सबसे पहले कागज़ — मशीन बाद में</h2>
    </div>
    <p>
      मशीन कितनी भी अच्छी हो, कागज़ में गड़बड़ी है तो ट्रैक्टर आपके नाम नहीं होगा। इसलिए
      इंजन खोलने से पहले ये कागज़ देखिए:
    </p>
    <table class="article-table">
      <thead><tr><th>कागज़</th><th>क्या मिलाएँ</th></tr></thead>
      <tbody>
        <tr><td>RC (रजिस्ट्रेशन सर्टिफ़िकेट) — असली</td><td>मालिक का नाम बेचने वाले के पहचान पत्र से, और RC का इंजन व चेसिस नंबर ट्रैक्टर पर खुदे नंबर से</td></tr>
        <tr><td>गिरवी (हाइपोथिकेशन)</td><td>RC पर किसी बैंक या फ़ाइनेंस कंपनी का नाम लिखा है तो उसका कर्ज़ चुकने का NOC और फॉर्म 35 ज़रूरी है</td></tr>
        <tr><td>बीमा</td><td>चालू है या नहीं; बीमा भी नए मालिक के नाम ट्रांसफर होता है</td></tr>
        <tr><td>बकाया चालान / टैक्स</td><td>परिवहन विभाग के ऑनलाइन पोर्टल पर गाड़ी नंबर से देखा जा सकता है</td></tr>
        <tr><td>दूसरे राज्य का ट्रैक्टर</td><td>पुराने RTO से NOC (फॉर्म 28) लेना पड़ता है — इसमें समय लगता है</td></tr>
        <tr><td>खरीद-बिक्री का लिखित पत्र</td><td>तारीख, रकम, दोनों के दस्तख़त, इंजन-चेसिस नंबर, और गवाह</td></tr>
      </tbody>
    </table>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        <strong>इंजन या चेसिस नंबर घिसा, दोबारा खोदा या RC से अलग मिले, तो सौदा वहीं रोक दीजिए।</strong>
        ऐसा ट्रैक्टर चोरी का या किसी केस में फँसा हो सकता है। पूरी रकम RC ट्रांसफर के कागज़ों पर
        दस्तख़त होने के बाद ही दीजिए। ट्रांसफर का तरीका
        <a href="https://krashimitra.in/articles/tractor-registration-rc-transfer">RC ट्रांसफर गाइड</a> में है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- ENGINE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🔥</span>
      <h2>इंजन की जाँच — ठंडे इंजन से शुरू करें</h2>
    </div>
    <p>
      बेचने वाले से कहिए कि आपके आने से पहले ट्रैक्टर स्टार्ट न करे। गरम इंजन कई कमज़ोरियाँ
      छिपा लेता है।
    </p>
    <ul>
      <li><strong>ठंडा स्टार्ट:</strong> एक-दो बार में स्टार्ट होना चाहिए। बार-बार सेल्फ़ मारना
        पड़े, तो इंजन की घिसाई या फ़्यूल सिस्टम की खराबी हो सकती है।</li>
      <li><strong>धुएँ का रंग:</strong> स्टार्ट के बाद हल्का धुआँ ठीक है। लगातार <strong>नीला
        धुआँ</strong> इंजन में तेल जलने का, और गाढ़ा <strong>काला धुआँ</strong> बिना भार के भी
        दिखे तो फ़्यूल या एयर फ़िल्टर की गड़बड़ी का संकेत है।</li>
      <li><strong>ब्लो-बाय:</strong> इंजन चलते में ऑयल भरने का ढक्कन खोलिए। वहाँ से तेज़ धुआँ
        और तेल के छींटे निकलें तो पिस्टन-रिंग घिसे हो सकते हैं — यह महँगी मरम्मत है।</li>
      <li><strong>तेल का रंग:</strong> डिपस्टिक पर तेल दूधिया या झागदार दिखे तो उसमें पानी मिल
        रहा है — हेड गैसकेट की खराबी का बड़ा संकेत।</li>
      <li><strong>रिसाव:</strong> इंजन के नीचे और किनारों पर ताज़ा तेल या डीज़ल के निशान देखिए।
        ताज़ा धुला इंजन भी शक की बात है।</li>
      <li><strong>आवाज़:</strong> खटखटाहट या धातु के टकराने जैसी आवाज़ — मिस्त्री को दिखाए बिना
        न खरीदें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- HYDRAULIC, CLUTCH, GEAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">⚙️</span>
      <h2>हाइड्रोलिक, क्लच, गियर और PTO</h2>
    </div>
    <ul>
      <li><strong>लिफ्ट पकड़ती है या नहीं:</strong> कोई भारी औज़ार उठाकर इंजन बंद कर दीजिए और
        दस मिनट देखिए। औज़ार धीरे-धीरे नीचे आए तो हाइड्रोलिक सील या पंप कमज़ोर है।</li>
      <li><strong>क्लच:</strong> क्लच पेडल बहुत ऊपर जाकर पकड़े, या गियर डालते समय किरकिराहट हो,
        तो क्लच प्लेट घिसी है।</li>
      <li><strong>गियर:</strong> हर गियर में चलाकर देखिए — गियर अपने-आप निकले या भारी आवाज़ करे,
        तो गियरबॉक्स की मरम्मत लगेगी।</li>
      <li><strong>PTO:</strong> PTO चालू करके देखिए कि शाफ़्ट बिना झटके घूमता है, और बंद करने पर
        रुक जाता है।</li>
      <li><strong>ब्रेक:</strong> दोनों ब्रेक अलग-अलग और साथ में — ट्रैक्टर एक तरफ़ न खिंचे।</li>
      <li><strong>स्टीयरिंग:</strong> बहुत ज़्यादा ढीलापन (प्ले) हो तो आगे के एक्सल या स्टीयरिंग
        जोड़ों में घिसाई है।</li>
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

  <!-- BODY, TYRES, METER -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🔍</span>
      <h2>चेसिस, टायर और घंटा-मीटर — अच्छा बनाम खराब</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>क्या देखें</th><th>✅ ठीक</th><th>❌ खतरे का संकेत</th></tr></thead>
      <tbody>
        <tr><td>चेसिस / इंजन-गियरबॉक्स का जोड़</td><td class="healthy">साफ़ धातु, कोई दरार नहीं</td><td class="diseased">वेल्डिंग के निशान, ताज़ा पेंट सिर्फ़ जोड़ पर</td></tr>
        <tr><td>पिछले टायर</td><td class="healthy">लग गहरे, दोनों बराबर घिसे</td><td class="diseased">किनारे कटे, साइडवॉल में दरारें, अलग-अलग घिसाई</td></tr>
        <tr><td>आगे के टायर</td><td class="healthy">बराबर घिसे</td><td class="diseased">एक तरफ़ ज़्यादा घिसे — एक्सल या अलाइनमेंट की खराबी</td></tr>
        <tr><td>घंटा-मीटर</td><td class="healthy">घंटे और ट्रैक्टर की हालत मेल खाते हैं</td><td class="diseased">कम घंटे, पर पेडल का रबर, सीट और स्टीयरिंग बुरी तरह घिसे</td></tr>
        <tr><td>बैटरी व वायरिंग</td><td class="healthy">साफ़ टर्मिनल, बँधी वायरिंग</td><td class="diseased">जुगाड़ से जोड़े तार, जले निशान</td></tr>
        <tr><td>सर्विस का रिकॉर्ड</td><td class="healthy">सर्विस बुक या वर्कशॉप के बिल</td><td class="diseased">"हमेशा घर पर ही सर्विस की" — कोई सबूत नहीं</td></tr>
      </tbody>
    </table>
    <div class="tip-box tip">
      <span class="tip-icon">🎯</span>
      <div class="tip-content">
        घंटा-मीटर बदला या घुमाया जा सकता है, इसलिए उस पर अकेले भरोसा न करें। पेडल, सीट,
        स्टीयरिंग और ड्रॉबार की घिसाई ट्रैक्टर की असली उम्र ज़्यादा ईमानदारी से बताती है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- TEST UNDER LOAD -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🧪</span>
      <h2>भार के साथ टेस्ट ड्राइव और मिस्त्री की राय</h2>
    </div>
    <ol>
      <li><strong>खाली नहीं, भरी ट्रॉली या औज़ार के साथ:</strong> कम से कम 15–20 मिनट चलाइए।
        इंजन गरम होने के बाद ही कई खराबियाँ सामने आती हैं।</li>
      <li><strong>तापमान की सुई:</strong> भार में चलते समय सुई लाल निशान की तरफ़ न भागे।</li>
      <li><strong>चढ़ाई पर:</strong> ढलान पर रुककर फिर चलाइए — क्लच फिसले नहीं।</li>
      <li><strong>अपने भरोसे का मिस्त्री:</strong> बेचने वाले के मिस्त्री से नहीं, अपने जानकार
        मिस्त्री से जाँच करवाइए। उसकी फ़ीस एक खराब सौदे से कहीं सस्ती है।</li>
      <li><strong>मरम्मत की लिस्ट और खर्च:</strong> मिस्त्री जो भी खराबी बताए, उसका अंदाज़ा खर्च
        लिखिए और उतनी रकम सौदे की कीमत से कम कराइए।</li>
    </ol>
  </section>

  <hr class="section-divider" />

  <!-- MISTAKES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚫</span>
      <h2>ये गलतियाँ कभी न करें</h2>
    </div>
    <ul>
      <li><strong>पूरी रकम पहले दे देना</strong> — ट्रांसफर के कागज़ों पर दस्तख़त और असली RC हाथ
        में आने के बाद ही पूरा भुगतान।</li>
      <li><strong>सिर्फ़ "फ़ाइल" या फ़ोटोकॉपी पर सौदा</strong> — असली RC देखे बिना नहीं।</li>
      <li><strong>गिरवी वाला ट्रैक्टर बिना NOC</strong> — बैंक का कर्ज़ ट्रैक्टर के साथ आपके सिर
        आ सकता है।</li>
      <li><strong>ट्रांसफर टालना</strong> — RC आपके नाम न होने तक हादसे, चालान या केस की
        ज़िम्मेदारी को लेकर उलझन बनी रहती है।</li>
      <li><strong>ताज़ा पेंट देखकर खुश होना</strong> — पेंट अक्सर वेल्डिंग और रिसाव छिपाता है।</li>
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
      <div class="tip-content">__MACHINE_GUIDE_NOTE__ कृषि मित्र पुराने ट्रैक्टर नहीं बेचता और किसी सौदे में बिचौलिया नहीं है।</div>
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
      तीन बातें याद रखिए: <strong>पहले कागज़, फिर मशीन</strong>; <strong>ठंडा इंजन और भार के साथ
      टेस्ट</strong>; और <strong>पूरी रकम ट्रांसफर के कागज़ों के बाद</strong>।
    </p>
    <p><strong>पुराने ट्रैक्टर में सस्ता वही है जिसकी कमियाँ आपको खरीदने से पहले पता हों।</strong></p>
  </section>
""".replace("__MACHINE_GUIDE_NOTE__", MACHINE_GUIDE_NOTE)

FAQS = [
    ("पुराना ट्रैक्टर खरीदते समय कौन से कागज़ देखें?",
     "सबसे ज़रूरी है <strong>असली RC</strong> — मालिक का नाम, इंजन और चेसिस नंबर ट्रैक्टर से मिलाएँ। साथ में चालू बीमा, गिरवी हो तो बैंक का NOC और फॉर्म 35, बकाया चालान की जाँच, और दूसरे राज्य का ट्रैक्टर हो तो फॉर्म 28 वाला NOC देखें।"),
    ("कैसे पता करें कि पुराना ट्रैक्टर बैंक में गिरवी तो नहीं?",
     "RC पर <strong>हाइपोथिकेशन (गिरवी) में बैंक या फ़ाइनेंस कंपनी का नाम</strong> लिखा होता है, और परिवहन विभाग के ऑनलाइन पोर्टल पर गाड़ी नंबर से भी विवरण दिखता है। गिरवी हो तो कर्ज़ चुकने का NOC और फॉर्म 35 लिए बिना सौदा न करें।"),
    ("पुराने ट्रैक्टर का इंजन कैसे चेक करें?",
     "<strong>ठंडा इंजन स्टार्ट करवाएँ</strong> — एक-दो बार में स्टार्ट हो, लगातार नीला या काला धुआँ न दे। ऑयल का ढक्कन खोलकर ब्लो-बाय देखें, डिपस्टिक पर तेल दूधिया न हो, और भार के साथ 15–20 मिनट चलाकर तापमान देखें।"),
    ("घंटा-मीटर पर भरोसा करें या नहीं?",
     "<strong>अकेले घंटा-मीटर पर भरोसा न करें</strong>, क्योंकि उसे बदला या घुमाया जा सकता है। पेडल का रबर, सीट, स्टीयरिंग और ड्रॉबार की घिसाई, और सर्विस के बिल ट्रैक्टर की असली उम्र ज़्यादा सही बताते हैं।"),
    ("हाइड्रोलिक लिफ्ट खराब है, कैसे पहचानें?",
     "कोई भारी औज़ार उठाकर <strong>इंजन बंद करें और दस मिनट देखें</strong> — औज़ार धीरे-धीरे नीचे आए तो हाइड्रोलिक सील या पंप कमज़ोर है। मरम्मत का खर्च मिस्त्री से पूछकर कीमत से कम कराएँ।"),
    ("पुराने ट्रैक्टर का पूरा पैसा कब दें?",
     "पूरा भुगतान <strong>RC ट्रांसफर के फॉर्म (29 और 30) पर दस्तख़त और असली RC हाथ में आने के बाद</strong> ही करें। लिखित खरीद-बिक्री पत्र में तारीख, रकम, इंजन-चेसिस नंबर और गवाह ज़रूर हों।"),
    ("इंजन या चेसिस नंबर RC से न मिले तो क्या करें?",
     "<strong>सौदा वहीं रोक दें।</strong> नंबर घिसा, दोबारा खोदा हुआ या RC से अलग हो तो ट्रैक्टर चोरी का या किसी केस में फँसा हो सकता है, और उसका RC आपके नाम ट्रांसफर नहीं होगा।"),
]

ARTICLE = {
    "slug": "purana-tractor-kharidne-se-pehle-janch",
    "date": "2026-12-10",
    "date_label": "दिसंबर 2026",
    "read_time": 8,
    "word_count": 1700,
    "lang": "hi",

    "section": "कृषि यंत्र",
    "cat_label": "जानकारी",
    "cat_query": "jankari",
    "breadcrumb_leaf": "पुराना ट्रैक्टर जाँच",

    "title": "पुराना ट्रैक्टर खरीदने से पहले 25 जाँच — इंजन, लिफ्ट, कागज़",
    "description": "सेकंड हैंड ट्रैक्टर: पहले असली RC, गिरवी का NOC (फॉर्म 35) और इंजन-चेसिस नंबर मिलाएँ; फिर ठंडा स्टार्ट, धुआँ, ब्लो-बाय, लिफ्ट और भार के साथ टेस्ट।",
    "keywords": "पुराना ट्रैक्टर खरीदने से पहले, सेकंड हैंड ट्रैक्टर कैसे चेक करें, purana tractor kaise check kare, second hand tractor checklist, used tractor inspection, ट्रैक्टर इंजन चेक, ट्रैक्टर RC गिरवी NOC",

    "og_title": "पुराना ट्रैक्टर खरीदने से पहले 25 जाँच | KrashiMitra.in",
    "og_desc": "पहले कागज़, फिर मशीन — इंजन, हाइड्रोलिक, टायर और RC की पूरी चेकलिस्ट।",

    "hero_image": ("images/articles/purana-tractor-kharidne-se-pehle-janch.webp",
                   "वर्कशॉप में खुले बोनट के साथ खड़ा एक ट्रैक्टर",
                   "मरम्मत वर्कशॉप में खुले बोनट वाला ट्रैक्टर — पुराना ट्रैक्टर लेने से पहले इंजन ऐसे ही खुलवाकर देखिए।"),

    "headline": "पुराना ट्रैक्टर खरीदने से पहले 25 जाँच — इंजन, हाइड्रोलिक, टायर और कागज़",
    "headline_en": "Checklist before buying a used tractor: engine, hydraulics, tyres and papers",
    "schema_desc": "सेकंड हैंड ट्रैक्टर खरीदने से पहले कागज़ (RC, गिरवी NOC, बीमा, चालान), इंजन, हाइड्रोलिक, क्लच-गियर, चेसिस, टायर और घंटा-मीटर की जाँच।",
    "schema_keywords": ["पुराना ट्रैक्टर", "सेकंड हैंड ट्रैक्टर", "ट्रैक्टर जाँच", "RC", "हाइपोथिकेशन"],

    "h1": "पुराना ट्रैक्टर खरीदने से पहले 25 जाँच",
    "h1_en": "Used tractor checklist &mdash; engine, hydraulics, tyres and papers",
    "share_title": "पुराना ट्रैक्टर खरीदने से पहले ये 25 जाँच ज़रूर करें",
    "hero_excerpt": "रंग-रोगन से छिपा टूटा चेसिस, घुमाया घंटा-मीटर, बैंक में गिरवी ट्रैक्टर — सेकंड हैंड सौदे में यही ठगी होती है। पहले कागज़, फिर मशीन।",
    "lede_h2": "एक नज़र में — सबसे ज़रूरी तीन जाँच",

    "badges": [("badge-disease", "🔍 सेकंड हैंड"),
               ("badge-season", "📄 पहले कागज़"),
               ("badge-location", "📍 पूरे भारत के लिए")],

    "quick_facts": [("danger", "📄", "असली RC", "इंजन-चेसिस नंबर मिलाएँ"),
                    ("warn", "❄️", "ठंडा इंजन", "स्टार्ट, धुआँ और ब्लो-बाय"),
                    ("", "💰", "बाद में", "पूरी रकम ट्रांसफर के कागज़ों के बाद")],

    "body": BODY,
    "faqs": FAQS,
    "bhav_links": [],

    "card": {
        "emoji": "🔍",
        "bg": "#fef2f2",
        "accent": "#b91c1c",
        "tag": "ट्रैक्टर गाइड",
        "tag_bg": "#fee2e2",
        "tag_color": "#b91c1c",
        "title": "पुराना ट्रैक्टर खरीदने से पहले 25 जाँच",
        "cats": "jankari",
        "keywords": "पुराना सेकंड हैंड ट्रैक्टर used tractor second hand जाँच चेक इंजन धुआँ हाइड्रोलिक RC गिरवी NOC फॉर्म 35 घंटा मीटर",
    },

    "related": [
        (f"{SITE}/articles/tractor-kitne-hp-ka-le", "#b91c1c", "🚜", "ट्रैक्टर · गाइड",
         "कितने HP का ट्रैक्टर लें? औज़ार के हिसाब से"),
        (f"{SITE}/articles/tractor-registration-rc-transfer", "#1d4ed8", "📄", "ट्रैक्टर · RTO",
         "ट्रैक्टर रजिस्ट्रेशन और RC ट्रांसफर — फॉर्म और कागज़"),
        (f"{SITE}/articles/tractor-servicing-dekhbhal", "#0f766e", "🛠️", "ट्रैक्टर · देखभाल",
         "ट्रैक्टर की सर्विसिंग और रोज़ की देखभाल"),
        (f"{SITE}/rental/tractor", "#1b7a3d", "⚙️", "मशीन · किराया",
         "ट्रैक्टर किराया — अनुमानित रेट और क्या पूछें"),
    ],
}
