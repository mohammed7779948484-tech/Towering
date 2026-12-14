# 02_research — Find and qualify search demand

## Inputs
- Working (selected record, corresponding to these template paths): `../_templates/revision/01_brief/brief.md`
- Reference: `../references/search.md`
- Reference: [competitor-messaging-analysis](../../../.claude/skills/towering-competitor-messaging-analysis/SKILL.md)
Use the [record rules](../campaigns/CONTEXT.md). Skip unrelated service cards, full export dumps and other revisions.

## Process
1. Read the accepted brief and use the competitor skill. Log public evidence, geography, date and gaps. Use Chrome for Keyword Planner when available.
2. Distinguish observed searches, estimates and seed ideas. Normalize spacing and labels, preserving original Arabic. Assign each candidate one decision and a reason.
3. Build a shortlist with stable group IDs. Leave unobserved numeric fields empty. Keep exclusions under review until scoped in the build.

## Outputs
`keywords.csv`, `market.md` in this revision's `02_research/` directory.

## Check
The reviewer checks commercial relevance and source quality. The script requires explicit intent, source, date, match and selection. After review run `python pipelines/google-ads/_tools/ads.py check SLUG REV 2 --review "dated evidence and decision"`. A failure stops the handoff.
