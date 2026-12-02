# -*- coding: utf-8 -*-
# ============================================================
# आंवला की खेती — किस्में (NA-7, चकैया, कृष्णा, कंचन), दो किस्में साथ, तुड़ाई, रतुआ, आंतरिक ऊतक क्षय
#
# Why this topic (1 Dec 2026): the aonla harvest runs December–February in
# UP (Pratapgarh is the best-known belt), and growers plan orchards for the
# July planting now. The site had ZERO aonla content, while
# /bhav/amla-nelli-kai exists with nothing to link it to. Sibling of
# amrud-ki-kheti (both are ICAR-CISH Lucknow crops). Coordinated with three
# parallel sessions (2b released "amla" to this session in writing).
#
# Sources:
#   · Aonla review (ResearchGate 344069385, "Aonla in India: improvement,
#     production and diversified uses"): aonla is self-incompatible; plant two
#     cultivars in alternate rows; best combinations NA-6 + NA-7, and NA-10 or
#     Kanchan + Krishna. Internal necrosis not seen on Chakaiya, NA-6, NA-7.
#     NA-7 precocious, prolific, regular, a clone of Francis; Chakaiya a
#     prolific bearer, flat smooth greenish fruit ~26 g; Banarasi a shy bearer.
#   · ICAR-CISH Lucknow 2020-21 harvest recommendation: NA-10, Laxmi-52 and
#     Krishna in December; Kanchan and NA-7 in January; NA-6 in February.
#     (An older source has NA-7/Banarasi maturing late October and
#     Kanchan/Chakaiya late November — the page says timing varies.)
#   · ICAR-CISH trial: six-year-old trees 26–52.5 kg each, NA-7 35.8 kg.
#   · TNAU agritech: popular varieties Banarasi, NA-7, Krishna, Kanchan,
#     Chakaiya, BSR-1; planting July–August, 6 × 6 m, pits 1 × 1 m; drip saves
#     40–45% water; thin crowded shoots March–April.
#   · Propagation reviews: seedlings not true-to-type; patch budding the most
#     suitable commercial method; July best for budding; desi aonla seedlings
#     as rootstock. Pits 1 × 1 × 1 m dug two months before planting; deep
#     well-drained sandy loam ideal, heavy soil / high water table unsuitable.
#     Spacing in sources ranges 4–5 m (NHB model), 6 × 6 m (TNAU) to 7–10 m.
#   · NHB model report: leaf-rolling caterpillar, shoot gall maker, mealy bug,
#     pomegranate butterfly are the major pests.
#   · Aonla rust review (Indian J. Horticulture 180399; Vikaspedia "Amla
#     diseases"; TNAU IPM bulletin 2011): Ravenelia emblicae, pinkish-brown
#     pustules on leaves, black pustules forming a ring on fruit; after the
#     monsoon (Sept–Oct); up to 50% loss in severe cases; Banarasi and Chakaiya
#     tolerant; anthracnose Aug–Sept; injury at harvest invites blue mould;
#     soft rot Nov–Dec.
# No chemical or micronutrient dose is printed (LEGAL_RULES §2). Per-tree
# yields are CISH trial figures and labelled as such (LEGAL_RULES §3).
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
      दिसंबर से फ़रवरी तक उत्तर प्रदेश के प्रतापगढ़, सुल्तानपुर, रायबरेली और वाराणसी के बाग़ों में <strong>आंवले</strong> की तुड़ाई
      चलती है। आंवला उन गिने-चुने फलों में है जो <strong>कम पानी, ख़राब मिट्टी और कम देखभाल</strong> में भी हर साल फल दे देता
      है — और जिसका मुरब्बा, कैंडी, अचार, जूस और चूर्ण बनकर साल भर बिकता है।
    </p>
    <p>
      फिर भी बहुत से बाग़ में पेड़ बड़े हो जाते हैं पर फल कम लगते हैं। इसकी सबसे आम वजह एक ऐसी बात है जो ज़्यादातर किसानों
      को कोई नहीं बताता: <strong>आंवला अपने ही पराग से ठीक से फल नहीं बनाता</strong>। बाग़ में एक ही किस्म हो, तो फूल भरपूर आने
      पर भी फल कम टिकते हैं। इस लेख में किस्म चुनने, दो किस्में साथ लगाने, रोपाई, तुड़ाई के महीने और रतुआ व फल के अंदर
      काले पड़ने की समस्या — सब कुछ है।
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

  <!-- SOIL / CLIMATE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌤️</span>
      <h2>आंवला कहाँ और किस मिट्टी में होता है?</h2>
    </div>
    <ul>
      <li><strong>जलवायु:</strong> आंवला गर्मी और सूखा अच्छी तरह सहता है। उत्तर प्रदेश, मध्य प्रदेश, राजस्थान, गुजरात, हरियाणा, हिमाचल के निचले इलाके और दक्षिण के कई राज्यों में इसके बाग़ हैं।</li>
      <li><strong>मिट्टी:</strong> गहरी, पानी निकलने वाली बलुई दोमट मिट्टी सबसे अच्छी। आंवला कमज़ोर और कुछ हद तक ऊसर ज़मीन में भी लग जाता है, इसलिए बंजर पड़ी ज़मीन के लिए यह अच्छा विकल्प माना जाता है। ऊसर सुधार का तरीका <a href="/articles/usar-bhumi-sudhar-jipsam">ऊसर भूमि सुधार</a> में है।</li>
      <li><strong>कहाँ न लगाएँ:</strong> भारी, चिकनी मिट्टी और जहाँ ज़मीन के नीचे पानी बहुत ऊपर हो या बरसात का पानी रुकता हो।</li>
      <li><strong>छोटे पौधे और पाला:</strong> पहले दो साल सर्दी में पौधों को पुआल या सरकंडे की छप्पर से ढकें — तरीका <a href="/articles/pala-tushar-se-fasal-bachav">पाले से बचाव</a> में है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- VARIETIES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🫒</span>
      <h2>आंवले की उन्नत किस्में</h2>
    </div>
    <p>
      आंवले की ज़्यादातर उन्नत किस्मों के नाम में <strong>"NA"</strong> लगा है — यानी <strong>नरेंद्र आंवला</strong>, जो अयोध्या (कुमारगंज) के
      कृषि विश्वविद्यालय से निकलीं। इनके अलावा बनारसी, चकैया, कृष्णा और कंचन सबसे ज़्यादा लगाई जाती हैं।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>किस्म</th><th>ख़ास बात</th><th>फल के अंदर काला पड़ना (आंतरिक ऊतक क्षय)</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>NA-7 (नरेंद्र आंवला-7)</strong></td><td>जल्दी फल देने वाली, भरपूर और हर साल फलने वाली; सबसे लोकप्रिय</td><td class="healthy">आम तौर पर नहीं देखा गया</td></tr>
        <tr><td><strong>चकैया</strong></td><td>भरपूर फलने वाली; फल चपटे, चिकने, हरे, लगभग 26 ग्राम; पेड़ फैलाव वाला; अचार-मुरब्बे में पसंद</td><td class="healthy">आम तौर पर नहीं देखा गया</td></tr>
        <tr><td><strong>NA-6</strong></td><td>NA-7 के साथ जोड़ी में लगाने के लिए अच्छी</td><td class="healthy">आम तौर पर नहीं देखा गया</td></tr>
        <tr><td><strong>कृष्णा, कंचन, NA-10</strong></td><td>प्रचलित किस्में; कृष्णा को कंचन या NA-10 के साथ लगाने की सलाह</td><td>—</td></tr>
        <tr><td><strong>बनारसी</strong></td><td>बड़े फल, पर फल कम लगते हैं (कम फलने वाली)</td><td class="diseased">संवेदनशील मानी जाती है</td></tr>
      </tbody>
    </table>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>सबसे ज़रूरी बात — दो किस्में साथ लगाएँ।</strong> आंवला स्व-अनिषेच्य (self-incompatible) है, यानी एक किस्म के फूल उसी
        किस्म के पराग से ठीक से फल नहीं बनाते। शोध-समीक्षा के अनुसार अच्छी जोड़ियाँ हैं: <strong>NA-6 के साथ NA-7</strong>, और
        <strong>NA-10 या कंचन के साथ कृष्णा</strong>। दो किस्मों को एक-एक कतार छोड़कर लगाएँ।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- PLANTING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌳</span>
      <h2>रोपाई — कब, कैसे, कितनी दूरी</h2>
    </div>
    <ul>
      <li><strong>पौधा कैसा हो:</strong> बीज से उगा आंवला माँ जैसा फल नहीं देता। <strong>कलिका (बडिंग) से बना पौधा</strong> लें — शोध में पैबंदी बडिंग (patch budding) व्यापारिक पौध बनाने का सबसे अच्छा तरीका पाया गया, और इसके लिए जुलाई का महीना सबसे अच्छा। पौधा कृषि विश्वविद्यालय, ICAR-CISH लखनऊ, उद्यान विभाग या पंजीकृत नर्सरी से, किस्म के नाम वाले पक्के बिल के साथ लें।</li>
      <li><strong>गड्ढे:</strong> लगभग 1 × 1 × 1 मीटर के गड्ढे रोपाई से लगभग दो महीने पहले (मई में) खोदकर धूप लगने दें, फिर ऊपर की मिट्टी में सड़ी गोबर खाद मिलाकर भरें।</li>
      <li><strong>समय:</strong> मुख्य समय <strong>जुलाई-अगस्त</strong> (बरसात); सिंचाई पक्की हो तो फ़रवरी में भी।</li>
      <li><strong>दिसंबर-जनवरी का काम:</strong> इस समय रोपाई नहीं — यह किस्म और नर्सरी तय करने, पौधे बुक कराने और खेत की मेड़-नाली बनाने का समय है।</li>
    </ul>
    <table class="article-table">
      <thead>
        <tr><th>दूरी (पौधे से पौधे × कतार से कतार)</th><th>पौधे (लगभग)</th><th>कब ठीक</th></tr>
      </thead>
      <tbody>
        <tr><td>8 × 8 से 10 × 10 मीटर</td><td>एक एकड़ में लगभग 40–60</td><td>पुराना तरीका; बड़े फैलने वाले पेड़, बीच में लंबे समय तक दूसरी फसल</td></tr>
        <tr><td>6 × 6 मीटर</td><td>एक एकड़ में लगभग 110</td><td>तमिलनाडु कृषि विश्वविद्यालय की सलाह; आम व्यावसायिक बाग़</td></tr>
        <tr><td>4–5 मीटर</td><td>एक एकड़ में लगभग 160–250</td><td>NHB के मॉडल में; हर साल छँटाई ज़रूरी</td></tr>
      </tbody>
    </table>
    <p>
      दूरी के बारे में अलग-अलग संस्थानों की सलाह अलग है — मिट्टी, किस्म और आप छँटाई कितनी कर सकते हैं, इस पर फ़ैसला करें और अपने KVK से
      एक बार पूछ लें। कितनी रासायनिक खाद डालनी है, यह अपने खेत के मृदा स्वास्थ्य कार्ड (Soil Health Card) की सिफ़ारिश से तय करें, या
      अपने KVK / कृषि विभाग से पूछें।
    </p>
    <div class="tip-box tip">
      <span class="tip-icon">🌾</span>
      <div class="tip-content">
        <strong>पहले कुछ साल बीच की ज़मीन से कमाई:</strong> नए बाग़ में कतारों के बीच दलहन (चना, मटर, उड़द, मूंग) या सब्ज़ी ली जा सकती है।
        पानी की कमी वाले इलाके में <strong>ड्रिप सिंचाई</strong> लगाएँ — TNAU के अनुसार इससे 40–45% तक पानी बचता है। सब्सिडी का तरीका
        <a href="/articles/pmksy-drip-sinchai-subsidy">ड्रिप सिंचाई सब्सिडी</a> में है।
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

  <!-- CARE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">✂️</span>
      <h2>पेड़ को आकार, छँटाई और सिंचाई</h2>
    </div>
    <ul>
      <li><strong>शुरू के साल:</strong> तने पर लगभग 1 मीटर तक कोई शाखा न रहने दें, ऊपर 4-5 मज़बूत शाखाएँ अलग-अलग दिशा में रखें।</li>
      <li><strong>छँटाई (मार्च-अप्रैल):</strong> घनी, आपस में उलझी, सूखी और रोगी टहनियाँ निकालें, ताकि धूप और हवा अंदर जाए।</li>
      <li><strong>सिंचाई:</strong> बड़ा पेड़ सूखा सह लेता है, पर फूल आने (मार्च-अप्रैल) के बाद और फल बढ़ने के समय पानी की कमी होने पर फल झड़ते हैं। गर्मी में छोटे पौधों को नियमित पानी दें।</li>
      <li><strong>तने के पास पानी न रुके:</strong> थाला ऐसा बनाएँ कि पानी तने को न छुए।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- DISEASES / DISORDERS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🍂</span>
      <h2>रतुआ, फल के अंदर काला पड़ना और फल सड़न</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>समस्या</th><th>❌ पहचान</th><th>कब</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>रतुआ (rust)</strong></td><td class="diseased">पत्तियों पर गुलाबी-भूरे उभरे धब्बे; फल पर काले धब्बे जो जुड़कर छल्ला बनाते हैं</td><td>बरसात के बाद, सितंबर-अक्टूबर</td></tr>
        <tr><td><strong>आंतरिक ऊतक क्षय (internal necrosis)</strong></td><td class="diseased">बाहर से फल ठीक, पर काटने पर अंदर भूरा-काला, गंभीर होने पर कॉर्क जैसे और गोंद वाले हिस्से</td><td>फल बढ़ते समय; बोरॉन की कमी से जुड़ा</td></tr>
        <tr><td><strong>श्याम वर्ण (anthracnose)</strong></td><td class="diseased">पत्तियों और फलों पर छोटे, गोल, भूरे-स्लेटी धब्बे</td><td>अगस्त-सितंबर</td></tr>
        <tr><td><strong>भंडारण में सड़न</strong></td><td class="diseased">तोड़े फलों पर नीली-हरी फफूंद या नरम सड़न</td><td>नवंबर-दिसंबर, तुड़ाई और भंडारण के समय</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>रतुआ गंभीर हो तो उपज आधी तक:</strong> शोध-समीक्षा के अनुसार गंभीर हमले में फल की उपज 50% तक घट सकती है। बनारसी और चकैया इसके प्रति सहनशील मानी जाती हैं। गिरी पत्तियाँ और रोगी टहनियाँ इकट्ठा करके नष्ट करें, बाग़ साफ़ रखें।</li>
      <li><strong>फल के अंदर काला पड़ना:</strong> यह कीड़ा नहीं, पोषण की गड़बड़ी है, जिसे बोरॉन की कमी से जोड़ा जाता है। सबसे पक्का बचाव — नया बाग़ <strong>NA-7, NA-6 या चकैया</strong> से लगाएँ, जिन पर यह आम तौर पर नहीं देखा गया। पुराने बाग़ में मिट्टी जाँच कराएँ; सूक्ष्म पोषक तत्वों का छिड़काव कब और कितना, यह अपने KVK / उद्यान विभाग से ही तय करें।</li>
      <li><strong>फल पर चोट न लगने दें:</strong> TNAU के अनुसार तुड़ाई और भंडारण में फल पर लगी चोट ही नीली फफूंद का रास्ता बनती है।</li>
    </ul>
    <p>
      <strong>कीट:</strong> NHB के अनुसार आंवले के मुख्य कीट हैं — पत्ती लपेटने वाली सुंडी, टहनी पर गाँठ बनाने वाला कीट (shoot gall maker),
      मिलीबग और अनार की तितली। गाँठ वाली टहनियाँ काटकर जला दें, और पेड़ के तने पर मिलीबग चढ़ता दिखे तो KVK से सलाह लें।
    </p>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        रोग या कीट ज़्यादा फैले तो कौन सी दवा और कब, यह अपने <strong>KVK / उद्यान विभाग</strong> से पूछें। मात्रा और छिड़काव का तरीका दवा के पैक
        पर छपे लेबल से ही लें, और तुड़ाई से पहले लेबल पर लिखे इंतज़ार के दिन पूरे करें — आंवला कच्चा भी खाया जाता है और मुरब्बे में भी जाता है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- HARVEST -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🧺</span>
      <h2>आंवला कब तोड़ें — किस्म के हिसाब से महीना</h2>
    </div>
    <p>
      ICAR-CISH लखनऊ के 2020-21 के प्रयोगों में किस्मों के पकने का समय अलग-अलग पाया गया। इसी हिसाब से तुड़ाई करने पर फल पूरे पकते हैं और
      ज़्यादा टिकते हैं:
    </p>
    <table class="article-table">
      <thead><tr><th>महीना (लखनऊ के आसपास)</th><th>किस्में</th></tr></thead>
      <tbody>
        <tr><td>दिसंबर</td><td>NA-10, लक्ष्मी-52, कृष्णा</td></tr>
        <tr><td>जनवरी</td><td>कंचन, NA-7</td></tr>
        <tr><td>फ़रवरी</td><td>NA-6</td></tr>
      </tbody>
    </table>
    <p>
      कुछ पुराने स्रोतों में NA-7 और बनारसी का अक्टूबर के आख़िर में और कंचन-चकैया का नवंबर के आख़िर में पकना लिखा है — यानी इलाके और
      मौसम के साथ समय आगे-पीछे होता है। <strong>पहचान:</strong> पका फल हल्का हरा-पीला और चमकदार हो जाता है, और उसकी धारियाँ साफ़ दिखती हैं।
    </p>
    <ul>
      <li><strong>उपज (परीक्षण के आँकड़े):</strong> CISH के प्रयोग में 6 साल के एक पेड़ से 26 से 52.5 किलो तक फल मिले, NA-7 के एक पेड़ से लगभग 35.8 किलो। यह परीक्षण-बाग़ का आँकड़ा है, कोई वादा नहीं।</li>
      <li><strong>तोड़ने का तरीका:</strong> टहनी हिलाकर फल नीचे बिछी चादर या जाल पर गिराएँ, या हाथ से तोड़ें — सीधे ज़मीन पर गिरा, चोट खाया फल जल्दी सड़ता है।</li>
      <li><strong>बिक्री:</strong> ताज़ा आंवला मंडी में बेचें, या मुरब्बा-कैंडी बनाने वाली इकाइयों से सीधे बात करें। छोटे और दाग़ी फल प्रसंस्करण में काम आते हैं। आज का भाव <a href="/bhav/amla-nelli-kai">आंवले का मंडी भाव</a> पर देखें।</li>
      <li><strong>मिलकर बेचें:</strong> गाँव के बाग़वान मिलकर FPO बनाएँ तो बड़ी इकाइयों से सौदा आसान होता है — तरीका <a href="/articles/fpo-kisan-utpadak-sangathan">FPO वाले लेख</a> में है।</li>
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
      <li><strong>पूरे बाग़ में एक ही किस्म</strong> — फूल भरपूर, फल कम। हमेशा दो मेल खाती किस्में एक-एक कतार छोड़कर लगाएँ।</li>
      <li><strong>बीज से उगा पौधा</strong> — फल छोटे, फल आने में देर, और माँ जैसी किस्म नहीं।</li>
      <li><strong>बनारसी पर सब कुछ दाँव</strong> — फल बड़े हैं, पर कम लगते हैं और अंदर काले पड़ने का ख़तरा ज़्यादा।</li>
      <li><strong>पानी रुकने वाली ज़मीन में बाग़</strong> — जड़ें सड़ती हैं, पेड़ कमज़ोर होता है।</li>
      <li><strong>फल ज़मीन पर पटककर तोड़ना</strong> — चोट वाले फल पर फफूंद लगती है और मंडी में भाव गिरता है।</li>
      <li><strong>अंदाज़े से सूक्ष्म पोषक तत्व या दवा</strong> — ज़्यादा मात्रा पत्ती और फल दोनों झुलसाती है। मात्रा हमेशा लेबल या KVK से।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>आंवले के बाग़ का साल भर का कैलेंडर (उत्तर भारत)</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>महीना</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>दिसंबर – फ़रवरी</td><td>किस्म के हिसाब से तुड़ाई; छोटे पौधों को पाले से ढकना; नए बाग़ के लिए किस्म-जोड़ी और नर्सरी तय करना</td></tr>
        <tr><td>मार्च – अप्रैल</td><td>छँटाई; फूल आना — इस समय पानी की कमी न हो; खाद <em>(मात्रा: मृदा स्वास्थ्य कार्ड / पैक का लेबल / KVK के अनुसार)</em></td></tr>
        <tr><td>मई – जून</td><td>नए गड्ढे खोदना; छोटे पौधों को गर्मी में पानी; गाँठ वाली टहनियाँ काटना</td></tr>
        <tr><td>जुलाई – अगस्त</td><td>रोपाई और बडिंग का मुख्य समय; नालियाँ ठीक रखना; श्याम वर्ण पर नज़र</td></tr>
        <tr><td>सितंबर – अक्टूबर</td><td>रतुआ की निगरानी; फल के अंदर काला पड़ने की जाँच (कुछ फल काटकर देखें)</td></tr>
        <tr><td>नवंबर</td><td>तुड़ाई की तैयारी — चादर/जाल, टोकरियाँ, ख़रीदार से बात</td></tr>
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
      आंवला कमज़ोर ज़मीन पर भी लंबे समय तक फल देने वाला बाग़ है। याद रखने की तीन बातें: <strong>पहली</strong> — बाग़ में
      <strong>दो मेल खाती किस्में</strong> (जैसे NA-6 के साथ NA-7, या कृष्णा के साथ कंचन) एक-एक कतार छोड़कर लगाएँ।
      <strong>दूसरी</strong> — <strong>बडिंग वाला पौधा</strong> पंजीकृत नर्सरी से, जुलाई-अगस्त में। <strong>तीसरी</strong> — किस्म
      के हिसाब से <strong>दिसंबर से फ़रवरी</strong> तक तुड़ाई करें और फल को चोट से बचाएँ।
    </p>
    <p><strong>आंवले का पेड़ धैर्य से बढ़ता है — पर सही जोड़ी में लगाया बाग़ पीढ़ियों तक फल देता है।</strong></p>
  </section>
"""

FAQS = [
    ("आंवले के पेड़ में फल क्यों नहीं लगते?",
     "सबसे आम कारण है कि बाग़ में <strong>एक ही किस्म</strong> लगी है — आंवला अपने ही पराग से ठीक से फल नहीं बनाता। दो मेल खाती किस्में (जैसे NA-6 के साथ NA-7, या NA-10/कंचन के साथ कृष्णा) एक-एक कतार छोड़कर लगाएँ। बीज से उगा पौधा भी देर से और कम फल देता है।"),
    ("आंवला की सबसे अच्छी किस्म कौन सी है?",
     "उत्तर भारत में <strong>NA-7, चकैया, कृष्णा, कंचन और NA-6</strong> सबसे प्रचलित हैं। NA-7 जल्दी और हर साल भरपूर फलती है, और इस पर फल के अंदर काला पड़ना आम तौर पर नहीं देखा गया; बनारसी के फल बड़े हैं पर कम लगते हैं। अंतिम चुनाव अपने KVK से पूछकर करें।"),
    ("आंवला कब तोड़ा जाता है?",
     "ICAR-CISH लखनऊ के प्रयोगों के अनुसार <strong>NA-10, लक्ष्मी-52 और कृष्णा दिसंबर में, कंचन और NA-7 जनवरी में, और NA-6 फ़रवरी में</strong> तोड़ी जानी चाहिए। इलाके और मौसम के साथ समय कुछ आगे-पीछे होता है; पका फल हल्का हरा-पीला और चमकदार हो जाता है।"),
    ("आंवले का पौधा कब लगाएँ?",
     "आंवले की रोपाई का मुख्य समय <strong>जुलाई-अगस्त</strong> है; सिंचाई पक्की हो तो फ़रवरी में भी लगा सकते हैं। गड्ढे लगभग 1 × 1 × 1 मीटर के, रोपाई से लगभग दो महीने पहले खोदें, और बडिंग से बना पौधा ही लें।"),
    ("एक एकड़ में आंवले के कितने पेड़ लगते हैं?",
     "<strong>6 × 6 मीटर</strong> की दूरी पर एक एकड़ में लगभग <strong>110 पेड़</strong> लगते हैं। पुराने तरीके (8-10 मीटर) में लगभग 40–60 और कम दूरी (4-5 मीटर) में 160 से ज़्यादा पेड़ आते हैं, पर कम दूरी में हर साल छँटाई ज़रूरी है।"),
    ("आंवला अंदर से काला क्यों हो जाता है?",
     "इसे <strong>आंतरिक ऊतक क्षय (internal necrosis)</strong> कहते हैं, जिसे बोरॉन की कमी से जोड़ा जाता है — यह कीड़ा नहीं है। बनारसी जैसी किस्मों में यह ज़्यादा होता है, जबकि NA-7, NA-6 और चकैया पर आम तौर पर नहीं देखा गया। सूक्ष्म पोषक तत्व कब और कितना देना है, यह KVK से पूछें।"),
    ("आंवले में रतुआ रोग क्या है?",
     "रतुआ में पत्तियों पर <strong>गुलाबी-भूरे उभरे धब्बे</strong> और फल पर काले धब्बों के छल्ले बनते हैं; यह बरसात के बाद सितंबर-अक्टूबर में दिखता है। गंभीर हमले में उपज 50% तक घट सकती है। गिरी पत्तियाँ नष्ट करें, बाग़ साफ़ रखें, और दवा KVK की सलाह से ही लें।"),
    ("आंवले का पेड़ कितनी उपज देता है?",
     "ICAR-CISH के प्रयोग में <strong>6 साल के एक पेड़ से 26 से 52.5 किलो</strong> तक फल मिले, NA-7 के एक पेड़ से लगभग 35.8 किलो। यह परीक्षण-बाग़ का आँकड़ा है, कोई वादा नहीं — उपज किस्म-जोड़ी, मिट्टी, पानी और देखभाल पर निर्भर है।"),
]

ARTICLE = {
    "slug": "aonla-ki-kheti",
    "date": "2026-12-01",
    "date_label": "दिसंबर 2026",
    "read_time": 10,
    "word_count": 2300,
    "lang": "hi",

    "section": "फल बाग़",
    "cat_label": "फल बाग़",
    "cat_query": "fruit",
    "breadcrumb_leaf": "आंवला की खेती",

    "title": "आंवला की खेती — किस्में, सही जोड़ी और तुड़ाई का महीना (2026)",
    "description": "आंवला अपने पराग से कम फल देता है — NA-6 के साथ NA-7 या कृष्णा के साथ कंचन लगाएँ। 6 × 6 मीटर पर एक एकड़ में ~110 पेड़; तुड़ाई दिसंबर–फ़रवरी।",
    "keywords": "आंवला की खेती, aonla ki kheti, amla ki kheti kaise kare, आंवला की किस्में, NA-7 आंवला, चकैया आंवला, कृष्णा कंचन, आंवला कब तोड़ें, आंवला में फल नहीं लगते, आंवला रतुआ, आंवला अंदर से काला, amla farming in hindi, Indian gooseberry farming",

    "og_title": "आंवला की खेती — NA-7, चकैया, दो किस्मों की जोड़ी और तुड़ाई का महीना | KrashiMitra.in",
    "og_desc": "आंवले के बाग़ में फल कम क्यों लगते हैं, कौन सी किस्म कब पकती है, और रतुआ व अंदर काले पड़ने से कैसे बचें।",

    "hero_image": ("images/articles/aonla-ki-kheti.webp",
                   "आंवले के पेड़ की टहनियाँ, पतली पत्तियाँ और हरे गोल फल",
                   "आंवले का पेड़, पत्तियाँ और फल — ढाका (बांग्लादेश) के एक वृक्ष मेले में ली गई तस्वीर। किस्म दर्ज नहीं है।"),

    "headline": "आंवला की खेती — उन्नत किस्में, दो किस्मों की जोड़ी, रोपाई, तुड़ाई का महीना, रतुआ और आंतरिक ऊतक क्षय",
    "headline_en": "Aonla (Indian Gooseberry) Farming — Varieties, Pollinizer Pairs, Planting, Harvest Months, Rust and Internal Necrosis",
    "schema_desc": "आंवले के बाग़ की पूरी जानकारी: NA-7, NA-6, चकैया, कृष्णा, कंचन, बनारसी किस्में; स्व-अनिषेच्यता के कारण दो किस्में साथ लगाना; बडिंग वाला पौधा, जुलाई-अगस्त में रोपाई और दूरी; ICAR-CISH के अनुसार किस्मवार तुड़ाई का महीना; रतुआ, आंतरिक ऊतक क्षय, श्याम वर्ण और भंडारण सड़न; साल भर का कैलेंडर।",
    "schema_keywords": ["आंवला की खेती", "aonla farming", "NA-7 आंवला", "आंवला रतुआ", "आंवला तुड़ाई"],

    "h1": "आंवला की खेती — पूरी जानकारी",
    "h1_en": "Aonla Farming — Varieties, Planting, Harvest and Disease Control",
    "share_title": "आंवला की खेती — फल कम क्यों लगते हैं, कौन सी किस्म, और कब तोड़ें",
    "hero_excerpt": "आंवले के बाग़ में फूल भरपूर पर फल कम? वजह अक्सर एक ही किस्म है। सही जोड़ी, रोपाई, तुड़ाई का महीना और रोगों से बचाव — CISH लखनऊ के आँकड़ों के साथ।",
    "lede_h2": "आंवला की खेती — एक नज़र में",

    "badges": [("badge-season", "🗓️ तुड़ाई दिसंबर–फ़रवरी"),
               ("badge-location", "📍 प्रतापगढ़ व उत्तर भारत"),
               ("badge-disease", "⚠️ रतुआ और अंदर काला पड़ना")],

    "quick_facts": [("", "🌳", "2 किस्में", "एक-एक कतार छोड़कर साथ लगाएँ"),
                    ("warn", "🗓️", "दिसं–फ़र", "किस्म के हिसाब से तुड़ाई"),
                    ("danger", "🍂", "50% तक", "गंभीर रतुआ में उपज घटना")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("amla-nelli-kai", "आंवले का भाव"), ("guava", "अमरूद का भाव")],

    "card": {
        "emoji": "🫒",
        "bg": "#f7fee7",
        "accent": "#65a30d",
        "tag": "फल · आंवला",
        "tag_bg": "#ecfccb",
        "tag_color": "#3f6212",
        "title": "आंवला की खेती — दो किस्में साथ क्यों, और कब तोड़ें",
        "cats": "fruit",
        "keywords": "आंवला aonla amla gooseberry NA-7 चकैया कृष्णा कंचन बनारसी रतुआ necrosis मुरब्बा प्रतापगढ़ बाग़",
    },

    "related": [
        (f"{SITE}/articles/amrud-ki-kheti", "#4d7c0f", "🍈", "फल · अमरूद",
         "अमरूद की खेती — किस्में, दूरी, सर्दी की फसल और उकठा"),
        (f"{SITE}/articles/aam-utpadan-up", "#ca8a04", "🥭", "फल · आम",
         "उत्तर प्रदेश में आम का उत्पादन — पूरी गाइड"),
        (f"{SITE}/articles/fpo-kisan-utpadak-sangathan", "#0f766e", "🤝", "किसान · संगठन",
         "FPO — किसान उत्पादक संगठन कैसे बनाएँ"),
        (f"{SITE}/articles/pmksy-drip-sinchai-subsidy", "#0369a1", "💧", "सिंचाई · योजना",
         "ड्रिप सिंचाई सब्सिडी — PMKSY में आवेदन"),
        (f"{SITE}/articles/usar-bhumi-sudhar-jipsam", "#92400e", "🧱", "मिट्टी · ऊसर",
         "ऊसर भूमि सुधार — जिप्सम से"),
        (f"{SITE}/bhav/amla-nelli-kai", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "आंवले का आज का मंडी भाव — राज्यवार LIVE रेट"),
    ],
}
