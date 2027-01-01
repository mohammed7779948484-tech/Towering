# campaigns/ - advertising productions, one folder per campaign

A campaign folder is a self-contained production project: script, scene files, sound, review evidence and render scripts. It reads company facts from `company/` and `services/`, and never becomes a source for them.

| Campaign | What it is | Start at | State |
|---|---|---|---|
| `damak-jay/` | «دامك جاي»: 55.3 s vertical commercial for the 249 SAR maintenance visit | [damak-jay/CLAUDE.md](damak-jay/CLAUDE.md) | Creative, type and sound locked. Storyboard video with final sound included. Full render pending on the owner's Windows PC |

## Rules

1. The offer in a campaign (price, limits, guarantee) is a promotion given by the owner for that campaign. It is not a company-wide price or a confirmed service scope, so do not copy it into `services/`.
2. The logo is used exactly as published. Images are allowed inside a campaign folder through that folder's own `.gitignore`; everywhere else the root rule still holds.
3. No keys, no personal data, no rendered frame sequences and no downloaded programs in Git.
