# Day 01 v3: real footage edit

Composition `Day01v3` (registered in `src/Root.tsx`). It is 25.0 s long: 750 frames at 30 fps, 1080x1920.

It uses the v2 voice-over, music and SFX (`public/v2/day-01/`). The drawn hook comes from v2 and is imported from `../day01/*`, so Day01v2 itself is unchanged. From «زيارة» onward the film is real Towering footage with motion graphics on top.

## Files

| File | What it holds |
|---|---|
| `shots.ts` | Maps each slot to a clip, its in point and its grade. Change this file to swap clips. |
| `Real.tsx` | Plays a graded real clip in a slot: house grade, slow push and an optional freeze-hold. |
| `Day01v3.tsx` | The cut list (built from VO anchors in `timeline.json`), the hook, overlays, chat, sound and end card. |
| `SwooshIn.tsx` | An orange swoosh lead-in drawn over the shared EndCard's first frames. |

## Assets

- **Footage** is in `public/v2/day-01/footage/`. The clips are cut from `/mnt/project-files/towering-monthly/tiktok-source/` with:

  `ffmpeg -ss IN -to OUT -i SRC -an -c:v libx264 -preset slow -crf 14 -g 10 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709`

  To use a better original, either:
  - re-cut it to the same name; or
  - point `file` and `fileStartSrc` at the new file in `shots.ts`.
- **New SFX** are in `public/v2/day-01/v3-sfx/`, made with ElevenLabs `eleven_text_to_sound_v3` (flow `0SARRD8bbPn5nXyeTqgQ`):
  - `spray-hiss.wav`: generation `8r5R2hlu…`
  - `door-close.wav`: generation `jJV0c8K8…`

  The raw mp3s are kept next to them.

## Render

```
npx remotion render Day01v3 ../out/v2/day-01-v3.mp4 --crf=18 --audio-bitrate=192k --color-space=bt709 --concurrency=4
npx remotion still Day01v3 ../out/v2/day-01-v3-cover.png --frame=196
```

The render measured **-14.1 LUFS** integrated with a true peak of **-2.2 dBTP** (ffmpeg ebur128). If the mix changes, re-measure and adjust `MASTER_DB`.
