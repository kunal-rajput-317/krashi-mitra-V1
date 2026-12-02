# -*- coding: utf-8 -*-
# ============================================================
# HD 2967 गेहूं की किस्म — बुवाई, पकने के दिन, पीला रतुआ और नई किस्में
#
# Why this topic (17 Nov 2026): GSC 1–14 Nov shows ~600 impressions on
# "2967 gehu ki variety", "2967 गेहूं का बीज", "2967 wheat variety details in
# hindi" and their spellings, at position 7–10 with ~0 clicks — all landing on
# /product/wheat-seeds-hd-2967, a seed price card that cannot answer "what is
# this variety, when do I sow it, is it still good". Wheat sowing is at its
# peak right now. gehun-unnat-kheti mentions HD 2967 in one line only, so this
# page does not cannibalise it; it links to it for the full package of practice.
#
# Sources:
#   · ICAR-IARI / Indian Farming & Vegetos (IIWBR authors Rinki, Mamrutha,
#     Sareen, Tiwari, Singh) — HD 2967 for timely-sown irrigated NWPZ (and
#     NEPZ), ~98 days to heading, ~143 days to maturity, ~102 cm tall; average
#     yield 5.11 t in a hectare vs 4.8 t for PBW 343 over 109 coordinated trials
#     in five years.
#   · PLOS ONE 2022 (PMC8975100) — released 2011, very popular, now highly
#     susceptible to stripe (yellow) rust at the seedling stage.
#   · ICAR "Landmark varieties" — widest area ever under a single variety.
#   · KVK Bijnor book chapter (2020) — good chapati quality.
#   · DBW 187 release papers (IIWBR) — yellow + brown rust resistant, released
#     for NEPZ 2019 and NWPZ 2020, ~9–10% over HD 2967 in trials.
#   · ICAR node 12081 — HD 3226 (Pusa Yashasvi) NWPZ timely irrigated, average
#     57.5 q in a hectare, 12.8% protein. Tribune — PBW 826 released 2022,
#     ~40% of Punjab's wheat area. Crop Breeding & Applied Biotech 2020 — DBW
#     222 (Karan Narendra) NWPZ timely irrigated, lodging tolerant.
#   · JWR — HD 3059 (Pusa Pachheti) late sown irrigated NWPZ; DBW 173, PBW 752,
#     PBW 771 late sown lists (Krishak Jagat / PAU summaries).
# Sowing windows, seed amounts and the CRI irrigation day are copied from
# gehun-unnat-kheti so the two pages cannot disagree.
# No chemical is named and no dose is printed (LEGAL_RULES §2); rust control
# is left to gehun-ratua-rog. No seed price is printed: the product page
# carries the अनुमानित market price (LEGAL_RULES §3).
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
      नवंबर में बीज की दुकान पर सबसे ज़्यादा जो नाम सुनाई देता है, वह है <strong>HD 2967</strong> —
      गाँव में लोग इसे बस "2967" कहते हैं। दस साल से ज़्यादा समय तक यह उत्तर भारत के गेहूं के खेतों की
      सबसे भरोसेमंद किस्म रही। बहुत से किसानों के पिता ने भी यही बोई, और वे खुद भी हर साल यही बोते आ रहे हैं।
    </p>
    <p>
      पर 2026 में सवाल बदल गया है। अब सवाल यह नहीं कि "2967 अच्छी है या नहीं", बल्कि यह है कि
      <strong>क्या अब भी यही बोनी चाहिए?</strong> जिस पीले रतुआ (yellow rust) से यह किस्म कभी बची रहती थी,
      वैज्ञानिकों के अनुसार अब वही रोग इस पर लगने लगा है। इस लेख में आपको HD 2967 की पूरी पहचान मिलेगी —
      कितने दिन में पकती है, कब बोनी है, कहाँ के लिए है, उपज कितनी रहती है — और साथ में यह भी कि
      इसकी जगह कौन सी नई किस्में आ गई हैं और असली बीज कहाँ से लें।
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
      <h2>HD 2967 किस्म क्या है?</h2>
    </div>
    <p>
      HD 2967 को <strong>भारतीय कृषि अनुसंधान संस्थान (ICAR-IARI, पूसा), नई दिल्ली</strong> के वैज्ञानिकों ने
      तैयार किया और यह <strong>2011 में</strong> किसानों के लिए जारी हुई। "HD" का मतलब है कि यह किस्म दिल्ली
      (पूसा) से निकली है। इसे <strong>समय पर बुवाई और सिंचित खेत</strong> के लिए बनाया गया था — यानी जहाँ नवंबर में
      बुवाई हो और पूरी सिंचाई मिल सके।
    </p>
    <p>
      इसके आने से पहले उत्तर-पश्चिम भारत में सबसे ज़्यादा <strong>PBW 343</strong> बोई जाती थी। समय के साथ
      PBW 343 पर रतुआ लगने लगा और HD 2967 ने उसकी जगह ले ली। बहुत तेज़ी से यह पूरे उत्तर भारत में फैल गई।
      ICAR इसे अपनी <strong>"लैंडमार्क" किस्मों</strong> में गिनता है — ऐसी किस्म जिसने किसी एक किस्म के रूप में
      सबसे बड़े रकबे पर कब्ज़ा किया।
    </p>
    <div class="tip-box info">
      <span class="tip-icon">💡</span>
      <div class="tip-content">
        <strong>यही कहानी अब HD 2967 के साथ दोहराई जा रही है।</strong> जैसे PBW 343 को रतुआ ने पीछे किया था,
        वैसे ही अब HD 2967 पर पीला रतुआ लगने लगा है, और इसकी जगह के लिए <strong>DBW 187 (करण वंदना)</strong>
        जैसी किस्में तैयार की गई हैं। कोई भी किस्म हमेशा के लिए रोग-रोधी नहीं रहती — रोग के फफूंद के नए रूप
        (pathotype) आते रहते हैं।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- IDENTITY TABLE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📋</span>
      <h2>HD 2967 की पहचान — एक नज़र में</h2>
    </div>
    <p>
      नीचे के आँकड़े ICAR के संस्थानों के परीक्षणों और शोध-पत्रों से हैं। ये <strong>औसत</strong> हैं — आपके खेत में
      मिट्टी, पानी, बुवाई की तारीख और मौसम के हिसाब से कम-ज़्यादा होंगे।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>बात</th><th>HD 2967</th></tr>
      </thead>
      <tbody>
        <tr><td>किसने बनाई</td><td>ICAR-IARI (पूसा), नई दिल्ली</td></tr>
        <tr><td>जारी होने का साल</td><td>2011</td></tr>
        <tr><td>किस दशा के लिए</td><td>समय पर बुवाई, सिंचित खेत</td></tr>
        <tr><td>बाली निकलने में</td><td>लगभग 98 दिन</td></tr>
        <tr><td>पकने में</td><td>लगभग 140–145 दिन (शोध में 143 दिन दर्ज)</td></tr>
        <tr><td>पौधे की ऊँचाई</td><td>लगभग 1 मीटर (101–102 से.मी.)</td></tr>
        <tr><td>औसत उपज (परीक्षण)</td><td>लगभग 51 क्विंटल (एक हेक्टेयर में) — यानी लगभग 20 क्विंटल (एक एकड़ में)</td></tr>
        <tr><td>रोटी (चपाती) की गुणवत्ता</td><td class="healthy">अच्छी मानी जाती है</td></tr>
        <tr><td>पीला रतुआ</td><td class="diseased">जारी होते समय प्रतिरोधी थी, अब शोध में संवेदनशील पाई गई</td></tr>
      </tbody>
    </table>
    <p>
      उपज का यह आँकड़ा पाँच साल में हुए <strong>109 समन्वित परीक्षणों का औसत</strong> है, जिसमें HD 2967 ने
      लगभग 51 क्विंटल (एक हेक्टेयर में) दिया, जबकि पुरानी PBW 343 ने लगभग 48 क्विंटल। यह परीक्षण-खेत की बात
      है, कोई वादा नहीं — असली उपज आपकी बुवाई की तारीख और पानी पर सबसे ज़्यादा टिकी है।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- WHERE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">📍</span>
      <h2>HD 2967 किन इलाकों के लिए है?</h2>
    </div>
    <p>
      गेहूं की किस्में <strong>"ज़ोन"</strong> के हिसाब से जारी होती हैं। HD 2967 मुख्य रूप से
      <strong>उत्तर-पश्चिमी मैदानी ज़ोन</strong> और <strong>उत्तर-पूर्वी मैदानी ज़ोन</strong> की समय पर बुवाई
      वाली सिंचित दशा के लिए है।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>ज़ोन</th><th>मोटे तौर पर कौन से इलाके</th><th>HD 2967</th></tr>
      </thead>
      <tbody>
        <tr><td>उत्तर-पश्चिमी मैदान</td><td>पंजाब, हरियाणा, दिल्ली, राजस्थान का बड़ा हिस्सा, पश्चिमी उत्तर प्रदेश, उत्तराखंड का तराई</td><td class="healthy">✔ समय पर, सिंचित</td></tr>
        <tr><td>उत्तर-पूर्वी मैदान</td><td>पूर्वी उत्तर प्रदेश, बिहार, झारखंड, पश्चिम बंगाल, ओडिशा, असम</td><td class="healthy">✔ समय पर, सिंचित</td></tr>
        <tr><td>मध्य क्षेत्र</td><td>मध्य प्रदेश, गुजरात, छत्तीसगढ़, राजस्थान का कोटा-उदयपुर इलाका</td><td class="diseased">✘ यहाँ के लिए दूसरी किस्में अनुशंसित</td></tr>
        <tr><td>प्रायद्वीपीय क्षेत्र</td><td>महाराष्ट्र, कर्नाटक</td><td class="diseased">✘ यहाँ के लिए दूसरी किस्में अनुशंसित</td></tr>
      </tbody>
    </table>
    <div class="tip-box tip">
      <span class="tip-icon">🌾</span>
      <div class="tip-content">
        मध्य प्रदेश के किसान अक्सर पूछते हैं कि क्या 2967 बोएँ। वहाँ की गर्मी और कम सिंचाई के लिए अलग किस्में
        बनी हैं, और MP की पहचान वाली शरबती किस्म की पूरी जानकारी <a href="/articles/sharbati-gehun-mp">शरबती गेहूं (C-306)</a>
        वाले लेख में है। ज़ोन की सीमा ज़िले के हिसाब से भी बदलती है, इसलिए अपने <strong>KVK</strong> से एक बार पूछ लें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- SOWING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>HD 2967 की बुवाई कब और कैसे करें?</h2>
    </div>
    <p>
      HD 2967 <strong>समय पर बुवाई</strong> की किस्म है। उत्तर के मैदानों में इसका सही समय
      <strong>1 से 25 नवंबर</strong> है। सबसे अच्छी उपज इसी खिड़की में मिलती है।
    </p>
    <ul>
      <li><strong>अक्टूबर में न बोएँ:</strong> अक्टूबर की गर्मी में बोया गया समय वाला गेहूं जल्दी बढ़ता है, कल्ले कम बनते हैं और बालियाँ छोटी रहती हैं। अगेती बुवाई के लिए अलग किस्में (जैसे DBW 303) बनी हैं।</li>
      <li><strong>25 नवंबर के बाद न बोएँ:</strong> देर से बोई HD 2967 जब दाना भर रही होती है, तब मार्च की गर्मी आ जाती है और दाना सिकुड़ जाता है। देर हो जाए तो पछेती किस्म लें — नीचे सूची है।</li>
      <li><strong>बीज की मात्रा:</strong> समय पर बुवाई में लगभग 100 किलो (एक हेक्टेयर में), यानी एक एकड़ में लगभग 40 किलो बीज।</li>
      <li><strong>कतार और गहराई:</strong> कतार से कतार लगभग 20–22.5 से.मी. और बीज 5–6 से.मी. गहरा। सीड ड्रिल से बोएँ, छिटकवाँ से नहीं।</li>
      <li><strong>बीज उपचार:</strong> अनावृत कंडुआ (loose smut) जैसे रोग बीज के अंदर से आते हैं। बोने से पहले बीज उपचार ज़रूर करें — तरीका <a href="/articles/beej-upchar-vidhi">बीज उपचार विधि</a> में है।</li>
      <li><strong>पहली सिंचाई:</strong> बुवाई के लगभग 20–25 दिन बाद, जब जड़ें फूटती हैं (CRI अवस्था)। यह सबसे ज़रूरी पानी है — पूरा हिसाब <a href="/articles/gehun-me-sinchai-kab">गेहूं में सिंचाई कब करें</a> में।</li>
    </ul>
    <p>
      बुवाई, खाद, सिंचाई और खरपतवार का पूरा तरीका <a href="/articles/gehun-unnat-kheti">गेहूं की उन्नत खेती</a>
      वाले लेख में है। यहाँ हम सिर्फ़ उन बातों पर रुक रहे हैं जो HD 2967 के लिए ख़ास हैं।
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

  <!-- YELLOW RUST -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">⚠️</span>
      <h2>सबसे बड़ी कमज़ोरी — पीला रतुआ</h2>
    </div>
    <p>
      जब HD 2967 जारी हुई थी, तब इसे पीले और भूरे रतुआ के प्रति अच्छा माना गया था। पर रतुआ का फफूंद समय के साथ
      अपना रूप बदलता है। 2022 में छपे एक शोध-पत्र के अनुसार HD 2967 अब <strong>पौध की अवस्था में ही पीले रतुआ के
      प्रति बहुत संवेदनशील</strong> पाई गई है। इसीलिए ICAR-IIWBR, करनाल ने इसकी जगह के लिए
      <strong>DBW 187 (करण वंदना)</strong> जैसी किस्में तैयार कीं, जो पीले और भूरे दोनों रतुआ के प्रति प्रतिरोधी हैं।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>पहचान बिंदु</th><th>✅ स्वस्थ पत्ती</th><th>❌ पीले रतुआ वाली पत्ती</th></tr>
      </thead>
      <tbody>
        <tr><td>रंग</td><td class="healthy">एक जैसी गहरी हरी</td><td class="diseased">नसों के साथ-साथ पीली धारियाँ</td></tr>
        <tr><td>छूने पर</td><td class="healthy">हाथ साफ़ रहता है</td><td class="diseased">उँगली पर हल्दी जैसा पीला पाउडर लगता है</td></tr>
        <tr><td>खेत में फैलाव</td><td class="healthy">पूरा खेत एक जैसा</td><td class="diseased">पहले गोल घेरों (पैच) में, फिर पूरे खेत में</td></tr>
        <tr><td>कब दिखता है</td><td class="healthy">—</td><td class="diseased">आम तौर पर दिसंबर के अंत से फ़रवरी तक, ठंडे-नम मौसम में</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>ज़्यादा ख़तरे वाले इलाके:</strong> पहाड़ से लगे ठंडे और नम ज़िले — पंजाब-हरियाणा के कंडी (तराई) इलाके, जम्मू, हिमाचल और उत्तराखंड का तराई। यहाँ HD 2967 बोना सबसे जोखिम वाला है।</li>
      <li><strong>हफ़्ते में एक बार खेत घूमें:</strong> दिसंबर से फ़रवरी तक खेत के किनारों और पेड़ों की छाँव वाले हिस्से ज़रूर देखें — रतुआ अक्सर वहीं से शुरू होता है।</li>
      <li><strong>पत्ती पीली दिखे तो पहले जाँचें:</strong> हर पीलापन रतुआ नहीं होता। पानी भरने, ठंड या पोषक तत्व की कमी से भी पत्ती पीली होती है। उँगली पर पाउडर लगे तभी रतुआ मानें।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        रतुआ दिखने पर क्या करना है, कौन सी दवा और कब — यह सब <a href="/articles/gehun-ratua-rog">गेहूं का रतुआ रोग</a>
        वाले लेख में है। दवा की मात्रा हमेशा पैक के लेबल से लें या अपने <strong>KVK / कृषि विभाग</strong> से पूछें।
        रतुआ की चेतावनी हर साल राज्य का कृषि विभाग और ICAR-IIWBR जारी करते हैं — उसे ज़रूर देखें।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- NEW VARIETIES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🆕</span>
      <h2>HD 2967 की जगह कौन सी किस्म? — नई किस्मों से तुलना</h2>
    </div>
    <p>
      नीचे वे किस्में हैं जो उत्तर के मैदानों में <strong>समय पर, सिंचित बुवाई</strong> के लिए HD 2967 के बाद आईं
      और आज ज़्यादा बोई जा रही हैं। सारी सरकारी संस्थानों (ICAR और कृषि विश्वविद्यालयों) की किस्में हैं।
    </p>
    <table class="article-table">
      <thead>
        <tr><th>किस्म</th><th>किसकी</th><th>किसके लिए</th><th>ख़ास बात</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>HD 2967</strong></td><td>IARI, पूसा</td><td>समय पर, सिंचित (उत्तर-पश्चिम व उत्तर-पूर्व)</td><td class="diseased">पुरानी भरोसेमंद, पर अब पीले रतुआ के प्रति संवेदनशील</td></tr>
        <tr><td><strong>DBW 187 (करण वंदना)</strong></td><td>IIWBR, करनाल</td><td>उत्तर-पूर्वी मैदान (2019), उत्तर-पश्चिमी मैदान (2020)</td><td class="healthy">पीला व भूरा रतुआ प्रतिरोधी; परीक्षणों में HD 2967 से लगभग 9–10% ज़्यादा उपज</td></tr>
        <tr><td><strong>HD 3226 (पूसा यशस्वी)</strong></td><td>IARI, पूसा</td><td>समय पर, सिंचित (उत्तर-पश्चिम)</td><td class="healthy">औसत उपज लगभग 57.5 क्विंटल (एक हेक्टेयर में), प्रोटीन लगभग 12.8%</td></tr>
        <tr><td><strong>PBW 826</strong></td><td>PAU, लुधियाना</td><td>समय पर, सिंचित (उत्तर-पश्चिम)</td><td class="healthy">2022 में जारी; पंजाब में गेहूं के रकबे का बड़ा हिस्सा अब इसी का</td></tr>
        <tr><td><strong>DBW 222 (करण नरेंद्र)</strong></td><td>IIWBR, करनाल</td><td>समय पर, सिंचित (उत्तर-पश्चिम)</td><td class="healthy">आँधी-पानी में कम गिरती है (lodging सहनशील)</td></tr>
        <tr><td><strong>HD 3086 (पूसा गौतमी)</strong></td><td>IARI, पूसा</td><td>समय पर, सिंचित (उत्तर-पश्चिम)</td><td class="healthy">HD 2967 के बाद पूसा की प्रचलित किस्म</td></tr>
        <tr><td><strong>DBW 303 (करण वैष्णवी)</strong></td><td>IIWBR, करनाल</td><td>अगेती बुवाई, सिंचित (उत्तर-पश्चिम)</td><td class="healthy">अक्टूबर के आख़िर में बुवाई के लिए; सिर्फ़ ज़्यादा उपजाऊ, पूरी सिंचाई वाले खेत में</td></tr>
      </tbody>
    </table>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        किस्मों की सूची हर साल बदलती है और <strong>राज्य व ज़िले</strong> के हिसाब से अलग होती है। ऊपर के आँकड़े
        परीक्षणों के औसत हैं, किसी उपज या कमाई का वादा नहीं। बीज खरीदने से पहले अपने <strong>KVK या कृषि विभाग</strong>
        से इस साल की अनुशंसित सूची ज़रूर लें।
      </div>
    </div>
    <p>
      <strong>तो क्या 2967 बिल्कुल छोड़ दें?</strong> ज़रूरी नहीं। अगर आपके इलाके में पिछले सालों में रतुआ नहीं आया,
      बुवाई 1–25 नवंबर में हो रही है और आप खेत की निगरानी कर सकते हैं, तो HD 2967 अब भी चल सकती है। पर अगर आप
      कंडी/तराई जैसे ठंडे-नम इलाके में हैं, या पिछले साल खेत में पीला पाउडर दिखा था, तो इस बार नई रतुआ-प्रतिरोधी किस्म
      लेना समझदारी है। <strong>एक अच्छा तरीका:</strong> इस साल आधे खेत में पुरानी और आधे में नई किस्म बोकर ख़ुद देख लें।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- LATE SOWING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">⏰</span>
      <h2>बुवाई में देर हो गई? 25 नवंबर के बाद की किस्में</h2>
    </div>
    <p>
      धान, गन्ना या आलू के बाद खेत अक्सर नवंबर के आख़िर या दिसंबर में खाली होता है। तब <strong>HD 2967 न बोएँ</strong>।
      इसके लिए कम समय में पकने वाली और गर्मी सहने वाली <strong>पछेती किस्में</strong> बनी हैं:
    </p>
    <ul>
      <li><strong>HD 3059 (पूसा पछेती):</strong> IARI की, उत्तर-पश्चिमी मैदानों में देर से बुवाई और सिंचित खेत के लिए; पीले और भूरे रतुआ के प्रति प्रतिरोधी।</li>
      <li><strong>DBW 173:</strong> IIWBR की, देर से बुवाई के लिए; दाना भरते समय की गर्मी सहने वाली।</li>
      <li><strong>PBW 752 और PBW 771:</strong> PAU की, पंजाब में देर से बुवाई की सूची में।</li>
      <li><strong>बीज ज़्यादा लगेगा:</strong> पछेती बुवाई में लगभग 125 किलो (एक हेक्टेयर में) बीज और कतार की दूरी लगभग 18 से.मी., ताकि कम समय की भरपाई ज़्यादा पौधों से हो।</li>
    </ul>
    <p>
      धान के बाद कौन सा खेत किस फसल के लिए ठीक है, यह <a href="/articles/rabi-buvai-ka-sahi-samay">रबी बुवाई के कैलेंडर</a> में है।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- SEED -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🛒</span>
      <h2>HD 2967 का असली बीज कहाँ से लें और रेट कितना है?</h2>
    </div>
    <p>
      "2967 गेहूं का बीज क्या रेट है" — यह सवाल बहुत पूछा जाता है। सच यह है कि <strong>इसका कोई एक सरकारी रेट नहीं है</strong>।
      दाम इस पर निर्भर है कि बीज कौन बेच रहा है, बीज किस श्रेणी का है और आपको अनुदान मिल रहा है या नहीं।
    </p>
    <ul>
      <li><strong>राजकीय बीज भंडार / ब्लॉक कृषि कार्यालय:</strong> कई राज्य प्रमाणित बीज पर अनुदान देते हैं। अपने ब्लॉक के बीज भंडार पर इस साल का बिक्री रेट और अनुदान पूछें।</li>
      <li><strong>राज्य बीज निगम और राष्ट्रीय बीज निगम (NSC):</strong> इनकी दुकानों और अधिकृत विक्रेताओं पर प्रमाणित बीज मिलता है।</li>
      <li><strong>कृषि विज्ञान केंद्र (KVK) और कृषि विश्वविद्यालय:</strong> कई बार नई किस्मों का बीज सबसे पहले यहीं मिलता है।</li>
      <li><strong>सहकारी समितियाँ और लाइसेंसधारी दुकानदार:</strong> पक्का बिल लें, जिस पर किस्म का नाम और लॉट नंबर लिखा हो।</li>
    </ul>
    <p>
      बाज़ार में 5 किलो के पैक का <strong>अनुमानित</strong> दाम आप <a href="/product/wheat-seeds-hd-2967">HD 2967 बीज वाले पेज</a>
      पर देख सकते हैं — वह पक्का रेट नहीं है, दुकान और इलाके के हिसाब से बदलता है।
    </p>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        <strong>खुला, बिना टैग का "2967" बीज न खरीदें।</strong> प्रमाणित बीज की बोरी पर <strong>नीला टैग</strong>
        लगा होता है, जिस पर किस्म, लॉट नंबर, जाँच की तारीख और अंकुरण लिखा होता है। बोरी, टैग और बिल फसल कटने तक
        संभालकर रखें — बीज ख़राब निकला तो शिकायत इन्हीं से होगी। रेट और अनुदान की पुष्टि अपने ब्लॉक कृषि कार्यालय से करें।
      </div>
    </div>
    <p>
      <strong>अपना बचाया बीज?</strong> गेहूं में अपना साफ़, छँटा हुआ बीज अगले साल बोया जा सकता है, बशर्ते उसमें दूसरी
      किस्म की मिलावट न हो और बोने से पहले उसका उपचार हो। पर हर कुछ साल में नया प्रमाणित बीज लेना अच्छा रहता है, और
      जिस खेत में पिछले साल रतुआ आया हो, वहाँ का बीज दोबारा न बोएँ।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- MISTAKES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🚫</span>
      <h2>ये गलतियाँ कभी न करें</h2>
    </div>
    <ul>
      <li><strong>"पिछली बार अच्छी हुई थी" सोचकर आँख बंद करके 2967 बोना</strong> — रोग का फफूंद बदल चुका है। पिछले साल का अनुभव और इस साल की KVK सलाह, दोनों देखें।</li>
      <li><strong>दिसंबर में 2967 बोना</strong> — यह समय पर बुवाई की किस्म है। देर हो गई है तो पछेती किस्म लें।</li>
      <li><strong>अक्टूबर की गर्मी में बोना</strong> — कल्ले कम, बालियाँ छोटी। अगेती बुवाई के लिए अलग किस्में हैं।</li>
      <li><strong>बिना टैग और बिना बिल का बीज</strong> — नाम 2967, अंदर कुछ और। नुकसान हुआ तो कोई ज़िम्मेदार नहीं।</li>
      <li><strong>हर पीलेपन को रतुआ मानकर दवा छिड़कना</strong> — पहले उँगली पर पाउडर देखें। बिना ज़रूरत छिड़काव पैसे की बर्बादी है।</li>
      <li><strong>सारा खेत एक ही किस्म से</strong> — दो किस्में बोने से रोग आने पर पूरा खेत एक साथ नहीं बिगड़ता।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>HD 2967 — कब क्या करें</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>अक्टूबर का आख़िर</td><td>KVK से इस साल की किस्म-सूची लें, प्रमाणित बीज और बिल का इंतज़ाम करें</td></tr>
        <tr><td>1 – 25 नवंबर</td><td>बीज उपचार के बाद सीड ड्रिल से बुवाई</td></tr>
        <tr><td>बुवाई के 20–25 दिन बाद</td><td>पहली सिंचाई (CRI अवस्था) — सबसे ज़रूरी पानी</td></tr>
        <tr><td>दिसंबर – जनवरी</td><td>खरपतवार नियंत्रण; पाले वाली रातों में हल्की सिंचाई</td></tr>
        <tr><td>दिसंबर के अंत – फ़रवरी</td><td>हर हफ़्ते पीले रतुआ की जाँच, ख़ासकर किनारे और छाँव वाले हिस्से</td></tr>
        <tr><td>फ़रवरी (लगभग 98 दिन पर)</td><td>बालियाँ निकलना; इस समय पानी की कमी न होने दें</td></tr>
        <tr><td>मार्च</td><td>दाना भरना; गर्म हवा वाले दिनों में हल्की सिंचाई</td></tr>
        <tr><td>अप्रैल (लगभग 140–145 दिन पर)</td><td>कटाई; बेचने से पहले सरकारी खरीद का पंजीकरण</td></tr>
      </tbody>
    </table>
    <p>
      गेहूं के सरकारी समर्थन मूल्य की जानकारी <a href="/articles/rabi-msp-2027-28">रबी MSP 2027-28</a> में है, और मंडी का
      रोज़ का भाव <a href="/bhav/wheat">गेहूं का आज का भाव</a> पर।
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
      HD 2967 ने उत्तर भारत के किसानों को दस साल से ज़्यादा भरोसेमंद फसल दी है। याद रखने की तीन बातें:
      <strong>पहली</strong> — यह <strong>1–25 नवंबर की, सिंचित खेत की</strong> किस्म है, लगभग 140–145 दिन में पकती है।
      <strong>दूसरी</strong> — इसकी सबसे बड़ी कमज़ोरी अब <strong>पीला रतुआ</strong> है, इसलिए ठंडे-नम इलाकों में
      <strong>DBW 187, HD 3226, PBW 826</strong> जैसी नई किस्मों पर विचार करें। <strong>तीसरी</strong> — बीज हमेशा
      <strong>नीले टैग और बिल</strong> के साथ लें।
    </p>
    <p><strong>किस्म पुरानी हो सकती है, पर खेत की निगरानी कभी पुरानी नहीं होती।</strong></p>
  </section>
"""

FAQS = [
    ("HD 2967 गेहूं कितने दिन में पक जाता है?",
     "HD 2967 लगभग <strong>140–145 दिन</strong> में पकती है — ICAR के शोध में समय पर बुवाई पर 143 दिन दर्ज हुए हैं। बालियाँ लगभग 98 दिन पर निकलती हैं। मौसम और बुवाई की तारीख के साथ यह समय कुछ दिन आगे-पीछे होता है।"),
    ("2967 गेहूं की बुवाई कब करें?",
     "HD 2967 की बुवाई <strong>1 से 25 नवंबर</strong> के बीच करें — यह समय पर बुवाई की किस्म है। अक्टूबर की गर्मी में या 25 नवंबर के बाद इसे न बोएँ; देर होने पर HD 3059, DBW 173 जैसी पछेती किस्में लें।"),
    ("HD 2967 की पैदावार कितनी है?",
     "परीक्षणों में HD 2967 की औसत उपज लगभग <strong>51 क्विंटल (एक हेक्टेयर में)</strong>, यानी लगभग 20 क्विंटल (एक एकड़ में) रही है। यह 109 समन्वित परीक्षणों का औसत है, कोई वादा नहीं — असली उपज बुवाई की तारीख, सिंचाई और मिट्टी पर निर्भर है।"),
    ("एक एकड़ में 2967 गेहूं का कितना बीज लगता है?",
     "समय पर बुवाई में एक एकड़ में लगभग <strong>40 किलो बीज</strong> लगता है (एक हेक्टेयर में लगभग 100 किलो)। देर से बुवाई में बीज लगभग एक-चौथाई बढ़ाया जाता है, पर देर हो तो 2967 की जगह पछेती किस्म ही लें।"),
    ("2967 गेहूं का बीज क्या रेट है?",
     "HD 2967 के बीज का <strong>कोई एक सरकारी रेट नहीं है</strong> — दाम विक्रेता, बीज की श्रेणी और अनुदान पर निर्भर है। राजकीय बीज भंडार पर कई राज्यों में प्रमाणित बीज अनुदान पर मिलता है; बाज़ार का अनुमानित दाम KrashiMitra के HD 2967 बीज पेज पर दिखता है, जो पक्का रेट नहीं है।"),
    ("क्या HD 2967 में पीला रतुआ लगता है?",
     "हाँ, <strong>अब HD 2967 पीले रतुआ के प्रति संवेदनशील</strong> पाई गई है, जबकि जारी होते समय (2011) यह प्रतिरोधी थी। रोग के फफूंद के नए रूप आने से ऐसा हुआ। ठंडे-नम, पहाड़ से लगे इलाकों में दिसंबर से फ़रवरी तक हर हफ़्ते खेत की जाँच करें।"),
    ("HD 2967 की जगह कौन सी किस्म बोएँ?",
     "उत्तर के मैदानों में समय पर सिंचित बुवाई के लिए <strong>DBW 187 (करण वंदना), HD 3226, PBW 826 और DBW 222</strong> अच्छे विकल्प हैं। DBW 187 पीले और भूरे रतुआ के प्रति प्रतिरोधी है और परीक्षणों में HD 2967 से लगभग 9–10% आगे रही। अंतिम चुनाव अपने KVK की इस साल की सूची से करें।"),
    ("क्या HD 2967 मध्य प्रदेश में बो सकते हैं?",
     "HD 2967 मुख्य रूप से <strong>उत्तर-पश्चिमी और उत्तर-पूर्वी मैदानों</strong> के लिए जारी हुई है, मध्य प्रदेश वाले मध्य क्षेत्र के लिए नहीं। MP की गर्मी और सिंचाई के हिसाब से वहाँ दूसरी किस्में अनुशंसित हैं — अपने ज़िले के KVK से पूछें।"),
]

ARTICLE = {
    "slug": "hd-2967-gehun-kisme",
    "date": "2026-11-19",
    "date_label": "नवंबर 2026",
    "read_time": 10,
    "word_count": 2400,
    "lang": "hi",

    "section": "फसल गाइड",
    "cat_label": "फसल गाइड",
    "cat_query": "anaaj",
    "breadcrumb_leaf": "HD 2967 गेहूं",

    "title": "HD 2967 गेहूं की किस्म — बुवाई, पकने के दिन और बीज (2026)",
    "description": "HD 2967 लगभग 143 दिन में पकती है, बुवाई 1–25 नवंबर, औसत उपज लगभग 51 क्विंटल (एक हेक्टेयर में)। पर अब पीला रतुआ लगता है — 2026 में कौन सी नई किस्म लें।",
    "keywords": "HD 2967, 2967 गेहूं, 2967 gehu ki variety, 2967 गेहूं का बीज, hd 2967 wheat variety details in hindi, 2967 gehun ka beej, एचडी 2967, गेहूं की किस्म, gehu ki variety, DBW 187 करण वंदना, HD 3226, PBW 826, पछेती गेहूं की किस्म",

    "og_title": "HD 2967 गेहूं — 143 दिन, बुवाई 1–25 नवंबर, और अब कौन सी नई किस्म | KrashiMitra.in",
    "og_desc": "उत्तर भारत की सबसे भरोसेमंद गेहूं किस्म पर अब पीला रतुआ लगने लगा है। पूरी पहचान और नई किस्मों से तुलना।",

    "hero_image": ("images/articles/hd-2967-gehun-kisme.webp",
                   "हरियाणा में बालियाँ निकल आया हरा गेहूं का खेत",
                   "हरियाणा में फ़रवरी में बालियाँ निकल आया गेहूं का खेत। तस्वीर में कौन सी किस्म है, यह दर्ज नहीं है।"),

    "headline": "HD 2967 गेहूं की किस्म — पकने के दिन, बुवाई का समय, उपज, पीला रतुआ और नई किस्में",
    "headline_en": "HD 2967 Wheat Variety — Maturity, Sowing Time, Yield, Yellow Rust and Newer Replacements",
    "schema_desc": "HD 2967 गेहूं किस्म की पूरी पहचान: ICAR-IARI की 2011 की किस्म, समय पर सिंचित बुवाई, लगभग 143 दिन में पकना, परीक्षणों में औसत उपज, अब पीले रतुआ के प्रति संवेदनशीलता, DBW 187, HD 3226, PBW 826 जैसी नई किस्मों से तुलना, पछेती किस्में और प्रमाणित बीज कहाँ से लें।",
    "schema_keywords": ["HD 2967", "2967 गेहूं", "HD 2967 wheat variety", "गेहूं की किस्म", "DBW 187"],

    "h1": "HD 2967 गेहूं की किस्म — पूरी जानकारी",
    "h1_en": "HD 2967 Wheat Variety — Complete Guide for 2026",
    "share_title": "HD 2967 गेहूं — कितने दिन में पकती है, कब बोएँ, और 2026 में कौन सी नई किस्म",
    "hero_excerpt": "दस साल से ज़्यादा उत्तर भारत की सबसे भरोसेमंद गेहूं किस्म रही 2967 पर अब पीला रतुआ लगने लगा है। बोने से पहले जानें — कहाँ, कब, और इसकी जगह क्या।",
    "lede_h2": "HD 2967 — एक नज़र में",

    "badges": [("badge-season", "🗓️ बुवाई 1–25 नवंबर"),
               ("badge-location", "📍 उत्तर-पश्चिम व उत्तर-पूर्व मैदान"),
               ("badge-disease", "⚠️ पीला रतुआ का ख़तरा")],

    "quick_facts": [("", "🌾", "143 दिन", "लगभग पकने का समय"),
                    ("warn", "🗓️", "1–25 नवं", "बुवाई की सही खिड़की"),
                    ("danger", "🍂", "पीला रतुआ", "अब सबसे बड़ी कमज़ोरी")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("wheat", "गेहूं का भाव"), ("barley-jau", "जौ का भाव"),
                   ("mustard", "सरसों का भाव")],

    "card": {
        "emoji": "🌾",
        "bg": "#fffbeb",
        "accent": "#b45309",
        "tag": "गेहूं · किस्म",
        "tag_bg": "#fef3c7",
        "tag_color": "#92400e",
        "title": "HD 2967 गेहूं — 143 दिन, बुवाई 1–25 नवंबर, और नई किस्में",
        "cats": "anaaj",
        "keywords": "HD 2967 2967 गेहूं gehu variety किस्म बीज beej रतुआ yellow rust DBW 187 करण वंदना HD 3226 PBW 826 पछेती",
    },

    "related": [
        (f"{SITE}/articles/gehun-unnat-kheti", "#b45309", "🌾", "गेहूं · खेती",
         "गेहूं की उन्नत खेती — बुवाई, किस्में, सिंचाई"),
        (f"{SITE}/articles/gehun-ratua-rog", "#dc2626", "🍂", "गेहूं · रोग",
         "गेहूं का रतुआ रोग — पहचान और बचाव"),
        (f"{SITE}/articles/gehun-me-sinchai-kab", "#0369a1", "💧", "गेहूं · सिंचाई",
         "गेहूं में सिंचाई कब करें — CRI से दाना भरने तक"),
        (f"{SITE}/articles/sharbati-gehun-mp", "#92400e", "🌾", "गेहूं · मध्य प्रदेश",
         "शरबती गेहूं (C-306) — बुवाई और भाव"),
        (f"{SITE}/articles/beej-upchar-vidhi", "#15803d", "🌱", "बीज · उपचार",
         "बीज उपचार विधि — बोने से पहले"),
        (f"{SITE}/bhav/wheat", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "गेहूं का आज का मंडी भाव — राज्यवार LIVE रेट"),
    ],
}
