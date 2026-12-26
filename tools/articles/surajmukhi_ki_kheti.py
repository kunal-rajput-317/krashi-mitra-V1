# -*- coding: utf-8 -*-
# ============================================================
# सूरजमुखी की खेती — spring crop of Punjab, Haryana and the plains
#
# Why this topic (22 Dec 2026): PAU wants the spring crop sown in January, so
# the page has to be up now. The site had no sunflower guide although
# /bhav/sunflower-sunflower-seed is live and the crop carries an MSP.
# Topic agreed with the parallel sessions: 87c288 mentha, 72a34a summer moong,
# 3936ff cucumber.
#
# Sources (read in full, not from a search summary):
#   · PAU Ludhiana, Package of Practices for Crops of Punjab, Rabi 2025-26,
#     sunflower chapter (pp. 59–65) and "Management of Rodents and Birds"
#     (pp. 141–142) — hybrids, sowing dates, spacing, transplanting, water,
#     earthing up, pests, diseases, harvest, parakeets.
#   · TNAU Agritech, sunflower — mid-flowering days, 9–11 am hand pollination,
#     five hives in a hectare, lemon-yellow bracts, drying heads in thin
#     layers, 8–9% seed moisture, reflective ribbon.
#   · PIB PRID 2260617, 13 May 2026 — MSP KMS 2026-27: sunflower seed ₹8,343
#     (up ₹622 from ₹7,721).
#   · The Tribune, 2026 — Haryana: 17 centres in Ambala, Karnal, Kurukshetra,
#     Panchkula and Yamunanagar, procurement 1–30 June 2026 at ₹7,721.
#
# The June 2026 purchase used the kharif 2025-26 MSP. The page therefore says
# ₹8,343 is the declared rate the June 2027 purchase is LIKELY to use and
# sends the farmer to the state's own notice. Update it when Haryana notifies.
#
# Left out: every fertiliser, seed-treatment and spray amount (LEGAL_RULES §2)
# and any income figure (§3). No insecticide is named.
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
      <strong>सूरजमुखी की खेती</strong> आलू, तोरिया या गन्ने की पेड़ी के बाद ख़ाली हुए खेत के लिए लगभग
      <strong>97–100 दिन</strong> की तिलहन फसल है। पंजाब, हरियाणा और आसपास के मैदानों में इसकी सबसे अच्छी फसल
      बसंत की होती है: <strong>जनवरी में बुवाई, मई अंत से जून में कटाई</strong>, और फिर धान के लिए खेत ख़ाली।
    </p>
    <p>
      इस फसल में दो बातें पूरा फ़र्क डालती हैं। पहली, <strong>बुवाई की तारीख़</strong>: देर की फसल में फूल गर्मी
      में खिलता है और दाने पोले रह जाते हैं। दूसरी, <strong>मधुमक्खी और तोते</strong>: एक दाना भरती है, दूसरा खा
      जाता है। इस लेख में दोनों का इंतज़ाम, किस्में, सिंचाई, कटाई और सरकारी ख़रीद सब एक जगह है।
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

  <!-- SOWING TIME -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>सूरजमुखी की बुवाई कब करें?</h2>
    </div>
    <p>
      पंजाब कृषि विश्वविद्यालय (PAU) की सिफ़ारिश साफ़ है: <strong>बुवाई जनवरी के अंत तक पूरी कर लें</strong>।
      उसके बाद हर हफ़्ते की देरी का मतलब है ज़्यादा पोले दाने, ज़्यादा कीट और ज़्यादा पानी।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>कब</th><th>क्या करें</th><th>नतीजा</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>जनवरी</strong></td><td>सीधी बुवाई, पूर्व-पश्चिम मेड़ की दक्षिणी ढाल पर</td><td class="healthy">सबसे अच्छी उपज, पानी की बचत</td></tr>
        <tr><td><strong>फ़रवरी का पहला हफ़्ता</strong></td><td>सीधी बुवाई, पर सिर्फ़ कम दिन वाली किस्म</td><td>ठीक-ठाक</td></tr>
        <tr><td><strong>फ़रवरी का दूसरा पखवाड़ा</strong></td><td>सीधी बुवाई नहीं; पहले से तैयार पौध की रोपाई</td><td>सीधी बुवाई से बेहतर</td></tr>
        <tr><td><strong>मार्च</strong></td><td>सूरजमुखी न बोएँ, दूसरी ज़ायद फसल देखें</td><td class="diseased">फूल पर तेज़ गर्मी, दाने पोले</td></tr>
      </tbody>
    </table>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>दक्षिण भारत में कैलेंडर अलग है।</strong> कर्नाटक, तमिलनाडु, आंध्र प्रदेश और महाराष्ट्र में
        सूरजमुखी खरीफ और रबी में भी बोया जाता है। वहाँ की तारीख़ अपने KVK से पूछें; नीचे की तारीख़ें उत्तर भारत की
        बसंत वाली फसल की हैं।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- HYBRIDS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌱</span>
      <h2>सूरजमुखी की उन्नत किस्में (PAU की संकर किस्में)</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>किस्म</th><th>पकने के दिन</th><th>दाने में तेल</th><th>एक एकड़ की औसत उपज</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>PSH 2080</strong> (2019)</td><td>97</td><td class="healthy">43.7%</td><td class="healthy">9.8 क्विंटल</td></tr>
        <tr><td><strong>PSH 1962</strong> (2015)</td><td>99</td><td class="healthy">41.9%</td><td>8.2 क्विंटल</td></tr>
        <tr><td><strong>PSH 996</strong> (2012)</td><td>96</td><td>35.8%</td><td>7.8 क्विंटल; देर की बुवाई में भी ठीक</td></tr>
        <tr><td><strong>DK 3849</strong> (2013)</td><td>102</td><td>34.5%</td><td>8.4 क्विंटल; पौधा लंबा</td></tr>
      </tbody>
    </table>
    <p>
      ये PAU के परीक्षणों के औसत हैं, आपके खेत की गारंटी नहीं। 2023-24 में पंजाब के किसानों की असली औसत उपज एक एकड़
      में लगभग 8.2 क्विंटल रही। हरियाणा के किसान अपने इलाके की किस्म HAU हिसार या KVK से पूछें।
    </p>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        <strong>संकर किस्म का बीज हर साल नया लें।</strong> घर का रखा बीज दोबारा बोने पर पौधे और फूल एक जैसे नहीं
        आते। कटाई के बाद लगभग 45 दिन तक सूरजमुखी का बीज सोया भी रहता है, यानी उगता नहीं। बीज पक्के बिल पर लें
        और थैली पर जमाव प्रतिशत व तारीख़ देखें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- FIELD AND SOWING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚜</span>
      <h2>खेत की तैयारी और बुवाई का सही तरीका</h2>
    </div>
    <ul>
      <li><strong>मिट्टी:</strong> अच्छे पानी-निकास वाली मध्यम मिट्टी। खारी या नमक वाली ज़मीन में न लगाएँ।</li>
      <li><strong>जुताई:</strong> 2–3 जुताई और पाटा, ताकि मिट्टी भुरभुरी हो।</li>
      <li><strong>बीज:</strong> एक एकड़ में लगभग 2 किलो संकर बीज।</li>
      <li><strong>दूरी:</strong> कतार से कतार 60 सेमी, पौधे से पौधा 30 सेमी।</li>
      <li><strong>गहराई:</strong> 4–5 सेमी। इससे गहरा गया बीज ठंड में देर से निकलता है।</li>
      <li><strong>छँटाई:</strong> जमाव के लगभग 15 दिन बाद एक जगह एक ही पौधा रखें। दो पौधे मतलब दो छोटे फूल।</li>
    </ul>
    <h3>जनवरी में मेड़ पर बुवाई क्यों?</h3>
    <p>
      जनवरी की ठंड में <strong>पूर्व-पश्चिम दिशा वाली मेड़ की दक्षिणी ढाल</strong> पर सबसे ज़्यादा धूप पड़ती है, इसलिए
      बीज जल्दी जमता है। बीज मेड़ की चोटी से 6–8 सेमी नीचे रखें। बुवाई के 2–3 दिन बाद नाली में पानी दें, पर पानी
      बीज की रेखा से नीचे ही रहे। मेड़ वाली फसल गर्मी की आँधी में कम गिरती है, पानी बचाती है, और आलू के बाद
      लगने वाला कटुआ कीट भी कम नुकसान करता है।
    </p>
    <h3>फ़रवरी में देर हो गई? रोपाई करें</h3>
    <ol>
      <li><strong>30 दिन पहले नर्सरी:</strong> एक एकड़ के लिए लगभग 30 वर्ग मीटर की क्यारी और डेढ़ किलो बीज।</li>
      <li><strong>ढकें:</strong> बीज पर सड़ी गोबर की खाद की पतली परत, हल्का पानी, फिर डंडियों के सहारे पारदर्शी पॉलीथीन की सुरंग।</li>
      <li><strong>जमाव के बाद:</strong> पॉलीथीन धीरे-धीरे हटाएँ, एक दिन में नहीं।</li>
      <li><strong>4 पत्ती पर रोपाई:</strong> उखाड़ने से पहले पानी दें। 60 × 30 सेमी पर एक-एक पौध लगाएँ और तुरंत सिंचाई करें।</li>
    </ol>
  </section>

  <hr class="section-divider" />

  <!-- WATER AND CARE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">💧</span>
      <h2>सूरजमुखी में सिंचाई कब करें?</h2>
    </div>
    <p>मिट्टी और मौसम के हिसाब से कुल 6–9 सिंचाई लगती हैं। समतल बुवाई में यह क्रम रखें:</p>
    <table class="article-table">
      <thead>
        <tr><th>समय</th><th>सिंचाई</th></tr>
      </thead>
      <tbody>
        <tr><td>पहली सिंचाई</td><td>बुवाई के लगभग एक महीने बाद</td></tr>
        <tr><td>मार्च</td><td>लगभग हर 2 हफ़्ते पर</td></tr>
        <tr><td>अप्रैल – मई</td><td>लगभग हर 8–10 दिन पर</td></tr>
        <tr><td><strong>आधे फूल खिलने पर</strong></td><td class="diseased">कभी न चूकें</td></tr>
        <tr><td><strong>दाना दूधिया से सख़्त होते समय</strong></td><td class="diseased">कभी न चूकें</td></tr>
        <tr><td>कटाई से 12–14 दिन पहले</td><td>सिंचाई बंद</td></tr>
      </tbody>
    </table>
    <p>
      PAU के अनुसार फूल और दाना भरने के समय की सिंचाई चूकने पर उपज <strong>21–25% तक घट</strong> जाती है।
      पानी सीमित हो तो बाक़ी समय बचाएँ, इन दो मौक़ों पर नहीं।
    </p>
    <ul>
      <li><strong>निराई-गुड़ाई:</strong> पहली जमाव के 2–3 हफ़्ते बाद, दूसरी उसके 3 हफ़्ते बाद।</li>
      <li><strong>मिट्टी चढ़ाना:</strong> पौधा 60–70 सेमी का हो जाए तो फूल आने से पहले जड़ पर मिट्टी चढ़ाएँ। फूल भारी होता है; बिना मिट्टी चढ़ी फसल आँधी में गिरती है।</li>
      <li><strong>खाद:</strong> फॉस्फोरस के लिए सिंगल सुपर फॉस्फेट अच्छा है, क्योंकि इसमें गंधक भी है और गंधक तिलहन में तेल बनाने के काम आता है। देखें <a href="/articles/sulphur-gandhak-ki-kami">गंधक की कमी</a> और <a href="/articles/ssp-khad-guide">SSP खाद</a>। आलू में ख़ूब गोबर की खाद डली थी तो सूरजमुखी को कम खाद चाहिए।</li>
    </ul>
    <p>
      <strong>कितनी खाद डालनी है, यह अपने खेत के मृदा स्वास्थ्य कार्ड (Soil Health Card) की सिफ़ारिश से तय करें,
      या अपने KVK / कृषि विभाग से पूछें।</strong>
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

  <!-- POLLINATION -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🐝</span>
      <h2>सूरजमुखी में दाने पोले क्यों रह जाते हैं?</h2>
    </div>
    <p>
      फूल बड़ा दिखता है, पर बीच के दाने ख़ाली निकलते हैं। वजह ज़्यादातर <strong>अधूरा परागण</strong> है: पराग एक
      फूल से दूसरे तक मधुमक्खी पहुँचाती है। मधुमक्खी कम हो, या फूल तेज़ गर्मी में खिले, तो दाना नहीं भरता।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>वजह</th><th>क्या करें</th></tr>
      </thead>
      <tbody>
        <tr><td>मधुमक्खी कम</td><td class="healthy">फूल आने पर एक हेक्टेयर में लगभग 5 बक्से रखवाएँ; पास के मधुमक्खी पालक से बात करें</td></tr>
        <tr><td>बक्से नहीं मिले</td><td class="healthy">सुबह 9 से 11 बजे मुलायम कपड़ा लपेटे हाथ से फूल को हल्के से सहलाएँ, या दो फूलों को आमने-सामने हल्का रगड़ें</td></tr>
        <tr><td>देर की बुवाई</td><td class="healthy">जनवरी में बोएँ, ताकि फूल तेज़ गर्मी से पहले खिले</td></tr>
        <tr><td>फूल पर पानी की कमी</td><td class="healthy">आधे फूल खिलते ही सिंचाई</td></tr>
        <tr><td>फूल के समय दवा</td><td class="healthy">मधुमक्खी मरती है; बहुत ज़रूरी हो तो सिर्फ़ शाम को</td></tr>
      </tbody>
    </table>
    <div class="tip-box tip">
      <span class="tip-icon">🎯</span>
      <div class="tip-content">
        <strong>मधुमक्खी पालक से पहले बात करें।</strong> सरसों ख़त्म होने के बाद उन्हें भी फूल वाला खेत चाहिए।
        अक्सर दोनों का फ़ायदा होता है। बक्से, मौसम और देखभाल की जानकारी
        <a href="/articles/madhumakhi-palan-guide">मधुमक्खी पालन गाइड</a> में है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- BIRDS -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🦜</span>
      <h2>तोते से सूरजमुखी कैसे बचाएँ?</h2>
    </div>
    <p>
      PAU के अनुसार तोता सूरजमुखी का सबसे बड़ा दुश्मन पक्षी है, और कौवा जमते हुए बीज को नुकसान करता है। दाना भरने से
      कटाई तक, सुबह और शाम सबसे ज़्यादा हमला होता है। कोई एक उपाय काफ़ी नहीं, 2–3 साथ में करें:
    </p>
    <ul>
      <li><strong>छोटा अकेला खेत न लगाएँ:</strong> तोता किनारे पर ही ज़्यादा खाता है, बीच में जाने से बचता है। पड़ोसी किसानों के साथ मिलाकर कम से कम 2–3 एकड़ का चक रखें।</li>
      <li><strong>जगह देखकर बोएँ:</strong> बड़े पेड़, बिजली के तार और पुरानी इमारत के पास सूरजमुखी न लगाएँ। वहीं पक्षी बैठते हैं।</li>
      <li><strong>किनारे पर दूसरी फसल:</strong> 2–3 कतार मक्का, बाजरा या ढैंचा। पक्षी पहले वहीं रुकते हैं, और यह हवा भी रोकती है।</li>
      <li><strong>बिजूका:</strong> फसल से लगभग 1 मीटर ऊँचा। हर 10 दिन में जगह, दिशा और कपड़े बदलें, नहीं तो पक्षी पहचान लेते हैं।</li>
      <li><strong>चमकीली पट्टी:</strong> खेत के ऊपर चमकदार रिबन तानें। हवा में चमकने और आवाज़ करने से पक्षी डरते हैं।</li>
      <li><strong>तोते की चेतावनी वाली आवाज़:</strong> सुबह 7 से 9 और शाम 5 से 7 बजे बजाएँ। रिकॉर्डिंग PAU लुधियाना से मिलती है; असर 15–20 दिन रहता है, इसलिए दूसरे उपाय के साथ चलाएँ।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        <strong>पक्षियों को डराएँ, मारें नहीं।</strong> ज़हरीला दाना, करंट वाला तार या पकड़ने वाला जाल न लगाएँ। तोता
        क़ानून से संरक्षित वन्यजीव है, और करंट वाला तार इंसान की भी जान लेता है। नीलगाय और छुट्टा पशु के लिए
        <a href="/articles/nilgai-awara-pashu-fasal-bachav">यह गाइड</a> देखें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- PESTS AND DISEASES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🐛</span>
      <h2>सूरजमुखी के कीट और रोग — पहचान और पहला बचाव</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>समस्या</th><th>पहचान</th><th>पहले यह करें</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>कटुआ कीट</strong></td><td>छोटे पौधे ज़मीन से कटे, ख़ासकर आलू के बाद</td><td>मेड़ पर बुवाई</td></tr>
        <tr><td><strong>तंबाकू सूंडी, बालदार सूंडी</strong></td><td>अप्रैल-मई में पत्ती छलनी; छोटी सूंडियाँ झुंड में</td><td>अंडे और झुंड वाली पत्ती तोड़कर नष्ट करें</td></tr>
        <tr><td><strong>फूल की सूंडी</strong></td><td>फूल के अंदर बनता दाना खाती है</td><td>फूल आने पर हफ़्ते में दो बार जाँच</td></tr>
        <tr><td><strong>तना सड़न</strong></td><td>तने के नीचे रूई जैसी सफ़ेद फफूँद, अंदर काले दाने</td><td>साफ़ बीज; रोगी पौधा उखाड़ें; फसल चक्र</td></tr>
        <tr><td><strong>जड़ सड़न (चारकोल रॉट)</strong></td><td>पौधा समय से पहले सूखता है, फूल छोटा</td><td>खेत को सूखने न दें</td></tr>
        <tr><td><strong>फूल सड़न</strong></td><td>फूल का पिछला हिस्सा डंठल से गलना शुरू</td><td>समय पर कटाई; पकते समय पानी बंद</td></tr>
        <tr><td><strong>मृदुरोमिल फफूँद</strong></td><td>पौधा बौना, पत्ती मोटी, नीचे सफ़ेद रुई</td><td>उपचारित बीज; रोगी पौधा तुरंत निकालें</td></tr>
      </tbody>
    </table>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        बीज उपचार और दवा की ज़रूरत हो तो पहचान पक्की करके ही लें। मात्रा और छिड़काव का तरीका दवा के पैक पर छपे लेबल से
        लें, या अपने KVK / कृषि विभाग से पूछें। <strong>फूल के समय छिड़काव शाम को ही करें</strong>, जब मधुमक्खी लौट चुकी
        हो। बीज उपचार का तरीका <a href="/articles/beej-upchar-vidhi">यहाँ</a> है।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- HARVEST -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌾</span>
      <h2>सूरजमुखी की कटाई कब करें?</h2>
    </div>
    <p>
      फूल को सामने से नहीं, <strong>पीछे से</strong> देखें। जब फूल का पिछला हिस्सा डंठल के पास से
      <strong>नींबू जैसा पीला, फिर पीला-भूरा</strong> होने लगे और दाने काले दिखें, तो फसल तैयार है।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>काम</th><th>❌ नुकसान</th><th>✅ सही तरीका</th></tr>
      </thead>
      <tbody>
        <tr><td>कटाई</td><td class="diseased">पूरी तरह सूखने का इंतज़ार — दाना झड़ता है, तोते खाते हैं</td><td class="healthy">पिछला हिस्सा पीला होते ही सिर्फ़ फूल काटें</td></tr>
        <tr><td>सुखाना</td><td class="diseased">कटे फूलों का ढेर — फफूँद लगती है</td><td class="healthy">पतली परत में लगभग 3 दिन धूप, हर कुछ घंटे पर पलटें</td></tr>
        <tr><td>गहाई</td><td class="diseased">गीले फूल ज़ोर से पीटना — दाना टूटता है</td><td class="healthy">सूखने पर सूरजमुखी वाले थ्रेशर से</td></tr>
        <tr><td>भंडारण</td><td class="diseased">नम दाना बोरी में — तेल कड़वा</td><td class="healthy">8–9% नमी तक सुखाकर, सूखी जगह पर</td></tr>
      </tbody>
    </table>
    <p>कटे फूल के बचे हिस्से खेत में मिला दें। भंडारण के घुन से बचाव <a href="/articles/bhandaran-ghun-keet">अनाज भंडारण</a> में है।</p>
  </section>

  <hr class="section-divider" />

  <!-- MSP AND SELLING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🏛️</span>
      <h2>सूरजमुखी का MSP और सरकारी ख़रीद</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>खरीफ विपणन सीजन</th><th>सूरजमुखी बीज का MSP (एक क्विंटल)</th></tr>
      </thead>
      <tbody>
        <tr><td>2025-26</td><td>₹7,721</td></tr>
        <tr><td><strong>2026-27</strong></td><td class="healthy"><strong>₹8,343</strong> (₹622 की बढ़ोतरी)</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>हरियाणा में पिछली ख़रीद:</strong> जून 2026 में अंबाला, कुरुक्षेत्र, करनाल, यमुनानगर और पंचकूला के 17 केंद्रों पर ₹7,721 के रेट से, 1 से 30 जून तक।</li>
      <li><strong>जून 2027 में:</strong> पिछली बार ख़रीद उस समय चल रहे खरीफ सीजन के MSP पर हुई थी, इसलिए इस बार ₹8,343 की उम्मीद है। तारीख़, केंद्र और रेट राज्य सरकार की सूचना आने पर ही पक्के मानें।</li>
      <li><strong>पंजीकरण:</strong> सरकारी ख़रीद में ज़्यादातर राज्यों में पहले से फसल का पंजीकरण माँगा जाता है। बुवाई के बाद ही अपनी मंडी समिति या कृषि विभाग से पूछ लें, जून का इंतज़ार न करें।</li>
      <li><strong>हर राज्य में ख़रीद नहीं:</strong> MSP घोषित होने का मतलब यह नहीं कि आपकी मंडी में सरकारी ख़रीद होगी। बोने से पहले पता करें कि आपके ज़िले में ख़रीदार कौन है।</li>
    </ul>
    <p>
      मंडी में क्या भाव चल रहा है, यह <a href="/bhav/sunflower-sunflower-seed">सूरजमुखी का मंडी भाव</a> पेज पर देखें। ये
      सरकारी आँकड़ों से सिर्फ़ जानकारी के लिए हैं; असली भाव नमी, सफ़ाई और बोली से तय होता है।
    </p>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        MSP और ख़रीद की तारीख़ें सरकार बदल सकती है। KrashiMitra निजी वेबसाइट है, सरकारी एजेंसी नहीं, और ख़रीद या
        पंजीकरण नहीं करती। पक्की जानकारी अपने कृषि विभाग या मंडी समिति से लें।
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
      <li><strong>फ़रवरी अंत या मार्च में सीधी बुवाई</strong> — फूल गर्मी में खिलता है और दाने पोले रहते हैं।</li>
      <li><strong>पिछले साल का घर का संकर बीज</strong> — पौधे छोटे-बड़े और फूल एक जैसे नहीं।</li>
      <li><strong>फूल के समय सुबह दवा छिड़कना</strong> — मधुमक्खी मरी तो दाना भी नहीं भरेगा।</li>
      <li><strong>फूल या दाना भरते समय पानी चूकना</strong> — उपज का पाँचवाँ हिस्सा या उससे ज़्यादा गया।</li>
      <li><strong>पेड़ और तार के पास छोटा टुकड़ा</strong> — तोतों का खाना, आपकी मेहनत।</li>
      <li><strong>बिना मिट्टी चढ़ाए छोड़ना</strong> — मई की आँधी में भारी फूल वाला पौधा गिर जाता है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>सूरजमुखी का कैलेंडर (बसंत की फसल, उत्तर भारत)</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>दिसंबर अंत</td><td>बीज का इंतज़ाम, मिट्टी जाँच, पड़ोसियों से मिलकर चक तय करना</td></tr>
        <tr><td>जनवरी</td><td>मेड़ की दक्षिणी ढाल पर बुवाई; 2–3 दिन बाद नाली में हल्का पानी</td></tr>
        <tr><td>फ़रवरी</td><td>छँटाई, पहली निराई; पहले हफ़्ते के बाद सिर्फ़ रोपाई</td></tr>
        <tr><td>मार्च</td><td>दूसरी निराई, मिट्टी चढ़ाना, हर 2 हफ़्ते पर पानी; मधुमक्खी के बक्सों की बात</td></tr>
        <tr><td>अप्रैल</td><td>फूल: सिंचाई न चूकें, मधुमक्खी के बक्से, सूंडी की जाँच</td></tr>
        <tr><td>मई</td><td>दाना भरना: सिंचाई, तोते से रखवाली; कटाई से 12–14 दिन पहले पानी बंद</td></tr>
        <tr><td>मई अंत – जून</td><td>कटाई, सुखाना, गहाई; सरकारी ख़रीद की सूचना देखें</td></tr>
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
      सूरजमुखी में चार काम समय पर करें: <strong>जनवरी में मेड़ पर बुवाई</strong>, <strong>फूल और दाने पर
      सिंचाई</strong>, <strong>मधुमक्खी का इंतज़ाम</strong>, और <strong>दाना भरते ही तोतों से रखवाली</strong>। बोने से
      पहले यह भी पता कर लें कि आपके ज़िले में ख़रीदार कौन है।
    </p>
    <p><strong>सूरजमुखी में फूल का आकार नहीं, भरे हुए दाने तौले जाते हैं।</strong></p>
  </section>
"""

FAQS = [
    ("सूरजमुखी की बुवाई कब करें?",
     "उत्तर भारत में सूरजमुखी की बसंत वाली फसल <strong>जनवरी</strong> में बोएँ और महीने के अंत तक बुवाई पूरी कर लें। फ़रवरी के पहले हफ़्ते तक कम दिन वाली किस्म चल सकती है; उसके बाद सीधी बुवाई के बजाय पौध की रोपाई करें।"),
    ("सूरजमुखी की फसल कितने दिन में तैयार होती है?",
     "सूरजमुखी की कम दिन वाली संकर किस्में लगभग <strong>96–102 दिन</strong> में तैयार होती हैं। जनवरी की बुवाई की कटाई मई अंत से जून में होती है।"),
    ("एक एकड़ में सूरजमुखी का कितना बीज लगता है?",
     "एक एकड़ में लगभग <strong>2 किलो संकर बीज</strong> लगता है। कतार से कतार 60 सेमी और पौधे से पौधा 30 सेमी रखें, और बीज 4–5 सेमी गहरा बोएँ।"),
    ("सूरजमुखी का MSP कितना है?",
     "खरीफ विपणन सीजन 2026-27 के लिए सूरजमुखी बीज का MSP <strong>₹8,343 (एक क्विंटल)</strong> है, जो पिछले साल के ₹7,721 से ₹622 ज़्यादा है। सरकारी ख़रीद हर राज्य और हर मंडी में नहीं होती, इसलिए पहले पता कर लें।"),
    ("सूरजमुखी में दाना क्यों नहीं भरता?",
     "सूरजमुखी में दाना ज़्यादातर <strong>अधूरे परागण</strong> की वजह से नहीं भरता: मधुमक्खी कम हो, फूल तेज़ गर्मी में खिले, या उस समय पानी की कमी हो। मधुमक्खी के बक्से रखवाएँ, या सुबह 9 से 11 बजे मुलायम कपड़े से फूल सहलाएँ।"),
    ("सूरजमुखी को तोते से कैसे बचाएँ?",
     "सूरजमुखी को तोते से बचाने के लिए <strong>2–3 एकड़ का चक</strong> रखें, किनारे पर मक्का या बाजरा की 2–3 कतार लगाएँ, चमकीली पट्टी तानें और बिजूके की जगह हर 10 दिन में बदलें। पक्षियों को ज़हर या करंट से मारना ग़लत और ख़तरनाक है।"),
    ("सूरजमुखी की सबसे अच्छी किस्म कौन सी है?",
     "PAU की <strong>PSH 2080</strong> सबसे आगे है: 97 दिन में तैयार, दाने में 43.7% तेल और परीक्षणों में एक एकड़ की औसत उपज 9.8 क्विंटल। PSH 1962 भी अच्छी है, और देर की बुवाई के लिए PSH 996 बताई गई है। अपने इलाके की किस्म KVK से पक्की करें।"),
    ("सूरजमुखी में कितनी सिंचाई लगती है?",
     "सूरजमुखी में कुल <strong>6–9 सिंचाई</strong> लगती हैं। सबसे ज़रूरी दो मौक़े हैं आधे फूल खिलना और दाना सख़्त होना; इन पर पानी चूकने से उपज 21–25% तक घटती है।"),
]

ARTICLE = {
    "slug": "surajmukhi-ki-kheti",
    "date": "2026-12-22",
    "date_label": "दिसंबर 2026",
    "read_time": 12,
    "word_count": 2800,
    "lang": "hi",

    "section": "फसल की खेती",
    "cat_label": "फसल गाइड",
    "cat_query": "anaaj",
    "breadcrumb_leaf": "सूरजमुखी की खेती",

    "title": "सूरजमुखी की खेती: जनवरी में बुवाई, किस्में और MSP ₹8,343",
    "description": "सूरजमुखी की बुवाई जनवरी अंत तक करें, 97–100 दिन में फसल। PSH 2080 किस्म, सिंचाई के दो ज़रूरी मौक़े, दाना भरने का तरीका, तोते से बचाव और MSP ₹8,343।",
    "keywords": "सूरजमुखी की खेती, surajmukhi ki kheti, सूरजमुखी की बुवाई कब करें, surajmukhi kab boye, सूरजमुखी की किस्में, PSH 2080, PSH 1962, सूरजमुखी MSP 2026-27, sunflower farming india, sunflower msp, सूरजमुखी में दाना नहीं भरता, सूरजमुखी को तोते से बचाव",

    "og_title": "सूरजमुखी की खेती — बुवाई, परागण, तोते से बचाव और MSP | KrashiMitra.in",
    "og_desc": "जनवरी में मेड़ पर बुवाई, फूल पर सिंचाई और मधुमक्खी, दाने पर तोतों से रखवाली। पूरा तरीका एक जगह।",

    "hero_image": ("images/articles/surajmukhi-ki-kheti.webp",
                   "कर्नाटक के बसुर के पास खिले हुए सूरजमुखी का बड़ा खेत, पीछे नारियल के पेड़ और पहाड़ियाँ",
                   "कर्नाटक के बसुर के पास सूरजमुखी का खेत, जुलाई 2009। दाना तभी भरता है जब मधुमक्खी एक फूल का पराग दूसरे तक पहुँचाए।"),

    "headline": "सूरजमुखी की खेती — जनवरी की बुवाई, संकर किस्में, सिंचाई, परागण, तोते से बचाव, कटाई और MSP",
    "headline_en": "Sunflower Farming in North India — January Sowing, Hybrids, Irrigation, Pollination, Parakeet Control, Harvest and MSP",
    "schema_desc": "सूरजमुखी की बसंतकालीन खेती की पूरी जानकारी: जनवरी में मेड़ पर बुवाई, PSH 2080 और PSH 1962 किस्में, देर होने पर रोपाई, सिंचाई के ज़रूरी मौक़े, मधुमक्खी से परागण, तोते से बचाव, कटाई की पहचान और MSP 2026-27।",
    "schema_keywords": ["सूरजमुखी की खेती", "surajmukhi ki kheti", "sunflower farming India", "सूरजमुखी MSP", "PSH 2080"],

    "h1": "सूरजमुखी की खेती — जनवरी की बुवाई से जून की बिक्री तक",
    "h1_en": "Sunflower Farming — From January Sowing to June Sale",
    "share_title": "सूरजमुखी की खेती — जनवरी में बुवाई, 97–100 दिन में फसल",
    "hero_excerpt": "फूल बड़ा, पर दाने पोले? वजह ज़्यादातर देर की बुवाई और मधुमक्खी की कमी है। दोनों का इलाज जनवरी में ही शुरू होता है।",
    "lede_h2": "सूरजमुखी की खेती — एक नज़र में",

    "badges": [("badge-season", "🗓️ बुवाई: जनवरी"),
               ("badge-location", "📍 पंजाब, हरियाणा, उत्तर भारत"),
               ("badge-disease", "🦜 तोते से सावधान")],

    "quick_facts": [("", "🗓️", "जनवरी अंत तक", "बुवाई पूरी करें"),
                    ("warn", "💧", "6–9 सिंचाई", "फूल और दाने पर न चूकें"),
                    ("danger", "🌾", "97–100 दिन", "फसल तैयार")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("sunflower-sunflower-seed", "सूरजमुखी का भाव")],

    "card": {
        "emoji": "🌻",
        "bg": "#fefce8",
        "accent": "#ca8a04",
        "tag": "सूरजमुखी · खेती",
        "tag_bg": "#fef9c3",
        "tag_color": "#854d0e",
        "title": "सूरजमुखी की खेती — जनवरी में बुवाई, किस्में और MSP",
        "cats": "anaaj",
        "keywords": "सूरजमुखी सूर्यमुखी surajmukhi sunflower तिलहन बुवाई जनवरी PSH 2080 PSH 1962 परागण मधुमक्खी तोता MSP हरियाणा पंजाब",
    },

    "related": [
        (f"{SITE}/articles/madhumakhi-palan-guide", "#ca8a04", "🐝", "मधुमक्खी · पालन",
         "मधुमक्खी पालन — बक्से, मौसम और शहद"),
        (f"{SITE}/articles/sarson-ki-unnat-kheti", "#a16207", "🌼", "सरसों · खेती",
         "सरसों की उन्नत खेती — बुवाई से कटाई तक"),
        (f"{SITE}/articles/sulphur-gandhak-ki-kami", "#92400e", "🧪", "खाद · गंधक",
         "गंधक की कमी — तिलहन में पहचान और इलाज"),
        (f"{SITE}/articles/nilgai-awara-pashu-fasal-bachav", "#0369a1", "🦌", "फसल · बचाव",
         "नीलगाय और छुट्टा पशु से फसल बचाव"),
        (f"{SITE}/bhav/sunflower-sunflower-seed", "#1b7a3d", "💰", "मंडी · भाव",
         "सूरजमुखी का मंडी भाव — राज्यवार रेट"),
        (f"{SITE}/chat", "#2e7d32", "🤖", "AI · सहायता",
         "फसल की फोटो भेजें — AI से तुरंत पहचान"),
    ],
}
