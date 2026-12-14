---
type: log
description: "Append-only change log of the workspace."
last_verified: 2026-12-14
---

# Change log - what changed in this workspace and why

Append newest first. One line per change: date, what, why, sources touched.

- 2026-12-14: PR review fixes. Added `sources/brochure-extract.md` (brochure text, page by page) and a "Reopening the brochure PDF" section in `sources/register.md`: private Google Drive location (link not yet supplied), access needed, and the rule to say "the source could not be reopened for verification" when the PDF is unavailable; new gap G-12. Added a "Needs confirmation" heading to the service template and all 12 records, and moved blog-only details there (MNT-02, MNT-07, GC-04, GC-05); `services.py check` now fails on a blog-only "Included scope" item. Rewrote G-05: the website names project locations, but nothing independent backs the projects. Quoted every frontmatter `description`; `services.py` strips quotes and fails on unquoted values YAML would misread. Owner questions 8-10 added.
- 2026-12-14: Self-audit against ICM. Added frontmatter (type, description, last_verified) to all knowledge files and a check for it; moved the extension guide to `_meta/extending.md` to keep root `CONTEXT.md` small; mined the 15 blog posts and the homepage gallery for offering facts and claims (MNT-02, MNT-07, GC-04, GC-05, W-17, W-18, C-04, C-10); corrected G-05 (the `#` link is on the homepage); re-checked all 68 CR rows against the screenshots (no differences); fixed page count in the entry below.
- 2026-12-14: Workspace created (ICM Record library + knowledge shelves). Sources: brochure PDF (21 pp.), logo, 7 CR activity screenshots (68 codes), towering.sa explored in a browser (44 pages + 15 Arabic-slug redirects). 12 service records (MNT-01..07, GC-01..05) from `_templates/service.md`; 12 conflicts and 11 gaps logged; 16 website claims marked unverified.
