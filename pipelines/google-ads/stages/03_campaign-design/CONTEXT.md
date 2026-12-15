# 03_campaign-design — Choose structure and economics

## Inputs
- Working: `../../campaigns/{slug}/revisions/{rev}/campaign.yaml` `../../campaigns/{slug}/revisions/{rev}/01_brief/output/brief.md` `../../campaigns/{slug}/revisions/{rev}/02_keyword-research/output/keywords.csv` `../../campaigns/{slug}/revisions/{rev}/02_keyword-research/output/research.md` `../../campaigns/{slug}/revisions/{rev}/02_keyword-research/output/competitors.md`
- Reference: `../../references/commercial.md`
- Reference: [budget-pacer](../../../../.claude/skills/towering-budget-pacer/SKILL.md)

Use the [record rules](../../campaigns/CONTEXT.md). Skip unrelated service cards, full export dumps and other revisions.

## Process
1. Review just the selected rows and the summarized market evidence. Decide campaign versus ad group boundaries, landing destinations and lead journey.
2. Use the budget skill. Record scenario ranges and reconcile account commitments with this campaign's allocation.
3. Specify the optimization signal, experiment, primary success metric, response owner and review window.
4. Fill in the revision-root campaign.yaml with settings, economics, targeting, group IDs, destinations, selected keywords and scoped negatives. Leave creative fields to stage 04.

## Outputs
`campaign.yaml` at the revision root and `plan.md` in this revision's `../../campaigns/{slug}/revisions/{rev}/03_campaign-design/output/` directory.

## Check
The command writes `check.md` beside the outputs. Continue only on `pass`.

A person confirms the service scope, margin assumptions and spend proposal. Record the decision reference, including the allowed monthly allocation. After review run `python pipelines/google-ads/_tools/ads.py check SLUG REV 3 --review "dated evidence and decision"`. A failure stops the handoff.
