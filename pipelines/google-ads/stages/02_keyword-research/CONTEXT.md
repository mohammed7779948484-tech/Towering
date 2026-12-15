# 02_keyword-research — Find and qualify search demand

## Inputs
- Reference: [reviewed lessons](../../learnings/_index.md) for this service and task only.
- Working: `../../campaigns/{slug}/revisions/{rev}/01_brief/output/brief.md`
- Reference: `../../references/search.md`
- Reference: [competitor-messaging-analysis](../../../../.claude/skills/towering-competitor-messaging-analysis/SKILL.md)

Use the [record rules](../../campaigns/CONTEXT.md). Skip unrelated service cards, full export dumps and other revisions.

## Process
Consult matching findings using the [lesson rules](../../learnings/CONTEXT.md). Cite any lesson used and test its fit to the current campaign. Skip this step if no finding applies.

1. Read the accepted brief and use the competitor skill. Use competitors.md for dated public evidence and coverage gaps. Link to it from research.md. If no comparable ad can be verified, document the search scope, limitations and decision. Use Chrome for Keyword Planner when available.
2. Distinguish observed searches, estimates and seed ideas. Normalize spacing and labels, preserving original Arabic. Assign each candidate one decision and a reason.
3. Build a shortlist with stable group IDs. Leave unobserved numeric fields empty. Keep exclusions under review until scoped in the build.

## Outputs
`keywords.csv`, `research.md`, `competitors.md` in this revision's `../../campaigns/{slug}/revisions/{rev}/02_keyword-research/output/` directory.

## Check
The command writes `check.md` beside the outputs. Continue only on `pass`.

The reviewer checks commercial relevance and source quality. The script requires explicit intent, source, date, match and selection. After review run `python pipelines/google-ads/_tools/ads.py check SLUG REV 2 --review "dated evidence and decision"`. A failure stops the handoff.
