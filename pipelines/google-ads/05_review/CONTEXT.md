# 05_review — Verify readiness

## Inputs
- Working (selected record, corresponding to these template paths): `../_templates/revision/04_build/campaign.yaml` `../_templates/revision/04_build/landing.md` `../_templates/revision/03_plan/plan.md`
- Reference: `../references/measurement.md`
- Reference: [landing-page-quick-audit](../../../.claude/skills/towering-landing-page-quick-audit/SKILL.md)
Use the [record rules](../campaigns/CONTEXT.md). Skip unrelated service cards, full export dumps and other revisions.

## Process
1. Use the landing audit skill on the actual destination. Inspect the intended Ads account read-only and reconcile tracking, plan and optional assets.
2. Exercise the intended mobile paths with authorized test data and confirm exactly one primary event per successful outcome.
3. Resolve or remove unsupported items. If an earlier file changes, recheck from there before signing the release checklist.

## Outputs
`review.md` in this revision's `05_review/` directory.

## Check
A human checks each item against recorded evidence and dates the decision. Passing this stage certifies the local build only. After review run `python pipelines/google-ads/_tools/ads.py check SLUG REV 5 --review "dated evidence and decision"`. A failure stops the handoff.
