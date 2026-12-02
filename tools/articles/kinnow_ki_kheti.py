# -*- coding: utf-8 -*-
# Kinnow ki kheti — Kinnow mandarin: varieties, rootstock, spacing,
# irrigation, fruit thinning, fruit drop, harvest, storage, psylla/leaf miner.
#
# Sources (checked 1 Dec 2026):
#   • PAU Package of Practices for Cultivation of Fruits, chapter "2. CITRUS"
#     (and the spacing tables): Kinnow ranks first in area and production in
#     Punjab; Fazilka, Hoshiarpur, Sri Muktsar Sahib, Bathinda. –2 °C to 0 °C
#     injurious if prolonged; no waterlogged / high-water-table soil; pH up to
#     8.5 (optimum 5.5–7.5), CaCO3 up to 5 %, EC up to 0.5. Kinnow (1968):
#     matures in January, 125–150 kg/tree, 12–25 seeds. PAU Kinnow-1 (2016):
#     mid-season, January, 0–9 seeds, 45 kg from a five-year-old plant. Daisy
#     (2013): early, harvest by 20 November to avoid granulation. W. Murcott:
#     January–February. Rootstock Jatti Khatti; Carrizo if soil pH < 8.0
#     (Phytophthora-tolerant, better fruit). Planting mid-Feb–mid-March and
#     mid-Aug–end-Oct; bare-root Dec–Feb with a quarter of foliage removed.
#     Spacing 6 m (110/acre); high density 6 × 3 m (220/acre), widened to
#     6 × 6 m by removing alternate trees at the 15th year. Irrigation weekly
#     up to 3–4 years, then every 2–3 weeks; crucial before sprouting in
#     February, after fruit set in April and in hot weather; drip reduces
#     Phytophthora; avoid flood irrigation and basin stagnation. No intercrop
#     in bearing orchards; legumes up to four years. Prune after harvest (late
#     winter / early spring); remove dead twigs Jan–Feb; destroy pruned wood,
#     mummified and fallen fruit. Thin fruit on 3rd–4th-year trees in May
#     (400–500 fruits possible). Harvest at TSS:acid 12:1 (periphery) / 14:1
#     (interior), best mid-January to mid-February, with clippers, button
#     stalk; avoid dew/after rain. Cold store 5–6 °C, 90–95 % RH, 45 days;
#     seal-packed 8 weeks at room temperature (first-week-February fruit).
#     Psylla: peak March to mid-October, vector of greening. Leaf miner: end
#     March–November, peaks April–May and Sept–Oct, encourages canker. PAU
#     fruit fly trap; HMO for psylla. Citrus decline causes listed.
# No pesticide, fungicide, growth-regulator or fertiliser dose (LEGAL_RULES
# §2). No price; /bhav/kinnow carries the live rate.

SITE = "https://krashimitra.in"

BODY = r"""
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📖</span>
      <h2>भूमिका</h2>
    </div>
    <p>
      <strong>किन्नू</strong> पंजाब का सबसे बड़ा फल है। पंजाब कृषि विश्वविद्यालय (PAU) के अनुसार राज्य में रकबे और उत्पादन, दोनों
      में किन्नू पहले नंबर पर है। फ़ाज़िल्का (अबोहर), होशियारपुर, श्री मुक्तसर साहिब और बठिंडा इसके मुख्य ज़िले हैं, और पड़ोस में
      राजस्थान का श्रीगंगानगर और हरियाणा का सिरसा भी बड़े किन्नू इलाके हैं। PAU के अनुसार किन्नू का पूरा बड़ा पेड़
      <strong>125–150 किलो फल</strong> दे सकता है।
    </p>
    <p>
      पर बहुत से बाग़ 10–12 साल में ही कमज़ोर पड़ जाते हैं। इसकी जड़ अक्सर तीन चीज़ें होती हैं: <strong>ख़राब नर्सरी का पौधा, बाढ़
      वाली सिंचाई, और फल झड़ना</strong>। इस लेख में किस्म और मूलवृंत चुनने से लेकर दूरी, सिंचाई, फल छँटाई, फल झड़न, तुड़ाई और भंडारण
      तक सब कुछ है। जनवरी–फरवरी की तुड़ाई से पहले अभी क्या करें, वह भी दिया गया है।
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
      <span class="s-icon">🌡️</span>
      <h2>किन्नू के लिए मौसम और ज़मीन</h2>
    </div>
    <ul>
      <li><strong>ठंड:</strong> PAU के अनुसार –2°C से 0°C का तापमान लंबे समय तक रहे तो नींबू वर्गीय पौधों को नुकसान होता है। छोटे पौधों
        को पाले से बचाना ज़रूरी है।</li>
      <li><strong>ज़मीन:</strong> गहरी, उपजाऊ और अच्छे जल निकास वाली मिट्टी, जिसमें जड़ों के पास सख़्त परत या चूने की परत न हो।</li>
      <li><strong>pH और लवण:</strong> PAU के अनुसार pH 8.5 तक और कैल्शियम कार्बोनेट 5% तक की ज़मीन चल जाती है। सबसे अच्छा pH 5.5–7.5 है।
        खारी या क्षारीय ज़मीन में पेड़ नहीं पनपता। बाग़ लगाने से पहले मिट्टी की जाँच ज़रूर करवाएँ।</li>
      <li><strong>पानी रुकने वाली ज़मीन नहीं:</strong> जहाँ पानी भरता है या भूजल ऊपर-नीचे होता रहता है, वहाँ किन्नू न लगाएँ। वहाँ जड़
        सड़न (फ़ाइटोफ़्थोरा) बाग़ को खा जाती है।</li>
    </ul>
    <div class="tip-box info">
      <span class="tip-icon">🧪</span>
      <div class="tip-content">
        मिट्टी की जाँच कैसे और कहाँ होती है, यह <a href="/articles/mitti-jaanch-soil-health-card">मिट्टी जाँच और मृदा स्वास्थ्य कार्ड</a>
        में देखें। किन्नू का बाग़ 20–25 साल चलता है, इसलिए यह एक जाँच पूरे बाग़ का भविष्य तय करती है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🍊</span>
      <h2>किस्में — किन्नू, कम बीज वाला किन्नू और अगेती डेज़ी</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>किस्म</th><th>पकने का समय</th><th>ख़ासियत (PAU)</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>किन्नू</strong></td><td>जनवरी</td><td>पंजाब का मुख्य फल; सुनहरा नारंगी छिलका, भरपूर स्वाद; एक फल में 12–25 बीज; पेड़ से 125–150 किलो</td></tr>
        <tr><td><strong>PAU किन्नू-1</strong> (2016)</td><td>जनवरी</td><td>कम बीज वाला किन्नू, एक फल में 0–9 बीज; रसीला, मीठा; 5 साल के पौधे से लगभग 45 किलो</td></tr>
        <tr><td><strong>डेज़ी</strong> (2013)</td><td>नवंबर के मध्य से पहले (अगेती)</td><td>गहरा नारंगी छिलका; अगेती फ़सल से अच्छा भाव; 20 नवंबर तक तोड़ लेना ज़रूरी, नहीं तो रस सूखने (ग्रैनुलेशन) लगता है</td></tr>
        <tr><td><strong>डब्ल्यू. मरकॉट</strong> (2013)</td><td>जनवरी–फरवरी</td><td>पतला, आसानी से उतरने वाला छिलका; 8.0 से कम pH वाली ज़मीन में करिज़ो मूलवृंत पर</td></tr>
      </tbody>
    </table>
    <div class="tip-box tip">
      <span class="tip-icon">🎯</span>
      <div class="tip-content">
        <strong>बीज वाला फल बाज़ार में अब कम भाव पाता है।</strong> नया बाग़ लगा रहे हैं तो PAU किन्नू-1 (कम बीज वाला) देखें। अगेती
        भाव पकड़ना है तो बाग़ का कुछ हिस्सा डेज़ी का रखें, जिसकी तुड़ाई नवंबर में ही हो जाती है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌱</span>
      <h2>मूलवृंत और नर्सरी — बाग़ की उम्र यहीं तय होती है</h2>
    </div>
    <p>
      किन्नू का पौधा हमेशा <strong>बडिंग</strong> से बनता है: नीचे मूलवृंत (जड़ वाला हिस्सा) और ऊपर किन्नू की आँख। PAU के अनुसार
      नर्सरी के पौधे की गुणवत्ता का बाग़ की उपज और "सिट्रस डिक्लाइन" (बाग़ के धीरे-धीरे सूखने) से सीधा रिश्ता है।
    </p>
    <ul>
      <li><strong>जट्टी खट्टी:</strong> किन्नू के लिए PAU का मुख्य सुझाया मूलवृंत।</li>
      <li><strong>करिज़ो:</strong> अगर बाग़ की मिट्टी का pH 8.0 से कम है, तो करिज़ो मूलवृंत पर भी किन्नू लगाया जा सकता है। PAU के अनुसार
        करिज़ो पर किन्नू जड़ सड़न (फ़ाइटोफ़्थोरा) को बेहतर सहता है और फल की गुणवत्ता भी अच्छी होती है।</li>
      <li><strong>पौधा कहाँ से लें:</strong> सिर्फ़ पंजीकृत, भरोसेमंद नर्सरी या सरकारी नर्सरी से, जहाँ मातृ पेड़ रोगमुक्त हों। नींबू वर्गीय
        पौधों के वायरस और ग्रीनिंग रोग नर्सरी के पौधे के साथ ही बाग़ में आते हैं।</li>
      <li><strong>पौधे की जाँच:</strong> बडिंग का जोड़ ज़मीन से ऊपर, साफ़ और मज़बूत हो; पत्तियों पर पीलापन, धब्बे या टेढ़ापन न हो।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📏</span>
      <h2>रोपाई — समय और दूरी</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>बात</th><th>सलाह (PAU)</th></tr></thead>
      <tbody>
        <tr><td>बसंत रोपाई</td><td>मध्य फरवरी से मध्य मार्च</td></tr>
        <tr><td>बरसाती रोपाई</td><td>मध्य अगस्त से अक्टूबर के अंत तक, जब बारिश हो चुकी हो और मौसम ठंडा होने लगे</td></tr>
        <tr><td>नंगी जड़ वाली रोपाई</td><td>दिसंबर–फरवरी; नर्सरी से निकालकर एक-चौथाई पत्तियाँ हटाएँ और जड़ को नम कपड़े या बोरी में लपेटें</td></tr>
        <tr><td>सामान्य दूरी</td><td>6 मीटर (20 फ़ुट) — एक एकड़ में लगभग 110 पौधे</td></tr>
        <tr><td>सघन बाग़</td><td>6 × 3 मीटर (20 × 10 फ़ुट) — एक एकड़ में लगभग 220 पौधे; 15वें साल में हर दूसरा पेड़ हटाकर 6 × 6 मीटर कर दें</td></tr>
        <tr><td>खाद</td><td>किन्नू के लिए PAU का उम्र के हिसाब से खाद कार्यक्रम है; अपने पेड़ों के लिए मात्रा मृदा स्वास्थ्य कार्ड या KVK से तय करें</td></tr>
      </tbody>
    </table>
    <div class="tip-box info">
      <span class="tip-icon">🫘</span>
      <div class="tip-content">
        <strong>शुरुआती 4 साल अंतर-फ़सल:</strong> PAU के अनुसार छोटे, बिना फल वाले बाग़ में चार साल तक ग्वार, मूंग, उड़द, लोबिया,
        चना और मटर जैसी दलहनी फ़सलें ली जा सकती हैं। इनकी खाद और सिंचाई अलग रखें, और पेड़ के चारों ओर पर्याप्त जगह ख़ाली छोड़ें।
        फल देने वाले बाग़ में अंतर-फ़सल न लें।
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
      <span class="s-icon">💧</span>
      <h2>सिंचाई — बाढ़ नहीं, नपा-तुला पानी</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>बात</th><th>✅ सही तरीका</th><th>❌ नुकसान वाला तरीका</th></tr>
      </thead>
      <tbody>
        <tr><td>सिंचाई का तरीका</td><td class="healthy">ड्रिप या तने से दूर घेरे में पानी</td><td class="diseased">पूरे बाग़ में बाढ़ सिंचाई</td></tr>
        <tr><td>तने के पास पानी</td><td class="healthy">तना सूखा रहता है</td><td class="diseased">तने से पानी लगता है, छाल गलती है (गमोसिस)</td></tr>
        <tr><td>पानी रुकना</td><td class="healthy">घेरे में पानी देर तक नहीं रुकता</td><td class="diseased">थाले में कई दिन पानी, जड़ सड़न</td></tr>
        <tr><td>नाज़ुक समय</td><td class="healthy">फरवरी में फुटाव से पहले, अप्रैल में फल लगने के बाद और गर्मी में पानी</td><td class="diseased">इन समयों पर सूखा, फूल और फल झड़ते हैं</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>छोटे पौधे (3–4 साल तक):</strong> PAU के अनुसार हर हफ़्ते सिंचाई करें।</li>
      <li><strong>बड़े पेड़:</strong> मौसम, बारिश और मिट्टी के हिसाब से हर 2–3 हफ़्ते पर।</li>
      <li><strong>ड्रिप सिंचाई:</strong> PAU के अनुसार ड्रिप से पानी बचता है, उपज बढ़ती है और जड़ सड़न कम होती है। ड्रिप पर सरकारी
        सब्सिडी के लिए <a href="/articles/pmksy-drip-sinchai-subsidy">PMKSY ड्रिप सब्सिडी</a> देखें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🍂</span>
      <h2>फल झड़ना और फल छँटाई</h2>
    </div>
    <p>
      किन्नू में फल झड़ना सबसे बड़ा घाटा है। इसका बड़ा हिस्सा <strong>सूखी, रोगी टहनियों और सड़े फलों</strong> से आने वाली फफूंद से
      होता है, और यह हिस्सा बिना किसी ख़र्च के रोका जा सकता है।
    </p>
    <ul>
      <li><strong>रोगी टहनियों की छँटाई:</strong> PAU के अनुसार जनवरी–फरवरी में सूखी और रोगी टहनियाँ काट दें, और कटी लकड़ी बाग़ से
        बाहर ले जाकर नष्ट करें।</li>
      <li><strong>ममी फल हटाएँ:</strong> पेड़ पर लटके सूखे-सिकुड़े (ममी) फल और नीचे गिरे फल इकट्ठा करके गहरा दबा दें। इनमें
        फफूंद पलती है।</li>
      <li><strong>बाढ़ सिंचाई बंद करें:</strong> यह जड़ सड़न फैलाती है, जिससे पेड़ कमज़ोर होकर फल गिराता है।</li>
      <li><strong>छिड़काव:</strong> PAU फल झड़न के लिए साल में कुछ तय समय पर फफूंदनाशी और वृद्धि नियामक के छिड़काव का कार्यक्रम
        बताता है। कौन सी दवा, कितनी मात्रा और किस महीने, यह अपने KVK या बागवानी विभाग से लें।</li>
    </ul>
    <div class="tip-box tip">
      <span class="tip-icon">✋</span>
      <div class="tip-content">
        <strong>छोटे पेड़ पर ज़्यादा फल = पेड़ की मौत।</strong> PAU के अनुसार किन्नू तीसरे-चौथे साल में बहुत ज़्यादा फल लगाता है, कभी-कभी
        एक छोटे पेड़ पर 400–500 फल। इतने भार से पौधा कमज़ोर होता है और कुछ मर भी जाते हैं। इसलिए मई में फल लगते ही छोटे पेड़ों के
        फल समझदारी से कम कर दें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🐛</span>
      <h2>सिट्रस सिल्ला, लीफ़ माइनर और बाग़ का सूखना</h2>
    </div>
    <ul>
      <li><strong>सिट्रस सिल्ला:</strong> पूरे साल रहता है, पर मार्च से मध्य अक्टूबर तक सबसे ज़्यादा (PAU)। भूरे-स्लेटी वयस्क पत्ती पर पीछे
        का हिस्सा उठाकर बैठते हैं, और बच्चे नारंगी-पीले होते हैं। ये रस चूसते हैं, पत्तियाँ मुड़ती हैं और टहनियाँ सूखती हैं। सबसे बड़ा
        ख़तरा यह है कि <strong>यही कीट ग्रीनिंग रोग फैलाता है</strong>।</li>
      <li><strong>लीफ़ माइनर:</strong> नर्सरी और छोटे बाग़ में नई पत्तियों पर चाँदी जैसी टेढ़ी-मेढ़ी सुरंगें बनाता है। मार्च के अंत से
        नवंबर तक सक्रिय रहता है, और अप्रैल–मई और सितंबर–अक्टूबर में सबसे ज़्यादा। इसका हमला सिट्रस कैंकर (धब्बा रोग) को बढ़ाता है।</li>
      <li><strong>फल मक्खी:</strong> PAU फल मक्खी ट्रैप जैसे कम ज़हर वाले उपाय की सलाह देता है। गिरे फल रोज़ इकट्ठा करें।</li>
      <li><strong>सिट्रस डिक्लाइन (बाग़ का धीरे-धीरे सूखना):</strong> PAU इसकी कई वजहें बताता है: वायरस वाला नर्सरी पौधा, ग़लत मूलवृंत,
        ख़राब मिट्टी, पानी का ख़राब निकास, देखभाल की कमी, पोषक तत्वों की कमी, कीट, सूत्रकृमि और रोग। यानी इसका कोई एक इलाज नहीं है;
        ऊपर बताई हर बात मिलकर बाग़ बचाती है।</li>
      <li><strong>ज़िंक-मैंगनीज़ की कमी:</strong> नई पत्तियाँ छोटी और नसों के बीच पीली हों तो यह कमी हो सकती है। PAU अप्रैल के अंत और मध्य
        अगस्त में इसके छिड़काव की सलाह देता है; मात्रा KVK से लें।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        सिल्ला, लीफ़ माइनर या किसी रोग के लिए दवा की ज़रूरत हो, तो कौन सी दवा, कितनी मात्रा और कब छिड़कें, यह दवा के पैक पर छपे लेबल
        से लें या अपने KVK / बागवानी विभाग से पूछें। तुड़ाई से पहले लेबल पर लिखी प्रतीक्षा अवधि का पालन ज़रूर करें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🧺</span>
      <h2>तुड़ाई, पैकिंग और भंडारण</h2>
    </div>
    <ul>
      <li><strong>सबसे अच्छा समय:</strong> PAU के अनुसार किन्नू की तुड़ाई <strong>मध्य जनवरी से मध्य फरवरी</strong> तक, इलाके और मौसम के
        हिसाब से थोड़ा आगे-पीछे।</li>
      <li><strong>पकाव की पहचान:</strong> फल पूरे आकार का हो, रंग आकर्षक हो और मिठास-खटास का अनुपात ठीक हो। बाहर की ओर लगे फल पहले
        पकते हैं; पेड़ के अंदर वाले कुछ बाद में तोड़ें।</li>
      <li><strong>कैसे तोड़ें:</strong> फल को खींचकर न तोड़ें, इससे डंठल की तरफ़ छिलका फटता है। <strong>कैंची (क्लिपर) से काटें</strong>
        और फल पर एक छोटी, उभरी न रहने वाली डंठल (बटन) छोड़ें।</li>
      <li><strong>कब न तोड़ें:</strong> सुबह जब फल पर ओस हो, या बारिश के तुरंत बाद। गीले फल जल्दी सड़ते हैं।</li>
      <li><strong>पैकिंग:</strong> साफ़ करके ग्रेडिंग करें और 3–4 परतों में ऐसे भरें कि फल दबें नहीं। दूर की मंडी के लिए हवादार गत्ते
        (CFB) के डिब्बे अच्छे रहते हैं।</li>
      <li><strong>भंडारण:</strong> PAU के अनुसार सही पकाव पर तोड़ा किन्नू 5–6°C और 90–95% नमी पर लगभग 45 दिन अच्छा रहता है। फरवरी के
        पहले हफ़्ते में तोड़े स्वस्थ फल, अलग-अलग पॉलीथीन में सील करके, कमरे के तापमान पर लगभग 8 हफ़्ते चल जाते हैं।</li>
      <li><strong>भाव:</strong> किन्नू का भाव मंडी, आकार और मौसम से रोज़ बदलता है। आज का भाव <a href="/bhav/kinnow">किन्नू का मंडी भाव</a>
        पर देखें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚫</span>
      <h2>ये गलतियाँ कभी न करें</h2>
    </div>
    <ul>
      <li><strong>सस्ता, बिना जाँचा नर्सरी पौधा</strong> — वायरस और ग्रीनिंग वाला पौधा 8–10 साल में पूरा बाग़ ख़त्म कर देता है।</li>
      <li><strong>बाढ़ सिंचाई और तने पर पानी</strong> — जड़ सड़न और गमोसिस की सबसे बड़ी वजह।</li>
      <li><strong>छोटे पेड़ पर सारे फल रहने देना</strong> — तीसरे-चौथे साल का ज़्यादा भार पेड़ को तोड़ देता है।</li>
      <li><strong>फल खींचकर तोड़ना</strong> — छिलका फटता है और भंडारण में फल सड़ता है।</li>
      <li><strong>डेज़ी की तुड़ाई देर से करना</strong> — 20 नवंबर के बाद रस सूखने लगता है।</li>
      <li><strong>ममी फल और रोगी लकड़ी बाग़ में छोड़ना</strong> — अगले साल का फल झड़न इन्हीं से शुरू होता है।</li>
      <li><strong>फल देने वाले बाग़ में अंतर-फ़सल</strong> — पेड़ से पानी और खाद छिनती है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>किन्नू का साल भर का कैलेंडर (पंजाब, PAU की सलाह पर)</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>दिसंबर</td><td>तुड़ाई की तैयारी: क्लिपर, डिब्बे, ग्रेडिंग की जगह; छोटे पौधों को पाले से बचाएँ; नंगी जड़ वाली रोपाई शुरू</td></tr>
        <tr><td>जनवरी–फरवरी</td><td>मध्य जनवरी से मध्य फरवरी तुड़ाई; तुड़ाई के बाद सूखी-रोगी टहनियों की छँटाई; ममी और गिरे फल नष्ट करें; फुटाव से पहले सिंचाई</td></tr>
        <tr><td>फरवरी–मार्च</td><td>बसंत रोपाई (मध्य फरवरी–मध्य मार्च); सिल्ला की निगरानी शुरू</td></tr>
        <tr><td>अप्रैल–मई</td><td>फल लगने के बाद सिंचाई; लीफ़ माइनर का ज़ोर; मई में छोटे पेड़ों के फल कम करें; अप्रैल के अंत में सूक्ष्म पोषक तत्व (KVK से)</td></tr>
        <tr><td>जून–जुलाई</td><td>गर्मी में नियमित सिंचाई; बारिश में जल निकास साफ़</td></tr>
        <tr><td>अगस्त–अक्टूबर</td><td>बरसाती रोपाई; लीफ़ माइनर और सिल्ला की दूसरी लहर; मध्य अगस्त में सूक्ष्म पोषक तत्व (KVK से)</td></tr>
        <tr><td>नवंबर</td><td>डेज़ी की तुड़ाई 20 नवंबर तक; किन्नू के फल का रंग बदलना शुरू</td></tr>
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
      पहली बात: <strong>बाग़ की उम्र नर्सरी तय करती है</strong>, इसलिए रोगमुक्त पौधा और सही मूलवृंत लें। दूसरी बात:
      <strong>बाढ़ नहीं, नपा-तुला पानी</strong>, और तना हमेशा सूखा रहे। तीसरी बात: <strong>मध्य जनवरी से मध्य फरवरी में क्लिपर से तुड़ाई</strong>
      करें, और ममी फल व रोगी लकड़ी बाग़ से बाहर करें।
    </p>
    <p><strong>किन्नू में असली कमाई ज़्यादा फल से नहीं, ज़्यादा साल चलने वाले स्वस्थ पेड़ से होती है।</strong></p>
  </section>
"""

FAQS = [
    ("किन्नू की तुड़ाई कब होती है?",
     "PAU के अनुसार किन्नू की तुड़ाई का सबसे अच्छा समय <strong>मध्य जनवरी से मध्य फरवरी</strong> है, इलाके और मौसम के हिसाब से थोड़ा आगे-पीछे। फल पूरे आकार और आकर्षक रंग का हो, और मिठास-खटास ठीक हो। अगेती किस्म डेज़ी नवंबर के मध्य से पहले पकती है।"),
    ("किन्नू का पौधा कितनी दूरी पर लगाएँ?",
     "PAU के अनुसार किन्नू की सामान्य दूरी <strong>6 मीटर (20 फ़ुट)</strong> है, यानी एक एकड़ में लगभग 110 पौधे। सघन बाग़ में 6 × 3 मीटर पर एक एकड़ में लगभग 220 पौधे लगते हैं, और 15वें साल में हर दूसरा पेड़ हटाकर दूरी 6 × 6 मीटर कर दी जाती है।"),
    ("किन्नू का एक पेड़ कितना फल देता है?",
     "PAU के अनुसार किन्नू का पूरा बड़ा पेड़ <strong>125–150 किलो फल</strong> दे सकता है। कम बीज वाली PAU किन्नू-1 के 5 साल के पौधे से लगभग 45 किलो मिलता है। उपज पौधे की उम्र, मूलवृंत, सिंचाई और देखभाल पर निर्भर करती है।"),
    ("किन्नू के लिए कौन सा मूलवृंत अच्छा है?",
     "PAU किन्नू के लिए <strong>जट्टी खट्टी</strong> मूलवृंत की सलाह देता है। अगर बाग़ की मिट्टी का pH 8.0 से कम है, तो करिज़ो मूलवृंत भी लिया जा सकता है, जिस पर किन्नू जड़ सड़न (फ़ाइटोफ़्थोरा) बेहतर सहता है और फल की गुणवत्ता अच्छी होती है।"),
    ("किन्नू में फल झड़ने का क्या इलाज है?",
     "फल झड़ना कम करने के लिए <strong>जनवरी–फरवरी में सूखी-रोगी टहनियाँ काटकर नष्ट करें, पेड़ पर लटके ममी फल और गिरे फल गहरे दबाएँ, और बाढ़ सिंचाई बंद करें</strong> (PAU)। फरवरी, अप्रैल और गर्मी में पानी की कमी न होने दें। छिड़काव की दवा और मात्रा अपने KVK से लें।"),
    ("किन्नू कम बीज वाली किस्म कौन सी है?",
     "PAU की <strong>PAU किन्नू-1</strong> (2016) कम बीज वाली किस्म है, जिसके एक फल में 0–9 बीज होते हैं, जबकि सामान्य किन्नू में 12–25। यह जनवरी में पकती है और इसका फल रसीला, मीठा और नारंगी गूदे वाला होता है।"),
    ("किन्नू का बाग़ कब लगाएँ?",
     "पंजाब में किन्नू लगाने के दो मौसम हैं: <strong>मध्य फरवरी से मध्य मार्च</strong> और <strong>मध्य अगस्त से अक्टूबर के अंत</strong> तक (PAU)। दिसंबर–फरवरी में नंगी जड़ वाले पौधे भी लगाए जा सकते हैं, बशर्ते एक-चौथाई पत्तियाँ हटाकर जड़ को नम लपेटकर लाएँ।"),
    ("किन्नू को कितने दिन तक रखा जा सकता है?",
     "PAU के अनुसार सही पकाव पर तोड़ा किन्नू <strong>5–6°C और 90–95% नमी पर लगभग 45 दिन</strong> अच्छा रहता है। फरवरी के पहले हफ़्ते में तोड़े स्वस्थ फल, अलग-अलग पॉलीथीन में सील करके, कमरे के तापमान पर लगभग 8 हफ़्ते चल जाते हैं।"),
]

ARTICLE = {
    "slug": "kinnow-ki-kheti",
    "date": "2026-12-01",
    "date_label": "दिसंबर 2026",
    "read_time": 11,
    "word_count": 2600,
    "lang": "hi",

    "section": "बागवानी",
    "cat_label": "फल",
    "cat_query": "fruit",
    "breadcrumb_leaf": "किन्नू की खेती",

    "title": "किन्नू की खेती — दूरी, सिंचाई, फल झड़न और तुड़ाई का सही समय",
    "description": "किन्नू की तुड़ाई मध्य जनवरी–मध्य फरवरी (PAU)। 6 मीटर पर एक एकड़ में 110 पौधे, सघन 6×3 मीटर पर 220। जट्टी खट्टी मूलवृंत, फल झड़न से बचाव।",
    "keywords": "किन्नू की खेती, kinnow ki kheti, kinnow farming, किन्नू की तुड़ाई कब होती है, किन्नू का पौधा कितनी दूरी पर, किन्नू में फल झड़ना, kinnow fruit drop, PAU किन्नू-1, जट्टी खट्टी, kinnow abohar, किन्नू का बाग, कीनू की खेती",

    "og_title": "किन्नू की खेती — किस्म, मूलवृंत, दूरी, सिंचाई, फल झड़न और तुड़ाई | KrashiMitra.in",
    "og_desc": "बाग़ की उम्र नर्सरी तय करती है। जट्टी खट्टी मूलवृंत, बाढ़ नहीं नपी सिंचाई, मध्य जनवरी–मध्य फरवरी क्लिपर से तुड़ाई — PAU की सलाह।",

    "hero_image": ("images/articles/kinnow-ki-kheti.webp",
                   "टहनी पर लटका पका हुआ नारंगी किन्नू, पीछे हरी घास",
                   "टहनी पर लगा पका किन्नू — सुनहरा नारंगी छिलका तुड़ाई के लिए तैयार फल की पहचान है।"),

    "headline": "किन्नू की खेती — किस्में, मूलवृंत, रोपाई की दूरी, सिंचाई, फल छँटाई, फल झड़न, सिल्ला-लीफ़ माइनर, तुड़ाई और भंडारण",
    "headline_en": "Kinnow Mandarin Farming — Varieties, Rootstock, Spacing, Irrigation, Fruit Thinning, Fruit Drop, Psylla, Harvest and Storage",
    "schema_desc": "किन्नू की खेती की पूरी जानकारी: मौसम और ज़मीन, किन्नू-PAU किन्नू-1-डेज़ी-डब्ल्यू मरकॉट किस्में, जट्टी खट्टी और करिज़ो मूलवृंत, रोपाई का समय, 6 मीटर और 6×3 मीटर सघन दूरी, ड्रिप सिंचाई, फल छँटाई, फल झड़न से बचाव, सिट्रस सिल्ला और लीफ़ माइनर, सिट्रस डिक्लाइन, मध्य जनवरी–मध्य फरवरी तुड़ाई, पैकिंग और भंडारण — PAU की सलाह पर आधारित।",
    "schema_keywords": ["किन्नू की खेती", "kinnow farming", "किन्नू तुड़ाई", "kinnow fruit drop", "PAU किन्नू-1"],

    "h1": "किन्नू की खेती कैसे करें",
    "h1_en": "Kinnow Farming — Varieties, Spacing, Irrigation, Fruit Drop and Harvest",
    "share_title": "किन्नू की खेती — दूरी, सिंचाई, फल झड़न और तुड़ाई का सही समय",
    "hero_excerpt": "किन्नू पंजाब का सबसे बड़ा फल है, पर बहुत से बाग़ 10–12 साल में कमज़ोर पड़ जाते हैं। ख़राब नर्सरी पौधा, बाढ़ सिंचाई और फल झड़ना इसकी तीन बड़ी वजहें हैं, और तीनों का बचाव सस्ता है।",
    "lede_h2": "किन्नू — एक नज़र में",

    "badges": [("badge-season", "🗓️ तुड़ाई: मध्य जनवरी–मध्य फरवरी"),
               ("badge-location", "📍 पंजाब, राजस्थान, हरियाणा"),
               ("badge-disease", "🍂 फल झड़न")],

    "quick_facts": [("", "🍊", "125–150 किलो", "बड़े पेड़ से फल (PAU)"),
                    ("warn", "📏", "110 पौधे", "एक एकड़ में, 6 मीटर दूरी"),
                    ("danger", "💧", "बाढ़ सिंचाई नहीं", "जड़ सड़न की जड़")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("kinnow", "किन्नू का भाव"), ("orange", "संतरे का भाव"),
                   ("ber-zizyphus-borehannu", "बेर का भाव")],

    "card": {
        "emoji": "🍊",
        "bg": "#fff7ed",
        "accent": "#f97316",
        "tag": "बागवानी · किन्नू",
        "tag_bg": "#ffedd5",
        "tag_color": "#c2410c",
        "title": "किन्नू की खेती — दूरी, सिंचाई, फल झड़न और तुड़ाई",
        "cats": "fruit",
        "keywords": "किन्नू कीनू kinnow kheti खेती बाग अबोहर abohar पंजाब PAU किन्नू-1 डेज़ी जट्टी खट्टी करिज़ो मूलवृंत दूरी सिंचाई फल झड़न सिल्ला लीफ़ माइनर तुड़ाई भंडारण",
    },

    "related": [
        (f"{SITE}/articles/nagpuri-santra-falgal", "#ea580c", "🍊", "बागवानी · संतरा",
         "नागपुरी संतरे में फल गलन"),
        (f"{SITE}/articles/ber-ki-kheti", "#65a30d", "🌳", "बागवानी · बेर",
         "बेर की खेती — किस्म, छँटाई और फल मक्खी"),
        (f"{SITE}/articles/pmksy-drip-sinchai-subsidy", "#0369a1", "💧", "योजना · ड्रिप",
         "ड्रिप सिंचाई पर सब्सिडी — PMKSY"),
        (f"{SITE}/articles/mitti-jaanch-soil-health-card", "#92400e", "🧪", "मिट्टी · जाँच",
         "मिट्टी जाँच और मृदा स्वास्थ्य कार्ड"),
        (f"{SITE}/bhav/kinnow", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "किन्नू का आज का मंडी भाव"),
        (f"{SITE}/chat", "#2e7d32", "🤖", "AI · सहायता",
         "पेड़ की फोटो भेजें — AI से पहचान"),
    ],
}
