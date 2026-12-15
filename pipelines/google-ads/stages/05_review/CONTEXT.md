# 05_review — Verify readiness

## Inputs
- Working: `../../campaigns/{slug}/revisions/{rev}/03_campaign-design/output/plan.md` `../../campaigns/{slug}/revisions/{rev}/campaign.yaml` `../../campaigns/{slug}/revisions/{rev}/04_ads-and-landing-page/output/landing-page-review.md`
- Reference: `../../references/measurement.md`
- Reference: [landing-page-quick-audit](../../../../.claude/skills/towering-landing-page-quick-audit/SKILL.md)

Use the [record rules](../../campaigns/CONTEXT.md). Skip unrelated service cards, full export dumps and other revisions.

## Process
1. Use the landing audit skill on the actual destination. Inspect the intended Ads account read-only and reconcile tracking, plan and optional assets.
2. Exercise the intended mobile paths with authorized test data and confirm exactly one primary event per successful outcome.
3. Resolve or remove unsupported items. If an earlier file changes, recheck from there before signing the release checklist.

## Outputs
`review.md` and a separate `approval.md` in this revision's `../../campaigns/{slug}/revisions/{rev}/05_review/output/` directory.

## Check
The command writes `check.md` beside the outputs. Continue only on `pass`.

A human checks each item against recorded evidence and dates the decision. Passing this stage certifies the local build only. After review run `python pipelines/google-ads/_tools/ads.py check SLUG REV 5 --review "dated evidence and decision"`. A failure stops the handoff.

After a pass, the human owner records the decision in approval.md. Set decision to approved or rejected and supply the fingerprint from check.md, reviewer, ISO date and non-sensitive evidence reference. Never infer approval. Refresh with `python pipelines/google-ads/_tools/ads.py index`. Only a matching approval unlocks the local export. It cannot authorize a browser action.
