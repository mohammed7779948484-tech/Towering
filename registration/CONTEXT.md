---
type: contract
description: "Contract for the CR activities shelf."
last_verified: 2026-12-14
---

# registration - commercial-registration activities shelf

One job: hold the company's registered CR activities verbatim and show which ones map to confirmed services.

## Inputs
- Reference (every run): `activities.md` (the 68 codes, verbatim Arabic names, working translations)
- Reference (every run): `commercial-registration.md` (what the CR evidence is, reading order, gaps)
- Working (generated): `_activity-coverage.md` (code -> services; rebuilt from service records)

Do NOT load: service records to answer a code question; the coverage file already lists them.

## Process (when the CR changes or a new screenshot or certificate arrives)
1. Record the new source in `../sources/register.md` (key, file name, SHA-256, date) without committing the file.
2. Add, change or remove rows in `activities.md` exactly as the source writes them; never edit an Arabic name for spelling.
3. Update the count line at the bottom of `activities.md` and any facts in `commercial-registration.md`.
4. Run `python _tools/services.py index`, then `python _tools/services.py check`.
5. Log the change in `../_meta/log.md`.

## Outputs
- `activities.md`, `commercial-registration.md` (hand-maintained); `_activity-coverage.md` (generated, never hand-edited).

## Check
A person compares every changed row against the original screenshot or certificate, code digit by digit, and `python _tools/services.py check` prints PASS.
