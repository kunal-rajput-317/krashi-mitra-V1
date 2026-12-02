# -*- coding: utf-8 -*-
# Tarbooz ki kheti — watermelon (zaid crop, sown mid-January to March).
#
# Source (checked 1 Dec 2026): PAU Package of Practices for Cultivation of
# Vegetables (pp_veg.pdf), chapter "3. WATERMELON" and the cucurbit plant
# protection table:
#   • warm, preferably dry, sunny season; susceptible to frost; excess humidity
#     promotes disease and pests; dry weather during fruit development for
#     sweetness; 35–40 °C during fruit development; cool nights and warm days
#     ideal for sugar; growth around 30–35 °C; germination 18–25 °C.
#   • well-drained loam; light soils that warm quickly give early crops; heavy
#     soils give more vine and late fruit; soil must not crack in summer or
#     waterlog in the rains; pH 6.0–7.0; slightly tolerant of medium salts.
#   • Sugar Baby: small-medium fruit, dark green skin, deep red sweet flesh,
#     9–10 % TSS, 72 quintals from an acre.
#   • sowing mid-January to March; November–December under protection.
#   • seed for one acre: 1.5 kg (small-seeded) or 2.0 kg (large-seeded).
#   • beds 2.5–3.0 m wide, seed on both sides, 60 cm between plants.
#   • irrigate weekly early, then every 9–13 days, longer intervals towards
#     maturity, 7–9 irrigations in all.
#   • ready 95–120 days after sowing; maturity signs: tendril dries, ground
#     spot turns yellow, dull sound when thumped.
#   • red pumpkin beetle at germination (severe attack can destroy the crop;
#     November sowing avoids it); aphids Feb–March spread viruses, weeds on
#     bunds are their reservoir, heavy nitrogen raises aphid numbers; whitefly;
#     PAU neem extract as an option.
# Arka Manik is named only as an ICAR-IIHR watermelon variety, with no claims.
# No pesticide or fertiliser dose (LEGAL_RULES §2). No price; /bhav/water-melon.

SITE = "https://krashimitra.in"

BODY = r"""
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📖</span>
      <h2>भूमिका</h2>
    </div>
    <p>
      <strong>तरबूज</strong> गर्मी की सबसे कमाऊ ज़ायद फ़सलों में है, और उत्तर भारत में इसकी बुवाई <strong>मध्य जनवरी से मार्च</strong>
      के बीच होती है। पंजाब कृषि विश्वविद्यालय (PAU) के अनुसार फ़सल बुवाई के <strong>95–120 दिन में</strong> तैयार होती है, और शुगर बेबी
      किस्म से <strong>एक एकड़ से लगभग 72 क्विंटल</strong> फल मिल सकता है।
    </p>
    <p>
      तरबूज का भाव उसकी मिठास पर टिका है, और मिठास मौसम और सिंचाई से बनती है। PAU के अनुसार फल बढ़ने के समय <strong>सूखा, गर्म
      मौसम</strong> और <strong>ठंडी रातें व गर्म दिन</strong> मिठास के लिए सबसे अच्छे हैं। इसलिए बुवाई का सही समय और पकने के पास कम पानी,
      ये दो बातें कमाई तय करती हैं। इस लेख में मौसम, मिट्टी, किस्म, बुवाई, सिंचाई, पके तरबूज की पहचान और कीटों तक सब कुछ है।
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
      <h2>तरबूज के लिए मौसम — गर्मी, धूप और सूखा</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>अवस्था</th><th>सही तापमान (PAU)</th></tr></thead>
      <tbody>
        <tr><td>बीज का अंकुरण</td><td>18–25°C</td></tr>
        <tr><td>बेल की बढ़वार</td><td>औसत लगभग 30–35°C; अधिकतम लगभग 40°C, न्यूनतम 20–25°C</td></tr>
        <tr><td>फल का बढ़ना</td><td>काफ़ी ऊँचा तापमान (35–40°C) और सूखा मौसम</td></tr>
        <tr><td>मिठास बनना</td><td>ठंडी रातें और गर्म दिन सबसे अच्छे; गर्म रातों में फल जल्दी पकता है</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>पाला:</strong> तरबूज पाले से जल्दी झुलसता है। इसलिए खुले खेत में बुवाई पाले का डर ख़त्म होने के बाद ही करें।</li>
      <li><strong>नमी वाला मौसम:</strong> हवा में ज़्यादा नमी से रोग और कीट बढ़ते हैं। यही वजह है कि बरसात की बजाय गर्मी की फ़सल ज़्यादा
        सफल होती है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🏜️</span>
      <h2>मिट्टी — हल्की, गर्म होने वाली और पानी न रोकने वाली</h2>
    </div>
    <ul>
      <li><strong>सबसे अच्छी:</strong> अच्छे जल निकास वाली दोमट मिट्टी, जिसका pH 6.0–7.0 हो (PAU)।</li>
      <li><strong>अगेती फ़सल के लिए हल्की मिट्टी:</strong> बलुई, हल्की ज़मीन बसंत में जल्दी गर्म होती है, इसलिए फ़सल जल्दी पकती है।
        इसी वजह से नदी किनारे की रेतीली ज़मीन पर भी तरबूज ख़ूब लगाया जाता है।</li>
      <li><strong>भारी मिट्टी:</strong> भारी ज़मीन में बेल बहुत बढ़ती है पर फल देर से पकते हैं।</li>
      <li><strong>दो चीज़ें न हों:</strong> गर्मी में मिट्टी फटे नहीं, और बारिश में पानी न रुके।</li>
      <li><strong>हल्का खारापन:</strong> PAU के अनुसार तरबूज मध्यम खारेपन को थोड़ा बेहतर सह लेता है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🍉</span>
      <h2>किस्में</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>किस्म</th><th>ख़ासियत</th></tr></thead>
      <tbody>
        <tr><td><strong>शुगर बेबी</strong></td><td>PAU की सुझाई पुरानी, भरोसेमंद किस्म; छोटे से मध्यम आकार का फल, गहरा हरा छिलका, गहरा लाल और बहुत मीठा गूदा (मिठास 9–10%); एक एकड़ से लगभग 72 क्विंटल</td></tr>
        <tr><td><strong>अर्का माणिक</strong></td><td>ICAR-भारतीय बागवानी अनुसंधान संस्थान (IIHR), बेंगलुरु की किस्म</td></tr>
        <tr><td><strong>निजी हाइब्रिड</strong></td><td>बाज़ार में बहुत से हाइब्रिड मिलते हैं; बीज हर साल नया लेना पड़ता है</td></tr>
      </tbody>
    </table>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>किस्म मंडी देखकर चुनें।</strong> कुछ मंडियों में छोटा, गहरे हरे छिलके वाला फल (शुगर बेबी जैसा) ज़्यादा बिकता है, तो कहीं बड़े,
        धारीदार फल। अपनी नज़दीकी मंडी के व्यापारी से पूछें, और बीज हमेशा बिल वाली, भरोसेमंद दुकान से लें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📅</span>
      <h2>बुवाई — समय, बीज और दूरी</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>बात</th><th>सलाह (PAU)</th></tr></thead>
      <tbody>
        <tr><td>खुले खेत में बुवाई</td><td>मध्य जनवरी से मार्च</td></tr>
        <tr><td>अगेती बुवाई</td><td>नवंबर–दिसंबर, लेकिन केवल सुरक्षा में (जैसे लो टनल)</td></tr>
        <tr><td>बीज कितना</td><td>छोटे बीज वाली किस्म में एक एकड़ में 1.5 किलो बीज; बड़े बीज वाली में 2.0 किलो</td></tr>
        <tr><td>खेत की बनावट</td><td>2.5–3.0 मीटर चौड़े बेड बनाएँ, और बेड के दोनों किनारों पर बीज बोएँ</td></tr>
        <tr><td>पौधे से पौधे की दूरी</td><td>60 सेमी</td></tr>
        <tr><td>खाद</td><td>बुवाई से पहले सड़ी गोबर की खाद; बाकी खाद कौन सी और कितनी, यह मृदा स्वास्थ्य कार्ड या KVK से तय करें</td></tr>
      </tbody>
    </table>
    <div class="tip-box tip">
      <span class="tip-icon">⛺</span>
      <div class="tip-content">
        <strong>लो टनल से अगेती फ़सल और कम कीट:</strong> PAU नवंबर–दिसंबर में सुरक्षा के नीचे बुवाई की अनुमति देता है, और यह भी बताता है
        कि <strong>नवंबर की बुवाई लाल कद्दू भृंग (रेड पंपकिन बीटल) के नुकसान से बचाती है</strong>। अगेती फ़सल मंडी में सबसे पहले पहुँचती है, जब भाव
        अच्छा होता है। पॉलीथीन की लो टनल दिन में ज़्यादा गर्म हो तो सिरों से थोड़ा खोल दें।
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
      <h2>सिंचाई — पकने के पास कम पानी, ज़्यादा मिठास</h2>
    </div>
    <ul>
      <li><strong>शुरुआत में:</strong> PAU के अनुसार बढ़वार की शुरुआती अवस्था में हर हफ़्ते सिंचाई करें।</li>
      <li><strong>बाद में:</strong> हर 9–13 दिन पर।</li>
      <li><strong>पकने के पास:</strong> सिंचाई का अंतर और बढ़ा दें। फल बढ़ने के समय सूखा मौसम ही मिठास लाता है।</li>
      <li><strong>कुल सिंचाई:</strong> पूरी फ़सल में लगभग 7–9।</li>
      <li><strong>फल गीला न हो:</strong> पानी नालियों में दें, फल पर नहीं। फल के नीचे सूखी पुआल रखने से वह गीली मिट्टी से नहीं सड़ता।</li>
      <li><strong>ड्रिप:</strong> ड्रिप सिंचाई से पानी नपा-तुला मिलता है। सब्सिडी के लिए
        <a href="/articles/pmksy-drip-sinchai-subsidy">PMKSY ड्रिप सब्सिडी</a> देखें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">👂</span>
      <h2>पका तरबूज कैसे पहचानें</h2>
    </div>
    <p>
      कच्चा तरबूज तोड़ लिया तो वह बाद में नहीं पकता, और व्यापारी उसे काटकर देख लेता है। PAU के अनुसार पकने के तीन पक्के निशान हैं:
      फल के पास की <strong>लतर (टेंड्रिल) सूख जाती है</strong>, ज़मीन से लगे हिस्से का <strong>धब्बा पीला</strong> हो जाता है, और ठोकने पर
      <strong>धीमी, भारी (धप्प) आवाज़</strong> आती है।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>निशान</th><th>✅ पका तरबूज</th><th>❌ कच्चा तरबूज</th></tr>
      </thead>
      <tbody>
        <tr><td>फल के पास की लतर</td><td class="healthy">सूखी, भूरी</td><td class="diseased">हरी, ताज़ी</td></tr>
        <tr><td>ज़मीन से लगा धब्बा</td><td class="healthy">पीला</td><td class="diseased">सफ़ेद या हल्का हरा</td></tr>
        <tr><td>ठोकने पर आवाज़</td><td class="healthy">धीमी, भारी (धप्प)</td><td class="diseased">तेज़, खनकती</td></tr>
        <tr><td>बुवाई से दिन</td><td class="healthy">किस्म के अनुसार 95–120 दिन</td><td class="diseased">इससे काफ़ी पहले</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>तुड़ाई:</strong> फल को डंठल सहित चाकू से काटें, खींचें नहीं।</li>
      <li><strong>ढुलाई:</strong> फलों को छाँव में रखें और गाड़ी में पुआल बिछाकर भरें; चोट लगा तरबूज जल्दी ख़राब होता है।</li>
      <li><strong>भाव:</strong> तरबूज का भाव मौसम के साथ तेज़ी से बदलता है; अगेती फ़सल का भाव आम तौर पर ऊँचा रहता है। आज का भाव
        <a href="/bhav/water-melon">तरबूज का मंडी भाव</a> पर देखें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🐞</span>
      <h2>कीट — लाल कद्दू भृंग, माहू और सफ़ेद मक्खी</h2>
    </div>
    <ul>
      <li><strong>लाल कद्दू भृंग (रेड पंपकिन बीटल):</strong> अंकुरण के बाद छोटे पौधों की पत्तियाँ खाता है। PAU के अनुसार भारी हमले में
        पूरी फ़सल नष्ट हो सकती है। नवंबर में सुरक्षा के नीचे बुवाई इससे बचाती है, और खुले खेत में अंकुरण के बाद रोज़ निगरानी करें।</li>
      <li><strong>माहू (एफ़िड):</strong> फरवरी–मार्च में नुकसान करता है और <strong>वायरस रोग फैलाता है</strong>। PAU के अनुसार मेड़, ख़ाली
        ज़मीन, सड़क किनारे और नालियों के खरपतवार माहू का घर हैं; इन्हें साफ़ रखें।</li>
      <li><strong>नाइट्रोजन ज़्यादा न दें:</strong> PAU बताता है कि ज़्यादा नाइट्रोजन वाली फ़सल पर माहू ज़्यादा पलता है। खाद मृदा स्वास्थ्य
        कार्ड के हिसाब से ही दें।</li>
      <li><strong>सफ़ेद मक्खी:</strong> पत्तियों का रस चूसकर उपज घटाती है। मुख्य फ़सल और आसपास की दूसरी फ़सलों पर लगातार नज़र रखें;
        PAU नीम आधारित उपाय को भी विकल्प बताता है।</li>
      <li><strong>वायरस वाला पौधा:</strong> जिस पौधे की पत्तियाँ चितकबरी, सिकुड़ी हों, उसे उखाड़कर दूर नष्ट करें।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        किसी कीट या रोग के लिए दवा की ज़रूरत हो, तो कौन सी दवा, कितनी मात्रा और कब छिड़कें, यह दवा के पैक पर छपे लेबल से लें या अपने
        KVK / कृषि विभाग से पूछें। फूल के समय छिड़काव से परागण करने वाली मधुमक्खियाँ मरती हैं, और फल तोड़ने से पहले लेबल पर लिखी
        प्रतीक्षा अवधि का पालन ज़रूर करें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚫</span>
      <h2>ये गलतियाँ कभी न करें</h2>
    </div>
    <ul>
      <li><strong>पाले के डर में खुले खेत में बुवाई</strong> — पाला छोटे पौधे झुलसा देता है; अगेती चाहिए तो लो टनल लें।</li>
      <li><strong>पकने के पास भरपूर पानी</strong> — फल की मिठास घटती है; पकने के पास सिंचाई का अंतर बढ़ाएँ।</li>
      <li><strong>फल पर पानी लगने देना</strong> — गीली मिट्टी से सटा फल सड़ता है; नीचे सूखी पुआल रखें।</li>
      <li><strong>कच्चा फल तोड़ना</strong> — तरबूज तोड़ने के बाद नहीं पकता; तीनों निशान देखकर ही तोड़ें।</li>
      <li><strong>मेड़ों पर खरपतवार छोड़ना</strong> — यही माहू और वायरस का घर है।</li>
      <li><strong>फूल के समय छिड़काव</strong> — मधुमक्खियाँ मरती हैं और फल कम बनते हैं।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>तरबूज का कैलेंडर (उत्तर भारत, जनवरी–फरवरी बुवाई)</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>नवंबर–दिसंबर</td><td>अगेती फ़सल के लिए लो टनल में बुवाई; खुले खेत के लिए बीज और खेत तैयार करें</td></tr>
        <tr><td>मध्य जनवरी–मार्च</td><td>गोबर की खाद, 2.5–3.0 मीटर के बेड; दोनों किनारों पर 60 सेमी पर बुवाई; अंकुरण के बाद लाल कद्दू भृंग पर रोज़ नज़र</td></tr>
        <tr><td>फरवरी–मार्च</td><td>हर हफ़्ते सिंचाई; माहू की निगरानी, मेड़ के खरपतवार साफ़</td></tr>
        <tr><td>मार्च–अप्रैल</td><td>बेल फैलना, फूल और फल; सिंचाई हर 9–13 दिन; फल के नीचे पुआल</td></tr>
        <tr><td>अप्रैल–मई</td><td>पकने के पास सिंचाई कम; पकने के तीन निशान देखकर तुड़ाई (बुवाई के 95–120 दिन बाद)</td></tr>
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
      पहली बात: <strong>पाला जाने के बाद मध्य जनवरी–मार्च में बुवाई</strong> करें, या अगेती के लिए लो टनल लें। दूसरी बात:
      <strong>पकने के पास पानी घटाएँ</strong>, क्योंकि मिठास सूखे मौसम से आती है। तीसरी बात: <strong>सूखी लतर, पीला धब्बा और धप्प की आवाज़</strong>,
      ये तीनों निशान मिलें तभी तोड़ें।
    </p>
    <p><strong>तरबूज में भाव मिठास का है — और मिठास सही समय, कम पानी और पके फल से आती है।</strong></p>
  </section>
"""

FAQS = [
    ("तरबूज कितने दिन में तैयार होता है?",
     "PAU के अनुसार तरबूज बुवाई के <strong>95–120 दिन में</strong> तैयार होता है, किस्म के अनुसार। हल्की, जल्दी गर्म होने वाली मिट्टी में फ़सल कुछ पहले पकती है, जबकि भारी मिट्टी में बेल ज़्यादा बढ़ती है और फल देर से पकते हैं।"),
    ("तरबूज की बुवाई कब करें?",
     "उत्तर भारत में खुले खेत में तरबूज की बुवाई <strong>मध्य जनवरी से मार्च</strong> तक होती है (PAU)। अगेती फ़सल के लिए नवंबर–दिसंबर में बुवाई केवल सुरक्षा (जैसे लो टनल) के नीचे करें, क्योंकि तरबूज पाले से झुलस जाता है।"),
    ("एक एकड़ में तरबूज का कितना बीज लगता है?",
     "PAU के अनुसार छोटे बीज वाली किस्म में <strong>एक एकड़ में 1.5 किलो बीज</strong> और बड़े बीज वाली किस्म में 2.0 किलो बीज लगता है। बीज 2.5–3.0 मीटर चौड़े बेड के दोनों किनारों पर 60 सेमी की दूरी पर बोएँ।"),
    ("पका हुआ तरबूज कैसे पहचानें?",
     "पके तरबूज के <strong>तीन निशान</strong> हैं (PAU): फल के पास की लतर सूख जाती है, ज़मीन से लगा धब्बा पीला हो जाता है, और ठोकने पर धीमी, भारी आवाज़ आती है। तरबूज तोड़ने के बाद नहीं पकता, इसलिए तीनों निशान देखकर ही तोड़ें।"),
    ("तरबूज को मीठा कैसे बनाएँ?",
     "तरबूज की मिठास के लिए <strong>फल बढ़ने के समय सूखा, गर्म मौसम और पकने के पास कम पानी</strong> ज़रूरी है (PAU)। ठंडी रातें और गर्म दिन मिठास बढ़ाते हैं। पकने के पास सिंचाई का अंतर बढ़ाएँ, और फल को पूरा पकने पर ही तोड़ें।"),
    ("तरबूज में कितनी बार पानी दें?",
     "PAU के अनुसार शुरुआत में <strong>हर हफ़्ते</strong>, फिर हर 9–13 दिन पर सिंचाई करें, और पकने के पास अंतर और बढ़ा दें। पूरी फ़सल में लगभग 7–9 सिंचाइयाँ लगती हैं। पानी नालियों में दें, फल पर नहीं।"),
    ("तरबूज की अच्छी किस्म कौन सी है?",
     "<strong>शुगर बेबी</strong> PAU की सुझाई भरोसेमंद किस्म है: गहरा हरा छिलका, गहरा लाल और बहुत मीठा गूदा, और एक एकड़ से लगभग 72 क्विंटल उपज। ICAR-IIHR की अर्का माणिक और कई निजी हाइब्रिड भी चलते हैं। अपनी मंडी की माँग देखकर किस्म चुनें।"),
]

ARTICLE = {
    "slug": "tarbooz-ki-kheti",
    "date": "2026-12-01",
    "date_label": "दिसंबर 2026",
    "read_time": 9,
    "word_count": 2100,
    "lang": "hi",

    "section": "बागवानी",
    "cat_label": "फल",
    "cat_query": "fruit",
    "breadcrumb_leaf": "तरबूज की खेती",

    "title": "तरबूज की खेती — बुवाई का समय, बीज, दूरी और पके तरबूज की पहचान",
    "description": "तरबूज बुवाई के 95–120 दिन में तैयार (PAU)। बुवाई मध्य जनवरी–मार्च, एक एकड़ में 1.5–2 किलो बीज, 60 सेमी दूरी; शुगर बेबी से 72 क्विंटल तक।",
    "keywords": "तरबूज की खेती, tarbooj ki kheti, tarbuj ki kheti, watermelon farming hindi, तरबूज की बुवाई कब करें, तरबूज का बीज एक एकड़ में कितना, शुगर बेबी तरबूज, पका तरबूज कैसे पहचाने, तरबूज कितने दिन में तैयार होता है, ज़ायद फसल तरबूज",

    "og_title": "तरबूज की खेती — बुवाई, बीज, दूरी, सिंचाई और पके फल की पहचान | KrashiMitra.in",
    "og_desc": "मिठास मौसम और पानी से बनती है। मध्य जनवरी–मार्च बुवाई, पकने के पास कम पानी, और पकने के तीन निशान — PAU की सलाह।",

    "hero_image": ("images/articles/tarbooz-ki-kheti.webp",
                   "बेल पर सूखी पत्तियों के बीच बढ़ता धारीदार हरा तरबूज",
                   "येरकौड (सेलम, तमिलनाडु) में बेल पर बढ़ता एक तरबूज।"),

    "headline": "तरबूज की खेती — मौसम, मिट्टी, किस्में, बुवाई का समय, बीज, बेड और दूरी, सिंचाई, पके फल की पहचान और कीट",
    "headline_en": "Watermelon Farming — Climate, Soil, Varieties, Sowing Time, Seed, Bed Spacing, Irrigation, Ripeness Signs and Pests",
    "schema_desc": "तरबूज की खेती की पूरी जानकारी: तापमान और मिट्टी, शुगर बेबी किस्म, मध्य जनवरी–मार्च बुवाई और लो टनल में अगेती बुवाई, बीज, 2.5–3 मीटर बेड पर 60 सेमी दूरी, सिंचाई और मिठास, पके तरबूज के तीन निशान, लाल कद्दू भृंग, माहू और सफ़ेद मक्खी — PAU की सलाह पर आधारित।",
    "schema_keywords": ["तरबूज की खेती", "watermelon farming India", "तरबूज बुवाई", "शुगर बेबी", "पका तरबूज पहचान"],

    "h1": "तरबूज की खेती कैसे करें",
    "h1_en": "Watermelon Farming — Sowing, Irrigation and Harvest",
    "share_title": "तरबूज की खेती — बुवाई का समय, बीज, दूरी और पके तरबूज की पहचान",
    "hero_excerpt": "तरबूज का भाव उसकी मिठास पर टिका है, और मिठास बुवाई के सही समय, पकने के पास कम पानी और पूरा पका फल तोड़ने से आती है।",
    "lede_h2": "तरबूज — एक नज़र में",

    "badges": [("badge-season", "🗓️ बुवाई: मध्य जनवरी–मार्च"),
               ("badge-location", "📍 उत्तर भारत"),
               ("badge-disease", "🐞 लाल कद्दू भृंग")],

    "quick_facts": [("", "⏱️", "95–120 दिन", "बुवाई से तुड़ाई (PAU)"),
                    ("warn", "📏", "60 सेमी", "पौधों की दूरी, 2.5–3 मीटर बेड"),
                    ("danger", "💧", "पकने पर कम पानी", "तभी मिठास")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("water-melon", "तरबूज का भाव"), ("karbuja-musk-melon", "ख़रबूजे का भाव"),
                   ("bhindi-ladies-finger", "भिंडी का भाव")],

    "card": {
        "emoji": "🍉",
        "bg": "#fef2f2",
        "accent": "#dc2626",
        "tag": "ज़ायद · तरबूज",
        "tag_bg": "#fee2e2",
        "tag_color": "#991b1b",
        "title": "तरबूज की खेती — बुवाई का समय, बीज, दूरी और पकने की पहचान",
        "cats": "fruit",
        "keywords": "तरबूज तरबूज़ tarbooj tarbuj watermelon खेती kheti ज़ायद zaid शुगर बेबी sugar baby बुवाई बीज बेड दूरी सिंचाई मिठास पका पहचान लो टनल लाल कद्दू भृंग माहू",
    },

    "related": [
        (f"{SITE}/articles/bhindi-ki-kheti", "#16a34a", "🫛", "सब्ज़ी · भिंडी",
         "भिंडी की खेती — बुवाई का समय, बीज और तुड़ाई"),
        (f"{SITE}/articles/lauki-ki-kheti", "#15803d", "🥒", "सब्ज़ी · लौकी",
         "लौकी की खेती"),
        (f"{SITE}/articles/papita-ki-kheti", "#ea580c", "🌳", "बागवानी · पपीता",
         "पपीते की खेती"),
        (f"{SITE}/articles/pmksy-drip-sinchai-subsidy", "#0369a1", "💧", "योजना · ड्रिप",
         "ड्रिप सिंचाई पर सब्सिडी — PMKSY"),
        (f"{SITE}/bhav/water-melon", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "तरबूज का आज का मंडी भाव"),
        (f"{SITE}/chat", "#2e7d32", "🤖", "AI · सहायता",
         "पत्ती की फोटो भेजें — AI से पहचान"),
    ],
}
