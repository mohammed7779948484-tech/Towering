# Campaign archive and restoration

## Inputs

- Working: `../campaigns/{slug}/deployment.md`, `../campaigns/{slug}/revisions/{rev}/campaign.yaml` and `../campaigns/{slug}/post-launch/audits/{day}/check.md`.
- Reference: [closure notes](../_templates/closure.md), [deployment format](../_templates/deployment.md), [audit procedure](../references/monitoring.md).
- Open the [archive index](_index.md) for completed campaigns. Use [open campaigns](../campaigns/_index.md) for work in progress. Group membership persists across closure and restoration.

## Process

1. Confirm final retirement with the owner. Reconcile the exact customer, campaign and final deployed revision in Chrome read-only. Append a fresh terminal observation to the private ledger, even if an older row records a pause. Ended or removed qualifies. A paused, unknown or live campaign stays open. Never change Ads to qualify for archiving.
2. Run stage 08 for a complete day covering the end date plus conversion lag. Include every day of the reporting period in daily.csv. Confirm zero days manually. Reconcile late outcomes. Use one campaign ID throughout the period. Review earlier revisions privately if the period spans multiple releases.
3. From the repository root run `python pipelines/google-ads/_tools/ads.py closeout SLUG REV --start YYYY-MM-DD --end YYYY-MM-DD --audit YYYY-MM-DD --budget SAR`. Supply the approved budget for the full period. The script verifies the final audit, compares the observed campaign and revision, and creates a private draft under `post-launch/closures/cNNN/`. Keep the terminal row and audit unchanged until archival. To restart a stale draft, retain it under a distinct private backup name, then rerun closeout and review again.
4. Review results.md. Fill the private closure.md and remove every TODO. Choose reason from `scheduled`, `budget`, `goal`, `retired`, `replaced` or `other` and outcome from `met`, `partial`, `missed` or `inconclusive`. The human reviewer enters reviewer and approved as true only after checking the evidence, decision and shared fields. Never manufacture approval.
5. Run `python pipelines/google-ads/_tools/ads.py archive SLUG`. Refresh all indexes with `python pipelines/google-ads/_tools/ads.py index` after manual changes. Use [lessons](../learnings/CONTEXT.md) for an optional separate review.
6. On an explicit request, run `python pipelines/google-ads/_tools/ads.py restore SLUG` to reopen the local record. Prior cycles and lessons remain. Confirm actual account state before doing any operational work. A new period must start after the prior end. A materially different campaign gets its own slug.

## Outputs

The generated `../campaigns/{slug}/closure.md` keeps the revision, dates, reason and outcome codes for every cycle. It lives outside the approved revision. Store detailed notes, account identifiers, budgets and reports privately. Keep a private backup, since Git cannot recover ignored files.

## Check

Reconcile the campaign with exactly one catalog. Verify the final revision and closure date. Stop on a mismatch, especially an active Ads campaign found in the archive. A restored record may still be inactive or removed in Ads. Local commands never publish, pause, remove or enable remote campaigns.
