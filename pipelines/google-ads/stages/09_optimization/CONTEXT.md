# 09_optimization — Evaluate a single controlled change

## Inputs
- Reference: [reviewed lessons](../../learnings/_index.md) for this service and task only.
- Working: `../../campaigns/{slug}/deployment.md` `../../campaigns/{slug}/revisions/{rev}/campaign.yaml` `../../campaigns/{slug}/post-launch/audits/{day}/check.md` `../../campaigns/{slug}/post-launch/audits/{day}/observation.md` `../../campaigns/{slug}/post-launch/audits/{day}/report.html`
- Reference for a new proposal: `../../_templates/change.md`
- Reference: `../../references/monitoring.md`
- Reference: [change-detective](../../../../.claude/skills/towering-change-detective/SKILL.md)

Use the [record rules](../../campaigns/CONTEXT.md). Skip unrelated service cards, full export dumps and other revisions.

## Process
Consult matching findings using the [lesson rules](../../learnings/CONTEXT.md). Cite any lesson used and test its fit to the current campaign. Skip this step if no finding applies.

1. Verify the dated audit with `python pipelines/google-ads/_tools/monitor.py SLUG DAY --verify --campaign-id ID --revision REV` before using its report. Stop and rerun stage 08 on missing, failed or stale evidence. Use the detective skill to rule out measurement changes and immature cohorts before forming a hypothesis.
2. Copy the change template into the record's changes folder under a dated slug. Name the affected entity, evidence, stop rule and reversal. Record a decision to hold when evidence is thin.
3. For configuration changes fork the deployed revision, update the intended fields and rerun checks. Route approved changes through stage 07 as edits to the existing ID. Record the observed result and revisit after the stated window.

For a verified campaign end, follow [closure and restoration](../../_archive/CONTEXT.md) separately. Never retire a campaign from an optimization recommendation alone.

## Outputs
`../../campaigns/{slug}/post-launch/changes/{day}-short-slug.md` and a new revision for a proposed build change.

## Check
A person approves the specific delta before execution and reviews the measured outcome or rollback after the evaluation window.
