# videos - January 2027 shorts (12 films)

Twelve 9:16 shorts for Towering Structure, made with Remotion from flat drawings and kinetic Arabic type. Nothing here is published or uploaded. Rules: [../_shared/ad-rules.md](../_shared/ad-rules.md); scripts, captions and VO lines live in each day record under [../ads/](../ads/).

| Day | Record | MP4 | Cover | Length | Composition |
|---|---|---|---|---|---|
| 01 | [day-01-2026-12-31.md](../ads/day-01-2026-12-31.md) | `out/day-01-later-list.mp4` | `out/day-01-later-list-cover.png` | 22.0 s | `Day01-LaterList` |
| 03 | [day-03-2027-01-02.md](../ads/day-03-2027-01-02.md) | `out/day-03-ac-filter-heat.mp4` | `out/day-03-ac-filter-heat-cover.png` | 21.0 s | `Day03-ACFilterHeat` |
| 06 | [day-06-2027-01-05.md](../ads/day-06-2027-01-05.md) | `out/day-06-night-drip.mp4` | `out/day-06-night-drip-cover.png` | 20.0 s | `Day06-NightDrip` |
| 09 | [day-09-2027-01-08.md](../ads/day-09-2027-01-08.md) | `out/day-09-photo-report.mp4` | `out/day-09-photo-report-cover.png` | 21.0 s | `Day09-PhotoReport` |
| 11 | [day-11-2027-01-10.md](../ads/day-11-2027-01-10.md) | `out/day-11-heat-smell.mp4` | `out/day-11-heat-smell-cover.png` | 21.0 s | `Day11-HeatSmell` |
| 15 | [day-15-2027-01-14.md](../ads/day-15-2027-01-14.md) | `out/day-15-door-push.mp4` | `out/day-15-door-push-cover.png` | 21.5 s | `Day15-DoorPush` |
| 17 | [day-17-2027-01-16.md](../ads/day-17-2027-01-16.md) | `out/day-17-marble-shine.mp4` | `out/day-17-marble-shine-cover.png` | 21.0 s | `Day17-MarbleShine` |
| 20 | [day-20-2027-01-19.md](../ads/day-20-2027-01-19.md) | `out/day-20-photo-steps.mp4` | `out/day-20-photo-steps-cover.png` | 21.0 s | `Day20-PhotoSteps` |
| 22 | [day-22-2027-01-21.md](../ads/day-22-2027-01-21.md) | `out/day-22-ramadan-ready.mp4` | `out/day-22-ramadan-ready-cover.png` | 21.0 s | `Day22-RamadanReady` |
| 24 | [day-24-2027-01-23.md](../ads/day-24-2027-01-23.md) | `out/day-24-floor-glass.mp4` | `out/day-24-floor-glass-cover.png` | 21.0 s | `Day24-FloorGlass` |
| 27 | [day-27-2027-01-26.md](../ads/day-27-2027-01-26.md) | `out/day-27-kitchen-mixer.mp4` | `out/day-27-kitchen-mixer-cover.png` | 21.0 s | `Day27-KitchenMixer` |
| 29 | [day-29-2027-01-28.md](../ads/day-29-2027-01-28.md) | `out/day-29-wall-touch-up.mp4` | `out/day-29-wall-touch-up-cover.png` | 21.5 s | `Day29-WallTouchUp` |

All: 1080x1920, 30 fps, H.264 (yuv420p) + AAC. Text stays inside the 9:16 safe zone (keep clear: top 220, bottom 420, left 60, right 150; [../toolkit/design-system.md](../toolkit/design-system.md)). No price on any frame (R7). Visuals are drawings, labelled «المشاهد توضيحية» / «مثال توضيحي». Audio is an original pad synthesized in Python (and drip plinks on day 06), no music licence needed; the films work with sound off.

## Render

```bash
cd videos/remotion
npm ci                               # first time (or npm i)
python3 -I scripts/make_audio.py     # audio beds -> public/audio/ (render.sh runs it if missing)
bash render.sh                       # every MP4 + cover into ../out/ (days 11-29 audio: scripts/make_audio_b1.py, make_audio_b2.py)
bash render.sh 01                    # one day
npx remotion render Day01-LaterList ../out/day-01-later-list.mp4   # same thing, one composition
npx remotion studio                  # preview and edit
```

`remotion.config.ts` points Remotion at the Chrome Headless Shell in `/home/user/thirdparty/ms-playwright/` because this sandbox blocks browser downloads (see `../design/_render/setup.sh`). Override with `REMOTION_CHROME=/path/to/chrome`; on a normal machine, if that path doesn't exist, Remotion downloads its own browser.

## Layout of `remotion/`

| Path | What |
|---|---|
| `src/Root.tsx` | all twelve compositions |
| `src/days/DayNN.tsx` | one file per film: scenes as `<Sequence>`s with seconds in the code |
| `src/lib/` | brand tokens + font loading (`brand.ts`), easing (`anim.ts`), shared pieces (`ui.tsx`: background, safe area, word-by-word Arabic text, pill, check, end card), audio (`sound.tsx`) |
| `src/art/` | the drawings: tap with drips, split AC with filter/dust/wash, phone + chat bubbles + drawn "photos", toolbox, door, icons |
| `public/` | IBM Plex Sans Arabic (from `../design/fonts/`), logos (from `../design/brand/`), generated audio |
| `scripts/make_audio.py` | synthesizes `public/audio/day-NN.wav` |

Arabic text is animated by word, never by letter, inside `dir="rtl"` containers, so joining is kept (Remotion's Arabic guidance). Words wrapped in `*stars*` in a `<Words>` string turn orange.

## Licence note (owner to confirm)

Remotion is free for individuals and for companies of up to 3 people; a company with 4 or more people needs a Remotion Company License (remotion.pro). If Towering Structure has 4+ people and owns or runs this Remotion project, the owner should confirm the licence before using it in production. If a freelancer renders in-house and only hands over MP4s, the freelancer's own headcount is what counts. Details: [../toolkit/design-system.md](../toolkit/design-system.md), "Which library for what".
