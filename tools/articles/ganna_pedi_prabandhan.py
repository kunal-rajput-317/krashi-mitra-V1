# -*- coding: utf-8 -*-
# ============================================================
# गन्ने की पेड़ी (रैटून) प्रबंधन — कटाई के बाद के काम, सर्दी की कटाई, खाली जगह भराई
#
# Why this topic (1 Dec 2026): the crushing season is running, and every field
# cut from now on either becomes a ratoon or is ploughed out. Ratoon is roughly
# half of the subtropical cane area, yet the site has no page on it: पेड़ी only
# appears as one line in sharadkalin-ganna-buvai and one FAQ in ganna-guide-up.
# The /ganna cluster (hub, satta-parchi, rog, choti-bedhak, sharadkalin) gives
# it a ready link graph. GSC was not consulted this round (the session could
# not reach the Search Console key); the pick is seasonal urgency + zero
# coverage + cluster value, per tools/ARTICLE-TEMPLATE.md.
#
# Sources:
#   · Low-temperature stubble-bud sprouting (IISR authors, agris.fao.org
#     record 65de548e…): sprouting ~80% at 25 °C, 56% at 15 °C, 23% at 6 °C.
#   · Harvest-date study (2003): sprouting of stubble buds significantly lower
#     for December and January initiated ratoons than November and February.
#   · Ratoon initiated in spring (March) gave more millable canes, cane yield
#     and sucrose than ratoons initiated in January or May (subtropical India).
#   · Ratoon ripens ~1 to 1.5 months earlier than the plant crop (ratoon
#     agronomy reviews; Wikipedia "Ratoon" summarising Indian work).
#   · Ratoon decline in India ~20%, up to ~40% in subtropical India; breeding
#     paper: average plant-vs-ratoon gap 20–25%.
#   · IISR Lucknow: cut protruding stubble close to ground level (stubble
#     shaving) to make the underground buds sprout; trash mulching in alternate
#     rows conserves moisture, reduces weeds, keeps soil organic carbon; the
#     tractor-drawn trash mulcher-cum-stubble shaver; the ratoon management
#     device raised ratoon cane yield 10–15% (IISR document).
#   · ICAR-SBI Coimbatore "Ratoon management": off-barring after shaving;
#     gap filling within 30 days, preferably with sprouted clumps from the same
#     field, else polybag settlings. Gap thresholds in sources: >45 cm / >60 cm;
#     gaps over ~10% significantly reduce ratoon productivity.
#   · rroij review: shaving/off-barring finished within ~10 days of harvest.
#   · AICRP: multi-ratooning remained profitable up to four cycles with good
#     management; ganna-guide-up says 2 ratoons are normal — both are stated.
#   · Red rot: UP Sugarcane Department, Nov 2024, declared Co 0238, Co 11015
#     and CoPb 95 susceptible and appealed to farmers not to sow them (Amar
#     Ujala Bijnor 2 Nov 2024, Down To Earth, The Print, ChiniMandi).
# No chemical is named and no dose is printed (LEGAL_RULES §2); fertiliser is
# sent to the Soil Health Card, pests and disease to the ganna-rog page / KVK.
# No yield or income is promised (LEGAL_RULES §3).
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
      पेराई का मौसम चल रहा है। पर्ची आती है, गन्ना कटकर मिल जाता है — और खेत में बचते हैं
      <strong>ठूंठ</strong>। इन्हीं ठूंठों से अगले साल की फसल निकलती है, जिसे गाँव में <strong>पेड़ी</strong> या
      <strong>रैटून</strong> कहते हैं। न बीज का ख़र्च, न खेत की तैयारी, न बुवाई की मज़दूरी — इसलिए पेड़ी गन्ने की
      सबसे सस्ती फसल है।
    </p>
    <p>
      पर ज़्यादातर किसान पेड़ी को "अपने आप उगने वाली" फसल मानकर छोड़ देते हैं। नतीजा — खेत में जगह-जगह
      ख़ाली पट्टियाँ, पतले गन्ने और कम वज़न। शोध बताते हैं कि उपोष्ण भारत (उत्तर प्रदेश, बिहार, हरियाणा, पंजाब,
      उत्तराखंड) में पेड़ी की उपज मुख्य फसल से <strong>20% से लेकर 40% तक</strong> कम रह जाती है, और इसका बड़ा
      हिस्सा कटाई के बाद के पहले 30 दिनों की लापरवाही से आता है। इस लेख में वही काम हैं जो
      <strong>कटाई के दिन से लेकर पहले महीने तक</strong> करने हैं — और यह भी कि दिसंबर-जनवरी में कटे खेत की पेड़ी
      क्यों कमज़ोर फूटती है और उसके लिए क्या करें।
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

  <!-- WHAT IS IT -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🔍</span>
      <h2>पेड़ी (रैटून) क्या है और कैसे फूटती है?</h2>
    </div>
    <p>
      गन्ने के हर ठूंठ में ज़मीन के अंदर कई <strong>आँखें (कलियाँ)</strong> होती हैं। मुख्य फसल कटने के बाद यही
      कलियाँ फूटकर नए कल्ले बनाती हैं, और यही कल्ले अगले साल के गन्ने बनते हैं। जितनी ज़्यादा कलियाँ फूटेंगी और
      जितनी जल्दी फूटेंगी, पेड़ी उतनी ही घनी और बराबर होगी।
    </p>
    <ul>
      <li><strong>ज़मीन के नीचे की कलियाँ सबसे अच्छी:</strong> इनसे निकले कल्लों की जड़ें मज़बूत होती हैं और गन्ना गिरता कम है। ऊपर छूटे लंबे ठूंठ की कलियाँ कमज़ोर कल्ले देती हैं।</li>
      <li><strong>पेड़ी जल्दी पकती है:</strong> शोध के अनुसार पेड़ी मुख्य फसल से लगभग <strong>एक से डेढ़ महीना पहले</strong> पक जाती है। इसीलिए मिलें अक्सर पेड़ी की पर्ची पेराई के शुरू में देती हैं।</li>
      <li><strong>जड़ें पुरानी, मिट्टी सख़्त:</strong> पिछली फसल की जड़ें और साल भर में दबी मिट्टी पेड़ी के लिए सबसे बड़ी रुकावट है — इसीलिए गुड़ाई और पानी का समय इतना मायने रखता है।</li>
    </ul>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>पेड़ी कोई बची-खुची फसल नहीं है।</strong> उपोष्ण भारत में गन्ने के कुल रकबे का लगभग आधा हिस्सा हर साल
        पेड़ी का होता है। यानी आपकी आधी कमाई इसी फसल पर टिकी है — इसे मुख्य फसल जितना ही ध्यान चाहिए।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- WINTER HARVEST -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🥶</span>
      <h2>दिसंबर-जनवरी में कटे खेत की पेड़ी कमज़ोर क्यों फूटती है?</h2>
    </div>
    <p>
      यह सवाल उत्तर प्रदेश के लगभग हर गन्ना किसान का है। जवाब है — <strong>ठंड</strong>। ठूंठ की कलियाँ ठंडी मिट्टी में
      सोई रहती हैं। भारतीय गन्ना अनुसंधान संस्थान (IISR), लखनऊ से जुड़े एक प्रयोग में तापमान के साथ कलियों का फुटाव
      ऐसे बदला:
    </p>
    <table class="article-table">
      <thead>
        <tr><th>तापमान</th><th>ठूंठ की कलियों का फुटाव (लगभग)</th></tr>
      </thead>
      <tbody>
        <tr><td>25 °C</td><td class="healthy">80%</td></tr>
        <tr><td>15 °C</td><td>56%</td></tr>
        <tr><td>6 °C</td><td class="diseased">23%</td></tr>
      </tbody>
    </table>
    <p>
      खेत के प्रयोगों में भी यही दिखा: <strong>दिसंबर और जनवरी</strong> में कटे खेतों की पेड़ी में कलियाँ नवंबर या फ़रवरी में
      कटे खेतों से काफ़ी कम फूटीं, और <strong>मार्च (बसंत) में शुरू हुई पेड़ी</strong> ने जनवरी या मई में शुरू हुई पेड़ी से
      ज़्यादा मिल-योग्य गन्ने और ज़्यादा चीनी दी। किस्म का भी असर है — कुछ किस्में सर्दी में ज़्यादा सुस्त रहती हैं।
    </p>
    <ul>
      <li><strong>जो खेत पेड़ी के लिए रखना है, उसकी कटाई देर से:</strong> अगर आपके पास कई खेत हैं, तो जिस खेत को पेड़ी के लिए रखना है उसे फ़रवरी-मार्च में कटवाने की कोशिश करें, और जिसे जुताई करके नई बुवाई करनी है उसे दिसंबर-जनवरी में। पर्ची मिल के कैलेंडर से आती है, इसलिए यह हमेशा आपके हाथ में नहीं होता — <a href="/articles/ganna-satta-parchi-up">सट्टा और पर्ची कैलेंडर</a> देखकर योजना बनाएँ।</li>
      <li><strong>सर्दी में कटा खेत छोड़ें नहीं:</strong> ठूंठ बराबर काटें, पताई (सूखी पत्ती) कतारों के बीच बिछा दें और नमी बनाए रखें। पताई मिट्टी को ठंड से कुछ बचाती है। फ़रवरी में धूप तेज़ होते ही कलियाँ फूटने लगती हैं।</li>
      <li><strong>फ़रवरी के आख़िर में दोबारा देखें:</strong> तापमान बढ़ने के बाद भी जहाँ कल्ले न निकलें, वहीं खाली जगह भराई करें (नीचे तरीका है)।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- COMPARISON TABLE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📊</span>
      <h2>अच्छी पेड़ी बनाम लापरवाही वाली पेड़ी</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>बात</th><th>✅ सँभाली गई पेड़ी</th><th>❌ छोड़ दी गई पेड़ी</th></tr>
      </thead>
      <tbody>
        <tr><td>ठूंठ</td><td class="healthy">ज़मीन से सटाकर, बराबर कटे</td><td class="diseased">ऊँचे, फटे, अलग-अलग ऊँचाई के</td></tr>
        <tr><td>पताई (सूखी पत्ती)</td><td class="healthy">कतारों के बीच बिछाई, नमी बची</td><td class="diseased">खेत में जला दी, मिट्टी नंगी और सख़्त</td></tr>
        <tr><td>कल्ले</td><td class="healthy">ज़मीन के अंदर से, मज़बूत, एक साथ</td><td class="diseased">ऊपर से, पतले, आगे-पीछे</td></tr>
        <tr><td>खाली जगह</td><td class="healthy">पहले महीने में भर दी गई</td><td class="diseased">पूरे साल खाली पट्टियाँ</td></tr>
        <tr><td>खरपतवार</td><td class="healthy">पताई के नीचे दबे रहे</td><td class="diseased">कल्लों से पहले घास ने खेत घेरा</td></tr>
        <tr><td>पकना और पर्ची</td><td class="healthy">जल्दी पककर पेराई के शुरू में बिकी</td><td class="diseased">कमज़ोर गन्ना, कम वज़न</td></tr>
      </tbody>
    </table>
  </section>

  <hr class="section-divider" />

  <!-- ── AD SLOT 2 ── -->
  <div class="ad-slot responsive" aria-label="विज्ञापन">
    <div class="ad-slot-label">विज्ञापन</div>
    <div class="ad-slot-inner">
      <div class="km-ad-slot" data-slot="4489195916" data-format="auto"></div>
    </div>
  </div>

  <!-- STEPS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🛠️</span>
      <h2>कटाई के बाद के 6 काम — पहले 10 दिन में</h2>
    </div>
    <p>
      पेड़ी की नींव कटाई के दिन ही पड़ जाती है। नीचे के ज़्यादातर काम <strong>कटाई के लगभग 10 दिन के अंदर</strong> निपटा लेने
      चाहिए। इनमें से कोई भी काम पैसे वाला नहीं है — बस समय पर मेहनत वाला है।
    </p>
    <ol>
      <li><strong>ज़मीन से सटाकर कटाई:</strong> गन्ना ज़मीन की सतह के बिल्कुल पास से, तेज़ धार वाले औज़ार से काटें। कटाई के बाद जो ठूंठ ऊपर निकले रह गए हैं, उन्हें भी ज़मीन के बराबर छाँट दें (stubble shaving)। IISR लखनऊ के अनुसार इससे ज़मीन के नीचे की कलियाँ फूटती हैं, जो सबसे मज़बूत कल्ले देती हैं। ध्यान रखें — झुंड (थान) को उखाड़ें या हिलाएँ नहीं, ख़ासकर जहाँ बुवाई उथली थी।</li>
      <li><strong>पताई जलाएँ नहीं, बिछाएँ:</strong> सूखी पत्तियाँ एक कतार छोड़कर दूसरी कतार के बीच बिछा दें। IISR के प्रयोगों में ऐसा करने से नमी बची, खरपतवार कम उगे और मिट्टी का जैविक कार्बन बना रहा। सड़कर यही पताई खाद बनती है। जलाने से ठूंठ की ऊपरी कलियाँ भी झुलसती हैं — और फसल अवशेष जलाना कानूनन मना भी है। ज़्यादा जानकारी <a href="/articles/parali-prabandhan">पराली प्रबंधन</a> में है।</li>
      <li><strong>कतारों के बगल में गुड़ाई (off-barring):</strong> हल, कल्टीवेटर या देसी हल से कतार के दोनों ओर की सख़्त मिट्टी तोड़ें। इससे पुरानी जड़ें कटती हैं, नई जड़ें निकलती हैं और पानी-हवा अंदर जाती है।</li>
      <li><strong>पहली सिंचाई:</strong> ठूंठ छाँटने और गुड़ाई के बाद हल्की सिंचाई करें। सर्दी में कटे खेत में पानी हल्का रखें, ताकि मिट्टी ज़्यादा ठंडी न हो।</li>
      <li><strong>खाद मिट्टी जाँच के हिसाब से:</strong> पेड़ी की जड़ें पुरानी होती हैं और उसे शुरुआत में ही पोषण चाहिए। कितनी खाद डालनी है, यह अपने खेत के मृदा स्वास्थ्य कार्ड (Soil Health Card) की सिफ़ारिश से तय करें, या अपने KVK / कृषि विभाग से पूछें। कार्ड कैसे बनता है, यह <a href="/articles/mitti-jaanch-soil-health-card">मिट्टी जाँच वाले लेख</a> में है।</li>
      <li><strong>खेत की गिनती:</strong> कटाई के 3-4 हफ़्ते बाद खेत में घूमकर देखें कि कहाँ-कहाँ कल्ले नहीं निकले। यही खाली जगहें अगले काम — भराई — की सूची हैं।</li>
    </ol>
    <div class="tip-box tip">
      <span class="tip-icon">🚜</span>
      <div class="tip-content">
        बड़े खेत में ये काम मज़दूरों से धीरे होते हैं। IISR लखनऊ ने ट्रैक्टर से चलने वाला पताई काटने-बिछाने और ठूंठ छाँटने
        वाला यंत्र, और पेड़ी प्रबंधन यंत्र बनाया है — संस्थान के एक दस्तावेज़ में इस यंत्र से पेड़ी की उपज 10–15% बढ़ी दर्ज है।
        ऐसे यंत्र अपनी चीनी मिल के गन्ना विकास विभाग या किराये पर ले सकते हैं; इलाके में कौन सी मशीन किराये पर है,
        यह <a href="/rental">KrashiMitra किराया</a> पर देखें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- GAP FILLING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌱</span>
      <h2>खाली जगह कैसे भरें — 30 दिन का नियम</h2>
    </div>
    <p>
      पेड़ी में सबसे बड़ा नुकसान <strong>खाली जगहों</strong> से होता है। शोध के अनुसार अगर खेत की 10% से ज़्यादा लंबाई
      खाली रह जाए तो पेड़ी की उपज साफ़ गिरती है। दो थान के बीच <strong>लगभग 45–60 से.मी. से ज़्यादा</strong> खाली जगह
      हो तो उसे भरना चाहिए।
    </p>
    <ul>
      <li><strong>कब:</strong> ठूंठ छाँटने के <strong>30 दिन के अंदर</strong>। सर्दी में कटे खेत में फ़रवरी के आख़िर तक, जब बाकी खेत के कल्ले निकल आएँ। देर से लगाया पौधा पूरे साल बाकी फसल से पीछे रहता है।</li>
      <li><strong>किससे — पहला विकल्प:</strong> उसी खेत के घने थानों से फूटे हुए ठूंठ के टुकड़े निकालकर खाली जगह में लगाएँ। एक ही किस्म रहती है और पौधा जल्दी जमता है।</li>
      <li><strong>दूसरा विकल्प:</strong> पॉलीथीन की थैलियों में पहले से तैयार किए गन्ने के पौधे (settlings)। इन्हें कटाई से 4-6 हफ़्ते पहले तैयार कर लें, ताकि भराई के समय तैयार मिलें।</li>
      <li><strong>लगाने के बाद:</strong> तुरंत हल्की सिंचाई करें। भराई वाले पौधे को पहले दो हफ़्ते नमी चाहिए।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        <strong>अगर खेत का एक-तिहाई से ज़्यादा हिस्सा खाली है</strong>, तो भराई की मेहनत अक्सर पूरी नहीं होती। ऐसे खेत में पेड़ी
        रखने के बजाय जुताई करके नई बुवाई के बारे में अपने गन्ना पर्यवेक्षक या KVK से सलाह लें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- WHEN NOT TO RATOON -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🛑</span>
      <h2>किस खेत की पेड़ी न रखें?</h2>
    </div>
    <p>
      पेड़ी पिछली फसल की हर बीमारी अपने साथ ले जाती है, क्योंकि बीज बदला ही नहीं गया। इसलिए इन हालात में पेड़ी रखना
      नुकसान का सौदा है:
    </p>
    <ul>
      <li><strong>लाल सड़न (red rot) वाला खेत:</strong> जिस खेत में गन्ने के अंदर लाल रंग और सफ़ेद धारियाँ, खट्टी-सिरके जैसी गंध और सूखते पौधे दिखे हों, उसकी पेड़ी न रखें। उत्तर प्रदेश के गन्ना विभाग ने नवंबर 2024 में <strong>Co 0238, Co 11015 और CoPb 95</strong> को लाल सड़न के प्रति संवेदनशील बताया और किसानों से इन्हें न बोने की अपील की। पहचान <a href="/articles/ganna-rog">गन्ने के रोग</a> वाले लेख में है।</li>
      <li><strong>कंडुआ (smut) के "चाबुक" वाला खेत:</strong> जिन थानों से काला, चाबुक जैसा ढाँचा निकले, उन्हें पेड़ी में भी निकलता रहेगा। ऐसे थान थैली में बंद करके उखाड़ें और खेत से दूर नष्ट करें।</li>
      <li><strong>घासी प्ररोह (grassy shoot) वाले थान:</strong> घास जैसे पतले, पीले-सफ़ेद कल्लों वाले थान उखाड़ दें — ये पेड़ी में और बढ़ते हैं।</li>
      <li><strong>पहले से दो-तीन पेड़ी ले चुके खेत:</strong> आम तौर पर 1-2 पेड़ी तक उपज ठीक रहती है। अच्छे प्रबंधन में कुछ प्रयोगों में चार पेड़ी तक फ़ायदा दर्ज है, पर अगर हर साल खाली जगह बढ़ रही है और गन्ना पतला हो रहा है, तो खेत बदलने का समय है।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        रोग और कीट की दवा, उसकी मात्रा और समय के लिए अपने <strong>KVK, कृषि विभाग या चीनी मिल के गन्ना विकास अधिकारी</strong>
        से पूछें — मात्रा और छिड़काव का तरीका दवा के पैक पर छपे लेबल से ही लें। किस्मों की संस्तुति भी राज्य और ज़िले के
        हिसाब से हर साल बदलती है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- LATER CARE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌿</span>
      <h2>पहले महीने के बाद — गर्मी तक की देखभाल</h2>
    </div>
    <ul>
      <li><strong>सिंचाई:</strong> मार्च से जून तक पेड़ी को नियमित पानी चाहिए, क्योंकि कल्ले इसी समय बनते हैं। पताई बिछी हो तो पानी कम बार देना पड़ता है।</li>
      <li><strong>निराई-गुड़ाई:</strong> जहाँ पताई नहीं बिछी, वहाँ कल्ले निकलने तक खरपतवार साफ़ रखें।</li>
      <li><strong>कीटों पर नज़र:</strong> गर्मी में पेड़ी में काला चिकटा (black bug) और दीमक ज़्यादा दिखते हैं, और चोटी बेधक भी आता है। हफ़्ते में एक बार खेत घूमें। चोटी बेधक की पहचान <a href="/articles/ganna-choti-bedhak">इस लेख</a> में है।</li>
      <li><strong>मिट्टी चढ़ाना और बँधाई:</strong> मई-जून में थानों पर मिट्टी चढ़ाएँ और बरसात से पहले गन्ने बाँध दें, ताकि आँधी-पानी में गिरें नहीं।</li>
      <li><strong>जल्दी कटाई की तैयारी:</strong> पेड़ी जल्दी पकती है। अपनी समिति में पेड़ी का रकबा सही दर्ज कराएँ ताकि पर्ची पेराई के शुरू में मिले।</li>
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
      <li><strong>पताई में आग लगाना</strong> — ठूंठ की कलियाँ झुलसती हैं, मिट्टी का जैविक कार्बन जलता है, और यह कानूनन मना है।</li>
      <li><strong>ऊँचे ठूंठ छोड़ देना</strong> — ऊपर की कलियों से कमज़ोर कल्ले निकलते हैं जो जल्दी गिरते हैं।</li>
      <li><strong>"पेड़ी अपने आप उग आएगी" सोचकर एक महीना खेत न देखना</strong> — खाली जगह भराई का समय निकल जाता है।</li>
      <li><strong>लाल सड़न वाले खेत की पेड़ी रखना</strong> — रोग अगले साल और ज़्यादा फैलता है, और पास के खेतों तक जाता है।</li>
      <li><strong>सर्दी में कटे खेत में भारी पानी</strong> — ठंडी, गीली मिट्टी में कलियाँ और सुस्त हो जाती हैं।</li>
      <li><strong>बिना मिट्टी जाँच के अंदाज़े से खाद</strong> — पैसा भी जाता है और ज़रूरत वाला तत्व फिर भी कम रह जाता है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>पेड़ी का कैलेंडर — कटाई के दिन से</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>कटाई से 4-6 हफ़्ते पहले</td><td>भराई के लिए पॉलीथीन थैलियों में पौधे तैयार करें</td></tr>
        <tr><td>कटाई का दिन</td><td>ज़मीन से सटाकर कटाई; रोगी थान अलग पहचानें</td></tr>
        <tr><td>कटाई के 1–10 दिन</td><td>ठूंठ छाँटना, पताई कतारों के बीच बिछाना, कतार के बगल गुड़ाई, हल्की सिंचाई; खाद <em>(मात्रा: मृदा स्वास्थ्य कार्ड / पैक का लेबल / KVK के अनुसार)</em></td></tr>
        <tr><td>कटाई के 3-4 हफ़्ते</td><td>खेत की गिनती; 30 दिन के अंदर खाली जगह भराई</td></tr>
        <tr><td>दिसंबर-जनवरी में कटे खेत</td><td>पताई और नमी बनाए रखें; फ़रवरी के आख़िर में फुटाव देखकर भराई</td></tr>
        <tr><td>मार्च – जून</td><td>नियमित सिंचाई, निराई, कीटों की निगरानी</td></tr>
        <tr><td>मई – जून</td><td>मिट्टी चढ़ाना, बरसात से पहले बँधाई</td></tr>
        <tr><td>अगला पेराई सत्र (शुरुआत)</td><td>पेड़ी पहले पकती है — जल्दी पर्ची के लिए समिति से संपर्क</td></tr>
      </tbody>
    </table>
    <p>
      पेड़ी कटने के बाद नई बुवाई करनी हो तो <a href="/articles/sharadkalin-ganna-buvai">शरदकालीन गन्ना बुवाई</a> का तरीका देखें,
      और गन्ने से जुड़ा सब कुछ एक जगह <a href="/ganna">गन्ना पेज</a> पर।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- CONCLUSION -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">✅</span>
      <h2>निष्कर्ष</h2>
    </div>
    <p>
      पेड़ी की उपज का फ़ैसला कटाई के बाद के पहले महीने में होता है। याद रखने की तीन बातें:
      <strong>पहली</strong> — ठूंठ <strong>ज़मीन से सटाकर</strong> काटें और पताई <strong>जलाएँ नहीं, बिछाएँ</strong>।
      <strong>दूसरी</strong> — खाली जगह <strong>30 दिन के अंदर</strong> भरें। <strong>तीसरी</strong> — दिसंबर-जनवरी में कटे खेत
      की कलियाँ ठंड में सोई रहती हैं, इसलिए धैर्य रखें, नमी बचाएँ और फ़रवरी के आख़िर में दोबारा देखें। और जिस खेत में
      लाल सड़न दिखी हो, उसकी पेड़ी न रखें।
    </p>
    <p><strong>बीज का पैसा पेड़ी बचाती है — उस बचत को पहले महीने की मेहनत में लगाइए।</strong></p>
  </section>
"""

FAQS = [
    ("गन्ने की पेड़ी कितने साल रख सकते हैं?",
     "आम तौर पर <strong>1 से 2 पेड़ी</strong> तक उपज ठीक रहती है। अच्छे प्रबंधन (ठूंठ छाँटना, खाली जगह भराई, पताई बिछाना) के साथ कुछ प्रयोगों में चार पेड़ी तक फ़ायदा दर्ज है, पर अगर हर साल खाली जगह बढ़ रही हो, गन्ना पतला हो रहा हो या रोग दिखे, तो जुताई करके नई बुवाई करें।"),
    ("सर्दी में कटे गन्ने की पेड़ी क्यों नहीं फूटती?",
     "ठंड में ठूंठ की कलियाँ सोई रहती हैं — एक प्रयोग में <strong>25 °C पर लगभग 80%, 15 °C पर 56% और 6 °C पर सिर्फ़ 23%</strong> कलियाँ फूटीं। दिसंबर-जनवरी में कटे खेत में पताई बिछाकर नमी बनाए रखें; फ़रवरी में तापमान बढ़ने पर कलियाँ फूटती हैं, फिर खाली जगह भरें।"),
    ("पेड़ी में खाली जगह कब भरें?",
     "ठूंठ छाँटने के <strong>30 दिन के अंदर</strong> खाली जगह भर दें; सर्दी में कटे खेत में फ़रवरी के आख़िर तक। दो थान के बीच लगभग 45–60 से.मी. से ज़्यादा जगह हो तो भरें — उसी खेत के फूटे ठूंठ के टुकड़ों से, या पॉलीथीन थैली में पहले से तैयार पौधों से।"),
    ("क्या गन्ने की पताई जलानी चाहिए?",
     "<strong>नहीं</strong> — पताई जलाने से ठूंठ की कलियाँ झुलसती हैं और फसल अवशेष जलाना कानूनन मना भी है। इसे एक कतार छोड़कर कतारों के बीच बिछाएँ; IISR लखनऊ के प्रयोगों में इससे नमी बची, खरपतवार कम हुए और मिट्टी का जैविक कार्बन बना रहा।"),
    ("पेड़ी के लिए गन्ना कितना नीचे से काटें?",
     "गन्ना <strong>ज़मीन की सतह के बिल्कुल पास</strong> से काटें और ऊपर छूटे ठूंठ भी ज़मीन के बराबर छाँट दें। इससे ज़मीन के नीचे की कलियाँ फूटती हैं, जिनसे मज़बूत कल्ले निकलते हैं और गन्ना कम गिरता है। थान को उखाड़ें या हिलाएँ नहीं।"),
    ("पेड़ी गन्ना मुख्य फसल से पहले क्यों पकता है?",
     "पेड़ी के कल्ले कटाई के बाद जल्दी निकल आते हैं, इसलिए पेड़ी मुख्य फसल से लगभग <strong>एक से डेढ़ महीना पहले</strong> पक जाती है। इसी कारण मिलें पेड़ी की पर्ची अक्सर पेराई सत्र के शुरू में देती हैं — समिति में पेड़ी का रकबा सही दर्ज कराएँ।"),
    ("किस गन्ने की पेड़ी नहीं रखनी चाहिए?",
     "जिस खेत में <strong>लाल सड़न</strong> (गन्ने के अंदर लाल रंग, खट्टी गंध) दिखी हो, उसकी पेड़ी न रखें। उत्तर प्रदेश गन्ना विभाग ने नवंबर 2024 में Co 0238, Co 11015 और CoPb 95 को लाल सड़न के प्रति संवेदनशील बताया था। कंडुआ के काले चाबुक और घासी प्ररोह वाले थान भी उखाड़ दें।"),
    ("पेड़ी गन्ने में खाद कितनी डालें?",
     "पेड़ी में खाद की मात्रा अपने खेत के <strong>मृदा स्वास्थ्य कार्ड (Soil Health Card)</strong> की सिफ़ारिश से तय करें, या अपने KVK / कृषि विभाग से पूछें। पेड़ी की जड़ें पुरानी होती हैं, इसलिए खाद कटाई के बाद के पहले 10 दिनों में, गुड़ाई और सिंचाई के साथ देना सबसे ज़रूरी है।"),
]

ARTICLE = {
    "slug": "ganna-pedi-prabandhan",
    "date": "2026-12-01",
    "date_label": "दिसंबर 2026",
    "read_time": 10,
    "word_count": 2300,
    "lang": "hi",

    "section": "गन्ना",
    "cat_label": "गन्ना",
    "cat_query": "ganna",
    "breadcrumb_leaf": "गन्ना पेड़ी प्रबंधन",

    "title": "गन्ने की पेड़ी (रैटून) प्रबंधन — कटाई के बाद के 6 काम (2026-27)",
    "description": "पेड़ी के लिए ठूंठ ज़मीन से सटाकर काटें, पताई न जलाएँ, खाली जगह 30 दिन में भरें। सर्दी में कलियाँ कम फूटती हैं — 6 °C पर सिर्फ़ 23%। पूरा तरीका।",
    "keywords": "गन्ना पेड़ी प्रबंधन, गन्ने की पेड़ी, पेड़ी गन्ना, ganna pedi, ganne ki pedi kaise badhaye, pedi ganna prabandhan, sugarcane ratoon management, ratoon ganna, ठूंठ छंटाई, खाली स्थान भराई, गैप फिलिंग गन्ना, पताई बिछाना, गन्ना रैटून, पेड़ी गन्ना कब काटें",

    "og_title": "गन्ने की पेड़ी — कटाई के बाद के 6 काम और सर्दी की कटाई का हल | KrashiMitra.in",
    "og_desc": "बीज का ख़र्च बचाने वाली पेड़ी अक्सर 20–40% कम उपज देती है। पहले 30 दिन के काम जो इसे बदलते हैं।",

    "hero_image": ("images/articles/ganna-pedi-prabandhan.webp",
                   "कटाई के बाद खेत में गन्ने के ठूंठ और पीछे खड़ी गन्ने की फसल",
                   "कर्नाटक के मंड्या ज़िले में गन्ने की कटाई — ताज़ा कटे ठूंठ, कुछ जले हुए ठूंठ और पीछे खड़ी फसल। पेड़ी के लिए पताई जलाने की सलाह हम नहीं देते।"),

    "headline": "गन्ने की पेड़ी (रैटून) प्रबंधन — ठूंठ छाँटना, पताई बिछाना, खाली जगह भराई और सर्दी की कटाई",
    "headline_en": "Sugarcane Ratoon Management — Stubble Shaving, Trash Mulching, Gap Filling and Winter-Harvested Ratoons",
    "schema_desc": "गन्ने की पेड़ी (रैटून) की पूरी देखभाल: कटाई के 10 दिन के अंदर ठूंठ छाँटना, पताई बिछाना, गुड़ाई और सिंचाई; 30 दिन में खाली जगह भराई; दिसंबर-जनवरी की कटाई में कलियों का कम फुटाव और उसका हल; लाल सड़न वाले खेत की पेड़ी न रखना; गर्मी तक की देखभाल और कैलेंडर।",
    "schema_keywords": ["गन्ना पेड़ी", "sugarcane ratoon", "पेड़ी प्रबंधन", "गैप फिलिंग", "ठूंठ छंटाई"],

    "h1": "गन्ने की पेड़ी (रैटून) प्रबंधन",
    "h1_en": "Sugarcane Ratoon Management — What to Do After Harvest",
    "share_title": "गन्ने की पेड़ी — कटाई के बाद के 6 काम, 30 दिन में खाली जगह भराई",
    "hero_excerpt": "पेड़ी गन्ने की सबसे सस्ती फसल है, पर लापरवाही में 20–40% कम उपज देती है। कटाई के दिन से पहले महीने तक के काम — और दिसंबर-जनवरी में कटे खेत का हल।",
    "lede_h2": "गन्ने की पेड़ी — एक नज़र में",

    "badges": [("badge-season", "🗓️ कटाई के बाद 10–30 दिन"),
               ("badge-location", "📍 उत्तर प्रदेश व उपोष्ण भारत"),
               ("badge-disease", "⚠️ लाल सड़न वाले खेत की पेड़ी नहीं")],

    "quick_facts": [("", "✂️", "10 दिन", "ठूंठ छाँटना, गुड़ाई, सिंचाई"),
                    ("warn", "🌱", "30 दिन", "खाली जगह भराई की सीमा"),
                    ("danger", "🥶", "23%", "6 °C पर कलियों का फुटाव")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("sugarcane", "गन्ने का भाव"), ("sugar", "चीनी का भाव")],

    "card": {
        "emoji": "🎋",
        "bg": "#f0fdf4",
        "accent": "#15803d",
        "tag": "गन्ना · पेड़ी",
        "tag_bg": "#dcfce7",
        "tag_color": "#166534",
        "title": "गन्ने की पेड़ी — कटाई के बाद के 6 काम और 30 दिन में भराई",
        "cats": "ganna",
        "keywords": "गन्ना पेड़ी pedi ratoon रैटून ठूंठ पताई गैप फिलिंग खाली जगह भराई सर्दी कटाई लाल सड़न Co 0238",
    },

    "related": [
        (f"{SITE}/articles/sharadkalin-ganna-buvai", "#15803d", "🎋", "गन्ना · बुवाई",
         "शरदकालीन गन्ना बुवाई — समय, बीज दर और सहफसल"),
        (f"{SITE}/articles/ganna-rog", "#b91c1c", "🦠", "गन्ना · रोग",
         "गन्ने के रोग — लाल सड़न की पहचान और बचाव"),
        (f"{SITE}/articles/ganna-satta-parchi-up", "#15803d", "📋", "गन्ना · सट्टा",
         "गन्ना सट्टा और पर्ची कैलेंडर — UP में कैसे देखें"),
        (f"{SITE}/articles/ganna-choti-bedhak", "#ca8a04", "🐛", "गन्ना · कीट",
         "गन्ने में चोटी बेधक — पहचान और रोकथाम"),
        (f"{SITE}/articles/parali-prabandhan", "#0f766e", "🔥", "फसल अवशेष",
         "पराली प्रबंधन — जलाएँ नहीं, खेत में मिलाएँ"),
        (f"{SITE}/bhav/sugarcane", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "गन्ने का आज का भाव — राज्यवार LIVE रेट"),
    ],
}
