# 01_brief — Qualify one service

## Inputs
- Reference: [reviewed lessons](../../learnings/_index.md) for this service and task only.
- Working: `../../campaigns/{slug}/CONTEXT.md`
- Reference: `../../references/commercial.md`
- Reference: `../../../../services/_index.md` `../../../../company/website-claims.md` `../../../../sources/conflicts-and-gaps.md`

Use the [record rules](../../campaigns/CONTEXT.md). Skip unrelated service cards, full export dumps and other revisions.

## Process
Consult matching findings using the [lesson rules](../../learnings/CONTEXT.md). Cite any lesson used and test its fit to the current campaign. Skip this step if no finding applies.

1. Resolve the service ID in the chosen record against the service index. Open only its card, the relevant gaps and the claim rows for proposed offers.
2. Confirm the request, service area, receiving team, evidence for claims and meaning of a qualified enquiry. Collect economics privately. Record assumptions and decision owner.
3. Allow exploration with unknowns clearly marked. Hold a service with unclear availability or unapproved positioning at this step.

## Outputs
`brief.md` in this revision's `../../campaigns/{slug}/revisions/{rev}/01_brief/output/` directory.

## Check
The command writes `check.md` beside the outputs. Continue only on `pass`.

The operator checks the card, scope, availability and outcome against the request. Keep financial unknowns visible for stage 03. After review run `python pipelines/google-ads/_tools/ads.py check SLUG REV 1 --review "dated evidence and decision"`. A failure stops the handoff.
