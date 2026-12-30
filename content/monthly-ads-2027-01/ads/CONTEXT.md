# ads - one record per day

One job: turn a calendar row into a ready ad: hook, script, caption, CTA, visual link, rules check.

## Inputs
- Working: the day's row in `../calendar/plan.md`
- Reference: `../_shared/ad-rules.md`, `../_shared/voice.md`, `../_templates/day.md`
- Contact links: `../../../company/contact-and-channels.md`

Do NOT load: other days' records (except to avoid repeating a hook), the prior campaign package.

## Process
1. Copy `../_templates/day.md` to `day-NN-YYYY-MM-DD.md`.
2. Write in Gulf (Najdi-leaning) Arabic, short lines. Price only in the caption or pinned comment.
3. Set `status` as work lands: scripted, captioned, designed (visual exists), done (reviewed).

## Check
`python -I _tools/days.py check` passes; `Rules check` filled by the reviewer.
