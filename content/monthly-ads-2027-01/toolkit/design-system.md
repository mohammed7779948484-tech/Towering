# Design system - tokens, fonts, safe zones, render commands, libraries

The one home for how a Towering ad visual is built and exported this month. Brand facts come from [../../../company/brand.md](../../../company/brand.md); ad wording rules from [../_shared/ad-rules.md](../_shared/ad-rules.md). Written 2026-12-30.

## Brand tokens

Defined once in [../design/_render/templates/brand.css](../design/_render/templates/brand.css) and injected into every page by the renderer.

| Token | Value | Use |
|---|---|---|
| `--navy` | `#14385C` | primary background, headings on white |
| `--navy-deep` / `--navy-soft` | `#0C2440` / `#1E4A75` | gradient ends on navy stories |
| `--orange` | `#DB5224` | one accent per frame: pill, number tag, key word, arc |
| `--orange-soft` | `#F3B79F` | kicker text on navy |
| `--white`, `--mist` | `#FFFFFF`, `#EEF2F6` | backgrounds, note boxes |
| `--ink`, `--muted` | `#0F2238`, `#5A6B7D` | body text on white |

Navy and orange were sampled from a compressed logo JPEG (brand.md): confirm the official values with the owner before final production.

## Logo files (`../design/brand/`)

| File | Use | Origin |
|---|---|---|
| `towering-logo-official-color.png` | master, 1000x1000, transparent | copied from branch `claude/film-on-this-day` (`films/on-this-day/brand/`) |
| `towering-logo-official-white.png` | all-white logo for photos/dark | copied from branch `claude/damak-jay-commercial` (`campaigns/damak-jay/assets/logo/`) |
| `towering-logo-color-cropped.png` | colour logo cropped to its ink, for white layouts | derived from the master |
| `towering-logo-on-navy.png`, `towering-monogram-on-navy.png` | navy bars turned white, orange swoosh kept, as brand.md describes the dark version | derived from the master (a recolour, not an official file) |
| `towering-monogram-color.png` | monogram only, small corner mark | derived from the master |

Logo small: 84-110 px tall on a 1080-wide canvas. In templates, write `{{BRAND}}/file.png`; the renderer fills `{{BRAND}}` with this folder from anywhere.

## Type

IBM Plex Sans Arabic (`../design/fonts/`: Regular 400, Medium 500, SemiBold 600, Bold 700). The renderer injects the `@font-face` rules and refuses to call a frame clean until every weight has loaded. It covers Latin too, so `towering.sa` and English CTAs use the same family.

| Role | Size on 1080 width | Weight | Line height |
|---|---|---|---|
| display (story headline) | 116 px | 700 | 1.3 |
| h1 (feed title, tip) | 84-92 px | 700 | 1.25-1.4 |
| h2 / item title | 50-64 px | 700 | 1.3 |
| body | 36-42 px | 400-500 | 1.5-1.6 |
| small / pill / CTA | 30-32 px | 600 | 1.2 |
| micro / footer | 26 px | 500 | 1.3 |

Rules: no `letter-spacing` on Arabic (breaks joining). Avoid Arabic-Indic zero ٠ as a leading digit (it reads as a dot): write ٣ not ٠٣. Give headlines a `max-height` and `data-fit`: the renderer shrinks the font until it fits, measuring line boxes, because Plex Arabic ascenders and descenders reach past a tight line-height. Do not put `overflow:hidden` on text: it clips Arabic descenders.

## Layout grid

- 1080-wide canvas, 60 px outer margin, 32 px gap, 12-col mental grid (90 px columns).
- RTL: text starts at the right edge of the safe area; logo top-right on stories, bottom-left on feed/square.
- One message per frame; at most one orange accent group.

## Safe zones (keep text and logo inside)

| Format | Canvas | Keep clear (px) | Why |
|---|---|---|---|
| Story / Reel / TikTok / Shorts / Snap | 1080x1920 | top 220, bottom 420, left 60, right 150 | union of platform overlays plus margin |
| Feed 4:5 | 1080x1350 | 60 each side | crop and rounding |
| Square 1:1 | 1080x1080 | 60 each side | crop and rounding |

Published per-platform figures for 1080x1920 (adaptlypost.com 2026 guide, read 2026-12-30): TikTok top 108, bottom 320, left 60, right 120; Instagram Reels top 210, bottom 310, right 84; YouTube Shorts top 120, bottom 300, right 96; Facebook Reels top 100, bottom 300; Stories top 100, bottom 200 (about 300 px everywhere if stickers are used). Snapchat was not covered, so the 9:16 zone above is wider than any single platform. The right-hand column matters most for RTL: right-aligned Arabic runs into TikTok's like/comment buttons. Render with `--guides` to get a `-guides.png` with these zones drawn in red.

## Render commands

Run from the workspace root (`content/monthly-ads-2027-01/`). First time in a fresh session: `bash design/_render/setup.sh` (npm install, plus a Chromium copied from Microsoft's official Playwright image because this environment blocks Playwright's own download host).

```bash
# one file
node design/_render/render.mjs design/day-03/story.html design/day-03/story.png 1080 1920
# fill {{placeholders}} from JSON
node design/_render/render.mjs design/day-03/story.html design/day-03/story.png 1080 1920 --data design/day-03/story.json
# a whole folder: every *.html/*.svg, size from <meta name="render-size" content="1080x1920[,1080x1350]">,
# <name>.json beside <name>.html is used as data, files starting with _ are skipped
node design/_render/render.mjs --batch design/day-03
node design/_render/render.mjs --batch design/_render/templates --out design/_render/samples --guides
# extras: --guides (safe-zone overlay copy), --svg (vector SVG, text outlined), --pdf, --strict (exit 1 on overflow), --scale 2
```

Each line prints `ok` or `WARN ...` (font weight not loaded, text outside the canvas, text clipped). A reviewer still looks at the PNG.

## Templates (`../design/_render/templates/`)

| Template | Size | What it is | Rules it carries |
|---|---|---|---|
| `story-9x16.html` + `.json` | 1080x1920 | text on navy, orange pill + orange second line, decorative tower bars and arc | no price badge (R7); CTA may say Arabic and English (R8) |
| `feed-4x5.html` + `.json` | 1080x1350 | offer-scope card: navy header, three numbered rows, note box, two chips, logo | no price; only on days 1-8 when it shows the winter visit (R3); «متاح التقسيط» is the only installment wording (R2) |
| `tip-1x1.html` + `.json` | 1080x1080 | square tip card on mist with white card, orange side bar | one tip, short reason |

To make a day's visual: copy a template and its JSON into `design/day-NN/`, edit the JSON (and the HTML only if the layout changes), run the batch command on that folder. Rendered samples: `../design/_render/samples/`.

## Which library for what

Docs checked with Context7 on 2026-12-30 unless marked.

| Need | Use | Notes |
|---|---|---|
| Still ads (PNG) | Playwright + Chromium (in place) | Full browser text shaping, so Arabic joins and RTL are exactly as in Chrome. `page.screenshot` at the viewport size. |
| Vector source (SVG/PDF) for Penpot, print or edits | the same renderer, `--svg` / `--pdf` | Chrome `page.pdf` then `pdftocairo -svg`; glyphs become paths, so the SVG needs no font. |
| Short videos (Reels/TikTok 9:16) | Remotion (`remotion`, `@remotion/fonts`, `@remotion/cli`) | React compositions rendered by headless Chrome, so Arabic shapes like the stills. Load Plex with `loadFont({family, url: staticFile(...), weight})` from `@remotion/fonts`; it blocks the render until loaded. Skills on this team: `remotion:*`, `cinetic:*`. **License:** free for individuals and organisations of up to 3 people; companies with 4+ need a Company License. A freelancer who runs Remotion in-house and delivers only MP4s is the only user; if the client owns or runs the Remotion code, both headcounts count. The Remotion project in this repo (`videos/`) belongs to Towering's repo: the owner should confirm which case applies before production. |
| Server-side card images without a browser | Satori (+ resvg-js to PNG) | Now shapes Arabic with HarfBuzz and lays `direction: rtl` lines from the right, but its bidi is simplified (no `unicodeBidi`, no reordering with inline elements) and it is not full CSS. Not needed while Playwright works; keep as a fallback for an edge/serverless renderer. |
| SVG to PNG in Node | resvg-js (`@resvg/resvg-js`) | `new Resvg(svg, {fitTo:{mode:'width',value:1080}, font:{fontFiles:[...], loadSystemFonts:false}}).render().asPng()`. Fast and browser-free; good for our outlined SVGs. |
| Animated icons, logo stings | lottie-web (or `@remotion/lottie` inside Remotion) | `goToAndStop(frame, true)` gives frame-exact stills for rendering. Text layers: one style per box, many paragraph settings unsupported, so keep Arabic text out of Lottie and set it in HTML/Remotion. |
| Timeline animation in plain HTML | GSAP | `tl.pause(t)` / `tl.seek(t)` jump the playhead for frame-by-frame capture with Playwright. Use only if a design needs it; Remotion's own `interpolate`/`spring` cover our shorts. |
| Motion (framer-motion), Rive | not needed (not checked with Context7) | Motion is for interactive web UI; Rive needs its editor and runtime. Neither adds anything to stills or Remotion shorts here. |
| Editable design files | Penpot, self-hosted | see [penpot.md](penpot.md). |
