# -*- coding: utf-8 -*-
# Ber ki kheti — Indian jujube (Ziziphus mauritiana): varieties, budding,
# planting, May pruning, Oct–Feb irrigation, fruit fly, harvest.
#
# Sources (checked 1 Dec 2026):
#   • PAU Package of Practices for Cultivation of Fruits, chapter "6. BER":
#     districts Sangrur, Patiala, Mansa, Bathinda, Fazilka, Barnala; pH up to
#     9.2, tolerates salinity/drought/alkalinity/waterlogging; summer dormancy
#     May–June, growth July to mid-November. Wallaiti (first fortnight of
#     March, 110–120 kg/tree, moderately susceptible to powdery mildew), Umran
#     (end-March to mid-April, up to 150–200 kg/tree, susceptible), Sanaur-2
#     (second fortnight of March, 150 kg, resistant; Kandi area). Rootstock
#     desi / Katha ber; shield (T) budding June–September; transplant Feb–Mar
#     or Aug–Sep at 7.5 × 7.5 m (72 plants/acre in the spacing table); bare-root
#     mid-Jan to mid-Feb; in-situ sowing + budding on sandy land; head back at
#     75 cm; annual pruning second fortnight of May (Sanaur-2: third week of
#     April), heading back to 8 buds; rejuvenate ~25-year trees by heading back
#     to ~30 cm in second fortnight of May, crop from third season; irrigation
#     Oct–Feb every 3–4 weeks, stop in second fortnight of March; intercrops
#     gram/moong/mash in young orchards, groundnut TG 37A after May pruning;
#     first crop in 2–3 years, harvest mid-March to mid-April in 4–5 pickings;
#     grades A–D, A+B ≈ 60 % of Umran; storage 7.5 °C, 90–95 % RH, two weeks;
#     fruit fly (Carpomyia vesuviana): sanitation, pick green-firm, rake soil in
#     summer.
#   • ICAR-CIAH Bikaner research highlights: Gola, Seb, Umran, Kaithali,
#     Banarasi Karaka perform well in hot arid climate.
#   • Meghwal et al. (ICAR-CAZRI), Indian Farming 68(09), Sept 2018: Gola,
#     Seb, Umran, Illaichi, Tikadi; 6 × 6 m; I-budding June–July; B:C 2.36;
#     polytube nursery transplantable 30 days after budding, > 90 % survival;
#     pruning May–June; old trees (25–30 years) headed back give another
#     15–20 years.
# No pesticide, fungicide, growth-regulator or fertiliser dose (LEGAL_RULES
# §2). No price; /bhav/ber-zizyphus-borehannu carries the live rate.

SITE = "https://krashimitra.in"

BODY = r"""
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📖</span>
      <h2>भूमिका</h2>
    </div>
    <p>
      <strong>बेर</strong> उन गिने-चुने फलों में है जो खारी, क्षारीय, रेतीली और कम पानी वाली ज़मीन पर भी अच्छी कमाई देते हैं,
      यानी वहाँ जहाँ दूसरे फल के पेड़ जवाब दे जाते हैं। पंजाब कृषि विश्वविद्यालय (PAU) के अनुसार बेर का बाग़
      <strong>लगाने के 2–3 साल में पहली फ़सल</strong> देने लगता है, और उमरान किस्म का एक पेड़ <strong>150–200 किलो तक फल</strong>
      दे सकता है।
    </p>
    <p>
      बेर की खेती में सबसे बड़ी गलती है <strong>हर साल कटाई-छँटाई न करना</strong>। बेर का फल उसी साल की नई टहनियों पर लगता है।
      जिस पेड़ की छँटाई नहीं हुई, उस पर फल हर साल छोटे और कम होते जाते हैं। इस लेख में किस्म, बडिंग, रोपाई, मई की छँटाई,
      सिंचाई, फल मक्खी और तुड़ाई तक सब कुछ है। दिसंबर–फरवरी में अभी क्या करना है, वह भी दिया गया है।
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
      <span class="s-icon">🌵</span>
      <h2>बेर — कम पानी और ख़राब ज़मीन का फल</h2>
    </div>
    <ul>
      <li><strong>ज़मीन:</strong> सबसे अच्छी उपज गहरी बलुई दोमट मिट्टी में मिलती है, पर PAU के अनुसार बेर
        <strong>9.2 pH तक की ज़मीन</strong> में भी चल जाता है और खारापन, सूखा और क्षारीयता सह लेता है।</li>
      <li><strong>गर्मी में आराम:</strong> मई–जून की गर्मी में बेर पत्ते गिराकर सुप्त (आराम की अवस्था में) हो जाता है। इसलिए
        गर्मी में इसे पानी की ज़रूरत लगभग नहीं होती। बारिश के साथ जुलाई में नई बढ़वार शुरू होती है और नवंबर के बीच तक चलती है।</li>
      <li><strong>पानी कब चाहिए:</strong> फल बनने के समय, यानी अक्टूबर से फरवरी तक। यही वह समय है जब दूसरी फ़सलों के लिए भी नहर
        या ट्यूबवेल का पानी मिल जाता है।</li>
      <li><strong>नमी वाला मौसम ठीक नहीं:</strong> हवा में ज़्यादा नमी हो तो फल ठीक से नहीं लगता। इसलिए बेर का मुख्य इलाका
        पंजाब, हरियाणा, राजस्थान, गुजरात और मध्य भारत के सूखे इलाके हैं।</li>
    </ul>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>पंजाब में बेर के मुख्य ज़िले</strong> संगरूर, पटियाला, मानसा, बठिंडा, फ़ाज़िल्का और बरनाला हैं (PAU)।
        राजस्थान के लिए ICAR-केंद्रीय शुष्क बागवानी संस्थान (CIAH), बीकानेर और काज़री (CAZRI), जोधपुर ने किस्में और तकनीक तैयार की हैं।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🍏</span>
      <h2>बेर की उन्नत किस्में</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>किस्म</th><th>पकने का समय</th><th>ख़ासियत</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>उमरान</strong></td><td>मार्च के अंत से अप्रैल के मध्य तक (पंजाब)</td><td>बड़ा, सुनहरा फल जो पकने पर चॉकलेटी भूरा होता है; एक पेड़ से 150–200 किलो तक (PAU); कैंडी और सुखाने के लिए सबसे अच्छी; चूर्णी फफूंद (पाउडरी मिल्ड्यू) जल्दी लगती है</td></tr>
        <tr><td><strong>सनौर-2</strong></td><td>मार्च का दूसरा पखवाड़ा</td><td>एक पेड़ से औसतन 150 किलो; चूर्णी फफूंद के प्रति रोधी; पंजाब के कंडी इलाके के लिए</td></tr>
        <tr><td><strong>वलायती</strong></td><td>मार्च का पहला पखवाड़ा (अगेती)</td><td>मीठा, नरम गूदा; एक पेड़ से 110–120 किलो</td></tr>
        <tr><td><strong>गोला</strong></td><td>अगेती</td><td>गोल, रसीला फल; गर्म शुष्क इलाके (राजस्थान) के लिए CIAH और काज़री की सिफ़ारिश</td></tr>
        <tr><td><strong>सेब</strong></td><td>मध्यम</td><td>बड़ा, सेब जैसा गोल फल; शुष्क इलाके के लिए</td></tr>
        <tr><td><strong>कैथली, बनारसी करका, इलायची, टिकड़ी</strong></td><td>अलग-अलग</td><td>CIAH बीकानेर और काज़री जोधपुर के परीक्षणों में गर्म शुष्क इलाके में अच्छी</td></tr>
      </tbody>
    </table>
    <div class="tip-box tip">
      <span class="tip-icon">🎯</span>
      <div class="tip-content">
        <strong>एक ही किस्म का पूरा बाग़ न लगाएँ।</strong> अगेती (गोला या वलायती) और पछेती (उमरान) किस्म मिलाकर लगाने से तुड़ाई
        6–8 हफ़्तों तक चलती है, और पूरी फ़सल एक साथ मंडी में डालकर भाव गिराने की नौबत नहीं आती।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌱</span>
      <h2>पौध और बडिंग — देसी बेर पर उन्नत किस्म</h2>
    </div>
    <p>
      बीज से उगा बेर का पेड़ जंगली जैसे छोटे फल देता है। इसलिए उन्नत बाग़ हमेशा <strong>बडिंग (कलिका लगाना)</strong> से बनता है:
      नीचे देसी बेर का मूलवृंत और ऊपर उन्नत किस्म की आँख।
    </p>
    <ul>
      <li><strong>मूलवृंत:</strong> PAU देसी बेर पर बडिंग की सलाह देता है। आम तौर पर मूलवृंत के लिए "कट्ठा बेर" की गुठली बोई जाती है।
        गुठली अप्रैल में बोते हैं और पौधे अगस्त तक बडिंग लायक हो जाते हैं।</li>
      <li><strong>बडिंग का समय:</strong> PAU के अनुसार शील्ड (T) बडिंग जून से सितंबर तक होती है। काज़री गर्म शुष्क इलाके के लिए
        जून–जुलाई में I-बडिंग की सलाह देता है।</li>
      <li><strong>रेतीली ज़मीन पर खेत में ही बडिंग:</strong> रेतीली ज़मीन में तैयार पौधा लगाने पर बहुत पौधे मर जाते हैं। वहाँ
        सीधे गड्ढे में गुठली बोकर उसी जगह बडिंग करें (इन-सीटू बडिंग)।</li>
      <li><strong>पॉलीट्यूब नर्सरी:</strong> काज़री की तकनीक में पॉलीट्यूब में तैयार पौधा बडिंग के 30 दिन बाद लगाने लायक हो जाता है,
        और 90% से ज़्यादा पौधे जम जाते हैं।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📏</span>
      <h2>रोपाई — समय, दूरी और शुरुआती आकार</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>बात</th><th>सलाह</th></tr></thead>
      <tbody>
        <tr><td>रोपाई का समय</td><td>फरवरी–मार्च या अगस्त–सितंबर (PAU)। मिट्टी की पिंडी के साथ पौधा निकालें।</td></tr>
        <tr><td>बिना पिंडी (नंगी जड़) रोपाई</td><td>मध्य जनवरी से मध्य फरवरी; निकालने से पहले पत्तियाँ तोड़ दें (PAU)</td></tr>
        <tr><td>दूरी</td><td>पंजाब में 7.5 × 7.5 मीटर, यानी एक एकड़ में लगभग 72 पौधे (PAU); शुष्क राजस्थान में 6 × 6 मीटर (काज़री)</td></tr>
        <tr><td>शुरुआती आकार</td><td>रोपाई के बाद मुख्य तना ज़मीन से 75 सेमी पर काटें; फिर चारों ओर फैली 4–5 मज़बूत शाखाएँ रखें</td></tr>
        <tr><td>खाद</td><td>कौन सी खाद कब और कितनी, यह पेड़ की उम्र के हिसाब से अपने मृदा स्वास्थ्य कार्ड या KVK से तय करें</td></tr>
      </tbody>
    </table>
    <div class="tip-box info">
      <span class="tip-icon">🫘</span>
      <div class="tip-content">
        <strong>पहले 3–4 साल ख़ाली ज़मीन से कमाई:</strong> PAU के अनुसार छोटे बाग़ की कतारों के बीच चना, मूंग और उड़द जैसी छोटी
        दलहनी फ़सलें लें। ये ज़मीन में नाइट्रोजन भी जोड़ती हैं। ऊँची और ज़मीन चूसने वाली फ़सलें न लगाएँ। पुराने बाग़ में मई की
        छँटाई के बाद मूंगफली (TG 37A, लगभग 100 दिन) ली जा सकती है।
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
      <span class="s-icon">✂️</span>
      <h2>मई की कटाई-छँटाई — बेर की सबसे ज़रूरी मेहनत</h2>
    </div>
    <p>
      बेर का फल <strong>उसी साल की नई टहनियों पर</strong> लगता है। पुरानी टहनी पर दोबारा फल नहीं आता। इसलिए हर साल छँटाई करके
      नई टहनियाँ निकलवाना ही अच्छी उपज की चाबी है।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>बात</th><th>✅ हर साल छँटाई वाला पेड़</th><th>❌ बिना छँटाई वाला पेड़</th></tr>
      </thead>
      <tbody>
        <tr><td>नई टहनियाँ</td><td class="healthy">भरपूर, मज़बूत</td><td class="diseased">कम, पतली</td></tr>
        <tr><td>फल का आकार</td><td class="healthy">बड़ा, एक जैसा</td><td class="diseased">हर साल छोटा होता जाता है</td></tr>
        <tr><td>रोग</td><td class="healthy">हवा-धूप अंदर तक, फफूंद कम</td><td class="diseased">घना पेड़, चूर्णी फफूंद ज़्यादा</td></tr>
        <tr><td>तुड़ाई</td><td class="healthy">पेड़ नीचा, तुड़ाई आसान</td><td class="diseased">ऊँचा, कँटीला, तुड़ाई महँगी</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>कब:</strong> PAU के अनुसार मई का दूसरा पखवाड़ा, जब पेड़ सुप्त होता है। सनौर-2 की छँटाई अप्रैल के तीसरे हफ़्ते में करें।</li>
      <li><strong>कैसे:</strong> पिछले साल की बढ़वार को लगभग 8 आँखें छोड़कर काटें। ज़मीन पर फैलती नीचे की शाखाएँ, पतली, सूखी, टूटी और
        रोगी टहनियाँ निकाल दें। 4–5 साल बाद एक बार भारी छँटाई करें।</li>
      <li><strong>कटे हिस्से की सुरक्षा:</strong> मोटी शाखा काटें तो कटे हिस्से पर फफूंद से बचाने वाला लेप लगाएँ। कौन सा लेप, यह KVK
        से पूछें।</li>
    </ul>
    <div class="tip-box tip">
      <span class="tip-icon">🌳</span>
      <div class="tip-content">
        <strong>पुराने पेड़ को नया जीवन:</strong> 25 साल के आसपास जब पेड़ की उपज गिरने लगे, तो PAU मई के दूसरे पखवाड़े में मुख्य
        शाखाओं को ज़मीन से लगभग 30 सेमी पर काटने की सलाह देता है। तीसरे फलन मौसम से फिर अच्छी फ़सल मिलने लगती है। काज़री के
        अनुसार ऐसा पेड़ 15–20 साल और फल देता है। चाहें तो नई फूटी टहनियों पर उन्नत किस्म की बडिंग भी की जा सकती है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">💧</span>
      <h2>दिसंबर–फरवरी: सिंचाई और फल झड़ने से बचाव</h2>
    </div>
    <ul>
      <li><strong>सिंचाई:</strong> PAU के अनुसार फल बनने के समय (अक्टूबर से फरवरी) हर 3–4 हफ़्ते पर सिंचाई ज़रूरी है। इससे फल बड़ा
        होता है, गुणवत्ता सुधरती है और फल कम झड़ते हैं।</li>
      <li><strong>सिंचाई कब बंद करें:</strong> मार्च के दूसरे पखवाड़े में सिंचाई रोक दें, नहीं तो ज़मीन छूती शाखाओं के फल ख़राब होते हैं
        और पकना देर से होता है।</li>
      <li><strong>फल झड़न:</strong> उमरान में अक्टूबर–नवंबर में फल झड़ना आम समस्या है। PAU इसके लिए इसी समय वृद्धि नियामक
        के छिड़काव की सलाह देता है। कौन सा छिड़काव, कितनी मात्रा और कब, यह अपने KVK या उद्यान विभाग से पूछें।</li>
      <li><strong>मल्च:</strong> पेड़ के नीचे धान की पुआल बिछाने से खरपतवार दबते हैं और नमी बचती है।</li>
      <li><strong>पाला:</strong> छोटे पौधों को दिसंबर–जनवरी की पाले वाली रातों में बचाएँ। तरीके
        <a href="/articles/pala-tushar-se-fasal-bachav">पाले से फ़सल बचाव</a> में देखें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🪰</span>
      <h2>फल मक्खी और चूर्णी फफूंद — पहचान और बचाव</h2>
    </div>
    <h3>फल मक्खी — बेर का सबसे बड़ा कीट</h3>
    <p>
      बेर की फल मक्खी बढ़ते फल के छिलके में अंडे देती है। अंडे से निकली सुंडी (इल्ली) गूदा खाती है, फल टेढ़ा, भूरा होकर सड़ता है
      और गिर जाता है। पूरी तरह बड़ी हुई सुंडी फल में छेद करके निकलती है और मिट्टी में प्यूपा बनती है।
    </p>
    <ul>
      <li><strong>बाग़ की सफ़ाई:</strong> गिरे और कीड़े लगे फल रोज़ इकट्ठा करके गहरे गड्ढे में दबा दें। यही सबसे सस्ता और असरदार उपाय है।</li>
      <li><strong>हरा-कड़ा तोड़ें:</strong> PAU के अनुसार फल को पेड़ पर ज़्यादा पकने न दें। सही रंग आते ही कड़े फल तोड़ लें, ताकि मक्खी
        को अंडे देने का मौका कम मिले।</li>
      <li><strong>गर्मी में गुड़ाई:</strong> गर्मी में पेड़ों के चारों ओर की मिट्टी पलटें, ताकि मिट्टी में छिपे प्यूपा धूप और चिड़ियों से
        नष्ट हो जाएँ। काज़री गर्मी की जुताई की भी सलाह देता है।</li>
    </ul>
    <h3>चूर्णी फफूंद (पाउडरी मिल्ड्यू)</h3>
    <p>
      पत्तियों, फूलों और छोटे फलों पर सफ़ेद चूर्ण जैसी परत जम जाती है, और फल झड़ने या दागदार होने लगते हैं। उमरान में यह रोग जल्दी
      लगता है, जबकि सनौर-2 इसके प्रति रोधी है। हर साल की छँटाई से पेड़ हवादार रहता है और रोग घटता है। काला फल धब्बा भी इसी मौसम का रोग है।
    </p>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        फल मक्खी, चूर्णी फफूंद या पत्ती खाने वाली इल्ली के लिए दवा की ज़रूरत हो, तो कौन सी दवा, कितनी मात्रा और कब छिड़कें, यह
        दवा के पैक पर छपे लेबल से लें या अपने KVK / कृषि विभाग से पूछें। फल तोड़ने से पहले लेबल पर लिखी प्रतीक्षा अवधि का पालन
        ज़रूर करें, क्योंकि बेर सीधे खाया जाने वाला फल है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🧺</span>
      <h2>तुड़ाई, छँटाई (ग्रेडिंग) और बिक्री</h2>
    </div>
    <ul>
      <li><strong>तुड़ाई का समय:</strong> पंजाब में मध्य मार्च से मध्य अप्रैल तक बेर की मुख्य तुड़ाई होती है (PAU)। गर्म इलाकों में
        अगेती किस्में इससे पहले आ जाती हैं। सारे फल एक साथ नहीं पकते, इसलिए 4–5 बार में तुड़ाई होती है।</li>
      <li><strong>सही पकाव:</strong> फल पूरे आकार का हो और किस्म का रंग आ जाए, जैसे उमरान में गहरा सुनहरा पीला। ज़्यादा पका फल
        स्वाद खो देता है और कम भाव पाता है।</li>
      <li><strong>ग्रेडिंग:</strong> PAU फल को चार श्रेणियों में बाँटने की सलाह देता है: A (बड़े), B (मध्यम), C (छोटे) और D (कच्चे,
        ज़्यादा पके, टेढ़े, दागी)। उमरान में A और B मिलाकर लगभग 60% फल होते हैं, और ग्राहक इन्हें ही पसंद करते हैं।</li>
      <li><strong>भंडारण:</strong> रंग बदलने की अवस्था में तोड़ा उमरान का फल लगभग 7.5°C और 90–95% नमी पर दो हफ़्ते ठीक रहता है (PAU)।</li>
      <li><strong>मूल्य संवर्धन:</strong> उमरान कैंडी और सुखाने के लिए सबसे अच्छी है। पूरा बड़ा पर कच्चा फल मुरब्बा, अचार और चटनी में
        चलता है।</li>
      <li><strong>भाव:</strong> बेर का भाव मंडी, किस्म और फल के आकार से रोज़ बदलता है। आज का भाव
        <a href="/bhav/ber-zizyphus-borehannu">बेर का मंडी भाव</a> पर देखें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚫</span>
      <h2>ये गलतियाँ कभी न करें</h2>
    </div>
    <ul>
      <li><strong>छँटाई छोड़ देना</strong> — बेर नई टहनी पर फल देता है। बिना छँटाई का पेड़ हर साल कम और छोटे फल देता है।</li>
      <li><strong>बीज से उगा पौधा लगाना</strong> — बीजू पेड़ जंगली जैसे छोटे फल देता है। हमेशा बडिंग किया हुआ उन्नत पौधा लें।</li>
      <li><strong>गर्मी में पानी देना, सर्दी में भूल जाना</strong> — बेर को पानी अक्टूबर–फरवरी में चाहिए, मई–जून में नहीं।</li>
      <li><strong>गिरे फल पड़े रहने देना</strong> — हर गिरा फल अगले साल की फल मक्खी का घर है।</li>
      <li><strong>फल को पेड़ पर ज़्यादा पकने देना</strong> — स्वाद, भाव और फल मक्खी, तीनों में नुकसान।</li>
      <li><strong>दवा छिड़कने के तुरंत बाद तुड़ाई</strong> — लेबल पर लिखी प्रतीक्षा अवधि पूरी होने से पहले फल न तोड़ें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>बेर का साल भर का कैलेंडर (पंजाब-हरियाणा-राजस्थान)</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>दिसंबर–फरवरी</td><td>फल बढ़वार; हर 3–4 हफ़्ते सिंचाई; चूर्णी फफूंद और फल मक्खी पर नज़र; गिरे फल इकट्ठा कर दबाएँ; मध्य जनवरी–मध्य फरवरी नंगी जड़ वाली रोपाई</td></tr>
        <tr><td>फरवरी–मार्च</td><td>नए बाग़ की रोपाई; अगेती किस्मों की तुड़ाई</td></tr>
        <tr><td>मार्च–अप्रैल</td><td>मुख्य तुड़ाई (4–5 बार), ग्रेडिंग; मार्च के दूसरे पखवाड़े में सिंचाई बंद; सनौर-2 की छँटाई अप्रैल के तीसरे हफ़्ते</td></tr>
        <tr><td>मई</td><td>दूसरे पखवाड़े में मुख्य कटाई-छँटाई; पुराने पेड़ों का जीर्णोद्धार; पेड़ों के चारों ओर गुड़ाई</td></tr>
        <tr><td>जून–सितंबर</td><td>मूलवृंत पर बडिंग; बारिश में नई बढ़वार; अगस्त–सितंबर में रोपाई; बीच में मूंग-उड़द</td></tr>
        <tr><td>अक्टूबर–नवंबर</td><td>फूल और फल लगना; सिंचाई शुरू; फल झड़न पर KVK की सलाह; पुआल का मल्च</td></tr>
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
      पहली बात: <strong>बडिंग किया हुआ उन्नत पौधा</strong> लगाएँ और अगेती-पछेती किस्में मिलाएँ। दूसरी बात:
      <strong>हर साल मई में छँटाई</strong> करें, क्योंकि फल नई टहनी पर ही लगता है। तीसरी बात: <strong>पानी अक्टूबर–फरवरी में</strong>
      दें और गिरे फल रोज़ साफ़ करें।
    </p>
    <p><strong>बेर कम पानी में बाग़ है — बस कैंची और सफ़ाई में कंजूसी न करें।</strong></p>
  </section>
"""

FAQS = [
    ("बेर का पेड़ कितने साल में फल देता है?",
     "बडिंग किया हुआ बेर का पौधा <strong>लगाने के 2–3 साल में</strong> पहली फ़सल देने लगता है (PAU)। पूरी उपज कुछ साल बाद मिलती है। उमरान किस्म का बड़ा पेड़ 150–200 किलो तक फल दे सकता है, और बीज से उगा पेड़ इससे देर से और छोटे फल देता है।"),
    ("बेर की सबसे अच्छी किस्म कौन सी है?",
     "पंजाब-हरियाणा में <strong>उमरान</strong> सबसे ज़्यादा उपज देने वाली पछेती किस्म है (एक पेड़ पर 150–200 किलो तक)। चूर्णी फफूंद वाले इलाके में सनौर-2 और अगेती फ़सल के लिए वलायती अच्छी है। राजस्थान के गर्म शुष्क इलाके के लिए CIAH और काज़री गोला, सेब, उमरान, कैथली और बनारसी करका की सलाह देते हैं।"),
    ("बेर की कटाई-छँटाई कब करनी चाहिए?",
     "बेर की कटाई-छँटाई <strong>मई के दूसरे पखवाड़े में</strong> करें, जब पेड़ पत्ते गिराकर सुप्त होता है (PAU)। सनौर-2 की छँटाई अप्रैल के तीसरे हफ़्ते में होती है। पिछले साल की बढ़वार को लगभग 8 आँखें छोड़कर काटें, क्योंकि फल नई टहनियों पर ही लगता है।"),
    ("बेर में पानी कब देना चाहिए?",
     "बेर को पानी <strong>फल बनने के समय, अक्टूबर से फरवरी तक, हर 3–4 हफ़्ते पर</strong> चाहिए (PAU)। इससे फल बड़ा होता है और कम झड़ता है। मार्च के दूसरे पखवाड़े में सिंचाई बंद कर दें। मई–जून में पेड़ सुप्त रहता है और पानी की ज़रूरत लगभग नहीं होती।"),
    ("बेर में फल मक्खी से कैसे बचें?",
     "फल मक्खी से बचाव के लिए <strong>गिरे और कीड़े लगे फल रोज़ इकट्ठा करके गहरे दबाएँ, फल को पेड़ पर ज़्यादा पकने न दें, और गर्मी में पेड़ों के चारों ओर गुड़ाई करें</strong> ताकि मिट्टी के प्यूपा मर जाएँ। दवा की ज़रूरत हो तो दवा और मात्रा पैक के लेबल या KVK से लें।"),
    ("बेर के पौधे कितनी दूरी पर लगाएँ?",
     "पंजाब में PAU बेर के पौधे <strong>7.5 × 7.5 मीटर</strong> पर लगाने की सलाह देता है, यानी एक एकड़ में लगभग 72 पौधे। शुष्क राजस्थान में काज़री 6 × 6 मीटर की दूरी बताता है। रोपाई फरवरी–मार्च या अगस्त–सितंबर में करें।"),
    ("बेर की तुड़ाई कब होती है?",
     "पंजाब में बेर की मुख्य तुड़ाई <strong>मध्य मार्च से मध्य अप्रैल</strong> तक होती है, और फल 4–5 बार में तोड़े जाते हैं (PAU)। वलायती जैसी अगेती किस्म मार्च के पहले पखवाड़े में पकती है। गर्म इलाकों में अगेती किस्में और पहले आ जाती हैं।"),
    ("पुराने बेर के पेड़ को फिर से फलदार कैसे बनाएँ?",
     "लगभग 25 साल के कम उपज वाले बेर के पेड़ की मुख्य शाखाएँ <strong>मई के दूसरे पखवाड़े में ज़मीन से लगभग 30 सेमी पर काट दें</strong> (PAU)। तीसरे फलन मौसम से फिर अच्छी फ़सल मिलती है, और काज़री के अनुसार ऐसा पेड़ 15–20 साल और फल देता है।"),
]

ARTICLE = {
    "slug": "ber-ki-kheti",
    "date": "2026-12-01",
    "date_label": "दिसंबर 2026",
    "read_time": 10,
    "word_count": 2400,
    "lang": "hi",

    "section": "बागवानी",
    "cat_label": "फल",
    "cat_query": "fruit",
    "breadcrumb_leaf": "बेर की खेती",

    "title": "बेर की खेती — उमरान, गोला किस्में, मई की छँटाई और फल मक्खी से बचाव",
    "description": "बेर का बाग़ 2–3 साल में फल देता है; उमरान का एक पेड़ 150–200 किलो तक (PAU)। मई में छँटाई, अक्टूबर–फरवरी सिंचाई और फल मक्खी से बचाव।",
    "keywords": "बेर की खेती, ber ki kheti, उमरान बेर, umran ber, गोला बेर, बेर की किस्में, बेर की कटाई छंटाई, ber pruning, बेर में फल मक्खी, ber fruit fly, indian jujube farming, बेर का पौधा कितने साल में फल देता है, ber ki budding",

    "og_title": "बेर की खेती — किस्म, बडिंग, मई की छँटाई, सिंचाई और फल मक्खी | KrashiMitra.in",
    "og_desc": "खारी, रेतीली ज़मीन का कमाऊ बाग़। फल नई टहनी पर लगता है, इसलिए हर साल मई में छँटाई — PAU और काज़री की सलाह।",

    "hero_image": ("images/articles/ber-ki-kheti.webp",
                   "बेर के पेड़ की हरी पत्तियों के बीच लगे कच्चे हरे बेर",
                   "जोधपुर (राजस्थान) में बेर का पेड़ — पत्तियों के बीच बढ़ते कच्चे हरे फल।"),

    "headline": "बेर की खेती — उन्नत किस्में, बडिंग, रोपाई, मई की कटाई-छँटाई, सिंचाई, फल मक्खी से बचाव और तुड़ाई",
    "headline_en": "Ber (Indian Jujube) Farming — Varieties, Budding, Planting, May Pruning, Irrigation, Fruit Fly Management and Harvest",
    "schema_desc": "बेर की खेती की पूरी जानकारी: खारी-रेतीली ज़मीन में बेर, उमरान-सनौर-2-वलायती-गोला-सेब जैसी किस्में, देसी बेर पर बडिंग, 7.5×7.5 मीटर रोपाई, मई के दूसरे पखवाड़े में छँटाई, पुराने पेड़ का जीर्णोद्धार, अक्टूबर–फरवरी सिंचाई, फल मक्खी और चूर्णी फफूंद से बचाव, तुड़ाई, ग्रेडिंग और भंडारण — PAU, ICAR-CIAH और काज़री की सलाह पर आधारित।",
    "schema_keywords": ["बेर की खेती", "ber farming India", "उमरान बेर", "बेर कटाई छँटाई", "ber fruit fly"],

    "h1": "बेर की खेती कैसे करें",
    "h1_en": "Ber (Indian Jujube) Farming — Varieties, Pruning and Fruit Fly",
    "share_title": "बेर की खेती — उमरान, गोला किस्में, मई की छँटाई और फल मक्खी से बचाव",
    "hero_excerpt": "बेर खारी, रेतीली और कम पानी वाली ज़मीन पर भी कमाई देता है। पर फल सिर्फ़ नई टहनी पर लगता है, इसलिए जिस बाग़ की हर साल छँटाई नहीं होती, उसके फल हर साल छोटे होते जाते हैं।",
    "lede_h2": "बेर — एक नज़र में",

    "badges": [("badge-season", "🗓️ तुड़ाई: जनवरी–अप्रैल"),
               ("badge-location", "📍 पंजाब, हरियाणा, राजस्थान, गुजरात"),
               ("badge-disease", "🪰 फल मक्खी")],

    "quick_facts": [("", "⏱️", "2–3 साल", "रोपाई से पहली फ़सल (PAU)"),
                    ("warn", "✂️", "मई", "हर साल छँटाई का समय"),
                    ("danger", "💧", "अक्टूबर–फरवरी", "सिंचाई का असली समय")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("ber-zizyphus-borehannu", "बेर का भाव"), ("kinnow", "किन्नू का भाव"),
                   ("bengal-gram-gram-whole", "चने का भाव")],

    "card": {
        "emoji": "🌳",
        "bg": "#f7fee7",
        "accent": "#65a30d",
        "tag": "बागवानी · बेर",
        "tag_bg": "#ecfccb",
        "tag_color": "#3f6212",
        "title": "बेर की खेती — उमरान, गोला किस्में, छँटाई और फल मक्खी",
        "cats": "fruit",
        "keywords": "बेर ber kheti खेती उमरान umran गोला सेब सनौर वलायती बडिंग कटाई छँटाई pruning फल मक्खी चूर्णी फफूंद सिंचाई तुड़ाई jujube",
    },

    "related": [
        (f"{SITE}/articles/amrud-ki-kheti", "#15803d", "🍐", "बागवानी · अमरूद",
         "अमरूद की खेती"),
        (f"{SITE}/articles/papita-ki-kheti", "#ea580c", "🌳", "बागवानी · पपीता",
         "पपीते की खेती — किस्म, दूरी और वायरस से बचाव"),
        (f"{SITE}/articles/anaar-maharastra", "#be123c", "🍎", "बागवानी · अनार",
         "अनार की खेती"),
        (f"{SITE}/articles/pala-tushar-se-fasal-bachav", "#1d4ed8", "❄️", "मौसम · पाला",
         "पाले से फ़सल को कैसे बचाएँ"),
        (f"{SITE}/bhav/ber-zizyphus-borehannu", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "बेर का आज का मंडी भाव"),
        (f"{SITE}/chat", "#2e7d32", "🤖", "AI · सहायता",
         "पौधे की फोटो भेजें — AI से पहचान"),
    ],
}
