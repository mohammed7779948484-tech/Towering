# C + G — Platforms, geo-targeting and tracking for the Riyadh 249 SAR offer

**Scope:** Towering Structure (towering.sa: WordPress + WooCommerce, Arabic only). Leads come in through the WhatsApp Business **app** on one Saudi number. The offer is a 249 SAR (incl. VAT) home-maintenance visit, limited to the first 30 homes or 14 days, Riyadh only. The budget is small, a few thousand SAR at most.

**Research date:** 2026-12-25. All URLs below were read on that date. Several pages came from a fetcher cache, and their cached copies are dated 2026-11 to 2026-12. Where a page gave a "last modified" date, it is quoted.

**Method and limits:**
- Sources are official help and developer pages only, except where marked.
- Several Meta Business Help Center pages (facebook.com/business/help/…) block automated reading (robots-disallowed). For those topics I used Meta's **developer** documentation and WhatsApp's own business site instead.
- Snapchat's Business Help Center (businesshelp.snapchat.com) loads only with JavaScript, and every article came back empty. For Snap I used the **Snap Marketing API docs** (developers.snap.com).
- faq.whatsapp.com did not answer; whatsapp.com/faq was used instead.
- No CPM, CPC, CPA or audience-size estimates appear anywhere in this file.
- Evidence labels used: **Verified** = read on an official page. **Observed** = third-party or indirect signal. **Assumption** = my inference, still to be tested.

---

## 1. Meta (Facebook / Instagram) Click-to-WhatsApp (CTWA)

### What the docs say

**Objectives and performance goals** (Marketing API, "Ads that Click to WhatsApp": https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/messaging-ads/click-to-whatsapp, accessed 2026-12-25)
- Supported objectives: "OUTCOME_ENGAGEMENT, OUTCOME_LEADS, OUTCOME_SALES, and OUTCOME_TRAFFIC."
- Optimisation goals by objective:
  - Engagement: CONVERSATIONS, LINK_CLICKS
  - Leads: CONVERSATIONS only (this is the API view)
  - Sales: CONVERSATIONS, OFFSITE_CONVERSIONS and others
  - Traffic: CONVERSATIONS, LANDING_PAGE_VIEWS and others
- Call prompts require Engagement.
- Billing must be IMPRESSIONS.
- Formats: image, video, carousel, slideshow.
- Publishing covers Facebook, Instagram and Messenger. WhatsApp Status is a separate placement option.

**Lead and purchase optimisation for WhatsApp chats** (WhatsApp Business site)
- Source 1: "Optimizing your ads to achieve business goals". The URL sits under *whatsapp-business-app-resources*. https://whatsappbusiness.com/resources/resource-library/down-funnel-optimizations-whatsapp/ (last modified 2026-11-16, accessed 2026-12-25).
  - Lead optimisation targets people "likely to share their contact information."
  - Setup: **Leads objective**, conversion location = Messaging destinations, destination = WhatsApp.
  - Purchase optimisation uses the Sales or Engagement objective with manual setup.
  - Meta's own figures: "24% lower cost per lead compared to ads optimizing for conversations" (test of 116K campaigns, 4–10 Nov 2024). These are Meta's numbers, not a benchmark for us.
  - The page says the option appears "once you've met the eligibility criteria" but does not list the criteria.
- Source 2: "Lead generation strategies for small businesses on WhatsApp". https://whatsappbusiness.com/resources/resource-library/lead-generation-strategies-smb-whatsapp/ (last modified 2026-08-05).
  - It describes the **Engagement** objective → Messaging apps → WhatsApp → performance goal **Leads**.
  - It says this is not available in the EU, UK, Japan or South Korea. Saudi Arabia is not excluded.
- **Conflict:** the two pages name different objectives (Leads vs Engagement). Check which one Ads Manager actually shows on the account.

**WhatsApp Business app vs API**
- WhatsApp's resource on the app's built-in tools lists "Ads that click to WhatsApp" as an app feature and says the app "makes it easy for small business owners to run ads" (https://whatsappbusiness.com/resources/resource-library/small-business-use-whatsapp-business-app/, last modified 2026-11-03).
- The lead-optimisation resources above are filed under the app's resources.
- The Marketing API page does not say whether the app is supported.
- **Conclusion:** CTWA ads work with the app number. **Lead/purchase optimisation eligibility for an app-only account is not stated.**

**Location targeting** (Marketing API Basic Targeting: https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/basic-targeting, accessed 2026-12-25)
- Location type: "The array ['home', 'recent'] is the only option available." The default is also ['home','recent'].
  - So advertisers **can no longer choose "people living in" only**. Every location ad set reaches "people living in **or recently in**" the area.
  - Third-party corroboration: the separate options were removed around April 2023 with no official announcement (Jon Loomer, https://www.jonloomer.com/big-change-to-meta-ads-location-targeting/, updated 2025-03-01). This is an Observed source.
- Radius around a custom location or pin: "From 0.63 to 50 miles, or 1 to 80 kilometers."
- Radius around a city: "from 10 to 50 miles or 17 to 80 kilometers."
- Limits: cities 250, regions 200, zips 50,000.
- The Business Help Center page "Use location targeting" (https://www.facebook.com/business/help/365561350785642) **could not be fetched** (robots-disallowed).

**Advantage+ audience** (https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience, accessed 2026-12-25)
- "Location constraints" are "non-negotiable business constraints" that "are not expanded."
- Minimum age is also a hard constraint (age_min 18–25 when the feature is on; age_max fixed at 65).
- Interests and other detailed targeting are only suggestions and can be expanded.
- **Conclusion:** location stays a hard limit, but that limit is "living in or recently in."

**Prefilled message, ice breakers and flows in the ad** (CTWA API page above)
- The prefilled ("autofill") message is set through page_welcome_message. Meta's default text is "Hello! Can I get more info on this?"
- Ice breakers: up to 3 tappable questions.
- The greeting can carry a CTA (call / url / catalog / **flow**).
- WhatsApp Flows require a WhatsApp Business **Account (Platform)**: the flow "must belong to the same WhatsApp Business Account as the promoted phone number."
- **Assumption:** Flows are not available to an app-only number.

**Lead (Instant) forms with qualifying questions**
- Meta help pages exist: "Add conditional answers" (https://www.facebook.com/business/help/154286325106161) and "Ask the right questions" (https://en-gb.facebook.com/business/help/1607931762802448). **Their body text could not be read** (robots / login wall). I therefore cannot quote the exact form types or question rules.
- The Meta page on lead ads that click to message says: "Start with qualifying, easy questions and ask more sensitive ones later" and "Six questions or fewer is usually optimal" (https://www.facebook.com/business/ads/ad-objectives/lead-generation/lead-ads-with-messaging, accessed 2026-12-25).

**Reporting WhatsApp conversions back to Meta: Conversions API for Business Messaging** (https://developers.facebook.com/documentation/ads-commerce/conversions-api/business-messaging, accessed 2026-12-25)
- You must be "integrated with one of the two WhatsApp Business Platform integration options" (Cloud API recommended, or On-Premises).
- It also requires a developer app with whatsapp_business_management and whatsapp_business_manage_events permissions.
- Events carry action_source "business_messaging", messaging_channel "whatsapp", and the click ID **ctwa_clid**. The ctwa_clid comes from the Messages **webhook**, which only the API provides.
- Supported events include LeadSubmitted, QualifiedLead and Purchase.
- **The WhatsApp Business app is not mentioned.** In effect, CAPI for Business Messaging requires the API.

### Implication for a tiny Riyadh WhatsApp-led campaign
- **Use CTWA.** It goes straight to the number the team already answers, and it works with the app.
- **Objective:**
  - Start with **Leads (or Engagement) → WhatsApp → Leads goal** if Ads Manager offers it on this account.
  - Otherwise use Engagement → Maximise conversations.
  - Pick the option that actually appears, and record which one.
- **Out-of-Riyadh leakage is partly built in.** "Recently in" visitors and travellers inside a Riyadh target still count as eligible. Mitigations:
  - Target **Riyadh city** or a few pin-drop radii (1–80 km) over the neighbourhoods the crew can actually serve. Never target "Saudi Arabia" or the Riyadh *region* (the region includes towns far outside the city).
  - Keep Advantage+ audience on if wanted; it will not widen location.
  - Put "الرياض فقط" (Riyadh only) in the creative's first second and in the primary text.
  - Use the prefilled message and ice breakers to ask for the **district (الحي)** up front, e.g. "أرغب بحجز زيارة 249 — حيّي: ___" ("I'd like to book the 249 visit — my district: ___").
  - Have the WhatsApp greeting / quick reply ask for district + Google Maps pin before quoting.
- **Placements:** consider removing Audience Network and Messenger. Instagram/Facebook Reels and Stories fit the 9:16 videos. Removing placements is optional and has no doc-backed result for us.
- **Reporting with the app only:** Ads Manager counts conversations started. "Paid customer" can only be measured manually, inside WhatsApp (see §6). Full CAPI-for-messaging feedback would mean moving the number to the WhatsApp Business Platform through a provider. That is out of scope for a 14-day test.
- **Instant forms** (with a district dropdown and a "when do you need the visit" question) are a fallback. Use them if WhatsApp chats bring in too many unqualified enquiries. Form leads arrive in Meta Leads Center and need fast call-back.

---

## 2. Google (Search, assets, tracking, Business Profile, Local Services Ads)

### What the docs say

**Location options** ("About advanced location options": https://support.google.com/google-ads/answer/1722038?hl=en, accessed 2026-12-25)
- "Presence or interest" is the "default and recommended option." It also reaches people who have shown interest in your locations.
- "Presence" shows ads only to people "likely to be located, or regularly located" in the area.
- Exclusions default to Presence.

**Radius and target types** ("Target ads to geographic locations": https://support.google.com/google-ads/answer/1722043?hl=en, accessed 2026-12-25)
- "Radius targeting requires setting a radius of at least 1 km."
- Small radii may serve "intermittently or not at all."
- Targeting is Google's "best effort."
- Available target types "vary by country." The Saudi Arabia breakdown was **not shown** on the target-types page (https://support.google.com/google-ads/answer/1722075). Check the available Saudi targets (Riyadh city, districts) inside the account.

**Message assets** (https://support.google.com/google-ads/answer/14888522?hl=en, accessed 2026-12-25)
- Status: **beta**.
- Supported apps: WhatsApp, SMS, Messenger, Zalo.
- Works with Search and Performance Max.
- Requires conversion bidding, good policy history, an eligible vertical, and Advertiser verification.
- **The page has no country list. Availability in Saudi Arabia is unverified.**

**Call assets and call reporting**
- Google forwarding numbers are available in 30 listed countries, and **Saudi Arabia is not among them** (https://support.google.com/google-ads/answer/2382961?hl=en-GB, accessed 2026-12-25).
- Call reporting depends on forwarding numbers (https://support.google.com/google-ads/answer/9141717?hl=en).
- **Inference:** a call asset can show the number, but call-from-ad reporting and call-length conversions are unlikely to be available. Confirm under Account settings → Call reporting.

**Lead form assets** (https://support.google.com/google-ads/answer/9423234?hl=en, accessed 2026-12-25)
- Requirements: "A good history of policy compliance", an eligible vertical, and a privacy policy link.
- Serving requires a conversion-focused bid strategy optimised to a lead-form goal.
- Supported campaigns: Search and PMax.
- Leads are stored 60 days. CSV download covers the last 30 days; email, webhook and Zapier delivery are also offered.
- Some placements need more than $1,000 spend plus verification.
- **Inference:** a brand-new account may not be eligible.

**WhatsApp button clicks as conversions** ("Track clicks on your website as conversions": https://support.google.com/google-ads/answer/6331304?hl=en, accessed 2026-12-25)
- Create a conversion action with the **Click** option.
- Add the event snippet and call `gtag_report_conversion(url)` on the link, passing the full outbound URL (a wa.me link qualifies).
- The page does not describe GTM. In GTM the equivalent is a Google Ads Conversion tag on a click trigger. This is standard practice, not quoted from the docs.

**Offline import / enhanced conversions for leads**
- Sources: https://support.google.com/google-ads/answer/15713840?hl=en-AU and https://support.google.com/google-ads/answer/14274408?hl=en, accessed 2026-12-25.
- Enhanced conversions for leads "uses user-provided data, such as email addresses, to supplement imported offline conversion data."
- The standard setup expects the Google tag to capture hashed data **on a website form**.
- GCLID is "Required if you're not implementing a tag to collect user-provided data."
- From **15 June 2026**, uploads move to the Data Manager API and are blocked in the Google Ads API.
- Neither page addresses WhatsApp-only leads.

**Bidding for new accounts** (https://support.google.com/google-ads/answer/2472725?hl=en, accessed 2026-12-25)
- Maximise Clicks suits "new campaigns that lack sufficient conversion data."
- Maximise Conversions needs working conversion tracking, with the actions set as Primary.
- **The docs give no minimum budget figure, so none is stated here.**

**Google Business Profile (service-area business)**
- Service areas (https://support.google.com/business/answer/9157481?hl=en, accessed 2026-12-25):
  - "up to 20 service areas," defined by city or postal code.
  - The overall area should be within "about 2 hours of driving time."
  - "You can't set your service area as a radius."
  - "If you don't serve customers at your business address, remove your address."
- Guidelines (https://support.google.com/business/answer/3038177?hl=en):
  - Service-area businesses "should hide your business address."
  - No marketing taglines or service info in the business name.
  - Promotions must link to clear terms, and "All such promises… should be adhered to."
- Verification by video (https://support.google.com/business/answer/14271705?hl=en): service-area businesses show tools/equipment and "yourself performing a service or accessing business-only assets." The page did not list the other methods, which depend on the account.
- Posts (https://support.google.com/business/answer/7342169?hl=en):
  - Types: Update, **Offer** (title + dates required; optional coupon, URL, terms) and Event.
  - A phone number in the post text may get it rejected.
  - Posts are hidden while the profile is unverified.
- Reviews (https://support.google.com/contributionpolicy/answer/16597558?hl=en): reviews "influenced by a payment, discount, free goods or services, or any other benefit" are prohibited. **Do not offer a discount for a review.**

**Local Services Ads**
- The provider-terms country list (https://support.google.com/adspolicy/answer/6245891?hl=en) and the "Getting started" region selector (https://support.google.com/localservices/answer/6224841) cover only: US, CA, AT, BE, FR, DE, IE, IT, NL, ES, CH, UK.
- **Saudi Arabia is not listed.** Treat LSA as not available.

### Implication
- Google Search catches **existing intent** ("صيانة منازل الرياض", "سباك الرياض", etc.). This intent is more valuable than social interest, but volume and costs are unknown and untested.
- If budget allows a second channel:
  - Use **Search only** (no Display or PMax) and **Presence**.
  - Target Riyadh city or radius(es) of at least 1 km.
  - Start with **Maximise Clicks with a max CPC cap**. Switch to Maximise Conversions only after a click-to-WhatsApp conversion action records data.
  - Make the landing page an Arabic offer page with a wa.me button that includes UTMs.
  - Do not depend on message assets, lead forms or call reporting being available.
- **GBP is free and should be done regardless:** hide the address, list up to 20 Riyadh districts as service areas, publish an Offer post for 249 SAR with its terms, and ask real customers for reviews without any incentive.

---

## 3. Snapchat Ads

### What the docs say
- **Business Help Center articles** on objectives, Call/Text, radius and targetable countries are all at businesshelp.snapchat.com. Each returned only "Loading / CSS Error" to the fetcher. **I could not read any of them.**
- **Objectives** (forbusiness.snapchat.com marketing page: https://forbusiness.snapchat.com/advertising/objectives, accessed 2026-12-25): App Downloads, Shopify Store Sales, Online Sales, **Lead Generation**, Brand Awareness. Its FAQ also names Website Conversions and Drive Traffic.
- **Call / Text creatives** (Marketing API "Creatives": https://developers.snap.com/marketing-api/Ads-API/creatives, accessed 2026-12-25)
  - AD_TO_CALL (CTA CALL_NOW) and AD_TO_MESSAGE (CTA MESSAGE_NOW, optional "pre-populated message… max 160 characters").
  - Both are currently available only in the "United States, France, Qatar, **Saudi Arabia**, Egypt, Kuwait, and the United Arab Emirates."
  - The docs say "text message". **WhatsApp is not mentioned.**
  - Whether a web-view or deep link to wa.me is accepted is **unverified**.
- **Geo targeting** (Marketing API "Targeting": https://developers.snap.com/marketing-api/Ads-API/targeting.md, accessed 2026-12-25)
  - Available options: country, region, metro, postal code, and radius **circles**, with "minimum 96 meters and maximum 100000 meters", up to 500 circles.
  - Options vary by country and must be queried per country. **The Saudi-specific list could not be verified.**
- **Lead generation ads** (https://developers.snap.com/api/marketing-api/Ads-API/lead-generation-ads)
  - Name is required, plus email or phone.
  - Up to 8 custom questions (text, date, single- or multi-select).
  - Leads are delivered by webhook through the API. Download options in Ads Manager are not covered there.
- **Snap Pixel / Conversions API** (https://developers.snap.com/marketing-api/Conversions-API/Introduction): CAPI passes "web, app, and offline conversion events." Snap recommends running it alongside the Pixel, with deduplication.
- **Saudi reach:**
  - DataReportal Digital 2027 Saudi Arabia (5 Nov 2026) reports Snapchat **ad reach 26.6 million** (75.4% of population), sourced from Snap's ad tools.
  - The "26 million" Snap CEO quote (FII9, Riyadh, 2025) comes from press coverage (Zawya/Saudi Gazette), not a snap.com page. The metric is undefined → Observed only.
  - **No official snap.com statement with a date was found.**

### Implication
- Snapchat has the deepest reach in KSA, and **Swipe-to-Call is supported in Saudi Arabia**. A call goes to the same number, which suits a phone-capable team.
- It has **no native WhatsApp destination** that I could verify.
- Recommend Snap as a **second test** with:
  - Riyadh-only geo (circles or metro, whichever the account offers for Riyadh)
  - Call or Lead Gen form (district dropdown)
  - The 9:16 videos
- Do not run Snap in the first week alongside Meta on a tiny budget. Splitting a small budget across platforms makes both inconclusive. This is an assumption.

---

## 4. TikTok Ads

### What the docs say
- **Objectives** (https://ads.tiktok.com/help/article/choose-right-objective, accessed 2026-12-25): Reach, Traffic, Video views, Community interaction, App promotion, **Lead generation**, Sales.
- **Instant Messaging Ads to WhatsApp** (https://ads.tiktok.com/help/article/how-to-set-up-tiktok-instant-messaging-ads, accessed 2026-12-25)
  - Objective: Lead generation. WhatsApp is available for Clicks and Conversations.
  - Requirement: "a unique number for the WhatsApp Business API" that "can't be used in any other WhatsApp personal or business account", set up through a Messaging Partner, with API charges passed back to Meta.
  - A "Custom Instant Messaging URL" is allowed for Clicks only.
  - **No country list.** KSA availability is unverified.
- **Direct Messaging Ads** (TikTok inbox): the Leads goal is "currently available only in Southeast Asia" (https://ads.tiktok.com/help/article/how-to-set-up-tiktok-direct-messaging-ads).
- **Location** (https://ads.tiktok.com/help/article/location-targeting and https://ads.tiktok.com/help/article/location-faq, accessed 2026-12-25)
  - Possible levels: country, state/province, DMA, city, district, zip, and others. "Some targeting options are not available in all countries."
  - "Accuracy is not guaranteed."
  - TikTok **does not support location exclusions**.
  - Up to 3,000 locations per ad group.
  - The per-market table (https://ads.tiktok.com/resources/help/article/placements-available-locations) loads by dropdown, and **the Saudi row could not be read**. Riyadh city-level targeting is therefore **unverified**.
- **Pixel / Events API** (https://ads.tiktok.com/resources/help/article/events-api?lang=en): Events API is "server-to-server" and covers web, app and offline/CRM events. It complements the Pixel, with deduplication.
- **Instant forms:** Lead generation → Instant Form, with CRM sync (https://ads.tiktok.com/resources/help/article/set-up-lead-generation-with-instant-form?lang=en). Question types were not on that page.

### Implication
- **TikTok's WhatsApp messaging ads cannot use the existing WhatsApp Business app number**, because they need a separate API number.
- Two remaining options, both untested:
  1. Traffic or Lead generation with a **Custom IM URL / landing page → wa.me link**, optimised for clicks only.
  2. A TikTok Instant Form with a district question.
- Geo precision for Riyadh is unverified, and there are no exclusions. **Avoid TikTok paid initially.** Use the videos organically there.

---

## 5. Saudi digital usage (official / reputable data)

### What the sources say
**DataReportal "Digital 2027: Saudi Arabia"** (Kepios / Simon Kemp)
- Published **5 Nov 2026**; data refers to Oct/late 2026. https://datareportal.com/reports/digital-2027-saudi-arabia, accessed 2026-12-25. This is the newest edition. The "Digital 2026" edition (8 Nov 2025) is at https://datareportal.com/reports/digital-2026-saudi-arabia.
- Internet users: **35.0 M (99.0%**; adoption is capped at 99% in the source).
- Social media user identities: **44.8 M** (127% of population; not unique people).

Ad reach by platform (2027 edition, with the 2026 edition for comparison):

| Platform | Ad reach (Digital 2027) | % of total population | Digital 2026 edition (for reference) |
|---|---|---|---|
| YouTube | 27.6 M | 78.2% | 27.5 M |
| Snapchat | 26.6 M | 75.4% (92.0% of 18+) | 25.3 M |
| Instagram | 18.3 M | 51.7% (70.7% of 18+) | 18.2 M |
| Facebook | 17.6 M | 49.8% (69.0% of 18+) | 17.7 M |
| TikTok | 44.8 M (18+ only) | 175.4% of 18+ (flagged as implausible) | 38.6 M |
| LinkedIn | 15.0 M "members" | 42.5% | 12.0 M |
| X | 13.5 M | 38.1% | 15.0 M |
| Messenger | not reported in 2027 edition | — | 11.1 M |

Limits stated by the source:
- Ad reach ≠ active users.
- Figures above 100% (TikTok) are reported as the platforms published them.
- Meta changed its methodology, so figures are not comparable across editions.
- YouTube reach is updated only every 3–6 months.
- Gender splits are binary.
- **None of this is Riyadh-specific.**

**CST (Communications, Space & Technology Commission), Saudi Internet Report 2025**
- Press release dated 19/7/2026: https://www.cst.gov.sa/en/media-center/news/N2026071901, accessed 2026-12-25.
  - "61.3% of users spend seven hours or more online each day."
  - 45.2% AI-tool adoption among internet users.
  - 53 GB average monthly mobile data per person.
  - 216 Mbps median mobile download speed.
- The report landing page (https://www.cst.gov.sa/en/knowledge-center/reports/saudi-internet-25) shows no figures. **Platform-share numbers from the full report were not retrieved.**
- The GASTAT ICT Access and Usage 2026 PDF returned "Request Rejected" and could not be read.

### Implication
- Snapchat, Instagram/Facebook, YouTube and TikTok all reach a large share of Saudi adults, so reach is not the constraint. **Geo precision and the WhatsApp/phone path are.**
- These national ad-reach figures must not be used to estimate Riyadh audience size or costs.

---

## 6. WhatsApp Business app: lead-handling features

### What the docs say
- **Click to chat** (WhatsApp FAQ "How to use click to chat": https://whatsapp.com/faq/en/general/26000030, accessed 2026-12-25)
  - Basic link: `https://wa.me/<number>`. Prefilled text: `https://wa.me/<number>?text=<urlencodedtext>`.
  - The number must be "a full phone number in international format. Omit any zeroes, brackets, or dashes" (for KSA: 9665XXXXXXXX).
  - No length limit is stated.
- **Greeting / away / quick replies** ("Automation 101": https://whatsappbusiness.com/resources/resource-library/automation-101-whatsapp-business-app/, last modified 2026-12-10)
  - Greeting is sent on first contact or "after 14 days of inactivity."
  - Away message options: "Always send", "Custom schedule", "Outside of business hours."
  - Quick replies use a "/" shortcut (e.g. /hours).
  - No limits are stated.
- **Labels, lists, catalog, ads** ("WhatsApp plus built-in business tools": https://whatsappbusiness.com/resources/resource-library/small-business-use-whatsapp-business-app/, last modified 2026-11-03)
  - "use labels and lists to organize your chats."
  - Catalog lets customers browse services.
  - The app supports ads that click to WhatsApp.
  - The Lists article (https://whatsappbusiness.com/resources/resource-library/staying-organized-smb-using-lists-quick-replies/, 2026-04-30) gives no limit numbers.
- The help pages for the WhatsApp Business app on faq.whatsapp.com **did not respond** (robots unreachable), so exact limits (e.g. number of labels) are not verified.

### Implication (practical set-up)
- **Source codes via prefilled text:** give every channel its own wa.me link with a short code at the start of the message, for example:
  - `https://wa.me/9665XXXXXXXX?text=` + URL-encoded `"أرغب بحجز زيارة 249 [W1]"` ("I'd like to book the 249 visit [W1]")
  - Example codes: W1 = website button, G1 = Google Ads, S1 = Snap, I1 = Instagram bio, M1 = Meta CTWA (set in the ad's prefilled message).
  - Limits (assumption, inherent to the method): the customer can delete or edit the code; app-to-app forwarding loses it; nothing reaches analytics automatically. Counting is manual. Codes still give a usable split for a 14-day test.
- **Labels / lists funnel:** e.g. `جديد-249` (new-249), `داخل الرياض` (inside Riyadh), `خارج الرياض` (outside Riyadh), `تم الحجز` (booked), `تمت الزيارة-مدفوع` (visit done – paid), `غير مؤهل` (not qualified). At day's end, copy the counts per source code into a sheet. This is the only way to get "paying customers per channel" without the API.
- **Greeting message:** confirm "Riyadh only", ask for district + location pin + issue photo, and state the 249 SAR scope.
- **Quick replies:** the offer terms, the visit scope, the "outside coverage" reply, and booking slots.
- **Away message:** for outside working hours.
- **Catalog:** one item, "زيارة صيانة 249 ريال" (249 SAR maintenance visit), with the terms.
- With the app only, Meta receives **no** downstream conversion signal (see §1). Optimisation stays at the conversation or lead level.

---

## 7. UTMs, GA4 WhatsApp-click events and Meta Pixel on WordPress

### What the docs say
- **UTMs** (GA4 "URL builders": https://support.google.com/analytics/answer/10917952?hl=en, accessed 2026-12-25)
  - "always use utm_source, utm_medium, and utm_campaign."
  - utm_id and utm_source_platform are recommended. utm_content is "to differentiate creatives."
  - Values are case-sensitive. "Use lowercase as a standard practice."
  - Use one utm_source per platform.
  - Missing parameters show as "(not set)".
- **GA4 outbound clicks** (Enhanced measurement: https://support.google.com/analytics/answer/9216061?hl=en)
  - Event name `click`. It fires when a link "leads away from the current domain."
  - Parameters: link_url, link_domain, link_classes, link_id, outbound.
  - The docs do not say whether wa.me or whatsapp:// links fire. **Test in DebugView.**
  - The outbound-click tutorial (https://support.google.com/analytics/answer/13566436?hl=en) explains reporting via Explore on Link URL / Link domain.
- **Meta Pixel events** (https://developers.facebook.com/documentation/meta-pixel/reference)
  - `Contact` = "When a person initiates contact with your business via telephone, SMS, email, chat, etc."
  - `Lead` = "When a sign up is completed."
- **WordPress plugin** "Meta pixel for WordPress", by Facebook (https://wordpress.org/plugins/official-facebook-pixel/, accessed 2026-12-25)
  - Version 5.2.2, dated 2026-07-23; 400,000+ installs.
  - "includes support for the Conversions API."
  - Explicit WooCommerce event support is not stated on the page.
- The Meta Business Help page "Set up and install the Meta pixel" (https://www.facebook.com/business/help/952192354843755) returned no body text.

### Implication (minimal, practical)
1. **UTM convention.** Lowercase throughout. Use the same campaign name everywhere: `utm_campaign=riyadh249_2027w01` (or your own; keep it identical across platforms).
   - `utm_source`: `facebook` | `instagram` | `google` | `snapchat` | `tiktok` | `gbp`
   - `utm_medium`: `paid_social` | `cpc` | `organic`
   - `utm_content`: `v43s` | `v55s` | `static1`
   - **Only applies where the ad sends people to the website.** CTWA ads skip the site, so use the prefilled code instead.
2. **GA4.**
   - Keep Enhanced measurement on (it gives `click` events with link_domain = wa.me / api.whatsapp.com).
   - Also send a **custom event `whatsapp_click`** from GTM on clicks to links containing `wa.me` or `api.whatsapp.com`. Add parameters: `link_url`, `page_location`, `button_position`. This name is our own convention, not a Google requirement.
   - Mark `whatsapp_click` as a **key event**.
   - Import it into Google Ads as the conversion for Search, or use the gtag click method from §2.
3. **Meta Pixel.** Install via the official plugin, or GTM if already in use. Fire `Contact` on WhatsApp-button click, and `Lead` only for a real form submission. If the site gets paid traffic, CAPI through the plugin improves match rates.
4. **Weekly truth table.** Columns: spend (from each platform), chats by source code (WhatsApp labels), inside-Riyadh %, bookings, paid visits. Platform-reported "conversions" are clicks or chats, not customers.

---

## Platform policy notes relevant to home-services ads in KSA
- **Google Business Profile:** no incentivised reviews (see §2). Offers must have clear terms, and promises must be honoured.
- **Scarcity claim** ("first 30 homes / 14 days"): it must be true and enforced, and the price must include VAT as stated. This follows general consumer-protection and ad-honesty principles. **No Saudi-specific home-services ad policy from Meta, Google, Snap or TikTok was found** in the official pages read.
- **Meta special ad categories:** I did not verify whether Meta classifies home maintenance under "Housing". **Assumption:** it does not, since the Housing category covers listings, rentals, mortgages and home insurance. Do not select a special ad category unless Ads Manager requires one.
- **Google message and lead form assets** both exclude sensitive verticals and require good policy history. Home services was not listed as excluded.

---

## Evidence register

| ID | Claim | Type | Source URL | Publisher | Date (page / accessed) | Limitation |
|---|---|---|---|---|---|---|
| E01 | CTWA supports Engagement, Leads, Sales, Traffic objectives; Leads → CONVERSATIONS goal via API | Verified | https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/messaging-ads/click-to-whatsapp | Meta for Developers | n.d. / 2026-12-25 | API view; Ads Manager UI may differ |
| E02 | Lead optimisation for WhatsApp chats: Leads objective + Messaging destinations → WhatsApp | Verified | https://whatsappbusiness.com/resources/resource-library/down-funnel-optimizations-whatsapp/ | WhatsApp (Meta) | mod. 2026-11-16 / 2026-12-25 | Eligibility criteria not listed; CPL claims are Meta's own |
| E03 | Lead goal via Engagement objective; unavailable in EU/UK/JP/KR | Verified | https://whatsappbusiness.com/resources/resource-library/lead-generation-strategies-smb-whatsapp/ | WhatsApp (Meta) | mod. 2026-08-05 / 2026-12-25 | Conflicts with E02 on objective |
| E04 | WhatsApp Business app supports running CTWA ads | Verified | https://whatsappbusiness.com/resources/resource-library/small-business-use-whatsapp-business-app/ | WhatsApp (Meta) | mod. 2026-11-03 / 2026-12-25 | Marketing overview, not a technical spec |
| E05 | Meta location type: only ['home','recent'] (living in or recently in) | Verified | https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/basic-targeting | Meta for Developers | n.d. / 2026-12-25 | Business Help page not readable |
| E06 | Separate "living in" option removed ~Apr 2023 | Observed | https://www.jonloomer.com/big-change-to-meta-ads-location-targeting/ | Jon Loomer (3rd party) | upd. 2025-03-01 / 2026-12-25 | Not an official Meta source |
| E07 | Meta radius: custom location 1–80 km; city 17–80 km | Verified | (same as E05) | Meta for Developers | n.d. / 2026-12-25 | — |
| E08 | Advantage+ audience never expands location; min age is hard constraint | Verified | https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience | Meta for Developers | n.d. / 2026-12-25 | — |
| E09 | CTWA prefilled message, up to 3 ice breakers; Flows need same WABA | Verified | (same as E01) | Meta for Developers | n.d. / 2026-12-25 | Flows likely unavailable on app-only number (assumption) |
| E10 | CAPI for Business Messaging requires WhatsApp Business Platform (Cloud/On-Prem API) and ctwa_clid from webhook | Verified | https://developers.facebook.com/documentation/ads-commerce/conversions-api/business-messaging | Meta for Developers | n.d. / 2026-12-25 | App not mentioned at all |
| E11 | Meta lead-form question guidance (qualifying first, ≤6 questions) | Verified | https://www.facebook.com/business/ads/ad-objectives/lead-generation/lead-ads-with-messaging | Meta | n.d. / 2026-12-25 | Instant-form help pages not readable |
| E12 | Ads Manager reports "messaging conversations started" for CTWA | Assumption | — | — | — | Not confirmed in a page read this session |
| E13 | Google: Presence or interest is default; Presence = people in/regularly in | Verified | https://support.google.com/google-ads/answer/1722038?hl=en | Google Ads Help | cache 2026-12-21 / 2026-12-25 | — |
| E14 | Google radius minimum 1 km; target types vary by country | Verified | https://support.google.com/google-ads/answer/1722043?hl=en | Google Ads Help | cache 2026-12-21 / 2026-12-25 | KSA target types not shown |
| E15 | Message assets (WhatsApp) in beta; no country list | Verified | https://support.google.com/google-ads/answer/14888522?hl=en | Google Ads Help | cache 2026-12-20 / 2026-12-25 | KSA availability unverified |
| E16 | Google forwarding numbers not available in Saudi Arabia | Verified | https://support.google.com/google-ads/answer/2382961?hl=en-GB | Google Ads Help | cache 2026-12-01 / 2026-12-25 | Effect on call reporting inferred |
| E17 | Lead form assets need good policy history + conversion bidding; leads kept 60 days | Verified | https://support.google.com/google-ads/answer/9423234?hl=en | Google Ads Help | cache 2026-12-24 / 2026-12-25 | No country list |
| E18 | Click conversions via gtag_report_conversion on outbound links | Verified | https://support.google.com/google-ads/answer/6331304?hl=en | Google Ads Help | cache 2026-12-13 / 2026-12-25 | GTM steps not on page |
| E19 | Enhanced conversions for leads expects website-form capture; uploads move to Data Manager API from 15 Jun 2026 | Verified | https://support.google.com/google-ads/answer/15713840?hl=en-AU ; https://support.google.com/google-ads/answer/14274408?hl=en | Google Ads Help | cache 2026-12 / 2026-12-25 | WhatsApp-only leads not addressed |
| E20 | Max Clicks suits new campaigns without conversion data | Verified | https://support.google.com/google-ads/answer/2472725?hl=en | Google Ads Help | cache 2026-12-13 / 2026-12-25 | No budget minimum given |
| E21 | GBP: ≤20 service areas, ~2 h drive, no radius, hide address if not serving at premises | Verified | https://support.google.com/business/answer/9157481?hl=en ; https://support.google.com/business/answer/3038177?hl=en | Google Business Profile Help | cache 2026-12-24 / 2026-12-25 | — |
| E22 | GBP video verification content for service-area businesses | Verified | https://support.google.com/business/answer/14271705?hl=en | Google Business Profile Help | cache 2026-12-23 / 2026-12-25 | Other methods account-dependent |
| E23 | GBP Offer posts (title+dates; coupon/terms optional); phone number in text may be rejected | Verified | https://support.google.com/business/answer/7342169?hl=en | Google Business Profile Help | cache 2026-12-20 / 2026-12-25 | — |
| E24 | Incentivised reviews prohibited on Google Maps | Verified | https://support.google.com/contributionpolicy/answer/16597558?hl=en | Google Maps UGC Policy | cache 2026-12-06 / 2026-12-25 | — |
| E25 | Local Services Ads not listed for Saudi Arabia | Verified | https://support.google.com/adspolicy/answer/6245891?hl=en ; https://support.google.com/localservices/answer/6224841 | Google | cache 2026-12 / 2026-12-25 | Absence from list, not explicit exclusion |
| E26 | Snap AD_TO_CALL / AD_TO_MESSAGE available in Saudi Arabia; prefilled text ≤160 chars; WhatsApp not mentioned | Verified | https://developers.snap.com/marketing-api/Ads-API/creatives | Snap Inc. (developer docs) | n.d. / 2026-12-25 | Business Help pages unreadable |
| E27 | Snap geo: country/region/metro/postal; circles 96 m–100 km, ≤500 | Verified | https://developers.snap.com/marketing-api/Ads-API/targeting.md | Snap Inc. | cache 2026-12-24 / 2026-12-25 | KSA-specific options unverified |
| E28 | Snap lead forms: ≤8 custom questions; webhook delivery | Verified | https://developers.snap.com/api/marketing-api/Ads-API/lead-generation-ads | Snap Inc. | n.d. / 2026-12-25 | Ads Manager download not covered |
| E29 | Snap CAPI covers web, app, offline; pair with Pixel | Verified | https://developers.snap.com/marketing-api/Conversions-API/Introduction | Snap Inc. | n.d. / 2026-12-25 | — |
| E30 | Snap "26 million" Saudi users (CEO, FII9) | Observed | https://www.zawya.com/en/business/technology-and-telecom/snapchat-reaches-26mln-users-in-saudi-arabia-says-ceo-evan-spiegel-at-fii9-p5jhxx7v | Zawya (press) | 2025 (FII9) / 2026-12-25 | Not snap.com; metric undefined |
| E31 | TikTok WhatsApp IM ads need a dedicated WhatsApp Business API number | Verified | https://ads.tiktok.com/help/article/how-to-set-up-tiktok-instant-messaging-ads | TikTok | cache 2026-12-12 / 2026-12-25 | KSA availability not listed |
| E32 | TikTok DM-ads Leads goal SE Asia only | Verified | https://ads.tiktok.com/help/article/how-to-set-up-tiktok-direct-messaging-ads | TikTok | cache 2026-12-03 / 2026-12-25 | — |
| E33 | TikTok location: no exclusions; accuracy not guaranteed; options vary by country | Verified | https://ads.tiktok.com/help/article/location-targeting ; https://ads.tiktok.com/help/article/location-faq | TikTok | cache 2026-12-17 / 2026-12-25 | Riyadh city targeting unverified |
| E34 | TikTok Events API: server-to-server, web/app/offline/CRM | Verified | https://ads.tiktok.com/resources/help/article/events-api?lang=en | TikTok | cache 2026-12-09 / 2026-12-25 | Messaging events not mentioned |
| E35 | KSA ad reach late 2026: YouTube 27.6M, Snapchat 26.6M, Instagram 18.3M, Facebook 17.6M, TikTok 44.8M (18+) | Verified (as published) | https://datareportal.com/reports/digital-2027-saudi-arabia | DataReportal / Kepios | 2026-11-05 / 2026-12-25 | Ad reach ≠ users; not Riyadh; TikTok >100% |
| E36 | Previous edition figures (Oct 2025) | Verified (as published) | https://datareportal.com/reports/digital-2026-saudi-arabia | DataReportal / Kepios | 2025-11-08 / 2026-12-25 | Not comparable across editions |
| E37 | CST: 61.3% of users online ≥7 h/day; 45.2% AI tool adoption | Verified | https://www.cst.gov.sa/en/media-center/news/N2026071901 | CST (gov) | 2026-07-19 / 2026-12-25 | Platform shares not in press release |
| E38 | wa.me link format and URL-encoded prefilled text | Verified | https://whatsapp.com/faq/en/general/26000030 | WhatsApp | n.d. / 2026-12-25 | No length limit stated |
| E39 | Greeting (first contact / 14 days), away schedules, "/" quick replies | Verified | https://whatsappbusiness.com/resources/resource-library/automation-101-whatsapp-business-app/ | WhatsApp (Meta) | mod. 2026-12-10 / 2026-12-25 | Limits not stated |
| E40 | Prefilled source codes give usable but manual, editable attribution | Assumption | — | — | — | Customers can delete code; manual counting |
| E41 | GA4 outbound `click` event with link_url/link_domain | Verified | https://support.google.com/analytics/answer/9216061?hl=en | Google Analytics Help | cache 2026-12-20 / 2026-12-25 | wa.me firing to be tested |
| E42 | UTM rules: source/medium/campaign always; lowercase; case-sensitive | Verified | https://support.google.com/analytics/answer/10917952?hl=en | Google Analytics Help | cache 2026-12-21 / 2026-12-25 | — |
| E43 | Meta Pixel `Contact` covers chat contact; `Lead` = sign-up completed | Verified | https://developers.facebook.com/documentation/meta-pixel/reference | Meta for Developers | n.d. / 2026-12-25 | — |
| E44 | Official "Meta pixel for WordPress" plugin v5.2.2 (2026-07-23), supports CAPI | Verified | https://wordpress.org/plugins/official-facebook-pixel/ | WordPress.org (publisher: Facebook) | 2026-07-23 / 2026-12-25 | WooCommerce events not explicit |
| E45 | Home maintenance not a Meta special ad category (Housing) | Assumption | — | — | — | Not verified in Meta docs |
| E46 | Pages that could not be read: Meta Business Help (location, pixel, instant forms, conditional answers), Snap Business Help (all), faq.whatsapp.com, GASTAT ICT 2026 PDF, TikTok per-market location table | Gap | various | — | 2026-12-25 | Read in-app before relying on details |
