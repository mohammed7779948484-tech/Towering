# Towering monthly ads 2027-01 - entry file

One month of prepared ad content for Towering Structure, 2026-12-31 to 2027-01-30: research, strategy, a 31-day calendar, scripts and captions, designed visuals and short videos. Prepare only: nothing here is published, scheduled or spent. Company facts come from the repo shelves (`../../company/`, `../../services/`), never copied.

## Where things live

| Folder | Holds |
|---|---|
| `_shared/` | factory: `ad-rules.md` (owner's rules, the offer, banned claims) and voice notes |
| `research/` | market, competitors, audience, Riyadh seasonality, platform trends, ad tactics, dated sources |
| `strategy/` | positioning, pillars, offers by date, channel plan |
| `toolkit/` | skills, tools and design libraries found, with what each is good for |
| `calendar/` | `plan.md` (the 31-day plan) and generated `_index.md` (status per day) |
| `ads/` | one record per day, `day-NN-YYYY-MM-DD.md`, copied from `_templates/day.md` |
| `design/` | visuals per day (`day-NN/`: SVG source, PNG export, prompts), Penpot files |
| `videos/` | Remotion project and rendered shorts |
| `_tools/` | `days.py` (check, index, count), `links.py` |

## Route by task

| If you need to | Go to | Stop at |
|---|---|---|
| know what was done and what's next | [routine-log.md](routine-log.md) | the last entry |
| know what the owner must decide before anything goes out | [owner-decisions.md](owner-decisions.md) | the row |
| know what an ad may say | [_shared/ad-rules.md](_shared/ad-rules.md) | the rule row |
| see the month at a glance | [calendar/_index.md](calendar/_index.md) | the day row |
| write or finish a day | [ads/CONTEXT.md](ads/CONTEXT.md) | `python -I _tools/days.py check` passes |
| make a visual | [design/CONTEXT.md](design/CONTEXT.md) | PNG on disk, linked from the day record |
| make a video | [videos/CONTEXT.md](videos/CONTEXT.md) | MP4 rendered, linked from the day record |
| change strategy or plan | [strategy/CONTEXT.md](strategy/CONTEXT.md) | `calendar/plan.md` updated |

## Rules

1. `_shared/ad-rules.md` wins over any brief, research note or trend.
2. Order: strategy + calendar, then days 1-10 complete, then 11-31.
3. Log every working session in `routine-log.md` with the count from `python -I _tools/days.py count`.
