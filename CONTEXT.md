# Towering Structure - how this workspace is organized

Form: a Record library (one record per service, all stamped from one template) beside four small knowledge shelves. Company records are created, updated and looked up. The first business consulting pipeline is separate from the knowledge shelves.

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

## Business consulting

The [consulting pipeline](pipelines/01_business-consulting/CONTEXT.md) implements Stage 01 discovery only. It reads the existing knowledge shelves and keeps source data and outputs under the stage's privacy policy. Skills are under .claude/skills; agents on other hosts can follow the pipeline's explicit routing. Later stages are not implemented.

## Extending (later phases)

Add capability without disturbing the knowledge shelves:

- **Workflows / pipelines** (quotes, proposals, content, CR comparisons): `pipelines/NN_name/` with numbered stage folders, each with a `CONTEXT.md` contract (inputs, process, outputs, check). They read `company/` and `services/` as reference and write only to their own `output/`.
- **Skills**: agent-specific skill folders (e.g. `.claude/skills/<name>/SKILL.md`) whose instructions point at the shelves here instead of copying facts.
- **New shelves** (clients, projects, team, suppliers): a new top-level folder with its own `CONTEXT.md` and a template in `_templates/`; add one routing row to `AGENTS.md`.

Create a folder only when its first real file exists. Log structural changes in [_meta/log.md](_meta/log.md).
