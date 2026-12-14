---
type: contract
description: "Contract for the company shelf: inputs, update process, check."
last_verified: 2026-12-14
---

# company - company knowledge shelf

One job: hold the facts about Towering Structure as a company, one topic per file, each fact cited once.

## Inputs
- Reference (every run): `profile.md` (identity, lines of business, customers, vision, mission, values; start here)
- Reference (every run): `brand.md` (logo, colours, names, taglines, voice)
- Reference (every run): `contact-and-channels.md` (phone, email, WhatsApp, social, booking paths)
- Reference (every run): `how-we-work.md` (service flow, scope and approval policy, quality and safety, reporting)
- Reference (every run): `website-claims.md` (marketing claims and their verification status)

Do NOT load: service records for company-level questions; `profile.md` links to the service index.

## Process (when company facts change)
1. Edit the one file that is the fact's home; if another file needs it, link instead of copying.
2. Cite the source key from `../sources/register.md`; add a new key there first if needed.
3. If the change resolves or creates a conflict, update `../sources/conflicts-and-gaps.md`.
4. Log it in `../_meta/log.md`.

## Outputs
- The edited file(s) in this folder.

## Check
`python -I _tools/links.py` passes, and a person confirms each changed fact against its cited source.
