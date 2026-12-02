# -*- coding: utf-8 -*-
# ============================================================
# इसबगोल की खेती — बुवाई का समय, किस्में, सिंचाई, तुलासिता रोग, कटाई और मंडी
#
# Why this topic (1 Dec 2026): isabgol is sown late Oct–Nov in Rajasthan,
# Gujarat and MP, so in December the crop is in the field (weeding, the 30-day
# irrigation, downy mildew watch) and late sowers are still deciding. ZERO
# coverage on the site while /bhav/isabgul-psyllium exists. Claimed with the
# three parallel sessions (round 3).
#
# Sources:
#   · Sowing: last week of Oct to second fortnight of Nov ideal; yield falls
#     when sowing slips past the first fortnight of December (ICAR Indian
#     Horticulture / AAZ papers; Krishi Jagran guide). Depth 1–2 cm (Hindi
#     Vikaspedia). Seed 4–5 kg a hectare in line sowing vs 8–10 kg broadcast
#     by farmers in a demonstration study; higher seed rate linked to more
#     downy mildew.
#   · Varieties: GI-2 900–1000 kg a hectare, GI-3 about 1300 kg (extension
#     summaries of SDAU work); JI-4 (Jawahar Isabgol-4) recommended in MP; RI-1
#     (Rajasthan) brown seed, moderate resistance to downy mildew, yield gains
#     over the check RI-89 in trials.
#   · Downy mildew (Peronospora plantaginis) is the main disease; in one study
#     the highest nitrogen level raised disease severity by more than 65%.
#   · Irrigation on sandy loam: at sowing, ~30 days, ~70 days. 2–3 weedings in
#     the first two months. Rain and dew at maturity are very harmful.
#   · Area: India first in area and production; MP districts Neemuch, Ratlam,
#     Mandsaur, Ujjain, Shajapur (Hindi Vikaspedia); Rajasthan largest area.
#     National productivity ~670 kg a hectare; Rajasthan ~512 kg (older study).
# No chemical is named and no dose printed (LEGAL_RULES §2). Yields are trial
# or average figures, labelled as such; no price promise (LEGAL_RULES §3).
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
      <strong>इसबगोल</strong> (ईसबगोल, psyllium) की भूसी दुनिया भर में दवा और खाने की चीज़ों में इस्तेमाल होती है, और इसके उत्पादन
      में भारत पहले नंबर पर है। देश का ज़्यादातर इसबगोल <strong>राजस्थान, गुजरात और मध्य प्रदेश</strong> के सूखे इलाकों में होता है —
      मध्य प्रदेश में नीमच, रतलाम, मंदसौर, उज्जैन और शाजापुर इसके बड़े ज़िले हैं।
    </p>
    <p>
      यह कम पानी वाली रबी फसल है, पर बहुत नाज़ुक भी: <strong>बुवाई में देर, ज़्यादा बीज, ज़्यादा नाइट्रोजन और पकते समय बारिश-ओस</strong> —
      इनमें से कोई एक ग़लती पूरी फसल बिगाड़ सकती है। दिसंबर में फसल खेत में है, इसलिए यह लेख बुवाई के साथ-साथ अभी के कामों —
      निराई, सिंचाई और तुलासिता रोग की निगरानी — पर भी है।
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

  <!-- CLIMATE / SOIL -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌤️</span>
      <h2>मौसम और मिट्टी</h2>
    </div>
    <ul>
      <li><strong>ठंडा और सूखा मौसम:</strong> इसबगोल ठंडे, सूखे रबी मौसम की फसल है। बढ़वार के समय हल्की ठंड ठीक है।</li>
      <li><strong>पकते समय बारिश सबसे बड़ा ख़तरा:</strong> फसल पकते समय बारिश या भारी ओस पड़ने पर बीज झड़ जाते हैं या फूल जाते हैं, और फसल पूरी तरह ख़राब हो सकती है। इसीलिए यह सूखे इलाकों की फसल है।</li>
      <li><strong>मिट्टी:</strong> हल्की, पानी निकलने वाली बलुई दोमट मिट्टी सबसे अच्छी। भारी, पानी रुकने वाली ज़मीन में रोग ज़्यादा आता है।</li>
      <li><strong>खेत की तैयारी:</strong> बीज बहुत छोटा होता है, इसलिए खेत भुरभुरा और समतल होना चाहिए — ढेले न रहें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- VARIETIES -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🌱</span>
      <h2>इसबगोल की उन्नत किस्में</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>किस्म</th><th>कहाँ की</th><th>ख़ास बात</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>गुजरात इसबगोल-2 (GI-2)</strong></td><td>गुजरात</td><td>परीक्षणों में लगभग 9–10 क्विंटल (एक हेक्टेयर में); बहुत प्रचलित</td></tr>
        <tr><td><strong>गुजरात इसबगोल-3 (GI-3)</strong></td><td>गुजरात</td><td>परीक्षणों में लगभग 13 क्विंटल (एक हेक्टेयर में) तक</td></tr>
        <tr><td><strong>जवाहर इसबगोल-4 (JI-4)</strong></td><td>मध्य प्रदेश</td><td>MP के लिए अनुशंसित</td></tr>
        <tr><td><strong>RI-1</strong></td><td>राजस्थान</td><td class="healthy">भूरा बीज; तुलासिता रोग के प्रति मध्यम प्रतिरोध; परीक्षणों में पुरानी RI-89 से आगे</td></tr>
        <tr><td><strong>RI-89</strong></td><td>राजस्थान</td><td>पुरानी प्रचलित किस्म, परीक्षणों में तुलना के लिए</td></tr>
      </tbody>
    </table>
    <p>
      ये परीक्षण के आँकड़े हैं, कोई वादा नहीं — देश की औसत उपज लगभग <strong>6.7 क्विंटल (एक हेक्टेयर में)</strong>, यानी एक एकड़ में
      लगभग 2.7 क्विंटल ही है। अपने इलाके की किस्म KVK या कृषि विश्वविद्यालय से पूछकर लें।
    </p>
  </section>

  <hr class="section-divider" />

  <!-- SOWING -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>बुवाई — समय, बीज और तरीका</h2>
    </div>
    <ul>
      <li><strong>समय:</strong> <strong>अक्टूबर के आख़िरी हफ़्ते से नवंबर के आख़िर तक</strong> सबसे अच्छा। शोध के अनुसार दिसंबर के पहले पखवाड़े के बाद बोने पर उपज घटती है, और देर से बोई फसल पकते समय मार्च की गर्मी और बेमौसम बारिश में फँसती है।</li>
      <li><strong>बीज कम ही रखें:</strong> कतार में बुवाई पर एक एकड़ में लगभग <strong>2 किलो</strong> बीज काफ़ी है। एक प्रदर्शन अध्ययन में किसान छिटककर इसका दोगुना-ढाई गुना बीज डाल रहे थे — ज़्यादा घनी फसल में <strong>तुलासिता रोग</strong> ज़्यादा आता है।</li>
      <li><strong>गहराई बहुत कम:</strong> बीज सिर्फ़ <strong>1–2 से.मी.</strong> गहरा बोएँ। ज़्यादा गहरा बीज अंकुरित ही नहीं होता। छोटे बीज को बराबर बोने के लिए उसमें बारीक रेत या छनी मिट्टी मिला लें।</li>
      <li><strong>कतार में बोएँ:</strong> छिटकवाँ की जगह कतार में बुवाई से निराई आसान होती है, हवा चलती है और रोग कम आता है।</li>
      <li><strong>बीज उपचार:</strong> तुलासिता का फफूंद बीज से भी आता है, इसलिए बोने से पहले बीज उपचार ज़रूर करें — तरीका <a href="/articles/beej-upchar-vidhi">बीज उपचार विधि</a> में है; दवा और मात्रा पैक के लेबल या KVK से।</li>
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

  <!-- CARE -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">💧</span>
      <h2>सिंचाई, खाद और निराई — दिसंबर-जनवरी के काम</h2>
    </div>
    <ul>
      <li><strong>सिंचाई कम और हल्की:</strong> बलुई दोमट मिट्टी में आम तौर पर तीन पानी काफ़ी हैं — <strong>बुवाई के समय, लगभग 30 दिन पर और लगभग 70 दिन पर</strong>। पहला पानी हल्का दें, ताकि छोटा बीज बहकर एक जगह जमा न हो। बालियाँ पकने लगें तो पानी बंद।</li>
      <li><strong>निराई:</strong> शुरू के दो महीनों में 2-3 निराई ज़रूरी है — छोटा पौधा घास से जल्दी दब जाता है।</li>
      <li><strong>नाइट्रोजन ज़्यादा नहीं:</strong> एक अध्ययन में नाइट्रोजन की सबसे ज़्यादा मात्रा पर तुलासिता रोग 65% से ज़्यादा बढ़ गया। कितनी खाद डालनी है, यह अपने खेत के मृदा स्वास्थ्य कार्ड (Soil Health Card) की सिफ़ारिश से तय करें, या अपने KVK / कृषि विभाग से पूछें।</li>
      <li><strong>पाले की रातें:</strong> पाले की चेतावनी हो तो हल्की सिंचाई से फसल बचती है — <a href="/articles/pala-tushar-se-fasal-bachav">पाले से बचाव</a> देखें।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- DOWNY MILDEW -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🍂</span>
      <h2>तुलासिता (डाउनी मिल्ड्यू) — इसबगोल का सबसे बड़ा रोग</h2>
    </div>
    <table class="article-table">
      <thead>
        <tr><th>पहचान बिंदु</th><th>✅ स्वस्थ</th><th>❌ तुलासिता वाला</th></tr>
      </thead>
      <tbody>
        <tr><td>पत्ती ऊपर से</td><td class="healthy">एक जैसी हरी</td><td class="diseased">पीले-भूरे धब्बे, फिर पत्ती सूखती</td></tr>
        <tr><td>पत्ती नीचे से</td><td class="healthy">साफ़</td><td class="diseased">सुबह के समय सफ़ेद-भूरी रुई जैसी फफूंद</td></tr>
        <tr><td>बालियाँ</td><td class="healthy">लंबी, भरी हुई</td><td class="diseased">छोटी, कम दाने</td></tr>
        <tr><td>कब</td><td class="healthy">—</td><td class="diseased">बालियाँ निकलने के आसपास, ठंडे-नम और बादल वाले दिनों में</td></tr>
      </tbody>
    </table>
    <ul>
      <li><strong>बीज कम, कतार में:</strong> घनी फसल में नमी रुकती है और रोग तेज़ फैलता है।</li>
      <li><strong>नाइट्रोजन संतुलित:</strong> ज़्यादा यूरिया से पत्तियाँ नरम और रोग ज़्यादा।</li>
      <li><strong>सहनशील किस्म:</strong> राजस्थान की RI-1 को तुलासिता के प्रति मध्यम प्रतिरोधी बताया गया है।</li>
      <li><strong>पानी शाम को नहीं:</strong> सिंचाई सुबह करें, ताकि रात में पत्तियाँ गीली न रहें।</li>
    </ul>
    <div class="tip-box warning">
      <span class="tip-icon">⚠️</span>
      <div class="tip-content">
        रोग दिखने पर कौन सी दवा और कब, यह अपने <strong>KVK / कृषि विभाग</strong> से पूछें — मात्रा और छिड़काव का तरीका दवा के पैक पर छपे लेबल से ही
        लें। इसबगोल की भूसी दवा और खाने में जाती है, इसलिए लेबल पर लिखे इंतज़ार के दिन ज़रूर पूरे करें; ख़रीदार अवशेष की जाँच भी करते हैं।
      </div>
    </div>
  </section>

  <hr class="section-divider" />

  <!-- HARVEST -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🧺</span>
      <h2>कटाई, सफ़ाई और बिक्री</h2>
    </div>
    <ul>
      <li><strong>कब काटें:</strong> जब बालियाँ भूरी-लाल हो जाएँ और हल्का दबाने पर बीज निकलने लगे। नवंबर में बोई फसल आम तौर पर फ़रवरी के आख़िर से मार्च में तैयार होती है।</li>
      <li><strong>सुबह काटें:</strong> ओस से हल्की नम बालियाँ सुबह काटने पर कम झड़ती हैं। पर कटी फसल को बारिश और ओस से बचाकर रखें।</li>
      <li><strong>मौसम देखकर:</strong> कटाई से पहले मौसम का पूर्वानुमान देखें — पकी फसल पर बारिश सबसे बड़ा नुकसान है।</li>
      <li><strong>बिक्री:</strong> इसबगोल की बड़ी मंडियाँ गुजरात का ऊंझा और मध्य प्रदेश का नीमच हैं। साफ़, सूखा और एक रंग का बीज अच्छे भाव पर बिकता है। आज का भाव <a href="/bhav/isabgul-psyllium">इसबगोल का मंडी भाव</a> पर देखें — यह अनुमानित भाव है, कोई गारंटी नहीं। मिलकर बेचने के लिए <a href="/articles/fpo-kisan-utpadak-sangathan">FPO</a> और ऑनलाइन बिक्री के लिए <a href="/articles/enam-online-fasal-bechna">e-NAM</a> देखें।</li>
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
      <li><strong>दिसंबर के बीच के बाद बुवाई</strong> — उपज घटती है और पकी फसल मार्च की बारिश में फँसती है।</li>
      <li><strong>ज़्यादा बीज छिटककर बोना</strong> — घनी फसल, ज़्यादा रोग, निराई मुश्किल।</li>
      <li><strong>बीज गहरा बोना</strong> — 2 से.मी. से ज़्यादा गहरा बीज उगता ही नहीं।</li>
      <li><strong>यूरिया ज़्यादा देना</strong> — तुलासिता को न्योता।</li>
      <li><strong>पकती फसल में पानी</strong> — बीज झड़ते हैं, भूसी की गुणवत्ता गिरती है।</li>
      <li><strong>कटी फसल खुले में छोड़ना</strong> — रात की ओस और बारिश बीज बिगाड़ देती है।</li>
    </ul>
  </section>

  <hr class="section-divider" />

  <!-- CALENDAR -->
  <section class="article-section">
    <div class="section-heading">
      <span class="s-icon">🗓️</span>
      <h2>इसबगोल का कैलेंडर</h2>
    </div>
    <table class="article-table">
      <thead><tr><th>समय</th><th>ज़रूरी काम</th></tr></thead>
      <tbody>
        <tr><td>अक्टूबर</td><td>किस्म और प्रमाणित बीज का इंतज़ाम; खेत भुरभुरा और समतल</td></tr>
        <tr><td>अक्टूबर का आख़िर – नवंबर</td><td>बीज उपचार, कतार में 1–2 से.मी. गहरी बुवाई; हल्का पहला पानी; खाद <em>(मात्रा: मृदा स्वास्थ्य कार्ड / पैक का लेबल / KVK के अनुसार)</em></td></tr>
        <tr><td>बुवाई के 20–60 दिन</td><td>2-3 निराई</td></tr>
        <tr><td>बुवाई के लगभग 30 दिन</td><td>दूसरा पानी</td></tr>
        <tr><td>बुवाई के लगभग 70 दिन</td><td>तीसरा पानी; बालियाँ निकलने के आसपास तुलासिता की निगरानी</td></tr>
        <tr><td>फ़रवरी का आख़िर – मार्च</td><td>पानी बंद; बालियाँ भूरी-लाल होने पर सुबह कटाई; मौसम देखकर</td></tr>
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
      इसबगोल कम पानी की फसल है, पर ग़लतियाँ माफ़ नहीं करती। याद रखने की तीन बातें: <strong>पहली</strong> — बुवाई
      <strong>नवंबर के आख़िर तक</strong>, कम बीज, कतार में, 1–2 से.मी. गहरी। <strong>दूसरी</strong> — पानी और नाइट्रोजन दोनों
      <strong>कम और नपे-तुले</strong>, ताकि तुलासिता न आए। <strong>तीसरी</strong> — पकती और कटी फसल को <strong>बारिश-ओस से बचाएँ</strong>।
    </p>
    <p><strong>इसबगोल में कम ही ज़्यादा है — कम बीज, कम पानी, कम यूरिया, और समय पर कटाई।</strong></p>
  </section>
"""

FAQS = [
    ("इसबगोल की बुवाई कब करें?",
     "इसबगोल की बुवाई <strong>अक्टूबर के आख़िरी हफ़्ते से नवंबर के आख़िर तक</strong> सबसे अच्छी है। शोध के अनुसार दिसंबर के पहले पखवाड़े के बाद बोने पर उपज घटती है, और देर की फसल पकते समय बेमौसम बारिश में फँस सकती है।"),
    ("एक एकड़ में इसबगोल का कितना बीज लगता है?",
     "कतार में बुवाई पर एक एकड़ में लगभग <strong>2 किलो बीज</strong> काफ़ी है (एक हेक्टेयर में लगभग 4–5 किलो)। ज़्यादा बीज से फसल घनी होती है और तुलासिता रोग बढ़ता है। बीज सिर्फ़ 1–2 से.मी. गहरा बोएँ।"),
    ("इसबगोल की सबसे अच्छी किस्म कौन सी है?",
     "गुजरात में <strong>GI-2 और GI-3</strong>, मध्य प्रदेश में <strong>JI-4</strong>, और राजस्थान में <strong>RI-1</strong> प्रचलित हैं। RI-1 को तुलासिता के प्रति मध्यम प्रतिरोधी बताया गया है; GI-3 ने परीक्षणों में लगभग 13 क्विंटल (एक हेक्टेयर में) तक दिया। अपने इलाके के लिए KVK से पूछें।"),
    ("इसबगोल में कितनी बार पानी दें?",
     "बलुई दोमट मिट्टी में आम तौर पर <strong>तीन पानी</strong> काफ़ी हैं — बुवाई के समय, लगभग 30 दिन पर और लगभग 70 दिन पर। पहला पानी हल्का रखें, और फसल पकने लगे तो पानी बंद कर दें।"),
    ("इसबगोल में तुलासिता रोग क्यों आता है?",
     "तुलासिता (डाउनी मिल्ड्यू) <strong>घनी फसल, ज़्यादा नाइट्रोजन और ठंडे-नम मौसम</strong> में ज़्यादा आता है — एक अध्ययन में ज़्यादा नाइट्रोजन पर रोग 65% से ज़्यादा बढ़ा। कम बीज, कतार में बुवाई, संतुलित खाद और बीज उपचार से बचाव करें; दवा KVK से पूछकर।"),
    ("इसबगोल की पैदावार कितनी होती है?",
     "देश की औसत उपज लगभग <strong>6.7 क्विंटल (एक हेक्टेयर में)</strong>, यानी एक एकड़ में लगभग 2.7 क्विंटल है। उन्नत किस्मों ने परीक्षणों में 9 से 13 क्विंटल (एक हेक्टेयर में) तक दिया है — यह कोई वादा नहीं, असली उपज बुवाई के समय, रोग और मौसम पर निर्भर है।"),
    ("इसबगोल कहाँ बेचें?",
     "इसबगोल की बड़ी मंडियाँ <strong>ऊंझा (गुजरात) और नीमच (मध्य प्रदेश)</strong> हैं। साफ़, सूखा, एक रंग का बीज बेहतर भाव पाता है। आज का अनुमानित भाव KrashiMitra के इसबगोल भाव पेज पर देखें।"),
]

ARTICLE = {
    "slug": "isabgol-ki-kheti",
    "date": "2026-12-01",
    "date_label": "दिसंबर 2026",
    "read_time": 8,
    "word_count": 1900,
    "lang": "hi",

    "section": "फसल गाइड",
    "cat_label": "फसल गाइड",
    "cat_query": "anaaj",
    "breadcrumb_leaf": "इसबगोल की खेती",

    "title": "इसबगोल की खेती — बुवाई का समय, किस्में और तुलासिता रोग (2026)",
    "description": "इसबगोल नवंबर के आख़िर तक बोएँ; एक एकड़ में ~2 किलो बीज, 1–2 से.मी. गहरा। GI-2, GI-3, JI-4, RI-1; तीन पानी; तुलासिता से बचाव; ऊंझा-नीमच मंडी।",
    "keywords": "इसबगोल की खेती, ईसबगोल की खेती, isabgol ki kheti, isabgol farming, psyllium cultivation, इसबगोल बुवाई का समय, इसबगोल की किस्में, GI-2, RI-1, इसबगोल तुलासिता रोग, इसबगोल का भाव, नीमच मंडी इसबगोल",

    "og_title": "इसबगोल की खेती — बुवाई, किस्में, सिंचाई और तुलासिता से बचाव | KrashiMitra.in",
    "og_desc": "कम पानी की नाज़ुक फसल — कम बीज, कम यूरिया, तीन पानी और समय पर कटाई से इसबगोल की पूरी गाइड।",

    "hero_image": ("images/articles/isabgol-ki-kheti.webp",
                   "इसबगोल (Plantago ovata) के पौधों से भरा खेत",
                   "इसबगोल (Plantago ovata) का खेत। तस्वीर में जगह दर्ज नहीं है।"),

    "headline": "इसबगोल की खेती — बुवाई का समय, बीज, किस्में, सिंचाई, तुलासिता रोग, कटाई और मंडी",
    "headline_en": "Isabgol (Psyllium) Farming — Sowing Time, Varieties, Irrigation, Downy Mildew and Harvest",
    "schema_desc": "इसबगोल की खेती की पूरी जानकारी: अक्टूबर-नवंबर में बुवाई, कम बीज और 1–2 से.मी. गहराई, GI-2, GI-3, JI-4, RI-1 किस्में, तीन सिंचाई, निराई, तुलासिता (डाउनी मिल्ड्यू) से बचाव, कटाई और ऊंझा-नीमच मंडी।",
    "schema_keywords": ["इसबगोल की खेती", "isabgol farming", "psyllium", "इसबगोल तुलासिता", "इसबगोल किस्में"],

    "h1": "इसबगोल की खेती — पूरी जानकारी",
    "h1_en": "Isabgol (Psyllium) Farming — Complete Guide",
    "share_title": "इसबगोल की खेती — कब बोएँ, कितना बीज, कितने पानी, और तुलासिता से बचाव",
    "hero_excerpt": "कम पानी की यह औषधीय फसल नाज़ुक है — देर से बुवाई, ज़्यादा बीज, ज़्यादा यूरिया और पकते समय की बारिश पूरी फसल बिगाड़ देती है। सही तरीका।",
    "lede_h2": "इसबगोल की खेती — एक नज़र में",

    "badges": [("badge-season", "🗓️ बुवाई अक्टूबर–नवंबर"),
               ("badge-location", "📍 राजस्थान, गुजरात, मध्य प्रदेश"),
               ("badge-disease", "⚠️ तुलासिता रोग")],

    "quick_facts": [("", "🌱", "~2 किलो", "एक एकड़ में बीज (कतार में)"),
                    ("warn", "💧", "3 पानी", "बुवाई, ~30 और ~70 दिन"),
                    ("danger", "🍂", "65%+", "ज़्यादा नाइट्रोजन पर रोग बढ़ा")],

    "body": BODY,
    "faqs": FAQS,

    "bhav_links": [("isabgul-psyllium", "इसबगोल का भाव")],

    "card": {
        "emoji": "🌾",
        "bg": "#fefce8",
        "accent": "#a16207",
        "tag": "औषधीय · इसबगोल",
        "tag_bg": "#fef3c7",
        "tag_color": "#92400e",
        "title": "इसबगोल की खेती — बुवाई, किस्में और तुलासिता से बचाव",
        "cats": "anaaj",
        "keywords": "इसबगोल ईसबगोल isabgol psyllium बुवाई किस्म GI-2 RI-1 JI-4 तुलासिता downy mildew नीमच ऊंझा",
    },

    "related": [
        (f"{SITE}/articles/jeeru-kheti-gujarat", "#a16207", "🌿", "मसाला · जीरा",
         "जीरे की खेती — गुजरात"),
        (f"{SITE}/articles/dhaniya-ki-kheti-mp", "#15803d", "🌿", "मसाला · धनिया",
         "धनिया की खेती — मध्य प्रदेश"),
        (f"{SITE}/articles/beej-upchar-vidhi", "#15803d", "🌱", "बीज · उपचार",
         "बीज उपचार विधि — बोने से पहले"),
        (f"{SITE}/articles/pala-tushar-se-fasal-bachav", "#0f766e", "🥶", "मौसम · पाला",
         "पाले से फसल का बचाव"),
        (f"{SITE}/articles/enam-online-fasal-bechna", "#0369a1", "🛒", "मंडी · e-NAM",
         "e-NAM पर फसल ऑनलाइन कैसे बेचें"),
        (f"{SITE}/bhav/isabgul-psyllium", "#1b7a3d", "💰", "मंडी · आज के भाव",
         "इसबगोल का आज का मंडी भाव — राज्यवार LIVE रेट"),
    ],
}
