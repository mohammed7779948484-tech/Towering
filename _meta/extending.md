---
type: guide
description: "Where future workflows, pipelines, skills and shelves go, and how they use the knowledge shelves."
last_verified: 2026-12-14
---

# Extending - adding workflows, pipelines, skills and shelves

Add capability without disturbing the knowledge shelves:

- **Workflows / pipelines** (quotes, proposals, content, CR comparisons): `pipelines/NN_name/` with numbered stage folders, each with a `CONTEXT.md` contract (inputs, process, outputs, check). They read `company/` and `services/` as reference and write only to their own `output/`.
- **Skills**: agent-specific skill folders (e.g. `.claude/skills/<name>/SKILL.md`) whose instructions point at the shelves here instead of copying facts.
- **New shelves** (clients, projects, team, suppliers): a new top-level folder with its own `CONTEXT.md` and a template in `_templates/`; add one routing row to `AGENTS.md`.

Create a folder only when its first real file exists. Log structural changes in [log.md](log.md).
