# Campaign groups — shared planning across campaigns

## Inputs
- Reference: `../_templates/campaign-group.md`
- Working: [campaign catalog](../campaigns/_index.md) and the selected campaign plans.

## Process
1. When two or more campaigns share a goal, copy the template here as a kebab-case Markdown file. Use stable campaign slugs in members. Record the shared objective, priorities and any approved monthly planning ceiling. This grouping is internal to Towering.
2. Keep membership here once. The open campaign catalog links members back to this file. Retain archived members for historical context. Check [closed periods](../_archive/_index.md) and verify actual delivery before counting current commitments. An ad group belongs to its own campaign.yaml.
3. Before approving allocations, reconcile the proposed spend with other active members and the actual shared budget, if any. Record the effective revisions and budget decision. Never infer actual spend from draft membership.

## Outputs
One Markdown record per real initiative and links in the generated catalog.

## Check
Run `python pipelines/google-ads/_tools/ads.py index` to check member references. A person verifies combined allocations against the agreed plan before any increase.
