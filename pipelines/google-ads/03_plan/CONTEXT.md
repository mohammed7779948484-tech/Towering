# 03_plan — Choose structure and economics

## Inputs
- Working (selected record, corresponding to these template paths): `../_templates/revision/01_brief/brief.md` `../_templates/revision/02_research/keywords.csv` `../_templates/revision/02_research/market.md`
- Reference: `../references/commercial.md`
- Reference: [budget-pacer](../../../.claude/skills/towering-budget-pacer/SKILL.md)
Use the [record rules](../campaigns/CONTEXT.md). Skip unrelated service cards, full export dumps and other revisions.

## Process
1. Review just the selected rows and the summarized market evidence. Decide campaign versus ad group boundaries, landing destinations and lead journey.
2. Use the budget skill. Record scenario ranges and reconcile account commitments with this campaign's allocation.
3. Specify the optimization signal, experiment, primary success metric, response owner and review window.

## Outputs
`plan.md` in this revision's `03_plan/` directory.

## Check
A person confirms the service scope, margin assumptions and spend proposal. Record the decision reference, including the allowed monthly allocation. After review run `python pipelines/google-ads/_tools/ads.py check SLUG REV 3 --review "dated evidence and decision"`. A failure stops the handoff.
