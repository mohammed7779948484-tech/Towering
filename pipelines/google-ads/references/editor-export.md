# Local exports and browser handoff

From the project root use `python pipelines/google-ads/_tools/ads.py preview SLUG REV` to review draft copy at any time. The preview may contain provisional values. Read the preview and release files in `06_export/output/` under the selected revision. Edit the revision's campaign.yaml and regenerate it. Only the [export contract](../stages/06_export/CONTEXT.md) prepares the full release.

The default path uses Chrome. When Editor is requested for a **new** Search campaign, review [Google's CSV columns](https://support.google.com/google-ads/editor/answer/57747) and [import guidance](https://support.google.com/google-ads/editor/answer/56368). Download the current account first. Confirm the exact customer and resolve any duplicate name. Import into a local working copy in order. Check the mapping, compare counts and inspect every warning before posting.

| File | Contents |
|---|---|
| 01-campaign.csv | Search, Google Search network, daily budget, paused |
| 02-groups.csv | Group IDs as names, paused |
| 03-keywords.csv | Selected positive phrases and exact matches, paused |
| 04-ads.csv | One responsive search ad per group, final URL, headlines, descriptions, paused |

For a live edit use the approved delta and existing identifiers in Chrome. Importing a creation bundle over an existing name can modify existing objects. Complete all manual settings in release.md including negatives and their scope, assets, goal selection, geography, language, schedules and bidding. If a column is unavailable, resolve it manually and verify the effective value. The CSVs are optional and require an Editor preview. Activation of a campaign with paused children requires reviewing each child status. Never infer delivery from file creation.
