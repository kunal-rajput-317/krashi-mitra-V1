# -*- coding: utf-8 -*-
# ============================================================
# गर्मी की मूंग (जायद मूंग) — बुवाई का समय, किस्में, सिंचाई, पीला मोज़ेक, तुड़ाई
#
# Why this topic (22 Dec 2026): summer moong is sown from mid-March to
# 10 April, on land that mustard, potato and pea leave empty. Farmers buy seed
# in Feb–March. ZERO moong page on the site while /bhav/green-gram-moong-whole
# exists. Written while three other sessions wrote mentha, kheera, surajmukhi.
#
# Sources, read 22 Dec 2026:
#   · Indian Farming 73(11), Nov 2023, KVK Ujwa (Delhi): sow in the second
#     fortnight of March, avoid after 10 April in Delhi, Haryana and UP; rows
#     30 cm, plants 10 cm, depth 4–5 cm; seed 25 kg a hectare; pre-sowing
#     irrigation plus 3–4; flowering and early pod fill are the critical
#     stages; weeds matter most at 20–25 days; soil pH 6.3–7.2; state-wise
#     variety list and variety table; farm yield 8–12 q a hectare; demo 9.2
#     against 7.5 q.
#   · Indian Farming 75(10), Oct 2025, ICAR-IIPR Kanpur: Virat 52–56 days,
#     Shikha 65–70 days; first irrigation 20–25 days after sowing, then every
#     10–15 days; Hamirpur and Kanpur Dehat demos 12.12–16.72 q a hectare
#     against 9.75–11.14 q.
#   · Indian Farming 75(6), June 2025, KVK Sawai Madhopur: seed 20 kg a
#     hectare; demo average 5.64 q against 4.27 q a hectare.
#   · MSP 2026-27: moong Rs 8,780 a quintal (Cabinet press note, 13 May 2026).
#   · MP: minister's appeal to cut weedicide use on summer moong (Akashvani,
#     11 Mar 2025); state refused MSP purchase citing weedicide (Free Press
#     Journal, June 2025); 2026 purchase share raised from 25% to 60% of a
#     farmer's crop (Navbharat Live, 30 Jul 2026).
#   · Ploughing the plants in after picking can save about a third of the
#     nitrogen for rice: Indian Farming, Oct 2020 (Punjab).
# Left out: the sources print seed-treatment, fertiliser and spray amounts. No
# chemical is named here and no dose printed (LEGAL_RULES §2). Yields are demo
# or average figures and labelled so; no income is promised (§3).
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
      सरसों, आलू और मटर कटने के बाद खेत अक्सर जून तक खाली पड़ा रहता है। <strong>गर्मी की मूंग</strong> (जायद मूंग,
      ग्रीष्मकालीन मूंग) इसी खाली समय की फसल है: <strong>55 से 70 दिन</strong> में तैयार, और धान की रोपाई से पहले खेत फिर खाली।
      दलहन होने से यह ज़मीन में नाइट्रोजन भी जोड़ती है।
    </p>
    <p>
      इस फसल में सबसे महँगी गलती <strong>देर से बुवाई</strong> है। देर की मूंग में फूल तेज़ लू में आते हैं और पकी फलियाँ मानसून की
      पहली बारिश में भीगती हैं। इसलिए यह लेख तारीख से शुरू होता है, फिर किस्म, पानी, पीला मोज़ेक और तुड़ाई पर आता है।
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

  <!-- SOWING TIME -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>गर्मी की मूंग कब बोएँ?</h2>
    </div>
    <p>
      कृषि विज्ञान केंद्र, दिल्ली के अनुसार सबसे अच्छा समय <strong>मार्च का दूसरा पखवाड़ा</strong> (16 से 31 मार्च) है। दिल्ली, हरियाणा और
      उत्तर प्रदेश में <strong>10 अप्रैल के बाद बुवाई से बचने</strong> की सलाह है।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>खेत कब खाली हुआ</th><th>क्या करें</th></tr>
      </thead>
      <tbody>
        <tr><td>फ़रवरी – मार्च (आलू, मटर, सरसों के बाद)</td><td class="healthy">सबसे अच्छा मौका। पलेवा करके मार्च के दूसरे पखवाड़े में बोएँ</td></tr>
        <tr><td>अप्रैल के पहले हफ़्ते तक (अगेता गेहूं)</td><td class="healthy">कम दिन वाली किस्म लें और कटाई के तुरंत बाद बोएँ</td></tr>
        <tr><td>10 अप्रैल के बाद (पछेता गेहूं)</td><td class="diseased">दाने के लिए मूंग जोखिम भरी है। हरी खाद के लिए ढैंचा जैसे विकल्प पर अपने KVK से बात करें</td></tr>
      </tbody>
    </table>
    <div class="tip-box tip">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>उल्टा गिनकर तय करें:</strong> धान की रोपाई या बारिश की तारीख से 70 दिन पीछे गिनें। बुवाई उससे पहले नहीं हो सकती, तो कम दिन
        वाली किस्म चुनें या इस साल मूंग छोड़ दें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- SOIL -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌍</span>
      <h2>कौन सा खेत ठीक है?</h2>
    </div>
    <ul>
      <li><strong>मिट्टी:</strong> पानी निकलने वाली उपजाऊ बलुई दोमट सबसे अच्छी। pH 6.3 से 7.2 के बीच आदर्श माना गया है।</li>
      <li><strong>खारी ज़मीन में नहीं:</strong> मूंग नमक वाली ज़मीन नहीं सहती, पत्तियाँ पीली पड़ जाती हैं। ऐसे खेत के लिए <a href="/articles/usar-bhumi-sudhar-jipsam">ऊसर भूमि सुधार</a> पहले देखें।</li>
      <li><strong>पानी पक्का हो:</strong> गर्मी की मूंग सिंचाई वाली फसल है। पलेवा के अलावा 3-4 पानी का इंतज़ाम न हो, तो इसे न लगाएँ।</li>
      <li><strong>गर्मी सहती है, पर हद तक:</strong> मूंग लगभग 40 डिग्री तक का तापमान झेल लेती है। फूल के समय इससे ज़्यादा गर्मी या बारिश, दोनों से फलियाँ कम बनती हैं।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- VARIETIES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌱</span>
      <h2>गर्मी की मूंग की उन्नत किस्में</h2>
    </div>
    <p>
      गर्मी में किस्म चुनने के दो पैमाने हैं: <strong>कितने दिन में पकती है</strong> और <strong>पीला मोज़ेक सहती है या नहीं</strong>।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>किस्म</th><th>पकने के दिन</th><th>ख़ास बात</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>IPM 205-7 (विराट)</strong></td><td class="healthy">52–56</td><td>सबसे जल्दी तैयार; पीला मोज़ेक और चूर्णिल आसिता (पाउडरी मिल्ड्यू) प्रतिरोधी</td></tr>
        <tr><td><strong>PDM-139 (सम्राट)</strong></td><td class="healthy">55–60</td><td>पीला मोज़ेक प्रतिरोधी</td></tr>
        <tr><td><strong>HUM-16</strong></td><td class="healthy">55–60</td><td>पूर्वी मैदानी इलाके के लिए; पीला मोज़ेक प्रतिरोधी</td></tr>
        <tr><td><strong>MH-421</strong></td><td>60–65</td><td>पीला मोज़ेक प्रतिरोधी; फलियाँ चटककर नहीं झड़तीं</td></tr>
        <tr><td><strong>SML-668</strong></td><td>60–65</td><td>पंजाब और हरियाणा में अनुशंसित; पीला मोज़ेक सहनशील</td></tr>
        <tr><td><strong>IPM 410-3 (शिखा)</strong></td><td>65–70</td><td>थोड़ी लंबी, पर संभावित उपज विराट से ज़्यादा; रोग प्रतिरोधी</td></tr>
      </tbody>
    </table>
    <p><strong>राज्य के हिसाब से अनुशंसित किस्में</strong> (KVK दिल्ली की सूची, 2023):</p>
    <ul>
      <li><strong>उत्तर प्रदेश:</strong> IPM 02-3, IPM 2-14, HUM 2, HUM 12, HUM 16, पंत मूंग 5। कानपुर के दलहन संस्थान ने हमीरपुर और कानपुर देहात में शिखा और विराट के प्रदर्शन भी किए हैं।</li>
      <li><strong>बिहार:</strong> पूसा विशाल, HUM 16, HUM 2, पंत मूंग 5, TMB 37, सम्राट</li>
      <li><strong>मध्य प्रदेश:</strong> पूसा विशाल, सम्राट, HUM 2, HUM 12, पूसा 9531</li>
      <li><strong>हरियाणा और पंजाब:</strong> MH-421, SML 668, पूसा विशाल, सम्राट, IPM 02-3</li>
    </ul>
    <div class="tip-box info">
      <span class="tip-icon">ℹ️</span>
      <div class="tip-content">
        बीज <strong>प्रमाणित</strong> लें और बिल ज़रूर रखें। मार्च में माँग बढ़ने पर मनचाही किस्म नहीं मिलती, इसलिए फ़रवरी में ही राजकीय बीज
        भंडार, KVK या बीज निगम से पूछ लें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- SOWING METHOD -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚜</span>
      <h2>खेत की तैयारी, बीज और बुवाई</h2>
    </div>
    <ol>
      <li><strong>पलेवा:</strong> पहले सिंचाई करें, फिर ओट आने पर 2-3 जुताई और एक पाटा। सूखे खेत में बोया बीज एक साथ नहीं जमता।</li>
      <li><strong>बीज कितना:</strong> एक एकड़ में लगभग <strong>8 से 10 किलो</strong> बीज। गर्मी में पौधे छोटे रहते हैं, इसलिए बीज खरीफ़ की मूंग से ज़्यादा लगता है।</li>
      <li><strong>दूरी:</strong> कतार से कतार <strong>30 से.मी.</strong>, पौधे से पौधा 10 से.मी.।</li>
      <li><strong>गहराई:</strong> <strong>4–5 से.मी.</strong>, ताकि बीज नमी में बैठे।</li>
      <li><strong>राइज़ोबियम कल्चर:</strong> गर्मी में मिट्टी के अपने जीवाणु घट जाते हैं, इसलिए गर्मी की मूंग में इसका महत्व ज़्यादा है। पैकेट पर लिखे तरीके से बीज पर चढ़ाएँ, 4-5 घंटे <strong>छाया</strong> में सुखाएँ और फिर बोएँ।</li>
      <li><strong>बीज उपचार:</strong> फफूंद से बचाव के लिए बीज उपचार कल्चर से पहले होता है। क्रम <a href="/articles/beej-upchar-vidhi">बीज उपचार विधि</a> में है; दवा और मात्रा पैक के लेबल या KVK से लें।</li>
    </ol>
    <p>
      <strong>बिना जुताई भी बो सकते हैं:</strong> गेहूं हाथ से कटा हो और खेत में भूसा न हो, तो ज़ीरो टिल ड्रिल से सीधी बुवाई हो जाती है। कंबाइन से
      कटे खेत में हैप्पी सीडर भूसे के बीच ही बो देता है। इससे जुताई के दिन बचते हैं, और इस फसल में दिन ही सबसे कीमती हैं।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- ── AD SLOT 2 ── -->
  <div class="ad-slot responsive" aria-label="विज्ञापन">
    <div class="ad-slot-label">विज्ञापन</div>
    <div class="ad-slot-inner">
      <div class="km-ad-slot" data-slot="4489195916" data-format="auto"></div>
    </div>
  </div>

  <!-- WATER -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">💧</span>
      <h2>सिंचाई: कितने पानी और कब?</h2>
    </div>
    <p>
      पलेवा के अलावा <strong>3 से 4 सिंचाई</strong> लगती हैं। पहली <strong>20–25 दिन</strong> पर, उसके बाद मिट्टी और गर्मी देखकर
      <strong>10–15 दिन</strong> के अंतर पर।
    </p>
    <ul>
      <li><strong>पलेवा न छोड़ें:</strong> बुवाई से पहले की नमी ही फसल को पहले 20 दिन चलाती है।</li>
      <li><strong>ये दो समय कभी न छूटें:</strong> <strong>फूल आते समय</strong> और <strong>फलियों में दाना भरना शुरू होते समय</strong>। यहाँ खेत सूखा, तो फूल और छोटी फलियाँ झड़ती हैं।</li>
      <li><strong>हल्का पानी दें:</strong> खेत में पानी खड़ा न रहे। शाम को या सुबह सिंचाई करें।</li>
      <li><strong>पकते समय रोक दें:</strong> फलियाँ पकने लगें तो पानी बंद करें, नहीं तो पौधा फिर हरा होकर नए फूल देता है और फसल एक साथ नहीं पकती।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- FERTILISER + WEED -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌿</span>
      <h2>खाद और खरपतवार</h2>
    </div>
    <ul>
      <li><strong>यूरिया कम ही चाहिए:</strong> मूंग अपनी जड़ों की गाँठों से हवा का नाइट्रोजन खींचती है। ज़्यादा यूरिया से पत्तियाँ बढ़ती हैं, फलियाँ नहीं।</li>
      <li><strong>फॉस्फोरस और गंधक बुवाई के समय:</strong> दलहन को इन दोनों की ज़रूरत होती है। कितनी खाद डालनी है, यह अपने खेत के मृदा स्वास्थ्य कार्ड (Soil Health Card) की सिफ़ारिश से तय करें, या अपने KVK / कृषि विभाग से पूछें। <a href="/articles/sulphur-gandhak-ki-kami">गंधक की कमी</a> की पहचान अलग लेख में है।</li>
      <li><strong>आलू के बाद बो रहे हैं?</strong> आलू में डाली खाद का कुछ हिस्सा खेत में बचा रहता है। नई खाद खरीदने से पहले मिट्टी की जाँच करा लें।</li>
      <li><strong>20–25 दिन पर निराई:</strong> इसी समय खरपतवार सबसे ज़्यादा नुकसान करता है। एक निराई-गुड़ाई समय पर हो जाए, तो बाद में मूंग खुद ज़मीन ढक लेती है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- YELLOW MOSAIC -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🍂</span>
      <h2>पीला मोज़ेक और दूसरे रोग-कीट</h2>
    </div>
    <p>
      <strong>पीला मोज़ेक</strong> मूंग का सबसे बड़ा रोग है। यह विषाणु (वायरस) से होता है और <strong>सफ़ेद मक्खी</strong> इसे एक पौधे से दूसरे तक
      ले जाती है। जो पौधा बीमार हो गया, वह किसी दवा से ठीक नहीं होता। इसलिए बचाव ही इलाज है।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>पहचान बिंदु</th><th>✅ स्वस्थ</th><th>❌ पीला मोज़ेक वाला</th></tr>
      </thead>
      <tbody>
        <tr><td>नई पत्तियाँ</td><td class="healthy">एक जैसी हरी</td><td class="diseased">पीले-हरे चितकबरे धब्बे, जो बढ़कर पूरी पत्ती पीली कर देते हैं</td></tr>
        <tr><td>फूल और फली</td><td class="healthy">भरपूर</td><td class="diseased">कम फूल, कम फलियाँ</td></tr>
        <tr><td>खेत में फैलाव</td><td class="healthy">पूरा खेत एक रंग का</td><td class="diseased">पहले इक्का-दुक्का पौधे, फिर टुकड़ों में पीलापन</td></tr>
        <tr><td>पत्ती के नीचे</td><td class="healthy">साफ़</td><td class="diseased">छूने पर उड़ती छोटी सफ़ेद मक्खियाँ</td></tr>
      </tbody>
    </table>
    <p><strong>बिना पैसे के बचाव:</strong></p>
    <ul>
      <li><strong>प्रतिरोधी किस्म:</strong> सबसे सस्ता और सबसे पक्का उपाय। विराट, सम्राट और MH-421 इसी वजह से चुनी जाती हैं।</li>
      <li><strong>बीमार पौधा तुरंत उखाड़ें:</strong> पहला पीला पौधा दिखते ही उखाड़कर मिट्टी में दबा दें। खेत के बीच में न छोड़ें।</li>
      <li><strong>मेड़ का खरपतवार साफ़:</strong> सफ़ेद मक्खी वहीं पलती है।</li>
      <li><strong>हर हफ़्ते 10 पौधे देखें:</strong> पत्तियाँ पलटकर मक्खी और फली में छेद, दोनों जाँचें।</li>
    </ul>
    <ul>
      <li><strong>फली छेदक:</strong> दाना भरते समय इल्ली फली में गोल छेद करके दाने खाती है। शुरू में इल्लियाँ हाथ से चुनें।</li>
      <li><strong>पत्ती मुड़ना (लीफ़ क्रिंकल):</strong> बुवाई के 3-4 हफ़्ते बाद पत्तियाँ बड़ी, मोटी और सिकुड़ी दिखती हैं। ऐसे पौधे भी उखाड़ दें।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        दवा की ज़रूरत पड़े, तो कौन सी और कब, यह अपने <strong>KVK / कृषि विभाग</strong> से पूछें। मात्रा और छिड़काव का तरीका दवा के पैक पर छपे
        लेबल से लें, और लेबल पर लिखे इंतज़ार के दिन पूरे करके ही फलियाँ तोड़ें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- HARVEST -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🧺</span>
      <h2>तुड़ाई, कटाई और सुखाना</h2>
    </div>
    <ul>
      <li><strong>कब तोड़ें:</strong> फलियाँ हरी से भूरी-काली हो जाएँ और हिलाने पर दाना बजे। सब फलियाँ एक साथ नहीं पकतीं, इसलिए पहली तुड़ाई ज़्यादातर फलियाँ पकने पर करें और बाकी के लिए दूसरी।</li>
      <li><strong>सुबह तोड़ें:</strong> दोपहर की गर्मी में सूखी फली चटकती है और दाना खेत में गिर जाता है।</li>
      <li><strong>बारिश से पहले:</strong> जून में मौसम का पूर्वानुमान रोज़ देखें। भीगी फली में दाना काला पड़ता है या वहीं अंकुरित हो जाता है, और भाव गिर जाता है।</li>
      <li><strong>अच्छी तरह सुखाएँ:</strong> रखने से पहले दाना धूप में इतना सुखाएँ कि दाँत से दबाने पर कट की आवाज़ से टूटे। घुन से बचाव <a href="/articles/bhandaran-ghun-keet">भंडारण के कीट</a> में पढ़ें।</li>
      <li><strong>पौधे खेत में मिला दें:</strong> फलियाँ तोड़ने के बाद हरे पौधे धान की रोपाई से पहले मिट्टी में पलट दें। ICAR की एक मार्गदर्शिका के अनुसार इससे धान की नाइट्रोजन की ज़रूरत का लगभग <strong>एक-तिहाई</strong> बच सकता है। धान की खाद का समय <a href="/articles/dhan-me-urea-kab-kitna">धान में यूरिया कब</a> में है।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">🚫</span>
      <div class="tip-content">
        <strong>फसल जल्दी सुखाने के लिए खरपतवारनाशक न छिड़कें।</strong> कटाई से ठीक पहले छिड़की दवा दाने में रह जाती है और खाने वाले तक
        पहुँचती है। मध्य प्रदेश के कृषि मंत्री ने मार्च 2025 में किसानों से गर्मी की मूंग में ये दवाएँ घटाने की अपील की थी, और जून 2025 में राज्य के
        अधिकारियों ने इसी वजह से MSP पर मूंग ख़रीदने से मना किया था।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- YIELD + MARKET -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">💰</span>
      <h2>उपज, MSP और बिक्री</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>कहाँ (प्रदर्शन खेत)</th><th>उन्नत तरीके से</th><th>किसान के अपने तरीके से</th></tr>
      </thead>
      <tbody>
        <tr><td>हमीरपुर, उत्तर प्रदेश (2023, शिखा)</td><td class="healthy">16.7 क्विंटल</td><td>10.5 क्विंटल</td></tr>
        <tr><td>कानपुर देहात, उत्तर प्रदेश (2025, शिखा और विराट)</td><td class="healthy">14.8 क्विंटल</td><td>11.1 क्विंटल</td></tr>
        <tr><td>दिल्ली के गाँव (2019, MH-421)</td><td class="healthy">9.2 क्विंटल</td><td>7.5 क्विंटल</td></tr>
        <tr><td>सवाई माधोपुर, राजस्थान (2020–24 का औसत)</td><td class="healthy">5.6 क्विंटल</td><td>4.3 क्विंटल</td></tr>
      </tbody>
    </table>
    <p>
      ये आँकड़े एक हेक्टेयर के हैं और वैज्ञानिकों की देखरेख वाले खेतों के हैं, कोई वादा नहीं। आम तौर पर गर्मी की मूंग <strong>8 से 12 क्विंटल (एक
      हेक्टेयर में)</strong> देती है, यानी एक एकड़ में लगभग <strong>3 से 5 क्विंटल</strong>। फ़र्क समय पर बुवाई, पानी और रोग से पड़ता है।
    </p>
    <ul>
      <li><strong>MSP:</strong> 2026-27 के लिए मूंग का न्यूनतम समर्थन मूल्य <strong>₹8,780 प्रति क्विंटल</strong> है। यह दर मई 2026 में घोषित हुई थी। 2027 की गर्मी की फसल जून में आएगी, इसलिए बेचने से पहले नई दर देख लें।</li>
      <li><strong>MSP पर बिक्री अपने आप नहीं होती:</strong> कहाँ ख़रीद होगी और कितनी, यह सरकार हर साल तय करती है। मध्य प्रदेश में 2026 में पहले एक किसान की उपज का 25% ही ख़रीदना तय था, जिसे जुलाई के आख़िर में किसानों के विरोध के बाद 60% किया गया। इसलिए यह मानकर बुवाई न करें कि पूरी फसल MSP पर बिकेगी। मध्य प्रदेश में पंजीयन का तरीका <a href="/articles/mp-e-uparjan-panjiyan">e-उपार्जन पंजीयन</a> में है।</li>
      <li><strong>मंडी भाव:</strong> मंडी में भाव MSP से नीचे भी जाता है। आज का भाव <a href="/bhav/green-gram-moong-whole">मूंग का मंडी भाव</a> पर देखें; यह जानकारी के लिए है, कोई गारंटी नहीं।</li>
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
      <li><strong>10 अप्रैल के बाद बुवाई:</strong> फूल लू में, फलियाँ बारिश में।</li>
      <li><strong>खरीफ़ वाली लंबी किस्म गर्मी में लगाना:</strong> धान की रोपाई आ जाएगी और मूंग खेत में खड़ी रहेगी।</li>
      <li><strong>फूल के समय पानी चूकना:</strong> एक सिंचाई की बचत में फूल और छोटी फलियाँ झड़ जाती हैं।</li>
      <li><strong>यूरिया से हरियाली बढ़ाना:</strong> पौधा हरा दिखेगा, दाना नहीं बढ़ेगा।</li>
      <li><strong>पीले पौधे छोड़ देना:</strong> एक बीमार पौधा सफ़ेद मक्खी के ज़रिये पूरे खेत का स्रोत बनता है।</li>
      <li><strong>राइज़ोबियम वाला बीज धूप में सुखाना:</strong> जीवाणु मर जाते हैं, कल्चर का पैसा बेकार।</li>
      <li><strong>खरपतवारनाशक से फसल सुखाना:</strong> सेहत का ख़तरा, और बिक्री का भी।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>गर्मी की मूंग का कैलेंडर</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>जनवरी – फ़रवरी</td><td>मिट्टी की जाँच; किस्म तय करें, प्रमाणित बीज और कल्चर का इंतज़ाम</td></tr>
        <tr><td>मार्च का पहला पखवाड़ा</td><td>पलेवा, 2-3 जुताई, पाटा</td></tr>
        <tr><td>16 – 31 मार्च</td><td>बीज उपचार, कल्चर और कतार में बुवाई; बुवाई के साथ खाद <em>(मात्रा: मृदा स्वास्थ्य कार्ड / पैक का लेबल / KVK के अनुसार)</em></td></tr>
        <tr><td>10 अप्रैल</td><td>बुवाई की आख़िरी सीमा (दिल्ली, हरियाणा, उत्तर प्रदेश)</td></tr>
        <tr><td>बुवाई के 20–25 दिन</td><td>निराई और पहली सिंचाई; पीला मोज़ेक की निगरानी शुरू</td></tr>
        <tr><td>बुवाई के 35–50 दिन</td><td>फूल और दाना भरते समय सिंचाई; फली छेदक देखें</td></tr>
        <tr><td>बुवाई के 55–70 दिन</td><td>पानी बंद; पकी फलियों की तुड़ाई; दाना सुखाना</td></tr>
        <tr><td>जून</td><td>बचे पौधे मिट्टी में पलटें; धान की रोपाई की तैयारी</td></tr>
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
      गर्मी की मूंग खाली खेत से एक फसल और निकाल देती है, पर तभी जब तारीख साथ दे। तीन बातें याद रखें। <strong>पहली:</strong> बुवाई मार्च के दूसरे
      पखवाड़े में, और 10 अप्रैल के बाद नहीं। <strong>दूसरी:</strong> कम दिन वाली, पीला मोज़ेक सहने वाली किस्म। <strong>तीसरी:</strong> फूल और दाना
      भरते समय पानी, और बारिश से पहले तुड़ाई।
    </p>
    <p>
      पानी का पक्का इंतज़ाम नहीं है या खेत देर से खाली होगा, तो इस साल मूंग छोड़ देना भी सही फ़ैसला है। अपने इलाके की किस्म और तारीख KVK से
      पूछकर पक्की करें।
    </p>
  </section>
"""

FAQS = [
    ("गर्मी की मूंग कब बोई जाती है?",
     "गर्मी की मूंग बोने का सबसे अच्छा समय <strong>16 से 31 मार्च</strong> है। दिल्ली, हरियाणा और उत्तर प्रदेश में 10 अप्रैल के बाद बुवाई से बचने की सलाह है, क्योंकि देर की फसल के फूल लू में आते हैं और फलियाँ मानसून की पहली बारिश में भीगती हैं।"),
    ("गर्मी की मूंग कितने दिन में तैयार होती है?",
     "गर्मी की मूंग <strong>55 से 70 दिन</strong> में तैयार हो जाती है। IPM 205-7 (विराट) सबसे जल्दी, लगभग 52–56 दिन में पकती है, जबकि IPM 410-3 (शिखा) को 65–70 दिन लगते हैं।"),
    ("एक एकड़ में मूंग का कितना बीज लगता है?",
     "गर्मी की मूंग के लिए एक एकड़ में लगभग <strong>8 से 10 किलो बीज</strong> लगता है। कतार से कतार 30 से.मी. और पौधे से पौधा 10 से.मी. रखें, और बीज 4–5 से.मी. गहरा बोएँ।"),
    ("गर्मी की मूंग में कितनी बार पानी देना चाहिए?",
     "पलेवा के अलावा <strong>3 से 4 सिंचाई</strong> लगती हैं। पहली बुवाई के 20–25 दिन पर दें, फिर 10–15 दिन के अंतर पर। फूल आते समय और दाना भरना शुरू होते समय पानी कभी न चूकें।"),
    ("गर्मी की मूंग की सबसे अच्छी किस्म कौन सी है?",
     "जल्दी खेत खाली करना हो तो <strong>IPM 205-7 (विराट)</strong>, और 65–70 दिन का समय हो तो <strong>IPM 410-3 (शिखा)</strong> अच्छी मानी गई हैं। MH-421, सम्राट और HUM-16 भी पीला मोज़ेक प्रतिरोधी हैं। अपने राज्य की अनुशंसित किस्म KVK से पूछकर लें।"),
    ("मूंग में पीला मोज़ेक रोग कैसे रोकें?",
     "पीला मोज़ेक से बचाव का सबसे पक्का तरीका <strong>प्रतिरोधी किस्म</strong> है, क्योंकि बीमार पौधा किसी दवा से ठीक नहीं होता। यह रोग सफ़ेद मक्खी फैलाती है, इसलिए पहला पीला पौधा दिखते ही उखाड़कर दबा दें और मेड़ का खरपतवार साफ़ रखें।"),
    ("एक एकड़ में गर्मी की मूंग की पैदावार कितनी होती है?",
     "गर्मी की मूंग एक एकड़ में आम तौर पर लगभग <strong>3 से 5 क्विंटल</strong> देती है (एक हेक्टेयर में 8 से 12 क्विंटल)। यह औसत है, वादा नहीं; असली उपज बुवाई की तारीख, पानी और रोग पर निर्भर है।"),
    ("मूंग का MSP 2026-27 में कितना है?",
     "2026-27 के लिए मूंग का MSP <strong>₹8,780 प्रति क्विंटल</strong> है। सरकारी ख़रीद कहाँ और कितनी होगी, यह हर साल तय होता है, इसलिए अपने ज़िले के कृषि विभाग से पूछ लें। मंडी का भाव इससे कम भी हो सकता है।"),
]

ARTICLE = {
    "slug": "garmi-ki-moong-ki-kheti",
    "date": "2026-12-22",
    "date_label": "दिसंबर 2026",
    "read_time": 10,
    "word_count": 2500,
    "lang": "hi",

    "section": "फसल गाइड",
    "cat_label": "फसल गाइड",
    "cat_query": "anaaj",
    "breadcrumb_leaf": "गर्मी की मूंग की खेती",

    "title": "गर्मी की मूंग कब बोएँ? जायद मूंग की किस्में, पानी और उपज (2027)",
    "description": "गर्मी की मूंग 16–31 मार्च में बोएँ, 10 अप्रैल के बाद नहीं। 55–70 दिन में तैयार; एक एकड़ में 8–10 किलो बीज, 3–4 पानी। विराट, शिखा, MH-421 और पीला मोज़ेक।",
    "keywords": "गर्मी की मूंग की खेती, जायद मूंग, ग्रीष्मकालीन मूंग, garmi ki moong ki kheti, moong ki kheti, jayad moong, summer moong, summer mungbean, मूंग बुवाई का समय, मूंग की किस्में, IPM 205-7 विराट, IPM 410-3 शिखा, MH 421, मूंग पीला मोज़ेक, मूंग MSP 2026-27",

    "og_title": "गर्मी की मूंग की खेती: कब बोएँ, कौन सी किस्म, कितने पानी | KrashiMitra.in",
    "og_desc": "सरसों-आलू के बाद खाली खेत में 55–70 दिन की मूंग। सही तारीख, किस्म, सिंचाई, पीला मोज़ेक से बचाव और तुड़ाई।",

    "hero_image": ("images/articles/garmi-ki-moong-ki-kheti.webp",
                   "मूंग (Vigna radiata) की हरी फसल से भरा खेत",
                   "मूंग (Vigna radiata) का खेत। तस्वीर में जगह और मौसम दर्ज नहीं है।"),

    "headline": "गर्मी की मूंग (जायद मूंग) की खेती: बुवाई का समय, किस्में, सिंचाई, पीला मोज़ेक, तुड़ाई और MSP",
    "headline_en": "Summer Moong (Zaid Green Gram) Farming: Sowing Time, Varieties, Irrigation, Yellow Mosaic and Harvest",
    "schema_desc": "गर्मी की मूंग की पूरी जानकारी: 16–31 मार्च में बुवाई, 10 अप्रैल की सीमा, विराट, शिखा, सम्राट और MH-421 किस्में, एक एकड़ में बीज, 3–4 सिंचाई, पीला मोज़ेक से बचाव, तुड़ाई, उपज और MSP 2026-27।",
    "schema_keywords": ["गर्मी की मूंग", "जायद मूंग", "summer moong", "मूंग की किस्में", "मूंग पीला मोज़ेक"],

    "h1": "गर्मी की मूंग (जायद मूंग) की खेती",
    "h1_en": "Summer Moong (Green Gram) Farming Guide",
    "share_title": "गर्मी की मूंग: कब बोएँ, कौन सी किस्म लें और कितने पानी दें",
    "hero_excerpt": "सरसों, आलू या मटर के बाद खाली खेत में 55–70 दिन की फसल। शर्त एक है: बुवाई मार्च के दूसरे पखवाड़े में हो और 10 अप्रैल से आगे न जाए।",
    "lede_h2": "गर्मी की मूंग — एक नज़र में",

    "badges": [("badge-season", "🗓️ बुवाई 16–31 मार्च"),
               ("badge-location", "📍 यूपी, बिहार, एमपी, हरियाणा, पंजाब"),
               ("badge-disease", "⚠️ पीला मोज़ेक")],

    "quick_facts": [("", "⏱️", "55–70 दिन", "में फसल तैयार"),
                    ("warn", "💧", "3–4 पानी", "पलेवा के अलावा"),
                    ("danger", "🗓️", "10 अप्रैल", "के बाद बुवाई न करें")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("green-gram-moong-whole", "मूंग का भाव")],

    "card": {
        "emoji": "🌱",
        "bg": "#f0fdf4",
        "accent": "#15803d",
        "tag": "दलहन · मूंग",
        "tag_bg": "#dcfce7",
        "tag_color": "#166534",
        "title": "गर्मी की मूंग कब बोएँ? किस्में, पानी और पीला मोज़ेक",
        "cats": "anaaj",
        "keywords": "मूंग जायद ग्रीष्मकालीन गर्मी moong mung summer zaid green gram विराट शिखा IPM 205-7 IPM 410-3 MH 421 पीला मोज़ेक MSP दलहन",
    },

    "related": [
        (f"{SITE}/articles/masoor-ki-kheti", "#a16207", "🌾", "दलहन · मसूर",
         "मसूर की खेती — पूरी जानकारी"),
        (f"{SITE}/articles/arhar-tur-kheti-guide", "#15803d", "🌿", "दलहन · अरहर",
         "अरहर (तुअर) की खेती"),
        (f"{SITE}/articles/beej-upchar-vidhi", "#15803d", "🌱", "बीज · उपचार",
         "बीज उपचार विधि — बोने से पहले"),
        (f"{SITE}/articles/bhandaran-ghun-keet", "#92400e", "🐛", "भंडारण · घुन",
         "अनाज और दाल को घुन से बचाएँ"),
        (f"{SITE}/articles/dhan-seedhi-buvai-dsr", "#0f766e", "🌾", "धान · सीधी बुवाई",
         "धान की सीधी बुवाई (DSR)"),
        (f"{SITE}/bhav/green-gram-moong-whole", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "मूंग का आज का मंडी भाव — राज्यवार"),
    ],
}
