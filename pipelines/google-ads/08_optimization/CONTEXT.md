# 08_optimization — Evaluate a single controlled change

## Inputs
- Working (selected record, corresponding to these template paths): `../_templates/observation.md` `../_templates/change.md` `../_templates/deployment.md`
- Reference: `../references/monitoring.md`
- Reference: [change-detective](../../../.claude/skills/towering-change-detective/SKILL.md)
Use the [record rules](../campaigns/CONTEXT.md). Skip unrelated service cards, full export dumps and other revisions.

## Process
1. Read the passing dated audit and its report. Use the detective skill to rule out measurement changes and immature cohorts before forming a hypothesis.
2. Copy the change template into the record's changes folder under a dated slug. Name the affected entity, evidence, stop rule and reversal. Record a decision to hold when evidence is thin.
3. For configuration changes fork the deployed revision, update the intended fields and rerun checks. Route approved changes through stage 06 as edits to the existing ID. Record the observed result and revisit after the stated window.

## Outputs
`change.md and a revised build when needed` in the record.

## Check
A person approves the specific delta before execution and reviews the measured outcome or rollback after the evaluation window.
