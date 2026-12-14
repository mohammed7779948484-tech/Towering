---
type: contract
description: "Contract for the services shelf: find, update, add or retire a service."
last_verified: 2026-12-14
---

# services - one record per offered service

One job: hold every service Towering Structure offers, one file each, all stamped from the same template so any agent can find, compare, update or add one.

Layout: `maintenance/` (MNT-NN) and `contracting/` (GC-NN), the company's own two service lines [PDF p.6]. The two line folders hold records only and share this one contract; they get no `CONTEXT.md` of their own (a deliberate exception to one-contract-per-folder, since their job is identical). Catalog: [_index.md](_index.md) (generated). Only services presented in the brochure or on the website get a record; registered-only CR activities do not (see `../registration/`).

## Inputs
- Reference (every run): `../_templates/service.md` (the template: frontmatter keys and `##` headings, in order)
- Reference (every run): `../_meta/schema.md` (field values, ID rules, citation keys)
- Reference (every run): `_index.md` (find the record and its ID)
- Working (this task): the one record being read or changed, e.g. `maintenance/ac-maintenance.md`
- Reference (as needed): `../sources/register.md`, `../registration/activities.md`, `../sources/conflicts-and-gaps.md`

Do NOT load: all records at once; company-wide policies (link to `../company/how-we-work.md` instead of restating them).

## Process

**Find a service.** Open `_index.md`, pick the row, open that one file.

**Update a service.**
1. Edit only the sections whose facts changed; keep every `##` heading and its order.
2. Cite each changed fact with a key from `../sources/register.md`; set `last_verified` to today. If a source could not be reopened, say so in the log and leave `last_verified` as it was.
3. A detail found only in a blog post goes under "Needs confirmation", not "Included scope". Move it up when the owner or a service page confirms it.
4. If CR codes change, edit `activities:` and the "Registered activities" table together.
5. Run `python _tools/services.py index`, then `python _tools/services.py check`.

**Add a service.**
1. Confirm it is offered in a company-published source (brochure or website). A CR code alone is not enough.
2. Copy `../_templates/service.md` to `<line>/<kebab-slug>.md` (`maintenance` or `contracting`).
3. Give it the next free ID in its line (see `_index.md`); IDs are never reused.
4. Fill every section; write "None found in sources." rather than deleting a heading.
5. Run `python _tools/services.py index`, then `python _tools/services.py check`; log it in `../_meta/log.md`.

**Retire a service.** Set `status: retired`, add the reason and date under "Conflicts and gaps", keep the file.

## Outputs
- The edited or new record; regenerated `_index.md` and `../registration/_activity-coverage.md`.

## Check
`python _tools/services.py check` prints PASS (template shape, IDs, CR codes, fresh indexes, knowledge-file frontmatter), then a person confirms each new or changed fact against its cited source.
