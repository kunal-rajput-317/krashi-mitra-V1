# -*- coding: utf-8 -*-
# ============================================================
# अमरूद की खेती — किस्में (ललित, श्वेता, इलाहाबाद सफ़ेदा), दूरी, बहार, उकठा और फल मक्खी
#
# Why this topic (1 Dec 2026): the winter (mrig bahar) guava crop is being
# picked right now across UP, MP, Bihar and Rajasthan, and December–February
# is when growers plan new orchards and prune after harvest. The site had
# ZERO guava content (one passing word in urea-chhidkav-ghol-matra), while
# /bhav/guava exists and has nothing to link it to. GSC was not consulted
# this round (the session could not reach the Search Console key); the pick
# is seasonal urgency + zero coverage + cluster value. Coordinated with three
# parallel sessions (papita, tamatar, strawberry are theirs, not linked here).
#
# Sources:
#   · ICAR-CISH Lucknow, NHB "CISH Model" ELDP brochure 2019-20: CISH bred four
#     guava varieties — Lalit, Shweta, Dhawal, Lalima — from open-pollinated
#     seedling selections; Lalit and Shweta occupy substantial area; CISH
#     developed an inter-specific wilt-resistant rootstock (P. molle ×
#     P. guajava) tolerant even to sodic soil, with a clonal multiplication
#     technique; wedge grafting through the year; high-density guava cv.
#     Allahabad Safeda and Lalit at 555 plants a hectare (3.0 × 6.0 m).
#   · CISH variety pages as quoted in search results (cish.icar.gov.in was
#     unreachable to fetch directly): Lalit — selection from Apple Colour,
#     firm pink pulp, 185–200 g, ~100 kg a plant at ~6 years. Shweta — half-sib
#     of Apple Colour, snow-white pulp, TSS 12.5–14 °Brix, ~90 kg a plant at
#     6 years. Lalima — crimson skin, ~190 g, 40–50 kg a plant. Dhawal —
#     selection from Allahabad Safeda, vitamin C > 250 mg in 100 g.
#   · CISH pathologist work (Lucknow Tribune): Allahabad Safeda, Dhawal, Lalit,
#     Lalima, Shweta more tolerant to nematodes than foreign varieties.
#   · NHB guava note (gua004): three flowering seasons; take only one crop a
#     year; in North India the winter crop is of better quality and escapes
#     whiteflies; bahar table — Ambe: stress Dec–Jan, flower Feb–Mar, fruit
#     Jul–Aug; Mrig: stress from 3rd week of April, flower Jun–Jul, fruit
#     Nov–Dec; Hasta: stress Aug–Sep, flower Oct–Nov, fruit Mar–Apr. Root
#     pruning in heavy soils / withholding water in light soils. Training:
#     clean trunk 60–90 cm, 4–5 scaffolds 20–25 cm apart, head back at
#     1.5–1.8 m; light annual pruning after harvest; intercrops peas, cowpea,
#     gram. 80–90% flowers set initially, 35–60% reach maturity.
#   · Crop-regulation studies: shoot pruning to ~20 cm in early May most
#     effective; for Lalit pruning can be delayed to the last week of June.
#   · Rainy-season fruit is the one fruit flies hit hardest (ICAR reviews);
#     sanitation (collect + bury fallen fruit) and methyl eugenol traps
#     (2022 ICAR study, Punjab) — no trap numbers printed here.
#   · Guava wilt: Fusarium + nematode complex (ICAR Indian Horticulture,
#     CISH integrated wilt modules incl. Trichoderma; alkaline soil raises risk).
#   · Planting: monsoon (July–September) is the main window, Feb–March where
#     irrigation is assured (ICAR advisory as quoted; NHB). 6 × 6 m ≈ 110
#     plants in an acre.
# No chemical dose is printed (LEGAL_RULES §2); crop-regulation chemicals are
# deliberately not named. No yield is promised; per-plant yields are CISH
# figures and labelled as such (LEGAL_RULES §3). No sapling price is printed.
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
      दिसंबर में उत्तर भारत की मंडियों में सबसे ज़्यादा जो फल आता है, वह है <strong>अमरूद</strong> — इलाहाबाद (प्रयागराज)
      का सफ़ेदा, लखनऊ का ललित, और गाँव-गाँव के देसी पेड़। अमरूद को "ग़रीब का सेब" कहा जाता है, क्योंकि यह कम
      पानी, कम देखभाल और लगभग हर तरह की मिट्टी में फल दे देता है। एक बार लगाया बाग़ कई साल तक फल देता है।
    </p>
    <p>
      पर ज़्यादातर बाग़ अपनी क्षमता से बहुत कम देते हैं, और इसकी तीन वजहें बार-बार सामने आती हैं — <strong>ग़लत किस्म और
      कच्चा पौधा</strong>, <strong>बरसात की फसल</strong> (जिसमें फल मक्खी लग जाती है), और <strong>उकठा रोग</strong> जो पूरा
      पेड़ सुखा देता है। इस लेख में केंद्रीय उपोष्ण बागवानी संस्थान (ICAR-CISH), लखनऊ और राष्ट्रीय बागवानी बोर्ड (NHB) की
      जानकारी के आधार पर किस्म चुनने से लेकर पौधे की दूरी, सर्दी की फसल लेने का तरीका (बहार) और रोगों से बचाव तक सब
      कुछ है।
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

  <!-- CLIMATE / SOIL -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌤️</span>
      <h2>अमरूद कहाँ और किस मिट्टी में अच्छा होता है?</h2>
    </div>
    <p>
      अमरूद उष्ण और उपोष्ण, दोनों तरह के इलाकों में होता है। उत्तर प्रदेश, मध्य प्रदेश, बिहार, राजस्थान, महाराष्ट्र,
      पश्चिम बंगाल और आंध्र प्रदेश में इसके बड़े बाग़ हैं। प्रयागराज-कौशांबी का इलाका अपने सफ़ेदा अमरूद के लिए जाना
      जाता है, और राजस्थान में सवाई माधोपुर।
    </p>
    <ul>
      <li><strong>मिट्टी:</strong> दोमट और बलुई दोमट सबसे अच्छी। अमरूद कुछ हद तक ऊसर (क्षारीय) मिट्टी भी सह लेता है, पर ज़्यादा क्षारीय मिट्टी में उकठा रोग का ख़तरा बढ़ता है। ऊसर सुधार का तरीका <a href="/articles/usar-bhumi-sudhar-jipsam">ऊसर भूमि सुधार</a> में है।</li>
      <li><strong>पानी का निकास:</strong> सबसे ज़रूरी शर्त। जिस खेत में बरसात का पानी कई दिन खड़ा रहता है, वहाँ अमरूद की जड़ें सड़ती हैं और उकठा आता है।</li>
      <li><strong>ठंड और पाला:</strong> बड़े पेड़ ठंड सह लेते हैं, पर एक-दो साल के छोटे पौधे पाले में झुलस सकते हैं। दिसंबर-जनवरी में छोटे पौधों को पुआल या सरकंडे की छप्पर से ढकें — तरीका <a href="/articles/pala-tushar-se-fasal-bachav">पाले से बचाव</a> में है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- VARIETIES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🍈</span>
      <h2>अमरूद की उन्नत किस्में — कौन सी लगाएँ?</h2>
    </div>
    <p>
      ICAR-CISH, लखनऊ ने अमरूद की चार किस्में तैयार की हैं — <strong>ललित, श्वेता, धवल और ललिमा</strong>। संस्थान के अनुसार
      ललित और श्वेता आज देश के बड़े रकबे पर लगी हैं। पुरानी किस्मों में <strong>इलाहाबाद सफ़ेदा</strong> और
      <strong>लखनऊ-49 (सरदार)</strong> सबसे प्रचलित हैं।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>किस्म</th><th>गूदा / रंग</th><th>ख़ास बात (CISH / शोध के अनुसार)</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>इलाहाबाद सफ़ेदा</strong></td><td>सफ़ेद गूदा, गोल फल</td><td>सबसे पुरानी और लोकप्रिय टेबल किस्म; मीठा स्वाद</td></tr>
        <tr><td><strong>लखनऊ-49 (सरदार)</strong></td><td>सफ़ेद गूदा</td><td>पुरानी प्रचलित किस्म, उत्तर भारत में बहुत लगाई जाती है</td></tr>
        <tr><td><strong>ललित (CISH)</strong></td><td>गुलाबी, सख़्त गूदा; छिलके पर लाली</td><td>फल लगभग 185–200 ग्राम; लगभग 6 साल के एक पौधे से लगभग 100 किलो दर्ज; खाने और जूस-जैम, दोनों के लिए</td></tr>
        <tr><td><strong>श्वेता (CISH)</strong></td><td>बर्फ़ जैसा सफ़ेद गूदा, छिलके पर लाली</td><td>मिठास (TSS) 12.5–14 ब्रिक्स; 6 साल के एक पौधे से लगभग 90 किलो दर्ज; उत्तर भारत के लिए उपयुक्त</td></tr>
        <tr><td><strong>ललिमा (CISH)</strong></td><td>छिलका गहरा लाल (क्रिमसन)</td><td>फल लगभग 190 ग्राम; एक पौधे से लगभग 40–50 किलो दर्ज; दिखने में आकर्षक</td></tr>
        <tr><td><strong>धवल (CISH)</strong></td><td>सफ़ेद गूदा</td><td>इलाहाबाद सफ़ेदा से चुनी गई; विटामिन C ज़्यादा</td></tr>
      </tbody>
    </table>
    <p>
      ऊपर की उपज <strong>संस्थान के परीक्षण-बाग़ के आँकड़े</strong> हैं, कोई वादा नहीं। आपके बाग़ में मिट्टी, पानी, पौधे की
      उम्र और देखभाल के हिसाब से उपज कम-ज़्यादा होगी।
    </p>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>देसी किस्मों की एक छिपी ताक़त:</strong> CISH के एक वैज्ञानिक के काम में इलाहाबाद सफ़ेदा, धवल, ललित, ललिमा और
        श्वेता, बाहर से आई किस्मों की तुलना में जड़ों के सूत्रकृमि (नेमाटोड) के प्रति ज़्यादा सहनशील पाई गईं। बाहर की
        किस्म लेने से पहले अपने ज़िले के KVK या उद्यान विभाग से पूछ लें कि आपके इलाके में वह कैसी चल रही है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- PLANTING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌳</span>
      <h2>रोपाई — कब, कितनी दूरी, कैसा पौधा</h2>
    </div>
    <ul>
      <li><strong>समय:</strong> मुख्य समय बरसात का है — <strong>जुलाई से सितंबर</strong>। जहाँ सिंचाई पक्की है, वहाँ <strong>फ़रवरी-मार्च</strong> में भी रोपाई होती है। दिसंबर-जनवरी की ठंड में रोपाई न करें; यह समय बाग़ की योजना, गड्ढे खोदने और पौधे बुक करने का है।</li>
      <li><strong>पौधा:</strong> बीज से उगा पौधा माँ जैसा फल नहीं देता। हमेशा <strong>कलमी (ग्राफ़्टेड) या गूटी वाला पौधा</strong> लें। CISH ने अमरूद की फाना कलम (wedge grafting) से साल भर पौधे बनाने की तकनीक दी है।</li>
      <li><strong>कहाँ से:</strong> CISH लखनऊ, कृषि विश्वविद्यालय, राज्य उद्यान विभाग की पौधशाला, या पंजीकृत नर्सरी से — पक्का बिल लें, जिस पर किस्म का नाम लिखा हो। CISH की किस्में सिर्फ़ उन्हीं नर्सरियों से बिकनी चाहिए जिन्होंने संस्थान से तकनीक ली है।</li>
      <li><strong>उकठा वाले इलाके में:</strong> CISH ने अमरूद की जंगली प्रजाति (<em>Psidium molle</em>) और अमरूद को मिलाकर <strong>उकठा-रोधी मूलवृंत (rootstock)</strong> बनाया है, जो ऊसर मिट्टी भी सह लेता है। जहाँ पहले उकठा से पेड़ मरे हों, वहाँ ऐसे मूलवृंत पर बँधा पौधा पूछें।</li>
    </ul>
    <table class="article-table">
      <thead>
        <tr><th>तरीका</th><th>पौधे से पौधे × कतार से कतार</th><th>पौधे (लगभग)</th></tr>
      </thead>
      <tbody>
        <tr><td>पारंपरिक बाग़</td><td>6 × 6 मीटर</td><td>एक एकड़ में लगभग 110</td></tr>
        <tr><td>पारंपरिक (कुछ कम दूरी)</td><td>5 × 5 मीटर</td><td>एक एकड़ में लगभग 160</td></tr>
        <tr><td>CISH सघन बाग़ (सफ़ेदा, ललित)</td><td>3 × 6 मीटर</td><td>एक हेक्टेयर में 555 — यानी एक एकड़ में लगभग 220</td></tr>
        <tr><td>बहुत सघन (मीडो) — शोध</td><td>2 × 1 मीटर</td><td>हर साल भारी कटाई-छँटाई चाहिए; अनुभवी बाग़वान के लिए</td></tr>
      </tbody>
    </table>
    <p>
      सघन बाग़ में पौधे ज़्यादा हैं, इसलिए शुरू के सालों में उपज जल्दी बढ़ती है, पर हर साल छँटाई करनी ही पड़ती है, वरना
      पेड़ आपस में उलझ जाते हैं। गड्ढे में सड़ी गोबर खाद मिलाकर भरें; कितनी रासायनिक खाद डालनी है, यह अपने खेत के मृदा
      स्वास्थ्य कार्ड (Soil Health Card) की सिफ़ारिश से तय करें, या अपने KVK / कृषि विभाग से पूछें।
    </p>
    <div class="tip-box tip">
      <span class="tip-icon">🌾</span>
      <div class="tip-content">
        <strong>पहले 2-3 साल ख़ाली ज़मीन से कमाई:</strong> NHB के अनुसार छोटे बाग़ में कतारों के बीच <strong>मटर, लोबिया और चना</strong>
        जैसी फसलें सफलता से ली जा सकती हैं। ये दलहन मिट्टी को भी सुधारती हैं। मटर का तरीका <a href="/articles/matar-ki-kheti">मटर की खेती</a> में है।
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

  <!-- BAHAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>बहार — साल में एक फसल, और वह सर्दी की</h2>
    </div>
    <p>
      अमरूद में साल में तीन बार फूल आ सकते हैं। इन्हें <strong>बहार</strong> कहते हैं। NHB के अनुसार साल में
      <strong>सिर्फ़ एक फसल लेना</strong> अच्छा है, और <strong>उत्तर भारत में सर्दी की फसल</strong> (मृग बहार) की गुणवत्ता बेहतर
      होती है और उसके फल सफ़ेद मक्खी से भी बचे रहते हैं। बरसात वाली फसल में फल मक्खी सबसे ज़्यादा लगती है और फल फीके
      होते हैं।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>बहार</th><th>पानी रोकना</th><th>फूल</th><th>फल तोड़ना</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>अंबे बहार</strong> (बरसात की फसल)</td><td>दिसंबर – जनवरी</td><td>फ़रवरी – मार्च</td><td class="diseased">जुलाई – अगस्त (फल मक्खी का ख़तरा)</td></tr>
        <tr><td><strong>मृग बहार</strong> (सर्दी की फसल)</td><td>अप्रैल के तीसरे हफ़्ते से</td><td>जून – जुलाई</td><td class="healthy">नवंबर – दिसंबर (उत्तर भारत में सबसे अच्छी)</td></tr>
        <tr><td><strong>हस्त बहार</strong></td><td>अगस्त – सितंबर</td><td>अक्टूबर – नवंबर</td><td>मार्च – अप्रैल</td></tr>
      </tbody>
    </table>
    <p><strong>सर्दी की फसल कैसे लें — बिना दवा के तरीके:</strong></p>
    <ul>
      <li><strong>टहनियों की छँटाई (मई):</strong> शोध में <strong>मई की शुरुआत</strong> में पिछले साल की टहनियों को छोटा करना (लगभग 20 से.मी. तक) बरसात के फूल रोकने और सर्दी की फसल बढ़ाने में सबसे असरदार रहा। ललित किस्म में यह छँटाई जून के आख़िरी हफ़्ते तक भी की जा सकती है।</li>
      <li><strong>पानी रोकना:</strong> हल्की मिट्टी में अप्रैल-मई में सिंचाई रोकने से पेड़ आराम करता है और बरसात के फूल कम आते हैं। भारी मिट्टी में कुछ जगहों पर जड़ों की हल्की छँटाई की जाती है — पहली बार करने से पहले KVK से तरीका सीख लें।</li>
      <li><strong>बरसात के फूल हाथ से तोड़ना:</strong> छोटे बाग़ में अप्रैल-मई के फूल हाथ से झाड़ देना सबसे सुरक्षित तरीका है।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        फूल झड़ाने के लिए कुछ रसायन भी इस्तेमाल होते हैं, पर उनकी मात्रा ज़रा भी ज़्यादा हो तो पत्तियाँ और टहनियाँ झुलसती
        हैं। रसायन से बहार नियंत्रण सिर्फ़ अपने <strong>KVK / उद्यान विभाग</strong> की सलाह पर करें, और मात्रा पैक के लेबल से ही लें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- TRAINING / PRUNING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">✂️</span>
      <h2>पेड़ को आकार देना और फल तोड़ने के बाद छँटाई</h2>
    </div>
    <ul>
      <li><strong>तना साफ़ रखें:</strong> NHB के अनुसार ज़मीन से 60–90 से.मी. तक तने पर कोई शाखा न रहने दें।</li>
      <li><strong>4-5 मुख्य शाखाएँ:</strong> उसके ऊपर 4-5 मज़बूत शाखाएँ, एक-दूसरे से 20–25 से.मी. की दूरी पर, अलग-अलग दिशा में।</li>
      <li><strong>ऊँचाई रोकें:</strong> पौधा 1.5–1.8 मीटर का हो जाए तो ऊपर से काट दें, ताकि बीच खुला रहे और धूप अंदर पहुँचे।</li>
      <li><strong>फल तोड़ने के बाद हल्की छँटाई:</strong> सूखी, रोगी, आपस में उलझी टहनियाँ और जड़ के पास से निकले फुटाव हर साल हटाएँ। छँटे हुए पेड़ पर फल बड़े होते हैं।</li>
      <li><strong>कटे हिस्से की सफ़ाई:</strong> मोटी टहनी काटें तो साफ़, तेज़ औज़ार से काटें ताकि छाल न फटे।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- WILT -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🍂</span>
      <h2>उकठा (विल्ट) रोग — अमरूद का सबसे बड़ा दुश्मन</h2>
    </div>
    <p>
      उकठा में पहले कुछ टहनियों की पत्तियाँ पीली-भूरी होकर मुरझाती हैं, फिर एक-एक करके शाखाएँ सूखती हैं और कुछ ही
      हफ़्तों-महीनों में पूरा पेड़ सूख जाता है। यह मिट्टी से आने वाला फफूंद रोग है, और शोध बताते हैं कि जड़ों के
      <strong>सूत्रकृमि (नेमाटोड)</strong> जड़ों में घाव बनाकर फफूंद का रास्ता खोलते हैं — इसलिए दोनों मिलकर ज़्यादा नुकसान करते हैं।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>पहचान बिंदु</th><th>✅ स्वस्थ पेड़</th><th>❌ उकठा वाला पेड़</th></tr>
      </thead>
      <tbody>
        <tr><td>पत्तियाँ</td><td class="healthy">गहरी हरी, चमकदार</td><td class="diseased">पीली-भूरी, किनारों से झुलसी, फिर झड़ती</td></tr>
        <tr><td>शाखाएँ</td><td class="healthy">सब हरी</td><td class="diseased">एक तरफ़ से एक-एक करके सूखती</td></tr>
        <tr><td>जड़</td><td class="healthy">सफ़ेद, फैली हुई</td><td class="diseased">काली पड़ी, सड़ी; कई बार गाँठें (नेमाटोड)</td></tr>
        <tr><td>फल</td><td class="healthy">पूरे आकार के</td><td class="diseased">छोटे, सख़्त, पकने से पहले झड़ते</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>पानी खड़ा न होने दें:</strong> बाग़ में नाली बनाकर बरसात का पानी निकालें। तने के पास थाला ऊँचा रखें।</li>
      <li><strong>सूखा पेड़ तुरंत हटाएँ:</strong> पूरी तरह सूखे पेड़ को जड़ समेत उखाड़कर बाग़ से बाहर नष्ट करें। उसी गड्ढे में तुरंत नया पौधा न लगाएँ।</li>
      <li><strong>जड़ों के पास चोट न करें:</strong> तने के पास गहरी जुताई या कुदाल चलाने से जड़ें कटती हैं और रोग को रास्ता मिलता है।</li>
      <li><strong>जैविक खाद और जैव-नियंत्रक:</strong> गोबर की सड़ी खाद मिट्टी को स्वस्थ रखती है। CISH के उकठा प्रबंधन में <strong>ट्राइकोडर्मा</strong> जैसे जैव-नियंत्रक भी शामिल हैं — कब और कितना, यह पैक के लेबल या KVK से लें।</li>
      <li><strong>नया बाग़ उकठा-रोधी मूलवृंत पर:</strong> जिस इलाके में उकठा आम है, वहाँ CISH के उकठा-रोधी मूलवृंत वाला पौधा सबसे पक्का बचाव है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- FRUIT FLY -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🪰</span>
      <h2>फल मक्खी — कीड़े वाले अमरूद से कैसे बचें</h2>
    </div>
    <p>
      अमरूद काटने पर अंदर सफ़ेद सुंडियाँ मिलें, तो यह <strong>फल मक्खी</strong> का काम है। मक्खी पकते फल के छिलके में अंडे देती है,
      सुंडियाँ गूदा खाती हैं और फल सड़कर गिर जाता है। ICAR के शोध के अनुसार इसका हमला <strong>बरसात की फसल</strong> पर सबसे
      ज़्यादा होता है — यही सबसे बड़ा कारण है कि उत्तर भारत में सर्दी की फसल ली जाती है।
    </p>
    <ul>
      <li><strong>गिरे फल रोज़ उठाएँ:</strong> गिरे और कीड़े वाले फलों को इकट्ठा करके गहरे गड्ढे में दबा दें। खुले में छोड़े फलों से अगली पीढ़ी की मक्खियाँ निकलती हैं।</li>
      <li><strong>फेरोमोन ट्रैप:</strong> मिथाइल यूजेनॉल वाले ट्रैप नर मक्खियों को खींचकर फँसाते हैं। पंजाब में ICAR के 2022 के प्रयोग में ये ट्रैप, ख़ासकर बरसात में, फल मक्खी रोकने के सबसे असरदार तरीकों में रहे। एक बाग़ में कितने ट्रैप लगें और ल्यूर कब बदलें, यह ट्रैप के पैक या KVK से पूछें।</li>
      <li><strong>फल समय पर तोड़ें:</strong> पेड़ पर ज़्यादा पकने न दें। रंग बदलते ही (हरे से हल्का पीला) तोड़ लें।</li>
      <li><strong>गर्मी में जुताई:</strong> पेड़ों के बीच की मिट्टी की हल्की जुताई से मिट्टी में छिपे प्यूपा धूप में नष्ट होते हैं।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        कीट या रोग ज़्यादा फैल जाए तो कौन सी दवा और कब, यह अपने <strong>KVK / उद्यान विभाग</strong> से पूछें। मात्रा और छिड़काव का
        तरीका दवा के पैक पर छपे लेबल से लें, और फल तोड़ने से पहले लेबल पर लिखे इंतज़ार के दिन ज़रूर पूरे करें — अमरूद सीधे
        खाया जाने वाला फल है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- HARVEST -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🧺</span>
      <h2>तुड़ाई, पैकिंग और बिक्री</h2>
    </div>
    <ul>
      <li><strong>कब तोड़ें:</strong> जब फल का रंग गहरे हरे से हल्का पीला-हरा होने लगे। सर्दी की फसल में हर 4-5 दिन पर तुड़ाई करें।</li>
      <li><strong>कैसे:</strong> फल को डंठल और एक-दो पत्तियों के साथ तोड़ें; फेंकें नहीं, चोट लगा अमरूद जल्दी काला पड़ता है।</li>
      <li><strong>छँटाई:</strong> बड़े, बेदाग़ फल अलग और छोटे-दाग़ी फल अलग रखें। एक जैसे फल की पेटी का भाव बेहतर मिलता है — तरीका <a href="/articles/sabji-packing-grading-mumbai">पैकिंग-ग्रेडिंग</a> वाले लेख में है।</li>
      <li><strong>प्रसंस्करण:</strong> ललित जैसी किस्में जूस, जैम और जेली के लिए भी अच्छी मानी जाती हैं — छोटे फल वहाँ काम आ सकते हैं।</li>
      <li><strong>भाव देखकर बेचें:</strong> अमरूद जल्दी ख़राब होता है, इसलिए पास की 2-3 मंडियों का भाव देखकर तय करें। आज का भाव <a href="/bhav/guava">अमरूद का मंडी भाव</a> पर देखें।</li>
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
      <li><strong>बीज से उगा पौधा लगाना</strong> — फल माँ जैसा नहीं आता, और फल आने में भी देर होती है।</li>
      <li><strong>बिना बिल, बिना नाम की नर्सरी से पौधा</strong> — नाम ललित, निकला कुछ और। पाँच साल बाद पता चलता है।</li>
      <li><strong>बरसात और सर्दी, दोनों फसल लेने का लालच</strong> — पेड़ थकता है, बरसात के फल फल मक्खी खाती है, और सर्दी के फल छोटे रह जाते हैं।</li>
      <li><strong>पानी खड़ा रहने देना</strong> — उकठा का सबसे बड़ा कारण।</li>
      <li><strong>सूखे पेड़ को बाग़ में ही छोड़ देना</strong> — रोग पास के पेड़ों तक फैलता है।</li>
      <li><strong>गिरे फल पेड़ के नीचे सड़ने देना</strong> — अगले साल की फल मक्खियाँ यहीं से आती हैं।</li>
      <li><strong>दिसंबर-जनवरी की ठंड में नया पौधा लगाना</strong> — पाले में झुलसने का ख़तरा।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>अमरूद के बाग़ का साल भर का कैलेंडर (उत्तर भारत, सर्दी की फसल)</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>महीना</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>नवंबर – फ़रवरी</td><td>सर्दी की फसल की तुड़ाई (हर 4-5 दिन); छोटे पौधों को पाले से ढकना</td></tr>
        <tr><td>फ़रवरी – मार्च</td><td>तुड़ाई के बाद हल्की छँटाई; सिंचाई पक्की हो तो नई रोपाई; खाद <em>(मात्रा: मृदा स्वास्थ्य कार्ड / पैक का लेबल / KVK के अनुसार)</em></td></tr>
        <tr><td>अप्रैल – मई</td><td>बरसात के फूल रोकने के लिए पानी रोकना; मई की शुरुआत में टहनियों की छँटाई; गर्मी की जुताई</td></tr>
        <tr><td>जून – जुलाई</td><td>सर्दी की फसल के फूल (मृग बहार); बरसात से पहले नालियाँ ठीक करना</td></tr>
        <tr><td>जुलाई – सितंबर</td><td>नई रोपाई का मुख्य समय; उकठा वाले पेड़ों पर नज़र; गिरे फल दबाना</td></tr>
        <tr><td>अगस्त – अक्टूबर</td><td>फल बढ़ना; फल मक्खी के ट्रैप; सिंचाई नियमित</td></tr>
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
      अमरूद कम ख़र्च में लंबे समय तक फल देने वाला बाग़ है, अगर तीन बातें ठीक हों। <strong>पहली</strong> — पंजीकृत नर्सरी से
      <strong>कलमी पौधा</strong> और सही किस्म (इलाहाबाद सफ़ेदा, ललित, श्वेता)। <strong>दूसरी</strong> — उत्तर भारत में
      <strong>साल में एक, सर्दी की फसल</strong>; इसके लिए मई में छँटाई और पानी रोकना। <strong>तीसरी</strong> — बाग़ में
      <strong>पानी न रुके</strong> और गिरे फल रोज़ उठें, ताकि उकठा और फल मक्खी दूर रहें।
    </p>
    <p><strong>अमरूद का बाग़ एक बार लगता है — इसलिए पौधा चुनने में एक हफ़्ता ज़्यादा लगाइए, पछताने में पाँच साल नहीं।</strong></p>
  </section>
"""

FAQS = [
    ("अमरूद का पौधा कब लगाना चाहिए?",
     "अमरूद की रोपाई का मुख्य समय <strong>जुलाई से सितंबर</strong> (बरसात) है; जहाँ सिंचाई पक्की हो वहाँ <strong>फ़रवरी-मार्च</strong> में भी लगा सकते हैं। दिसंबर-जनवरी की ठंड में रोपाई न करें, क्योंकि छोटे पौधे पाले में झुलस सकते हैं।"),
    ("एक एकड़ में अमरूद के कितने पौधे लगते हैं?",
     "पारंपरिक <strong>6 × 6 मीटर</strong> दूरी पर एक एकड़ में लगभग <strong>110 पौधे</strong> लगते हैं। CISH लखनऊ की सघन विधि (3 × 6 मीटर) में एक हेक्टेयर में 555, यानी एक एकड़ में लगभग 220 पौधे लगते हैं, पर इसमें हर साल छँटाई ज़रूरी है।"),
    ("अमरूद की सबसे अच्छी किस्म कौन सी है?",
     "उत्तर भारत में <strong>इलाहाबाद सफ़ेदा, लखनऊ-49 (सरदार), ललित और श्वेता</strong> सबसे प्रचलित हैं। ललित (गुलाबी गूदा) और श्वेता (सफ़ेद गूदा) ICAR-CISH लखनऊ की किस्में हैं; संस्थान के बाग़ में लगभग 6 साल के ललित के एक पौधे से लगभग 100 किलो फल दर्ज हुए। अपने इलाके के लिए अंतिम चुनाव KVK से पूछकर करें।"),
    ("अमरूद में साल में कितनी बार फल आते हैं?",
     "अमरूद में साल में <strong>तीन बार</strong> फूल आ सकते हैं — अंबे, मृग और हस्त बहार — पर NHB के अनुसार <strong>सिर्फ़ एक फसल</strong> लेना अच्छा है। उत्तर भारत में सर्दी की फसल (मृग बहार, फल नवंबर-दिसंबर) की गुणवत्ता सबसे अच्छी होती है और उसमें फल मक्खी कम लगती है।"),
    ("अमरूद में सर्दी की फसल कैसे लें?",
     "सर्दी की फसल के लिए <strong>मई की शुरुआत में</strong> पिछली टहनियों को छोटा करें और अप्रैल-मई में सिंचाई रोकें, ताकि बरसात के फूल कम आएँ। छोटे बाग़ में बरसात के फूल हाथ से झाड़ना सबसे सुरक्षित है; रसायन से बहार नियंत्रण सिर्फ़ KVK की सलाह पर करें।"),
    ("अमरूद का पेड़ सूख रहा है, क्या करें?",
     "पेड़ एक-एक शाखा करके सूख रहा हो तो यह <strong>उकठा (विल्ट) रोग</strong> हो सकता है, जो मिट्टी के फफूंद और जड़ों के नेमाटोड से फैलता है। बाग़ में पानी न रुकने दें, पूरी तरह सूखा पेड़ जड़ समेत हटाएँ, और नए बाग़ के लिए CISH का उकठा-रोधी मूलवृंत वाला पौधा लें; दवा के लिए KVK से पूछें।"),
    ("अमरूद में कीड़े क्यों पड़ते हैं?",
     "अमरूद के अंदर की सफ़ेद सुंडियाँ <strong>फल मक्खी</strong> की होती हैं, जो सबसे ज़्यादा <strong>बरसात की फसल</strong> पर लगती है। गिरे फल रोज़ उठाकर गड्ढे में दबाएँ, मिथाइल यूजेनॉल वाले फेरोमोन ट्रैप लगाएँ, फल समय पर तोड़ें, और उत्तर भारत में बरसात की जगह सर्दी की फसल लें।"),
    ("अमरूद का पेड़ कितने साल में फल देता है?",
     "कलमी पौधा आम तौर पर <strong>2-3 साल</strong> में फल देना शुरू करता है, और पेड़ बढ़ने के साथ उपज बढ़ती है। CISH के आँकड़ों में लगभग 6 साल के ललित के एक पौधे से लगभग 100 किलो और श्वेता से लगभग 90 किलो फल दर्ज हुए — यह परीक्षण-बाग़ का आँकड़ा है, कोई वादा नहीं।"),
]

ARTICLE = {
    "slug": "amrud-ki-kheti",
    "date": "2026-12-01",
    "date_label": "दिसंबर 2026",
    "read_time": 11,
    "word_count": 2600,
    "lang": "hi",

    "section": "फल बाग़",
    "cat_label": "फल बाग़",
    "cat_query": "fruit",
    "breadcrumb_leaf": "अमरूद की खेती",

    "title": "अमरूद की खेती — किस्में, दूरी, सर्दी की फसल और उकठा रोग (2026)",
    "description": "6 × 6 मीटर पर एक एकड़ में लगभग 110 पौधे। ललित, श्वेता, इलाहाबाद सफ़ेदा; मई की छँटाई से सर्दी की फसल; उकठा और फल मक्खी से बचाव — CISH लखनऊ के तरीके।",
    "keywords": "अमरूद की खेती, amrud ki kheti, amrood ki kheti kaise kare, guava farming in hindi, अमरूद की किस्में, ललित अमरूद, श्वेता अमरूद, इलाहाबाद सफेदा, एक एकड़ में अमरूद के पौधे, अमरूद में उकठा रोग, अमरूद में फल मक्खी, अमरूद बहार, guava wilt, guava fruit fly",

    "og_title": "अमरूद की खेती — ललित, श्वेता, सफ़ेदा; सर्दी की फसल और उकठा से बचाव | KrashiMitra.in",
    "og_desc": "किस्म, दूरी, बहार और रोग — CISH लखनऊ और NHB की जानकारी से अमरूद के बाग़ की पूरी गाइड।",

    "hero_image": ("images/articles/amrud-ki-kheti.webp",
                   "पेड़ की टहनी पर लगे हरे अमरूद के फल और पत्तियाँ",
                   "केरल के कडवूर में पेड़ पर लगे अमरूद। तस्वीर में कौन सी किस्म है, यह दर्ज नहीं है।"),

    "headline": "अमरूद की खेती — उन्नत किस्में, रोपाई की दूरी, सर्दी की फसल (बहार), उकठा रोग और फल मक्खी",
    "headline_en": "Guava Farming in India — Varieties, Spacing, Winter Crop Regulation, Wilt and Fruit Fly",
    "schema_desc": "अमरूद के बाग़ की पूरी जानकारी: ICAR-CISH की ललित, श्वेता, ललिमा, धवल और इलाहाबाद सफ़ेदा किस्में, रोपाई का समय, पारंपरिक और सघन दूरी, साल में एक सर्दी की फसल लेने के लिए बहार नियंत्रण, पेड़ को आकार देना, उकठा रोग और फल मक्खी से बचाव, तुड़ाई और साल भर का कैलेंडर।",
    "schema_keywords": ["अमरूद की खेती", "guava farming", "ललित अमरूद", "अमरूद उकठा", "अमरूद बहार"],

    "h1": "अमरूद की खेती — पूरी जानकारी",
    "h1_en": "Guava Farming — Varieties, Spacing, Winter Crop and Disease Control",
    "share_title": "अमरूद की खेती — किस्में, एक एकड़ में कितने पौधे, सर्दी की फसल और उकठा से बचाव",
    "hero_excerpt": "अमरूद कम पानी में सालों फल देने वाला बाग़ है, पर ग़लत पौधा, बरसात की फसल और उकठा रोग उपज आधी कर देते हैं। CISH लखनऊ के तरीके से पूरी योजना।",
    "lede_h2": "अमरूद की खेती — एक नज़र में",

    "badges": [("badge-season", "🗓️ रोपाई जुलाई–सितंबर"),
               ("badge-location", "📍 उत्तर प्रदेश, MP, बिहार, राजस्थान"),
               ("badge-disease", "⚠️ उकठा और फल मक्खी")],

    "quick_facts": [("", "🌳", "~110", "एक एकड़ में पौधे (6 × 6 मीटर)"),
                    ("warn", "🗓️", "मई", "सर्दी की फसल के लिए छँटाई"),
                    ("danger", "🍂", "उकठा", "बाग़ का सबसे बड़ा रोग")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("guava", "अमरूद का भाव")],

    "card": {
        "emoji": "🍈",
        "bg": "#f0fdf4",
        "accent": "#4d7c0f",
        "tag": "फल · अमरूद",
        "tag_bg": "#ecfccb",
        "tag_color": "#3f6212",
        "title": "अमरूद की खेती — किस्में, दूरी, सर्दी की फसल और उकठा",
        "cats": "fruit",
        "keywords": "अमरूद amrud amrood guava ललित श्वेता इलाहाबाद सफेदा बहार उकठा wilt फल मक्खी fruit fly बाग़",
    },

    "related": [
        (f"{SITE}/articles/aam-utpadan-up", "#ca8a04", "🥭", "फल · आम",
         "उत्तर प्रदेश में आम का उत्पादन — पूरी गाइड"),
        (f"{SITE}/articles/nagpuri-santra-falgal", "#ea580c", "🍊", "फल · संतरा",
         "नागपुरी संतरा — फल झड़ने से कैसे बचाएँ"),
        (f"{SITE}/articles/pmksy-drip-sinchai-subsidy", "#0369a1", "💧", "सिंचाई · योजना",
         "ड्रिप सिंचाई सब्सिडी — PMKSY में आवेदन"),
        (f"{SITE}/articles/aonla-ki-kheti", "#65a30d", "🫒", "फल · आंवला",
         "आंवला की खेती — दो किस्में साथ क्यों, और कब तोड़ें"),
        (f"{SITE}/articles/nimbu-ki-kheti", "#65a30d", "🍋", "फल · नींबू",
         "नींबू की खेती — किस्में, दूरी, हस्त बहार और कैंकर"),
        (f"{SITE}/articles/usar-bhumi-sudhar-jipsam", "#92400e", "🧱", "मिट्टी · ऊसर",
         "ऊसर भूमि सुधार — जिप्सम से"),
        (f"{SITE}/bhav/guava", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "अमरूद का आज का मंडी भाव — राज्यवार LIVE रेट"),
    ],
}
