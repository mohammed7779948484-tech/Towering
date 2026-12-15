# 06_export — prepare a reviewed handoff

## Inputs
- Working: `../../campaigns/{slug}/revisions/{rev}/campaign.yaml` `../../campaigns/{slug}/revisions/{rev}/05_review/output/check.md` `../../campaigns/{slug}/revisions/{rev}/05_review/output/approval.md`
- Reference: [Editor and Chrome handoff](../../references/editor-export.md)

## Process
1. Run `python pipelines/google-ads/_tools/ads.py status SLUG REV` and stop if the decision is missing, rejected or stale.
2. Run `python pipelines/google-ads/_tools/ads.py export SLUG REV`. Review the preview, excluded settings, column mappings and every paused status against the selected revision.
3. Keep the normal Chrome path. Use Editor only when requested. Do not stage the same build twice.

## Outputs
In the revision's `../../campaigns/{slug}/revisions/{rev}/06_export/output/` folder, generate campaign-preview.md, editor CSVs, release.md and check.md. A standalone draft preview may exist earlier.

## Check
`python pipelines/google-ads/_tools/ads.py verify-export SLUG REV` must succeed immediately before handoff. An export is local. Browser authorization and observed state belong to stage 07.
