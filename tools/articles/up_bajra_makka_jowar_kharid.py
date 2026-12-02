# -*- coding: utf-8 -*-
# ============================================================
# UP बाजरा, मक्का, ज्वार सरकारी खरीद 2026-27 — built 17 Nov 2026.
#
# Why this topic: GSC 1–14 Nov 2026 shows "bajra registration up online" and
# "bajra registration up" landing on up-dhan-kharid-panjikaran, a paddy page
# that never mentions bajra. The procurement window is open NOW and closes on
# 31 Dec 2026, and the same page answers the October–December window every
# year after.
#
# Sources (checked 17 Nov 2026):
#   • KMS 2026-27 MSP — CCEA 13 May 2026 (newsonair, Outlook Business):
#     bajra ₹2,900 (+₹125 over ₹2,775), maize ₹2,410 (+₹10 over ₹2,400),
#     jowar hybrid ₹4,023 (+₹324 over ₹3,699), jowar maldandi ₹4,073
#     (+₹324 over ₹3,749).
#   • UP cabinet approved the coarse-grain procurement policy on 9 Oct 2026
#     (UPTak 9 Oct 2026). Procurement 1 Oct – 31 Dec 2026; proposed centres
#     455 = bajra 300, jowar 80, maize 75; working target 2.85 LMT = bajra
#     2.20 lakh t, jowar 50,000 t, maize 15,000 t; district lists (bajra 33,
#     maize 25, jowar 13); online registration on fcs.up.gov.in; at the
#     centre: computerised verified khatauni, photo ID, Aadhaar; e-POP
#     biometric check on NIC software; payment to an Aadhaar-linked,
#     NPCI-mapped account verified on PFMS, within ~48 hours "as far as
#     possible" — Sandesh Wahak, Oct 2026.
#   • District example (Hathras, 18 Oct 2026, Dynamite News): Farmer ID
#     called mandatory; maize and bajra moisture max 14%; centres 9 am–5 pm,
#     closed Sundays and gazetted holidays; centres to keep electronic scale,
#     moisture meter, power duster, winnowing fan and e-POS; farmers not to
#     be turned back without reason.
#   • Coarse-grain uniform specification (Govt of India): moisture 14% for
#     jowar, bajra and maize.
#   • Helpline 1967 / 14445 and toll-free 1800 1800 150 — UP Food & Civil
#     Supplies, as on up_dhan_kharid_panjikaran.py.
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
      उत्तर प्रदेश में <strong>बाजरा, मक्का और ज्वार</strong> की सरकारी खरीद चल रही है — और यह <strong>31 दिसंबर 2026</strong> को बंद हो जाएगी। इस साल बाजरे का समर्थन मूल्य <strong>₹2,900 प्रति कुंतल</strong>, मक्का का <strong>₹2,410</strong> और ज्वार का <strong>₹4,023 (हाइब्रिड) व ₹4,073 (मालदांडी)</strong> है। यह भाव सिर्फ़ सरकारी क्रय केंद्र पर मिलता है, और केंद्र सिर्फ़ चुने हुए ज़िलों में खुले हैं।
    </p>
    <p>
      धान की खरीद के बारे में हर किसान जानता है, पर मोटे अनाज की खरीद के बारे में बहुत कम। नतीजा यह कि ज़्यादातर बाजरा और मक्का खेत पर ही व्यापारी के भाव पर बिक जाता है। इस लेख में है कि <strong>आपका ज़िला सूची में है या नहीं</strong>, पंजीकरण और फार्मर आईडी का नियम क्या है, केंद्र पर कौन-से कागज़ और कितनी नमी चलती है, पैसा कब आता है — और 31 दिसंबर से पहले किस क्रम में क्या करना है।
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

  <!-- KEY FACTS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📌</span>
      <h2>2026-27 की खरीद: एक नज़र में</h2>
    </div>
    <p>
      उत्तर प्रदेश मंत्रिमंडल ने <strong>9 अक्टूबर 2026</strong> को खरीफ विपणन वर्ष 2026-27 की मक्का, बाजरा और ज्वार की क्रय नीति को मंज़ूरी दी। खरीद <strong>1 अक्टूबर से मानी गई</strong> है और <strong>31 दिसंबर 2026</strong> तक चलेगी।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>बात</th><th>2026-27 का नियम</th></tr>
      </thead>
      <tbody>
        <tr><td>खरीद की अवधि</td><td><strong>1 अक्टूबर – 31 दिसंबर 2026</strong></td></tr>
        <tr><td>प्रस्तावित क्रय केंद्र</td><td>कुल 455 — बाजरा 300, ज्वार 80, मक्का 75</td></tr>
        <tr><td>खरीद का लक्ष्य (कार्यकारी)</td><td>2.85 लाख टन — बाजरा 2.20 लाख, ज्वार 50,000, मक्का 15,000 टन</td></tr>
        <tr><td>पंजीकरण</td><td>खाद्य एवं रसद विभाग का पोर्टल <strong>fcs.up.gov.in</strong></td></tr>
        <tr><td>केंद्र पर पहचान</td><td>e-POP मशीन पर आधार से अंगूठे का सत्यापन</td></tr>
        <tr><td>भुगतान</td><td>आधार से जुड़े खाते में PFMS से, यथासंभव <strong>48 घंटे</strong> में</td></tr>
      </tbody>
    </table>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        मक्का के पूरे प्रदेश में सिर्फ़ <strong>75 केंद्र</strong> और 15,000 टन का लक्ष्य है — यानी मक्का की सरकारी खरीद बहुत सीमित है। बाजरे के 300 केंद्र हैं, इसलिए सबसे बड़ा मौक़ा बाजरा किसानों के लिए है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- MSP -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">💰</span>
      <h2>बाजरा, मक्का और ज्वार का MSP 2026-27</h2>
    </div>
    <p>
      ये दरें केंद्रीय मंत्रिमंडल ने <strong>13 मई 2026</strong> को खरीफ विपणन वर्ष 2026-27 के लिए तय कीं, और उत्तर प्रदेश के क्रय केंद्र इन्हीं पर खरीदते हैं:
    </p>
    <table class="article-table">
      <thead>
        <tr><th>फसल</th><th>MSP 2026-27</th><th>2025-26</th><th>बढ़ोतरी</th></tr>
      </thead>
      <tbody>
        <tr><td>बाजरा</td><td><strong>₹2,900 / कुंतल</strong></td><td>₹2,775</td><td>+₹125</td></tr>
        <tr><td>मक्का</td><td><strong>₹2,410 / कुंतल</strong></td><td>₹2,400</td><td>+₹10</td></tr>
        <tr><td>ज्वार — हाइब्रिड</td><td><strong>₹4,023 / कुंतल</strong></td><td>₹3,699</td><td>+₹324</td></tr>
        <tr><td>ज्वार — मालदांडी</td><td><strong>₹4,073 / कुंतल</strong></td><td>₹3,749</td><td>+₹324</td></tr>
      </tbody>
    </table>
    <p>
      अपनी उपज का हिसाब ऐसे लगाइए — यह सिर्फ़ MSP का गुणा है, किसी कमाई का वादा नहीं:
    </p>
    <table class="article-table">
      <thead>
        <tr><th>मात्रा</th><th>बाजरा (₹2,900)</th><th>मक्का (₹2,410)</th><th>ज्वार हाइब्रिड (₹4,023)</th></tr>
      </thead>
      <tbody>
        <tr><td>1 किलो</td><td>₹29.00</td><td>₹24.10</td><td>₹40.23</td></tr>
        <tr><td>1 मन (40 किलो)</td><td>₹1,160</td><td>₹964</td><td>₹1,609.20</td></tr>
        <tr><td>10 कुंतल</td><td>₹29,000</td><td>₹24,100</td><td>₹40,230</td></tr>
        <tr><td>25 कुंतल</td><td>₹72,500</td><td>₹60,250</td><td>₹1,00,575</td></tr>
        <tr><td>50 कुंतल</td><td>₹1,45,000</td><td>₹1,20,500</td><td>₹2,01,150</td></tr>
      </tbody>
    </table>
    <p>
      आज खुली मंडी में भाव क्या चल रहा है, यह <a href="https://krashimitra.in/bhav/bajra-pearl-millet-cumbu">बाजरे का मंडी भाव</a>, <a href="https://krashimitra.in/bhav/maize">मक्का का मंडी भाव</a> और <a href="https://krashimitra.in/bhav/jowar-sorghum">ज्वार का मंडी भाव</a> पर देखिए। ये भाव सिर्फ़ जानकारी के लिए हैं, बेचने या रोकने की सलाह नहीं।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- DISTRICTS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗺️</span>
      <h2>किन ज़िलों में कौन-सी फसल खरीदी जा रही है</h2>
    </div>
    <p>
      मोटे अनाज के केंद्र वहीं खोले जाते हैं जहाँ उस फसल की आवक अच्छी होती है। क्रय नीति में शामिल ज़िले ये हैं — अपना ज़िला और अपनी फसल, दोनों देखिए:
    </p>
    <table class="article-table">
      <thead>
        <tr><th>फसल</th><th>ज़िले</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>बाजरा</strong> (33 ज़िले)</td><td>बुलंदशहर, रामपुर, संभल, अमरोहा, बरेली, बदायूं, शाहजहांपुर, हरदोई, उन्नाव, आगरा, मथुरा, फिरोजाबाद, मैनपुरी, अलीगढ़, एटा, कासगंज, हाथरस, कानपुर नगर, कानपुर देहात, इटावा, फर्रुखाबाद, औरैया, कन्नौज, बलिया, जौनपुर, गाजीपुर, मिर्जापुर, प्रयागराज, कौशाम्बी, फतेहपुर, जालौन, चित्रकूट, हमीरपुर</td></tr>
        <tr><td><strong>मक्का</strong> (25 ज़िले)</td><td>बुलंदशहर, बदायूं, हरदोई, उन्नाव, मैनपुरी, आगरा, फिरोजाबाद, अलीगढ़, एटा, कासगंज, हाथरस, कानपुर नगर, कानपुर देहात, इटावा, औरैया, फर्रुखाबाद, कन्नौज, बहराइच, गोंडा, देवरिया, बलिया, जौनपुर, मिर्जापुर, सोनभद्र, ललितपुर</td></tr>
        <tr><td><strong>ज्वार</strong> (13 ज़िले)</td><td>उन्नाव, हरदोई, फिरोजाबाद, कानपुर नगर, कानपुर देहात, फतेहपुर, मिर्जापुर, झांसी, जालौन, बांदा, हमीरपुर, महोबा, चित्रकूट</td></tr>
      </tbody>
    </table>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        केंद्रों की संख्या और जगह <strong>प्रस्तावित</strong> थीं और ज़िला स्तर पर बदल सकती हैं। आपके ब्लॉक में केंद्र कहाँ है, यह fcs.up.gov.in पर "क्रय केन्द्रों की सूची" में, या अपने <strong>ज़िला खाद्य विपणन अधिकारी</strong> के कार्यालय से पता कीजिए। ज़िला सूची में नहीं है तो वहाँ सरकारी केंद्र पर यह फसल नहीं खरीदी जा रही।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- COMPARISON -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📊</span>
      <h2>क्रय केंद्र बनाम खेत पर व्यापारी</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>बिंदु</th><th>✅ सरकारी क्रय केंद्र</th><th>❌ खेत पर व्यापारी</th></tr>
      </thead>
      <tbody>
        <tr><td>भाव</td><td class="healthy">MSP तय — बाजरा ₹2,900, मोल-भाव नहीं</td><td class="diseased">उस दिन जो वह बोले</td></tr>
        <tr><td>तौल</td><td class="healthy">इलेक्ट्रॉनिक काँटा, पर्ची के साथ</td><td class="diseased">उसका काँटा, अक्सर बिना पर्ची</td></tr>
        <tr><td>नमी की जाँच</td><td class="healthy">नमी मापक यंत्र, 14% तक मान्य</td><td class="diseased">"गीला है" कहकर अंदाज़े से कटौती</td></tr>
        <tr><td>भुगतान</td><td class="healthy">आधार से जुड़े खाते में सीधा</td><td class="diseased">नकद या उधार</td></tr>
        <tr><td>शर्त</td><td class="diseased">पंजीकरण/फार्मर आईडी, सूची वाला ज़िला, साफ़-सूखा दाना</td><td class="healthy">कोई शर्त नहीं</td></tr>
      </tbody>
    </table>
    <p>
      मोटे अनाज में व्यापारी की सबसे बड़ी ताक़त यह है कि सरकारी केंद्र दूर और कम हैं। पर जिन ज़िलों में केंद्र खुला है, वहाँ दो-तीन दिन की तैयारी से पूरी उपज समर्थन मूल्य पर बिक सकती है।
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

  <!-- FARMER ID + REGISTRATION -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🪪</span>
      <h2>फार्मर आईडी और पंजीकरण — क्या ज़रूरी है</h2>
    </div>
    <p>
      क्रय नीति के अनुसार बेचने के लिए किसान को खाद्य एवं रसद विभाग के पोर्टल <strong>fcs.up.gov.in</strong> पर ऑनलाइन पंजीकरण कराना होता है। इस सीज़न में धान की तरह मोटे अनाज की खरीद में भी <strong>एग्रीस्टैक फार्मर आईडी</strong> की भूमिका बढ़ी है — कुछ ज़िलों (जैसे हाथरस) की सूचना में फार्मर आईडी को अनिवार्य बताया गया है।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>आपकी स्थिति</th><th>क्या करें</th></tr>
      </thead>
      <tbody>
        <tr><td>फार्मर आईडी बनी है</td><td>नंबर साथ रखिए; केंद्र प्रभारी से पूछिए कि आपके ज़िले में अलग पंजीकरण भी चाहिए या नहीं</td></tr>
        <tr><td>फार्मर आईडी नहीं बनी</td><td>fcs.up.gov.in या UP Kisan Mitra ऐप पर पंजीकरण कीजिए, और साथ में आईडी के लिए लेखपाल या जन सेवा केंद्र से संपर्क कीजिए</td></tr>
        <tr><td>धान के लिए पहले से पंजीकरण है</td><td>बाजरा/मक्का/ज्वार का रकबा और फसल उसी पंजीकरण में जुड़वानी पड़ सकती है — केंद्र या ज़िला कार्यालय से पुष्टि कीजिए</td></tr>
      </tbody>
    </table>
    <p>
      फार्मर आईडी क्या है और कैसे बनती है, यह <a href="https://krashimitra.in/articles/kisan-pehchan-patra-agristack">किसान पहचान पत्र (Farmer ID) वाले लेख</a> में है।
    </p>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        फार्मर आईडी और पंजीकरण का नियम ज़िला स्तर पर अलग तरह से लागू हो सकता है। ट्रॉली भरने से पहले अपने <strong>क्रय केंद्र प्रभारी या ज़िला खाद्य विपणन अधिकारी</strong> से एक बार फ़ोन पर पुष्टि कर लीजिए।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- HOW TO REGISTER -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">💻</span>
      <h2>पंजीकरण कैसे करें — स्टेप-बाय-स्टेप</h2>
    </div>
    <p>
      पंजीकरण धान और गेहूं वाली उसी <strong>ई-क्रय प्रणाली</strong> से होता है, और <strong>निःशुल्क</strong> है:
    </p>
    <ol>
      <li><strong>पोर्टल खोलिए:</strong> fcs.up.gov.in पर "खरीद हेतु किसान पंजीकरण" का लिंक, या UP Kisan Mitra मोबाइल ऐप।</li>
      <li><strong>आधार और OTP:</strong> आधार नंबर डालिए, आधार से जुड़े मोबाइल पर आया OTP भरिए।</li>
      <li><strong>फसल चुनिए:</strong> बाजरा, मक्का या ज्वार — जो बेचना है।</li>
      <li><strong>ज़मीन का ब्योरा:</strong> ज़िला, तहसील, गाँव, खतौनी का खाता संख्या, गाटा संख्या और उस फसल का रकबा।</li>
      <li><strong>बैंक का ब्योरा:</strong> खाता संख्या और IFSC — वही खाता जो आधार से जुड़ा (NPCI मैप्ड) है।</li>
      <li><strong>फाइनल लॉक और प्रिंट:</strong> ब्योरा जाँचकर आवेदन लॉक कीजिए। लॉक किए बिना पंजीकरण अधूरा रहता है। प्रिंट सँभालकर रखिए।</li>
    </ol>
    <p>
      लॉक के बाद खतौनी का रकबा राजस्व अभिलेख से मिलाया जाता है और स्थिति UP Kisan Mitra ऐप में दिखती है। विभाग की ई-क्रय प्रणाली रोज़ <strong>रात 9 से 10 बजे</strong> रखरखाव के लिए बंद रहती है। स्टेटस देखने और अस्वीकार होने पर क्या करें, इसका पूरा तरीक़ा <a href="https://krashimitra.in/articles/up-dhan-kharid-panjikaran">UP धान खरीद पंजीकरण</a> वाले लेख में है — प्रक्रिया वही है।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- DOCUMENTS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📋</span>
      <h2>क्रय केंद्र पर कौन-से कागज़ ले जाएँ</h2>
    </div>
    <p>
      क्रय नीति के अनुसार केंद्र पर खरीद इन्हीं कागज़ों के आधार पर होती है:
    </p>
    <table class="article-table">
      <thead>
        <tr><th>दस्तावेज़</th><th>किसलिए</th><th>ध्यान रखने की बात</th></tr>
      </thead>
      <tbody>
        <tr><td>कंप्यूटरीकृत सत्यापित खतौनी</td><td>ज़मीन और रकबा</td><td>हाथ से लिखी नक़ल नहीं, कंप्यूटर वाली</td></tr>
        <tr><td>आधार कार्ड</td><td>e-POP पर अंगूठे का सत्यापन</td><td>किसान खुद मौजूद रहें</td></tr>
        <tr><td>फोटो वाला पहचान पत्र</td><td>पहचान</td><td>वोटर कार्ड या कोई सरकारी फोटो आईडी</td></tr>
        <tr><td>फार्मर आईडी नंबर / पंजीकरण प्रिंट</td><td>सिस्टम में आपका रिकॉर्ड</td><td>दोनों में से जो लागू हो</td></tr>
        <tr><td>बैंक पासबुक</td><td>भुगतान का खाता मिलाने के लिए</td><td>खाता आधार से जुड़ा और चालू हो</td></tr>
      </tbody>
    </table>
  </section>

  <hr class="section-divider" />

  <!-- AT THE CENTRE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">⚖️</span>
      <h2>केंद्र पर क्या होता है: नमी 14% का नियम</h2>
    </div>
    <p>
      केंद्र पर पहले नमी और सफ़ाई की जाँच होती है, फिर इलेक्ट्रॉनिक काँटे पर तौल, फिर e-POP मशीन पर आधार से अंगूठे का सत्यापन, और अंत में तौल पर्ची। केंद्र सुबह <strong>9 से शाम 5 बजे</strong> तक खुले रहते हैं; रविवार और राजपत्रित अवकाश पर बंद।
    </p>
    <ul>
      <li><strong>नमी 14% तक:</strong> भारत सरकार के मोटे अनाज मानक में बाजरा, मक्का और ज्वार — तीनों की अधिकतम नमी 14% है। इससे ऊपर का दाना लौटाया जा सकता है।</li>
      <li><strong>धूप में सुखाइए:</strong> दाने को तिरपाल पर पतली परत में फैलाकर दो-तीन दिन धूप दीजिए। दाँत से दबाने पर "कट" की आवाज़ के साथ टूटे, तो दाना सूखा है — फिर भी केंद्र का यंत्र ही अंतिम है।</li>
      <li><strong>ओसाई और छनाई:</strong> मिट्टी, कंकड़, भुट्टे के छिलके और डंठल निकालकर ले जाइए। केंद्रों पर पावर डस्टर और पंखा रखने का निर्देश है, पर साफ़ माल का नंबर जल्दी आता है।</li>
      <li><strong>मक्का में फफूंद:</strong> गीले भुट्टे ढेर में रखे रहें तो दाने में फफूंद लगती है और वह क्षतिग्रस्त दाने में गिना जाता है। भुट्टे पूरी तरह सूखने पर ही दाने निकालिए।</li>
      <li><strong>पर्ची लेकर ही लौटिए:</strong> तौल पर्ची और खरीद रसीद भुगतान की हर शिकायत का आधार है।</li>
    </ul>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        ज़िलों को निर्देश है कि केंद्र पर <strong>इलेक्ट्रॉनिक काँटा, नमी मापक यंत्र, पावर डस्टर, पंखा और e-POS मशीन</strong> उपलब्ध हों, और किसानों को <strong>बिना कारण केंद्र से वापस न किया जाए</strong>। ऐसा हो तो शिकायत कीजिए।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- PAYMENT -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🏦</span>
      <h2>पैसा कब और कैसे आता है</h2>
    </div>
    <p>
      भुगतान उसी बैंक खाते में जाता है जो <strong>आधार से जुड़ा और NPCI पर मैप्ड</strong> हो। खाते का सत्यापन भारत सरकार के <strong>PFMS पोर्टल</strong> पर होता है, और उसके बाद यथासंभव <strong>48 घंटे के भीतर</strong> पैसा सीधे खाते में भेजा जाता है। केंद्र पर नकद भुगतान नहीं होता।
    </p>
    <ul>
      <li><strong>खाता आधार से मैप्ड न हो:</strong> PFMS पर भुगतान रुक जाता है — सबसे आम वजह।</li>
      <li><strong>खाता निष्क्रिय हो या KYC अधूरी:</strong> रकम लौट आती है।</li>
      <li><strong>पंजीकरण किसी के नाम, खाता किसी और का:</strong> भुगतान अटकता है।</li>
      <li><strong>देर होने पर:</strong> तौल पर्ची और पंजीकरण/फार्मर आईडी नंबर लेकर ज़िला खाद्य विपणन अधिकारी से मिलिए, या हेल्पलाइन <strong>1967 / 14445</strong> अथवा टोल-फ्री <strong>1800 1800 150</strong> पर शिकायत कीजिए।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- MAIZE NOTE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌽</span>
      <h2>मक्का किसान ख़ास ध्यान दें</h2>
    </div>
    <p>
      इस साल मक्का का MSP सिर्फ़ <strong>₹10</strong> बढ़ा है, और पूरे प्रदेश में मक्का के लिए सिर्फ़ <strong>75 केंद्र</strong> हैं। साथ ही इथेनॉल बनाने वाली इकाइयों की वजह से मक्का की खुली माँग भी बनी हुई है — यह किस तरह भाव पर असर डालती है, यह <a href="https://krashimitra.in/articles/makka-ethanol-maang">मक्का और इथेनॉल की माँग</a> में समझाया गया है।
    </p>
    <p>
      इसलिए मक्का में फ़ैसला सिर्फ़ MSP देखकर न कीजिए। अपने नज़दीकी केंद्र की दूरी, भाड़ा, और उसी दिन का मंडी भाव — तीनों मिलाकर देखिए। KrashiMitra किसी को बेचने या रोकने की सलाह नहीं देता; हम सिर्फ़ जानकारी रखते हैं ताकि फ़ैसला आप पूरी तस्वीर देखकर करें।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- SHARECROPPER -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🤝</span>
      <h2>बटाईदार और संयुक्त खाते वाले किसान</h2>
    </div>
    <ul>
      <li><strong>बटाईदार:</strong> खतौनी ज़मीन मालिक की है, इसलिए बटाई का लिखित अनुबंध रखिए। ऐसे आवेदनों का सत्यापन राजस्व विभाग करता है और समय ज़्यादा लगता है — 31 दिसंबर को देखते हुए आज ही आवेदन कीजिए।</li>
      <li><strong>एक रकबे पर दो दावे नहीं:</strong> मालिक और बटाईदार दोनों उसी ज़मीन का पंजीकरण कराएँ तो दोनों अटकते हैं।</li>
      <li><strong>संयुक्त खतौनी:</strong> हर हिस्सेदार अपने हिस्से के रकबे पर ही बेच सकता है।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        बटाईदार पंजीकरण के नियम हर साल की क्रय नीति में बदल सकते हैं। अपनी तहसील या ज़िला खाद्य विपणन अधिकारी से मौजूदा नियम की पुष्टि कीजिए।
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
      <li><strong>दिसंबर के आख़िरी हफ़्ते का इंतज़ार करना</strong> — खरीद 31 दिसंबर को बंद होती है। आख़िरी दिनों में भीड़, बोरे की कमी और सत्यापन की देरी, तीनों बढ़ती हैं।</li>
      <li><strong>ज़िला सूची देखे बिना ट्रॉली भरना</strong> — आपके ज़िले में आपकी फसल का केंद्र न हो तो भाड़ा बेकार जाता है।</li>
      <li><strong>पंजीकरण लॉक न करना</strong> — अधूरा आवेदन सिस्टम में गिना नहीं जाता।</li>
      <li><strong>गीला दाना ले जाना</strong> — 14% से ऊपर नमी पर ट्रॉली लौट सकती है।</li>
      <li><strong>हाथ से लिखी खतौनी ले जाना</strong> — नीति में कंप्यूटरीकृत सत्यापित खतौनी लिखी है।</li>
      <li><strong>किसी और के नाम या खाते से बेचना</strong> — अंगूठा आपका लगता है, तो बिक्री भी आपके नाम से हो।</li>
      <li><strong>पंजीकरण के पैसे देना</strong> — सरकार की ओर से पंजीकरण मुफ़्त है; OTP किसी को न बताइए।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📅</span>
      <h2>31 दिसंबर से पहले — कब क्या करें</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>आज ही</td><td>ज़िला सूची में अपनी फसल देखना; नज़दीकी क्रय केंद्र का पता और समय पूछना</td></tr>
        <tr><td>अगले 2–3 दिन</td><td>फार्मर आईडी की स्थिति देखना; fcs.up.gov.in या UP Kisan Mitra पर पंजीकरण, लॉक और प्रिंट</td></tr>
        <tr><td>साथ-साथ</td><td>बैंक में आधार-मैपिंग और KYC जाँचना; कंप्यूटरीकृत खतौनी निकलवाना</td></tr>
        <tr><td>केंद्र जाने से पहले</td><td>दाना धूप में सुखाना, ओसाई-छनाई; केंद्र प्रभारी से फ़ोन पर पुष्टि</td></tr>
        <tr><td>केंद्र पर</td><td>नमी जाँच, तौल, e-POP पर अंगूठा, तौल पर्ची और रसीद</td></tr>
        <tr><td>बिक्री के 48 घंटे बाद</td><td>खाते में भुगतान देखना; न आए तो शिकायत</td></tr>
        <tr><td><strong>31 दिसंबर 2026</strong></td><td>इस सीज़न की खरीद बंद</td></tr>
      </tbody>
    </table>
    <p>
      अगला बड़ा मौक़ा गेहूं का है। रबी 2027-28 में गेहूं का MSP ₹2,610 है, और उसकी तैयारी अभी से कैसे करें, यह <a href="https://krashimitra.in/articles/up-gehun-kharid-panjikaran">UP गेहूं खरीद पंजीकरण 2027-28</a> में है।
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
      तीन बातें याद रखिए। पहली — <strong>बाजरा ₹2,900, मक्का ₹2,410 और ज्वार ₹4,023–₹4,073</strong> का समर्थन मूल्य सिर्फ़ सूची वाले ज़िलों के सरकारी केंद्रों पर मिलता है, और खरीद <strong>31 दिसंबर 2026</strong> को बंद होगी। दूसरी — <strong>फार्मर आईडी या fcs.up.gov.in पर पंजीकरण</strong> और आधार से जुड़ा बैंक खाता, दोनों के बिना केंद्र पर तौल नहीं होती। तीसरी — दाना <strong>14% नमी</strong> से नीचे और साफ़ हो, तो केंद्र से लौटने का सबसे बड़ा कारण ख़त्म हो जाता है।
    </p>
    <p><strong>तारीख़ 31 दिसंबर है — तैयारी आज से।</strong></p>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        यह लेख सामान्य जानकारी के लिए है। समर्थन मूल्य, तारीख़ें, ज़िले, केंद्र और पंजीकरण के नियम शासन की क्रय नीति से तय होते हैं और बदल सकते हैं। KrashiMitra न सरकारी एजेंट है, न किसी की फसल खरीदता या बिकवाता है, और न पंजीकरण करता है — अंतिम पुष्टि हमेशा <strong>fcs.up.gov.in</strong>, अपने क्रय केंद्र या ज़िला खाद्य विपणन अधिकारी से कीजिए।
      </div>
    </div>
  </section>
"""

FAQS = [
    ("UP में बाजरा, मक्का और ज्वार की सरकारी खरीद कब तक है?",
     "खरीफ विपणन वर्ष 2026-27 में उत्तर प्रदेश में मक्का, बाजरा और ज्वार की खरीद <strong>1 अक्टूबर से 31 दिसंबर 2026</strong> तक है। क्रय नीति को राज्य मंत्रिमंडल ने 9 अक्टूबर 2026 को मंज़ूरी दी। केंद्र सुबह 9 से शाम 5 बजे तक खुलते हैं और रविवार को बंद रहते हैं।"),
    ("बाजरे का सरकारी रेट 2026 में कितना है?",
     "खरीफ विपणन वर्ष 2026-27 के लिए बाजरे का समर्थन मूल्य <strong>₹2,900 प्रति कुंतल</strong> है, जो पिछले साल के ₹2,775 से ₹125 ज़्यादा है। मक्का का MSP ₹2,410 और ज्वार का ₹4,023 (हाइब्रिड) व ₹4,073 (मालदांडी) प्रति कुंतल है।"),
    ("UP में बाजरा बेचने का पंजीकरण कैसे करें?",
     "पंजीकरण खाद्य एवं रसद विभाग के पोर्टल <strong>fcs.up.gov.in</strong> या <strong>UP Kisan Mitra</strong> ऐप पर होता है और यह निःशुल्क है। आधार-OTP से सत्यापन, फिर फसल, खतौनी का खाता-गाटा नंबर, रकबा और आधार से जुड़ा बैंक खाता भरकर आवेदन फाइनल लॉक कीजिए। फार्मर आईडी हो तो उसका नंबर भी साथ रखिए।"),
    ("किन ज़िलों में बाजरा सरकारी केंद्र पर बिकता है?",
     "2026-27 में बाजरे की खरीद <strong>33 ज़िलों</strong> में है, जिनमें आगरा, मथुरा, अलीगढ़, हाथरस, एटा, कासगंज, फिरोजाबाद, मैनपुरी, बदायूं, बरेली, संभल, अमरोहा, रामपुर, बुलंदशहर, इटावा, औरैया, कन्नौज, फर्रुखाबाद, कानपुर, उन्नाव, हरदोई, प्रयागराज, जालौन और हमीरपुर शामिल हैं। पूरी सूची और अपने ब्लॉक का केंद्र fcs.up.gov.in या ज़िला खाद्य विपणन अधिकारी से देखिए।"),
    ("क्या फार्मर आईडी के बिना बाजरा या मक्का सरकारी केंद्र पर बिकेगा?",
     "इस सीज़न में खरीद फार्मर आईडी और विभाग के पंजीकरण से जुड़ी है, और कुछ ज़िलों की सूचना में <strong>फार्मर आईडी को अनिवार्य</strong> बताया गया है। फार्मर आईडी न हो तो fcs.up.gov.in पर पंजीकरण कराइए और अपने केंद्र प्रभारी से पुष्टि कीजिए कि आपके ज़िले में वह काफ़ी है या नहीं।"),
    ("मक्का और बाजरे में कितनी नमी चलती है?",
     "सरकारी खरीद में बाजरा, मक्का और ज्वार की अधिकतम नमी <strong>14%</strong> है। इससे ऊपर का दाना केंद्र से लौटाया जा सकता है, इसलिए तिरपाल पर पतली परत में दो-तीन दिन धूप देकर और ओसाई-छनाई करके ही ले जाइए।"),
    ("बाजरा बेचने के बाद पैसा कितने दिन में आता है?",
     "भुगतान आधार से जुड़े और NPCI पर मैप्ड बैंक खाते में <strong>PFMS से</strong> जाता है, और निर्देश यथासंभव <strong>48 घंटे के भीतर</strong> भुगतान का है। खाता आधार से न जुड़ा हो, निष्क्रिय हो या KYC अधूरी हो तो भुगतान अटक सकता है।"),
    ("बाजरा-मक्का खरीद की शिकायत कहाँ करें?",
     "उत्तर प्रदेश खाद्य एवं रसद विभाग की हेल्पलाइन <strong>1967 / 14445</strong> और टोल-फ्री नंबर <strong>1800 1800 150</strong> है। तौल पर्ची, रसीद और पंजीकरण या फार्मर आईडी नंबर लेकर ज़िला खाद्य विपणन अधिकारी से भी मिल सकते हैं।"),
]

ARTICLE = {
    "slug": "up-bajra-makka-jowar-kharid",
    "date": "2026-11-17",
    "date_modified": "2026-11-17",
    "date_label": "नवंबर 2026",
    "read_time": 10,
    "word_count": 2400,
    "lang": "hi",

    "section": "सरकारी योजना",

    "state": "up",
    "cat_label": "सरकारी योजना",
    "cat_query": "jankari",
    "breadcrumb_leaf": "UP बाजरा-मक्का-ज्वार खरीद",

    "title": "UP बाजरा, मक्का, ज्वार खरीद 2026-27: MSP ₹2,900, 31 दिसंबर तक",
    "description": "बाजरा ₹2,900, मक्का ₹2,410, ज्वार ₹4,023/कुंतल। 33 ज़िलों में बाजरा खरीद, fcs.up.gov.in पर पंजीकरण, फार्मर आईडी, 14% नमी और 48 घंटे में भुगतान।",
    "keywords": "up बाजरा खरीद पंजीकरण, bajra registration up online, bajra kharid up 2026, मक्का खरीद यूपी, ज्वार खरीद उत्तर प्रदेश, fcs.up.gov.in बाजरा, बाजरा MSP 2900, makka msp 2410, jowar msp 4023, moota anaj kharid up, बाजरा क्रय केंद्र, coarse grain procurement uttar pradesh",

    "og_title": "UP बाजरा, मक्का, ज्वार खरीद 2026-27: MSP ₹2,900, 31 दिसंबर तक",
    "og_desc": "बाजरा ₹2,900, मक्का ₹2,410, ज्वार ₹4,023/कुंतल। 33 ज़िलों में बाजरा खरीद, fcs.up.gov.in पर पंजीकरण, फार्मर आईडी, 14% नमी और 48 घंटे में भुगतान।",
    "hero_image": ("images/articles/up-bajra-makka-jowar-kharid.webp",
                   "खेत में पकती ज्वार की बालियाँ",
                   "ज्वार (सोरघम) की पकती बालियाँ — आंध्र प्रदेश के तडपत्री की तस्वीर। उत्तर प्रदेश के मोटे अनाज या क्रय केंद्र की कोई मुक्त-लाइसेंस तस्वीर उपलब्ध नहीं है।"),
    "headline": "UP बाजरा, मक्का, ज्वार सरकारी खरीद 2026-27 — MSP, ज़िले, पंजीकरण और भुगतान",
    "headline_en": "UP Bajra, Maize &amp; Jowar Procurement 2026-27 — MSP, Districts, Registration",
    "schema_desc": "उत्तर प्रदेश में खरीफ विपणन वर्ष 2026-27 में बाजरा (₹2,900), मक्का (₹2,410) और ज्वार (₹4,023/₹4,073) की समर्थन मूल्य पर खरीद — 1 अक्टूबर से 31 दिसंबर 2026, ज़िलों की सूची, fcs.up.gov.in पर पंजीकरण, फार्मर आईडी, दस्तावेज़, 14% नमी और भुगतान।",
    "schema_keywords": ["बाजरा खरीद", "मक्का खरीद", "ज्वार खरीद", "UP coarse grain procurement",
                        "MSP 2026-27", "fcs.up.gov.in", "उत्तर प्रदेश"],

    "h1": "UP बाजरा, मक्का, ज्वार खरीद 2026-27",
    "h1_en": "Selling Bajra, Maize &amp; Jowar at MSP in Uttar Pradesh",
    "share_title": "UP बाजरा, मक्का, ज्वार सरकारी खरीद 2026-27 — MSP ₹2,900, खरीद 31 दिसंबर तक",
    "hero_excerpt": "बाजरा ₹2,900, मक्का ₹2,410, ज्वार ₹4,023 — यह भाव सिर्फ़ सूची वाले ज़िलों के सरकारी केंद्र पर, और सिर्फ़ 31 दिसंबर तक।",
    "lede_h2": "धान सब जानते हैं, मोटे अनाज की खरीद बहुत कम",

    "badges": [("badge-location", "📍 उत्तर प्रदेश"),
               ("badge-season", "🗓️ 1 अक्टूबर – 31 दिसंबर"),
               ("badge-disease", "🪪 फार्मर आईडी या पंजीकरण")],

    "quick_facts": [("", "💰", "₹2,900", "बाजरे का MSP 2026-27, प्रति कुंतल"),
                    ("warn", "📅", "31 दिसंबर", "इस सीज़न की खरीद की अंतिम तारीख़"),
                    ("danger", "💧", "14%", "इससे ज़्यादा नमी पर दाना वापस")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("bajra-pearl-millet-cumbu", "बाजरे का भाव"),
                   ("maize", "मक्का का भाव"),
                   ("jowar-sorghum", "ज्वार का भाव")],

    "card": {
        "emoji": "🧾", "bg": "#fff7ed", "accent": "#c2410c",
        "tag": "UP मोटा अनाज खरीद", "tag_bg": "#fed7aa", "tag_color": "#9a3412",
        "title": "UP बाजरा, मक्का, ज्वार सरकारी खरीद 2026-27 — MSP ₹2,900, खरीद 31 दिसंबर तक",
        "cats": "jankari",
        "keywords": "up बाजरा खरीद पंजीकरण bajra registration makka jowar kharid fcs up gov in क्रय केंद्र समर्थन मूल्य MSP 2900 2410 4023 नमी 14% फार्मर आईडी उत्तर प्रदेश",
    },

    "related": [
        (f"{SITE}/articles/up-dhan-kharid-panjikaran", "#0369a1", "🧾", "UP · धान खरीद",
         "UP धान खरीद पंजीकरण 2026-27 — MSP ₹2,441 पर धान बेचने की पूरी प्रक्रिया"),
        (f"{SITE}/articles/up-gehun-kharid-panjikaran", "#a16207", "🧾", "UP · गेहूं खरीद",
         "UP गेहूं खरीद पंजीकरण 2027-28 — MSP ₹2,610 पर गेहूं बेचने की तैयारी"),
        (f"{SITE}/articles/kisan-pehchan-patra-agristack", "#7c3aed", "🪪", "योजना · फार्मर आईडी",
         "किसान पहचान पत्र (Farmer ID) — क्या चाहिए, कहाँ बनता है"),
        (f"{SITE}/articles/makka-ethanol-maang", "#ca8a04", "🌽", "मक्का · बाज़ार",
         "मक्के का भाव और एथेनॉल — नया खरीदार कहाँ से आया"),
        (f"{SITE}/articles/bajra-jogiya-rog-rajasthan", "#15803d", "🌾", "बाजरा · रोग",
         "बाजरे में जोगिया रोग (हरी बाली) — पहचान और बचाव"),
        (f"{SITE}/articles/bhandaran-ghun-keet", "#b45309", "🏚️", "अनाज · भंडारण",
         "अनाज में घुन — भंडारण के कीट रोकने का पूरा तरीका"),
        (f"{SITE}/articles/mp-e-uparjan-panjiyan", "#0369a1", "🧾", "MP · उपार्जन",
         "MP ई-उपार्जन पंजीयन — समर्थन मूल्य पर फसल कैसे बेचें"),
        (f"{SITE}/bhav/bajra-pearl-millet-cumbu", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "बाजरे का आज का मंडी भाव — राज्यवार LIVE रेट"),
    ],
}
