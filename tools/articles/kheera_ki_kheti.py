# -*- coding: utf-8 -*-
# ============================================================
# खीरे की खेती — अगेती नर्सरी, बुवाई का समय, किस्में, फूल-फल की समस्या, कड़वापन, तोड़ाई
#
# Why this topic (22 Dec 2026): the early crop's covered nursery is sown in
# Dec–Jan and the open-field crop in the second half of February, so the page
# is up before the search wave. The site had no cucumber guide although
# /bhav/cucumbar-kheera is live. Agreed with three parallel sessions:
# 87c288 mentha, 72a34a summer moong, e7af1f sunflower.
#
# Sources:
#   · ICAR Indian Horticulture, May–June 2022, "Pusa Long Green" (Munshi,
#     Behera et al., IARI): sowing mid to end February and end of June; seed
#     1.5–2.0 kg a hectare; hills 45–60 cm apart, channels 2.0 m (2.5 m when
#     both sides are sown), 2–3 seeds 2 cm deep, thin at 8–10 cm height, earth
#     up, 2–3 hoeings; first picking 50–55 days (spring), 45–50 (kharif);
#     18.93 t a hectare in AICRP trials 2015-18, 34.93% over Pant Khira-1;
#     recommended for Punjab, UP, Bihar, Jharkhand, notified 2019; trellis in
#     kharif; bees are the main pollinators, two hives an acre; pollen lives
#     7–8 hours; downy mildew and virus are the main kharif problems.
#   · ICAR Indian Horticulture, March–April 2023 (IIVR): parthenocarpic
#     cucumber for net houses, Sept to mid-Dec and mid-Feb to April; Pusa
#     Seedless Cucumber-6, Pant Parthenocarpic Cucumber-2 and 3.
#   · Krishisewa (Lawwa and Singh, IARI Centre for Protected Cultivation): low
#     tunnel, pro-tray nursery Dec–Jan, 28–32 day seedlings at four leaves,
#     cucumber transplanted 3rd week Jan to 1st week Feb, ~30 days earlier,
#     rows 1.5–1.6 m, plants 50 cm, hoops 40–60 cm high, vents on the east
#     side, plastic off in Feb–March.
#   · NEDFi/NEC cucumber package: pH 5.5–6.8, 18–24 °C, water every 5–6 days,
#     average 80–120 q a hectare, seed 2.5–3.5 kg a hectare, mosaic virus and
#     fusarium wilt symptoms, red pumpkin beetle peak April–June.
#   · Agriculture.Institute lesson: fruit suffers above 35 °C; water matters
#     most at flowering and fruit growth; Pusa Uday 50–55 days, 15 cm fruit,
#     Pusa Barkha for kharif; pick every 2–3 days.
#   · Purdue / Oklahoma State extension: bitterness = cucurbitacin, rises with
#     dry soil, heat and uneven watering, strongest at the stem end.
#   · IIHR Bengaluru advisory: cue-lure traps, destroy infested fruit at every
#     picking. PAU study (also used on lauki-ki-kheti): ash on seedlings.
#
# The sources also print fungicide, insecticide and fertiliser amounts, some
# for molecules that are now banned. None is repeated here (LEGAL_RULES §2).
# Yields are labelled as trial or average figures; no price or profit (§3).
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
      <strong>खीरा</strong> उन गिनी-चुनी सब्ज़ियों में है जो बुवाई के दो महीने के अंदर पैसा देना शुरू कर देती है। उत्तर भारत में इसकी
      खुले खेत की बुवाई <strong>मध्य फरवरी से फरवरी के अंत तक</strong> होती है, और जो किसान सबसे पहले मंडी पहुँचना चाहते हैं वे
      <strong>दिसंबर–जनवरी</strong> में ही ढकी नर्सरी डाल देते हैं।
    </p>
    <p>
      खीरे में ज़्यादातर नुकसान तीन शिकायतों से होता है: फूल आते हैं पर फल नहीं लगते, फल कड़वा या टेढ़ा निकलता है, और बेल अचानक सूख जाती है।
      तीनों की वजह अलग है और ज़्यादातर का इलाज दवा नहीं है। इस लेख में बुवाई से तोड़ाई तक का तरीका है, और इन तीनों का जवाब भी।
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

  <!-- TIME -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>खीरा कब लगाएँ?</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>फसल</th><th>बुवाई का समय</th><th>पहली तोड़ाई</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>अगेती (लो टनल)</strong></td><td>दिसंबर–जनवरी में नर्सरी, जनवरी के तीसरे हफ़्ते से फरवरी के पहले हफ़्ते तक रोपाई</td><td>आम फसल से लगभग 30 दिन पहले</td></tr>
        <tr><td><strong>गर्मी (ज़ायद)</strong></td><td>मध्य फरवरी से फरवरी के अंत तक, सीधे खेत में</td><td>बुवाई के 50–55 दिन बाद</td></tr>
        <tr><td><strong>बरसात (ख़रीफ़)</strong></td><td>जून के अंत में</td><td>बुवाई के 45–50 दिन बाद</td></tr>
        <tr><td><strong>नेट हाउस (बिना बीज वाला खीरा)</strong></td><td>सितंबर से मध्य दिसंबर, और मध्य फरवरी से अप्रैल</td><td>किस्म के अनुसार</td></tr>
      </tbody>
    </table>
    <p>
      बेल की बढ़वार 18 से 24 डिग्री तापमान पर सबसे अच्छी होती है। पाला पौधे को मार देता है और 35 डिग्री से ऊपर फल की बढ़वार व क्वालिटी
      बिगड़ती है। इसीलिए मार्च के बाद बोई गई फसल अक्सर कमज़ोर रहती है: फूल आने तक लू शुरू हो चुकी होती है।
    </p>
    <div class="tip-box warning">
      <span class="tip-icon">❄️</span>
      <div class="tip-content"><strong>दिसंबर–जनवरी में खुले खेत में बीज न डालें।</strong> ठंडी, गीली मिट्टी में बीज जमने से पहले सड़ जाता है। इस समय सिर्फ़ ढकी नर्सरी काम करती है।</div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- VARIETIES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌱</span>
      <h2>खीरे की किस्में: खुले खेत और पॉलीहाउस का बीज अलग है</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>किस्म</th><th>किसके लिए</th><th>ख़ास बात</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>पूसा लॉन्ग ग्रीन</strong></td><td>पंजाब, उत्तर प्रदेश, बिहार, झारखंड; गर्मी और बरसात दोनों</td><td>हल्का हरा, 15–18 से.मी. फल। परीक्षणों में पंत खीरा-1 से लगभग 35% ज़्यादा उपज</td></tr>
        <tr><td><strong>पूसा उदय</strong></td><td>गर्मी और बरसात</td><td>लगभग 15 से.मी. के मध्यम फल, 50–55 दिन में तैयार</td></tr>
        <tr><td><strong>पूसा बरखा</strong></td><td>सिर्फ़ बरसात</td><td>ज़्यादा नमी और गर्मी सहने के लिए बनी</td></tr>
        <tr><td><strong>पंत संकर खीरा-1, पूसा संयोग</strong></td><td>खुला खेत</td><td>संकर (हाइब्रिड): बीज हर साल नया ख़रीदना पड़ता है</td></tr>
        <tr><td><strong>पूसा सीडलेस खीरा-6, पंत पार्थेनोकार्पिक खीरा-2 और 3</strong></td><td>सिर्फ़ नेट हाउस / पॉलीहाउस</td><td>बिना परागण के फल लगता है, फल में बीज नहीं</td></tr>
      </tbody>
    </table>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content"><strong>महँगा "सीडलेस" बीज खुले खेत में न लगाएँ।</strong> यह बीज बंद नेट हाउस के लिए है। खुले खेत में मधुमक्खी दूसरे खीरे का पराग ले आती है, तो फल में बीज पड़ सकते हैं और फल टेढ़ा हो सकता है। दुकानदार से पूछें कि पैकेट खुले खेत का है या पॉलीहाउस का, और पक्का बिल लें।</div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- EARLY NURSERY -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🪴</span>
      <h2>अगेती खीरा: ढकी नर्सरी और लो टनल</h2>
    </div>
    <p>यह तरीका उन इलाकों के लिए है जहाँ सर्दी में रात का तापमान 30–40 दिन तक 8 डिग्री से नीचे रहता है, यानी लगभग पूरा उत्तर भारत।</p>
    <ol>
      <li><strong>नर्सरी (दिसंबर–जनवरी):</strong> प्रो-ट्रे या छोटे पॉलीबैग में एक-एक बीज बोएँ और पॉलिथीन की छोटी सुरंग के अंदर रखें। खीरे की जड़ नाज़ुक होती है, इसलिए क्यारी से उखाड़कर रोपने वाली पौध न बनाएँ।</li>
      <li><strong>पौध की उम्र:</strong> 28–32 दिन की, चार पत्ती वाली पौध रोपें। इससे पुरानी पौध खेत में देर तक सँभलती है।</li>
      <li><strong>रोपाई:</strong> जनवरी के तीसरे हफ़्ते से फरवरी के पहले हफ़्ते तक, उठी हुई क्यारी पर। पौधे से पौधा 50 से.मी. और लाइन से लाइन 1.5–1.6 मीटर।</li>
      <li><strong>सुरंग लगाना:</strong> उसी दोपहर बाद तार या बाँस की कमानी (क्यारी से 40–60 से.मी. ऊँची) पर पारदर्शी पॉलिथीन चढ़ा दें।</li>
      <li><strong>हवा:</strong> दिन गरम होने लगे तो पूरब की तरफ़ ऊपर के हिस्से में हर 2.5–3 मीटर पर छोटे छेद करें। बंद सुरंग में धूप वाले दिन पौधा झुलस जाता है।</li>
      <li><strong>पॉलिथीन हटाना:</strong> रात की ठंड घटते ही फरवरी–मार्च में पूरी हटा दें। <strong>फूल आने पर मधुमक्खी अंदर न पहुँची, तो फल नहीं लगेगा।</strong></li>
    </ol>
    <p>इसमें पॉलिथीन, कमानी और मज़दूरी का ख़र्च अलग से है। पहली बार छोटे टुकड़े में करें और उसी साल अपने बाज़ार का भाव देखकर अगले साल बढ़ाएँ।</p>
  </section>

  <hr class="section-divider" />

  <!-- FIELD SOWING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚜</span>
      <h2>खेत की तैयारी और सीधी बुवाई</h2>
    </div>
    <ul>
      <li><strong>मिट्टी:</strong> पानी न रुकने वाली दोमट या बलुई दोमट, pH लगभग 5.5 से 6.8। जल्दी फसल चाहिए तो बलुई दोमट चुनें, वह फरवरी में जल्दी गरम होती है।</li>
      <li><strong>नाली:</strong> 2 मीटर की दूरी पर नाली बनाएँ और उसकी ढाल पर बीज लगाएँ। दोनों किनारों पर बोना हो तो नालियाँ 2.5 मीटर दूर रखें।</li>
      <li><strong>दूरी और गहराई:</strong> 45–60 से.मी. पर एक थाला, हर थाले में 2–3 बीज, 2 से.मी. गहरे। ज़्यादा गहरा बीज ठंडी मिट्टी में जमता नहीं।</li>
      <li><strong>बीज कितना:</strong> ICAR की पत्रिका एक हेक्टेयर में 1.5–2 किलो बताती है, यानी <strong>एक एकड़ में लगभग 600–800 ग्राम</strong>। कुछ दूसरी गाइड 2.5–3.5 किलो लिखती हैं। अच्छे जमाव वाला बीज हो तो कम में काम चल जाता है। हाइब्रिड में पैकेट पर लिखी मात्रा देखें।</li>
      <li><strong>छँटाई:</strong> पौधे 8–10 से.मी. के हों तो हर थाले में 1–2 मज़बूत पौधे छोड़कर बाक़ी काट दें। खींचकर न निकालें, बचे पौधे की जड़ हिलती है।</li>
      <li><strong>निराई और मिट्टी चढ़ाना:</strong> 2–3 बार हल्की गुड़ाई करें और जड़ पर मिट्टी चढ़ाएँ। खीरे की जड़ ऊपर ही रहती है, गहरी गुड़ाई उसे काट देती है।</li>
    </ul>
    <div class="tip-box tip">
      <span class="tip-icon">🪜</span>
      <div class="tip-content"><strong>बरसात की फसल को ज़मीन पर न फैलने दें।</strong> बाँस और जाली या तार पर चढ़ाएँ। फल मिट्टी से दूर रहता है, सीधा बनता है, पत्तियाँ जल्दी सूखती हैं और रोग कम लगता है।</div>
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

  <!-- WATER / NUTRITION -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">💧</span>
      <h2>सिंचाई और खाद</h2>
    </div>
    <ul>
      <li><strong>अंतर:</strong> गर्मी की फसल को लगभग हर 5–6 दिन पर हल्का पानी चाहिए। बलुई खेत या तेज़ लू में और जल्दी।</li>
      <li><strong>सबसे ज़रूरी समय:</strong> फूल आने और फल बढ़ने के दिन। इसी समय सूखा पड़ा तो फल टेढ़ा, छोटा और कड़वा होता है।</li>
      <li><strong>पानी नाली में रखें:</strong> तने और फल को भिगोने से सड़न और पत्ती के रोग बढ़ते हैं।</li>
      <li><strong>खाद:</strong> सड़ी गोबर की खाद खेत की तैयारी में डालें। नाइट्रोजन बाँटकर दें, एक हिस्सा 8–10 पत्ती की अवस्था पर। एक साथ ज़्यादा यूरिया से बेल और पत्ते बढ़ते हैं, फल कम लगते हैं।</li>
    </ul>
    <p><strong>कितनी खाद डालनी है, यह अपने खेत के मृदा स्वास्थ्य कार्ड (Soil Health Card) की सिफ़ारिश से तय करें, या अपने KVK / कृषि विभाग से पूछें।</strong></p>
  </section>

  <hr class="section-divider" />

  <!-- FLOWERS BUT NO FRUIT -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌼</span>
      <h2>फूल आते हैं पर खीरा नहीं लगता: क्यों?</h2>
    </div>
    <p>
      खीरे की एक ही बेल पर <strong>नर और मादा फूल अलग-अलग</strong> आते हैं। शुरू में ज़्यादातर नर फूल आते हैं और झड़ जाते हैं। यह बीमारी नहीं है।
      मादा फूल कुछ दिन बाद आता है, और उसी से फल बनता है।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>पहचान</th><th>नर फूल</th><th>मादा फूल</th></tr>
      </thead>
      <tbody>
        <tr><td>फूल के पीछे</td><td>सिर्फ़ पतली डंडी</td><td class="healthy">उँगली जैसा छोटा खीरा</td></tr>
        <tr><td>कैसे लगता है</td><td>गुच्छे में</td><td>आम तौर पर अकेला</td></tr>
        <tr><td>झड़ जाए तो</td><td class="healthy">सामान्य बात</td><td class="diseased">परागण नहीं हुआ, या पानी और गर्मी की मार</td></tr>
      </tbody>
    </table>
    <p><strong>मादा फूल पीला पड़कर झड़ रहा हो, तो ये तीन बातें जाँचें:</strong></p>
    <ul>
      <li><strong>मधुमक्खी आ रही है?</strong> परागण सुबह होता है, और पराग फूल खुलने के बाद 7–8 घंटे ही काम का रहता है। ICAR की पत्रिका एक एकड़ में कम से कम दो मधुमक्खी के बक्से रखने की सलाह देती है।</li>
      <li><strong>सुबह दवा तो नहीं छिड़की?</strong> फूल के समय सुबह का छिड़काव मधुमक्खी को मारता या भगाता है। ज़रूरी हो तो शाम को करें।</li>
      <li><strong>पानी और यूरिया:</strong> खेत सूखा है, या यूरिया ज़्यादा गया है? दोनों में मादा फूल टिकते नहीं।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- BITTER -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">😖</span>
      <h2>खीरा कड़वा क्यों हो जाता है?</h2>
    </div>
    <p>
      कड़वापन <strong>कुकुरबिटासिन</strong> नाम के तत्व से आता है। यह पत्ती, तने और जड़ में हमेशा रहता है। पौधे पर तनाव पड़ने पर फल में पहुँच जाता है,
      और डंठल वाले सिरे और छिलके के नीचे सबसे ज़्यादा होता है।
    </p>
    <ul>
      <li><strong>कभी सूखा, कभी भरा खेत:</strong> सबसे आम वजह। पानी बराबर अंतर पर दें।</li>
      <li><strong>तेज़ गर्मी:</strong> समय पर बुवाई करें, ताकि मुख्य तोड़ाई भीषण लू से पहले निकल जाए।</li>
      <li><strong>नमी उड़ना:</strong> लाइनों में पुआल या सूखी घास बिछाएँ। जड़ ठंडी और नम रहती है।</li>
      <li><strong>ज़्यादा पका फल:</strong> फल को बेल पर मोटा और पीला न होने दें।</li>
    </ul>
    <p>एक-दो फल कड़वे निकलें तो घबराएँ नहीं। पानी बराबर होने पर बाद के फल आम तौर पर ठीक आते हैं। बहुत कड़वा खीरा न खाएँ और न बेचें।</p>
  </section>

  <hr class="section-divider" />

  <!-- PESTS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🐛</span>
      <h2>कीट और रोग: पहचान और पहला कदम</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>समस्या</th><th>पहचान</th><th>पहले यह करें</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>लाल कद्दू भृंग (लालड़ी)</strong></td><td>छोटे पौधे की पत्ती में गोल-टेढ़े छेद। अप्रैल से जून में सबसे ज़्यादा</td><td>सुबह ठंड में सुस्त कीड़े हाथ से पकड़ें, छोटी पौध पर राख भुरकें</td></tr>
        <tr><td><strong>फल मक्खी</strong></td><td>फल पर सुई जैसा निशान, अंदर सफ़ेद इल्ली, फल टेढ़ा होकर सड़ता है</td><td>फल लगने से पहले क्यू-ल्योर ट्रैप लगाएँ, हर तोड़ाई में ख़राब फल चुनकर गहरा गाड़ें</td></tr>
        <tr><td><strong>माहू और सफ़ेद मक्खी</strong></td><td>पत्ती के नीचे झुंड, पत्ती मुड़ना, चिपचिपाहट</td><td>पीले चिपचिपे ट्रैप, खेत के किनारे की घास साफ़</td></tr>
        <tr><td><strong>मोज़ेक (विषाणु रोग)</strong></td><td>पत्ती पर हरे-पीले चकत्ते, बेल बौनी, फल बेढंगा</td><td>इसका कोई इलाज नहीं। बीमार पौधा तुरंत उखाड़ें और माहू रोकें</td></tr>
        <tr><td><strong>डाउनी मिल्ड्यू (मृदुरोमिल आसिता)</strong></td><td>पत्ती के ऊपर पीले कोणीय धब्बे, सुबह नीचे मटमैली फफूँद</td><td>बेल को चढ़ाएँ, हवा आने दें, शाम को पानी न दें, रोगी पत्ती हटाएँ</td></tr>
        <tr><td><strong>उकठा (फ्यूज़ेरियम)</strong></td><td>फूल-फल के समय बेल अचानक या 4–5 दिन में मुरझाए, तना ज़मीन के पास सिकुड़ा हो</td><td>पौधा उखाड़कर नष्ट करें, उस खेत में कद्दू वर्ग की फसल कुछ साल न लगाएँ</td></tr>
      </tbody>
    </table>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content"><strong>दवा आख़िरी रास्ता है।</strong> खीरा कच्चा खाया जाता है और हर 2–3 दिन पर टूटता है, इसलिए छिड़काव और तोड़ाई के बीच लेबल पर लिखा इंतज़ार का समय पूरा होना ज़रूरी है। रोगी पत्ती या फल लेकर KVK जाएँ और वही दवा लें जिसके लेबल पर खीरा लिखा हो। मात्रा और छिड़काव का तरीका दवा के पैक पर छपे लेबल से लें, या अपने KVK / कृषि विभाग से पूछें।</div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- HARVEST -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🧺</span>
      <h2>तोड़ाई, पैदावार और बिक्री</h2>
    </div>
    <ul>
      <li><strong>कब तोड़ें:</strong> फल हरा, कड़ा और कोमल हो, और बीज नरम हों। पीला पड़ता फल देर हो जाने की निशानी है।</li>
      <li><strong>कितने दिन पर:</strong> पूरे मौसम में हर 2–3 दिन पर। एक भी फल बेल पर पकने छोड़ा, तो बेल नए फल देना कम कर देती है।</li>
      <li><strong>कैसे:</strong> सुबह, चाकू या कैंची से थोड़ी डंठल के साथ। खींचने से बेल टूटती है।</li>
      <li><strong>रखना:</strong> तुरंत छाया में ले जाएँ। सीधे, एक साइज़ के फल अलग और टेढ़े फल अलग रखें। दोनों को मिलाने पर पूरे माल का भाव टेढ़े वाले का लगता है।</li>
    </ul>
    <table class="article-table">
      <thead>
        <tr><th>आँकड़ा</th><th>एक हेक्टेयर में</th><th>एक एकड़ में (लगभग)</th></tr>
      </thead>
      <tbody>
        <tr><td>आम औसत</td><td>80–120 क्विंटल</td><td>32–49 क्विंटल</td></tr>
        <tr><td>पूसा लॉन्ग ग्रीन, सरकारी परीक्षणों का औसत</td><td>लगभग 189 क्विंटल</td><td>लगभग 77 क्विंटल</td></tr>
      </tbody>
    </table>
    <p>
      परीक्षण की उपज अच्छी देखभाल में मिलती है, इसलिए अपना हिसाब औसत वाली लाइन से लगाएँ। बेचने से पहले
      <a href="/bhav/cucumbar-kheera">खीरे का आज का मंडी भाव</a> देख लें। खीरे का भाव हफ़्ते भर में भी काफ़ी बदल जाता है।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- MISTAKES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚫</span>
      <h2>ये गलतियाँ कभी न करें</h2>
    </div>
    <ul>
      <li><strong>जनवरी में खुले खेत की बुवाई:</strong> बीज सड़ता है और दोबारा बोना पड़ता है।</li>
      <li><strong>फूल आने के बाद भी सुरंग बंद रखना:</strong> मधुमक्खी नहीं पहुँचती, मादा फूल झड़ जाते हैं।</li>
      <li><strong>नर फूल झड़ते देखकर दवा छिड़कना:</strong> पैसा भी जाता है और मधुमक्खी भी।</li>
      <li><strong>कई दिन सुखाकर एक साथ पानी भरना:</strong> फल कड़वे और टेढ़े होते हैं।</li>
      <li><strong>लौकी, कद्दू, तोरई के बाद उसी खेत में खीरा:</strong> फल मक्खी और उकठा दोनों वहीं इंतज़ार कर रहे होते हैं।</li>
      <li><strong>ख़राब फल खेत की मेड़ पर फेंकना:</strong> उसी से फल मक्खी की अगली पीढ़ी निकलती है।</li>
      <li><strong>हाइब्रिड खीरे का बीज बचाकर बोना:</strong> अगली फसल एक जैसी नहीं आती।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📅</span>
      <h2>गर्मी के खीरे का कैलेंडर (उत्तर भारत)</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>दिसंबर के अंत–जनवरी</td><td>अगेती फसल की ढकी नर्सरी, मिट्टी की जाँच, बीज की ख़रीद</td></tr>
        <tr><td>जनवरी का तीसरा हफ़्ता–फरवरी का पहला हफ़्ता</td><td>लो टनल में 28–32 दिन की पौध की रोपाई</td></tr>
        <tr><td>मध्य–अंत फरवरी</td><td>खुले खेत में सीधी बुवाई</td></tr>
        <tr><td>मार्च</td><td>छँटाई, गुड़ाई, मिट्टी चढ़ाना, लालड़ी की निगरानी, सुरंग हटाना, फल मक्खी के ट्रैप</td></tr>
        <tr><td>अप्रैल</td><td>सीधी बुवाई वाली फसल की पहली तोड़ाई, हर 5–6 दिन पर पानी</td></tr>
        <tr><td>मई</td><td>हर 2–3 दिन पर तोड़ाई, पुआल की परत, ख़राब फल गाड़ना</td></tr>
        <tr><td>जून</td><td>पुरानी बेलें हटाना, और महीने के अंत में बरसात की फसल की बुवाई</td></tr>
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
      खीरे में तीन काम सबसे ज़्यादा फ़र्क़ डालते हैं। <strong>समय पर बुवाई</strong>, ताकि तोड़ाई लू से पहले निकले।
      <strong>बराबर अंतर पर पानी</strong>, ताकि फल सीधा और मीठा रहे। और <strong>मधुमक्खी की हिफ़ाज़त</strong>, क्योंकि खुले खेत में
      उसके बिना फल नहीं बनता।
    </p>
    <p><strong>अभी का काम: अगेती फसल लेनी है तो इसी हफ़्ते नर्सरी डालें, नहीं तो बीज लाकर मध्य फरवरी का इंतज़ार करें।</strong></p>
    <p><small>यह सामान्य जानकारी है, आपके खेत के लिए सिफ़ारिश या कमाई का वादा नहीं। मुख्य स्रोत: ICAR की पत्रिका Indian Horticulture (मई–जून 2022 और मार्च–अप्रैल 2023) और IARI के संरक्षित खेती केंद्र के वैज्ञानिकों का लो टनल लेख (Krishisewa)।</small></p>
  </section>
"""

FAQS = [
    ("खीरे की खेती कब की जाती है?",
     "उत्तर भारत में गर्मी का खीरा <strong>मध्य फरवरी से फरवरी के अंत तक</strong> और बरसात का खीरा <strong>जून के अंत</strong> में बोया जाता है। अगेती फसल के लिए दिसंबर–जनवरी में ढकी नर्सरी डालकर जनवरी के तीसरे हफ़्ते से लो टनल में रोपाई होती है।"),
    ("खीरा कितने दिन में फल देता है?",
     "गर्मी की फसल में पहली तोड़ाई बुवाई के लगभग <strong>50–55 दिन</strong> बाद और बरसात में लगभग <strong>45–50 दिन</strong> बाद होती है। उसके बाद हर 2–3 दिन पर तोड़ाई करते रहें।"),
    ("एक एकड़ में खीरे का कितना बीज लगता है?",
     "एक एकड़ में लगभग <strong>600–800 ग्राम</strong> बीज लगता है (ICAR की पत्रिका: एक हेक्टेयर में 1.5–2 किलो)। कुछ गाइड इससे ज़्यादा बताती हैं। हाइब्रिड बीज में पैकेट पर लिखी मात्रा मानें।"),
    ("खीरे में फूल आ रहे हैं पर फल क्यों नहीं लग रहे?",
     "शुरू में खीरे पर ज़्यादातर <strong>नर फूल</strong> आते हैं, जिनसे फल नहीं बनता और जो अपने आप झड़ जाते हैं। मादा फूल, जिसके पीछे छोटा खीरा दिखता है, कुछ दिन बाद आता है। वह भी झड़े तो मधुमक्खी की कमी, सूखा, तेज़ गर्मी या ज़्यादा यूरिया देखें।"),
    ("खीरा कड़वा क्यों होता है?",
     "खीरा <strong>कुकुरबिटासिन</strong> नाम के तत्व से कड़वा होता है, जो पानी की कमी, कभी सूखा कभी भरा खेत और तेज़ गर्मी में फल में बढ़ जाता है। बराबर अंतर पर पानी दें, लाइनों में पुआल बिछाएँ और फल समय पर तोड़ें।"),
    ("खीरे की सबसे अच्छी किस्म कौन सी है?",
     "उत्तर प्रदेश, बिहार, पंजाब और झारखंड के खुले खेत के लिए <strong>पूसा लॉन्ग ग्रीन</strong> की सिफ़ारिश है, जिसने परीक्षणों में पंत खीरा-1 से लगभग 35% ज़्यादा उपज दी। पूसा उदय दोनों मौसम में और पूसा बरखा बरसात में चलती है। नेट हाउस के लिए बिना बीज वाली किस्में अलग होती हैं।"),
    ("एक एकड़ में खीरे की पैदावार कितनी होती है?",
     "आम औसत एक एकड़ में लगभग <strong>32–49 क्विंटल</strong> है। अच्छी देखभाल वाले सरकारी परीक्षणों में पूसा लॉन्ग ग्रीन से लगभग 77 क्विंटल तक औसत मिला। असली उपज मौसम, पानी और फल मक्खी की रोकथाम पर निर्भर है।"),
    ("क्या जनवरी में खीरा लगा सकते हैं?",
     "हाँ, पर <strong>सिर्फ़ ढकी नर्सरी और लो टनल में</strong>। जनवरी में खुले खेत में डाला बीज ठंडी मिट्टी में सड़ जाता है। प्रो-ट्रे या पॉलीबैग में पौध बनाएँ और 28–32 दिन की पौध रोपें।"),
]

ARTICLE = {
    "slug": "kheera-ki-kheti",
    "date": "2026-12-22",
    "date_label": "दिसंबर 2026",
    "read_time": 10,
    "word_count": 2700,
    "lang": "hi",

    # Names pests and nutrients, so the KVK/label block goes on regardless of
    # what the detector matches.
    "advisory": True,

    "section": "सब्ज़ी की खेती",
    "cat_label": "सब्ज़ी की खेती",
    "cat_query": "sabji",
    "breadcrumb_leaf": "खीरे की खेती",

    "title": "खीरे की खेती कब और कैसे करें? बुवाई, किस्में, कड़वापन (2027)",
    "description": "खीरा मध्य फरवरी में बोएँ, 50–55 दिन में पहली तोड़ाई। एक एकड़ में 600–800 ग्राम बीज। अगेती नर्सरी, किस्में, फूल झड़ना और कड़वे खीरे की वजह जानें।",
    "keywords": "खीरे की खेती, खीरा की खेती, kheera ki kheti, khira ki kheti, cucumber farming in hindi, खीरे की खेती कब करें, kheera kab lagaye, खीरे की किस्में, पूसा लॉन्ग ग्रीन, खीरा कड़वा क्यों होता है, खीरे में फल नहीं लग रहे, लो टनल खीरा, अगेती खीरा",

    "og_title": "खीरे की खेती: अगेती नर्सरी से तोड़ाई तक | KrashiMitra.in",
    "og_desc": "कब बोएँ, कौन सी किस्म लें, फूल आकर फल क्यों नहीं लगते और खीरा कड़वा क्यों होता है। पूरी गाइड।",

    "hero_image": ("images/articles/kheera-ki-kheti.webp",
                   "खेत की ज़मीन पर बेल में लगे हरे खीरे",
                   "बेल पर लगे खीरे। तस्वीर में जगह दर्ज नहीं है।"),

    "headline": "खीरे की खेती: बुवाई का समय, अगेती नर्सरी, किस्में, फूल-फल की समस्या, कड़वापन और तोड़ाई",
    "headline_en": "Cucumber Farming: Sowing Time, Early Nursery, Varieties, Fruit Set, Bitterness and Harvest",
    "schema_desc": "खीरे की खेती की पूरी जानकारी: दिसंबर-जनवरी में ढकी नर्सरी, मध्य फरवरी में सीधी बुवाई, पूसा लॉन्ग ग्रीन और दूसरी किस्में, बीज और दूरी, सिंचाई, नर-मादा फूल, कड़वेपन की वजह, कीट-रोग की पहचान और तोड़ाई।",
    "schema_keywords": ["खीरे की खेती", "cucumber farming", "kheera ki kheti", "खीरे की किस्में", "खीरा कड़वा"],

    "h1": "खीरे की खेती: कब बोएँ, कैसे बढ़ाएँ",
    "h1_en": "Cucumber Farming Guide: Early Nursery to Harvest",
    "share_title": "खीरे की खेती: कब बोएँ, कितना बीज, फूल क्यों झड़ते हैं और खीरा कड़वा क्यों होता है",
    "hero_excerpt": "अगेती खीरे की नर्सरी अभी डलती है, खुले खेत की बुवाई मध्य फरवरी में। फूल झड़ने, कड़वे फल और सूखती बेल की असली वजह भी जानें।",
    "lede_h2": "खीरे की खेती: एक नज़र में",

    "badges": [("badge-season", "🗓️ बुवाई मध्य फरवरी"),
               ("badge-location", "📍 उत्तर भारत"),
               ("badge-disease", "⚠️ फल मक्खी, मोज़ेक")],

    "quick_facts": [("", "🥒", "50–55 दिन", "बुवाई से पहली तोड़ाई (गर्मी)"),
                    ("", "🌱", "600–800 ग्राम", "एक एकड़ में बीज"),
                    ("warn", "💧", "5–6 दिन", "गर्मी में सिंचाई का अंतर")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("cucumbar-kheera", "खीरे का भाव"), ("bottle-gourd", "लौकी का भाव")],

    "card": {
        "emoji": "🥒",
        "bg": "#f0fdf4",
        "accent": "#15803d",
        "tag": "सब्जी · खीरा",
        "tag_bg": "#dcfce7",
        "tag_color": "#166534",
        "title": "खीरे की खेती: बुवाई, किस्में और कड़वापन",
        "cats": "sabji",
        "keywords": "खीरा खीरे kheera khira cucumber बुवाई किस्म पूसा लॉन्ग ग्रीन पूसा उदय अगेती लो टनल नर्सरी कड़वा फल मक्खी फूल झड़ना ज़ायद",
    },

    "related": [
        (f"{SITE}/articles/lauki-ki-kheti", "#15803d", "🥬", "सब्जी · लौकी",
         "लौकी की खेती: मचान, किस्में और तोड़ाई"),
        (f"{SITE}/articles/december-me-kaun-si-sabji-lagaye", "#0f766e", "🗓️", "सब्जी · दिसंबर",
         "दिसंबर में कौन सी सब्जी लगाएँ"),
        (f"{SITE}/articles/tarbooz-ki-kheti", "#be123c", "🍉", "ज़ायद · तरबूज",
         "तरबूज की खेती: गर्मी की दूसरी बेल वाली फसल"),
        (f"{SITE}/articles/madhumakhi-palan-guide", "#ca8a04", "🐝", "परागण · मधुमक्खी",
         "मधुमक्खी पालन: शहद भी, परागण भी"),
        (f"{SITE}/articles/pala-tushar-se-fasal-bachav", "#0369a1", "🥶", "मौसम · पाला",
         "पाले से फसल और नर्सरी का बचाव"),
        (f"{SITE}/bhav/cucumbar-kheera", "#1b7a3d", "💰", "मंडी · भाव",
         "खीरे का आज का मंडी भाव"),
    ],
}
