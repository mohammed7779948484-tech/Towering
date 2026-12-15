# 08_daily-audit — Inspect a deployed campaign

## Inputs
- Working: `../../campaigns/{slug}/deployment.md` `../../campaigns/{slug}/revisions/{rev}/campaign.yaml` `../../campaigns/{slug}/post-launch/audits/{day}/daily.csv` `../../campaigns/{slug}/post-launch/audits/{day}/terms.csv` `../../campaigns/{slug}/post-launch/audits/{day}/proposed.txt` `../../campaigns/{slug}/post-launch/audits/{day}/observation.md`
- Reference: `../../references/monitoring.md`
- Reference: [search-term-miner](../../../../.claude/skills/towering-search-term-miner/SKILL.md)
- Reference: [change-detective](../../../../.claude/skills/towering-change-detective/SKILL.md)
- Reference: [conversion-lag-check](../../../../.claude/skills/towering-conversion-lag-check/SKILL.md)
- Reference: [budget-pacer](../../../../.claude/skills/towering-budget-pacer/SKILL.md)
- Reference: [weekly-client-report](../../../../.claude/skills/towering-weekly-client-report/SKILL.md)

Use the [record rules](../../campaigns/CONTEXT.md). Skip unrelated service cards, full export dumps and other revisions.

## Process
1. Use the ledger to select the observed campaign and revision. Initialize the dated audit folder before loading its files. Follow the read-only monitoring procedure for a complete account day. Confirm the displayed account and campaign identifiers.
2. Apply the lag, search terms, pacing and change skills as needed. Reconcile exports to totals. Keep unobserved lead counts blank.
3. Run monitor.py as documented. Inspect flagged exclusions, log incidents and write the Arabic daily decision. On a weekly request invoke the weekly skill.

## Outputs
`report.html`, `observation.md`, `check.md` in the dated audit folder.

## Check
The monitor writes the audit check. A passing run requires reconciled inputs and review notes, and clears no account changes. Report incomplete data explicitly.
