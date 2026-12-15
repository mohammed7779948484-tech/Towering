# Campaign records and decision states

Each stable slug has a service link in its CONTEXT.md. Each numbered rNNN revision owns one campaign.yaml. Stage artifacts and verdicts for 01–06 live in `revisions/{rev}/{stage}/output/` under the chosen campaign. Only stages 03 and 04 edit the shared definition during preparation. See the [blank definition](../_templates/revision/campaign.yaml) for field types and [search rules](search.md) for keyword and copy conventions.

| Owned by | Fields and decisions |
|---|---|
| 01 brief | Customer, offered scope, sales qualification and evidence |
| 02 research | keywords.csv, research.md and competitors.md with source, date, intent and shortlist |
| 03 design | Name, location, languages, currency, time zone, network, geo, AI Max, schedule, daily/monthly allocations, allowable CAC, fractional qualified and close rates, bidding, cap, primary/secondary goals, protected phrases, scoped negatives, group IDs, keywords and final URLs |
| 04 copy | Group headlines and descriptions, sitelinks, callouts, call and message settings, landing-page-review.md |
| 05 review | Checklist and local fingerprint. An owner signs approval.md for this revision only |
| 06 export | Reproducible preview, CSVs, handoff and check |
| 07 browser | Private deployment ledger with remote customer, campaign ID, observed state and time |
| 08–09 | Private dated audits and changes, linked to the deployed revision |

The design check binds all YAML fields except ad copy and assets. The copy check binds the full definition. Editing a checked input invalidates dependent decisions. Keep an approved revision intact and fork for changes. A review pass can coexist with pending or rejected approval. A valid approval can coexist with no export. An exported campaign can remain unsubmitted. Only an independent account observation establishes deployment state.

Use group records for a portfolio of campaigns. Keep individual ad groups inside the campaign definition. Confirm budget and sales capacity across the portfolio independently of a single campaign's validation.
