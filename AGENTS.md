# Towering Structure - company knowledge workspace

Reference knowledge about Towering Structure (تاورينج ستراكشر), a Riyadh maintenance, finishing and general-contracting company: who it is, what it offers, what it is registered for, and what the evidence says. Built with ICM: Record library of services plus small knowledge shelves.

## Where things live

| Folder | What it holds |
|---|---|
| `company/` | identity, brand, contact channels, how the company works, website claims |
| `services/` | one record per offered service, grouped by service line; catalog in `services/_index.md` |
| `registration/` | commercial-registration (CR) activities, verbatim codes and names, coverage map |
| `sources/` | source register, citation keys, website inventory, conflicts and gaps |
| `_templates/` | `service.md`: the one template every service record is copied from |
| `_meta/` | schema (fields, IDs, statuses, citations) and the change log |
| `pipelines/01_business-consulting/` | staged business feasibility and discovery workflow |
| `.claude/skills/` | pinned and custom consulting skills; load by phase |
| `_tools/` | `services.py` (check + rebuild indexes), `links.py` (link check) |

## Route by task

| If you need to | Go to | Then stop at |
|---|---|---|
| understand the company in one read | [company/profile.md](company/profile.md) | it plus one linked file |
| find a service | [services/_index.md](services/_index.md) | the one service record |
| add or update a service | [services/CONTEXT.md](services/CONTEXT.md) | `python _tools/services.py check` passes |
| check what the CR allows | [registration/activities.md](registration/activities.md) | the code row |
| see registered vs offered | [registration/_activity-coverage.md](registration/_activity-coverage.md) | the code row |
| cite or verify a fact | [sources/register.md](sources/register.md) | the source key |
| know what is uncertain | [sources/conflicts-and-gaps.md](sources/conflicts-and-gaps.md) | the item |
| start or resume business feasibility | [pipelines/01_business-consulting/CONTEXT.md](pipelines/01_business-consulting/CONTEXT.md) | active stage contract; review and gate |
| add a skill, workflow or pipeline | [CONTEXT.md](CONTEXT.md), "Extending" | the new folder's own `CONTEXT.md` |

## The rules

1. A registered CR activity is not a service offering. Only company-published material (brochure, website) confirms an offering.
2. Important facts carry a citation key from `sources/register.md`. Unverified marketing claims stay flagged.
3. One home per fact: link, don't copy. Original PDF, images, ZIP and passphrase never enter Git.
