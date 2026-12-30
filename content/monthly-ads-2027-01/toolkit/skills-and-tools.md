# Skills and tools - what exists, what it does, cost, installed or not

Scan made 2026-12-30 by the toolkit scout. "Available" means the skill is already loaded for this team's sessions; nothing was installed as a plugin, connector or skill. Costs are as stated by the source on the scan date; check again before paying for anything.

## Skills already available to this team

| Skill | What it does for this month | Cost | Status | Recommendation |
|---|---|---|---|---|
| `anthropic-skills:ads` | plans and judges paid ads (Google, Meta, LinkedIn): channel, budget split, kill/keep, labels missing data | included | available | use for the channel plan and any paid-boost advice; we prepare only, no spend |
| `anthropic-skills:competitor-profiling` | dated competitor profiles, facts kept apart from inference | included | available | use in `research/` for Riyadh maintenance competitors (no names in ads) |
| `anthropic-skills:customer-research` | mines reviews, Reddit, quotes into JTBD, personas, phrase banks | included | available | use for audience notes and real customer phrasing |
| `anthropic-skills:marketing-plan` | full go-to-market plan, sequencing with a fixed team and budget | included | available | optional; the strategy folder needs less than a full plan |
| `anthropic-skills:product-marketing` | positioning / ICP context doc | included | available | use once for positioning, then `strategy/` links to it |
| `marketing:campaign-plan` | campaign brief, objectives, channels, timeline | included | available | use for `strategy/` and `calendar/plan.md` |
| `marketing:content-creation`, `marketing:draft-content` | drafts posts, scripts, captions per channel | included | available | use for day records; every draft then goes through `_shared/ad-rules.md` |
| `marketing:brand-review` | checks copy against brand voice and guidelines | included | available | use as the reviewer pass before a day leaves `draft` |
| `marketing:competitive-brief`, `marketing:performance-report` | competitor brief; performance report | included | available | brief: optional; report: only once there is real data (none this month) |
| `small-business:social-content-engine` | turns one idea into multi-platform social posts | included | available | good for repurposing one day's message into story/feed/square |
| `small-business:content-strategy` | content pillars and calendar strategy | included | available | use for pillars in `strategy/` |
| `small-business:brand-style`, `brand-voice:*` | brand style / voice guidelines and enforcement | included | available | optional; brand.md and `_shared/voice.md` already cover it |
| `small-business:ad-manager` | runs ads in ad accounts | included | available | do not use: it touches ad accounts (prepare-only month) |
| `small-business:canva-creator` | makes designs in Canva | included; needs Canva connector + account | available, Canva not connected | not needed; our renderer covers stills. Connecting Canva is the owner's call |
| `remotion:*` (best-practices, create, render, captions, fonts via docs, studio, license...) | build and render React videos | skill included; Remotion license see below | available | use for `videos/`: 9:16 shorts with Plex Arabic, captions |
| `cinetic:cinetic`, `cinetic:cinetic-studio` | directed motion films on a Remotion kit: pacing, kinetic type, score, review | included | available | use for the few hero shorts; heavier than plain Remotion |
| `anthropic-skills:astra-animation` | cinematic 3D product films | included | available | not a fit for a maintenance offer; skip |
| `dataviz` | charts | included | available | only if a post shows numbers |

Not available although named in some briefs: an `ad-creative` skill (the ads skill points to it, but it is not loaded here).

## Found by search, not installed

| Name | Kind | What it does | Cost / publisher | Recommendation |
|---|---|---|---|---|
| Social Media Skills | plugin, 106 skills | strategy, writing, video, design, publishing, analytics | community (directory-reviewed) | skip: overlaps what we have |
| Athenous Marketing Skills | plugin, 50 skills | marketing methods on pasted input | community | skip: overlap |
| Social Media & Scheduling - Automations.app | plugin, 10 skills | turns a URL into two weeks of posts, scheduling | partner (Poptin) | skip for now: scheduling is out of scope (prepare only) |
| Sentworth / Abency schedulers | plugins | schedule and publish to Instagram, TikTok, Facebook... | community, paid services | skip: they publish; owner's call later |
| Windsor.ai, Supermetrics | plugins | ads and social analytics | partner, paid | later, once ads run and data exists |
| Hyper Marketing | plugin + MCP | runs ads end to end | community | skip: touches ad accounts |
| Canva | connector | search, create, autofill, export Canva designs | needs a Canva account | optional, owner's call; would let the owner tweak our visuals in Canva |
| Figma | connector | read Figma designs for context | needs a Figma account | not needed |
| Moda - Slides and Designs | connector | editable Meta ads and motion graphics | needs an account | not needed |
| Subframe, Wonder | connectors | UI/web design canvases | accounts | not a fit |
| (own skill list) `icm-architect` | skill | ICM workspace design | available | already used for this workspace's structure |

Searches run: SearchSkills (content calendar, scheduling, ad creative, design, Instagram, TikTok), SearchPlugins (social media, content calendar, ad creative, design, video, marketing), SearchMcpRegistry (scheduling, calendar, design, Canva, Figma, video editing, ad creative). The registry search covers only part of the directory.

## Open-source and self-hostable tools

| Tool | What it does | License / cost | Status here | Recommendation |
|---|---|---|---|---|
| Playwright + Chromium | renders our HTML/CSS ads to PNG/SVG/PDF | Apache-2.0, free | **installed** (`design/_render/`) | the main still pipeline, see [design-system.md](design-system.md) |
| Penpot | design editor, Figma alternative | MPL-2.0, free self-host; free cloud plan | **ran locally**, file exported | optional editor for hand tweaks, see [penpot.md](penpot.md) |
| Remotion | React video rendering | free for individuals and teams up to 3; Company License for 4+ (remotion.dev) | skill available; npm package per `videos/` | use for shorts; owner confirms license case (see design-system.md) |
| resvg-js, Satori | SVG to PNG; HTML-subset to SVG | MPL-2.0 / MPL-2.0, free | not installed | fallbacks only |
| poppler `pdftocairo` | PDF to SVG with outlined glyphs | GPL, free | present on the machine | used by `render.mjs --svg` |
| Postiz | social scheduling and analytics, 30+ networks | AGPL-3.0, self-host free; hosted plans paid | not installed | when the owner wants scheduling: strongest open-source option; needs the owner's platform logins, so it is the owner's step |
| Mixpost | social scheduling, self-hosted | AGPL-3.0 (per openalternative.co; it also sells Pro licences) | not installed | alternative to Postiz |
| Canva alternatives: Penpot (above), Photopea (web, free with ads), Polotno Studio (web, free tier) | template-based design editing | free tiers | not installed | Penpot is enough; the others only if the owner prefers a Canva-like editor |

Sources for licenses and figures not from Context7: [openalternative.co Mixpost vs Postiz](https://openalternative.co/compare/mixpost/vs/postiz), [Remotion license FAQ](https://www.remotion.dev/docs/license/faq) (via Context7), [adaptlypost safe zones 2026](https://adaptlypost.com/blog/social-media-safe-zones-2026-complete-guide). Photopea and Polotno details are from memory, not checked today.
