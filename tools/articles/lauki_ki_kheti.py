# -*- coding: utf-8 -*-
# ============================================================
# लौकी की खेती — seasons, varieties, machan, pests, harvest
#
# Why this topic (1 Dec 2026): zero bottle-gourd content while
# /bhav/bottle-gourd is live. The summer (zaid) sowing window opens in
# Feb–Mar and the early crop's covered nursery starts now (Dec–Jan), so the
# page is up before the search wave. It pairs with december-me-kaun-si-sabji-
# lagaye (covered nursery + low tunnel). Topic agreed with the parallel
# sessions: 06 shimla-mirch + bhed-palan, d3 ber + kinnow, 0b aonla + nimbu.
#
# Sources:
#   · Lecture notes / crop calendars (eagri HORT 281, Krishi Jagran, Tractor
#     Karvan): north India sowing Feb–Mar (summer) and Jun–Jul (rainy); the
#     early summer crop is started Dec–Jan. Pusa Naveen: cylindrical, no crook
#     neck; Pusa Summer Prolific Long also grows in the rainy season.
#   · ICAR-IIVR variety pages: Kashi Ganga (early, ~30 cm fruit, anthracnose
#     tolerant, rainy + summer, UP/Punjab/Jharkhand); Kashi Kirti (small
#     cylindrical gutka type, downy mildew resistant, notified for UP 2019,
#     keeps well for distant markets); Kashi Bahar (hybrid, rainy + summer).
#   · Low tunnel note (krishisewa) + IARI Pusa Pasand paper — remove polythene
#     in the second half of Feb so bees can pollinate.
#   · PAU study — red pumpkin beetle managed by dusting dung ash on seedlings;
#     ICAR Indian Horticulture — fruit-fly measures must be in place before
#     fruit set; cue-lure traps (Arka Cucurlure); ICAR-CIAH advisory — collect
#     and destroy fly-damaged fruit.
#   · ICMR advisory (2011) — do not drink bitter-tasting bottle gourd juice.
# No doses, no yields, no prices (LEGAL_RULES §2, §3). No pesticide is named.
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
      <strong>लौकी की खेती</strong> छोटे किसान की सबसे भरोसेमंद नक़द फसलों में है — बेल लगने के बाद महीनों
      तक हर तीसरे-चौथे दिन तोड़ाई होती है और लौकी हर घर की रसोई में बिकती है। उत्तर भारत में इसकी मुख्य
      बुवाई <strong>फ़रवरी-मार्च</strong> (गर्मी की फसल) और <strong>जून-जुलाई</strong> (बरसात की फसल) में
      होती है।
    </p>
    <p>
      पर लौकी में दो बातें मुनाफ़ा तय करती हैं: <strong>फसल कब मंडी पहुँचती है</strong> और <strong>फल
      सीधा, कोमल और बिना दाग़ का है या नहीं</strong>। सबसे पहले आई लौकी सबसे अच्छा भाव पाती है, और फल मक्खी
      लगी या टेढ़ी लौकी आधे भाव पर भी मुश्किल से बिकती है। इस लेख में बुवाई का समय, किस्में, मचान, कीट से
      बचाव और तोड़ाई — सब एक जगह है।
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

  <!-- SEASONS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>लौकी की बुवाई कब करें?</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>फसल</th><th>बुवाई / नर्सरी</th><th>किसके लिए</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>अगेती गर्मी (ढकी नर्सरी)</strong></td><td>दिसंबर-जनवरी में पॉलीबैग/ट्रे में नर्सरी, मध्य जनवरी से मध्य फ़रवरी में लो टनल में रोपाई</td><td>जो किसान सबसे पहले मंडी पहुँचना चाहता है</td></tr>
        <tr><td><strong>गर्मी (ज़ायद)</strong></td><td>फ़रवरी-मार्च में सीधी बुवाई</td><td>उत्तर भारत की मुख्य फसल</td></tr>
        <tr><td><strong>बरसात (ख़रीफ़)</strong></td><td>जून-जुलाई में बुवाई</td><td>ऊँचे, पानी-निकास वाले खेत में</td></tr>
        <tr><td><strong>दक्षिण भारत</strong></td><td>मौसम हल्का होने से लगभग साल भर</td><td>स्थानीय सलाह से</td></tr>
      </tbody>
    </table>
    <p>
      लौकी गर्मी पसंद करने वाली बेल है। ठंडी मिट्टी में बीज जमता नहीं और पाला पौधे को मार देता है, इसलिए
      दिसंबर-जनवरी में खुले खेत में बुवाई न करें — उस समय सिर्फ़ ढकी नर्सरी चलती है। ढकी नर्सरी और लो टनल
      का पूरा तरीका <a href="/articles/december-me-kaun-si-sabji-lagaye">दिसंबर में कौन सी सब्जी लगाएं</a>
      में है।
    </p>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>अगेती फसल का फ़ायदा समय का है।</strong> लो टनल में उगाई बेल वाली सब्ज़ी सामान्य फसल से लगभग
        30–60 दिन पहले तैयार होती है, जब मंडी में माल कम होता है। पर इसमें प्लास्टिक और मेहनत का ख़र्च
        ज़्यादा है — पहली बार छोटे टुकड़े से शुरू करें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- VARIETIES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌱</span>
      <h2>लौकी की उन्नत किस्में</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>किस्म</th><th>कहाँ से</th><th>ख़ासियत</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>काशी गंगा</strong></td><td>ICAR-IIVR, वाराणसी</td><td>अगेती; लगभग 30 सेमी लंबा फल; एन्थ्रेक्नोज़ के प्रति सहनशील; गर्मी और बरसात दोनों; UP, पंजाब, झारखंड के लिए</td></tr>
        <tr><td><strong>काशी कीर्ति</strong></td><td>ICAR-IIVR, वाराणसी</td><td>छोटा, बेलनाकार "गुटका" फल; मृदुरोमिल आसिता (डाउनी मिल्ड्यू) प्रतिरोधी; दूर की मंडी तक टिकता है; 2019 में UP के लिए अधिसूचित</td></tr>
        <tr><td><strong>काशी बहार</strong></td><td>ICAR-IIVR, वाराणसी</td><td>संकर (हाइब्रिड); गर्मी और बरसात दोनों मौसम</td></tr>
        <tr><td><strong>पूसा नवीन</strong></td><td>IARI, नई दिल्ली</td><td>सीधा बेलनाकार फल, गर्दन टेढ़ी नहीं होती</td></tr>
        <tr><td><strong>पूसा संतुष्टि</strong></td><td>IARI, नई दिल्ली</td><td>उत्तर भारत में लोकप्रिय</td></tr>
        <tr><td><strong>पूसा समर प्रोलिफ़िक लॉन्ग / राउंड</strong></td><td>IARI, नई दिल्ली</td><td>लंबी और गोल किस्म; लॉन्ग बरसात में भी उगाई जाती है</td></tr>
        <tr><td><strong>पंजाब कोमल</strong></td><td>PAU, लुधियाना</td><td>पंजाब के लिए सिफ़ारिश</td></tr>
        <tr><td><strong>अर्का बहार</strong></td><td>ICAR-IIHR, बेंगलुरु</td><td>दक्षिण और पश्चिम भारत में लोकप्रिय</td></tr>
      </tbody>
    </table>
    <div class="tip-box tip">
      <span class="tip-icon">🎯</span>
      <div class="tip-content">
        <strong>किस्म अपनी मंडी देखकर चुनें।</strong> कुछ मंडियों में लंबी लौकी बिकती है, कुछ में छोटी
        "गुटका" या गोल। बोने से पहले अपनी मंडी के आढ़ती से पूछ लें कि कौन सा आकार जल्दी बिकता है।
        बीज पक्के बिल वाली दुकान, सरकारी बीज भंडार या KVK से लें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- FIELD + SOWING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚜</span>
      <h2>खेत की तैयारी और बुवाई का तरीका</h2>
    </div>
    <ul>
      <li><strong>मिट्टी:</strong> पानी-निकास वाली दोमट या बलुई दोमट सबसे अच्छी। बरसात की फसल के लिए ऊँचा खेत चुनें — जड़ के पास पानी रुका तो बेल सूखती है।</li>
      <li><strong>जुताई:</strong> 2–3 जुताई से मिट्टी भुरभुरी करें। आख़िरी जुताई से पहले अच्छी सड़ी गोबर खाद मिलाएँ।</li>
      <li><strong>नाली-मेड़ विधि:</strong> खेत में चौड़ी नालियाँ बनाकर उनके किनारे थाले (गड्ढे) बनाएँ। पानी नाली में चलता है, बेल ऊपर मेड़ पर फैलती है — फल गीली मिट्टी से नहीं छूता।</li>
      <li><strong>बीज भिगोना:</strong> लौकी का बीज कड़ा होता है। बुवाई से पहले कुछ घंटे पानी में भिगोने से जमाव जल्दी और एक साथ होता है।</li>
      <li><strong>बुवाई:</strong> हर थाले में 2–3 बीज, लगभग 2–3 सेमी गहरा। जमाव के बाद सबसे स्वस्थ 1–2 पौधे रखें।</li>
      <li><strong>बीज उपचार:</strong> ट्राइकोडर्मा जैसे जैविक उपचार से जमाव के समय का गलन कम होता है — तरीका पैकेट पर लिखा होता है। विस्तार <a href="/articles/beej-upchar-vidhi">बीज उपचार विधि</a> में।</li>
    </ul>
    <p><strong>कितनी खाद डालनी है, यह अपने खेत के मृदा स्वास्थ्य कार्ड (Soil Health Card) की सिफ़ारिश से तय करें, या अपने KVK / कृषि विभाग से पूछें।</strong> ज़्यादा यूरिया से बेल तो बहुत बढ़ती है, पर फूल-फल कम आते हैं और कीट-रोग बढ़ते हैं।</p>
  </section>

  <hr class="section-divider" />

  <!-- MACHAN -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🪜</span>
      <h2>मचान (बाँस-तार का ढाँचा) — सबसे बड़ा सुधार</h2>
    </div>
    <p>
      ज़मीन पर फैली लौकी का फल मिट्टी से छूता है — एक तरफ़ से पीला पड़ता है, टेढ़ा होता है और सड़ता है।
      बाँस के खंभों और तार/रस्सी से बना <strong>मचान</strong> इस नुकसान को सबसे सस्ते में रोकता है।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>पहलू</th><th>❌ ज़मीन पर फैली बेल</th><th>✅ मचान पर चढ़ी बेल</th></tr>
      </thead>
      <tbody>
        <tr><td>फल का आकार</td><td class="diseased">टेढ़ा, एक तरफ़ पीला</td><td class="healthy">सीधा, एक-सा हरा</td></tr>
        <tr><td>फल सड़न</td><td class="diseased">मिट्टी और नमी से ज़्यादा</td><td class="healthy">बहुत कम</td></tr>
        <tr><td>तोड़ाई</td><td class="diseased">पत्तों में छिपा फल छूट जाता है और बड़ा हो जाता है</td><td class="healthy">नीचे लटका फल आसानी से दिखता है</td></tr>
        <tr><td>रोग</td><td class="diseased">घनी बेल में हवा कम, फफूँद ज़्यादा</td><td class="healthy">हवा और धूप ज़्यादा</td></tr>
        <tr><td>नीचे की ज़मीन</td><td class="diseased">पूरी बेल से ढकी</td><td class="healthy">नीचे धनिया-पालक जैसी छोटी फसल ली जा सकती है</td></tr>
      </tbody>
    </table>
    <p>
      मचान लगभग आदमी की ऊँचाई पर बनाएँ, ताकि नीचे खड़े होकर तोड़ाई हो सके। बेल को शुरू में सुतली के सहारे
      ऊपर चढ़ाएँ और नीचे की 4–5 गाँठों तक की बगल की शाखाएँ हटा दें, ताकि मुख्य बेल जल्दी मचान तक पहुँचे।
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

  <!-- IRRIGATION + FLOWERING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">💧</span>
      <h2>सिंचाई, फूल और परागण</h2>
    </div>
    <ul>
      <li><strong>सिंचाई:</strong> गर्मी की फसल में मिट्टी देखकर हर 4–6 दिन पर, बरसात में सिर्फ़ ज़रूरत पर। पानी थाले और नाली में दें, बेल और फल पर नहीं। ड्रिप से पानी और मेहनत दोनों बचते हैं — <a href="/articles/pmksy-drip-sinchai-subsidy">ड्रिप सब्सिडी</a> देखें।</li>
      <li><strong>नर और मादा फूल:</strong> लौकी में नर और मादा फूल अलग होते हैं। मादा फूल के नीचे छोटी लौकी जैसी गाँठ होती है। शुरू में नर फूल ज़्यादा आते हैं — यह सामान्य है।</li>
      <li><strong>परागण:</strong> फल तभी बनता है जब मधुमक्खी नर फूल का पराग मादा फूल तक ले जाए। इसलिए फूल के समय कीटनाशक का छिड़काव सुबह न करें, और खेत के पास मधुमक्खियाँ हों तो अच्छा है।</li>
      <li><strong>लो टनल वाली फसल:</strong> फ़रवरी के दूसरे पखवाड़े में पाले का डर जाते ही प्लास्टिक हटा दें, ताकि मधुमक्खियाँ अंदर पहुँच सकें। टनल के अंदर सुबह नर फूल तोड़कर मादा फूल पर हल्के से छुआकर हाथ से भी परागण किया जाता है।</li>
      <li><strong>छोटे फल गिरना:</strong> ज़्यादातर परागण न होने, पानी की कमी या ज़्यादा गर्मी से होता है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- PESTS + DISEASES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🐛</span>
      <h2>मुख्य कीट और रोग — बिना दवा के पहले उपाय</h2>
    </div>
    <ul>
      <li><strong>लाल कद्दू भृंग (लाल कीड़ा):</strong> जमाव के तुरंत बाद छोटे पौधों की पत्तियाँ छलनी कर देता है — इसी समय सबसे ज़्यादा नुकसान। PAU के अध्ययन में पौधों पर <strong>गोबर के कंडे की राख का भुरकाव</strong> हफ़्ते के अंतर पर करने से भृंग अच्छी तरह काबू हुआ। सुबह ओस रहते पत्तियों पर राख ज़्यादा चिपकती है।</li>
      <li><strong>फल मक्खी:</strong> लौकी का सबसे बड़ा दुश्मन — कोमल फल में अंडे देती है, फल अंदर से सड़ता और टेढ़ा होता है। बचाव <strong>फल बनने से पहले</strong> शुरू करें: खेत में क्यू-ल्यूर वाले फ़ेरोमोन ट्रैप लगाएँ, मक्खी लगे फल रोज़ तोड़कर गहरे गड्ढे में दबाएँ, और गर्मी में खेत की हल्की जुताई से मिट्टी में छिपे प्यूपा नष्ट करें।</li>
      <li><strong>मृदुरोमिल आसिता (डाउनी मिल्ड्यू):</strong> पत्ती के ऊपर पीले कोणीय धब्बे, नीचे बैंगनी-भूरी फफूँद; नमी और बरसात में तेज़। सहनशील किस्म (जैसे काशी कीर्ति), मचान और हवादार खेत से कम होता है।</li>
      <li><strong>चूर्णिल आसिता (पाउडरी मिल्ड्यू):</strong> पत्तियों पर सफ़ेद पाउडर, सूखे-गर्म मौसम में।</li>
      <li><strong>मोज़ेक (विषाणु):</strong> पत्तियाँ चितकबरी पीली-हरी और सिकुड़ी, फल छोटे। इसका कोई इलाज नहीं — रोगी पौधा शुरू में ही उखाड़कर नष्ट करें, और इसे फैलाने वाले माहू-सफ़ेद मक्खी पर नज़र रखें।</li>
    </ul>
    <p><strong>दवा की ज़रूरत लगे तो पहचान पक्की करके ही लें — कौन सी दवा, कितनी मात्रा और छिड़काव का तरीका दवा के पैक पर छपे लेबल से लें, या अपने KVK / कृषि विभाग से पूछें।</strong> लौकी हर 3–4 दिन में तोड़ी जाती है, इसलिए लेबल पर लिखी तोड़ाई से पहले की प्रतीक्षा अवधि का पालन ज़रूरी है। कीट की फोटो भेजकर पहचान के लिए <a href="/chat">KrashiMitra AI</a> से पूछ सकते हैं।</p>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        फल पर <strong>ऑक्सीटोसिन या किसी रसायन का इंजेक्शन</strong> लगाकर लौकी जल्दी बड़ी करना ग़लत है और
        खाने वाले की सेहत के लिए ख़तरनाक है। ऐसी सलाह देने वाले से दूर रहें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- HARVEST -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🧺</span>
      <h2>तोड़ाई और बिक्री</h2>
    </div>
    <ul>
      <li><strong>कब तोड़ें:</strong> जब फल कोमल हो — नाख़ून हल्का दबाने पर छिलके में धँस जाए और ऊपर हल्के रोएँ हों। पका, सख़्त छिलके वाला फल मंडी में कम भाव पाता है।</li>
      <li><strong>कितनी बार:</strong> फल लगने के मौसम में हर 3–4 दिन पर। समय पर तोड़ाई से बेल पर नए फल ज़्यादा लगते हैं।</li>
      <li><strong>कैसे:</strong> चाकू या कैंची से डंठल के साथ काटें, खींचकर नहीं। सुबह या शाम ठंडे समय तोड़ें और छाया में रखें।</li>
      <li><strong>छँटाई:</strong> सीधे, एक आकार के फल अलग और टेढ़े-दाग़ वाले अलग रखें — अलग-अलग भाव मिलते हैं।</li>
      <li><strong>भाव देखें:</strong> मंडी ले जाने से पहले <a href="/bhav/bottle-gourd">लौकी का मंडी भाव</a> देख लें — पास की दो-तीन मंडियों में फ़र्क होता है। ये भाव सरकारी आँकड़ों से सिर्फ़ जानकारी के लिए हैं; असली भाव मंडी में बोली से तय होता है।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        <strong>कड़वी लौकी का जूस न पिएँ, न बेचें।</strong> ICMR की चेतावनी है कि कड़वी लगने वाली लौकी के
        जूस से गंभीर बीमारी हो सकती है। जूस बनाने से पहले लौकी का छोटा टुकड़ा चखें; कड़वी हो तो फेंक दें।
        तबियत ख़राब लगे तो तुरंत डॉक्टर के पास जाएँ।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- MISTAKES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚫</span>
      <h2>ये गलतियाँ कभी न करें</h2>
    </div>
    <ul>
      <li><strong>दिसंबर-जनवरी में खुले खेत में बुवाई</strong> — बीज ठंडी मिट्टी में सड़ता है। उस समय सिर्फ़ ढकी नर्सरी।</li>
      <li><strong>फल मक्खी का इंतज़ाम फल लगने के बाद करना</strong> — तब तक अंडे दिए जा चुके होते हैं। ट्रैप पहले लगाएँ।</li>
      <li><strong>सड़े, मक्खी लगे फल खेत में छोड़ना</strong> — इन्हीं से अगली पीढ़ी की मक्खी निकलती है।</li>
      <li><strong>फूल के समय सुबह छिड़काव</strong> — मधुमक्खियाँ मरती हैं, फल कम बनता है।</li>
      <li><strong>बहुत बड़ी होने तक लौकी छोड़ना</strong> — सख़्त फल का भाव गिरता है और बेल पर नए फल कम लगते हैं।</li>
      <li><strong>हर साल उसी खेत में कद्दू वर्ग की फसल</strong> — कीट और रोग मिट्टी में जमा होते हैं। फसल चक्र अपनाएँ।</li>
      <li><strong>फल में इंजेक्शन</strong> — ग़लत और खाने वाले के लिए ख़तरनाक।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>गर्मी वाली लौकी का कैलेंडर (उत्तर भारत)</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>दिसंबर – जनवरी</td><td>अगेती फसल के लिए पॉलीबैग नर्सरी (ढककर); मचान का सामान जुटाएँ</td></tr>
        <tr><td>मध्य जनवरी – मध्य फ़रवरी</td><td>लो टनल में रोपाई; खुले खेत की तैयारी, गोबर खाद, मिट्टी जाँच</td></tr>
        <tr><td>फ़रवरी – मार्च</td><td>मुख्य सीधी बुवाई; जमाव के बाद लाल भृंग की निगरानी; टनल का प्लास्टिक हटाना</td></tr>
        <tr><td>मार्च – अप्रैल</td><td>बेल को मचान पर चढ़ाना; फूल आने से पहले फल मक्खी ट्रैप</td></tr>
        <tr><td>अप्रैल – जून</td><td>हर 3–4 दिन तोड़ाई; मक्खी लगे फल नष्ट करना; नियमित सिंचाई</td></tr>
        <tr><td>जून – जुलाई</td><td>बरसात वाली फसल की बुवाई ऊँचे खेत में</td></tr>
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
      लौकी में तीन बातें याद रखें: <strong>सही मौसम में बुवाई</strong> (फ़रवरी-मार्च या जून-जुलाई, अगेती के
      लिए ढकी नर्सरी), <strong>मचान पर बेल</strong>, और <strong>फल लगने से पहले फल मक्खी का इंतज़ाम</strong>।
      फिर हर 3–4 दिन पर कोमल फल तोड़ें और भाव देखकर बेचें।
    </p>
    <p><strong>सीधी, कोमल, बिना दाग़ की लौकी ही अच्छा भाव पाती है — और वह मचान और समय पर तोड़ाई से बनती है।</strong></p>
  </section>
"""

FAQS = [
    ("लौकी की बुवाई कब करें?",
     "उत्तर भारत में लौकी की बुवाई <strong>फ़रवरी-मार्च</strong> (गर्मी की फसल) और <strong>जून-जुलाई</strong> (बरसात की फसल) में होती है। अगेती फसल के लिए दिसंबर-जनवरी में पॉलीबैग में ढकी नर्सरी डालकर मध्य जनवरी से मध्य फ़रवरी में लो टनल में रोपाई की जाती है।"),
    ("लौकी की सबसे अच्छी किस्म कौन सी है?",
     "उत्तर भारत में <strong>काशी गंगा, काशी कीर्ति, पूसा नवीन, पूसा संतुष्टि, पूसा समर प्रोलिफ़िक लॉन्ग और पंजाब कोमल</strong> लोकप्रिय हैं; संकर में काशी बहार। कौन सा आकार (लंबा, गुटका या गोल) बिकेगा, यह अपनी मंडी से पूछकर किस्म चुनें।"),
    ("लौकी कितने दिन में फल देने लगती है?",
     "गर्मी में बोई लौकी में आम तौर पर <strong>लगभग दो महीने</strong> में पहली तोड़ाई शुरू हो जाती है, और फिर हर 3–4 दिन पर फल तोड़े जाते हैं। अगेती किस्में कुछ जल्दी फल देती हैं; ठंड में बढ़वार धीमी रहती है।"),
    ("लौकी के छोटे फल पीले होकर क्यों गिर जाते हैं?",
     "छोटे फल गिरना ज़्यादातर <strong>परागण न होने</strong> से होता है — मधुमक्खी नर फूल का पराग मादा फूल तक न पहुँचे तो फल नहीं बनता। फूल के समय सुबह छिड़काव न करें; पानी की कमी, ज़्यादा गर्मी और फल मक्खी भी कारण हैं।"),
    ("लौकी में फल मक्खी से कैसे बचाएं?",
     "फल मक्खी का बचाव <strong>फल बनने से पहले</strong> शुरू करें — खेत में क्यू-ल्यूर वाले फ़ेरोमोन ट्रैप लगाएँ, मक्खी लगे फल रोज़ तोड़कर गहरे गड्ढे में दबाएँ, और गर्मी में हल्की जुताई से मिट्टी के प्यूपा नष्ट करें। दवा की ज़रूरत हो तो लेबल और KVK की सलाह से ही लें।"),
    ("लौकी के पौधे में लाल कीड़ा लगे तो क्या करें?",
     "लाल कीड़ा <strong>लाल कद्दू भृंग</strong> है, जो जमाव के तुरंत बाद छोटे पौधों की पत्तियाँ खाता है। PAU के अध्ययन में गोबर के कंडे की राख का हफ़्ते के अंतर पर भुरकाव कारगर पाया गया; सुबह ओस में राख डालने से वह पत्तियों पर टिकती है।"),
    ("लौकी को मचान पर उगाने से क्या फायदा है?",
     "मचान पर लौकी का फल <strong>सीधा, एक-सा हरा और सड़न से बचा</strong> रहता है, तोड़ाई आसान होती है और हवा-धूप मिलने से रोग कम लगते हैं। नीचे की ज़मीन पर धनिया-पालक जैसी छोटी फसल भी ली जा सकती है।"),
    ("क्या कड़वी लौकी का जूस पीना खतरनाक है?",
     "हाँ, <strong>ICMR की चेतावनी</strong> है कि कड़वी लगने वाली लौकी का जूस गंभीर बीमारी कर सकता है। जूस से पहले छोटा टुकड़ा चखें, कड़वी हो तो फेंक दें, और पीने के बाद तबियत ख़राब लगे तो तुरंत डॉक्टर के पास जाएँ।"),
]

ARTICLE = {
    "slug": "lauki-ki-kheti",
    "date": "2026-12-01",
    "date_label": "दिसंबर 2026",
    "read_time": 11,
    "word_count": 2500,
    "lang": "hi",

    "section": "सब्ज़ी की खेती",
    "cat_label": "सब्ज़ी की खेती",
    "cat_query": "sabji",
    "breadcrumb_leaf": "लौकी की खेती",

    "title": "लौकी की खेती कैसे करें? फ़रवरी-मार्च बुवाई, किस्में, मचान, फल मक्खी",
    "description": "लौकी की बुवाई फ़रवरी-मार्च और जून-जुलाई में; अगेती के लिए दिसंबर-जनवरी में ढकी नर्सरी। काशी गंगा, पूसा नवीन जैसी किस्में, मचान, फल मक्खी व लाल भृंग से बचाव।",
    "keywords": "लौकी की खेती, lauki ki kheti, लौकी की बुवाई कब करें, lauki kab boye, लौकी की उन्नत किस्में, काशी गंगा, पूसा नवीन, bottle gourd farming, लौकी में फल मक्खी, lauki ke fal gir jate hain, लौकी मचान, लौकी में लाल कीड़ा",

    "og_title": "लौकी की खेती — बुवाई, किस्में, मचान, कीट और तोड़ाई | KrashiMitra.in",
    "og_desc": "फ़रवरी-मार्च में बुवाई, मचान पर सीधे फल, और फल लगने से पहले फल मक्खी का इंतज़ाम — लौकी का पूरा तरीका।",

    "hero_image": ("images/articles/lauki-ki-kheti.webp",
                   "आंध्र प्रदेश के एक खेत में मचान से लटकती सीधी लौकी",
                   "आंध्र प्रदेश के एक खेत में मचान से लटकती लौकी — फल ज़मीन से नहीं छूता, इसलिए सीधा रहता है। बाईं ओर धारीदार फल तोरई जैसी बेल के लगते हैं।"),

    "headline": "लौकी की खेती — बुवाई का समय, उन्नत किस्में, मचान, कीट से बचाव और तोड़ाई",
    "headline_en": "Bottle Gourd (Lauki) Farming — Sowing Time, Varieties, Trellis, Pest Control and Harvest",
    "schema_desc": "लौकी की खेती की पूरी जानकारी: गर्मी, बरसात और अगेती (लो टनल) फसल का समय, काशी गंगा-काशी कीर्ति-पूसा नवीन जैसी किस्में, नाली-मेड़ विधि, मचान, परागण, लाल कद्दू भृंग, फल मक्खी, मोज़ेक, तोड़ाई और बिक्री।",
    "schema_keywords": ["लौकी की खेती", "lauki ki kheti", "bottle gourd farming", "लौकी की किस्में", "लौकी फल मक्खी"],

    "h1": "लौकी की खेती — बुवाई से तोड़ाई तक",
    "h1_en": "Bottle Gourd (Lauki) Farming — From Sowing to Harvest",
    "share_title": "लौकी की खेती — फ़रवरी-मार्च बुवाई, मचान और फल मक्खी से बचाव",
    "hero_excerpt": "लौकी महीनों तक हर 3–4 दिन नक़द देती है। पर फल मक्खी लगी या टेढ़ी लौकी आधे भाव पर भी मुश्किल से बिकती है — फ़र्क मचान और समय पर बचाव से आता है।",
    "lede_h2": "लौकी की खेती — एक नज़र में",

    "badges": [("badge-season", "🗓️ फ़रवरी-मार्च · जून-जुलाई"),
               ("badge-location", "📍 पूरे भारत में"),
               ("badge-disease", "🪰 फल मक्खी से सावधान")],

    "quick_facts": [("", "🗓️", "फ़र–मार्च", "गर्मी की बुवाई"),
                    ("warn", "🧺", "3–4 दिन", "तोड़ाई का अंतर"),
                    ("danger", "🪰", "फल से पहले", "फल मक्खी ट्रैप")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("bottle-gourd", "लौकी का भाव"), ("bitter-gourd", "करेले का भाव")],

    "card": {
        "emoji": "🥒",
        "bg": "#ecfdf5",
        "accent": "#16a34a",
        "tag": "लौकी · खेती",
        "tag_bg": "#dcfce7",
        "tag_color": "#15803d",
        "title": "लौकी की खेती — बुवाई, किस्में, मचान और फल मक्खी",
        "cats": "sabji",
        "keywords": "लौकी lauki घीया bottle gourd खेती बुवाई काशी गंगा पूसा नवीन मचान फल मक्खी लाल भृंग मोज़ेक तोड़ाई",
    },

    "related": [
        (f"{SITE}/articles/december-me-kaun-si-sabji-lagaye", "#059669", "🥬", "दिसंबर · बुवाई",
         "दिसंबर में कौन सी सब्जी लगाएं — ढकी नर्सरी और लो टनल"),
        (f"{SITE}/articles/tamatar-ki-kheti", "#dc2626", "🍅", "टमाटर · खेती",
         "टमाटर की खेती — पूरी जानकारी"),
        (f"{SITE}/articles/beej-upchar-vidhi", "#ca8a04", "🌱", "बीज · उपचार",
         "बीज उपचार विधि — बुवाई से पहले"),
        (f"{SITE}/articles/pmksy-drip-sinchai-subsidy", "#0284c7", "💧", "ड्रिप · सब्सिडी",
         "ड्रिप सिंचाई सब्सिडी — कैसे आवेदन करें"),
        (f"{SITE}/bhav/bottle-gourd", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "लौकी का आज का मंडी भाव — राज्यवार रेट"),
        (f"{SITE}/chat", "#2e7d32", "🤖", "AI · सहायता",
         "फसल की फोटो भेजें — AI से तुरंत पहचान"),
    ],
}
