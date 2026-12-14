# 04_build — Compose ads and landing page

## Inputs
- Working (selected record, corresponding to these template paths): `../_templates/revision/03_plan/plan.md` `../_templates/revision/02_research/keywords.csv` `../_templates/revision/01_brief/brief.md`
- Reference: `../references/search.md`
- Reference: [rsa-asset-writer](../../../.claude/skills/towering-rsa-asset-writer/SKILL.md)
- Reference: [postclick-message-match](../../../.claude/skills/towering-postclick-message-match/SKILL.md)
Use the [record rules](../campaigns/CONTEXT.md). Skip unrelated service cards, full export dumps and other revisions.

## Process
1. Apply the RSA skill and the message-match skill to each selected intent. Keep identical IDs and match types in research and build.
2. Prepare the landing page copy, proof, scope, UX and conversion specification. Use the company contact source. Keep publishing separate.
3. Complete the YAML and negative simulation against protected phrases. Compare copy with service evidence and approved offers.

## Outputs
`campaign.yaml`, `landing.md` in this revision's `04_build/` directory.

## Check
The operator reviews evidence for every combination. Validate structure, bids, budgets, negative conflicts, URLs, keyword parity and copy lengths with the stage script. After review run `python pipelines/google-ads/_tools/ads.py check SLUG REV 4 --review "dated evidence and decision"`. A failure stops the handoff.
