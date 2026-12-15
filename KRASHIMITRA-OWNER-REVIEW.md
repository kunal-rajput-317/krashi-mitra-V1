# KrashiMitra.in — Owner’s review and 90-day roadmap

*Review dated 14 December 2026 · [KrashiMitra.in](https://krashimitra.in/)*

> Make KrashiMitra the first website a farmer opens every morning before going to the farm or mandi.

KrashiMitra already has many of the tools a farmer needs. My biggest investment would be connecting them so that a farmer can open one page, check local conditions and prices, and pick up where they left off yesterday.

**Scope.** I reviewed the project code, publicly indexed pages and the September growth plan. Some live pages were inaccessible during the review. I could not independently verify every deployed feature or measure actual loading speed. The screens, prices and calculations below are illustrative. All proposed changes are recommendations.

## 1. What I would fix first

### 1.1 Simplify the homepage

The homepage includes search, ten quick services, featured services, trending searches, weather, mandi prices, government schemes, articles, ads and FAQs. Several sections send people to the same destinations. A farmer returning for wheat prices should see those prices near the top.

I would start with this mobile layout and keep the remaining services in the menu.

```text
🌱 KrashiMitra                         🔔  👤
📍 बिजनौर, उत्तर प्रदेश  ▼

राम-राम किसान जी 🙏
🔍 अपनी समस्या बोलकर पूछें...              🎤

🌤 आज का मौसम
तापमान  |  बारिश  |  हवा  |  पूर्वानुमान

🌾 मेरी मंडी के भाव                    सभी →
फसल       भाव/क्विंटल     रिपोर्ट     बदलाव
गेहूं        ₹ —              —          —
धान         ₹ —              —          —
आलू         ₹ —              —          —

📊 आसपास की मंडियों से तुलना करें
📷 फसल की समस्या पहचानें
📅 मेरी फसल के आज के काम
📰 मेरे जिले की कृषि खबरें

🏠 होम  |  🌾 मंडी  |  📷 सहायता  |  🛒 बाज़ार  |  ☰ अन्य
```

### 1.2 Make location useful without login

The homepage code defaults both weather and mandi prices to Meerut. A farmer visiting from Maharashtra could easily mistake the first weather card for a local forecast.

- Put a state and district selector on every major page.
- Let farmers choose manually or allow location access.
- Remember a manual choice on the device and make it easy to change.
- Keep the selected district consistent across weather and prices.
- Show the area covered by each result. If district data is unavailable, explain that before showing a wider state summary.

### 1.3 Protect the accuracy of mandi prices

I would treat [Mandi Bhav](https://krashimitra.in/bhav) as the most important part of the business. A farmer should immediately know when a price was reported and what it represents.

| Finding from the code review | What I would change |
|---|---|
| Homepage WhatsApp text can describe an older price as today’s price. | Include the report date in every message. |
| Some MSP comparisons use today’s wording. | Use the same date as the price being compared. |
| Different varieties can have different prices. | Display the selected variety beside the rate. |
| Net-price comparisons can include older reports. | Date each result and separate older quotes from current comparisons. |
| Freight estimates use district centres. | Use actual mandi coordinates where available and label distance estimates clearly. |

**Sample price card**

```text
🌾 गेहूं — बिजनौर मंडी
उदाहरण • अनुमानित भाव ₹2,650 प्रति क्विंटल

न्यूनतम       ₹2,550
अधिकतम       ₹2,720
किस्म          दारा

📅 रिपोर्ट की तारीख • 13 दिसंबर 2026
📊 पिछली रिपोर्ट से • ₹30 अधिक
📍 स्रोत • Agmarknet

[ तुलना करें ]  [ अलर्ट लगाएं ]  [ शेयर करें ]
```

If no new report has arrived, say **नई रिपोर्ट नहीं आई है**. Show **भाव स्थिर है** only when two comparable reports actually show the same price.

### 1.4 Make agricultural news easier to trust

Some predefined [Krashi News](https://krashimitra.in/krashi_news) articles use fixed labels such as `आज ताज़ा`, `कल` and `2 दिन पहले`. Those labels can become misleading as time passes.

I would publish the actual publication and update dates, link to original sources, and calculate relative dates from the publication time. I would also add district and state filters, separate news from educational guides, and have an editor review AI-generated material. I would remove empty engagement counters and use headlines that accurately describe each story.

### 1.5 Reduce interruptions

Location prompts, social invitations, installation prompts, festival messages, shop promotions, ads and floating help buttons all compete for limited space on a phone.

- Show at most one promotional popup per session, after the farmer gets an answer.
- Keep ads clear of price tables and essential controls.
- Respect declined prompts.
- Keep basic information accessible without an account.

### 1.6 Make Krashi Bazar useful when listings are scarce

The default feed can show ten labelled sample listings when fewer than three real listings are available. I would move those examples into **पोस्ट कैसे करें?** and use a clear message when a local search is empty.

> अभी आपके क्षेत्र में कोई फसल सूचीबद्ध नहीं है।  
> अपनी फसल की जानकारी यहाँ डालें।

I would show listing expiry, last confirmed availability, approximate distance, variety and quality. I would keep marking an item sold and reporting an issue easy to find. Buyer requirements should appear alongside seller listings. I would concentrate initially on a few districts where genuine local activity can develop.

### 1.7 Make the visual design consistent

| Element | My preference |
|---|---|
| Main colours | Dark green with wheat-yellow accents |
| Background | Soft white |
| Hindi typography | Large, legible Devanagari |
| Icons | Consistent outlined icons |
| Buttons | Large, easy-to-tap controls |
| Cards | Minimal borders and shadows |
| Animation | Subtle movement with a clear purpose |
| Navigation | Consistent labels and placement across pages |

I would reduce decorative emojis, gradients and competing button styles.

### 1.8 Test performance on inexpensive Android phones

The shop, marketplace and news pages have relatively large HTML files. File size alone cannot establish how fast they feel. I would test on an inexpensive Android phone with a limited mobile connection.

My targets would be visible main content within 2.5 seconds on the test connection, readable prices before optional features load, and no unexpected layout shifts. I would defer images and maps until needed and clearly date previously loaded information shown offline.

## 2. What I would add

### 2.1 मेरा खेत — Personal farmer dashboard

This would be my largest investment. I would bring Meri Fasal, KrashiBook, weather, mandi alerts and crop calendars together on one screen. Where possible, preferences would stay on the farmer’s device.

```text
🌾 मेरा खेत
📍 बिजनौर, उत्तर प्रदेश

मेरी फसलें
[ गेहूं ]  [ गन्ना ]  [ आलू ]  [ + जोड़ें ]

आज की जानकारी
🌦 स्थानीय मौसम पूर्वानुमान
📅 फसल कैलेंडर के अनुसार आज के काम
📈 मेरी मंडी में भाव का बदलाव
📰 मेरे जिले की नई कृषि खबर
🔔 मेरी फसल से संबंधित सूचना
```

### 2.2 मेरी मंडी — Favourite mandi watchlist

The repository already contains code for remembering a previously viewed mandi. I would extend that idea so farmers can save several crop and mandi combinations without signing in.

**Illustrative watchlist**

| फसल | मंडी | अनुमानित भाव/क्विंटल | रिपोर्ट | बदलाव |
|---|---|---:|---|---:|
| गेहूं | बिजनौर | ₹2,650 | 13 दिसंबर | +₹30 |
| गेहूं | मेरठ | ₹2,620 | 13 दिसंबर | −₹10 |
| आलू | मवाना | ₹850 | 13 दिसंबर | +₹20 |
| धान | नजीबाबाद | ₹2,300 | 11 दिसंबर | नई रिपोर्ट नहीं आई |

### 2.3 Give the net-price calculator a prominent homepage position

The existing [मंडी नेट भाव कैलकुलेटर](https://krashimitra.in/bhav/net-price) helps farmers see how freight affects a price comparison. Here is a hypothetical example for 20 quintals of wheat.

| विवरण | मंडी A | मंडी B |
|---|---:|---:|
| अनुमानित भाव प्रति क्विंटल | ₹2,600 | ₹2,700 |
| कुल कीमत | ₹52,000 | ₹54,000 |
| अनुमानित भाड़ा | ₹800 | ₹3,000 |
| अनुमानित शेष राशि | ₹51,200 | ₹51,000 |

I would let farmers enter actual freight, loading, unloading and other expenses. I would also support manual district selection without GPS, comparisons of the same variety, report dates for each result, and a clear retry message if recalculation fails. The results should remain estimates for comparison.

### 2.4 बोलता हुआ कृषि मित्र — Voice assistance

Extend existing voice search and news audio to common questions.

- “आज बिजनौर में गेहूं का क्या भाव है?”
- “कल बारिश होगी क्या?”
- “मेरे आसपास आलू का भाव बताओ।”
- “मेरी फसल का कैलेंडर खोलो।”
- “मुझे सरकारी योजना की जानकारी चाहिए।”

For price questions, read out the market, available price, report date and source. Include a **🔊 सुनें** button on important mandi, weather and scheme pages.

### 2.5 WhatsApp-ready mandi cards

Let farmers share one crop or a district report, download an image, or copy the text. Every card should carry the source, reporting dates and a direct link back to the relevant page.

```text
🌱 KrashiMitra
बिजनौर मंडी भाव • उदाहरण

फसल       अनुमानित भाव/क्विंटल    रिपोर्ट
गेहूं            ₹2,650             13 दिसंबर 2026
आलू             ₹850               13 दिसंबर 2026
मक्का           ₹2,200             12 दिसंबर 2026

स्रोत • Agmarknet
krashimitra.in
```

### 2.6 किसान कैलकुलेटर — Farming calculators

| Calculator | Purpose |
|---|---|
| जमीन माप | Convert bigha, acre and hectare using regional definitions |
| खेती खर्च | Add cultivation expenses |
| फसल उत्पादन | Calculate total harvested quantity |
| मंडी हिसाब | Calculate proceeds using entered prices |
| भाड़ा | Estimate transport expenses |
| मजदूरी | Calculate labour expenses |
| डीजल | Calculate fuel expenses |
| बोरी हिसाब | Convert bags into kilograms and quintals |
| फसल लागत | Calculate production cost per quintal |
| खेत का क्षेत्रफल | Estimate area using existing map tools |

I would keep these tools free, mobile-friendly and usable without login.

### 2.7 District agricultural pages

Build on the existing [Bijnor wheat page](https://krashimitra.in/bhav/wheat/uttar-pradesh/bijnor) and district maps. A **बिजनौर — किसान सेवा केंद्र** page could bring together local and nearby mandi prices, available weather, crop calendars, relevant schemes, agricultural news, real marketplace listings, a district map and farming guides.

Start where the website already has meaningful usage and reliable district information.

### 2.8 Improve crop photo assistance

The homepage uses **विशेषज्ञ सलाह** for a link that opens AI chat. I would label it **AI कृषि सहायता** so farmers know who is responding.

After a photo upload, describe visible symptoms, explain possible causes, ask for missing details and describe the limits of photo identification. Make it easy to find guidance from a KVK or the agricultural department.

### 2.9 Give farmers control over daily updates

Let farmers opt in by topic, select a delivery time and stop all alerts easily. Send an update only when relevant information is available.

```text
मेरी सूचनाएं

☑ मेरी मंडी का नया भाव
☑ मौसम की महत्वपूर्ण सूचना
☑ मेरी फसल के कैलेंडर की सूचना
☐ सरकारी योजनाएं
☐ कृषि समाचार

समय चुनें     [ सुबह 6 बजे ▼ ]
[ सभी सूचनाएं बंद करें ]
```

## 3. How I would grow Google traffic

The September growth plan identified mandi prices, maps and articles as important sources of discovery. I would check current Search Console data before committing resources.

| Priority | Area | Investment |
|---:|---|---|
| 1 | Mandi Bhav | Very high |
| 2 | District and state maps | High |
| 3 | Farming calculators | High |
| 4 | Agricultural articles | High |
| 5 | Animal husbandry and egg rates | Medium-high |
| 6 | Weather | Medium-high |
| 7 | Agricultural news | Medium |
| 8 | Marketplace | Targeted local growth |
| 9 | International pages | Low for now |

I would improve pages that receive impressions but few clicks, use Hindi, English and Roman Hindi naturally, and fill gaps in existing pages. I would connect crops, districts, maps and calculators through useful links, improve downloadable maps, update seasonal guides and consolidate repetitive pages. A price page should still help when today’s report has yet to arrive.

## 4. How I would approach revenue

| Existing opportunity | Priority |
|---|---|
| Clearly labelled agricultural brand sponsorships | Very high |
| Local agricultural shop listings | Very high |
| Display advertisements | High |
| Disclosed affiliate products | High |
| Paid premium marketplace memberships | Medium |
| Existing equipment rental listings | Medium |

I would build relationships with agricultural businesses and prepare a private sponsor presentation using genuine, aggregate measurements of audience geography, crop interests, relevant page traffic, returning visitors and campaign performance.

Every paid placement should say **प्रायोजक · Sponsored**. Sponsorships must remain independent of mandi rankings, farming guidance and editorial decisions. The blue tick represents paid premium membership only.

Before expanding commercial activity, I would confirm completion of the order-data protection checklist and finalize the named grievance officer information in the terms.

## 5. What I would pause

- Unrelated new categories and additional homepage sections.
- Extra popups, decorative animations and ads whose impact has yet to be measured.
- International expansion while domestic repeat usage needs attention.
- Large batches of repetitive AI articles.
- Features developed without understanding existing usage.
- Login requirements for basic information.

**The test for each feature is simple.** Does it make a task easier for a farmer or give them a useful reason to return?

## 6. My 90-day roadmap

### Days 1–30 — Fix the foundation

- [ ] Simplify the homepage and standardize navigation.
- [ ] Fix district selection across weather and mandi prices.
- [ ] Correct price dates, comparisons and WhatsApp sharing.
- [ ] Replace fixed news timestamps.
- [ ] Test performance on inexpensive phones and reduce interruptions.
- [ ] Complete outstanding privacy and trust checks.

### Days 31–60 — Give farmers reasons to return

- [ ] Launch the personalized dashboard.
- [ ] Complete the favourite mandi watchlist.
- [ ] Improve the net-price calculator.
- [ ] Add audio playback for mandi prices.
- [ ] Launch shareable mandi cards.
- [ ] Improve notification preferences.

### Days 61–90 — Expand useful services

- [ ] Launch farming calculators.
- [ ] Improve district information pages.
- [ ] Develop genuine marketplace activity in selected districts.
- [ ] Improve high-potential search landing pages.
- [ ] Strengthen existing sponsorship opportunities.
- [ ] Review which changes increased repeat usage.

## 7. My assessment and success measures

These are subjective product assessments based on the available code and indexed pages. They do not represent measured usability, performance or customer ratings.

| Category | Assessment |
|---|---:|
| Business concept | 9/10 |
| Agricultural usefulness | 8.5/10 |
| Feature availability | 9/10 |
| SEO potential | 9/10 |
| Homepage simplicity | 6/10 |
| Personalization | 5.5/10 |
| Design consistency | 6.5/10 |
| Returning-user experience | 6/10 |
| Marketplace maturity | 5/10 |
| Monetization potential | 8/10 |
| **Overall judgment** | **7.3/10** |

The measure I would watch most closely is **the percentage of first-time visitors who return within seven days**. I would also review how often people save a mandi, complete a calculation, share a price and return directly.

## 8. If I could add only five things

| Rank | Feature | Main benefit |
|---:|---|---|
| 1 | मेरा खेत personalized homepage | Relevant daily information |
| 2 | Favourite mandi watchlist | Faster repeat visits |
| 3 | Improved net-price calculator | Practical cost comparisons |
| 4 | WhatsApp mandi image cards | Easy sharing beyond Google |
| 5 | Voice-based farming experience | Accessibility |

## Final recommendation

I would position KrashiMitra as **a farmer’s everyday digital companion**. A farmer could check the weather in the morning, get assistance in the field, compare dated prices and transport costs before a mandi visit, and catch up on local news in the evening.

Much of that infrastructure already exists. I would start by making the first screen answer three questions reliably. **Is this my district? When was this price reported? What has changed since my last visit?**
