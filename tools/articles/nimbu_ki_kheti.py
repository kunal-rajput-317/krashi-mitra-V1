# -*- coding: utf-8 -*-
# ============================================================
# नींबू (कागज़ी नींबू) की खेती — किस्में, दूरी, बहार, कैंकर, लीफ़ माइनर, गोंद रोग
#
# Why this topic (1 Dec 2026): evergreen, high-volume crop query ("nimbu ki
# kheti") with ZERO coverage on the site — नींबू appears only in passing in
# five unrelated articles — while /bhav/lemon and /bhav/lime both exist.
# December–January is when growers book budded plants for the monsoon and
# plan the hasta-bahar summer crop. Sibling of amrud-ki-kheti / aonla-ki-kheti
# and nagpuri-santra-falgal (citrus). Coordinated with three parallel sessions
# (d3 dropped nimbu; final table agreed 1 Dec).
#
# Sources:
#   · ICAR Quinquennial Review (CCRI Nagpur, QRT-NAGPUR-01, 2022): Kagzi is
#     the main acid lime and susceptible to canker; canker-resistant lines
#     identified for breeding; Pramalini seedlings 35.40 t a hectare at
#     2.5 × 2.5 m vs 10.46 t at 5 × 5 m; Kagzi on Rangpur lime at very high
#     density 3 × 1 / 4 × 1 m gave 44–45 t a hectare (research plots).
#   · ICAR-CCRI (Vidarbha hasta-bahar trial): nine varieties on rough lemon —
#     none fully resistant to canker; NRCC acid lime-7 and PKM-1 better
#     tolerance. Extension sheets: Pramalini canker tolerant; Vikram,
#     Sai Sarbati high-yielding / tolerant.
#   · ICAR-CCRI technologies / newsletters: disease-free containerised nursery
#     protocol licensed to firms; pheromone lure for citrus leaf miner reduced
#     infestation up to 55% over 4–8 months; raised-bed planting of acid lime
#     with fertigation for less Phytophthora; Rangpur lime / rough lemon
#     rootstocks.
#   · Spacing in sources: ICAR-CCRI 4 × 4 m; AAU Anand 4.5 × 4.5 m (about
#     double the output of regular spacing); others 5 × 5 to 6 × 6 m.
#   · Kagzi has three bahars (mrig, hasta, ambe); hasta-bahar fruit is
#     usually the most profitable; irrigation withheld ~1 to 1.5 months before
#     the wanted flowering (extension sources).
#   · TNAU IPM bulletin (2011) / Vikaspedia citrus IPM: canker is the most
#     serious bacterial disease of acid lime in the rains; prune and burn
#     infected twigs before the monsoon; plant canker-free seedlings; leaf
#     miner tunnels open the way for canker; prune affected parts in winter.
# No chemical or dose is printed (LEGAL_RULES §2). Yields are research-plot
# figures, labelled as such; no price promise — /bhav/lemon is linked for the
# live अनुमानित rate (LEGAL_RULES §3).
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
      गाँव में जिसे हम <strong>नींबू</strong> कहते हैं — छोटा, गोल, पतले छिलके वाला, रस से भरा — वह असल में <strong>कागज़ी नींबू</strong>
      (acid lime) है। भारत दुनिया में नींबू का सबसे बड़ा उत्पादक है, और इसकी माँग साल भर रहती है — घर की रसोई से लेकर होटल,
      शिकंजी और अचार तक। एक बार लगाया बाग़ कई साल तक फल देता है।
    </p>
    <p>
      पर नींबू के बाग़ में दो दुश्मन बार-बार नुकसान करते हैं — <strong>कैंकर</strong> (पत्ती और फल पर खुरदुरे भूरे धब्बे) और
      <strong>जड़-तने की सड़न</strong> जो पानी रुकने से आती है। ज़्यादातर नुकसान ग़लत, रोगी नर्सरी पौधे से शुरू होता है। इस लेख में
      किस्म, पौधा, दूरी, बहार (किस मौसम की फसल लें) और रोगों से बचाव — सब कुछ ICAR के केंद्रीय नींबूवर्गीय फल अनुसंधान संस्थान
      (CCRI), नागपुर की जानकारी के आधार पर है।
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

  <!-- WHAT -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🍋</span>
      <h2>कागज़ी नींबू और बड़ा नींबू — फ़र्क़ क्या है?</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>बात</th><th>कागज़ी नींबू (acid lime)</th><th>बड़ा नींबू / लेमन</th></tr>
      </thead>
      <tbody>
        <tr><td>फल</td><td>छोटा, गोल, पतला छिलका, बहुत रसीला</td><td>बड़ा, लंबोतरा, मोटा छिलका</td></tr>
        <tr><td>कहाँ ज़्यादा</td><td>महाराष्ट्र, आंध्र प्रदेश, गुजरात, तमिलनाडु, कर्नाटक, उत्तर भारत के मैदान</td><td>पूर्वोत्तर, पहाड़ी और कुछ मैदानी इलाके</td></tr>
        <tr><td>बाज़ार</td><td>रोज़ की रसोई, शिकंजी, अचार — सबसे बड़ा बाज़ार</td><td>अचार, जूस, कुछ ख़ास बाज़ार</td></tr>
      </tbody>
    </table>
    <p>यह लेख मुख्य रूप से <strong>कागज़ी नींबू</strong> पर है, क्योंकि भारत में ज़्यादातर बाग़ इसी के हैं।</p>
  </section>

  <hr class="section-divider" />

  <!-- VARIETIES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌱</span>
      <h2>नींबू की उन्नत किस्में</h2>
    </div>
    <ul>
      <li><strong>कागज़ी (देसी):</strong> सबसे ज़्यादा लगने वाली किस्म; ICAR के अनुसार यह कैंकर के प्रति संवेदनशील है — इसीलिए नई किस्में बनीं।</li>
      <li><strong>प्रमालिनी, विक्रम, साई शरबती:</strong> महाराष्ट्र के कृषि विश्वविद्यालयों की किस्में; प्रसार पत्रकों में प्रमालिनी को कैंकर-सहनशील और तीनों को ज़्यादा उपज वाली बताया गया है।</li>
      <li><strong>PKM-1 और NRCC acid lime-7:</strong> CCRI के विदर्भ प्रयोग में इन दोनों पर कैंकर दूसरों से कम दिखा।</li>
    </ul>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>कैंकर से पूरी तरह बची कोई किस्म अभी नहीं है।</strong> CCRI के प्रयोग में नौ किस्मों में से किसी में भी कैंकर के प्रति पूरी
        प्रतिरोधिता नहीं मिली — कुछ बस दूसरों से कम प्रभावित हुईं। इसलिए किस्म के साथ-साथ <strong>साफ़ पौधा और बाग़ की सफ़ाई</strong>
        भी उतनी ही ज़रूरी है। अपने इलाके में कौन सी किस्म चल रही है, यह KVK या उद्यान विभाग से पूछें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- PLANTING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌳</span>
      <h2>पौधा, रोपाई का समय और दूरी</h2>
    </div>
    <ul>
      <li><strong>साफ़ पौधा सबसे पहले:</strong> CCRI नागपुर ने रोग-मुक्त, गमले/थैली में तैयार (containerised) नर्सरी की तकनीक बनाई है और कई नर्सरियों को लाइसेंस दिया है। पौधा ऐसी नर्सरी, कृषि विश्वविद्यालय या उद्यान विभाग से लें — पत्तियों पर कैंकर के धब्बे दिखें तो वह पौधा न लें।</li>
      <li><strong>मूलवृंत (rootstock):</strong> CCRI के प्रयोगों में रंगपुर लाइम और जट्टी खट्टी (rough lemon) मूलवृंत इस्तेमाल हुए। नर्सरी से पूछें कि पौधा किस मूलवृंत पर है।</li>
      <li><strong>समय:</strong> आम तौर पर बरसात (जुलाई-अगस्त) में; सिंचाई पक्की हो तो फ़रवरी-मार्च में भी। दिसंबर-जनवरी की ठंड में रोपाई न करें — यह पौधे बुक करने और गड्ढे की योजना का समय है।</li>
      <li><strong>उठी हुई क्यारी (raised bed):</strong> CCRI ने नींबू को उठी हुई क्यारी पर लगाने की तकनीक दी है, जिससे जड़ सड़न (फ़ाइटोफ़्थोरा) कम होती है। भारी मिट्टी या पानी रुकने वाले खेत में यह ज़रूर करें।</li>
    </ul>
    <table class="article-table">
      <thead>
        <tr><th>दूरी</th><th>पौधे (लगभग)</th><th>किसकी सलाह / कहाँ</th></tr>
      </thead>
      <tbody>
        <tr><td>6 × 6 मीटर</td><td>एक एकड़ में लगभग 110</td><td>पुराना पारंपरिक बाग़</td></tr>
        <tr><td>4.5 × 4.5 मीटर</td><td>एक एकड़ में लगभग 200</td><td>आनंद कृषि विश्वविद्यालय, गुजरात — सामान्य दूरी से लगभग दोगुना उत्पादन बताया गया</td></tr>
        <tr><td>4 × 4 मीटर</td><td>एक एकड़ में लगभग 250</td><td>ICAR-CCRI की सलाह</td></tr>
        <tr><td>2.5 × 2.5 मीटर (सघन)</td><td>एक एकड़ में लगभग 650</td><td>CCRI के शोध-प्लॉट में प्रमालिनी: लगभग 35.4 टन (एक हेक्टेयर में), जबकि 5 × 5 मीटर पर लगभग 10.5 टन — भारी प्रबंधन चाहिए</td></tr>
      </tbody>
    </table>
    <p>
      ऊपर की उपज <strong>शोध-प्लॉट के आँकड़े</strong> हैं, कोई वादा नहीं। कलमी पौधा आम तौर पर तीसरे-चौथे साल से ठीक फल देने लगता है।
      कितनी रासायनिक खाद डालनी है, यह अपने खेत के मृदा स्वास्थ्य कार्ड (Soil Health Card) की सिफ़ारिश से तय करें, या अपने KVK / कृषि
      विभाग से पूछें। नींबू के बाग़ में सूक्ष्म पोषक तत्वों की कमी (ख़ासकर ज़िंक) आम है — लक्षण <a href="/articles/zinc-ki-kami-fasal">ज़िंक की कमी</a> वाले लेख में देखें।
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

  <!-- BAHAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>बहार — गर्मी में नींबू कैसे लें</h2>
    </div>
    <p>
      कागज़ी नींबू में साल में तीन बार फूल आते हैं — <strong>अंबे, मृग और हस्त बहार</strong>। गर्मी में नींबू की माँग सबसे ज़्यादा होती
      है, इसलिए प्रसार स्रोत <strong>हस्त बहार</strong> (जिसके फल गर्मी में आते हैं) को आम तौर पर सबसे फ़ायदेमंद मानते हैं। फूल लाने
      के लिए चाहे गए फूल से लगभग <strong>एक से डेढ़ महीना पहले</strong> सिंचाई रोकी जाती है, ताकि पेड़ आराम करे और फिर एक साथ फूले।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>बहार</th><th>फूल (मोटे तौर पर)</th><th>फल (मोटे तौर पर)</th><th>बात</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>अंबे बहार</strong></td><td>जनवरी – फ़रवरी</td><td>बरसात (जून – अगस्त)</td><td>फल भरपूर, पर बरसात में भाव आम तौर पर नरम</td></tr>
        <tr><td><strong>मृग बहार</strong></td><td>जून – जुलाई</td><td>सर्दी (नवंबर – जनवरी)</td><td>बरसात के पानी पर टिकी, कम ख़र्च</td></tr>
        <tr><td><strong>हस्त बहार</strong></td><td>सितंबर – अक्टूबर</td><td>गर्मी (मार्च – मई)</td><td class="healthy">माँग सबसे ज़्यादा; पानी का पक्का इंतज़ाम चाहिए</td></tr>
      </tbody>
    </table>
    <p>
      महीने इलाके के हिसाब से कुछ आगे-पीछे होते हैं। भाव हर साल और हर मंडी में बदलता है — आज का भाव <a href="/bhav/lemon">नींबू का मंडी भाव</a>
      पर देखें; यह अनुमानित भाव है, कोई गारंटी नहीं। हस्त बहार में कभी-कभी फूल कम आते हैं; बहार नियंत्रण का तरीका पहली बार अपने KVK से
      सीखकर अपनाएँ। संतरे में यही तरीका <a href="/articles/nagpuri-santra-falgal">नागपुरी संतरा</a> वाले लेख में है।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- CANKER -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🦠</span>
      <h2>कैंकर — नींबू का सबसे बड़ा रोग</h2>
    </div>
    <p>
      कैंकर एक जीवाणु (बैक्टीरिया) रोग है और बरसात में सबसे ज़्यादा फैलता है। हवा के साथ उड़ती बूँदें और पत्ती में बने घाव इसका रास्ता
      बनते हैं।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>पहचान बिंदु</th><th>✅ स्वस्थ</th><th>❌ कैंकर वाला</th></tr>
      </thead>
      <tbody>
        <tr><td>पत्ती</td><td class="healthy">चिकनी, एक जैसी हरी</td><td class="diseased">उभरे, खुरदुरे, भूरे धब्बे, चारों ओर पीला घेरा</td></tr>
        <tr><td>फल</td><td class="healthy">चिकना छिलका</td><td class="diseased">छिलके पर कॉर्क जैसे खुरदुरे धब्बे — मंडी में भाव गिरता है</td></tr>
        <tr><td>टहनी</td><td class="healthy">हरी, चिकनी</td><td class="diseased">भूरे फटे धब्बे, टहनी ऊपर से सूखती</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>बरसात से पहले कटाई-छँटाई:</strong> कैंकर वाली टहनियाँ बरसात शुरू होने से पहले काटकर बाग़ से बाहर जला दें; कटाई का औज़ार हर पेड़ के बाद साफ़ करें।</li>
      <li><strong>लीफ़ माइनर पर रोक:</strong> पत्ती में साँप जैसी टेढ़ी-मेढ़ी सुरंग बनाने वाला यह कीट कैंकर का रास्ता खोलता है। CCRI के अनुसार फेरोमोन ल्यूर से लीफ़ माइनर का हमला नर्सरी और बाग़, दोनों में 4–8 महीनों में 55% तक कम हुआ। प्रभावित टहनियाँ सर्दी में छाँटकर नष्ट करें।</li>
      <li><strong>नया पौधा साफ़:</strong> धब्बे वाला पौधा बाग़ में लाना पूरी बीमारी लाना है।</li>
      <li><strong>हवा रोक:</strong> बाग़ के चारों ओर हवा रोकने वाले पेड़ों की कतार कैंकर का फैलाव और फलों की रगड़ कम करती है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- OTHER -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌧️</span>
      <h2>गोंद रोग, जड़ सड़न और रस चूसने वाले कीट</h2>
    </div>
    <ul>
      <li><strong>गोंद निकलना (gummosis) और जड़ सड़न:</strong> तने के निचले हिस्से से गोंद रिसता है, छाल फटती है और पेड़ धीरे-धीरे कमज़ोर होता है। इसका बड़ा कारण तने के पास पानी रुकना है। थाला ऐसा बनाएँ कि पानी तने को न छुए, और भारी मिट्टी में उठी हुई क्यारी पर पौधा लगाएँ। CCRI ने फ़ाइटोफ़्थोरा जड़ सड़न के लिए एक जैव-नियंत्रक भी मानकीकृत किया है — इसकी उपलब्धता KVK से पूछें।</li>
      <li><strong>रस चूसने वाले कीट (सिट्रस सिल्ला, एफ़िड, माहू):</strong> नई कोंपलों पर ज़्यादा आते हैं। CCRI ने इनका शिकार करने वाले मित्र कीट (क्राइसोपा प्रजाति) को बड़े पैमाने पर पालने की विधि बनाई है। बाग़ में मित्र कीट बचाने के लिए बिना ज़रूरत छिड़काव न करें।</li>
      <li><strong>फल झड़ना:</strong> पानी का अचानक बदलाव (पहले सूखा, फिर भारी सिंचाई) फल झड़ाता है। सिंचाई नियमित और हल्की रखें — ड्रिप सबसे अच्छी। सब्सिडी का तरीका <a href="/articles/pmksy-drip-sinchai-subsidy">ड्रिप सिंचाई सब्सिडी</a> में है।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        कैंकर, गोंद रोग या कीट ज़्यादा फैलें तो कौन सी दवा और कब, यह अपने <strong>KVK / उद्यान विभाग</strong> से पूछें। मात्रा और छिड़काव का तरीका
        दवा के पैक पर छपे लेबल से ही लें, और फल तोड़ने से पहले लेबल पर लिखे इंतज़ार के दिन पूरे करें — नींबू सीधे खाने में इस्तेमाल होता है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- HARVEST -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🧺</span>
      <h2>तुड़ाई और बिक्री</h2>
    </div>
    <ul>
      <li><strong>कब तोड़ें:</strong> फल पूरा आकार ले ले और छिलका चमकदार हरा से हल्का पीला-हरा होने लगे। मंडी के हिसाब से हरा, पूरा भरा फल भी बिकता है।</li>
      <li><strong>कैसे:</strong> कैंची या सिकेटियर से डंठल काटकर तोड़ें; खींचकर तोड़ने से छिलका फटता है और फल जल्दी सड़ता है।</li>
      <li><strong>छँटाई:</strong> बेदाग़, एक आकार के फल अलग; कैंकर के धब्बे वाले फल अचार या रस के लिए। पैकिंग-ग्रेडिंग का तरीका <a href="/articles/sabji-packing-grading-mumbai">इस लेख</a> में है।</li>
      <li><strong>भाव देखकर:</strong> पास की 2-3 मंडियों का भाव देखकर बेचें — <a href="/bhav/lemon">नींबू</a> और <a href="/bhav/lime">लाइम</a> दोनों के भाव KrashiMitra पर हैं।</li>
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
      <li><strong>सड़क किनारे की नर्सरी से सस्ता पौधा</strong> — कैंकर और वायरस अक्सर पौधे के साथ ही आते हैं।</li>
      <li><strong>तने के पास पानी भरना</strong> — गोंद रोग और जड़ सड़न का सबसे बड़ा कारण।</li>
      <li><strong>कैंकर वाली टहनियाँ बरसात में भी पेड़ पर छोड़ना</strong> — हर बारिश के साथ रोग पूरे बाग़ में फैलता है।</li>
      <li><strong>तीनों बहार की फसल लेने का लालच</strong> — पेड़ थकता है, फल छोटे होते हैं। एक मुख्य बहार चुनें।</li>
      <li><strong>फल खींचकर तोड़ना</strong> — छिलका फटता है, फल टिकता नहीं।</li>
      <li><strong>अंदाज़े से दवा या पोषक तत्व का छिड़काव</strong> — मात्रा हमेशा लेबल या KVK से।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>नींबू के बाग़ का कैलेंडर (हस्त बहार को मुख्य मानकर)</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>महीना</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>दिसंबर – जनवरी</td><td>नर्सरी से साफ़ पौधे बुक करना; लीफ़ माइनर वाली टहनियाँ छाँटना; छोटे पौधों को पाले से बचाना</td></tr>
        <tr><td>फ़रवरी – मार्च</td><td>सिंचाई पक्की हो तो रोपाई; खाद <em>(मात्रा: मृदा स्वास्थ्य कार्ड / पैक का लेबल / KVK के अनुसार)</em></td></tr>
        <tr><td>मार्च – मई</td><td>हस्त बहार के फलों की तुड़ाई; नियमित हल्की सिंचाई</td></tr>
        <tr><td>मई – जून</td><td>बरसात से पहले कैंकर वाली टहनियाँ काटकर जलाना; थाले और नालियाँ ठीक करना</td></tr>
        <tr><td>जुलाई – अगस्त</td><td>रोपाई का मुख्य समय; कैंकर और गोंद रोग पर नज़र; पानी न रुके</td></tr>
        <tr><td>अगस्त – सितंबर</td><td>हस्त बहार के लिए फूल से लगभग 1–1.5 महीना पहले सिंचाई रोकना (KVK से तरीका सीखकर)</td></tr>
        <tr><td>सितंबर – अक्टूबर</td><td>हस्त बहार के फूल; फिर नियमित सिंचाई, नई कोंपलों पर लीफ़ माइनर और सिल्ला की निगरानी</td></tr>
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
      नींबू का बाग़ सालों साल चलता है, अगर शुरुआत सही हो। याद रखने की तीन बातें: <strong>पहली</strong> — <strong>रोग-मुक्त पौधा</strong>
      भरोसेमंद नर्सरी से, सही मूलवृंत पर। <strong>दूसरी</strong> — <strong>तने के पास पानी कभी न रुके</strong>; भारी मिट्टी में उठी
      क्यारी। <strong>तीसरी</strong> — बरसात से पहले <strong>कैंकर वाली टहनियाँ काटें</strong> और एक मुख्य बहार चुनें, ज़्यादातर किसानों के
      लिए गर्मी वाली हस्त बहार।
    </p>
    <p><strong>नींबू का पेड़ छोटा दिखता है, पर उसकी जड़ें धैर्य माँगती हैं — साफ़ पौधा और सूखा थाला, यही बाग़ की उम्र है।</strong></p>
  </section>
"""

FAQS = [
    ("नींबू का पौधा कब लगाना चाहिए?",
     "नींबू की रोपाई आम तौर पर <strong>जुलाई-अगस्त</strong> (बरसात) में की जाती है; सिंचाई पक्की हो तो फ़रवरी-मार्च में भी लगा सकते हैं। दिसंबर-जनवरी की ठंड में रोपाई न करें, और पौधा रोग-मुक्त नर्सरी से ही लें।"),
    ("एक एकड़ में नींबू के कितने पौधे लगते हैं?",
     "<strong>6 × 6 मीटर</strong> पर लगभग 110, <strong>4.5 × 4.5 मीटर</strong> पर लगभग 200 और ICAR-CCRI की <strong>4 × 4 मीटर</strong> दूरी पर लगभग 250 पौधे एक एकड़ में लगते हैं। सघन बाग़ (2.5 × 2.5 मीटर) में 650 के आसपास पौधे आते हैं, पर उसमें भारी प्रबंधन चाहिए।"),
    ("नींबू की सबसे अच्छी किस्म कौन सी है?",
     "सबसे ज़्यादा <strong>कागज़ी नींबू</strong> लगता है, पर वह कैंकर के प्रति संवेदनशील है। <strong>प्रमालिनी</strong> को कैंकर-सहनशील, और <strong>विक्रम व साई शरबती</strong> को ज़्यादा उपज वाला बताया गया है; CCRI के प्रयोग में PKM-1 और NRCC acid lime-7 पर कैंकर कम दिखा। अपने इलाके के लिए KVK से पूछें।"),
    ("नींबू का पेड़ कितने साल में फल देता है?",
     "कलमी पौधा आम तौर पर <strong>तीसरे-चौथे साल</strong> से ठीक फल देने लगता है, और बाग़ कई साल तक चलता है। उपज किस्म, दूरी, मिट्टी, पानी और देखभाल पर निर्भर है।"),
    ("गर्मी में नींबू की फसल कैसे लें?",
     "गर्मी (मार्च-मई) में फल लेने के लिए <strong>हस्त बहार</strong> ली जाती है, जिसमें फूल सितंबर-अक्टूबर में आते हैं। चाहे गए फूल से लगभग <strong>एक से डेढ़ महीना पहले</strong> सिंचाई रोकी जाती है, फिर फूल आने पर नियमित पानी दिया जाता है। पहली बार यह तरीका KVK से सीखकर अपनाएँ।"),
    ("नींबू में कैंकर रोग का इलाज क्या है?",
     "कैंकर में पत्ती, फल और टहनी पर <strong>उभरे, खुरदुरे भूरे धब्बे</strong> बनते हैं, और यह बरसात में फैलता है। बरसात से पहले रोगी टहनियाँ काटकर जलाएँ, लीफ़ माइनर पर रोक लगाएँ और साफ़ पौधा लगाएँ। दवा कौन सी और कितनी, यह KVK से पूछें और मात्रा पैक के लेबल से लें।"),
    ("नींबू के पेड़ से गोंद क्यों निकलता है?",
     "तने से गोंद निकलना (<strong>गमोसिस</strong>) अक्सर तने के पास पानी रुकने और जड़-तने की फफूंद सड़न से होता है। थाला ऐसा बनाएँ कि पानी तने को न छुए, भारी मिट्टी में उठी हुई क्यारी पर पौधा लगाएँ, और इलाज के लिए KVK से सलाह लें।"),
    ("नींबू के पत्तों में टेढ़ी-मेढ़ी लकीरें क्यों बनती हैं?",
     "ये <strong>लीफ़ माइनर</strong> कीट की सुरंगें हैं, जो नई पत्तियों में बनती हैं और कैंकर का रास्ता भी खोलती हैं। CCRI के अनुसार फेरोमोन ल्यूर से इसका हमला 4–8 महीनों में 55% तक कम हुआ; प्रभावित टहनियाँ सर्दी में छाँटकर नष्ट करें।"),
]

ARTICLE = {
    "slug": "nimbu-ki-kheti",
    "date": "2026-12-01",
    "date_label": "दिसंबर 2026",
    "read_time": 11,
    "word_count": 2500,
    "lang": "hi",

    "section": "फल बाग़",
    "cat_label": "फल बाग़",
    "cat_query": "fruit",
    "breadcrumb_leaf": "नींबू की खेती",

    "title": "नींबू की खेती — किस्में, एक एकड़ में पौधे, हस्त बहार और कैंकर (2026)",
    "description": "4 × 4 मीटर पर एक एकड़ में ~250 पौधे (ICAR-CCRI)। कागज़ी, प्रमालिनी, साई शरबती; गर्मी की फसल के लिए हस्त बहार; कैंकर और गोंद रोग से बचाव।",
    "keywords": "नींबू की खेती, nimbu ki kheti, kagzi nimbu ki kheti, नींबू की किस्में, कागजी नींबू, प्रमालिनी, साई शरबती, एक एकड़ में नींबू के पौधे, नींबू हस्त बहार, नींबू कैंकर रोग, नींबू गोंद रोग, lemon farming in hindi, acid lime cultivation",

    "og_title": "नींबू की खेती — किस्में, दूरी, गर्मी की फसल और कैंकर से बचाव | KrashiMitra.in",
    "og_desc": "कागज़ी नींबू के बाग़ की पूरी गाइड — साफ़ पौधा, दूरी, हस्त बहार, और कैंकर-गोंद रोग से बचाव, ICAR-CCRI नागपुर की जानकारी से।",

    "hero_image": ("images/articles/nimbu-ki-kheti.webp",
                   "पेड़ पर लगे हरे कागज़ी नींबू और पत्तियाँ",
                   "केरल के कडवूर में पेड़ पर लगे कागज़ी नींबू (acid lime)। किस्म दर्ज नहीं है।"),

    "headline": "नींबू (कागज़ी नींबू) की खेती — किस्में, रोपाई की दूरी, हस्त बहार, कैंकर, लीफ़ माइनर और गोंद रोग",
    "headline_en": "Acid Lime (Kagzi Nimbu) Farming — Varieties, Spacing, Hasta Bahar, Canker, Leaf Miner and Gummosis",
    "schema_desc": "कागज़ी नींबू के बाग़ की पूरी जानकारी: कागज़ी, प्रमालिनी, विक्रम, साई शरबती, PKM-1 किस्में; रोग-मुक्त नर्सरी पौधा और मूलवृंत; 6×6 से 2.5×2.5 मीटर तक दूरी; अंबे, मृग और हस्त बहार; कैंकर, लीफ़ माइनर, गोंद रोग और रस चूसने वाले कीटों से बचाव; तुड़ाई और साल भर का कैलेंडर।",
    "schema_keywords": ["नींबू की खेती", "kagzi nimbu", "acid lime farming", "नींबू कैंकर", "हस्त बहार"],

    "h1": "नींबू की खेती — पूरी जानकारी",
    "h1_en": "Lemon (Acid Lime) Farming — Varieties, Spacing, Bahar and Disease Control",
    "share_title": "नींबू की खेती — एक एकड़ में कितने पौधे, गर्मी की फसल कैसे लें, और कैंकर से बचाव",
    "hero_excerpt": "नींबू की माँग साल भर रहती है, पर कैंकर और तने के पास रुका पानी बाग़ उजाड़ देते हैं। साफ़ पौधे से गर्मी की फसल तक — ICAR-CCRI नागपुर के तरीके।",
    "lede_h2": "नींबू की खेती — एक नज़र में",

    "badges": [("badge-season", "🗓️ रोपाई जुलाई–अगस्त"),
               ("badge-location", "📍 पूरे भारत में"),
               ("badge-disease", "⚠️ कैंकर और गोंद रोग")],

    "quick_facts": [("", "🌳", "~250", "एक एकड़ में पौधे (4 × 4 मीटर)"),
                    ("warn", "☀️", "हस्त बहार", "गर्मी (मार्च–मई) की फसल"),
                    ("danger", "🦠", "कैंकर", "बरसात में सबसे बड़ा रोग")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("lemon", "नींबू का भाव"), ("lime", "लाइम का भाव")],

    "card": {
        "emoji": "🍋",
        "bg": "#fefce8",
        "accent": "#65a30d",
        "tag": "फल · नींबू",
        "tag_bg": "#fef9c3",
        "tag_color": "#3f6212",
        "title": "नींबू की खेती — किस्में, दूरी, हस्त बहार और कैंकर",
        "cats": "fruit",
        "keywords": "नींबू nimbu kagzi lemon lime acid lime प्रमालिनी साई शरबती विक्रम हस्त बहार कैंकर canker गोंद gummosis लीफ़ माइनर बाग़",
    },

    "related": [
        (f"{SITE}/articles/nagpuri-santra-falgal", "#ea580c", "🍊", "फल · संतरा",
         "नागपुरी संतरा — फल झड़ने से कैसे बचाएँ"),
        (f"{SITE}/articles/amrud-ki-kheti", "#4d7c0f", "🍈", "फल · अमरूद",
         "अमरूद की खेती — किस्में, दूरी, सर्दी की फसल और उकठा"),
        (f"{SITE}/articles/aonla-ki-kheti", "#65a30d", "🫒", "फल · आंवला",
         "आंवला की खेती — दो किस्में साथ क्यों, और कब तोड़ें"),
        (f"{SITE}/articles/pmksy-drip-sinchai-subsidy", "#0369a1", "💧", "सिंचाई · योजना",
         "ड्रिप सिंचाई सब्सिडी — PMKSY में आवेदन"),
        (f"{SITE}/articles/zinc-ki-kami-fasal", "#92400e", "🧪", "पोषण · ज़िंक",
         "ज़िंक की कमी — फसल में पहचान और इलाज"),
        (f"{SITE}/bhav/lemon", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "नींबू का आज का मंडी भाव — राज्यवार LIVE रेट"),
    ],
}
