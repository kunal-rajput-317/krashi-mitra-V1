# -*- coding: utf-8 -*-
# Season refresh, 1 Dec 2026: KMS 2026-27 slot booking opened on 25 Nov and
# paddy buying on 1 Dec, while this page still said registration was open.
# Facts read 1 Dec 2026; five reports agree on every figure:
#   paddy 1 Dec 2026 - 20 Jan 2027, Mon-Fri 8 am - 8 pm; slot booking from
#   25 Nov; jowar/bajra 23 Nov - 23 Dec 2026; MSP paddy Rs 2,441 common /
#   Rs 2,461 grade A, jowar hybrid Rs 4,023 / maldandi Rs 4,073, bajra Rs 2,900.
#   haribhoomi.com 27 Nov · ibc24.in 27 Nov · mpbreakingnews.in 26 Nov (embeds
#   the @foodsuppliesmp post of 26 Nov) · etvbharat.com 18 Nov (Shahdol) ·
#   lalluram.com 29 Nov (CM review: 8,91,412 paddy registrations; 1,433 paddy
#   and 56 coarse-grain centres).
# NOT claimed: "payment within 3 days" - only the Shahdol collector's order.
# Portal moved: https://mpeuparjan.nic.in/ answered 404 on 1 Dec 2026; the
# live portal is https://mpeuparjan.mp.gov.in/ (root JS-redirects onward).
# Next refresh: rabi 2027-28 wheat registration (usually Feb-Mar), and drop
# the KMS section after 20 Jan 2027.
SITE = "https://krashimitra.in"

BODY = r"""
  <!-- INTRODUCTION -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📖</span>
      <h2>भूमिका</h2>
    </div>
    <p>
      मंडी में व्यापारी जो भाव बोले वही लेना पड़े — मध्य प्रदेश के किसान के पास इसका एक ही सरकारी विकल्प है: <strong>ई-उपार्जन</strong>। यह वह व्यवस्था है जिससे किसान अपनी उपज <strong>सीधे सरकार को न्यूनतम समर्थन मूल्य (MSP) पर</strong> बेचता है, बीच में कोई व्यापारी नहीं होता, और पैसा सीधे उसके आधार से जुड़े बैंक खाते में आता है।
    </p>
    <p>
      पर हर साल हज़ारों किसान इससे बाहर रह जाते हैं, और वजह लगभग हमेशा एक ही होती है — <strong>पंजीयन की तारीख निकल जाना</strong>। ई-उपार्जन में खरीदी तब शुरू होती है जब पंजीयन की खिड़की बंद हो चुकी होती है, और <strong>पंजीयन के बिना उपज केंद्र पर तुली ही नहीं जाती</strong>, चाहे फसल कितनी भी अच्छी हो। इस लेख में पंजीयन कहाँ और कब कराएँ, कौन-से कागज़ लगेंगे, स्लॉट बुकिंग कैसे होती है, केंद्र पर क्या होता है, पैसा कब आता है — और <strong>सिकमी-बटाईदार किसान के लिए अलग नियम क्या है</strong>।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- KMS 2026-27: what farmers search for right now (sources in the header) -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📢</span>
      <h2>धान खरीदी 2026-27 — तारीखें और समर्थन मूल्य</h2>
    </div>
    <p>
      खरीफ विपणन वर्ष 2026-27 में मध्य प्रदेश में धान, ज्वार और बाजरा की सरकारी खरीदी चल रही है। उपज ले जाने से पहले आधिकारिक पोर्टल <a href="https://mpeuparjan.mp.gov.in/" target="_blank" rel="noopener">mpeuparjan.mp.gov.in</a> पर स्लॉट बुक करना होता है — <strong>स्लॉट के बिना केंद्र पर तुलाई नहीं होती</strong>।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>क्या</th><th>कब / कितना</th></tr>
      </thead>
      <tbody>
        <tr><td>धान की खरीदी</td><td>1 दिसंबर 2026 से 20 जनवरी 2027 तक</td></tr>
        <tr><td>खरीदी के दिन और समय</td><td>सोमवार से शुक्रवार, सुबह 8 से रात 8 बजे</td></tr>
        <tr><td>धान की स्लॉट बुकिंग</td><td>25 नवंबर 2026 से खुली</td></tr>
        <tr><td>ज्वार-बाजरा की खरीदी</td><td>23 नवंबर से 23 दिसंबर 2026 तक</td></tr>
        <tr><td>धान का समर्थन मूल्य</td><td>कॉमन ₹2,441, ग्रेड-A ₹2,461 प्रति क्विंटल</td></tr>
        <tr><td>ज्वार का समर्थन मूल्य</td><td>हाइब्रिड ₹4,023, मालदांडी ₹4,073 प्रति क्विंटल</td></tr>
        <tr><td>बाजरा का समर्थन मूल्य</td><td>₹2,900 प्रति क्विंटल</td></tr>
      </tbody>
    </table>
    <p>
      पंजीयन 15 सितंबर 2026 से हुआ था। 29 नवंबर 2026 तक धान के लिए <strong>8 लाख 91 हज़ार से ज़्यादा किसानों</strong> का पंजीयन हुआ था, और प्रदेश में धान के <strong>1,433</strong> और मोटे अनाज (ज्वार-बाजरा) के <strong>56 उपार्जन केंद्र</strong> बनाए गए हैं।
    </p>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        <strong>तारीखें आगे बढ़ सकती हैं।</strong> ऊपर की तारीखें 26–29 नवंबर 2026 को छपी राज्य सरकार की घोषणाओं के अनुसार हैं। अपने केंद्र और स्लॉट की पुष्टि अपनी सहकारी समिति से या पोर्टल पर कर लीजिए। पुराना पता mpeuparjan.nic.in 1 दिसंबर 2026 को नहीं खुल रहा था — नया पता ऊपर दिया है।
      </div>
    </div>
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
      <span class="s-icon">🧾</span>
      <h2>ई-उपार्जन क्या है?</h2>
    </div>
    <p>
      ई-उपार्जन मध्य प्रदेश शासन का ऑनलाइन सिस्टम है जिसके ज़रिए सरकार किसानों से समर्थन मूल्य पर फसल खरीदती है। आधिकारिक पोर्टल है <strong>mpeuparjan.mp.gov.in</strong>। पूरी प्रक्रिया छह चरणों में चलती है:
    </p>
    <ol>
      <li><strong>किसान पंजीयन</strong> — सीज़न शुरू होने से पहले, तय तारीखों के भीतर</li>
      <li><strong>स्लॉट बुकिंग</strong> — किस दिन और किस केंद्र पर उपज लानी है, यह तय करना</li>
      <li><strong>केंद्र पर तुलाई और गुणवत्ता जाँच</strong></li>
      <li><strong>परिवहन</strong> — खरीदी गई उपज का गोदाम तक जाना</li>
      <li><strong>भंडारण</strong> — वेयरहाउस में जमा</li>
      <li><strong>भुगतान</strong> — आधार से जुड़े बैंक खाते में सीधे DBT</li>
    </ol>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>MSP का मतलब समझ लीजिए।</strong> यह वह न्यूनतम भाव है जिस पर सरकार खरीदने को बाध्य है। मंडी का भाव इससे ऊपर हो तो मंडी में बेचना बेहतर है; नीचे हो तो ई-उपार्जन ही बचाता है। इसीलिए पंजीयन करा लेना समझदारी है <em>भले ही</em> आपको बेचना न पड़े — यह एक मुफ्त बीमा जैसा है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- WHEN -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>पंजीयन कब होता है — दोनों सीज़न</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>सीज़न</th><th>मुख्य फसलें</th><th>पंजीयन (सामान्यतः)</th><th>खरीदी (सामान्यतः)</th></tr>
      </thead>
      <tbody>
        <tr><td>खरीफ</td><td>धान, ज्वार, बाजरा</td><td>सितंबर–अक्टूबर</td><td>नवंबर–जनवरी</td></tr>
        <tr><td>रबी</td><td>गेहूं</td><td>फरवरी–मार्च</td><td>मार्च–मई</td></tr>
        <tr><td>रबी (दलहन-तिलहन)</td><td>चना, मसूर, सरसों</td><td>फरवरी–मार्च</td><td>मार्च–मई</td></tr>
      </tbody>
    </table>
    <p>
      ये सामान्य समय-सीमाएँ हैं। <strong>हर साल की असली तारीखें शासन की अधिसूचना से तय होती हैं</strong> और कई बार बढ़ाई भी जाती हैं — इसलिए सीज़न से पहले <strong>mpeuparjan.mp.gov.in</strong> या अपनी सहकारी समिति से तारीख ज़रूर पूछ लीजिए। किन फसलों की खरीदी होगी यह भी हर साल अलग हो सकता है।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- WHERE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📍</span>
      <h2>पंजीयन कहाँ कराएँ — और कहाँ फीस लगती है</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>केंद्र</th><th>शुल्क</th></tr>
      </thead>
      <tbody>
        <tr><td>ग्राम पंचायत / जनपद पंचायत कार्यालय</td><td class="healthy">निःशुल्क</td></tr>
        <tr><td>तहसील कार्यालय</td><td class="healthy">निःशुल्क</td></tr>
        <tr><td>सहकारी समिति / सहकारी विपणन संस्था</td><td class="healthy">निःशुल्क</td></tr>
        <tr><td>MP किसान ऐप (खुद अपने मोबाइल से)</td><td class="healthy">निःशुल्क</td></tr>
        <tr><td>MP ऑनलाइन कियोस्क</td><td class="diseased">अधिकतम ₹50</td></tr>
        <tr><td>कॉमन सर्विस सेंटर (CSC)</td><td class="diseased">अधिकतम ₹50</td></tr>
        <tr><td>निजी साइबर कैफे</td><td class="diseased">अधिकतम ₹50</td></tr>
      </tbody>
    </table>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        <strong>₹50 से ज़्यादा माँगना नियम के खिलाफ है।</strong> निजी केंद्रों के लिए यही अधिकतम सीमा तय है, और सरकारी केंद्रों पर एक रुपया भी नहीं लगता। ज़्यादा माँगे जाने पर रसीद माँगिए और तहसील कार्यालय या <strong>CM हेल्पलाइन 181</strong> पर शिकायत कीजिए।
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

  <!-- DOCUMENTS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📄</span>
      <h2>ज़रूरी दस्तावेज़</h2>
    </div>
    <ul>
      <li><strong>आधार कार्ड:</strong> पंजीयन में आधार सत्यापन (OTP या बायोमेट्रिक) अनिवार्य है।</li>
      <li><strong>समग्र सदस्य आईडी:</strong> मध्य प्रदेश के निवासी होने की पहचान।</li>
      <li><strong>ऋण पुस्तिका / खसरा-खतौनी की नकल:</strong> ज़मीन और बोई गई फसल का रकबा इसी से मिलान होता है।</li>
      <li><strong>बैंक पासबुक की कॉपी:</strong> खाता आधार से जुड़ा और चालू होना चाहिए।</li>
      <li><strong>आधार से जुड़ा मोबाइल नंबर:</strong> OTP, स्लॉट बुकिंग और भुगतान का SMS इसी पर आता है।</li>
      <li><strong>पासपोर्ट साइज़ फोटो।</strong></li>
    </ul>
    <p>
      जिन किसानों का पंजीयन पिछले सीज़न में हो चुका है, उन्हें आमतौर पर <strong>दोबारा सारे दस्तावेज़ जमा नहीं करने पड़ते</strong> — केवल जानकारी की पुष्टि और ज़रूरत हो तो सुधार करना होता है।
    </p>
    <div class="tip-box tip">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>पंजीयन तभी होगा जब भू-अभिलेख का नाम आधार के नाम से मिलेगा।</strong> यह सबसे आम अड़चन है। अगर खसरे में "रामप्रसाद" और आधार में "राम प्रसाद" है, तो पहले पटवारी से नाम दुरुस्त करा लीजिए — सीज़न शुरू होने के बाद यह सुधार कराने का समय नहीं मिलता।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- SIKMI -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🤝</span>
      <h2>सिकमी, बटाईदार, कोटवार और वन पट्टाधारी</h2>
    </div>
    <p>
      जिनके नाम ज़मीन नहीं है पर खेती वही करते हैं — उनके लिए नियम अलग है। <strong>सिकमी, बटाईदार, कोटवार और वन पट्टाधारी किसानों का पंजीयन केवल सहकारी समिति के केंद्रों पर होता है</strong>, MP ऑनलाइन कियोस्क या ऐप से नहीं। साथ ही इनके आवेदनों का <strong>राजस्व विभाग द्वारा शत-प्रतिशत सत्यापन</strong> कराया जाता है।
    </p>
    <p>
      यह नियम कड़ा ज़रूर है, पर इसकी वजह समझने लायक है: यही वह रास्ता है जिससे कोई और आपकी ज़मीन के नाम पर उपज बेच नहीं सकता। बटाईदार किसान को केंद्र पर <strong>बटाई का लिखित अनुबंध या समिति से मान्य दस्तावेज़</strong> साथ ले जाना चाहिए, वरना सत्यापन में आवेदन अटक जाता है।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- SLOT BOOKING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📱</span>
      <h2>स्लॉट बुकिंग — उपज ले जाने से पहले</h2>
    </div>
    <p>
      पंजीयन हो जाने के बाद उपज सीधे केंद्र पर नहीं ले जाई जाती। पहले <strong>स्लॉट बुक</strong> करना पड़ता है, यानी यह तय करना कि आप किस तारीख को, किस केंद्र पर, कितनी उपज लेकर आएँगे। तरीका यह है:
    </p>
    <ol>
      <li>आधिकारिक पोर्टल <a href="https://mpeuparjan.mp.gov.in/" target="_blank" rel="noopener"><strong>mpeuparjan.mp.gov.in</strong></a> पर जाकर सीज़न और फसल चुनें, फिर "किसान स्लॉट बुकिंग" पर जाएँ।</li>
      <li>किसान कोड / मोबाइल नंबर और कैप्चा भरकर <strong>OTP</strong> लें।</li>
      <li>आधार से जुड़े मोबाइल पर आए OTP से सत्यापन करें।</li>
      <li>अपनी <strong>तहसील, उपार्जन केंद्र और तारीख</strong> चुनें।</li>
      <li>बेची जाने वाली <strong>उपज की मात्रा</strong> भरें और समय चुनें।</li>
      <li>सुरक्षित करें और <strong>पावती (रसीद) का प्रिंट</strong> निकाल लें।</li>
    </ol>
    <p>
      केंद्र पर यही पावती दिखानी होती है। <strong>बुक किए गए दिन और समय पर ही उपज ले जाइए</strong> — तारीख निकल जाने पर स्लॉट रद्द हो जाता है और दोबारा बुक करना पड़ता है, जिसमें कई दिन लग सकते हैं।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- AT THE CENTRE + PAYMENT -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">⚖️</span>
      <h2>केंद्र पर क्या होता है और पैसा कब आता है</h2>
    </div>
    <ul>
      <li><strong>गुणवत्ता जाँच (FAQ मानक):</strong> नमी, टूटे दाने, मिट्टी-कंकड़ और सिकुड़े दानों की जाँच होती है। मानक से बाहर की उपज लौटा दी जाती है — इसलिए उपज साफ करके और अच्छी तरह सुखाकर ही ले जाएँ।</li>
      <li><strong>गिरदावरी का मिलान:</strong> आपके भू-अभिलेख में दर्ज बोई गई फसल और रकबे से मात्रा मिलाई जाती है। खसरे में फसल दर्ज न हो तो तुलाई नहीं होती।</li>
      <li><strong>तुलाई और पावती:</strong> तुलाई के बाद खरीदी की पावती मिलती है — इसे कटाई-बिक्री के पूरे रिकॉर्ड की तरह सँभालकर रखें।</li>
      <li><strong>भुगतान:</strong> राशि <strong>आधार से जुड़े बैंक खाते में DBT से</strong> आती है, सामान्यतः खरीदी के <strong>कुछ ही दिनों के भीतर</strong>। निष्क्रिय, संयुक्त और वॉलेट खाते इसके लिए मान्य नहीं हैं।</li>
      <li><strong>नकद कभी नहीं:</strong> ई-उपार्जन में भुगतान हमेशा बैंक खाते में होता है। केंद्र पर नकद देने या "कमीशन" माँगने वाला कोई भी व्यक्ति नियम के बाहर है।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        फसल का <strong>न्यूनतम समर्थन मूल्य हर सीज़न बदलता है</strong> और भारत सरकार की घोषणा से तय होता है। बेचने से पहले अपनी फसल का उस सीज़न का घोषित MSP <strong>mpeuparjan.mp.gov.in</strong> या अपनी सहकारी समिति से पक्का कर लीजिए। कुछ फसलों पर मध्य प्रदेश शासन अलग से बोनस भी देता है, जो MSP से अलग होता है।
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
      <li><strong>पंजीयन की तारीख निकाल देना</strong> — यही अकेली सबसे बड़ी वजह है जिससे किसान MSP से चूकते हैं। खिड़की बंद होने के बाद कोई रास्ता नहीं बचता।</li>
      <li><strong>गीली या बिना साफ की उपज ले जाना</strong> — नमी मानक से ज़्यादा निकली तो पूरी गाड़ी लौट आती है, और भाड़ा अलग से जाता है।</li>
      <li><strong>स्लॉट बुक किए बिना केंद्र पहुँच जाना</strong> — बिना पावती के तुलाई नहीं होती।</li>
      <li><strong>किसी और के नाम/खाते पर उपज बेचना</strong> — यह गंभीर अनियमितता है और भुगतान रुकने के साथ कानूनी कार्रवाई भी हो सकती है।</li>
      <li><strong>बैंक खाता बदलकर पोर्टल पर अपडेट न करना</strong> — पुराने बंद खाते में भेजा गया भुगतान लौट जाता है।</li>
      <li><strong>खसरे में फसल दर्ज कराए बिना पंजीयन करा लेना</strong> — गिरदावरी में फसल नहीं मिली तो मात्रा शून्य मानी जाती है।</li>
      <li><strong>पावती फेंक देना</strong> — भुगतान में देरी होने पर शिकायत की जड़ यही कागज़ होता है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CONCLUSION -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">✅</span>
      <h2>निष्कर्ष</h2>
    </div>
    <p>
      तीन बातें याद रखिए। पहली — <strong>पंजीयन की तारीख ही सब कुछ है</strong>; बाकी सब बाद में ठीक हो सकता है, यह नहीं। दूसरी — <strong>भू-अभिलेख का नाम और आधार का नाम मिलना चाहिए</strong>, और यह सुधार सीज़न से पहले करा लेना चाहिए। तीसरी — <strong>पंजीयन सरकारी केंद्रों पर मुफ्त है</strong>, निजी केंद्र पर अधिकतम ₹50; इससे ज़्यादा माँगा जाना शिकायत का विषय है।
    </p>
    <p><strong>पंजीयन करा लेना उस बीमे जैसा है जिसका प्रीमियम शून्य है — भाव गिरे तो यही काम आता है।</strong></p>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        उपार्जन की तारीखें, फसलों की सूची, गुणवत्ता मानक और समर्थन मूल्य हर सीज़न शासन की अधिसूचना से बदलते हैं। पंजीयन से पहले <strong>mpeuparjan.mp.gov.in</strong> और अपनी <strong>सहकारी समिति या तहसील कार्यालय</strong> से मौजूदा नियम ज़रूर पक्के कर लें। कृषि मित्र एक जानकारी देने वाला मंच है — हम न उपार्जन कराते हैं, न पंजीयन, न किसी सरकारी विभाग के एजेंट हैं।
      </div>
    </div>
  </section>
"""

FAQS = [
    ("MP में धान खरीदी 2026-27 कब से कब तक है?",
     "खरीफ विपणन वर्ष 2026-27 में धान की सरकारी खरीदी <strong>1 दिसंबर 2026 से 20 जनवरी 2027</strong> तक, <strong>सोमवार से शुक्रवार सुबह 8 से रात 8 बजे</strong> तक होगी, और इसके लिए स्लॉट बुकिंग 25 नवंबर 2026 से खुली है। धान कॉमन का समर्थन मूल्य <strong>₹2,441</strong> और ग्रेड-A का <strong>₹2,461</strong> प्रति क्विंटल है। ज्वार-बाजरा की खरीदी 23 नवंबर से 23 दिसंबर 2026 तक है। तारीखें आगे बढ़ सकती हैं, इसलिए अपनी सहकारी समिति से पुष्टि कर लें।"),
    ("mpeuparjan.nic.in नहीं खुल रहा — ई-उपार्जन का सही पोर्टल कौन-सा है?",
     "ई-उपार्जन का आधिकारिक पोर्टल अब <strong>mpeuparjan.mp.gov.in</strong> पर है। पुराना पता mpeuparjan.nic.in 1 दिसंबर 2026 को नहीं खुल रहा था। स्लॉट बुकिंग नए पते पर ही करें, और किसी अनजान वेबसाइट, लिंक या फोन कॉल पर अपना किसान कोड, आधार नंबर या OTP न बताएँ।"),
    ("MP e-Uparjan में पंजीयन कैसे करें?",
     "पंजीयन <strong>mpeuparjan.mp.gov.in</strong> पोर्टल पर या ग्राम पंचायत, तहसील कार्यालय, सहकारी समिति और MP किसान ऐप के ज़रिए कराया जाता है, और इन सरकारी केंद्रों पर यह <strong>पूरी तरह निःशुल्क</strong> है। पंजीयन के लिए आधार, समग्र आईडी, खसरा-खतौनी या ऋण पुस्तिका, बैंक पासबुक और आधार से जुड़ा मोबाइल नंबर चाहिए होता है।"),
    ("ई-उपार्जन पंजीयन की फीस कितनी है?",
     "सरकारी केंद्रों — ग्राम पंचायत, तहसील कार्यालय, सहकारी समिति और MP किसान ऐप — पर पंजीयन <strong>बिल्कुल मुफ्त</strong> है। MP ऑनलाइन कियोस्क, CSC और निजी साइबर कैफे पर <strong>अधिकतम ₹50</strong> लिया जा सकता है। इससे ज़्यादा माँगा जाए तो तहसील कार्यालय या CM हेल्पलाइन 181 पर शिकायत करें।"),
    ("ई-उपार्जन में स्लॉट बुकिंग कैसे करते हैं?",
     "पंजीयन के बाद <strong>mpeuparjan.mp.gov.in</strong> पर फसल चुनकर \"किसान स्लॉट बुकिंग\" में जाइए, किसान कोड या मोबाइल नंबर डालकर <strong>OTP से सत्यापन</strong> कीजिए, फिर तहसील, उपार्जन केंद्र, तारीख और उपज की मात्रा चुनकर पावती का प्रिंट निकाल लीजिए। केंद्र पर यही पावती दिखानी होती है और <strong>बुक किए गए दिन ही उपज ले जानी होती है</strong>।"),
    ("ई-उपार्जन का पैसा कितने दिन में आता है?",
     "भुगतान <strong>आधार से जुड़े बैंक खाते में DBT के ज़रिए, खरीदी के कुछ ही दिनों के भीतर</strong> आता है। खाता चालू और आधार से जुड़ा होना ज़रूरी है — <strong>निष्क्रिय, संयुक्त और वॉलेट खातों में भुगतान नहीं होता</strong>। ई-उपार्जन में नकद भुगतान कभी नहीं किया जाता।"),
    ("बटाईदार या सिकमी किसान ई-उपार्जन में पंजीयन कैसे कराए?",
     "<strong>सिकमी, बटाईदार, कोटवार और वन पट्टाधारी किसानों का पंजीयन केवल सहकारी समिति के केंद्रों पर होता है</strong> — MP ऑनलाइन कियोस्क या ऐप से नहीं। इनके आवेदनों का <strong>राजस्व विभाग द्वारा शत-प्रतिशत सत्यापन</strong> कराया जाता है, इसलिए बटाई का लिखित अनुबंध या समिति से मान्य दस्तावेज़ साथ ले जाना चाहिए।"),
    ("MP में गेहूं का पंजीयन कब शुरू होता है?",
     "रबी सीज़न में गेहूं का पंजीयन सामान्यतः <strong>फरवरी से मार्च</strong> के बीच होता है और खरीदी मार्च से मई तक चलती है; खरीफ में धान, ज्वार और बाजरा का पंजीयन आमतौर पर <strong>सितंबर-अक्टूबर</strong> में होता है। असली तारीखें हर साल शासन की अधिसूचना से तय होती हैं, इसलिए mpeuparjan.mp.gov.in या अपनी सहकारी समिति से पुष्टि ज़रूर करें।"),
    ("पंजीयन के बिना क्या समर्थन मूल्य पर फसल बेच सकते हैं?",
     "नहीं — <strong>पंजीयन के बिना उपार्जन केंद्र पर उपज तुली ही नहीं जाती</strong>, चाहे फसल कितनी भी अच्छी हो। पंजीयन की खिड़की बंद होने के बाद उस सीज़न में MSP पर बेचने का कोई रास्ता नहीं बचता, इसलिए तारीख निकलने से पहले पंजीयन करा लेना ही एकमात्र उपाय है।"),
    ("उपज केंद्र से लौटा दी जाए तो इसकी क्या वजह होती है?",
     "सबसे आम वजह है <strong>नमी का मानक से ज़्यादा होना</strong>, और उसके बाद टूटे दाने, मिट्टी-कंकड़ या सिकुड़े दानों का तय सीमा से अधिक निकलना। दूसरी बड़ी वजह है <strong>गिरदावरी का मिलान न होना</strong> — यानी आपके खसरे में वह फसल या रकबा दर्ज ही न होना। उपज साफ करके, अच्छी तरह सुखाकर ले जाना और खसरे में फसल की प्रविष्टि पहले करा लेना दोनों ज़रूरी हैं।"),
]

ARTICLE = {
    "slug": "mp-e-uparjan-panjiyan",
    "date": "2026-08-25",
    "date_modified": "2026-12-01",
    "date_label": "दिसंबर 2026",
    "read_time": 9,
    "word_count": 2400,
    "lang": "hi",

    "section": "सरकारी योजना",

    "state": "mp",
    "cat_label": "सरकारी योजना",
    "cat_query": "jankari",
    "breadcrumb_leaf": "MP ई-उपार्जन पंजीयन",

    # Romanised on purpose: searchers type "mpeuparjan", "mp e uparjan" and
    # "e uparjan 2026 27" in Latin script. During the Dec-Jan paddy season they
    # want slot booking and the buying dates, not registration (closed by then),
    # so the title follows the season. Switch it back to registration for the
    # rabi wheat window (Feb-Mar).
    "title": "MP e Uparjan 2026-27 (mpeuparjan): धान खरीदी, स्लॉट बुकिंग, भुगतान",
    "description": "धान खरीदी 1 दिसंबर से 20 जनवरी 2027, स्लॉट बुकिंग 25 नवंबर से। MSP ₹2,441/₹2,461, ज्वार-बाजरा 23 दिसंबर तक। नया पोर्टल mpeuparjan.mp.gov.in — स्टेप-बाय-स्टेप।",
    "keywords": "mp e uparjan, e uparjan 2026-27, एमपी ई उपार्जन पंजीयन, mpeuparjan.mp.gov.in, ई उपार्जन स्लॉट बुकिंग, धान खरीदी 2026-27 मध्य प्रदेश, समर्थन मूल्य पंजीयन मध्य प्रदेश, mp uparjan kisan panjiyan, गेहूं पंजीयन एमपी, धान उपार्जन मध्य प्रदेश, MSP par fasal bechna, e uparjan slot booking",

    "og_title": "MP ई-उपार्जन 2026-27 — धान खरीदी की तारीखें, स्लॉट बुकिंग और भुगतान | KrashiMitra.in",
    "og_desc": "धान खरीदी 1 दिसंबर 2026 से 20 जनवरी 2027, स्लॉट बुकिंग 25 नवंबर से, नया पोर्टल पता — और पंजीयन, कागज़, बटाईदार के नियम व भुगतान एक जगह।",
    "hero_image": ("images/articles/mp-e-uparjan-panjiyan.webp",
                   "भारत की एक अनाज मंडी में बोरों में भरा अनाज",
                   "एक अनाज मंडी का दृश्य — ई-उपार्जन इसी बिक्री का सरकारी, समर्थन मूल्य वाला रास्ता है।"),
    "headline": "MP ई-उपार्जन पंजीयन — समर्थन मूल्य पर फसल बेचने की पूरी प्रक्रिया",
    "headline_en": "MP e-Uparjan Registration — Selling Crops at MSP in Madhya Pradesh",
    "schema_desc": "मध्य प्रदेश के ई-उपार्जन (mpeuparjan.mp.gov.in) पर किसान पंजीयन, निःशुल्क और सशुल्क केंद्र, ज़रूरी दस्तावेज़, स्लॉट बुकिंग, उपार्जन केंद्र पर गुणवत्ता जाँच, सिकमी-बटाईदार किसानों के अलग नियम और DBT भुगतान की पूरी प्रक्रिया।",
    "schema_keywords": ["MP e-Uparjan", "ई-उपार्जन पंजीयन", "समर्थन मूल्य", "MSP",
                        "स्लॉट बुकिंग", "मध्य प्रदेश उपार्जन", "mpeuparjan.mp.gov.in"],

    "h1": "MP ई-उपार्जन पंजीयन",
    "h1_en": "MP e-Uparjan Registration — Selling Your Crop at MSP",
    "share_title": "MP ई-उपार्जन पंजीयन — समर्थन मूल्य पर फसल बेचने की पूरी प्रक्रिया",
    "hero_excerpt": "समर्थन मूल्य पर बेचने का एक ही रास्ता है — ई-उपार्जन। और उसमें चूकने की एक ही वजह होती है: पंजीयन की तारीख निकल जाना।",
    "lede_h2": "मंडी के भाव से नीचे बेचने की मजबूरी का सरकारी विकल्प",

    "badges": [("badge-location", "📍 मध्य प्रदेश"),
               ("badge-season", "🗓️ खरीफ व रबी दोनों"),
               ("badge-disease", "🧾 पंजीयन अनिवार्य")],

    "quick_facts": [("", "🆓", "निःशुल्क", "पंचायत, तहसील, समिति व ऐप पर"),
                    ("warn", "💳", "अधिकतम ₹50", "कियोस्क / CSC / साइबर कैफे"),
                    ("danger", "📅", "तारीख", "निकली तो उस सीज़न कोई रास्ता नहीं")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("wheat", "गेहूं का भाव"),
                   ("paddy-common", "धान का भाव"),
                   ("soyabean", "सोयाबीन का भाव"),
                   ("bengal-gram-gram-whole", "चना का भाव")],

    "card": {
        "emoji": "🧾", "bg": "#eff6ff", "accent": "#0369a1",
        "tag": "MP उपार्जन", "tag_bg": "#dbeafe", "tag_color": "#0369a1",
        "title": "MP ई-उपार्जन पंजीयन — समर्थन मूल्य पर फसल बेचने की पूरी प्रक्रिया",
        "cats": "jankari",
        "keywords": "mp e uparjan ई उपार्जन पंजीयन mpeuparjan slot booking स्लॉट बुकिंग समर्थन मूल्य MSP गेहूं धान बटाईदार सिकमी मध्य प्रदेश",
    },

    "related": [
        (f"{SITE}/articles/up-dhan-kharid-panjikaran", "#0369a1", "🧾", "UP धान · खरीद",
         "UP धान खरीद पंजीकरण — MSP ₹2,441 पर धान बेचने की पूरी प्रक्रिया"),
        (f"{SITE}/articles/kodo-kutki-ki-kheti-mp", "#a16207", "🌾", "मोटा अनाज · MP",
         "कोदो-कुटकी की खेती — बुवाई, उपज और ₹1,000 प्रति क्विंटल बोनस"),
        (f"{SITE}/articles/sharbati-gehun-mp", "#b45309", "🌾", "गेहूं · मध्य प्रदेश",
         "शरबती गेहूं (C-306) — बुवाई, सीमित सिंचाई और ऊँचे भाव का हिसाब"),
        (f"{SITE}/articles/mp-mukhyamantri-kisan-kalyan-yojana", "#1b7a3d", "💰", "MP · योजना",
         "मुख्यमंत्री किसान कल्याण योजना — MP के किसान को ₹12,000 सालाना"),
        (f"{SITE}/articles/enam-online-fasal-bechna", "#7c3aed", "🛒", "मंडी · ऑनलाइन",
         "e-NAM से ऑनलाइन फसल बेचना — पूरी प्रक्रिया"),
        (f"{SITE}/articles/pm-fasal-bima-yojana-2026", "#0f766e", "🛡️", "योजना · बीमा",
         "प्रधानमंत्री फसल बीमा योजना — प्रीमियम, दावा और अंतिम तारीख"),
        (f"{SITE}/articles/bhandaran-ghun-keet", "#a16207", "🏚️", "भंडारण · कीट",
         "भंडारण में घुन और कीट — अनाज को सुरक्षित रखने के उपाय"),
        (f"{SITE}/bhav/wheat", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "गेहूं का आज का मंडी भाव — राज्यवार LIVE रेट"),
        (f"{SITE}/articles/chhattisgarh-dhan-kharidi", "#0369a1", "🧾", "छत्तीसगढ़ · धान खरीदी",
         "छत्तीसगढ़ धान खरीदी 2026-27 — एग्री स्टैक पंजीयन 31 अक्टूबर तक"),
    ],
}
