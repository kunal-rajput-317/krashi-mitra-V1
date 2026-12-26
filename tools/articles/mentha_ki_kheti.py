# -*- coding: utf-8 -*-
# ============================================================
# मेंथा (पिपरमिंट) की खेती — जड़ लगाने का समय, किस्में, पानी, कटाई, तेल
#
# Why this topic (22 Dec 2026): suckers go in from mid-January, so the decision
# is made now. The site had only /bhav/mentha-oil price pages, no growing guide.
#
# Sources, all read 22 Dec 2026:
#   · ICAR, Indian Horticulture, Mar–Apr 2021, "Menthol mint cultivation"
#     (CSIR-CIMAP authors): planting mid to end January, Kosi end January to
#     mid February, April transplanting possible; 2 q of 5–8 cm suckers an acre;
#     furrows 4–5 cm deep, 45 cm apart; beds 67.5 cm with two rows; no sprouted
#     suckers; paddy-straw mulch; water every 10 days to end March, then every
#     5–6 days; drip: ~25% more oil, 36% less water; harvest at flower
#     initiation, leave 6–8 cm stumps; wilt overnight; 130–150 kg oil a hectare
#     in one harvest; UP 70–75% of output; pests, root and stem rot, intercrops.
#   · CSIR-CIMAP information brochure: Kosi 90–100 days, tolerant to leaf spot,
#     rust and powdery mildew; CIM-Kranti cold tolerant; Early Mint Technology
#     cuts 20–30 days, +15–20% productivity, 20–25% less cost.
#   · Indian J. Agric. Sciences 91(5), 2021 (NDUAT, Faizabad): raised bed beat
#     ridge and flat; water-use efficiency +17.6%, net return +25.1% over flat;
#     national average 120 kg oil a hectare.
#   · Kumar et al., AgEcon Search 119409: Barabanki survey, 2010 — 113 kg oil a
#     hectare; labour 20.5%, interculture 19.7%, distillation ~12% of cost.
#     Its rupee figures are from 2010, so none is printed.
#   · CIMAP's 'Kushal' plant patent USPP16566: bred for April transplanting;
#     nursery in February; suckers multiply September–January.
# Left out: distillation hours, storage vessels and GST, for which only course
# slides or tax blogs were found; the CIMAP variety page returned 503.
# No fertiliser or pesticide amount is printed (LEGAL_RULES §2); no price or
# income is promised (LEGAL_RULES §3).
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
      <strong>मेंथा</strong> — जिसे गाँव में पिपरमिंट, जापानी पुदीना या मेंथॉल मिंट भी कहते हैं — पत्ती के लिए नहीं,
      <strong>तेल</strong> के लिए उगाई जाती है। इसी तेल से मेंथॉल निकलता है, जो दवा, बाम, टूथपेस्ट और टॉफ़ी में जाता है।
      भारत दुनिया में इसका सबसे बड़ा उत्पादक है, और ICAR की पत्रिका के अनुसार देश का लगभग <strong>70–75% मेंथा तेल अकेले
      उत्तर प्रदेश</strong> से आता है। बाराबंकी, संभल, रामपुर और बदायूं इसके जाने-माने इलाके हैं।
    </p>
    <p>
      यह फसल रबी और धान के बीच की खाली जगह भरती है, इसलिए किसान इसे "बोनस फसल" मानते हैं। पर इसमें दो बातें पहले से
      समझनी ज़रूरी हैं: <strong>पानी बहुत लगता है</strong>, और <strong>तेल का भाव हर साल ऊपर-नीचे होता है</strong>। जड़ लगाने का समय
      <strong>जनवरी के मध्य</strong> से शुरू होता है, इसलिए खेत, जड़ और पानी का फ़ैसला अभी करने का है।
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

  <!-- SHOULD YOU GROW IT -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">⚖️</span>
      <h2>मेंथा आपके खेत के लिए है या नहीं?</h2>
    </div>
    <p>जड़ खरीदने से पहले इन पाँच सवालों का जवाब दें। दो या ज़्यादा जवाब दाईं तरफ़ के हों, तो इस साल रुकना बेहतर है।</p>
    <table class="article-table">
      <thead>
        <tr><th>सवाल</th><th>✅ लगा सकते हैं</th><th>❌ रुकें</th></tr>
      </thead>
      <tbody>
        <tr><td>पानी</td><td class="healthy">अप्रैल–जून में भी अपना या पक्का साधन</td><td class="diseased">गर्मी में बोरिंग सूखती है या पानी महँगा ख़रीदना पड़ता है</td></tr>
        <tr><td>मिट्टी</td><td class="healthy">बलुई दोमट से दोमट, पानी निकलने वाली</td><td class="diseased">खारी, ऊसर, बहुत अम्लीय या पानी रुकने वाली</td></tr>
        <tr><td>तेल निकालने की टंकी</td><td class="healthy">पास में आसवन इकाई है</td><td class="diseased">कटी फसल दूर ढोनी पड़ेगी</td></tr>
        <tr><td>पिछले साल की फसल</td><td class="healthy">उस खेत में मेंथा नहीं थी</td><td class="diseased">मेंथा ही थी और जड़ सड़न आई थी</td></tr>
        <tr><td>भाव का जोखिम</td><td class="healthy">भाव गिरे तो भी घर चल जाएगा</td><td class="diseased">पूरी ज़मीन इसी एक फसल पर लगानी है</td></tr>
      </tbody>
    </table>
    <div class="tip-box info">
      <span class="tip-icon">🏭</span>
      <div class="tip-content">
        <strong>टंकी पहले, फसल बाद में:</strong> ICAR के लेख में साफ़ सलाह है कि मेंथा वहीं लगाएँ जहाँ <strong>आसवन इकाई</strong> मौजूद हो।
        जनवरी में ही टंकी वाले से बात कर लें — कटाई के दिनों में सबकी फसल एक साथ आती है और नंबर लगता है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- PLANTING TIME -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>मेंथा कब लगाएँ — तीन रास्ते</h2>
    </div>
    <p>
      सही समय इस पर निर्भर है कि आपका खेत कब खाली होता है। जिस खेत में गेहूँ खड़ा है, उसमें जनवरी की रोपाई हो ही नहीं सकती —
      उसके लिए नर्सरी वाला रास्ता है।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>खेत की हालत</th><th>तरीका</th><th>समय</th></tr>
      </thead>
      <tbody>
        <tr><td>खाली, या तोरिया / अगेती आलू के बाद</td><td>जड़ (सकर) सीधे खेत में</td><td class="healthy"><strong>जनवरी का मध्य से आख़िर</strong> — सबसे अच्छा समय</td></tr>
        <tr><td>आलू के बाद, किस्म कोसी</td><td>जड़ (सकर) सीधे खेत में</td><td>जनवरी का आख़िर से <strong>फ़रवरी का मध्य</strong></td></tr>
        <tr><td>गेहूँ, चना या धनिया के बाद</td><td>फ़रवरी में नर्सरी, फिर पौध की रोपाई</td><td><strong>अप्रैल</strong> — खेत खाली होते ही</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>अप्रैल वाली फसल के लिए सही किस्म:</strong> सीमैप ने <strong>कुशल</strong> किस्म ख़ास देर की रोपाई के लिए निकाली थी; अप्रैल की रोपाई के परीक्षणों में वह कोसी से आगे रही।</li>
      <li><strong>देर का नुकसान:</strong> अप्रैल की रोपाई जुलाई तक खिंचती है, यानी कटाई बरसात में फँस सकती है। रोपाई में हर दिन की देर यह ख़तरा बढ़ाती है।</li>
      <li><strong>फसल चक्र:</strong> मेंथा–आलू, मेंथा–तोरिया, मेंथा–बासमती और मेंथा–मक्का–आलू आज़माए हुए चक्र हैं।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- VARIETIES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌱</span>
      <h2>मेंथा की उन्नत किस्में</h2>
    </div>
    <p>
      देश में मेंथा का ज़्यादातर इलाका लखनऊ के <strong>सीमैप (CSIR-CIMAP)</strong> की किस्मों का है। नीचे की ख़ूबियाँ सीमैप और ICAR के
      प्रकाशनों से हैं।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>किस्म</th><th>ख़ास बात</th><th>किसके लिए</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>कोसी</strong></td><td>जल्दी तैयार — 90–100 दिन; पत्ती धब्बा, रतुआ और चूर्णी फफूंद सहने वाली; तेल में लगभग 75–78% मेंथॉल</td><td>आलू के बाद, जिसे धान से पहले खेत चाहिए</td></tr>
        <tr><td><strong>सिम-क्रांति</strong></td><td class="healthy">ठंड और पाला सहती है; गर्मी की फसल में अच्छी किस्मों से 10–12% ज़्यादा तेल</td><td>जनवरी की रोपाई</td></tr>
        <tr><td><strong>सिम-सरयू</strong></td><td>घनी बढ़वार, पत्ती कम झड़ती है; पकते समय अचानक बारिश सह लेती है; 78–80% मेंथॉल</td><td>जहाँ जून में बारिश जल्दी आती है</td></tr>
        <tr><td><strong>कुशल</strong></td><td>अप्रैल की रोपाई में भी जल्दी जमती है; जड़ बनते समय पानी भरना कुछ सहती है</td><td>गेहूँ के बाद</td></tr>
      </tbody>
    </table>
    <p>
      सीमैप ने 2020 में <strong>सिम-उन्नति</strong> भी जारी की है। आपके ज़िले में कौन सी किस्म की शुद्ध जड़ मिल रही है, यह सीमैप या अपने
      <strong>KVK</strong> से पूछें, और जड़ जिस खेत से ले रहे हैं उसे
      एक बार खुद देख लें।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- PLANTING METHOD -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">👨‍🌾</span>
      <h2>जड़ (सकर) लगाने का सही तरीका</h2>
    </div>
    <ol>
      <li><strong>जड़ चुनें:</strong> ताज़ी खुदी, रसीली, सफ़ेद जड़ लें। काली, सूखी या सड़ी जड़ अलग कर दें। जिस खेत में जड़ सड़न रही हो, वहाँ की जड़ कभी न लें।</li>
      <li><strong>अंकुरित जड़ न लगाएँ:</strong> जिस जड़ में पहले से कल्ले फूट चुके हों, वह ज़्यादातर मर जाती है।</li>
      <li><strong>मात्रा:</strong> एक एकड़ में लगभग <strong>2 क्विंटल</strong> ताज़ी जड़ काफ़ी है, <strong>5–8 से.मी.</strong> के टुकड़ों में कटी हुई।</li>
      <li><strong>कूँड़ बनाएँ:</strong> <strong>45 से.मी.</strong> की दूरी पर <strong>4–5 से.मी.</strong> गहरी कूँड़ में टुकड़े सिरे से सिरा मिलाकर बिछाएँ और हल्का पाटा लगाकर ढक दें।</li>
      <li><strong>तुरंत हल्का पानी:</strong> रोपाई के बाद हल्की सिंचाई करें। खेत में पानी खड़ा न रहे।</li>
      <li><strong>पुआल बिछाएँ:</strong> धान का पुआल बिछाने से नमी रुकती है और घास कम उगती है। पुआल घर का हो तो यह मुफ़्त का उपाय है।</li>
    </ol>
    <h3>मेड़ या उठी क्यारी — सपाट खेत से बेहतर</h3>
    <p>
      ज़्यादातर किसान सपाट खेत में लगाते हैं, पर शोध कुछ और कहता है। फ़ैज़ाबाद (उत्तर प्रदेश) के कृषि विश्वविद्यालय के परीक्षण में
      <strong>उठी क्यारी</strong> पर लगी मेंथा ने सपाट खेत के मुकाबले पानी का <strong>17.6% बेहतर इस्तेमाल</strong> किया और शुद्ध आमदनी लगभग
      <strong>25% ज़्यादा</strong> रही। यह एक परीक्षण का नतीजा है, हर खेत का वादा नहीं। लगभग <strong>67.5 से.मी.</strong> चौड़ी क्यारी पर दो कतारें लगाएँ।
    </p>
    <div class="tip-box tip">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>अगेती मिंट तकनीक:</strong> सीमैप के अनुसार उसकी "अर्ली मिंट टेक्नोलॉजी" से फसल <strong>20–30 दिन पहले</strong> कट सकती है, उपज
        15–20% बढ़ सकती है और लागत 20–25% घट सकती है। जल्दी कटाई का सबसे बड़ा फ़ायदा यह है कि फसल बरसात से पहले निकल जाती है।
        पूरा तरीका सीमैप या KVK के प्रशिक्षण में सीखें।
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

  <!-- WATER -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">💧</span>
      <h2>सिंचाई — सबसे बड़ा ख़र्च, सबसे बड़ी चूक</h2>
    </div>
    <p>
      मेंथा की जड़ ऊपर-ऊपर रहती है, इसलिए उसे <strong>थोड़ा-थोड़ा पर बार-बार</strong> पानी चाहिए। पानी की कमी से पत्ती घटती है और तेल भी।
    </p>
    <table class="article-table">
      <thead><tr><th>समय</th><th>कितने दिन पर पानी</th></tr></thead>
      <tbody>
        <tr><td>रोपाई से मार्च के आख़िर तक</td><td>लगभग हर <strong>10 दिन</strong> पर, हल्का</td></tr>
        <tr><td>अप्रैल से बरसात आने तक</td><td>हर <strong>5–6 दिन</strong> पर, हल्का</td></tr>
        <tr><td>बरसात में</td><td>ज़रूरत देखकर; पानी की निकासी पहले से बना लें</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>हिसाब लगा लें:</strong> अप्रैल से जून के मध्य तक ही 12–15 पानी पड़ सकते हैं। डीज़ल से सिंचाई है तो यह ख़र्च जड़ ख़रीदने से पहले जोड़ें।</li>
      <li><strong>ड्रिप से बचत:</strong> ICAR के लेख के अनुसार ड्रिप से <strong>36% पानी बचा</strong> और तेल लगभग <strong>25% ज़्यादा</strong> मिला। सरकारी मदद की जानकारी <a href="/articles/pmksy-drip-sinchai-subsidy">ड्रिप सिंचाई सब्सिडी</a> में है।</li>
      <li><strong>भूजल का ध्यान:</strong> जहाँ जलस्तर तेज़ी से गिर रहा है, वहाँ हर साल पूरे रकबे में मेंथा लगाना आगे चलकर अपनी ही बोरिंग पर भारी पड़ता है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- NUTRITION AND WEEDS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌿</span>
      <h2>खाद, निराई और सहफसल</h2>
    </div>
    <ul>
      <li><strong>गोबर की खाद:</strong> मेंथा सड़ी गोबर की खाद पर बहुत अच्छा जवाब देती है। रोपाई से पहले, आख़िरी जुताई में मिलाएँ। कच्चा गोबर न डालें, उससे दीमक आती है।</li>
      <li><strong>नाइट्रोजन एक बार में नहीं:</strong> फॉस्फोरस पूरा रोपाई पर, और नाइट्रोजन बाँटकर — कुछ रोपाई पर, कुछ लगभग <strong>40 दिन</strong> बाद, बाकी पहली कटाई के बाद।</li>
      <li><strong>कितनी खाद:</strong> कितनी खाद डालनी है, यह अपने खेत के मृदा स्वास्थ्य कार्ड (Soil Health Card) की सिफ़ारिश से तय करें, या अपने KVK / कृषि विभाग से पूछें। जाँच का तरीका <a href="/articles/mitti-jaanch-soil-health-card">मिट्टी जाँच</a> में देखें।</li>
      <li><strong>निराई शुरू में ही:</strong> शुरुआती हफ़्तों में मेंथा धीरे बढ़ती है और घास उसे दबा लेती है। कतारों के बीच व्हील हो (पहिए वाली खुरपी) चलाएँ। घास फसल के साथ टंकी में गई, तो तेल की गुणवत्ता गिरती है।</li>
      <li><strong>प्याज़ के साथ:</strong> मेंथा की दो कतारों के बीच प्याज़ की एक कतार, दोनों जनवरी के दूसरे पखवाड़े में।</li>
      <li><strong>गन्ने के साथ:</strong> फ़रवरी के पहले पखवाड़े में गन्ने की दो कतारों के बीच मेंथा की एक कतार; इसमें मेंथा की एक ही कटाई लें।</li>
      <li><strong>सूरजमुखी के साथ:</strong> जनवरी के आख़िर में सूरजमुखी की चौड़ी कतारों के बीच मेंथा की दो कतारें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- PESTS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🐛</span>
      <h2>कीट और रोग — पहचान और बिना दवा का बचाव</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>समस्या</th><th>पहचान</th><th>पहले यह करें</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>जड़ और तना सड़न</strong></td><td class="diseased">भूरे धब्बे जो काले होकर फैलते हैं; पत्ती मुरझाकर पौधा मरता है</td><td>रोगी पौधा उखाड़कर नष्ट करें; साफ़ खेत की जड़ लें; उसी खेत में हर साल मेंथा न लगाएँ</td></tr>
        <tr><td><strong>बालदार सूँडी</strong></td><td class="diseased">छोटी सूँडियाँ झुंड में पत्ती खाती हैं, फिर खेत-दर-खेत फैलती हैं</td><td>झुंड वाली पत्तियाँ तोड़कर ज़मीन में दबा दें; पतंगों के लिए प्रकाश जाल लगाएँ</td></tr>
        <tr><td><strong>दीमक</strong></td><td class="diseased">ज़मीन के नीचे जड़ और तना खाती है; पौधा सूखता है</td><td>सिर्फ़ सड़ी खाद डालें; खेत में नमी बनाए रखें</td></tr>
        <tr><td><strong>कटुआ कीट</strong></td><td class="diseased">छोटे पौधे ज़मीन की सतह से कटे मिलते हैं</td><td>सूँडी दिन में पौधे की जड़ के पास छिपती है — मिट्टी हटाकर ढूँढें और नष्ट करें</td></tr>
        <tr><td><strong>फुदका और सफ़ेद मक्खी</strong></td><td class="diseased">रस चूसते हैं; बढ़वार और तेल दोनों घटते हैं</td><td>पत्ती के नीचे की तरफ़ हर हफ़्ते देखें</td></tr>
      </tbody>
    </table>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        बचाव के बाद भी नुकसान बढ़े, तो कौन सी दवा और कब, यह अपने <strong>KVK / कृषि विभाग</strong> से पूछें। मात्रा और छिड़काव का तरीका दवा के पैक पर छपे
        लेबल से लें, या अपने KVK / कृषि विभाग से पूछें। मेंथा का तेल दवा और खाने की चीज़ों में जाता है, इसलिए कटाई से पहले लेबल पर लिखे इंतज़ार के दिन ज़रूर पूरे करें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- HARVEST -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">✂️</span>
      <h2>कटाई और तेल निकालना</h2>
    </div>
    <p>पूरे सीज़न की कमाई इन्हीं कुछ दिनों में बनती या बिगड़ती है, क्योंकि तेल पत्ती में होता है — पत्ती झड़ी तो तेल गया।</p>
    <ul>
      <li><strong>कब काटें:</strong> जब फूल आने <strong>शुरू</strong> हों। नीचे की पत्तियाँ पीली होकर झड़ने लगें, तो फूल का इंतज़ार न करें, पहले काट लें।</li>
      <li><strong>कितने दिन में:</strong> कोसी जैसी जल्दी तैयार होने वाली किस्म 90–100 दिन में; ठंड में लगाई फसल को ज़्यादा दिन लगते हैं। दिन गिनने से बेहतर है फूल और नीचे की पत्ती देखना।</li>
      <li><strong>ठूँठ छोड़ें:</strong> ज़मीन से <strong>6–8 से.मी.</strong> ऊपर से काटें, तभी दूसरी फसल अच्छी फूटती है।</li>
      <li><strong>दो कटाई:</strong> पहली <strong>जून</strong> में, दूसरी <strong>सितंबर</strong> में हो सकती है। धान लगाना हो तो एक ही कटाई लें।</li>
      <li><strong>मौसम देखकर:</strong> कटाई के लिए धूप वाले सूखे दिन चुनें। बारिश का अनुमान हो तो पहले काटें या रुकें, कटी फसल भीगने न दें।</li>
      <li><strong>रात भर मुरझाने दें:</strong> कटी फसल एक रात खेत में मुरझाए, फिर टंकी में जाए। इससे टंकी में ज़्यादा माल आता है और ईंधन बचता है। कई दिन का ढेर न लगाएँ — गर्मी से तेल उड़ता है।</li>
    </ul>
    <h3>कितना तेल मिलेगा?</h3>
    <table class="article-table">
      <thead>
        <tr><th>आँकड़ा कहाँ का है</th><th>एक हेक्टेयर में तेल</th><th>एक एकड़ में लगभग</th></tr>
      </thead>
      <tbody>
        <tr><td>अच्छे प्रबंधन में, एक कटाई (ICAR लेख)</td><td>130–150 किलो</td><td>53–61 किलो</td></tr>
        <tr><td>देश का औसत</td><td>120 किलो</td><td>49 किलो</td></tr>
        <tr><td>बाराबंकी के किसानों का सर्वे (2010)</td><td>113 किलो</td><td>46 किलो</td></tr>
      </tbody>
    </table>
    <p>
      अपना हिसाब <strong>एक एकड़ में 45–50 किलो</strong> तेल मानकर बनाएँ, 60 मानकर नहीं। जो ऊपर मिले, वह बोनस है।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- MONEY -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">💰</span>
      <h2>लागत, भाव और बिक्री</h2>
    </div>
    <p>
      बाराबंकी के उसी सर्वे में चलने वाली लागत का लगभग <strong>20% मज़दूरी</strong>, लगभग <strong>20% निराई-गुड़ाई</strong> और लगभग
      <strong>12% तेल निकलवाई</strong> में गया। रुपये के आँकड़े पुराने हैं, इसलिए यहाँ नहीं दिए — अपने गाँव के आज के रेट से जोड़ें।
    </p>
    <ul>
      <li><strong>भाव क्यों हिलता है:</strong> कारख़ाने में बना सस्ता सिंथेटिक मेंथॉल, निर्यात की माँग और यूपी का रकबा — तीनों तेल के भाव पर असर डालते हैं। मेंथा तेल पर कोई सरकारी MSP नहीं है।</li>
      <li><strong>आज का भाव:</strong> <a href="/bhav/mentha-oil">मेंथा तेल का मंडी भाव</a> और <a href="/bhav/mentha-oil/uttar-pradesh/barabanki">बाराबंकी का मेंथा भाव</a> देखें। ये अनुमानित भाव हैं; असली भाव तेल की गुणवत्ता और ख़रीदार पर निर्भर है।</li>
      <li><strong>साफ़ तेल:</strong> तेल में पानी या घास-फूस न रहे। अलग किस्म का तेल आपस में न मिलाएँ — ख़रीदार मेंथॉल की मात्रा देखकर भाव लगाता है।</li>
      <li><strong>रसीद लें:</strong> तौल और भाव की पर्ची हर बार लें, चाहे ख़रीदार पहचान का हो।</li>
      <li><strong>मिलकर बेचें:</strong> गाँव के कई किसान साथ हों तो टंकी का नंबर और भाव, दोनों पर बात बनती है — <a href="/articles/fpo-kisan-utpadak-sangathan">FPO कैसे बनता है</a>।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        <strong>पूरी ज़मीन एक साथ न लगाएँ।</strong> पहली बार लगा रहे हैं तो छोटे हिस्से से शुरू करें। यह लेख सामान्य जानकारी है —
        उपज या कमाई का कोई वादा नहीं, और भाव आगे क्या होगा, यह कोई पक्का नहीं बता सकता।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- MISTAKES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚫</span>
      <h2>ये गलतियाँ न करें</h2>
    </div>
    <ul>
      <li><strong>अंकुरित या सूखी जड़ लगाना</strong> — खेत में जगह-जगह ख़ाली पट्टी रह जाती है।</li>
      <li><strong>हर साल उसी खेत में मेंथा</strong> — जड़ और तना सड़न जमती जाती है।</li>
      <li><strong>पूरी यूरिया एक बार में देना</strong> — बार-बार की सिंचाई में खाद बह जाती है।</li>
      <li><strong>शुरू की निराई टालना</strong> — बाद में घास निकालना महँगा और मुश्किल है।</li>
      <li><strong>ज़्यादा वज़न के लालच में देर से काटना</strong> — पत्ती झड़ती है और बारिश का ख़तरा बढ़ता है।</li>
      <li><strong>टंकी की बात कटाई के दिन करना</strong> — कटी फसल पड़ी रहती है और तेल घटता है।</li>
      <li><strong>पिछले साल का भाव देखकर रकबा बढ़ाना</strong> — सब यही करते हैं, और अगले साल भाव गिर सकता है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📅</span>
      <h2>मेंथा का कैलेंडर</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>दिसंबर का आख़िर</td><td>मिट्टी जाँच, शुद्ध जड़ और आसवन इकाई की बात पक्की करें</td></tr>
        <tr><td>जनवरी का मध्य – फ़रवरी का मध्य</td><td>जड़ की सीधी रोपाई, हल्का पानी, पुआल; गोबर की खाद और फॉस्फोरस <em>(मात्रा: मृदा स्वास्थ्य कार्ड / पैक का लेबल / KVK के अनुसार)</em></td></tr>
        <tr><td>फ़रवरी</td><td>गेहूँ के बाद लगानी हो तो नर्सरी तैयार करें</td></tr>
        <tr><td>फ़रवरी – मार्च</td><td>निराई; हर 10 दिन पर हल्का पानी; लगभग 40 दिन पर नाइट्रोजन की दूसरी किस्त</td></tr>
        <tr><td>अप्रैल</td><td>गेहूँ के बाद पौध की रोपाई; बाकी खेतों में पानी हर 5–6 दिन पर</td></tr>
        <tr><td>मई</td><td>सूँडी, फुदका और सड़न की निगरानी; टंकी का नंबर पक्का करें</td></tr>
        <tr><td>जून</td><td>फूल आते ही पहली कटाई, रात भर मुरझाना, आसवन</td></tr>
        <tr><td>सितंबर</td><td>दूसरी कटाई, अगर खेत में धान नहीं लगाया</td></tr>
        <tr><td>सितंबर – जनवरी</td><td>छोटे टुकड़े में अगले साल के लिए जड़ तैयार करें</td></tr>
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
      मेंथा तीन-चार महीने की नकदी फसल है, पर बिना तैयारी के नहीं। <strong>पहली बात</strong> — पानी और आसवन इकाई पक्की हो, तभी जड़ ख़रीदें।
      <strong>दूसरी</strong> — ताज़ी, बिना अंकुर की जड़ <strong>जनवरी के मध्य से फ़रवरी के मध्य</strong> तक उठी क्यारी पर लगाएँ; गेहूँ के बाद लगानी हो तो
      फ़रवरी में नर्सरी डालें। <strong>तीसरी</strong> — फूल आते ही काटें और बरसात से पहले तेल निकाल लें।
    </p>
    <p><strong>मेंथा में कमाई रकबे से नहीं, समय से बनती है — सही समय पर जड़, पानी और कटाई।</strong></p>
  </section>
"""

FAQS = [
    ("मेंथा कब लगाई जाती है?",
     "मेंथा की जड़ लगाने का सबसे अच्छा समय <strong>जनवरी का मध्य से जनवरी का आख़िर</strong> है। कोसी किस्म फ़रवरी के मध्य तक लग सकती है। गेहूँ के बाद लगानी हो तो फ़रवरी में नर्सरी डालें और अप्रैल में पौध रोपें।"),
    ("एक एकड़ में मेंथा की कितनी जड़ लगती है?",
     "एक एकड़ में लगभग <strong>2 क्विंटल ताज़ी जड़ (सकर)</strong> काफ़ी है। जड़ को 5–8 से.मी. के टुकड़ों में काटकर 45 से.मी. दूर कूँड़ों में 4–5 से.मी. गहरा लगाएँ। अंकुरित जड़ न लगाएँ, वह ज़्यादातर मर जाती है।"),
    ("एक एकड़ में मेंथा का कितना तेल निकलता है?",
     "एक एकड़ में एक कटाई से लगभग <strong>45 से 60 किलो तेल</strong> निकलता है। देश का औसत एक हेक्टेयर में 120 किलो यानी एक एकड़ में करीब 49 किलो है। असली उपज किस्म, पानी, कटाई के समय और मौसम पर निर्भर है।"),
    ("मेंथा की सबसे अच्छी किस्म कौन सी है?",
     "यह रोपाई के समय पर निर्भर है: जनवरी के लिए ठंड सहने वाली <strong>सिम-क्रांति</strong>, आलू के बाद जल्दी तैयार होने वाली <strong>कोसी</strong>, और गेहूँ के बाद अप्रैल की रोपाई के लिए <strong>कुशल</strong>। शुद्ध जड़ सीमैप या KVK से पूछकर लें।"),
    ("मेंथा कितने दिन में तैयार होती है?",
     "कोसी जैसी जल्दी तैयार होने वाली किस्म लगभग <strong>90–100 दिन</strong> में तैयार होती है; जनवरी की ठंड में लगाई फसल को ज़्यादा दिन लगते हैं। फूल आने शुरू हों या नीचे की पत्तियाँ पीली पड़ें, तो काट लें।"),
    ("मेंथा में कितने दिन पर पानी देना चाहिए?",
     "मार्च के आख़िर तक लगभग <strong>हर 10 दिन</strong> पर और उसके बाद बरसात आने तक <strong>हर 5–6 दिन</strong> पर हल्का पानी दें। खेत में पानी खड़ा न रहने दें, उससे जड़ सड़ती है।"),
    ("क्या गेहूँ के बाद मेंथा लगा सकते हैं?",
     "<strong>हाँ, अप्रैल में पौध की रोपाई करके।</strong> इसके लिए फ़रवरी में अलग नर्सरी डालें और देर की रोपाई वाली किस्म लें। ध्यान रखें कि यह फसल जुलाई तक जा सकती है और कटाई के समय बारिश का ख़तरा रहता है।"),
    ("मेंथा तेल का आज का भाव कहाँ देखें?",
     "KrashiMitra के <strong>मेंथा तेल भाव पेज</strong> पर उपलब्ध मंडियों का ताज़ा दर्ज भाव तारीख़ के साथ देखें। यह अनुमानित भाव है। मेंथा तेल पर सरकारी MSP नहीं है, इसलिए बेचने से पहले दो-तीन ख़रीदारों से पूछें।"),
]

ARTICLE = {
    "slug": "mentha-ki-kheti",
    "date": "2026-12-22",
    "date_label": "दिसंबर 2026",
    "read_time": 10,
    "word_count": 2600,
    "lang": "hi",

    "section": "फसल गाइड",
    "cat_label": "फसल गाइड",
    "cat_query": "anaaj",
    "breadcrumb_leaf": "मेंथा की खेती",

    "title": "मेंथा की खेती कब और कैसे करें? जड़, किस्में, पानी, तेल (2027)",
    "description": "मेंथा की जड़ जनवरी मध्य से फ़रवरी मध्य तक लगाएँ; एक एकड़ में ~2 क्विंटल जड़, 45–60 किलो तेल। कोसी, सिम-क्रांति किस्में, सिंचाई, कटाई और भाव।",
    "keywords": "मेंथा की खेती, पिपरमिंट की खेती, mentha ki kheti, mentha farming, menthol mint cultivation, मेंथा कब लगाएं, मेंथा की किस्में, कोसी मेंथा, सिम क्रांति, मेंथा की जड़, मेंथा का तेल, mentha oil, पिपरमेंट की खेती, मेंथा बाराबंकी",

    "og_title": "मेंथा (पिपरमिंट) की खेती — जड़ लगाने से तेल निकालने तक | KrashiMitra.in",
    "og_desc": "कब लगाएँ, कितनी जड़, कौन सी किस्म, कितने पानी और एक एकड़ में कितना तेल — मेंथा की पूरी गाइड।",

    "hero_image": ("images/articles/mentha-ki-kheti.webp",
                   "पुदीने का हरा-भरा खेत और उसमें काम पर किसान, असम",
                   "असम में पुदीने का खेत और उसमें काम पर किसान। पुदीने की किस्म तस्वीर के साथ दर्ज नहीं है।"),

    "headline": "मेंथा (पिपरमिंट) की खेती — जड़ लगाने का समय, किस्में, सिंचाई, कटाई, तेल और भाव",
    "headline_en": "Mentha (Menthol Mint) Farming — Planting Time, Varieties, Irrigation, Harvest and Oil Yield",
    "schema_desc": "मेंथा की खेती की पूरी जानकारी: जनवरी मध्य से फ़रवरी मध्य तक जड़ की रोपाई, गेहूँ के बाद अप्रैल की रोपाई, कोसी, सिम-क्रांति, सिम-सरयू और कुशल किस्में, उठी क्यारी, सिंचाई, कीट-रोग, कटाई, आसवन और एक एकड़ में तेल की उपज।",
    "schema_keywords": ["मेंथा की खेती", "mentha farming", "menthol mint", "पिपरमिंट की खेती", "मेंथा तेल"],

    "h1": "मेंथा (पिपरमिंट) की खेती — पूरी जानकारी",
    "h1_en": "Mentha (Menthol Mint) Farming — Complete Guide",
    "share_title": "मेंथा की खेती — कब लगाएँ, कितनी जड़, कितना पानी और कितना तेल",
    "hero_excerpt": "जड़ लगाने का समय जनवरी के मध्य से है। पर पहले पानी, आसवन इकाई और भाव के जोखिम का हिसाब लगा लें — फिर किस्म और तरीका चुनें।",
    "lede_h2": "मेंथा की खेती — एक नज़र में",

    "badges": [("badge-season", "🗓️ जड़ रोपाई जनवरी–फ़रवरी"),
               ("badge-location", "📍 उत्तर प्रदेश"),
               ("badge-disease", "💧 पानी ज़्यादा चाहिए")],

    "quick_facts": [("", "🌱", "~2 क्विंटल", "एक एकड़ में ताज़ी जड़"),
                    ("warn", "💧", "5–6 दिन", "अप्रैल से पानी का अंतर"),
                    ("", "🛢️", "45–60 किलो", "एक एकड़ में तेल, एक कटाई")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("mentha-oil", "मेंथा तेल का भाव")],

    "card": {
        "emoji": "🌿",
        "bg": "#ecfdf5",
        "accent": "#047857",
        "tag": "नकदी फसल · मेंथा",
        "tag_bg": "#d1fae5",
        "tag_color": "#065f46",
        "title": "मेंथा (पिपरमिंट) की खेती — कब लगाएँ, कितनी जड़, कितना तेल",
        "cats": "anaaj",
        "keywords": "मेंथा मेन्था पिपरमिंट पिपरमेंट पुदीना mentha menthol mint कोसी सिम क्रांति कुशल सकर जड़ तेल आसवन बाराबंकी संभल रामपुर बदायूं",
    },

    "related": [
        (f"{SITE}/bhav/mentha-oil", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "मेंथा तेल का मंडी भाव — ज़िलेवार रेट"),
        (f"{SITE}/articles/pmksy-drip-sinchai-subsidy", "#0369a1", "💧", "योजना · सिंचाई",
         "ड्रिप सिंचाई पर सब्सिडी — पात्रता और आवेदन"),
        (f"{SITE}/articles/potato_guide_up", "#795548", "🥔", "आलू · फसल गाइड",
         "आलू की उन्नत खेती — उत्तर प्रदेश"),
        (f"{SITE}/articles/mitti-jaanch-soil-health-card", "#92400e", "🧪", "मिट्टी · जाँच",
         "मिट्टी की जाँच और सॉइल हेल्थ कार्ड"),
        (f"{SITE}/articles/isabgol-ki-kheti", "#a16207", "🌾", "औषधीय · इसबगोल",
         "इसबगोल की खेती — बुवाई, किस्में और तुलासिता"),
        (f"{SITE}/articles/fpo-kisan-utpadak-sangathan", "#7c3aed", "🤝", "बिक्री · FPO",
         "FPO — मिलकर बेचें, बेहतर भाव पाएँ"),
    ],
}
