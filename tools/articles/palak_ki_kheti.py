# -*- coding: utf-8 -*-
# ============================================================
# पालक की खेती — sowing, varieties, cuttings, care, selling
#
# Why this topic (1 Dec 2026): the site had no spinach page while
# /bhav/spinach is live, and Dec–Feb is peak palak season in the plains. It is
# the most-named crop on december-me-kaun-si-sabji-lagaye, which links here.
# Topic agreed with the parallel sessions (06 phool-gobhi, d3 bhindi).
#
# Sources:
#   · IARI rabi advisory (Nov) — All Green and Pusa Bharti for sowing now.
#   · ICAR Indian Horticulture, "Pusa Vilayati Palak" — the true spinach
#     (Spinacia oleracea) variety; Indian palak is mostly spinach beet
#     (Beta vulgaris var. bengalensis).
#   · Extension/variety notes (CIARI Palak bulletin, Tractor Karvan, Krishi
#     Jagran, agromind notes): plains sowing Sep–Nov (leafy crop continues
#     through winter), hills Mar–May and Aug–Sep; Pusa Jyoti first cut ~30
#     days then 6–8 cuttings ~15 days apart; Pusa Bharti flowers 20–25 days
#     later than Pusa Jyoti (longer harvest), Oct–Mar; Pusa Harit for hills;
#     Jobner Green; seed: about 10–15 kg in a hectare for winter, more
#     (~25–30 kg) for a summer crop.
# Seed quantities are written "in a hectare", never as a per-unit dose.
# No fertiliser amount (LEGAL_RULES §2), no yields, no prices (§3).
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
      <strong>पालक की खेती</strong> सर्दी की सबसे जल्दी नक़द देने वाली खेती है। बुवाई के लगभग
      <strong>25–30 दिन</strong> में पहली कटाई, और फिर लगभग हर 15 दिन पर नई कटाई — एक बार बोया पालक
      पूरी सर्दी हरी पत्ती देता रहता है। उत्तर भारत के मैदानों में इसकी मुख्य बुवाई
      <strong>सितंबर से नवंबर</strong> में होती है, और पत्ती के लिए पूरी सर्दी बोया जाता है।
    </p>
    <p>
      पर ज़्यादातर किसान पालक से उतनी कटाई नहीं ले पाते जितनी ले सकते हैं — क्योंकि पौधा जल्दी
      <strong>फूल (डंठल) पर आ जाता है</strong>, या कटाई बहुत नीचे से होती है और दोबारा पत्ती नहीं निकलती।
      इस लेख में किस्म चुनने से कटाई के सही तरीके और बिक्री तक सब एक जगह है।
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

  <!-- TWO KINDS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🔍</span>
      <h2>देसी पालक और विलायती पालक — क्या फ़र्क है?</h2>
    </div>
    <p>
      भारत के बाज़ार में जिसे "पालक" कहते हैं, वह ज़्यादातर <strong>देसी पालक</strong> है — वानस्पतिक रूप से
      यह चुकंदर के परिवार का पौधा है। असली <strong>विलायती पालक</strong> (स्पिनैच) अलग पौधा है, जो पहाड़ों
      और ठंडे इलाकों में ज़्यादा उगाया जाता है।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>पहलू</th><th>देसी पालक</th><th>विलायती पालक</th></tr>
      </thead>
      <tbody>
        <tr><td>वानस्पतिक नाम</td><td>Beta vulgaris var. bengalensis</td><td>Spinacia oleracea</td></tr>
        <tr><td>पत्ती</td><td>बड़ी, चिकनी, मोटी डंठल वाली</td><td>छोटी, कुछ नुकीली या सिकुड़ी</td></tr>
        <tr><td>कटाई</td><td class="healthy">कई बार कटाई</td><td>कम कटाई</td></tr>
        <tr><td>मैदानों में</td><td class="healthy">सर्दी में बहुत अच्छी, कुछ हद तक गर्मी भी</td><td class="diseased">गर्मी में जल्दी फूल पर</td></tr>
        <tr><td>किस्म के उदाहरण</td><td>ऑल ग्रीन, पूसा ज्योति, पूसा भारती, जोबनेर ग्रीन</td><td>पूसा विलायती पालक</td></tr>
      </tbody>
    </table>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>मंडी में देसी पालक ही ज़्यादा बिकता है।</strong> विलायती पालक की माँग ज़्यादातर बड़े शहरों,
        होटल और सुपरमार्केट में है। बोने से पहले अपनी मंडी में पूछ लें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- SOWING TIME -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>पालक की बुवाई कब करें?</h2>
    </div>
    <ul>
      <li><strong>उत्तर भारत के मैदान:</strong> मुख्य बुवाई सितंबर से नवंबर। पत्ती के लिए दिसंबर-जनवरी में भी बोया जाता है — ठंड में पत्ती अच्छी और फूल देर से आता है।</li>
      <li><strong>गर्मी की फसल:</strong> फ़रवरी-मार्च में भी बोया जाता है, पर गर्मी और लंबे दिन में पौधा जल्दी फूल पर आता है, इसलिए कटाई कम मिलती है और बीज ज़्यादा लगता है।</li>
      <li><strong>पहाड़:</strong> मार्च से मई और अगस्त-सितंबर।</li>
      <li><strong>लगातार बुवाई:</strong> पूरा खेत एक दिन न बोएँ। 15–20 दिन के अंतर पर छोटे-छोटे टुकड़ों में बोने से हर हफ़्ते बेचने लायक पत्ती रहती है और एक साथ माल आकर भाव नहीं गिरता।</li>
    </ul>
    <p>दिसंबर में और कौन सी सब्ज़ियाँ लगाई जा सकती हैं, यह <a href="/articles/december-me-kaun-si-sabji-lagaye">दिसंबर में कौन सी सब्जी लगाएं</a> में देखें।</p>
  </section>

  <hr class="section-divider" />

  <!-- VARIETIES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌱</span>
      <h2>पालक की उन्नत किस्में</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>किस्म</th><th>कहाँ से</th><th>ख़ासियत</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>ऑल ग्रीन</strong></td><td>IARI, नई दिल्ली</td><td>उत्तर भारत में सबसे जानी-पहचानी; कई कटाई; IARI की सर्दी की सलाह में शामिल</td></tr>
        <tr><td><strong>पूसा ज्योति</strong></td><td>IARI, नई दिल्ली</td><td>पहली कटाई लगभग 30 दिन में, फिर लगभग 15 दिन के अंतर पर 6–8 कटाई</td></tr>
        <tr><td><strong>पूसा भारती</strong></td><td>IARI, नई दिल्ली</td><td>पूसा ज्योति से लगभग 20–25 दिन देर से फूल पर आती है, इसलिए कटाई ज़्यादा दिन; अक्टूबर से मार्च</td></tr>
        <tr><td><strong>जोबनेर ग्रीन</strong></td><td>राजस्थान</td><td>उन्नत देसी किस्म</td></tr>
        <tr><td><strong>पूसा हरित</strong></td><td>—</td><td>पहाड़ी इलाकों के लिए; हल्के मौसम में साल भर</td></tr>
        <tr><td><strong>पूसा विलायती पालक</strong></td><td>IARI</td><td>असली (विलायती) पालक</td></tr>
      </tbody>
    </table>
    <div class="tip-box tip">
      <span class="tip-icon">🎯</span>
      <div class="tip-content">
        <strong>देर से फूलने वाली किस्म = ज़्यादा कटाई।</strong> जनवरी के बाद बोना हो या मार्च तक कटाई लेनी हो,
        तो पूसा भारती जैसी किस्म चुनें जो देर से डंठल निकालती है। बीज पक्के बिल वाली दुकान, सरकारी बीज भंडार
        या KVK से लें।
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
      <li><strong>मिट्टी:</strong> पानी-निकास वाली दोमट या बलुई दोमट। पालक हल्की खारी मिट्टी भी काफ़ी सह लेता है, पर पानी भरने वाली मिट्टी में जड़ गलती है।</li>
      <li><strong>जुताई:</strong> 2–3 जुताई से मिट्टी भुरभुरी करें। आख़िरी जुताई से पहले अच्छी सड़ी गोबर खाद या कम्पोस्ट मिलाएँ — पत्तेदार फसल को इससे सबसे ज़्यादा फ़ायदा होता है।</li>
      <li><strong>क्यारियाँ:</strong> छोटी समतल क्यारियाँ बनाएँ, ताकि हर कटाई के बाद हल्की सिंचाई आसानी से हो।</li>
      <li><strong>बीज भिगोना:</strong> देसी पालक का "बीज" असल में कई बीजों का कड़ा गुच्छा होता है। बुवाई से पहले रात भर पानी में भिगोने से जमाव जल्दी और एक साथ होता है।</li>
      <li><strong>बुवाई:</strong> कतार में बोना सबसे अच्छा — कतार से कतार लगभग 20–25 सेमी, बीज लगभग 2–3 सेमी गहरा। कतार में बोने से निराई और कटाई आसान होती है। छिटकवाँ बुवाई में बाद में घने पौधे उखाड़कर पतले करें।</li>
      <li><strong>बीज कितना:</strong> सर्दी की फसल के लिए एक हेक्टेयर (लगभग ढाई एकड़) में लगभग 10–15 किलो बीज बताया जाता है; गर्मी की फसल में इससे लगभग दोगुना। अपने इलाके की सिफ़ारिश KVK से पूछें।</li>
    </ul>
    <p><strong>कितनी खाद डालनी है, यह अपने खेत के मृदा स्वास्थ्य कार्ड (Soil Health Card) की सिफ़ारिश से तय करें, या अपने KVK / कृषि विभाग से पूछें।</strong> मिट्टी जाँच का तरीका <a href="/articles/mitti-jaanch-soil-health-card">मिट्टी जाँच</a> में है।</p>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        <strong>पत्तेदार सब्ज़ी में ज़्यादा यूरिया न डालें।</strong> ज़्यादा नाइट्रोजन से पत्ती में नाइट्रेट
        बढ़ता है, जो खाने वाले के लिए अच्छा नहीं, और पत्ती जल्दी गलती है। कटाई से ठीक पहले यूरिया बिल्कुल न
        दें। हर कटाई के बाद खाद देनी हो तो उसकी मात्रा और समय KVK से पूछें।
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

  <!-- CUTTING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">✂️</span>
      <h2>कटाई का सही तरीका — ज़्यादा कटाई का राज़</h2>
    </div>
    <p>
      पालक से कितनी बार पत्ती मिलेगी, यह सबसे ज़्यादा <strong>कटाई के तरीके</strong> पर निर्भर है।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>पहलू</th><th>❌ ग़लत तरीका</th><th>✅ सही तरीका</th></tr>
      </thead>
      <tbody>
        <tr><td>पहली कटाई कब</td><td class="diseased">पत्ती बहुत बड़ी और सख़्त होने के बाद</td><td class="healthy">बुवाई के लगभग 25–30 दिन बाद, कोमल पत्ती पर</td></tr>
        <tr><td>कितनी ऊँचाई से</td><td class="diseased">ज़मीन से सटाकर, बीच की कली समेत</td><td class="healthy">ज़मीन से लगभग 5–7 सेमी ऊपर, बीच की कली बचाकर</td></tr>
        <tr><td>अगली कटाई</td><td class="diseased">देर से — पत्ती पीली और मोटी</td><td class="healthy">लगभग 15 दिन के अंतर पर</td></tr>
        <tr><td>कटाई के बाद</td><td class="diseased">पानी नहीं</td><td class="healthy">हल्की सिंचाई — नई पत्ती जल्दी</td></tr>
        <tr><td>औज़ार</td><td class="diseased">हाथ से उखाड़ना</td><td class="healthy">तेज़ दराँती या चाकू</td></tr>
      </tbody>
    </table>
    <p>
      जब पौधे के बीच से मोटा डंठल (फूल का तना) निकलने लगे, तो पत्ती कड़वी और छोटी होने लगती है — उस
      टुकड़े की आख़िरी कटाई कर लें और खेत अगली फसल के लिए तैयार करें।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- IRRIGATION + WEEDS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">💧</span>
      <h2>सिंचाई और निराई</h2>
    </div>
    <ul>
      <li><strong>पहली सिंचाई:</strong> बुवाई के बाद हल्की, ताकि जमाव एक साथ हो। पपड़ी जमी हो तो हल्की सिंचाई से तोड़ें।</li>
      <li><strong>बाद में:</strong> सर्दी में लगभग 8–12 दिन पर, मिट्टी देखकर; गर्मी में 4–6 दिन पर। हर कटाई के बाद हल्का पानी ज़रूर दें।</li>
      <li><strong>पानी न भरे:</strong> कोहरे वाले दिनों में भारी सिंचाई से जड़ गलती है और पत्तियों पर धब्बे बढ़ते हैं।</li>
      <li><strong>पाला:</strong> पाले की आशंका वाली रात से पहले शाम को हल्की सिंचाई — <a href="/articles/pala-tushar-se-fasal-bachav">पाले से फसल बचाव</a> देखें।</li>
      <li><strong>निराई:</strong> पहली कटाई से पहले एक-दो निराई। बथुआ जैसे खरपतवार पालक के साथ कट जाएँ तो माल की छँटाई में समय लगता है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- PESTS + DISEASES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🐛</span>
      <h2>कीट और रोग — पहचान और पहले उपाय</h2>
    </div>
    <ul>
      <li><strong>पत्ती धब्बा (सर्कोस्पोरा):</strong> पत्तियों पर छोटे गोल भूरे धब्बे, बीच में हल्के रंग के — ऐसी पत्ती का भाव गिरता है। रोगी पत्तियाँ अलग करें, घनी बुवाई न करें, ऊपर से पानी न दें।</li>
      <li><strong>माहू (एफ़िड):</strong> पत्ती के नीचे छोटे हरे-काले कीड़े, पत्ती सिकुड़ती है; सर्दी के आख़िर में ज़्यादा। शुरू में ही प्रभावित पौधे हटाएँ।</li>
      <li><strong>पत्ती खाने वाली इल्ली:</strong> पत्तियों में छेद। सुबह हाथ से इल्ली चुनकर नष्ट करना छोटे खेत में सबसे सस्ता उपाय है।</li>
      <li><strong>जड़ और तना गलन:</strong> पौधे मुरझाकर गिरते हैं, ख़ासकर पानी भरने पर। पानी-निकास और बीज उपचार (<a href="/articles/beej-upchar-vidhi">बीज उपचार विधि</a>) से बचाव।</li>
    </ul>
    <p><strong>पालक हर 15 दिन में काटकर सीधे खाया जाता है, इसलिए दवा से बचना ही सबसे अच्छा है।</strong> ज़रूरत लगे तो पहचान पक्की करके ही दवा लें — कौन सी दवा, कितनी मात्रा और कटाई से पहले की प्रतीक्षा अवधि दवा के पैक पर छपे लेबल से लें, या अपने KVK / कृषि विभाग से पूछें। रोगी पत्ती की फोटो भेजकर पहचान के लिए <a href="/chat">KrashiMitra AI</a> से पूछ सकते हैं।</p>
  </section>

  <hr class="section-divider" />

  <!-- SELLING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🧺</span>
      <h2>कटाई के बाद और बिक्री</h2>
    </div>
    <ul>
      <li><strong>कब काटें:</strong> सुबह जल्दी, ओस सूखने के बाद। दोपहर में कटी पत्ती जल्दी मुरझाती है।</li>
      <li><strong>गड्डी बाँधना:</strong> पीली, छेद वाली और धब्बेदार पत्तियाँ निकालकर एक जैसी गड्डियाँ बाँधें — साफ़ गड्डी का भाव बेहतर मिलता है।</li>
      <li><strong>ताज़ा रखना:</strong> छाया में, गीली बोरी या टाट से ढककर। पत्ती पर पानी भरा न रहे, वरना गलने लगती है।</li>
      <li><strong>उसी दिन बेचें:</strong> पालक एक-दो दिन में मुरझा जाता है। पास की मंडी, सब्ज़ी विक्रेता या सीधे ग्राहक।</li>
      <li><strong>भाव देखें:</strong> सर्दी में आवक बढ़ने पर भाव हफ़्ते-हफ़्ते बदलता है। <a href="/bhav/spinach">पालक का मंडी भाव</a> देखकर तय करें — ये सरकारी आँकड़ों से सिर्फ़ जानकारी के लिए हैं; असली भाव मंडी में बोली से तय होता है।</li>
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
      <li><strong>ज़मीन से सटाकर कटाई</strong> — बीच की कली कट जाती है और पौधा दोबारा पत्ती नहीं देता।</li>
      <li><strong>कटाई से पहले यूरिया</strong> — पत्ती में नाइट्रेट बढ़ता है और पत्ती जल्दी गलती है।</li>
      <li><strong>पूरा खेत एक साथ बोना</strong> — एक हफ़्ते में सारा माल, भाव गिरा।</li>
      <li><strong>देर से बोने पर जल्दी फूलने वाली किस्म</strong> — जनवरी के बाद पूसा भारती जैसी देर से फूलने वाली किस्म लें।</li>
      <li><strong>कोहरे में भारी सिंचाई</strong> — जड़ गलन और पत्ती धब्बा बढ़ते हैं।</li>
      <li><strong>दवा छिड़ककर तुरंत कटाई</strong> — लेबल की प्रतीक्षा अवधि से पहले कटी पत्ती खाने वाले के लिए ख़तरनाक।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>पालक का कैलेंडर (उत्तर भारत के मैदान)</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>सितंबर – अक्टूबर</td><td>पहली बुवाई; बीज भिगोकर कतार में</td></tr>
        <tr><td>अक्टूबर – नवंबर</td><td>पहली कटाई (बुवाई के ~25–30 दिन बाद); दूसरा टुकड़ा बोएँ</td></tr>
        <tr><td>दिसंबर – जनवरी</td><td>हर ~15 दिन कटाई; पाले से बचाव; नए टुकड़े में बुवाई</td></tr>
        <tr><td>फ़रवरी</td><td>देर से फूलने वाली किस्म की बुवाई; माहू की निगरानी</td></tr>
        <tr><td>मार्च</td><td>डंठल निकलने पर आख़िरी कटाई; गर्मी की फसल के लिए ज़्यादा बीज</td></tr>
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
      पालक में तीन बातें याद रखें: <strong>टुकड़ों में लगातार बुवाई</strong>, <strong>ज़मीन से 5–7 सेमी ऊपर
      कटाई</strong> और <strong>हर कटाई के बाद हल्की सिंचाई</strong>। साथ में देर से फूलने वाली किस्म और कम
      यूरिया — तो एक बुवाई से पूरी सर्दी पत्ती मिलती है।
    </p>
    <p><strong>पालक में कमाई बुवाई से नहीं, कटाई की गिनती से होती है — और वह कटाई के तरीके पर टिकी है।</strong></p>
  </section>
"""

FAQS = [
    ("पालक की बुवाई कब करें?",
     "उत्तर भारत के मैदानों में पालक की मुख्य बुवाई <strong>सितंबर से नवंबर</strong> में होती है, और पत्ती के लिए दिसंबर-जनवरी में भी बोया जाता है। फ़रवरी-मार्च में भी बो सकते हैं, पर गर्मी में पौधा जल्दी फूल पर आता है और कटाई कम मिलती है।"),
    ("पालक कितने दिन में तैयार होता है?",
     "पालक की पहली कटाई बुवाई के <strong>लगभग 25–30 दिन</strong> बाद हो जाती है। इसके बाद लगभग हर 15 दिन पर नई कटाई मिलती है; पूसा ज्योति जैसी किस्म में 6–8 कटाई तक बताई गई हैं।"),
    ("पालक की सबसे अच्छी किस्म कौन सी है?",
     "उत्तर भारत में IARI की <strong>ऑल ग्रीन, पूसा ज्योति और पूसा भारती</strong> लोकप्रिय हैं; जोबनेर ग्रीन भी उगाई जाती है। पूसा भारती देर से फूल पर आती है, इसलिए कटाई ज़्यादा दिन मिलती है।"),
    ("पालक को कैसे काटें ताकि दोबारा उगे?",
     "पालक को <strong>ज़मीन से लगभग 5–7 सेमी ऊपर</strong> तेज़ दराँती से काटें और बीच की कली न काटें। कटाई के बाद हल्की सिंचाई करें — लगभग 15 दिन में अगली कटाई लायक नई पत्ती आ जाती है।"),
    ("एक हेक्टेयर में पालक का कितना बीज लगता है?",
     "सर्दी की फसल के लिए <strong>एक हेक्टेयर (लगभग ढाई एकड़) में लगभग 10–15 किलो बीज</strong> बताया जाता है; गर्मी की फसल में इससे लगभग दोगुना। अपने इलाके की सिफ़ारिश KVK से पक्की करें।"),
    ("पालक में डंठल (फूल) जल्दी क्यों आ जाता है?",
     "पालक में डंठल <strong>गर्मी और लंबे दिनों</strong> में जल्दी आता है, इसलिए देर से बुवाई या गर्मी की फसल में कटाई कम मिलती है। देर से फूलने वाली किस्म (जैसे पूसा भारती) और समय पर कटाई से यह टलता है।"),
    ("देसी पालक और विलायती पालक में क्या अंतर है?",
     "भारत में आम <strong>देसी पालक</strong> चुकंदर के परिवार का पौधा है जिसकी बड़ी चिकनी पत्ती कई बार कटती है, जबकि <strong>विलायती पालक</strong> (स्पिनैच) अलग पौधा है जो ठंडे इलाकों में अच्छा होता है और गर्मी में जल्दी फूल पर आता है।"),
    ("पालक की पत्तियों पर भूरे धब्बे क्यों आते हैं?",
     "पालक की पत्तियों पर छोटे गोल भूरे धब्बे ज़्यादातर <strong>सर्कोस्पोरा पत्ती धब्बा</strong> नाम के फफूँद रोग से आते हैं, जो नमी और घनी बुवाई में बढ़ता है। रोगी पत्तियाँ हटाएँ, ऊपर से पानी न दें, और दवा की ज़रूरत हो तो लेबल व KVK की सलाह से ही लें।"),
]

ARTICLE = {
    "slug": "palak-ki-kheti",
    "date": "2026-12-01",
    "date_label": "दिसंबर 2026",
    "read_time": 10,
    "word_count": 2300,
    "lang": "hi",

    "section": "सब्ज़ी की खेती",
    "cat_label": "सब्ज़ी की खेती",
    "cat_query": "sabji",
    "breadcrumb_leaf": "पालक की खेती",

    "title": "पालक की खेती कैसे करें? बुवाई, किस्में और 25–30 दिन में पहली कटाई",
    "description": "पालक की बुवाई सितंबर-नवंबर, पहली कटाई 25–30 दिन में, फिर हर ~15 दिन। ऑल ग्रीन, पूसा ज्योति, पूसा भारती किस्में, सही कटाई का तरीका और बिक्री।",
    "keywords": "पालक की खेती, palak ki kheti, पालक की बुवाई कब करें, palak kab boye, पालक की उन्नत किस्में, ऑल ग्रीन पालक, पूसा ज्योति, पूसा भारती, spinach farming india, पालक कितने दिन में तैयार होता है, palak ki katai",

    "og_title": "पालक की खेती — बुवाई, किस्में, कटाई और बिक्री | KrashiMitra.in",
    "og_desc": "25–30 दिन में पहली कटाई, फिर हर 15 दिन। ज़मीन से 5–7 सेमी ऊपर कटाई ही ज़्यादा कटाई का राज़ है।",

    "hero_image": ("images/articles/palak-ki-kheti.webp",
                   "लालबाग, बेंगलुरु में नाम-पट्टी के साथ विलायती पालक के पौधे, जिनमें फूल के डंठल निकल आए हैं",
                   "लालबाग, बेंगलुरु (जनवरी 2012) में विलायती पालक (Spinacia oleracea) — पौधों में फूल के लंबे डंठल निकल आए हैं। इस हालत में पत्ती छोटी और कड़वी होने लगती है।"),

    "headline": "पालक की खेती — बुवाई का समय, उन्नत किस्में, कटाई का सही तरीका और बिक्री",
    "headline_en": "Spinach (Palak) Farming in India — Sowing Time, Varieties, Cutting Method and Selling",
    "schema_desc": "पालक की खेती की पूरी जानकारी: देसी और विलायती पालक, सितंबर-नवंबर बुवाई, ऑल ग्रीन-पूसा ज्योति-पूसा भारती किस्में, बीज भिगोना, कतार में बुवाई, 25–30 दिन में पहली कटाई, 5–7 सेमी ऊपर कटाई, सिंचाई, पत्ती धब्बा व माहू, और बिक्री।",
    "schema_keywords": ["पालक की खेती", "palak ki kheti", "spinach farming India", "पालक की किस्में", "पालक की कटाई"],

    "h1": "पालक की खेती — बुवाई से कटाई और बिक्री तक",
    "h1_en": "Spinach (Palak) Farming — From Sowing to Cutting and Selling",
    "share_title": "पालक की खेती — 25–30 दिन में पहली कटाई, फिर हर 15 दिन",
    "hero_excerpt": "एक बार बोया पालक पूरी सर्दी पत्ती देता है। पर ज़मीन से सटाकर काटने या जल्दी फूलने वाली किस्म से आधी कटाई हाथ से निकल जाती है।",
    "lede_h2": "पालक की खेती — एक नज़र में",

    "badges": [("badge-season", "🗓️ सितंबर – नवंबर"),
               ("badge-location", "📍 पूरे भारत में"),
               ("badge-disease", "✂️ हर 15 दिन कटाई")],

    "quick_facts": [("", "🗓️", "सितं–नवं", "मुख्य बुवाई"),
                    ("warn", "✂️", "25–30 दिन", "पहली कटाई"),
                    ("danger", "📏", "5–7 सेमी", "ऊपर से काटें")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("spinach", "पालक का भाव")],

    "card": {
        "emoji": "🥬",
        "bg": "#ecfdf5",
        "accent": "#15803d",
        "tag": "पालक · खेती",
        "tag_bg": "#dcfce7",
        "tag_color": "#166534",
        "title": "पालक की खेती — बुवाई, किस्में और 25–30 दिन में कटाई",
        "cats": "sabji",
        "keywords": "पालक palak spinach खेती बुवाई ऑल ग्रीन पूसा ज्योति पूसा भारती कटाई पत्ती धब्बा माहू विलायती पालक",
    },

    "related": [
        (f"{SITE}/articles/december-me-kaun-si-sabji-lagaye", "#059669", "🥬", "दिसंबर · बुवाई",
         "दिसंबर में कौन सी सब्जी लगाएं — पूरी सूची"),
        (f"{SITE}/articles/methi-ki-kheti", "#059669", "🌿", "मेथी · खेती",
         "मेथी की खेती — बुवाई से बिक्री तक"),
        (f"{SITE}/articles/dhaniya-ki-kheti-mp", "#16a34a", "🌱", "धनिया · खेती",
         "धनिया की खेती — बुवाई से बिक्री तक"),
        (f"{SITE}/articles/pala-tushar-se-fasal-bachav", "#0369a1", "❄️", "पाला · बचाव",
         "पाले से फसल कैसे बचाएँ"),
        (f"{SITE}/bhav/spinach", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "पालक का आज का मंडी भाव — राज्यवार रेट"),
        (f"{SITE}/chat", "#2e7d32", "🤖", "AI · सहायता",
         "फसल की फोटो भेजें — AI से तुरंत पहचान"),
    ],
}
