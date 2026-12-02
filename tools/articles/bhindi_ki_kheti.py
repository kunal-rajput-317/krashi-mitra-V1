# -*- coding: utf-8 -*-
# Bhindi ki kheti — okra cultivation guide (spring Feb–Mar + rainy Jun–Jul).
# The disease page bhindi-pila-mozek covers yellow vein mosaic in depth; this
# page covers the crop and links there for the virus.
#
# Source (checked 1 Dec 2026): PAU Package of Practices for Cultivation of
# Vegetables (pp_veg.pdf), chapter "18. OKRA":
#   • seeds fail to germinate below 20 °C, optimum 29 °C; sandy loam to loam,
#     pH 6.0–6.8.
#   • Punjab Suhawani (2017) YVM tolerant, 49 q/acre; Punjab-8 (1995) YVMV
#     resistant, tolerant to jassid and borer, 55 q/acre, Feb–Mar and Jun–Jul;
#     Punjab-7 (1986) 45 q/acre; Punjab Padmini (1982) first picking in 60
#     days, 45 q/acre.
#   • spring sowing Feb–Mar in the north Indian plains, rainy Jun–Jul; seed
#     for one acre: 15–18 kg up to 15 Feb, 8–10 kg in March, 4–6 kg in Jun–Jul; soak
#     24 h; ridges in Feb–Mar, flat in Jun–Jul; 45 × 15 cm, wider when late.
#   • half N at sowing, rest after first picking (amount not printed here).
#   • 3–4 hoeings, first at two weeks, then fortnightly.
#   • first irrigation 4–5 days after sowing, then every 10–12 days, 10–12 in
#     all, fewer in the rains.
#   • ready in about 45–50 days; pick tender (~10 cm); 10–12 pickings.
#   • jassid May–Sept, ETL 4 nymphs/leaf; whitefly July–Sept, weeds on bunds,
#     avoid synthetic pyrethroids (resurgence); spotted bollworm May–Sept, ETL
#     1 % infested fruit; pick all fruit before spraying; waiting period.
# Varieties Kashi Pragati / Arka Anamika / Parbhani Kranti are the ones the
# existing bhindi-pila-mozek page already names. Seed amounts are written as
# "एक एकड़ में … किलो बीज" (a seed rate, not a dose — ARTICLE-TEMPLATE.md).
# No pesticide or fertiliser dose (LEGAL_RULES §2).

SITE = "https://krashimitra.in"

BODY = r"""
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📖</span>
      <h2>भूमिका</h2>
    </div>
    <p>
      <strong>भिंडी</strong> जल्दी कमाई देने वाली सब्ज़ी है। पंजाब कृषि विश्वविद्यालय (PAU) के अनुसार फ़सल बुवाई के
      <strong>लगभग 45–50 दिन में तुड़ाई</strong> के लिए तैयार हो जाती है, और एक मौसम में 10–12 तुड़ाइयाँ होती हैं। उत्तर भारत में
      गर्मी की भिंडी <strong>फरवरी–मार्च</strong> में और बरसात की <strong>जून–जुलाई</strong> में बोई जाती है।
    </p>
    <p>
      फरवरी की भिंडी में सबसे आम नुकसान बीज के न उगने का होता है, और उसकी वजह ठंडी मिट्टी है। PAU के अनुसार
      <strong>20°C से कम तापमान पर भिंडी का बीज नहीं उगता</strong>, और 29°C सबसे अच्छा है। यानी जल्दी बोने की होड़ में ठंडी ज़मीन में
      डाला बीज बेकार जाता है। इस लेख में किस्म, बुवाई का समय, बीज, दूरी, सिंचाई, तुड़ाई और कीटों की पहचान तक सब कुछ है।
    </p>
  </section>

  <hr class="section-divider" />

  <div class="ad-slot leaderboard" aria-label="विज्ञापन">
    <div class="ad-slot-label">विज्ञापन</div>
    <div class="ad-slot-inner">
      <div class="km-ad-slot" data-slot="3367685932" data-format="auto"></div>
    </div>
  </div>

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌡️</span>
      <h2>मौसम और मिट्टी</h2>
    </div>
    <ul>
      <li><strong>गर्म मौसम की फ़सल:</strong> भिंडी को लंबा, गर्म और कुछ नमी वाला मौसम चाहिए। बरसात में पौधे की बढ़वार गर्मी की
        फ़सल से ज़्यादा तेज़ होती है।</li>
      <li><strong>बीज कब उगता है:</strong> PAU के अनुसार 20°C से कम पर बीज नहीं उगता, और 29°C सबसे अच्छा है। फरवरी में बुवाई से
        पहले मौसम देखें; अगर रातें अभी बहुत ठंडी हैं, तो कुछ दिन रुकना बीज बचाता है।</li>
      <li><strong>मिट्टी:</strong> भिंडी हर तरह की मिट्टी में हो जाती है, बशर्ते मिट्टी भुरभुरी हो। सबसे अच्छी उपज हल्की बलुई दोमट से
        दोमट मिट्टी में मिलती है। PAU के अनुसार हल्की अम्लीय मिट्टी (pH 6.0–6.8) भी चल जाती है।</li>
      <li><strong>पानी का निकास:</strong> बरसात की फ़सल में खेत में पानी न रुके, नहीं तो जड़ें गलती हैं और पौधे पीले पड़ते हैं।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌱</span>
      <h2>भिंडी की उन्नत किस्में</h2>
    </div>
    <p>
      भिंडी में किस्म चुनने की सबसे ज़रूरी बात है <strong>पीला शिरा मोज़ेक (येलो वेन मोज़ेक) वायरस</strong> के प्रति सहनशीलता।
      यह वायरस सफ़ेद मक्खी से फैलता है, और एक बार लग जाए तो कोई दवा इसे ठीक नहीं करती।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>किस्म</th><th>ख़ासियत</th><th>औसत उपज (PAU)</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>पंजाब सुहावनी</strong> (2017)</td><td>गहरी हरी, कोमल, पाँच धारी वाली फली; पीला शिरा मोज़ेक के प्रति सहनशील</td><td>एक एकड़ से लगभग 49 क्विंटल</td></tr>
        <tr><td><strong>पंजाब-8</strong></td><td>पतली, लंबी, गहरी हरी फली; पीला शिरा मोज़ेक के प्रति रोधी, तेला और छेदक कीट के प्रति सहनशील; फरवरी–मार्च और जून–जुलाई दोनों बुवाई के लिए</td><td>एक एकड़ से लगभग 55 क्विंटल</td></tr>
        <tr><td><strong>पंजाब-7</strong></td><td>मध्यम लंबी, हरी, कोमल फली; पीला शिरा मोज़ेक के प्रति रोधी; दोनों मौसम के लिए</td><td>एक एकड़ से लगभग 45 क्विंटल</td></tr>
        <tr><td><strong>पंजाब पद्मिनी</strong></td><td>पहली तुड़ाई लगभग 60 दिन में; फली देर तक कोमल रहती है</td><td>एक एकड़ से लगभग 45 क्विंटल</td></tr>
        <tr><td><strong>काशी प्रगति, अर्का अनामिका, परभणी क्रांति</strong></td><td>पीला शिरा मोज़ेक के प्रति सहनशील मानी जाने वाली दूसरी प्रचलित किस्में</td><td>राज्य व मौसम के अनुसार</td></tr>
      </tbody>
    </table>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        किस्म अपने राज्य के कृषि विश्वविद्यालय या KVK की सिफ़ारिश से चुनें, और बीज हमेशा बिल वाली, भरोसेमंद दुकान से लें। पीला शिरा
        मोज़ेक की पहचान, सहनशील किस्मों और बचाव की पूरी जानकारी
        <a href="/articles/bhindi-pila-mozek">भिंडी में पीला मोज़ेक रोग</a> में है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📅</span>
      <h2>बुवाई — समय, बीज और दूरी</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>बात</th><th>गर्मी की फ़सल (फरवरी–मार्च)</th><th>बरसात की फ़सल (जून–जुलाई)</th></tr></thead>
      <tbody>
        <tr><td>बीज कितना</td><td>15 फरवरी तक की बुवाई में एक एकड़ में 15–18 किलो बीज; मार्च की बुवाई में 8–10 किलो</td><td>एक एकड़ में 4–6 किलो बीज</td></tr>
        <tr><td>कैसे बोएँ</td><td>मेड़ों पर</td><td>समतल खेत में</td></tr>
        <tr><td>दूरी</td><td colspan="2">कतार से कतार 45 सेमी, पौधे से पौधे 15 सेमी; देर से बुवाई में दूरी थोड़ी बढ़ाएँ</td></tr>
        <tr><td>बीज की तैयारी</td><td colspan="2">बुवाई से पहले बीज को 24 घंटे पानी में भिगोएँ</td></tr>
      </tbody>
    </table>
    <div class="tip-box tip">
      <span class="tip-icon">🌡️</span>
      <div class="tip-content">
        <strong>फरवरी में बीज ज़्यादा क्यों लगता है?</strong> ठंडी मिट्टी में बहुत से बीज नहीं उगते, इसलिए PAU जल्दी बुवाई में बीज
        ज़्यादा रखने को कहता है। मार्च में मिट्टी गर्म होती है, अंकुरण अच्छा होता है, तो कम बीज से काम चल जाता है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <div class="ad-slot responsive" aria-label="विज्ञापन">
    <div class="ad-slot-label">विज्ञापन</div>
    <div class="ad-slot-inner">
      <div class="km-ad-slot" data-slot="4489195916" data-format="auto"></div>
    </div>
  </div>

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">💧</span>
      <h2>खाद, निराई और सिंचाई</h2>
    </div>
    <ul>
      <li><strong>गोबर की खाद:</strong> बुवाई से पहले अच्छी सड़ी गोबर की खाद मिट्टी में मिलाएँ।</li>
      <li><strong>नाइट्रोजन कब:</strong> PAU के अनुसार आधी नाइट्रोजन बुवाई के समय और बाकी पहली तुड़ाई के बाद दें। कितनी खाद
        देनी है, यह अपने मृदा स्वास्थ्य कार्ड या KVK से तय करें।</li>
      <li><strong>निराई-गुड़ाई:</strong> 3–4 बार गुड़ाई करें। पहली गुड़ाई तब करें जब पौधे दो हफ़्ते के हों, और फिर हर 15 दिन पर।</li>
      <li><strong>पहली सिंचाई:</strong> बुवाई उचित नमी में करें, और पहली सिंचाई बुवाई के 4–5 दिन बाद।</li>
      <li><strong>बाद की सिंचाई:</strong> हर 10–12 दिन पर। गर्मी की फ़सल में कुल 10–12 सिंचाइयाँ लगती हैं, जबकि बरसात में कम।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🧺</span>
      <h2>तुड़ाई — कोमल भिंडी ही दाम पाती है</h2>
    </div>
    <p>
      भिंडी का भाव उसकी कोमलता पर टिका है। PAU के अनुसार फली <strong>लगभग 10 सेमी लंबी और कोमल</strong> हो तभी तोड़ें। एक-दो दिन की
      देरी से फली सख़्त और रेशेदार हो जाती है, और ऐसी भिंडी मंडी में कम भाव पाती है।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>पहचान</th><th>✅ सही समय पर तोड़ी भिंडी</th><th>❌ देर से तोड़ी भिंडी</th></tr>
      </thead>
      <tbody>
        <tr><td>लंबाई</td><td class="healthy">लगभग 10 सेमी</td><td class="diseased">बहुत लंबी, मोटी</td></tr>
        <tr><td>नोक</td><td class="healthy">मोड़ने पर आसानी से टूटती है</td><td class="diseased">मुड़ जाती है, टूटती नहीं</td></tr>
        <tr><td>रंग और चमक</td><td class="healthy">चमकदार हरा</td><td class="diseased">फीका, कहीं-कहीं पीला</td></tr>
        <tr><td>गूदा और बीज</td><td class="healthy">मुलायम, बीज छोटे</td><td class="diseased">रेशेदार, बीज सख़्त</td></tr>
        <tr><td>पौधे पर असर</td><td class="healthy">नई फलियाँ लगातार बनती हैं</td><td class="diseased">पौधे की ताक़त बीज बनाने में जाती है, नई फलियाँ कम</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>कब से:</strong> बुवाई के लगभग 45–50 दिन बाद, किस्म और मौसम के अनुसार।</li>
      <li><strong>कितनी बार:</strong> चोटी के मौसम में बार-बार तुड़ाई करनी पड़ती है; पूरे मौसम में 10–12 तुड़ाइयाँ होती हैं।</li>
      <li><strong>कब तोड़ें:</strong> सुबह या शाम की ठंडक में तोड़ें और छाँव में रखें, ताकि फलियाँ मुरझाएँ नहीं।</li>
      <li><strong>भाव:</strong> भिंडी का भाव रोज़ बदलता है। आज का भाव <a href="/bhav/bhindi-ladies-finger">भिंडी का मंडी भाव</a> पर देखें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🐛</span>
      <h2>कीट — तेला, सफ़ेद मक्खी और फल छेदक</h2>
    </div>
    <p>
      PAU हर कीट के लिए एक <strong>आर्थिक हानि स्तर</strong> बताता है, यानी वह गिनती जिसके बाद ही दवा का ख़र्च फ़ायदे का सौदा बनता है।
      इससे पहले छिड़काव पैसे और फ़सल दोनों की बर्बादी है।
    </p>
    <table class="article-table">
      <thead><tr><th>कीट</th><th>कब ज़्यादा</th><th>पहचान</th><th>दवा कब सोचें (PAU)</th></tr></thead>
      <tbody>
        <tr><td><strong>तेला (जैसिड)</strong></td><td>मई–सितंबर</td><td>पत्ती किनारों से पीली होकर मुड़ती है, फिर कांसे जैसी होकर झड़ती है; पत्ती के नीचे हरे कीट</td><td>जब पत्ती पर औसतन 4 शिशु कीट दिखें</td></tr>
        <tr><td><strong>सफ़ेद मक्खी</strong></td><td>जुलाई–सितंबर</td><td>पत्ती चिपचिपी, फिर काली फफूंद; यही कीट पीला शिरा मोज़ेक फैलाता है</td><td>लगातार निगरानी; मेड़ और नालियों के खरपतवार साफ़ रखें</td></tr>
        <tr><td><strong>चित्तीदार फल छेदक</strong></td><td>मई–सितंबर</td><td>कोंपल लटककर सूखती है, फलियों में छेद</td><td>जब 1% फलियों में छेद मिलें</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>कैसे गिनें:</strong> PAU के अनुसार एक एकड़ के चारों हिस्सों से 10–10 पौधे बेतरतीब चुनें, और तेले के लिए हर पौधे की ऊपर,
        बीच और नीचे की एक-एक पत्ती देखें।</li>
      <li><strong>छेदक वाली कोंपल और फली तोड़ें:</strong> लटकी, सूखती कोंपलें और छेद वाली फलियाँ तोड़कर खेत से दूर नष्ट करें।</li>
      <li><strong>खरपतवार:</strong> मेड़, ख़ाली ज़मीन, सड़क किनारे और सिंचाई की नालियों के खरपतवार सफ़ेद मक्खी के घर हैं।
        इन्हें साफ़ रखें।</li>
      <li><strong>गलत दवा से सफ़ेद मक्खी बढ़ती है:</strong> PAU सफ़ेद मक्खी वाली भिंडी में सिंथेटिक पाइरेथ्रॉइड समूह की दवाओं से बचने
        को कहता है, क्योंकि उनके बाद यह कीट और तेज़ी से बढ़ता है।</li>
      <li><strong>नीम आधारित उपाय:</strong> PAU तेले और सफ़ेद मक्खी के लिए नीम आधारित दवा को भी विकल्प के रूप में रखता है।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        <strong>भिंडी रोज़ तोड़ी जाने वाली सब्ज़ी है।</strong> छिड़काव से पहले सारी तैयार फलियाँ तोड़ लें, और दवा के लेबल पर लिखी
        प्रतीक्षा अवधि पूरी होने से पहले अगली तुड़ाई न करें। कौन सी दवा, कितनी मात्रा और कब, यह दवा के पैक पर छपे लेबल से लें या अपने
        KVK / कृषि विभाग से पूछें। बीज वाली फ़सल के लिए बताई गई दवा सब्ज़ी वाली भिंडी पर कभी न डालें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚫</span>
      <h2>ये गलतियाँ कभी न करें</h2>
    </div>
    <ul>
      <li><strong>बहुत ठंडी मिट्टी में बुवाई</strong> — 20°C से कम पर बीज नहीं उगता, बीज और मेहनत दोनों बेकार।</li>
      <li><strong>बिना भिगोए बीज बोना</strong> — भिंडी का बीज सख़्त होता है; 24 घंटे भिगोने से अंकुरण सुधरता है।</li>
      <li><strong>पीला शिरा मोज़ेक वाले पौधे छोड़ देना</strong> — रोगी पौधा उखाड़ें, वरना सफ़ेद मक्खी उसी से पूरे खेत में वायरस ले जाती है।</li>
      <li><strong>तुड़ाई में देरी</strong> — एक-दो दिन में फली रेशेदार होती है और भाव गिरता है।</li>
      <li><strong>तुड़ाई से ठीक पहले छिड़काव</strong> — लेबल की प्रतीक्षा अवधि का पालन किए बिना तोड़ी भिंडी सीधे थाली में पहुँचती है।</li>
      <li><strong>हर कीट दिखते ही दवा</strong> — आर्थिक हानि स्तर पहुँचने पर ही दवा सोचें, और पाइरेथ्रॉइड से सफ़ेद मक्खी न भड़काएँ।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>गर्मी की भिंडी का कैलेंडर (उत्तर भारत)</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>जनवरी</td><td>सहनशील किस्म का बीज ख़रीदें; खेत में गोबर की खाद डालकर जुताई; मेड़ें बनाने की तैयारी</td></tr>
        <tr><td>फरवरी (मध्य से)</td><td>मौसम गर्म होते ही मेड़ों पर बुवाई; बीज 24 घंटे भिगोएँ; 4–5 दिन बाद पहली सिंचाई</td></tr>
        <tr><td>मार्च</td><td>देर वाली बुवाई (कम बीज); पौधे दो हफ़्ते के हों तो पहली गुड़ाई; हर 10–12 दिन सिंचाई</td></tr>
        <tr><td>अप्रैल</td><td>पहली तुड़ाई (बुवाई के लगभग 45–50 दिन बाद); पहली तुड़ाई के बाद बाकी नाइट्रोजन; तेले की गिनती शुरू</td></tr>
        <tr><td>मई–जून</td><td>नियमित तुड़ाई; फल छेदक और तेले पर नज़र; रोगी पौधे उखाड़ें; बरसाती फ़सल की तैयारी</td></tr>
        <tr><td>जून–जुलाई</td><td>बरसात की फ़सल की समतल बुवाई; खेत में जल निकास</td></tr>
      </tbody>
    </table>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">✅</span>
      <h2>निष्कर्ष</h2>
    </div>
    <p>
      पहली बात: <strong>मिट्टी गर्म हो तभी बोएँ</strong>, और बीज 24 घंटे भिगोकर बोएँ। दूसरी बात: <strong>पीला शिरा मोज़ेक सहनशील
      किस्म</strong> चुनें और मेड़ों के खरपतवार साफ़ रखें। तीसरी बात: <strong>लगभग 10 सेमी की कोमल फली</strong> बार-बार तोड़ें; देर
      से तोड़ी भिंडी भाव भी खोती है और पौधे की ताक़त भी।
    </p>
    <p><strong>भिंडी में कमाई तुड़ाई की नियमितता से होती है — कोमल फली, समय पर, हर बार।</strong></p>
  </section>
"""

FAQS = [
    ("भिंडी कितने दिन में तैयार होती है?",
     "PAU के अनुसार भिंडी बुवाई के <strong>लगभग 45–50 दिन में</strong> तुड़ाई के लिए तैयार हो जाती है, किस्म और मौसम के अनुसार। पंजाब पद्मिनी में पहली तुड़ाई लगभग 60 दिन में होती है। पूरे मौसम में 10–12 तुड़ाइयाँ होती हैं।"),
    ("भिंडी की बुवाई कब करें?",
     "उत्तर भारत के मैदानों में गर्मी की भिंडी <strong>फरवरी–मार्च</strong> में और बरसात की भिंडी <strong>जून–जुलाई</strong> में बोई जाती है (PAU)। फरवरी में मिट्टी गर्म होने का इंतज़ार करें, क्योंकि 20°C से कम तापमान पर बीज नहीं उगता।"),
    ("एक एकड़ में भिंडी का कितना बीज लगता है?",
     "PAU के अनुसार 15 फरवरी तक की बुवाई में <strong>एक एकड़ में 15–18 किलो बीज</strong>, मार्च की बुवाई में 8–10 किलो, और जून–जुलाई में 4–6 किलो बीज लगता है। ठंड में अंकुरण कम होता है, इसलिए जल्दी बुवाई में बीज ज़्यादा रखा जाता है। बीज बुवाई से पहले 24 घंटे पानी में भिगोएँ।"),
    ("भिंडी के पौधों की दूरी कितनी रखें?",
     "PAU के अनुसार भिंडी में <strong>कतार से कतार 45 सेमी और पौधे से पौधे 15 सेमी</strong> की दूरी रखें। देर से बुवाई में दूरी थोड़ी बढ़ा दें। गर्मी की फ़सल मेड़ों पर और बरसात की फ़सल समतल खेत में बोई जाती है।"),
    ("भिंडी की सबसे अच्छी किस्म कौन सी है?",
     "PAU की <strong>पंजाब-8</strong> (एक एकड़ से लगभग 55 क्विंटल, पीला शिरा मोज़ेक रोधी) और <strong>पंजाब सुहावनी</strong> (लगभग 49 क्विंटल, मोज़ेक सहनशील) अच्छी किस्में हैं। काशी प्रगति, अर्का अनामिका और परभणी क्रांति भी प्रचलित सहनशील किस्में हैं। अपने राज्य के लिए KVK से पूछकर चुनें।"),
    ("भिंडी में पानी कब-कब देना चाहिए?",
     "PAU के अनुसार पहली सिंचाई <strong>बुवाई के 4–5 दिन बाद</strong> करें, और उसके बाद हर 10–12 दिन पर। गर्मी की फ़सल में कुल 10–12 सिंचाइयाँ लगती हैं, जबकि बरसात की फ़सल में बहुत कम।"),
    ("भिंडी की तुड़ाई कब करनी चाहिए?",
     "भिंडी की फली <strong>लगभग 10 सेमी लंबी और कोमल</strong> हो तभी तोड़ें (PAU)। नोक मोड़ने पर आसानी से टूट जाए, तो फली सही है। देर से तोड़ी फली रेशेदार होती है, भाव कम पाती है और पौधे की नई फलियाँ भी घटाती है।"),
    ("भिंडी में तेला (जैसिड) की दवा कब डालें?",
     "PAU के अनुसार तेले की दवा तभी सोचें जब <strong>पत्ती पर औसतन 4 शिशु कीट</strong> दिखें, यानी आर्थिक हानि स्तर पार हो। छिड़काव से पहले सारी तैयार फलियाँ तोड़ लें। कौन सी दवा और कितनी मात्रा, यह दवा के लेबल या KVK से लें, और प्रतीक्षा अवधि का पालन करें।"),
]

ARTICLE = {
    "slug": "bhindi-ki-kheti",
    "date": "2026-12-01",
    "date_label": "दिसंबर 2026",
    "read_time": 10,
    "word_count": 2300,
    "lang": "hi",

    "section": "सब्ज़ी",
    "cat_label": "सब्ज़ी",
    "cat_query": "sabji",
    "breadcrumb_leaf": "भिंडी की खेती",

    "title": "भिंडी की खेती — बुवाई का समय, बीज, दूरी और 45–50 दिन में तुड़ाई",
    "description": "भिंडी 45–50 दिन में तुड़ाई देती है (PAU)। गर्मी की बुवाई फरवरी–मार्च, बरसात की जून–जुलाई; 45×15 सेमी दूरी; पंजाब-8, सुहावनी किस्में।",
    "keywords": "भिंडी की खेती, bhindi ki kheti, okra farming hindi, भिंडी की बुवाई कब करें, भिंडी का बीज एक एकड़ में कितना, भिंडी की उन्नत किस्में, पंजाब 8 भिंडी, भिंडी कितने दिन में तैयार होती है, bhindi ki kheti kab kare, गर्मी की भिंडी, भिंडी में तेला",

    "og_title": "भिंडी की खेती — बुवाई का समय, बीज, दूरी, सिंचाई और तुड़ाई | KrashiMitra.in",
    "og_desc": "20°C से कम पर भिंडी का बीज नहीं उगता। सही समय, सहनशील किस्म, 10 सेमी की कोमल तुड़ाई — PAU की सलाह।",

    "hero_image": ("images/articles/bhindi-ki-kheti.webp",
                   "भिंडी के पौधे के तने पर लगी कोमल हरी फली और ऊपर नई कली",
                   "भिंडी के पौधे पर लगी कोमल फली — यही वह अवस्था है जब फली तोड़ने पर सबसे अच्छा भाव मिलता है।"),

    "headline": "भिंडी की खेती — किस्में, बुवाई का समय, बीज की मात्रा, दूरी, खाद-सिंचाई, तुड़ाई और कीटों का आर्थिक हानि स्तर",
    "headline_en": "Okra (Bhindi) Farming — Varieties, Sowing Time, Seed Rate, Spacing, Irrigation, Harvest and Pest Thresholds",
    "schema_desc": "भिंडी की खेती की पूरी जानकारी: मौसम और मिट्टी, पंजाब सुहावनी-पंजाब-8-पंजाब-7-पद्मिनी जैसी किस्में, फरवरी–मार्च और जून–जुलाई बुवाई, मौसम के अनुसार बीज, 45×15 सेमी दूरी, सिंचाई, 45–50 दिन में तुड़ाई, कोमल फली की पहचान, तेला-सफ़ेद मक्खी-फल छेदक का आर्थिक हानि स्तर — PAU की सलाह पर आधारित।",
    "schema_keywords": ["भिंडी की खेती", "okra farming India", "भिंडी बुवाई का समय", "पंजाब 8 भिंडी", "भिंडी तुड़ाई"],

    "h1": "भिंडी की खेती कैसे करें",
    "h1_en": "Okra Farming — Sowing, Seed, Spacing, Irrigation and Harvest",
    "share_title": "भिंडी की खेती — बुवाई का समय, बीज, दूरी और तुड़ाई",
    "hero_excerpt": "भिंडी 45–50 दिन में कमाई शुरू कर देती है। पर फरवरी की ठंडी मिट्टी में बीज नहीं उगता, और देर से तोड़ी फली भाव खो देती है — दोनों गलतियाँ सबसे आम हैं।",
    "lede_h2": "भिंडी — एक नज़र में",

    "badges": [("badge-season", "🗓️ बुवाई: फरवरी–मार्च, जून–जुलाई"),
               ("badge-location", "📍 उत्तर भारत"),
               ("badge-disease", "🦟 सफ़ेद मक्खी")],

    "quick_facts": [("", "⏱️", "45–50 दिन", "बुवाई से पहली तुड़ाई (PAU)"),
                    ("warn", "🌡️", "20°C से ऊपर", "तभी बीज उगता है"),
                    ("danger", "📏", "10 सेमी", "कोमल फली की तुड़ाई")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("bhindi-ladies-finger", "भिंडी का भाव"), ("tomato", "टमाटर का भाव"),
                   ("green-chilli", "हरी मिर्च का भाव")],

    "card": {
        "emoji": "🫛",
        "bg": "#f0fdf4",
        "accent": "#16a34a",
        "tag": "सब्ज़ी · भिंडी",
        "tag_bg": "#dcfce7",
        "tag_color": "#166534",
        "title": "भिंडी की खेती — बुवाई का समय, बीज, दूरी और तुड़ाई",
        "cats": "sabji",
        "keywords": "भिंडी bhindi okra ladies finger खेती kheti बुवाई बीज दूरी पंजाब 8 सुहावनी पद्मिनी काशी प्रगति सिंचाई तुड़ाई तेला जैसिड सफ़ेद मक्खी फल छेदक गर्मी बरसात",
    },

    "related": [
        (f"{SITE}/articles/bhindi-pila-mozek", "#ca8a04", "🦠", "भिंडी · रोग",
         "भिंडी में पीला मोज़ेक — असली कारण और बचाव"),
        (f"{SITE}/articles/tamatar-ki-kheti", "#dc2626", "🍅", "सब्ज़ी · टमाटर",
         "टमाटर की खेती"),
        (f"{SITE}/articles/baingan-tana-phal-chhedak", "#7c3aed", "🍆", "सब्ज़ी · कीट",
         "बैंगन में तना और फल छेदक"),
        (f"{SITE}/articles/december-me-kaun-si-sabji-lagaye", "#15803d", "🥬", "सब्ज़ी · मौसम",
         "दिसंबर में कौन सी सब्ज़ी लगाएँ"),
        (f"{SITE}/bhav/bhindi-ladies-finger", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "भिंडी का आज का मंडी भाव"),
        (f"{SITE}/chat", "#2e7d32", "🤖", "AI · सहायता",
         "पत्ती की फोटो भेजें — AI से पहचान"),
    ],
}
