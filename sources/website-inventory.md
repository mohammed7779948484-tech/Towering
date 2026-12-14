---
type: register
description: "Every public towering.sa page, its type, nav label and last-modified date."
last_verified: 2026-12-14
---

# Website inventory - every public page on towering.sa

Snapshot of the public site on 2026-12-14: what each page is, where it sits in navigation, and which record uses it. Source: sitemap index (`/sitemap_index.xml`, 5 sub-sitemaps), header and footer menus, and internal links followed in a browser. Cite pages as `[WEB /path/]`.

## Site facts

- Language: Arabic only (`lang="ar"`); no English version found.
- Platform signals: WordPress, WooCommerce (packages sold as products, prices in SAR), Rank Math SEO sitemaps, MailPoet subscription pages, robots.txt allowing all except WooCommerce/admin paths.
- Header CTA "احجز خدمة الآن" opens WhatsApp; floating WhatsApp button on every page (numbers: [../company/contact-and-channels.md](../company/contact-and-channels.md)).
- Footer descriptor: "خدمات المقاولات والتشطيبات والصيانة للمنازل والمنشآت في الرياض." and "تاورينج ستراكشر. جميع الحقوق محفوظة.©2026 للمقاولات العامة والتشطيبات".
- Arabic-slug URLs found in internal links (e.g. `/خدمة-صيانة-التكييف/`) 301-redirect to the English slugs below.

## Header navigation (in order)

الرئيسية (Home) · المدونة (Blog) · خدماتنا (Services, with dropdown) · باقات الصيانة (Packages) · لماذا نحن (Why us) · مشاريعنا (Projects) · من نحن (About) · تواصل معنا (Contact) · احجز خدمة الآن (WhatsApp)

Services dropdown: أعمال الكهرباء والتكييف والسباكة · التشطيبات الداخلية والخارجية · تشطيبات خفيفة · خدمة الترميم والتجديد · عزل الأسطح · خدمة السباكة · خدمة تنظيف الارضيات والزجاج · خدمة صيانة التكييف · خدمة صيانة الكهرباء · صيانة المنشآت

## Company pages

| Path | Arabic nav label | Last modified | Used by |
|---|---|---|---|
| `/` | الرئيسية | 2026-11-28 | [company/profile.md](../company/profile.md), packages, claims |
| `/about/` | من نحن | 2026-11-19 | [company/profile.md](../company/profile.md) |
| `/why-us/` | لماذا نحن | 2026-11-19 | [company/website-claims.md](../company/website-claims.md) |
| `/projects/` | مشاريعنا | 2026-11-19 | [conflicts-and-gaps.md](conflicts-and-gaps.md) G-05 |
| `/contact-us/` | تواصل معنا | 2026-11-19 | [company/contact-and-channels.md](../company/contact-and-channels.md) |
| `/services/` | خدماتنا | 2026-11-21 | [services/_index.md](../services/_index.md) |
| `/maintenance-packages/` | باقات الصيانة | 2026-11-24 | [MNT-07](../services/maintenance/scheduled-maintenance-packages.md) |

## Service pages

| Path | Arabic nav label | Last modified | Record |
|---|---|---|---|
| `/facility-maintenance/` | صيانة المنشآت | 2026-11-19 | [MNT-01](../services/maintenance/facility-maintenance-contracts.md) |
| `/ac-maintenance-services/` | خدمة صيانة التكييف | 2026-11-19 | [MNT-02](../services/maintenance/ac-maintenance.md) |
| `/plumbing-services/` | خدمة السباكة | 2026-11-19 | [MNT-03](../services/maintenance/plumbing-maintenance.md) |
| `/electrical-maintenance/` | خدمة صيانة الكهرباء | 2026-11-19 | [MNT-04](../services/maintenance/electrical-maintenance.md) |
| `/light-finishing/` | تشطيبات خفيفة | 2026-11-19 | [MNT-05](../services/maintenance/finishing-and-light-maintenance.md) |
| `/floor-glass-cleaning/` | خدمة تنظيف الارضيات والزجاج | 2026-11-19 | [MNT-06](../services/maintenance/floor-and-glass-cleaning.md) |
| `/interior-and-exterior-finishing/` | التشطيبات الداخلية والخارجية | 2026-11-19 | [GC-02](../services/contracting/interior-and-exterior-finishing.md) |
| `/renovation-services/` | خدمة الترميم والتجديد | 2026-11-19 | [GC-03](../services/contracting/restoration-and-renovation.md) |
| `/electrical-ac-plumbing/` | أعمال الكهرباء والتكييف والسباكة | 2026-11-19 | [GC-04](../services/contracting/electrical-hvac-and-plumbing-works.md) |
| `/roof-insulation/` | عزل الأسطح | 2026-11-28 | [GC-05](../services/contracting/roof-insulation.md) |

No dedicated page exists for Civil & Structural Works ([GC-01](../services/contracting/civil-and-structural-works.md)); it appears only as a section of `/services/`.

## Package products (WooCommerce)

Prices and tier contents live in the record, not here.

| Path | Product | Record |
|---|---|---|
| `/product/basic-package/` | الباقة الأساسية / سنة | [MNT-07](../services/maintenance/scheduled-maintenance-packages.md) |
| `/product/advanced-package/` | الباقة المتقدمة / سنة | MNT-07 |
| `/product/comprehensive-package/` | الباقة الشاملة / سنة | MNT-07 |
| `/product-category/maintenance-packages/` | category listing (3 products) | MNT-07 |

## Blog (category `/category/blog/`, 3 pages)

Articles are marketing/educational content, not service definitions. All 15 were scanned for statements about Towering's own offerings, prices and guarantees; those found sit under "Needs confirmation" in the records (MNT-02, MNT-07, GC-04, GC-05), never under "Included scope", and in C-04, C-10, W-09, W-18. `_tools/services.py` reads this table to enforce that.

| Path | Title (H1, Arabic) | Category | Last modified |
|---|---|---|---|
| `/home-electrical-wiring/` | تأسيس كهرباء المنزل: المراحل خطوة بخطوة | electrical | 2026-12-13 |
| `/home-electrician-riyadh/` | كهربائي منازل في الرياض: أشهر أعطال الكهرباء في البيت | electrical | 2026-12-10 |
| `/plumber-riyadh/` | عامل سباكة في الرياض: متى تحتاجه وكيف تختار الأنسب لمنزلك؟ | plumbing | 2026-12-08 |
| `/bathroom-plumbing/` | سباكة الحمام: التأسيس والتكلفة وأشهر المشاكل وحلولها | plumbing | 2026-12-07 |
| `/roof-thermal-insulation/` | عازل حراري للاسطح: أنواعه وأفضل خيار لتخفيف حرارة منازل الرياض | insulation | 2026-12-07 |
| `/roof-foam-insulation/` | عزل الفوم للاسطح: كيف يعمل ومتى يناسب سطحك | insulation | 2026-12-05 |
| `/ac-maintenance-contracts/` | عقود صيانة مكيفات: ماذا يجب أن يتضمن العقد وعرض السعر؟ | ac, maintenance | 2026-12-05 |
| `/annual-maintenance-contract/` | عقد صيانة سنوي للمنازل والشركات: 7 بنود قبل التوقيع | maintenance | 2026-12-05 |
| `/home-periodic-maintenance/` | الصيانة الدورية للمنازل في 4 زيارات سنويا دليل 2027 | maintenance | 2026-12-05 |
| `/roof-insulation-types/` | عوازل اسطح: أنواعها ومميزات كل نوع | insulation | 2026-12-05 |
| `/waterproofing-roof/` | عازل مائي للاسطح في الرياض: أفضل الأنواع وطريقة التطبيق | insulation | 2026-12-05 |
| `/gree-split-air-conditioning-repair/` | صيانة مكيفات جري وال جي وماندو: أشهر الأعطال وطرق إصلاحها | ac | 2026-12-05 |
| `/central-ac-maintenance/` | صيانة مكيفات مركزية للفلل والشركات في الرياض | ac | 2026-12-05 |
| `/ac-maintenance-before-summer/` | صيانة وتنظيف مكيفات قبل الصيف: 6 فحوصات لا تتأجل | ac | 2026-12-05 |
| `/split-ac-maintenance/` | صيانة مكيفات سبليت بالرياض: خطوات الصيانة الدورية | ac | 2026-12-05 |

Category archives: `/category/ac/`, `/category/insulation/`, `/category/maintenance/`, `/category/plumbing/`, `/category/electrical/`.

## Utility pages (not knowledge)

`/?mailpoet_page=subscriptions`, `/?mailpoet_page=captcha` (newsletter management).
