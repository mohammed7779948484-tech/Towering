---
id: MNT-00
title: Service name in English
title_ar: اسم الخدمة كما تكتبه الشركة
service_line: maintenance
status: active
evidence: brochure+website
pdf_page: none
website: none
activities: []
customers: []
delivery: []
last_verified: YYYY-MM-DD
description: "One line, shown in services/_index.md."
---

# Service name in English / اسم الخدمة

<!-- Copy this file to services/<service_line>/<kebab-slug>.md, fill every section, then run
     `python _tools/services.py check` and `python _tools/services.py index`.
     Keep every ## heading below, in this order. Write "None found in sources." rather than deleting a section.
     Quote the description (it is YAML). "Included scope" takes only brochure or service-page facts;
     blog-only details go under "Needs confirmation". Field rules and citation keys: _meta/schema.md. Delete this comment in the copy. -->

## Summary

What the service is, in two or three sentences, with citations.

## Customers and settings

Who it is for (homes, businesses, facility types) and where (city, property types).

## Included scope

- Item the company says is included. [PDF p.N] [WEB /path/]

## Needs confirmation

- Detail stated only in a blog post, not in the brochure or on a service page, with its citation. [WEB /blog-path/] Write "None." if there are none.

## Conditions and exclusions

- Limits, exclusions, "as needed" or "where available" conditions, approval rules.

## Delivery and process

How it is bought and delivered: one-time, package, contract or project; visits; inspection first; reporting.

## Pricing and commercial terms

Published prices (with currency and source) or "Quoted after inspection". Spare-parts and extra-work rules.

## Registered activities

| Code | Match | Why |
|---|---|---|
| 000000 | direct / partial | which part of the service this registered activity covers |

Names are in [registration/activities.md](../../registration/activities.md). A code here does not prove the offering; the sources above do.

## Names, aliases and URLs

- Brochure: English name / Arabic name [PDF p.N]
- Website: page title, navigation label, card code, canonical URL, Arabic redirect slug

## Related services

- [Other service](../<line>/<slug>.md): how they relate

## Sources

- `[PDF p.N]` what it supports
- `[WEB /path/]` what it supports

## Conflicts and gaps

- None found. (Or: each conflict or gap, with keys, and a link to the matching item in [sources/conflicts-and-gaps.md](../../sources/conflicts-and-gaps.md).)
