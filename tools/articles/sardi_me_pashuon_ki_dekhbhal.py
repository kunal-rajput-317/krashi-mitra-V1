# -*- coding: utf-8 -*-
# ============================================================
# सर्दी में पशुओं की देखभाल — गाय, भैंस और बछड़े को ठंड से कैसे बचाएँ
#
# Why this topic (17 Nov 2026): the cold-wave season (December–January) is
# 3–6 weeks out, the window in which a seasonal page has to be indexed. The site
# has a pashupalan cluster (bhains palan, dairy, mastitis, FMD, galghotu,
# lumpy, berseem) and /pashupalan, but ZERO winter-care content (grep for
# "सर्दी में पशु / ठंड से पशु" across frontend/articles finds nothing). The
# page links into that cluster and to the feed-price pages.
#
# Sources:
#   · DAHD / NDMA cold-wave Do's and Don'ts (Animal Husbandry section, as
#     reprinted in the Punjab Revenue Dept cold-wave advisory 2023-24):
#     energy requirement goes up → more feed; cover the shed on all sides at
#     night; keep animals inside; good forage; fat supplements / concentrate;
#     sheds that take maximum winter sun; dry straw bedding. Don'ts: animals
#     tied or roaming in the open during a cold wave, pashu melas, cold feed
#     and cold water, dampness and smoke in the shelter. Plus: no coal burning
#     in closed spaces (carbon monoxide).
#   · ICAR-NDRI winter advisory (Dairy News 7x7, Jan 2026): cold stress raises
#     energy needs and hurts milk + reproduction; extra energy-rich concentrate;
#     dry bedding (rice straw, rubber mats) changed daily; draft-free but
#     ventilated sheds (sealed sheds build ammonia/CO2 → respiratory stress);
#     bathe newborn calves only in the warm part of the day; drinking water at
#     20–25 °C; legume straw (chana, arhar, masoor) for goats.
#   · Kumar & Dutt (ICAR-NDRI), Vishen (GBPUAT), Soni (ICAR-IVRI), Krishi
#     Jagran: calves are highly susceptible to hypothermia; curtains on open
#     sides, dry bedding, daily sun, clean lukewarm water; calf scours and calf
#     pneumonia are the winter killers.
#   · District animal husbandry advisories reported by Prabhat Khabar
#     (Katihar, Godda), Amar Ujala (Shravasti, Bhiwani), Patrika (Rajasthan):
#     dry straw bedding, no water kept overnight, sarson khali + green fodder,
#     gur, timely deworming + vaccination, no treatment by quacks.
# No medicine is named and no dose or feed quantity is printed (LEGAL_RULES
# §2): amounts go to the registered vet / पशुधन प्रसार अधिकारी. No diagnosis:
# every sign table ends in "call the vet / 1962".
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
      दिसंबर-जनवरी की किसी ठंडी सुबह आप बाड़े में जाते हैं और देखते हैं कि भैंस ने आधा चारा छोड़ दिया है, बाल्टी में दूध
      रोज़ से कम है, और नया बछड़ा कोने में सिकुड़कर काँप रहा है। <strong>सर्दी में पशुओं की देखभाल</strong> का असली
      मतलब यही है — ठंड पशु को सीधे बीमार भले न करे, पर उसकी ताक़त, दूध और बछड़े की जान, तीनों पर चोट करती है।
    </p>
    <p>
      सबसे महँगी गलती अक्सर नेकनीयती से होती है: पशु को ठंड से बचाने के लिए बाड़े को चारों तरफ़ से पूरी तरह बंद कर देना
      और अंदर अंगीठी या अलाव जला देना। धुआँ, नमी और गोबर-मूत्र की गैस अंदर ही घुटती है और बछड़ों को निमोनिया पकड़ता
      है। इस लेख में राष्ट्रीय डेयरी अनुसंधान संस्थान (ICAR-NDRI), करनाल और पशुपालन विभागों की सलाह के आधार पर
      बताया गया है कि बाड़ा, बिछावन, चारा, पानी और बछड़े — हर चीज़ में सर्दी में क्या बदलना है।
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

  <!-- HOW COLD HITS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🔍</span>
      <h2>ठंड पशु पर असर कैसे करती है?</h2>
    </div>
    <p>
      पशु अपना शरीर गर्म रखने के लिए खाने से मिली ऊर्जा जलाता है। जितनी ज़्यादा ठंड, उतनी ज़्यादा ऊर्जा शरीर गर्म रखने में
      ख़र्च होती है — और उतनी कम <strong>दूध बनाने</strong> के लिए बचती है। पशुपालन एवं डेयरी विभाग (DAHD) की
      शीत लहर सलाह भी यही कहती है कि ठंड में पशु की ऊर्जा की ज़रूरत बढ़ जाती है, इसलिए उसे ज़्यादा आहार चाहिए।
      NDRI के अनुसार ठंड का तनाव गाय-भैंस के दूध के साथ-साथ <strong>गर्भधारण</strong> पर भी असर डालता है।
    </p>
    <ul>
      <li><strong>बछड़े सबसे ज़्यादा ख़तरे में:</strong> नवजात बछड़े का शरीर अपनी गर्मी ठीक से संभाल नहीं पाता और उसकी रोग-प्रतिरोधक शक्ति भी कमज़ोर होती है। सर्दी में बछड़ों की मौत का बड़ा कारण दस्त और निमोनिया हैं।</li>
      <li><strong>भैंस को ठंड जल्दी लगती है:</strong> भैंस के शरीर पर बाल बहुत कम होते हैं, इसलिए खुले में ठंडी हवा उसे गाय से जल्दी परेशान करती है।</li>
      <li><strong>गाभिन और अभी-अभी ब्याई पशु:</strong> इन पर पहले से ही शरीर का बोझ होता है, ठंड उसे और बढ़ा देती है।</li>
      <li><strong>बीमार, बूढ़े और कमज़ोर पशु:</strong> इनके पास शरीर में जमा ताक़त कम होती है।</li>
    </ul>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>सर्दी में दूध घटने का मतलब हमेशा बीमारी नहीं है।</strong> कई बार पशु बस ठंड से लड़ने में ऊर्जा ख़र्च कर
        रहा होता है और पानी कम पी रहा होता है। ठंडी हवा रोकने, सूखे बिछावन और गुनगुने पानी से ही आधी समस्या सुलझ जाती है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- SIGNS TABLE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🩺</span>
      <h2>कैसे पहचानें कि पशु को ठंड लग रही है?</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>पहचान बिंदु</th><th>✅ ठीक पशु</th><th>❌ ठंड से परेशान पशु</th></tr>
      </thead>
      <tbody>
        <tr><td>शरीर</td><td class="healthy">आराम से खड़ा या बैठा</td><td class="diseased">काँपना, बाल खड़े होना, सिकुड़कर बैठना</td></tr>
        <tr><td>चारा</td><td class="healthy">रोज़ जितना खाता है</td><td class="diseased">चारा छोड़ना, जुगाली कम</td></tr>
        <tr><td>दूध</td><td class="healthy">रोज़ जैसा</td><td class="diseased">अचानक कम होना</td></tr>
        <tr><td>कान और थन</td><td class="healthy">छूने पर सामान्य गर्म</td><td class="diseased">बहुत ठंडे</td></tr>
        <tr><td>नाक और साँस</td><td class="healthy">साफ़ नाक, सामान्य साँस</td><td class="diseased">नाक बहना, खाँसी, तेज़ या मुश्किल से साँस</td></tr>
        <tr><td>बछड़ा</td><td class="healthy">उछलता, ठीक से दूध पीता</td><td class="diseased">सुस्त, दूध न पीना, पतला गोबर (दस्त)</td></tr>
      </tbody>
    </table>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        खाँसी, तेज़ साँस, बुखार, दस्त या पशु के उठ न पाने पर <strong>घरेलू नुस्ख़ों में समय न गँवाएँ</strong>। तुरंत नज़दीकी
        पशु चिकित्सालय को दिखाएँ, या जहाँ यह सेवा है वहाँ <strong>पशुधन हेल्पलाइन 1962</strong> पर कॉल करें।
        पशु की दवा और उसकी मात्रा पंजीकृत पशु चिकित्सक ही बताएँ — झोलाछाप से इलाज न कराएँ।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- SHELTER -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🏠</span>
      <h2>बाड़ा कैसा हो — ढका हुआ, पर घुटा हुआ नहीं</h2>
    </div>
    <p>
      NDRI की सलाह का सार एक लाइन में है: बाड़ा <strong>ठंडी हवा से बचा हुआ हो, पर हवादार</strong> हो। पूरी तरह बंद बाड़े
      में गोबर-मूत्र से बनने वाली अमोनिया गैस और साँस की गैस जमा होती है, जिससे पशु की साँस की नली पर असर पड़ता है।
    </p>
    <ul>
      <li><strong>रात में पर्दे गिराएँ:</strong> खुली दीवारों पर बोरी, टाट या तिरपाल के पर्दे लगाएँ और रात में गिरा दें — ख़ासकर उस तरफ़ जिधर से ठंडी हवा आती है (उत्तर भारत में अक्सर उत्तर-पश्चिम)।</li>
      <li><strong>दिन में पर्दे उठाएँ:</strong> धूप निकलते ही पर्दे ऊपर करें। धूप मुफ़्त की गर्मी है और बाड़े की नमी भी सुखाती है।</li>
      <li><strong>ऊपर से हवा निकलने दें:</strong> छत के पास थोड़ी जगह खुली रखें ताकि गैस और नमी बाहर निकलती रहे, पर हवा सीधे पशु के शरीर पर न लगे।</li>
      <li><strong>रात में खुले में न बाँधें:</strong> शीत लहर के दिनों में पशु को खुले आसमान के नीचे बँधा न छोड़ें। दिन में धूप में बाँध सकते हैं।</li>
      <li><strong>फर्श सूखा रखें:</strong> गोबर और गीला बिछावन रोज़ हटाएँ। फर्श में हल्का ढलान हो ताकि मूत्र बहकर निकल जाए। गीला, ठंडा फर्श थन की बीमारी (थनैला) को भी न्योता देता है।</li>
      <li><strong>भीड़ न करें:</strong> बहुत सारे पशु एक छोटी जगह में ठूँसने से नमी और गैस बढ़ती है और बीमारी एक से दूसरे में जल्दी फैलती है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- BEDDING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌾</span>
      <h2>बिछावन — ठंडी ज़मीन और पशु के बीच की दीवार</h2>
    </div>
    <p>
      पशु दिन का बड़ा हिस्सा बैठकर जुगाली करते हुए बिताता है। ठंडी, नम ज़मीन उसके शरीर की गर्मी सीधे खींच लेती है।
      इसलिए सर्दी में <strong>सूखा बिछावन</strong> सबसे सस्ता और सबसे असरदार इलाज है।
    </p>
    <ul>
      <li><strong>धान का पुआल:</strong> सबसे आसानी से मिलने वाला बिछावन। पशुपालन विभाग और NDRI दोनों सूखे पुआल की सलाह देते हैं। पुआल जलाने के बजाय यही उसका सबसे अच्छा इस्तेमाल है।</li>
      <li><strong>भूसा, सूखी पत्तियाँ, लकड़ी का बुरादा:</strong> जो भी सूखा और साफ़ हो, चलेगा।</li>
      <li><strong>रबर मैट:</strong> पक्के फर्श पर रबर की चटाई ठंड रोकती है और फिसलने से भी बचाती है। इसके ऊपर भी थोड़ा सूखा बिछावन डालें।</li>
      <li><strong>रोज़ बदलें:</strong> जहाँ बिछावन गीला हो गया है, उसे रोज़ हटाकर नया डालें। गीला बिछावन बिना बिछावन से भी बुरा है।</li>
      <li><strong>बछड़ों के लिए मोटा बिछावन:</strong> NDRI के एक अध्ययन में बछड़ों के लिए धान की भूसी में थोड़ा चूना मिलाकर लगभग 2 इंच मोटा बिछावन रखा गया और समय-समय पर बदला गया।</li>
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

  <!-- FEED -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🥣</span>
      <h2>सर्दी में पशु को क्या खिलाएँ?</h2>
    </div>
    <p>
      ठंड में पशु की ऊर्जा की ज़रूरत बढ़ती है, इसलिए आहार में थोड़ा बदलाव ज़रूरी है। पर याद रखें — अचानक बड़ा बदलाव
      पेट ख़राब करता है। जो भी बदलें, धीरे-धीरे कुछ दिनों में बदलें।
    </p>
    <ul>
      <li><strong>दाना थोड़ा बढ़ाएँ:</strong> NDRI और DAHD दोनों ठंड में ऊर्जा वाला दाना (concentrate) बढ़ाने की सलाह देते हैं। कितना बढ़ाना है, यह पशु के वज़न और दूध पर निर्भर है — अपने पशु चिकित्सक या पशुधन प्रसार अधिकारी से पूछें।</li>
      <li><strong>खली और गुड़:</strong> कई ज़िलों के पशुपालन विभाग सर्दी में सरसों की खली और हफ़्ते में कुछ बार गुड़ देने की सलाह देते हैं। इन्हें दाने के साथ थोड़ी मात्रा में दें।</li>
      <li><strong>रात को सूखा चारा ज़्यादा:</strong> भूसा और सूखा चारा पेट में धीरे-धीरे पचता है और पचते समय शरीर में गर्मी बनती है। शाम का भोजन भरपूर रखें।</li>
      <li><strong>खनिज मिश्रण और नमक रोज़:</strong> सर्दी में भी खनिज मिश्रण बंद न करें — यह दूध और गर्मी में आने, दोनों के लिए ज़रूरी है। पूरी जानकारी <a href="/articles/bhains-palan-up">भैंस का दूध कैसे बढ़ाएँ</a> में है।</li>
      <li><strong>बरसीम को भूसे के साथ:</strong> सर्दी में बरसीम भरपूर मिलता है, पर रसीला हरा चारा अकेले और पेट भर खिलाने से पेट फूलने (अफरा) का ख़तरा रहता है। इसे सूखे भूसे में मिलाकर दें। पेट फूले तो तुरंत पशु चिकित्सक को बुलाएँ। हरे चारे की पूरी जानकारी <a href="/articles/hara-chara-napier-berseem">नेपियर और बरसीम</a> वाले लेख में है।</li>
      <li><strong>ओस या पाले से भीगा चारा सीधे न दें:</strong> सुबह का ठंडा, गीला चारा थोड़ी धूप लगने के बाद दें। DAHD की सलाह है कि ठंड में पशु को ठंडा आहार और ठंडा पानी न दें।</li>
    </ul>
    <div class="tip-box tip">
      <span class="tip-icon">🌱</span>
      <div class="tip-content">
        बिनौला, खली, मक्का और गुड़ का मंडी भाव रोज़ बदलता है। सर्दी से पहले दाना-खली का इंतज़ाम करते समय
        <a href="/bhav/cotton-seed">बिनौले का भाव</a>, <a href="/bhav/maize">मक्का का भाव</a> और
        <a href="/bhav/gur-jaggery">गुड़ का भाव</a> देख लें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- WATER -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">💧</span>
      <h2>पानी — ठंड में पशु पानी कम पीता है, और दूध भी घटता है</h2>
    </div>
    <p>
      दूध का लगभग 87% हिस्सा पानी ही है। ठंडा पानी पशु कम पीता है, और पानी कम तो दूध कम। NDRI की सलाह है कि सर्दी में
      पीने का पानी लगभग <strong>20–25 डिग्री सेल्सियस</strong> का हो — यानी हल्का गुनगुना, जिसमें हाथ डालने पर ठंडा न लगे।
    </p>
    <ul>
      <li><strong>रात का रखा ठंडा पानी न पिलाएँ:</strong> हौदी या बाल्टी में रात भर रखा पानी सुबह बर्फ़ जैसा ठंडा होता है। ताज़ा, हैंडपंप/बोरिंग का पानी आम तौर पर कम ठंडा होता है।</li>
      <li><strong>दिन में 3–4 बार पानी दिखाएँ:</strong> एक बार में पूरा पानी न पिए तो बार-बार दें, ख़ासकर दोपहर की धूप में।</li>
      <li><strong>बहुत गर्म पानी नहीं:</strong> उबला हुआ या बहुत गर्म पानी न दें। गुनगुना ही काफ़ी है।</li>
      <li><strong>हौदी साफ़ रखें:</strong> उसमें काई और गंदगी जमने न दें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALVES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🐮</span>
      <h2>बछड़े-बछिया की ख़ास देखभाल</h2>
    </div>
    <p>
      सर्दी में सबसे बड़ा नुकसान बछड़ों की मौत से होता है। NDRI के वैज्ञानिकों के अनुसार बछड़े ठंड में शरीर का तापमान
      गिरने (हाइपोथर्मिया) के प्रति बहुत संवेदनशील होते हैं। पर कुछ सीधे उपायों से यह नुकसान काफ़ी हद तक रुकता है।
    </p>
    <ul>
      <li><strong>खीस जल्दी पिलाएँ:</strong> जन्म के बाद जितनी जल्दी हो सके बछड़े को माँ की खीस (पहला दूध) पिलाएँ। यही उसकी पहली रोग-प्रतिरोधक शक्ति है। कितनी मात्रा देनी है, यह पशु चिकित्सक से पूछें।</li>
      <li><strong>अलग, गर्म और सूखी जगह:</strong> बछड़े को ठंडी हवा से बचे कोने में मोटे सूखे बिछावन पर रखें। ठंडे पक्के फर्श पर सीधे न बैठने दें।</li>
      <li><strong>बोरी या कंबल का झूल:</strong> बहुत ठंडी रातों में बछड़े की पीठ पर साफ़, सूखी बोरी या पुराने कंबल का झूल बाँधें। गीला झूल तुरंत बदलें।</li>
      <li><strong>रोज़ धूप:</strong> दोपहर में बछड़े को धूप में ज़रूर रखें।</li>
      <li><strong>नहलाएँ नहीं:</strong> सर्दी में बछड़े को नहलाने से बचें। बहुत ज़रूरी हो तो NDRI की सलाह के अनुसार सिर्फ़ दिन की गर्मी में, और तुरंत पोंछकर सुखा दें।</li>
      <li><strong>दस्त या खाँसी पर तुरंत डॉक्टर:</strong> बछड़े में दस्त से शरीर का पानी बहुत जल्दी निकलता है। एक दिन का इंतज़ार भी भारी पड़ सकता है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- MILKING + HEALTH -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🥛</span>
      <h2>दुहाई, टीका और सेहत — सर्दी में क्या ध्यान रखें</h2>
    </div>
    <ul>
      <li><strong>दुहाई का समय तय रखें:</strong> ठंड की वजह से दुहाई टालें नहीं। हाथ और थन सूखे रखें; गीले थन ठंडी हवा में फटते हैं।</li>
      <li><strong>दुहाई के बाद पशु को खड़ा रखें:</strong> दुहाई के बाद कुछ देर थन का छेद खुला रहता है। उस समय पशु गीले, ठंडे फर्श पर बैठा तो थनैला का ख़तरा बढ़ता है। दुहाई के बाद चारा डाल दें ताकि पशु खड़ा रहे। पूरी जानकारी <a href="/articles/pashu-thanaila-mastitis">थनैला रोग</a> में।</li>
      <li><strong>सरकारी टीकाकरण न छोड़ें:</strong> खुरपका-मुँहपका (FMD) जैसे रोगों का टीका सरकार के अभियान में मुफ़्त लगता है। आपके इलाके में कब लगेगा, यह पशु चिकित्सालय से पूछें। देखें <a href="/articles/pashu-khurpaka-muhpaka-fmd">खुरपका-मुँहपका रोग</a>।</li>
      <li><strong>पेट के कीड़ों की दवा:</strong> पशुपालन विभाग समय-समय पर कृमिनाशक देने की सलाह देते हैं। कौन सी दवा और कितनी, यह पशु चिकित्सक ही तय करें।</li>
      <li><strong>शीत लहर में पशु मेले से बचें:</strong> DAHD की सलाह है कि शीत लहर के दिनों में पशु को मेले में न ले जाएँ — सफ़र, ठंड और भीड़ से बीमारी फैलती है।</li>
      <li><strong>बीमार पशु को अलग रखें:</strong> खाँसी या दस्त वाले पशु को बाकी से अलग बाँधें और उसका पानी-बर्तन अलग रखें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- FIRE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🔥</span>
      <h2>बाड़े में अंगीठी या अलाव — सबसे ख़तरनाक "इलाज"</h2>
    </div>
    <p>
      ठंड में बहुत से लोग पशुओं के पास अलाव या कोयले की अंगीठी जला देते हैं। DAHD की शीत लहर सलाह साफ़ कहती है कि
      <strong>पशु के बाड़े में धुआँ और नमी न हो</strong>। बंद जगह में कोयला या लकड़ी जलाने से कार्बन मोनोऑक्साइड जैसी
      ज़हरीली गैस बनती है, जो इंसान और पशु दोनों के लिए जानलेवा है।
    </p>
    <ul>
      <li><strong>बंद बाड़े में कभी आग नहीं:</strong> न अंगीठी, न अलाव, न कोयला।</li>
      <li><strong>पुआल के पास आग नहीं:</strong> सूखा बिछावन और भूसा पल भर में आग पकड़ता है। हर सर्दी गाँवों में बाड़े जलने की ख़बरें आती हैं।</li>
      <li><strong>अलाव जलाना ही हो:</strong> तो खुले में, बाड़े और भूसे से दूर, और रस्सी इतनी छोटी रखें कि पशु आग तक न पहुँचे। आग को कभी अकेला न छोड़ें।</li>
      <li><strong>असली गर्मी का तरीका:</strong> ठंडी हवा रोकने वाले पर्दे, मोटा सूखा बिछावन और भरपेट आहार — ये तीनों मिलकर किसी अंगीठी से ज़्यादा और सुरक्षित गर्मी देते हैं।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- DO / DON'T TABLE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📊</span>
      <h2>क्या करें, क्या न करें — एक नज़र में</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>बात</th><th>✅ करें</th><th>❌ न करें</th></tr>
      </thead>
      <tbody>
        <tr><td>बाड़ा</td><td class="healthy">रात में पर्दे, दिन में धूप, ऊपर से हवा निकले</td><td class="diseased">चारों तरफ़ से पूरी तरह बंद, घुटा हुआ बाड़ा</td></tr>
        <tr><td>बिछावन</td><td class="healthy">सूखा पुआल/भूसा, गीला हिस्सा रोज़ बदलें</td><td class="diseased">नंगा, गीला, ठंडा फर्श</td></tr>
        <tr><td>आहार</td><td class="healthy">दाना थोड़ा ज़्यादा, रात को सूखा चारा, खनिज मिश्रण</td><td class="diseased">ओस/पाले से भीगा ठंडा चारा, अकेला बरसीम</td></tr>
        <tr><td>पानी</td><td class="healthy">गुनगुना (लगभग 20–25°C), दिन में कई बार</td><td class="diseased">रात का रखा बर्फ़ जैसा पानी</td></tr>
        <tr><td>बछड़ा</td><td class="healthy">जल्दी खीस, सूखा कोना, झूल, धूप</td><td class="diseased">नहलाना, ठंडे फर्श पर छोड़ना</td></tr>
        <tr><td>गर्मी</td><td class="healthy">पर्दे + बिछावन + आहार</td><td class="diseased">बंद बाड़े में अंगीठी या अलाव</td></tr>
        <tr><td>बीमारी</td><td class="healthy">पशु चिकित्सक / हेल्पलाइन 1962</td><td class="diseased">झोलाछाप इलाज, ख़ुद से दवा</td></tr>
      </tbody>
    </table>
  </section>

  <hr class="section-divider" />

  <!-- GOATS + POULTRY -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🐐</span>
      <h2>बकरी और मुर्गी के लिए भी</h2>
    </div>
    <ul>
      <li><strong>बकरी:</strong> बकरी नमी से सबसे ज़्यादा परेशान होती है। उसे ज़मीन से थोड़ा ऊँचे, सूखे मचान या चबूतरे पर रखें। NDRI की सलाह है कि सर्दी में बकरी के आहार में चना, अरहर या मसूर का भूसा शामिल करें। पूरी जानकारी <a href="/articles/bakri-palan-guide">बकरी पालन</a> में।</li>
      <li><strong>मुर्गी:</strong> रात में दड़बे के खुले हिस्सों पर पर्दे गिराएँ, पर हवा निकलने की जगह रखें। गीला बिछावन तुरंत बदलें। देखें <a href="/articles/murgi-palan-guide">मुर्गी पालन</a>।</li>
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
      <li><strong>बाड़े को पूरी तरह सील कर देना</strong> — गैस और नमी अंदर घुटती है, बछड़ों को निमोनिया पकड़ता है।</li>
      <li><strong>बंद बाड़े में अंगीठी या अलाव</strong> — धुआँ, ज़हरीली गैस और आग, तीनों का ख़तरा।</li>
      <li><strong>शीत लहर की रात पशु को खुले में बाँधना</strong> — DAHD की सलाह के उलट।</li>
      <li><strong>दूध घटते ही ख़ुद से दवा या इंजेक्शन</strong> — पहले ठंड, पानी और आहार ठीक करें; बीमारी लगे तो पशु चिकित्सक।</li>
      <li><strong>पेट भर अकेला बरसीम</strong> — अफरा का ख़तरा। सूखे भूसे के साथ मिलाएँ।</li>
      <li><strong>सर्दी में टीकाकरण टालना</strong> — सरकारी टीका अभियान का दिन छूटा तो अगला मौक़ा महीनों बाद आता है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>सर्दी का कैलेंडर — कब क्या करें</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>नवंबर (तैयारी)</td><td>पर्दे के लिए बोरी/तिरपाल, छत की मरम्मत, पुआल-भूसे का भंडार, खली-दाने का इंतज़ाम; पशु चिकित्सालय से टीके और कीड़ों की दवा का समय पूछें</td></tr>
        <tr><td>दिसंबर – जनवरी (शीत लहर)</td><td>रात में पर्दे, रोज़ बिछावन बदलें, गुनगुना पानी, दाना थोड़ा बढ़ाएँ, बछड़ों पर रोज़ नज़र, पशु मेले से बचें</td></tr>
        <tr><td>रोज़ सुबह</td><td>बिछावन देखें, रात का पानी बदलें, पशु का चारा-जुगाली और दूध देखें</td></tr>
        <tr><td>रोज़ दोपहर</td><td>पर्दे उठाएँ, पशु और बछड़े को धूप में बाँधें, पानी दोबारा दिखाएँ</td></tr>
        <tr><td>रोज़ शाम</td><td>पशु अंदर, पर्दे नीचे, भरपूर सूखा चारा, बछड़े पर झूल</td></tr>
        <tr><td>फ़रवरी</td><td>मौसम खुलने पर पर्दे धीरे-धीरे हटाएँ, आहार धीरे-धीरे सामान्य करें</td></tr>
      </tbody>
    </table>
    <p>
      खेत की फसलों को पाले से बचाने के उपाय <a href="/articles/pala-tushar-se-fasal-bachav">पाले से फसल कैसे बचाएँ</a> में हैं,
      और दूध के धंधे की पूरी तस्वीर <a href="/articles/dairy-farming-doodh-utpadan">डेयरी फ़ार्मिंग</a> में।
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
      सर्दी में पशु को महँगी दवा से ज़्यादा तीन मुफ़्त या सस्ती चीज़ें बचाती हैं: <strong>ठंडी हवा रोकने वाला पर हवादार बाड़ा</strong>,
      <strong>सूखा बिछावन</strong> और <strong>गुनगुना पानी व भरपेट आहार</strong>। बछड़ों पर रोज़ नज़र रखें, बंद बाड़े में
      आग कभी न जलाएँ, और बीमारी के लक्षण दिखें तो देर किए बिना पशु चिकित्सक या <strong>1962</strong> से संपर्क करें।
    </p>
    <p><strong>जो ठंड में पशु का ख़याल रखता है, उसका पशु गर्मी तक दूध से हिसाब चुका देता है।</strong></p>
  </section>
"""

FAQS = [
    ("सर्दी में पशुओं को क्या खिलाना चाहिए?",
     "सर्दी में पशु को <strong>थोड़ा ज़्यादा ऊर्जा वाला दाना, रात को भरपूर सूखा चारा, खनिज मिश्रण और नमक</strong> दें — ठंड में उसकी ऊर्जा की ज़रूरत बढ़ जाती है। कई पशुपालन विभाग सरसों की खली और थोड़ा गुड़ देने की सलाह भी देते हैं। कितनी मात्रा देनी है, यह पशु चिकित्सक से पूछें।"),
    ("सर्दी में पशु को कितना गर्म पानी पिलाना चाहिए?",
     "ICAR-NDRI की सलाह है कि सर्दी में पीने का पानी लगभग <strong>20–25 डिग्री सेल्सियस</strong> का हो, यानी हल्का गुनगुना। रात भर रखा ठंडा पानी न पिलाएँ और बहुत गर्म पानी भी न दें। पानी दिन में 3–4 बार दिखाएँ।"),
    ("ठंड में भैंस का दूध क्यों कम हो जाता है?",
     "ठंड में भैंस अपनी ऊर्जा <strong>शरीर गर्म रखने में ख़र्च करती है और पानी कम पीती है</strong>, इसलिए दूध घटता है। भैंस के शरीर पर बाल कम होते हैं, इसलिए उसे ठंड जल्दी लगती है। ठंडी हवा रोकें, सूखा बिछावन दें, गुनगुना पानी और थोड़ा ज़्यादा दाना दें।"),
    ("ठंड से बछड़े को कैसे बचाएँ?",
     "बछड़े को <strong>जन्म के बाद जल्दी खीस पिलाएँ, सूखे मोटे बिछावन पर ठंडी हवा से बचे कोने में रखें, रात में बोरी या कंबल का झूल बाँधें और दोपहर में धूप दिखाएँ</strong>। सर्दी में उसे नहलाएँ नहीं। दस्त या खाँसी हो तो उसी दिन पशु चिकित्सक को दिखाएँ।"),
    ("क्या पशु के बाड़े में अंगीठी या अलाव जलाना सही है?",
     "नहीं, <strong>बंद बाड़े में अंगीठी, कोयला या अलाव कभी न जलाएँ</strong> — धुएँ और कार्बन मोनोऑक्साइड जैसी ज़हरीली गैस का ख़तरा है, और सूखा पुआल आग पकड़ लेता है। DAHD की सलाह है कि बाड़े में धुआँ और नमी न हो। गर्मी के लिए पर्दे, सूखा बिछावन और भरपेट आहार ही सुरक्षित तरीका है।"),
    ("पशु ठंड से काँप रहा है तो क्या करें?",
     "पशु को <strong>तुरंत ठंडी हवा से बचे बाड़े में ले जाएँ, सूखे बिछावन पर रखें, बोरी से ढकें और गुनगुना पानी दें</strong>। अगर काँपने के साथ बुखार, तेज़ साँस, खाँसी या उठने में दिक़्क़त हो, तो नज़दीकी पशु चिकित्सालय या हेल्पलाइन 1962 पर संपर्क करें। ख़ुद से दवा न दें।"),
    ("सर्दी में गाय-भैंस को नहलाना चाहिए या नहीं?",
     "सर्दी में गाय-भैंस और ख़ासकर <strong>बछड़ों को नहलाने से बचें</strong>। बहुत ज़रूरी हो तो सिर्फ़ दोपहर की धूप में नहलाएँ और तुरंत पोंछकर सुखा दें — NDRI भी नवजात बछड़ों को सिर्फ़ दिन की गर्मी में नहलाने की सलाह देता है।"),
    ("सर्दी में बरसीम खिलाने से पशु का पेट क्यों फूलता है?",
     "बरसीम जैसा <strong>रसीला हरा चारा अकेले और पेट भर खिलाने से पेट में गैस बनती है और अफरा</strong> हो सकता है। इसलिए बरसीम को सूखे भूसे के साथ मिलाकर दें और ओस या पाले से भीगा बरसीम सीधे न खिलाएँ। पेट फूले तो तुरंत पशु चिकित्सक को बुलाएँ।"),
]

ARTICLE = {
    "slug": "sardi-me-pashuon-ki-dekhbhal",
    "date": "2026-11-19",
    "date_label": "नवंबर 2026",
    "read_time": 10,
    "word_count": 2500,
    "lang": "hi",

    "section": "पशुपालन",
    "cat_label": "पशुपालन",
    "cat_query": "jankari",
    "breadcrumb_leaf": "सर्दी में पशुओं की देखभाल",

    "title": "सर्दी में पशुओं की देखभाल — ठंड से गाय, भैंस और बछड़े कैसे बचाएँ",
    "description": "ठंड में पशु की ऊर्जा की ज़रूरत बढ़ती है और दूध घटता है। पानी लगभग 20–25°C, सूखा बिछावन, रात में ढका पर हवादार बाड़ा — NDRI और पशुपालन विभाग की सलाह।",
    "keywords": "सर्दी में पशुओं की देखभाल, sardi me pashuon ki dekhbhal, ठंड में गाय भैंस की देखभाल, thand me bhains ka doodh kam, शीत लहर पशु, सर्दी में पशु आहार, बछड़े को ठंड से कैसे बचाएं, winter care of dairy animals, cold wave cattle care India, पशुओं को ठंड से बचाने के उपाय",

    "og_title": "सर्दी में पशुओं की देखभाल — गाय, भैंस, बछड़े को ठंड से बचाने के तरीके | KrashiMitra.in",
    "og_desc": "बंद बाड़ा और अंगीठी सबसे बड़ी गलती है। हवादार बाड़ा, सूखा बिछावन, गुनगुना पानी — NDRI की सर्दी की सलाह।",

    "hero_image": ("images/articles/sardi-me-pashuon-ki-dekhbhal.webp",
                   "सर्दी की धुंधली सुबह गाँव में पुआल बिछी ज़मीन पर बँधे गाय-बछड़े",
                   "दिसंबर की धुंधली सुबह, बीरभूम (पश्चिम बंगाल) का एक गाँव — पुआल बिछी ज़मीन पर बँधे गाय-बछड़े।"),

    "headline": "सर्दी में पशुओं की देखभाल — बाड़ा, बिछावन, आहार, पानी और बछड़ों को ठंड से बचाने के तरीके",
    "headline_en": "Winter Care of Cattle and Buffalo — Shelter, Bedding, Feed, Water and Calf Care During Cold Waves",
    "schema_desc": "सर्दी और शीत लहर में गाय-भैंस व बछड़ों की देखभाल: ठंड के तनाव की पहचान, हवादार पर ढका बाड़ा, सूखा बिछावन, ऊर्जा वाला आहार, लगभग 20–25°C पीने का पानी, बछड़ों के लिए खीस और झूल, बंद बाड़े में अंगीठी का ख़तरा — ICAR-NDRI और DAHD की सलाह पर आधारित।",
    "schema_keywords": ["सर्दी में पशुओं की देखभाल", "winter care dairy animals", "शीत लहर पशु", "बछड़े की देखभाल", "cold stress cattle"],

    "h1": "सर्दी में पशुओं की देखभाल",
    "h1_en": "Winter Care of Cattle, Buffalo and Calves",
    "share_title": "सर्दी में पशुओं की देखभाल — गाय, भैंस और बछड़े को ठंड से कैसे बचाएँ",
    "hero_excerpt": "ठंड पशु की ताक़त, दूध और बछड़े की जान — तीनों पर चोट करती है। और सबसे बड़ी गलती अक्सर नेकनीयती से होती है: बंद बाड़े में अंगीठी।",
    "lede_h2": "सर्दी में पशु — एक नज़र में",

    "badges": [("badge-season", "🗓️ दिसंबर – जनवरी"),
               ("badge-location", "📍 उत्तर व मध्य भारत"),
               ("badge-disease", "❄️ शीत लहर")],

    "quick_facts": [("", "💧", "20–25°C", "पीने का पानी (NDRI)"),
                    ("warn", "🐮", "बछड़े", "सबसे ज़्यादा ख़तरे में"),
                    ("danger", "🔥", "अंगीठी नहीं", "बंद बाड़े में कभी आग नहीं")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("cotton-seed", "बिनौले का भाव"), ("gur-jaggery", "गुड़ का भाव"),
                   ("maize", "मक्का का भाव")],

    "card": {
        "emoji": "🐄",
        "bg": "#eff6ff",
        "accent": "#1d4ed8",
        "tag": "पशुपालन · सर्दी",
        "tag_bg": "#dbeafe",
        "tag_color": "#1e40af",
        "title": "सर्दी में पशुओं की देखभाल — गाय, भैंस, बछड़े को ठंड से बचाएँ",
        "cats": "jankari",
        "keywords": "सर्दी ठंड शीत लहर पशु गाय भैंस बछड़ा बछड़े देखभाल pashu sardi thand bichhavan बिछावन पानी गुनगुना दूध कम अंगीठी बरसीम अफरा",
    },

    "related": [
        (f"{SITE}/articles/bhains-palan-up", "#3730a3", "🐃", "पशुपालन · दूध",
         "भैंस का दूध कैसे बढ़ाएँ — मुर्रा या भदावरी"),
        (f"{SITE}/articles/pashu-thanaila-mastitis", "#be185d", "🐄", "पशुपालन · रोग",
         "गाय-भैंस में थनैला रोग — पहचान और बचाव"),
        (f"{SITE}/articles/pashu-khurpaka-muhpaka-fmd", "#b91c1c", "💉", "पशुपालन · टीका",
         "खुरपका-मुँहपका रोग — लक्षण और टीका"),
        (f"{SITE}/articles/hara-chara-napier-berseem", "#15803d", "🌿", "पशुपालन · चारा",
         "हरा चारा — नेपियर और बरसीम"),
        (f"{SITE}/articles/dairy-farming-doodh-utpadan", "#0369a1", "🥛", "पशुपालन · डेयरी",
         "डेयरी फ़ार्मिंग — दूध उत्पादन की पूरी जानकारी"),
        (f"{SITE}/pashupalan", "#1b7a3d", "🐔", "पशुपालन · भाव",
         "पशुपालन — अंडे का रेट और जानकारी"),
    ],
}
