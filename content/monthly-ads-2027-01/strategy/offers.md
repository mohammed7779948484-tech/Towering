# Offers - what is offered on which dates

What each day may sell. The calendar's `offer` column must match this file. Rules win: [../_shared/ad-rules.md](../_shared/ad-rules.md) (R3 is the 249 rule). Services: [../../../services/_index.md](../../../services/_index.md).

## Summary

| Phase | Dates | Days | Offer | Status |
|---|---|---|---|---|
| A | Thu 31 Dec 2026 to Thu 7 Jan 2027 | 01-08 | `249` the winter visit | push hard |
| B1 | Fri 8 Jan to Wed 20 Jan | 09-21 | `single-service` (AC, plumbing, water heater from the water side, light finishing, floor and glass cleaning), `packages` once, `facilities` once | steady |
| B2 | Thu 21 Jan to Sat 30 Jan | 22-31 | "before Ramadan" home prep, built from the same single services; `packages` once | push |

Offer key `249` appears only on rows dated up to 2027-01-07.

## Phase A: the 249 winter visit (days 01-08)

Exact scope, as on https://towering.sa/winter249/ (read 2026-12-30, summarised in ad-rules):

| | |
|---|---|
| Price | 249 ريال شامل الضريبة, one visit per home |
| Where | داخل مدينة الرياض فقط |
| Limit | لأول ٣٠ بيت أو لين الخميس ٧ يناير، أيهما أسبق (owner's date; the site FAQ says 8 Jan, ads use 7 Jan until the owner says otherwise) |
| Includes | حتى ٣ إصلاحات صغيرة من القائمة (خلاط، سيفون، ليّ شطاف أو دش، مفصلة أو مقبض باب) بحد ٤٥ دقيقة؛ غسيل حتى ٤ مكيفات سبليت جدارية؛ فحص ظاهري للسباكة والسخان من جهة الموية؛ تقرير بالصور |
| Excludes | الكهرباء والغاز، كشف التسربات المخفية، المكيفات المركزية والمخفية، الفريون، أي شي خارج القائمة |
| Parts | غير مشمولة، بفاتورة المحل، وما تنركّب إلا بموافقتك المكتوبة |
| Visits | تنفّذ الزيارات لين ٢١ يناير ٢٠٢٧ |
| Page promise | «بدون اشتراك سنوي» |

How to say it:
- Price only in the caption or pinned comment, and small on the last card of a carousel or a static; never a badge on a video or story (R7).
- Honest countdown, no counts: «لأول ٣٠ بيت» and «الحجز يقفل الخميس ٧ يناير». Never «باقي ٥ بيوت» or any number we do not have from the owner's own log. Day 07 may say «الحجز يقفل بكرة»; day 08 «اليوم آخر يوم».
- If the owner reports 30 homes reached before 7 Jan: stop every 249 piece at once; day 08 becomes a thank-you story with no offer («اكتمل العدد، شكرًا لكم») and later days stay as planned.
- Captions do not open with «غسيل مكيفات» (prior decision: it invites a price comparison with AC-wash-only shops). Open with the backlog or the process.
- Pinned comment pattern: «٢٤٩ ريال شامل الضريبة • داخل الرياض • لأول ٣٠ بيت أو لين الخميس ٧ يناير • القطع غير مشمولة وبموافقتك المكتوبة».

## Phase B1: single services (days 09-21)

| Service | Record | Angle this month | Price line |
|---|---|---|---|
| AC maintenance (split, wall) | MNT-02 | winter heat mode, smell or dust when heating | quoted per unit type; «نتفق على الشغل وسعره قبل نبدأ» |
| Plumbing | MNT-03 | dripping taps and mixers, water under the heater, safety valve | quoted after inspection |
| Water heater (water side only) | MNT-03 | leaks, valve, connections. Never the heater's electrical side (R5) | quoted after inspection |
| Light finishing | MNT-05 | doors that stick, hinges, hairline cracks, touch-up paint («قريب من لونك قدر الإمكان», C-08) | quoted after reviewing |
| Floor and glass cleaning | MNT-06 | marble shine, stains, glass after dust | by surface and area; «مو كل أرضية تناسب الجلي» |

Calendar context for B1 (from [../research/sources.md](../research/sources.md)): Riyadh schools have an extra holiday Thu 7 Jan and the mid-year break 8 to 16 Jan 2027 (S01, S02), so families are home; schools return Sun 17 Jan. Rain is forecast above average in January (S09): roofs still stay out of ads.

Annual maintenance packages (MNT-07, `needs-review`): mentioned as «باقات الصيانة السنوية»: four visits a year with a report after each, AC and plumbing and water-heater checks. **No prices, no tier names with prices, no electrical check, no "priority emergency" (W-13), no instalment provider names.** «متاح التقسيط» only if the owner confirms it applies to packages (R2). Organic only until the owner confirms MNT-07; not paid-ready. Days 18 and 28.

Facility contracts (MNT-01, active): small and separate, aimed at property managers, compounds and offices. CTA «اطلب عرض سعر لشركتك». No "standby emergency teams" (W-14), no electrical in copy. Days 19 (Google search set) and 26 (carousel, LinkedIn copy if the company page exists; the LinkedIn handle is a placeholder, C-12). Calendar offer key is `none`; the note says facilities.

## Phase B2: before Ramadan (days 22-31)

Ramadan 1448 is expected to start around Mon 8 Feb 2027 (Umm al-Qura expectation, assumption). The last ten days of January are "prepare the house before the guests": majlis AC, kitchen mixer and drains, bathroom fixtures, door hinges, wall touch-ups, marble polishing and glass. Same single services, same price line. One packages static on Wed 27 Jan.

Payday (around the 27th; 27 Jan 2027 is a Wednesday, assumption): we schedule the packages static there but **never mention salary or payday** in copy. The prior research found salary-timed messaging reads as exploitation and the merge review rejected «الإصلاحات الصغيرة لا تاكل الراتب».

## If the owner extends 249

If the owner extends the 249 offer past 7 Jan, swap Phase B days dated 8 to 14 Jan (days 09-15) to their offer versions: same hook and pillar, offer key `249`, the 249 caption block and the new end date. Visits still finish by 21 Jan unless the owner moves that too. Update ad-rules R3 first, then this file, then the calendar, so `_tools/days.py check` (which fails 249 after 7 Jan) is changed by the owner's decision, not around it.

## Push / hold / pause

- Push: the 249 visit (Phase A), then the before-Ramadan prep (Phase B2).
- Hold steady: single services in B1, the process and report content.
- Keep small: facility contracts, annual packages (needs-review).
- Pause this month: roof insulation (GC-05 needs-review; rain posts skip roofs), electrical (R5), concealed cisterns as a promise (R6), renovation and civil works (outside a short-form month).
