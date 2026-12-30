# design - visuals for each day

One job: produce the visual a day record names. One folder per day: `day-NN/` with the source (SVG or Penpot file), the export (PNG, 1080x1920 for story/reel covers, 1080x1350 for feed, 1080x1080 square), and `prompt.md` if an image model was used.

## Inputs
- Working: `../ads/day-NN-*.md`
- Reference: `../../../company/brand.md` (navy #14385C, orange #DB5224, white), `../_shared/ad-rules.md`, `../toolkit/design-system.md`
- Fonts: IBM Plex Sans Arabic (in `fonts/`)

## Process
Arabic RTL, large type, one message per frame, logo small. No price badge on stories or reels (R7). No stock photo presented as Towering work. Render SVG to PNG with the command in `../toolkit/design-system.md`.

## Check
PNG exists at the path in the day record's `visual`; a reviewer looks at the PNG, not the SVG, for RTL, clipping and rules.
