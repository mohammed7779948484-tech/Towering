# Google Ads — Towering Search operations

Start at the [Arabic quick start](README.md) or select one contract. Open the [campaign catalog](campaigns/_index.md) to resume a record. Use the [record rules](campaigns/CONTEXT.md) for paths, status and checks.

For retirement or restoration open [archive rules](_archive/CONTEXT.md) and [closed campaigns](_archive/_index.md). To reuse evidence, select a relevant [reviewed lesson](learnings/_index.md) by service and topic. Only work from the open catalog for new revisions.

| Stage | Task |
|---|---|
| [01_brief](stages/01_brief/CONTEXT.md) | Qualify one service |
| [02_keyword-research](stages/02_keyword-research/CONTEXT.md) | Find and qualify search demand |
| [03_campaign-design](stages/03_campaign-design/CONTEXT.md) | Choose structure and economics |
| [04_ads-and-landing-page](stages/04_ads-and-landing-page/CONTEXT.md) | Compose ads and landing page |
| [05_review](stages/05_review/CONTEXT.md) | Verify readiness |
| [06_export](stages/06_export/CONTEXT.md) | Prepare and verify a local handoff |
| [07_browser](stages/07_browser/CONTEXT.md) | Stage or activate in Chrome |
| [08_daily-audit](stages/08_daily-audit/CONTEXT.md) | Inspect a deployed campaign |
| [09_optimization](stages/09_optimization/CONTEXT.md) | Evaluate a single controlled change |

Shared instructions live in `stages/`. For stages 01–06, use `campaigns/{slug}/revisions/{rev}/{stage}/output/` for handoffs and check.md. This keeps drafts and releases isolated while sharing one contract per stage. The revision root holds campaign.yaml. Stages 07–09 record recurring operations in the campaign's private deployment.md and post-launch/ folders. Working paths in contracts are relative to the stage folder. Replace {slug}, {rev} and {day} with the selected campaign, revision and ISO account day. For example, stage 02 reads `../../campaigns/riyadh-marble/revisions/r001/01_brief/output/brief.md`. Each record uses the same stage contracts. Template files only initialize work.

Use [campaign groups](campaign-groups/CONTEXT.md) for shared objectives and the [schema](references/campaign-schema.md) for revision ownership. Stable methods live in [references](references/CONTEXT.md), templates in `_templates/` and deterministic commands in [_tools](_tools/CONTEXT.md). [Attributions](licenses/NOTICE.md). Keep the browser read-only unless stage 07 is explicitly authorized.
