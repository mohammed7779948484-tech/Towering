# Independent review (Workstream H): pre-mortem of the Riyadh 249 SAR campaign plan

Reviewer: independent, not involved in drafting. Date: 25 Dec 2026.
Scope: everything in `01-executive` to `07-execution`, `02-research` and `research/`, both xlsx files (read only, values and formulas), and the approved `offer.md` and `README.md` on branch `campaign/riyadh-249-brief`.
Premise: the full 1,500 SAR was spent and **zero paying customers** came from it. Why?
Labels: **[F]** = shown in the files. **[R]** = reviewer judgement or market knowledge, not verified. Numbers marked [R] are mine and are not facts.

---

## 1. Verdict

**Yes, with changes. Do not launch as written.**

The plan is honest, careful and much better than the TikTok campaigns. But four things are wrong or missing:

- **The money model only works on unproven numbers.** Under the plan's own default inputs, the model's budget sheet says "stop" for the recommended budget.
- **The biggest past loss is unexplained.** Meta took about 1,360 SAR of the earlier losses, and nobody has looked at why. The plan still puts 100% of spend on Meta.
- **The first cluster may not match the offer.** The offer excludes concealed and central AC. That may be common in the new north-Riyadh villas the plan targets first.
- **The tracking sheet can make paid ads look better than they are.** It mixes paid and free leads in the numbers the stop rules read.

The stop rules (S1 to S8) should make a full 1,500 SAR spend with zero customers impossible. So in this pre-mortem, the money was lost because the rules failed. Either they were not applied, or they were fed blended numbers, or "completed" visits were never paid for. Most fixes below target those failure points.

---

## 2. Top 10 failure causes (ranked by likelihood × impact)

| # | Failure cause | Evidence | Preventive change |
|---|---|---|---|
| 1 | **Cheap chats with little intent, then a heavy photo step.** Meta finds people who tap the prefilled message. Most stop when asked for the district and **photos of 3 faults**. Result: few qualified leads and almost no bookings. | The model needs 70% in cluster × **60% send photos and qualify** × 35% book × 88% complete. Its own label for these is "افتراض عمل" (`المدخلات` F24 to F27) [F]. The only real data point: TikTok, 17 leads and 0 customers (`tiktok-history-audit.md` §1) [F]. Sales calls 4 questions with photos "بلا احتكاك" (`whatsapp-sales-and-operations.md` §3), but the first reply asks "وش الـ٣ أشياء" (offer.md): three faults with photos before any slot. [F] | Book first, then ask for photos: hold a slot as soon as district and AC count are known, and require photos by the evening before. Accept a voice note or a short description where the offer list allows. Make the first reply say "**لين** ٣", so people with only 1 or 2 faults or only ACs still qualify. Track "sent photos" as its own step. |
| 2 | **Meta's ~1,360 SAR loss is unexplained, and the plan bets 100% on Meta.** | The research summary (line 16) says Meta's history is "غير موثّق". Meta read access is only "(اختياري)" (`decision-brief.md` line 53). [F] | Make a Meta history audit (read access or an export) a **launch blocker**. If the earlier Meta campaigns were already click-to-WhatsApp with a price, the "new setup" is not new, and the diagnosis must change. |
| 3 | **The first cluster may not fit the offer.** New, high-income north-Riyadh villas (النرجس، الياسمين، الملقا، حطين، العارض، القيروان) may often use concealed ducted or central AC, which the offer excludes. These households may also use apps (Yammak) or their own technician, and may read 249 as "cheap". | Cluster H1 is a "فرضية" (`A-market…` §4.3). Its own risk note says: "price-led 249 framing could feel cheap". The offer excludes "المكيفات المركزية والمخفية". No data on AC type by district. [F]; AC-type point [R] | Before choosing the cluster, use the 5 trial visits and Towering's past jobs: which districts have **wall split** units? Compare north with east (H2) and with floors and apartments inside villas (tenants). Add "سبليت جداري" to the image and the welcome message. Let the result pick the cluster, not rent levels. |
| 4 | **The plan repeats TikTok cause #4: Meta optimises for the cheapest early event and gets no signal back about bookings.** | Objective: "زيادة المحادثات", unless a Leads goal shows (`media-plan.md` §4). With the WhatsApp app only, nothing goes back to Meta (`measurement…` line 3) [F]. That contradicts "الإعداد الجديد يمنع كل الأسباب الموثّقة… بالتصميم" (research summary line 16; decision brief line 11). [F] | Remove the "prevents all causes" claim. Use the Leads goal if Ads Manager offers it. Judge only on qualified leads and bookings per ad code, as the plan says. Accept that optimisation quality is capped. Do not raise spend on chat counts. |
| 5 | **The main paid ad is a 55-second CGI video that nobody on the plan side has watched in its final version.** The price comes at about 0:22. | `creative-and-content.md` header ("لم نشاهد الملفين النهائيين") and §1 [F]. TikTok average watch time was 1 to 2.5 s on ~47 s videos (`tiktok-history-audit.md` §3) [F]. The 15 s cut (DJ2) is only "مفيدة خلال الحملة". [F] | Make the 15 s DJ2 cut and ST1 a **pre-launch requirement**: district or "Riyadh only" and the price in the first 2 s. Launch with ST1 + DJ2, and test DJ1 at a lower share. B11 (owner reviews the final files) stays a blocker. |
| 6 | **Trust gap.** A new name, no reviews, a thin Instagram page, and a website that contradicts the ad ("فحص وقائي مجاني", "+١٥ ألف فيلا", "طوارئ ٢٤ ساعة") and shows no CR or VAT number. Competitors show ratings and registration numbers. | `A-market…` C15 and §2.3; `creative-and-content.md` §8 [F]. In `launch-playbook.md` line 35, removing the site claims is "مطلوب… لا يوقفه". [F] | Make **removing or confirming the website claims a blocker**. It is a trust issue and a misleading-ad issue (an ad is binding: E-Commerce Law Art. 10(1), `H-…` §3). Put the CR and VAT number on the website, the WhatsApp profile and the offer page. Get the Google profile verified with real trial-visit photos before launch. |
| 7 | **Sales cannot keep up: one named coordinator must reply within 5 minutes, 13 hours a day, for 14 days, and the owner may also run the ads.** | B6 (`launch-playbook.md` line 26); team table §5 ("المسؤول عن الإعلان (قد يكون المالك)") [F]. That is about 182 staffed hours, and the model only costs 5 minutes per chat (F28) [F]. | Name **two** people on a shift roster, with cover for Friday prayer and evenings. Pause ads in hours with no cover. Write a template for "متى أدفع؟" (see cause 10). |
| 8 | **The stop rules fail in practice.** Thresholds conflict, the dashboard blends paid and free leads, and logging is manual at 10:30 pm. | Three different out-of-area thresholds (§4, E1). Dashboard B28, B29 and B31 divide **paid** spend by **all** chats and visits, including REF, ORG, GBP and "unknown" (tracker `اللوحة` B6/B8/B13) [F]. So one referral visit can satisfy S4 ("٧٥٠ بلا زيارة مكتملة"). | Keep one threshold table, used by every document. Point all S-rules and gates at the **paid-code rows only** (DJ*, ST*, OTD*). Add a "paid?" column. Set Meta to stop automatically (campaign lifetime budgets plus the account limit), so a missed evening review cannot overspend. |
| 9 | **The bundle is hard to value.** For people who only want ACs washed, 249 is about the local price (200 to 280 for 4 units). The scope has many conditions (list-only repairs, 45-minute cap, split only, no electrical work). | `A-market…` §1.3 ("roughly at parity with local AC-firm pricing for the AC wash alone") [F]. | Lead with the guarantee and "everything in one visit". Say clearly whether the **outdoor units** are washed (the offer only says "غسيل حتى 4 مكيفات سبليت"). Keep T07 and T11, and rewrite T11 (see E8). |
| 10 | **Visits are booked or done but not paid.** No-shows, cancellations, the guarantee making a visit free, or a dispute about when to pay. | The tracker treats "مكتملة" as invoiced; there is **no paid column** [F]. README: "لا تذكر موعدًا بديلًا للدفع" [F]. So the coordinator has **no approved answer** to "متى الدفع؟", while competitors advertise paying after the work (Al-Tanfeez, `A-market…` C6) [F]. Parts "بفاتورة المحل" may mean a trip to a shop in the middle of the visit. | The owner approves one line on **how** to pay (for example mada or bank transfer at the visit) that does not promise paying after the work, and does not breach the README. Add a "paid (date and method)" column and count only paid visits as completed. Carry a small parts stock in the van (sales §7 already suggests this; make it a blocker). |

Lower-ranked risks: a compliance stop by MoC or the municipality during the campaign; WhatsApp number or Meta account problems on day 1 (covered by B13); a March auction crowded with AC-wash advertisers (see §5).

---

## 3. The 5 most dangerous assumptions

1. **The lead funnel (one completed visit per ~7.7 chats) and a chat cost of ≤9 SAR.** There is no Meta data behind either. The decision brief's "١٢ إلى ٢٠ زيارة من الإعلان" (line 41) needs ≤9.7 SAR per chat for the top end. At the model's own test value of 15 SAR, the 1,500 SAR budget gives **12.9 visits at 116 SAR each**. The model's budget sheet then shows **"فوق التعادل: أوقف"** (`الميزانيات` C17 and C23) [F].
2. **A technician costs 14 SAR per hour, fully loaded** (`المدخلات` F12). That gives a direct cost of 131 SAR and a contribution of ~60 SAR per visit. My check [R]: an expat technician's salary, housing, transport, insurance and government levy, at realistic paid utilisation, probably costs **20 to 30 SAR per hour or more**. Using the model's own formulas: at 20 SAR/h, the visit alone only breaks even with **0 SAR** left for ads. At 25 SAR/h, each visit loses ~20 SAR before any ad spend. The model does not say whether 14 SAR/h is a marginal or a fully loaded cost.
3. **12% of completed visits buy the annual package, worth 591.5 SAR each.** Paid ads are only justified by this (decision brief line 8). But after the 249 visit, the package costs **1,150 SAR for 3 visits (≈383 per visit), without small repairs**. That is above the 249 visit just bought, and above Fix Keeping (~350 per visit, up to 8 ACs, freon). The 7-day follow-up also means the take-up rate is unknown when the spend is raised on days 10 to 11. [F + R]
4. **The north-Riyadh villa cluster has wall split units and responds to a price-led offer.** See cause 3. [R]
5. **The team can deliver the scope in ~3 hours, 2 homes a day, with replies within 5 minutes.**
   - Feasibility check [R]: two technicians working in parallel can wash 4 indoor split units in roughly 60 to 90 minutes.
   - Three small repairs in 45 minutes works only for simple jobs (shattaf hose, hinge, flush parts). Replacing a mixer with seized fittings can take most of the 45 minutes on its own.
   - A trip for parts, or waiting for a WhatsApp "موافق", adds 30 to 60 minutes. So 2.5 to 3.5 hours is a fair median **only if** parts are in the van, approvals are quick and the ACs are easy to reach. The bad cases run 4 to 5 hours.
   - **2 homes a day per team is realistic; 4 is not** (sales §7 agrees). The offer's "ثم حتى 4 بيوت في اليوم" is not.

---

## 4. Errors and inconsistencies

| ID | File and location | Issue |
|---|---|---|
| E1 | `decision-brief.md` #10 (line 26: "خارج النطاق ٣٠٪"); #22 (line 38: ">٦٠٪ خارج"); `media-plan.md` S2 ("<٤٠٪ داخل العنقود"); `launch-playbook.md` line 99 (">٣٠٪ بعد ١٥٠"); gate line 66 and scale rule ("≥٦٠٪ داخل") | **Three thresholds, and "out of Riyadh" mixed with "out of cluster".** The tracker has separate "خارج الرياض" and "داخل العنقود" values. Use one definition and one number per rule. |
| E2 | Tracker `اللوحة` B28, B29, B30, B31 and B21 to B25 (used by `measurement…` §5 and the S-rules) | Paid spend is divided by **all** sources, so paid cost looks better than it is, and S4 can be passed by a referral or organic visit. The per-code table (D6:L14) is right; the headline cells are not. |
| E3 | `launch-playbook.md` B4 ("٥ صفوف في السجل") vs offer ("زيارات التجربة الخمس… لا تُحسب من الثلاثين") and tracker B33 (`=30-B12`) | Trial visits logged in the same tracker would count as bookings and completed visits. That lowers "remaining homes" and inflates the gates. Add a "trial" source code that is excluded from all counts. |
| E4 | Tracker `سجل_العملاء` | No "paid" field. "Completed = invoice issued" (`measurement…` §1). The goal is *paying* customers. |
| E5 | `Towering-249-unit-economics.xlsx` `الميزانيات` C20, C21 and C23 vs `decision-brief.md` line 41 and `media-plan.md` §1 | At the model's own default (15 SAR per chat), the recommended budget loses −938 SAR before subscriptions (−20 SAR with expected subscriptions), and the sheet says "stop". The narrative still presents 12 to 20 visits as realistic. |
| E6 | Model `الحدود` B7 (69) vs B5 (43) | The **target** cost per visit (69) is above the **visit-alone break-even** (43). Hitting the "success" metric loses ~26 SAR per visit unless packages sell. Fine as a strategy, but then success metric #1 is not a profitability test. Day-28 success should be "contribution after ads, including **actual** packages sold, ≥ 0". |
| E7 | Model, overall | Missing costs: staffed coordinator hours (fixed), design of the 3 images, any MoC licence fee (~300 SAR per `H-…` §1), idle technician time when only 2 homes a day are booked, parts trips. Also unverified: whether Meta adds 15% VAT on top of the 1,500 SAR budget. Check the invoice and say whether 1,500 is before or after VAT. |
| E8 | `whatsapp-sales-and-operations.md` T11 | "تقدر تحجز على الأشياء اللي تحتاجها بس، والسعر نفسه" is confusing ("same price for less") and gives away the value argument. Rewrite it. |
| E9 | `whatsapp-sales-and-operations.md` T16 | "باقي أماكن قليلة في العرض" is a scarcity claim that may be **false** (for example with 25 of 30 left). It breaks the no-fabrication rule. Send it only when the real remaining number from the tracker is low, and quote that number. |
| E10 | `whatsapp-sales-and-operations.md` T10 | It adds "أوضح لك الطريقة عند تأكيد الحجز" to the owner's exact wording "متاح التقسيط". This is a small promise beyond the approved words. Either the owner approves it or it goes. |
| E11 | Capacity rules: offer ("بيتان… حتى تُقاس 5 زيارات، ثم حتى 4"); sales §5 ("بيتين… ثم ٣"); model `الميزانيات` B28 ("٣-٤ بيوت يوميًا"); decision brief risks table ("بيتان يوميًا لكل فريق") | Four different capacity rules. The 5 trial visits happen **before** launch, so the offer's "until 5 are measured" is already met on day 1. The owner must restate the capacity rule. Number of teams: unknown (owner decision 5). |
| E12 | `decision-brief.md` line 11 and research summary line 16 | Over-claim: "تمنعها كلها بالتصميم". Two causes are only reduced, not prevented: optimising for a top-of-funnel event (cause #4) and "recently in" visitors. |
| E13 | `decision-brief.md` line 77 | Links to `../00-INDEX.md`, which does not exist. |
| E14 | `measurement-and-tracking.md` §2 and tracker | Code OTD2 is listed but no OTD2 creative is defined. UTM naming differs between the measurement doc (`ts_249_ruh_2027-03`) and the platforms research (`riyadh249_2027w01`). Minor. |
| E15 | `creative-and-content.md` DJ1, ST1, ST2 and OTD1 first line "للرياض فقط" vs the pins covering one north cluster only | Riyadh residents outside the cluster are invited and then turned away by T04. This wastes paid chats and looks like a broken promise, since the ad is binding. Make the first line the cluster, for example "لأحياء شمال الرياض: …", or use ST3's district list. |
| E16 | `media-plan.md` §4 ice breaker "أنا في حي…" | Ice breakers are fixed texts the user taps, so the user cannot fill in the "…". Use "أبي أعرف إذا حيّي داخل الخدمة". |
| E17 | Compliance gap: `H-…` §3 recommends AI-content and "advertisement" labelling. `creative-and-content.md` and the playbook do not mention it. | Add a decision by the owner (label "مشاهد توضيحية" or not), because both films are CGI or AI-voiced. |
| E18 | `offer.md` heading still reads «بيت بدون تعليمات» | The plan correctly does not revive it (creative §3-د). Make sure no team member copies the heading from offer.md into captions, the catalog or the Google profile. |
| E19 | `whatsapp-sales-and-operations.md` T20 and §6 vs `offer.md` | The plan holds back the owner-approved "600 الآن و550" option until a legal check. That is sensible, but it changes an approved term. Get explicit owner sign-off rather than deciding it inside the plan. |

Hard-rule check:
- No payment-after-service promise found ✓
- "متاح التقسيط" is conditional and has no invented terms ✓, except T10's extra line (E10)
- 30 homes or 14 days is consistent ✓
- The old name is not revived ✓ (E18 is a watch item)
- No fabricated testimonials or search volumes ✓
- T16 scarcity is the one fabrication risk (E9)
- No claim that the final videos were watched ✓

---

## 5. Where I disagree with the plan

1. **Launch date.**
   - I agree: reject 10 January. Closing 15 blockers by Thursday 7 January (13 days away), including the MoC answer, trial visits and Google verification, while out of the AC season, is not credible.
   - I partly disagree with **Sunday 14 March**. Schools are on holiday until 13 March and private-sector Eid leave runs 9 to 12 March (`A-market…` §3), so families may still be travelling on days 1 and 2. Wallets are also stretched after Eid. The 28 February payday does not help a mid-March launch.
   - My preference: **Sunday 28 March 2027**, which is payday and a Sunday. Booking would close Saturday 10 April and visits end Saturday 24 April, deeper in the AC season. Second choice: Sunday 21 March. Either way, launch on the date the blockers are closed, not on a calendar date.
   - Use January and February for the Meta audit, 8 to 10 trial visits, Google profile verification and reviews, and trust content.
2. **Do not start the offer blind.** Run a small Meta test of 150 to 250 SAR in February that **does not publish the 249 offer** (for example "صيانة منازل لأحياء [العنقود] فقط — أرسل اسم حيك"). Use it to measure the real cost per chat, the in-cluster share and reply speed. Leads go to normal-price services. This replaces the model's guessed 9 and 15 SAR with a real number before the 14-day clock starts. It can count toward, or sit outside, the 1,500 SAR cap; the owner decides.
3. **Paid creative mix.** Launch with ST1 + DJ2 (15 s) as the main ads. DJ1 (55 s) is a secondary test, not the lead ad.
4. **Raising spend is too loose.** "≥8 completed visits at ≤69 SAR" (`media-plan.md` §10) allows spend to rise on a cost per visit that loses money unless packages sell, before any package results exist. Add: **at least 1 package actually sold** before raising spend beyond 1,500.
5. **Free sources carry about half of the 30 homes, with no plan.** Decision #25 expects the rest from friends, referrals, the Google profile and organic posts, but there is no owner, target or script for these (only the "REF" code). Give it a named owner and a daily target. A referral thank-you is fine, but no incentive for reviews.
6. **Phase-2 gate on day 5** ("حجزان على الأقل"): this is fine. But tie the gate to paid codes only (E2).

---

## 6. What a campaign director would require before spending

- A Meta account history audit (read access or an export), with a written diagnosis.
- An owner-approved answer to "متى/كيف أدفع؟" that respects the README. A paid-status column in the tracker.
- A one-page **offer terms** page:
  - wash scope (indoor and outdoor units)
  - fewer than 3 faults
  - more than 4 ACs (price pending)
  - parts: who buys them and whether there is a fee
  - rescheduling and cancellation
  - how the guarantee refund is paid
- One threshold table used by every document. Dashboard headline cells based on paid codes only.
- Ad copy whose first line names the cluster.
- The 15 s cut and the 3 images approved. The final video files checked by the owner, with timestamps.
- A staffing roster (2 coordinators, backup), named technicians and number of teams, a van parts stock list, and a parts supplier near the cluster.
- Liability for damage in homes (water damage from AC washing, broken fittings): insurance or a written policy. **Missing from every file.**
- Website contradictions removed. CR and VAT number shown everywhere.
- The model re-run with the measured technician hourly cost and trial-visit times. Paid ads cancelled if the visit-alone contribution is ≤0 (B5), as the plan already says.
- A pre-agreed pivot if S1 or S4 fires: instant form with a district dropdown, a referral push, or pause until the high season. Not "diagnose" only.
- Owner sign-off on every deviation from offer.md (capacity, the 600/550 option, the T10 wording).
