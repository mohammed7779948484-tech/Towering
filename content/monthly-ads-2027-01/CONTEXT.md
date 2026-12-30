# How this workspace runs - stages, shelves and checks

Form: a short pipeline (research, strategy, calendar) feeding a Record library of 31 day records, each with its visual. One agent can walk it; several can work days in parallel because each day is its own file and folder.

| Step | Folder | Reads | Writes | Check |
|---|---|---|---|---|
| 1 research | `research/` | repo shelves, prior campaign package, web | dated notes | every claim has a source and date |
| 2 strategy | `strategy/` | `research/`, `_shared/ad-rules.md` | positioning, pillars, offers, channels | rules check by reviewer |
| 3 calendar | `calendar/` | `strategy/` | `plan.md` (31 rows) | 31 rows, offer only on days 1-8 |
| 4 day records | `ads/` | `calendar/plan.md`, `_shared/` | `day-NN-*.md` | `python -I _tools/days.py check` |
| 5 visuals | `design/`, `videos/` | the day record | PNG/MP4 + source | file exists, record links it, rules re-read on the image |
| 6 review | `ads/` | records + visuals | `Rules check` section filled | reviewer pass |

Factory (stable): `_shared/`, `_templates/`, `_tools/`. Product (grows): everything else.
Generated, never hand-edited: `calendar/_index.md` (run `python -I _tools/days.py index`).
Prior work this builds on, read not copied: branch `campaigns/riyadh-249-acquisition` (research, phrase bank, creative rounds) and the Google Ads plan on `campaigns/riyadh-winter249-google-ads`.
