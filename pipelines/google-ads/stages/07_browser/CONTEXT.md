# 07_browser — Stage or activate in Chrome

## Inputs
- Working: `../../campaigns/{slug}/revisions/{rev}/campaign.yaml` `../../campaigns/{slug}/revisions/{rev}/05_review/output/review.md` `../../campaigns/{slug}/revisions/{rev}/05_review/output/check.md`
- Working: `../../campaigns/{slug}/revisions/{rev}/05_review/output/approval.md` `../../campaigns/{slug}/revisions/{rev}/06_export/output/check.md` `../../campaigns/{slug}/revisions/{rev}/06_export/output/release.md` `../../campaigns/{slug}/revisions/{rev}/06_export/output/campaign-preview.md`
- Working on subsequent actions: `../../campaigns/{slug}/deployment.md`
- Reference for first handoff: `../../_templates/deployment.md`
- Reference: `../../references/browser.md`

Use the [record rules](../../campaigns/CONTEXT.md). Skip unrelated service cards, full export dumps and other revisions.

## Process
1. Confirm the campaign is open locally. An archived campaign blocks all account writes. Run `python pipelines/google-ads/_tools/ads.py verify-export SLUG REV` before any account write. Stop on failure. Obtain explicit authorization for the precise action, account, fingerprint and budget. Reconcile any earlier attempt against the account.
2. Follow the Chrome procedure. Stage as paused only when safe. Verify status independently after saving. Stop on uncertainty and append the unresolved observation.
3. For activation recheck the fingerprint, account and live settings against the staged record. Act only on separate enable authorization and re-read delivery and review status.

## Outputs
`deployment.md` in the campaign root.

## Check
A person verifies the account, campaign ID, effective state, spend settings and timestamp against the ledger. An unresolved result stops retries.
