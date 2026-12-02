# -*- coding: utf-8 -*-
# ============================================================
# गेंदे की खेती — seasons, varieties, nursery, pinching, harvest, selling
#
# Why this topic (1 Dec 2026): the site had ZERO flower-crop content, while
# /bhav/marigold-loose and /bhav/marigold-calcutta are live. The wedding season
# (Nov–Feb) and the spring crop's nursery (Jan, under cover) make December the
# right moment. Topic agreed with the parallel sessions: 06 shimla-mirch +
# bhed-palan, d3 ber + kinnow, 0b aonla + nimbu.
#
# Sources:
#   · Vikaspedia package of practices (marigold; Jammu) + ICAR Indian Farming
#     — three crops in the plains: rainy (sow June, transplant July), winter
#     (sow Sep–Oct, transplant Oct–Nov), summer (sow Jan under protection,
#     transplant Feb); seedlings ready in ~4–6 weeks at the 3–4 leaf stage;
#     transplant in the evening + light irrigation; African marigold commonly
#     40 × 40 cm in winter/rainy crops; pinching ~30–40 days after transplant
#     for branching (sources vary on the day).
#   · IARI varieties — Pusa Narangi Gainda (orange, double) and Pusa Basanti
#     Gainda (sulphur yellow, double), roughly 125–145 days to flower in the
#     plains (sources differ); Pusa Arpita (French marigold selection);
#     Pusa Bahar (tall, yellow).
#   · Marigold as a border/trap crop in tomato — standard IPM extension
#     practice (IIHR / KVK), stated without a ratio.
# No yields, no prices, no income promise (LEGAL_RULES §3); no doses (§2) and
# no pesticide names.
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
      <strong>गेंदे की खेती</strong> उन फसलों में है जिसकी माँग हर गाँव और शहर में साल भर रहती है — शादी,
      पूजा, त्योहार, मंदिर और सजावट। उत्तर भारत के मैदानों में गेंदा साल में <strong>तीन बार</strong> लिया
      जा सकता है: बरसात, सर्दी और गर्मी की फसल। सर्दी की फसल इस समय शादियों के मौसम में फूल दे रही है, और
      गर्मी की फसल की नर्सरी <strong>जनवरी</strong> में ढककर डाली जाती है।
    </p>
    <p>
      पर गेंदे में मुनाफ़ा फूल की संख्या से कम, <strong>फूल किस दिन मंडी पहुँचा</strong> उससे ज़्यादा तय होता
      है। त्योहार और शादी के मुहूर्त पर भाव ऊपर जाता है और उसके दो दिन बाद गिर जाता है। इस लेख में मौसम,
      किस्में, नर्सरी, पिंचिंग (शीर्ष तोड़ना), तोड़ाई और बिक्री की योजना — सब एक जगह है।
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

  <!-- TYPES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🔍</span>
      <h2>अफ़्रीकी गेंदा और फ़्रेंच गेंदा — क्या फ़र्क है?</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>पहलू</th><th>अफ़्रीकी (बड़ा) गेंदा</th><th>फ़्रेंच (छोटा) गेंदा</th></tr>
      </thead>
      <tbody>
        <tr><td>वानस्पतिक नाम</td><td>Tagetes erecta</td><td>Tagetes patula</td></tr>
        <tr><td>पौधा</td><td>ऊँचा, सीधा</td><td>छोटा, झाड़ीदार</td></tr>
        <tr><td>फूल</td><td class="healthy">बड़ा, भरा हुआ (डबल), नारंगी या पीला</td><td>छोटा, कई रंग, अक्सर दो रंग वाला</td></tr>
        <tr><td>फूल आने में</td><td>ज़्यादा समय</td><td class="healthy">जल्दी</td></tr>
        <tr><td>मुख्य बिक्री</td><td class="healthy">माला, पूजा, सजावट — मंडी में सबसे ज़्यादा माँग</td><td>गमले, क्यारी, सजावट, माला में मिलावट</td></tr>
      </tbody>
    </table>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>मंडी में ज़्यादातर बड़ा नारंगी और पीला गेंदा बिकता है।</strong> कई मंडियों में इसे "कलकत्ता
        गेंदा" भी कहते हैं। बोने से पहले अपनी मंडी के फूल आढ़ती से पूछ लें कि कौन सा रंग और आकार ज़्यादा
        चलता है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- SEASONS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>गेंदा कब लगाएं? तीनों मौसम</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>फसल</th><th>नर्सरी (बीज)</th><th>रोपाई</th><th>किस बाज़ार के लिए</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>बरसात</strong></td><td>जून</td><td>जुलाई</td><td>नवरात्रि, दशहरा, दीवाली</td></tr>
        <tr><td><strong>सर्दी</strong></td><td>सितंबर-अक्टूबर</td><td>अक्टूबर-नवंबर</td><td>शादी का मौसम, नया साल, बसंत</td></tr>
        <tr><td><strong>गर्मी</strong></td><td>जनवरी (ढककर)</td><td>फ़रवरी</td><td>होली के बाद से गर्मी की शादियाँ</td></tr>
      </tbody>
    </table>
    <p>
      यह समय उत्तर भारत के मैदानों के लिए है। पहाड़ों में और दक्षिण भारत में मौसम अलग होने से समय बदलता है।
      <strong>उल्टा गिनकर बोएँ:</strong> जिस त्योहार या शादी के मौसम में फूल चाहिए, उससे किस्म के फूल आने
      के दिन पीछे गिनें, फिर नर्सरी डालें।
    </p>
    <div class="tip-box tip">
      <span class="tip-icon">🎯</span>
      <div class="tip-content">
        <strong>सारी पौध एक दिन न रोपें।</strong> 10–15 दिन के अंतर पर दो-तीन बार रोपाई करने से फूल लंबे समय
        तक आते हैं, और किसी एक दिन भाव गिरा तो पूरा माल एक साथ नहीं फँसता।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- VARIETIES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌼</span>
      <h2>गेंदे की उन्नत किस्में</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>किस्म</th><th>कहाँ से</th><th>ख़ासियत</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>पूसा नारंगी गेंदा</strong></td><td>IARI, नई दिल्ली</td><td>अफ़्रीकी; गहरा नारंगी, भरा हुआ फूल; मैदानों में फूल आने में लगभग 4–5 महीने</td></tr>
        <tr><td><strong>पूसा बसंती गेंदा</strong></td><td>IARI, नई दिल्ली</td><td>अफ़्रीकी; गंधक जैसा पीला, भरा हुआ फूल; पूसा नारंगी से छोटा पौधा</td></tr>
        <tr><td><strong>पूसा बहार</strong></td><td>IARI, नई दिल्ली</td><td>अफ़्रीकी; ऊँचा पौधा, चमकीला पीला फूल</td></tr>
        <tr><td><strong>पूसा अर्पिता</strong></td><td>IARI, नई दिल्ली</td><td>फ़्रेंच गेंदा; छोटे फूल</td></tr>
        <tr><td><strong>संकर (हाइब्रिड) किस्में</strong></td><td>निजी कंपनियाँ</td><td>एक जैसा बड़ा फूल; बीज महँगा; इनका बीज दोबारा बोने पर पौधे एक जैसे नहीं आते</td></tr>
      </tbody>
    </table>
    <p>
      फूल आने का समय बुवाई की तारीख़, मौसम और इलाके से आगे-पीछे होता है, इसलिए ऊपर के दिन अंदाज़ा हैं।
      पूसा की किस्मों का बीज IARI के बीज काउंटर, KVK या सरकारी बीज भंडार पर मिलता है।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- NURSERY -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌱</span>
      <h2>नर्सरी कैसे डालें</h2>
    </div>
    <ul>
      <li><strong>क्यारी:</strong> ज़मीन से थोड़ी ऊँची, भुरभुरी क्यारी, जिसमें अच्छी सड़ी गोबर खाद मिली हो। पानी बिल्कुल न रुके।</li>
      <li><strong>बीज उपचार:</strong> ट्राइकोडर्मा जैसे जैविक उपचार से नर्सरी में पौध का गलना (आर्द्र गलन) कम होता है — तरीका पैकेट पर लिखा होता है।</li>
      <li><strong>बुवाई:</strong> कतार में पतला बोएँ और ऊपर बारीक छनी खाद की हल्की परत डालें। घनी बुवाई से पौध पतली और कमज़ोर होती है।</li>
      <li><strong>पानी:</strong> फव्वारे से हल्का पानी, सुबह के समय। शाम को नर्सरी गीली छोड़ने से गलन बढ़ता है।</li>
      <li><strong>जनवरी की नर्सरी:</strong> गर्मी वाली फसल की नर्सरी रात में पॉलीथीन से ढकें और दिन में खोलें, ताकि पाला न लगे। ढकी नर्सरी का तरीका <a href="/articles/december-me-kaun-si-sabji-lagaye">दिसंबर में कौन सी सब्जी लगाएं</a> में भी है।</li>
      <li><strong>पौध कब तैयार:</strong> लगभग 4–6 हफ़्ते में, जब पौधे पर 3–4 असली पत्तियाँ हों।</li>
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

  <!-- TRANSPLANT + CARE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚜</span>
      <h2>रोपाई और देखभाल</h2>
    </div>
    <ul>
      <li><strong>खेत:</strong> पानी-निकास वाली दोमट मिट्टी, धूप वाली जगह। छाया में फूल कम आते हैं। 2–3 जुताई के साथ गोबर खाद मिलाएँ।</li>
      <li><strong>रोपाई का समय:</strong> शाम को या सुबह जल्दी, और तुरंत हल्की सिंचाई। दोपहर की धूप में रोपी पौध मुरझा जाती है।</li>
      <li><strong>दूरी:</strong> अफ़्रीकी गेंदे में सर्दी और बरसात की फसल के लिए आम तौर पर लगभग 40 सेमी × 40 सेमी। फ़्रेंच गेंदे में इससे कम।</li>
      <li><strong>सिंचाई:</strong> मिट्टी देखकर — सर्दी में कम, गर्मी में ज़्यादा बार। फूल आते समय नमी की कमी न हो। बरसात में पानी निकालने का इंतज़ाम रखें।</li>
      <li><strong>निराई और मिट्टी चढ़ाना:</strong> शुरू के एक महीने खेत साफ़ रखें। बड़े पौधों पर मिट्टी चढ़ाने से वे हवा में नहीं गिरते।</li>
      <li><strong>सहारा:</strong> ऊँची अफ़्रीकी किस्मों में बाँस की खपच्ची का सहारा दें, ख़ासकर बरसात की फसल में।</li>
    </ul>
    <p><strong>कितनी खाद डालनी है, यह अपने खेत के मृदा स्वास्थ्य कार्ड (Soil Health Card) की सिफ़ारिश से तय करें, या अपने KVK / कृषि विभाग से पूछें।</strong> ज़्यादा नाइट्रोजन से पौधा पत्तों से भर जाता है और फूल देर से आते हैं। मिट्टी जाँच का तरीका <a href="/articles/mitti-jaanch-soil-health-card">मिट्टी जाँच</a> में है।</p>
  </section>

  <hr class="section-divider" />

  <!-- PINCHING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">✂️</span>
      <h2>पिंचिंग (शीर्ष तोड़ना) — ज़्यादा फूल का राज़</h2>
    </div>
    <p>
      अफ़्रीकी गेंदे का पौधा अपने-आप एक सीधी डंडी में ऊपर बढ़ता है और ऊपर कुछ ही फूल देता है।
      <strong>रोपाई के लगभग 30–40 दिन बाद</strong>, कली आने से पहले, पौधे की सबसे ऊपर की बढ़ती नोक
      (2–3 सेमी) उँगलियों से तोड़ दें। इससे पौधा बगल से कई शाखाएँ निकालता है और हर शाखा पर फूल आता है।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>पहलू</th><th>❌ बिना पिंचिंग</th><th>✅ पिंचिंग के बाद</th></tr>
      </thead>
      <tbody>
        <tr><td>पौधे का आकार</td><td class="diseased">ऊँचा, पतला, गिरने वाला</td><td class="healthy">घना, झाड़ीदार, मज़बूत</td></tr>
        <tr><td>शाखाएँ</td><td class="diseased">कम</td><td class="healthy">ज़्यादा</td></tr>
        <tr><td>फूल</td><td class="diseased">कम, ऊपर ही ऊपर</td><td class="healthy">ज़्यादा, पूरे पौधे पर</td></tr>
        <tr><td>फूल का समय</td><td>थोड़ा जल्दी</td><td>कुछ दिन देर से, पर लंबे समय तक</td></tr>
      </tbody>
    </table>
    <div class="tip-box tip">
      <span class="tip-icon">🎯</span>
      <div class="tip-content">
        <strong>पिंचिंग फूल को कुछ दिन आगे खिसकाती है।</strong> किसी तय त्योहार के लिए फूल चाहिए, तो
        पिंचिंग की तारीख़ भी उसी हिसाब से रखें — और पहली बार हो तो कुछ पौधे बिना पिंचिंग के छोड़कर फ़र्क
        ख़ुद देखें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- PESTS + DISEASES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🐛</span>
      <h2>रोग और कीट — पहचान और पहले उपाय</h2>
    </div>
    <ul>
      <li><strong>नर्सरी में पौध गलना (आर्द्र गलन):</strong> छोटी पौध ज़मीन के पास से पतली होकर गिरती है। ऊँची क्यारी, पतली बुवाई, शाम को पानी न देना और बीज उपचार से बचाव।</li>
      <li><strong>पत्ती और फूल झुलसा (अल्टरनेरिया):</strong> पत्तियों पर भूरे-काले धब्बे, फूल किनारों से भूरे होकर सूखते हैं; नमी में तेज़। रोगी पत्ते-फूल हटाएँ, पौधे घने न लगाएँ।</li>
      <li><strong>फूल सड़न:</strong> सर्दी में कोहरे और नमी के समय फूल अंदर से भूरा-सड़ा। ऊपर से पानी न दें, पके फूल समय पर तोड़ें।</li>
      <li><strong>लाल मकड़ी (माइट):</strong> सूखे-गर्म मौसम में पत्तियाँ पीली-धूसर, नीचे बारीक जाला। गर्मी की फसल में नियमित निगरानी करें।</li>
      <li><strong>जड़ और तना गलन:</strong> पौधा अचानक मुरझाए, तने का निचला हिस्सा काला। पानी न रुकने दें; रोगी पौधा उखाड़कर हटाएँ।</li>
    </ul>
    <p><strong>दवा की ज़रूरत लगे तो पहचान पक्की करके ही लें — कौन सी दवा, कितनी मात्रा और छिड़काव का तरीका दवा के पैक पर छपे लेबल से लें, या अपने KVK / कृषि विभाग से पूछें।</strong> रोगी पौधे की फोटो भेजकर पहचान के लिए <a href="/chat">KrashiMitra AI</a> से पूछ सकते हैं।</p>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>गेंदा दूसरी फसलों का भी रक्षक है।</strong> टमाटर जैसे खेत के किनारों पर गेंदे की कतारें
        "ट्रैप फसल" का काम करती हैं — कुछ कीट पहले गेंदे पर आते हैं, जहाँ उन्हें पहचानकर हटाना आसान है।
        तरीका <a href="/articles/tamatar-ki-kheti">टमाटर की खेती</a> में देखें, और अपने इलाके के लिए KVK से
        पूछें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- HARVEST + SELLING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🧺</span>
      <h2>तोड़ाई, पैकिंग और बिक्री</h2>
    </div>
    <ul>
      <li><strong>कब तोड़ें:</strong> जब फूल पूरा खिल जाए। आधा खिला फूल हल्का रहता है, और ज़्यादा पका फूल जल्दी मुरझाता है।</li>
      <li><strong>किस समय:</strong> सुबह ओस सूखने के बाद या शाम को ठंडे समय। तोड़ने से पहले हल्की सिंचाई करने से फूल ज़्यादा देर ताज़ा रहता है।</li>
      <li><strong>नियमित तोड़ाई:</strong> खिले फूल समय पर तोड़ते रहने से पौधा नए फूल ज़्यादा देता है।</li>
      <li><strong>पैकिंग:</strong> फूल छाया में रखें, ढेर न लगाएँ। बोरी या टोकरी में ढीला भरें और ऊपर हल्का पानी छिड़कें। दबाकर भरे फूल गर्म होकर काले पड़ जाते हैं।</li>
      <li><strong>बिक्री:</strong> सीधे फूल मंडी, माला बनाने वाले, मंदिर के पास के विक्रेता, या शादी के सजावट वाले। <a href="/bhav/marigold-loose">गेंदे का मंडी भाव</a> और <a href="/bhav/marigold-calcutta">कलकत्ता गेंदे का भाव</a> देखकर अंदाज़ा लें — ये सरकारी आँकड़ों से सिर्फ़ जानकारी के लिए हैं; असली भाव मंडी में बोली से तय होता है।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        फूलों का भाव त्योहार के दिन बहुत ऊपर और अगले दिन बहुत नीचे जा सकता है। इंटरनेट पर दिखने वाले "एक
        एकड़ से इतनी कमाई" वाले दावों पर भरोसा न करें — KrashiMitra कोई कमाई का वादा नहीं करता। पहली बार
        छोटे टुकड़े से शुरू करें और अपनी मंडी के आढ़ती से पहले बात कर लें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- MISTAKES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚫</span>
      <h2>ये गलतियाँ कभी न करें</h2>
    </div>
    <ul>
      <li><strong>त्योहार की तारीख़ गिने बिना बुवाई</strong> — फूल त्योहार के बाद आए तो आधा भाव।</li>
      <li><strong>संकर गेंदे का बीज अपने फूल से बनाना</strong> — अगली फसल के पौधे और फूल एक जैसे नहीं आते।</li>
      <li><strong>घनी नर्सरी और शाम को पानी</strong> — पौध गलकर गिरती है।</li>
      <li><strong>पिंचिंग न करना</strong> — पौधा पतला, फूल कम।</li>
      <li><strong>ज़्यादा यूरिया</strong> — पत्ते ज़्यादा, फूल देर से और कम।</li>
      <li><strong>तोड़े फूल धूप में या ढेर में रखना</strong> — कुछ घंटों में काले पड़ते हैं।</li>
      <li><strong>हर साल उसी खेत में गेंदा</strong> — मिट्टी के रोग बढ़ते हैं। फसल चक्र अपनाएँ।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>गेंदे का साल भर का कैलेंडर (उत्तर भारत के मैदान)</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>महीना</th><th>बरसात की फसल</th><th>सर्दी की फसल</th><th>गर्मी की फसल</th></tr></thead>
      <tbody>
        <tr><td>जनवरी</td><td>—</td><td>तोड़ाई (शादियाँ)</td><td>ढकी नर्सरी</td></tr>
        <tr><td>फ़रवरी</td><td>—</td><td>आख़िरी तोड़ाई</td><td>रोपाई</td></tr>
        <tr><td>मार्च – अप्रैल</td><td>—</td><td>—</td><td>पिंचिंग, निराई, सिंचाई</td></tr>
        <tr><td>मई – जून</td><td>जून में नर्सरी</td><td>—</td><td>तोड़ाई</td></tr>
        <tr><td>जुलाई – अगस्त</td><td>रोपाई, पिंचिंग, सहारा</td><td>—</td><td>—</td></tr>
        <tr><td>सितंबर – अक्टूबर</td><td>तोड़ाई (नवरात्रि, दशहरा)</td><td>नर्सरी, फिर रोपाई</td><td>—</td></tr>
        <tr><td>नवंबर – दिसंबर</td><td>दीवाली तक तोड़ाई</td><td>पिंचिंग; दिसंबर से तोड़ाई</td><td>—</td></tr>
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
      गेंदे में तीन बातें याद रखें: <strong>त्योहार से उल्टा गिनकर बुवाई</strong>, <strong>रोपाई के 30–40 दिन
      बाद पिंचिंग</strong>, और <strong>समय पर तोड़ाई और छाया में ढीली पैकिंग</strong>। साथ में स्वस्थ नर्सरी
      और भरोसेमंद बीज।
    </p>
    <p><strong>गेंदा खेत में नहीं, कैलेंडर में कमाई देता है — फूल उसी दिन मंडी पहुँचे जिस दिन उसकी सबसे ज़्यादा माँग है।</strong></p>
  </section>
"""

FAQS = [
    ("गेंदा कब लगाया जाता है?",
     "उत्तर भारत के मैदानों में गेंदा साल में <strong>तीन बार</strong> लगता है: बरसात की फसल (जून में नर्सरी, जुलाई में रोपाई), सर्दी की फसल (सितंबर-अक्टूबर में नर्सरी, अक्टूबर-नवंबर में रोपाई) और गर्मी की फसल (जनवरी में ढकी नर्सरी, फ़रवरी में रोपाई)।"),
    ("गेंदे का पौधा कितने दिन में फूल देता है?",
     "IARI की पूसा नारंगी और पूसा बसंती जैसी अफ़्रीकी किस्मों में मैदानों में बुवाई से <strong>लगभग 4–5 महीने</strong> में फूल आते हैं; फ़्रेंच गेंदा इससे जल्दी फूलता है। समय मौसम, इलाके और पिंचिंग से आगे-पीछे होता है।"),
    ("गेंदे की सबसे अच्छी किस्म कौन सी है?",
     "मंडी के लिए बड़े फूल वाली अफ़्रीकी किस्में — IARI की <strong>पूसा नारंगी गेंदा</strong> (नारंगी) और <strong>पूसा बसंती गेंदा</strong> (पीला) — लोकप्रिय हैं; पूसा बहार भी पीली किस्म है। संकर किस्मों में फूल एक जैसे आते हैं पर बीज महँगा होता है।"),
    ("गेंदे में पिंचिंग कब करें?",
     "अफ़्रीकी गेंदे में <strong>रोपाई के लगभग 30–40 दिन बाद</strong>, कली आने से पहले, पौधे की ऊपर की बढ़ती नोक तोड़ दें। इससे बगल की शाखाएँ ज़्यादा निकलती हैं और फूल ज़्यादा आते हैं, हालाँकि फूल कुछ दिन देर से शुरू होते हैं।"),
    ("गेंदे की नर्सरी कितने दिन में तैयार होती है?",
     "गेंदे की पौध <strong>लगभग 4–6 हफ़्ते</strong> में रोपाई लायक हो जाती है, जब उस पर 3–4 असली पत्तियाँ आ जाएँ। रोपाई शाम को करें और तुरंत हल्की सिंचाई दें।"),
    ("गेंदे के पौधे में कितनी दूरी रखें?",
     "अफ़्रीकी गेंदे में सर्दी और बरसात की फसल के लिए आम तौर पर <strong>लगभग 40 सेमी × 40 सेमी</strong> की दूरी रखी जाती है। फ़्रेंच गेंदा छोटा होता है, इसलिए उसमें दूरी कम रखी जाती है।"),
    ("गेंदे के फूल काले क्यों पड़ जाते हैं?",
     "गेंदे के फूल ज़्यादातर <strong>फूल झुलसा या फूल सड़न</strong> फफूँद से, या तोड़ने के बाद धूप और ढेर में रखने से काले पड़ते हैं। ऊपर से पानी न दें, रोगी फूल हटाएँ, और तोड़े फूल छाया में ढीले रखकर हल्का पानी छिड़कें।"),
    ("क्या गेंदे के फूल से बीज बना सकते हैं?",
     "पूसा नारंगी जैसी <strong>खुले परागण वाली किस्म</strong> के अच्छे पौधों के सूखे फूलों से बीज बनाया जा सकता है। संकर (हाइब्रिड) गेंदे का बीज दोबारा बोने पर पौधे और फूल एक जैसे नहीं आते, इसलिए संकर का बीज हर बार नया लें।"),
]

ARTICLE = {
    "slug": "genda-phool-ki-kheti",
    "date": "2026-12-01",
    "date_label": "दिसंबर 2026",
    "read_time": 11,
    "word_count": 2500,
    "lang": "hi",

    "section": "फूलों की खेती",
    "cat_label": "फूलों की खेती",
    "cat_query": "jankari",
    "breadcrumb_leaf": "गेंदे की खेती",

    "title": "गेंदे की खेती कैसे करें? 3 मौसम, पूसा किस्में, पिंचिंग और तोड़ाई",
    "description": "गेंदा साल में 3 बार: जून, सितंबर-अक्टूबर और जनवरी में नर्सरी। पूसा नारंगी व पूसा बसंती किस्में, 4–6 हफ़्ते की पौध, रोपाई के 30–40 दिन बाद पिंचिंग, तोड़ाई।",
    "keywords": "गेंदे की खेती, genda ki kheti, गेंदा फूल की खेती, genda phool ki kheti, गेंदा कब लगाया जाता है, marigold farming india, पूसा नारंगी गेंदा, पूसा बसंती, गेंदे में पिंचिंग, genda kab lagaye, कलकत्ता गेंदा",

    "og_title": "गेंदे की खेती — मौसम, किस्में, नर्सरी, पिंचिंग और बिक्री | KrashiMitra.in",
    "og_desc": "साल में तीन फसल, त्योहार से उल्टा गिनकर बुवाई, और रोपाई के 30–40 दिन बाद पिंचिंग — गेंदे का पूरा तरीका।",

    "hero_image": ("images/articles/genda-phool-ki-kheti.webp",
                   "आंध्र प्रदेश के नरपाला में खिले गेंदे का खेत",
                   "नरपाला (अनंतपुर, आंध्र प्रदेश) में गेंदे का खेत।"),

    "headline": "गेंदे की खेती — तीनों मौसम, उन्नत किस्में, नर्सरी, पिंचिंग, रोग से बचाव और बिक्री",
    "headline_en": "Marigold (Genda) Farming in India — Seasons, Varieties, Nursery, Pinching, Disease Care and Selling",
    "schema_desc": "गेंदे की खेती की पूरी जानकारी: अफ़्रीकी और फ़्रेंच गेंदा, बरसात-सर्दी-गर्मी की फसल का समय, पूसा नारंगी, पूसा बसंती, पूसा बहार और पूसा अर्पिता किस्में, नर्सरी, रोपाई, पिंचिंग, रोग-कीट, तोड़ाई, पैकिंग और त्योहार के हिसाब से बिक्री।",
    "schema_keywords": ["गेंदे की खेती", "genda ki kheti", "marigold farming India", "पूसा नारंगी गेंदा", "गेंदे में पिंचिंग"],

    "h1": "गेंदे की खेती — नर्सरी से मंडी तक",
    "h1_en": "Marigold (Genda) Farming — From Nursery to Market",
    "share_title": "गेंदे की खेती — साल में 3 फसल, पूसा किस्में और पिंचिंग का तरीका",
    "hero_excerpt": "गेंदा साल में तीन बार लगता है और हर त्योहार-शादी में बिकता है। पर कमाई फूल की गिनती से नहीं, इस बात से होती है कि फूल किस दिन मंडी पहुँचा।",
    "lede_h2": "गेंदे की खेती — एक नज़र में",

    "badges": [("badge-season", "🗓️ साल में 3 फसल"),
               ("badge-location", "📍 पूरे भारत में"),
               ("badge-disease", "🌼 त्योहार से उल्टा गिनें")],

    "quick_facts": [("", "🗓️", "3 फसल", "जून · सितं-अक्टू · जनवरी"),
                    ("warn", "🌱", "4–6 हफ़्ते", "पौध तैयार"),
                    ("danger", "✂️", "30–40 दिन", "रोपाई के बाद पिंचिंग")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("marigold-loose", "गेंदे का भाव"), ("marigold-calcutta", "कलकत्ता गेंदे का भाव")],

    "card": {
        "emoji": "🌼",
        "bg": "#fff7ed",
        "accent": "#ea580c",
        "tag": "गेंदा · फूल",
        "tag_bg": "#ffedd5",
        "tag_color": "#c2410c",
        "title": "गेंदे की खेती — 3 मौसम, पूसा किस्में और पिंचिंग",
        "cats": "jankari",
        "keywords": "गेंदा genda marigold फूल phool खेती पूसा नारंगी बसंती बहार अर्पिता नर्सरी पिंचिंग तोड़ाई कलकत्ता गेंदा त्योहार शादी",
    },

    "related": [
        (f"{SITE}/articles/tamatar-ki-kheti", "#dc2626", "🍅", "टमाटर · खेती",
         "टमाटर की खेती — गेंदा ट्रैप फसल के साथ"),
        (f"{SITE}/articles/december-me-kaun-si-sabji-lagaye", "#059669", "🥬", "दिसंबर · बुवाई",
         "दिसंबर में कौन सी सब्जी लगाएं — ढकी नर्सरी"),
        (f"{SITE}/articles/madurai-malli-jasmine-kheti", "#7c3aed", "🌸", "मल्लिगई · फूल",
         "मदुरै मल्ली (चमेली) की खेती"),
        (f"{SITE}/articles/beej-upchar-vidhi", "#ca8a04", "🌱", "बीज · उपचार",
         "बीज उपचार विधि — बुवाई से पहले"),
        (f"{SITE}/bhav/marigold-loose", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "गेंदे का आज का मंडी भाव — राज्यवार रेट"),
        (f"{SITE}/chat", "#2e7d32", "🤖", "AI · सहायता",
         "फसल की फोटो भेजें — AI से तुरंत पहचान"),
    ],
}
