# Deployment ledger
Append a timestamped entry after every browser action or reconciliation. Keep prior entries.

For final reconciliation, append an eight-cell Markdown table row as the last nonempty line. Use an ISO 8601 timestamp with offset, the observed account, numeric campaign ID, deployed revision followed by its fingerprint, decision reference, before → observed state, policy status and evidence. Use the canonical observed state ended or removed only when verified. Record paused, enabled or unknown literally when applicable. Avoid extra pipe characters within cells. Do not edit an earlier observation to simulate a new one.

| Observed at + zone | Account ID | Campaign ID | Revision and fingerprint | Authorization reference | Before → observed | Serving / policy | Evidence and next action |
|---|---|---|---|---|---|---|---|
