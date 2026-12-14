# Towering Structure - how this workspace is organized

Form: a Record library (one record per service, all stamped from one template) beside four small knowledge shelves. Nothing here "runs" yet; records are created, updated and looked up. This phase is company knowledge only.

| Shelf | Unit | Home of |
|---|---|---|
| `company/` | one file per topic | identity, brand, channels, process and policies, website claims |
| `services/<line>/` | one file per service | everything about one offered service |
| `registration/` | one table + one generated map | CR activity codes and verbatim names |
| `sources/` | one file per concern | source keys, website inventory, conflicts and gaps |

Service lines follow the company's own two-column split in the brochure [PDF p.6]: `services/maintenance/` (01 Maintenance) and `services/contracting/` (02 General Contracting). Fields, IDs, statuses and citation format: [_meta/schema.md](_meta/schema.md).

## Reading protocol (load only what the task needs)

1. Always: `AGENTS.md`, then the one shelf `CONTEXT.md` for the task.
2. By task: the single record or file the shelf routes to (`services/_index.md` finds a service in one line).
3. Evidence last: `sources/register.md` to resolve a citation key; `sources/conflicts-and-gaps.md` before stating anything as settled.

Never load every service record to answer a one-service question; the index has ID, line, evidence and CR codes.

## Factory and product

- Factory (stable): `_templates/service.md`, `_meta/schema.md`, `_tools/`.
- Product (grows): `company/`, `services/`, `registration/`, `sources/`.
- Generated, never hand-edited: `services/_index.md`, `registration/_activity-coverage.md`. Rebuild with `python _tools/services.py index`.

## Checks

- `python _tools/services.py check`: every service record has the template's frontmatter keys and the same `##` headings in the same order; IDs unique; every CR code it cites exists in `registration/activities.md`; indexes are current.
- `python -I _tools/links.py`: every relative link and Inputs path resolves.
- A person approves any change to `registration/activities.md` against the original screenshots (kept outside Git; see `sources/register.md`).

## Extending

Workflows, pipelines, skills and new shelves: [_meta/extending.md](_meta/extending.md).
