# Campaign records — one folder per stable slug

## Inputs
- Reference: `../_templates/record.md` and `../_templates/revision/`
- Working: one slug in [_index.md](_index.md), its linked service card and selected revision.

## Process
1. From the repository root run `python pipelines/google-ads/_tools/ads.py new SLUG SERVICE-ID` once. This refreshes the catalog. After manual edits run `python pipelines/google-ads/_tools/ads.py index`. Use kebab-case slugs. The first revision is r001.
2. A record is `pipelines/google-ads/campaigns/SLUG/`. Resolve template `record.md` to its CONTEXT.md, `revision/STEP/output/FILE` to `revisions/REV/STEP/output/FILE`, revision/campaign.yaml to revisions/REV/campaign.yaml, and deployment.md to the record root. Copy the deployment template on first authorized handoff.
3. For a new proposal use `python pipelines/google-ads/_tools/ads.py revise SLUG REV`. Choose the intended source revision explicitly. For live changes use the verified deployed revision, even if a newer draft exists. The command allocates the next unused revision after the highest one and resets review and checks. Preserve prior revisions. Use one writer per record.
4. Resolve observation, daily, terms, proposals, report and audit check to `post-launch/audits/YYYY-MM-DD/` by last complete account day. Resolve change.md to `post-launch/changes/YYYY-MM-DD-short-slug.md`. These and the deployment ledger are private to this checkout. Store raw account exports and any lead reconciliation outside Git in the channel's `_local/` folder. Keep a private backup of operating history. Commit only sanitized decisions.
5. Read current local readiness with `python pipelines/google-ads/_tools/ads.py status SLUG REV`. First missing, failed or stale check identifies where to resume. Each pass binds earlier inputs, service, contact and claim sources. Never edit a check by hand. Automation verifies shape and consistency. The reviewer owns factual accuracy and authorization.
6. Use the [stage 06 handoff](../stages/06_export/CONTEXT.md) for approved revisions. See the [schema](../references/campaign-schema.md) and [group rules](../campaign-groups/CONTEXT.md). A new revision starts without checks, approval or a release.
7. Keep the record path stable. Use the [archive procedure](../_archive/CONTEXT.md) after a verified end. The generated closure.md records each closed period independently of approvals. Restoration reopens local work and leaves Google Ads unchanged.

## Outputs
Stages 01–05 start from the revision template. Stage 06 creates its output on preview or export. The catalog links to existing outputs in the latest revision, including drafts. Check the verdict separately. Never copy a check, approval or export into a new revision.

A revision, its checks, local observed deployment entries and dated evidence. Campaign ID lives in the private ledger. Use one record for each distinct campaign even with a shared objective.

## Check
Read the recorded fingerprint and latest verified account observation separately. If unavailable report remote state as unknown. A failed audit blocks a proposed change, never the next observation.
