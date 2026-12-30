# Day 01 v4: real open, real mixer macro, phone close

Composition `Day01v4` (registered in `src/Root.tsx`). It is 25.0 s long: 750 frames at 30 fps, 1080x1920.

It fixes v3 against `videos/v2/day-01/critic-v3.md`. Revision 2 (2026-12-30): the drawn macro became the real mixer, the camera frames an AC, and the chat opens full. It uses the same v2 voice-over, music and sound files (`public/v2/day-01/`). Day01v2 and Day01v3 are untouched. v4 imports only the shared libraries in `src/v2/lib/`; it imports nothing from `day01/` or `day01v3/`.

## Cut list

Every cut is read from the word times in `timeline.json`.

| Time (s) | Shot | Type on screen |
|---|---|---|
| 0.00–2.73 | **Real:** H01 night front door. Source 0–1.42 s, retimed to half speed. | «آخر يوم في ٢٠٢٦» (navy on the cream wall) |
| 2.73–5.73 | **Real:** the kitchen mixer still (site32 S03, src 12.43 s, no person), full frame: slow push-in on the spout, gentle depth of field and parallax, warm grade. The «بعدين» note is stuck on the neck and its corner lifts on «بعدين». The drip is heard only, never drawn: first drip on «تنقّط», the second drip is the cut. | «وللحين تنقّط؟» (orange sweep on «تنقّط» at 4.69 s) |
| 5.73–6.73 | **Real:** H01 at real speed, the crew steps in. | «زيارة وحدة» |
| 6.73–8.53 | **Real:** H03 sofa pulled out | the «بعدين» note slaps on with «قائمة» |
| 8.53–10.10 | **Real:** toolbox (S01, from the day-01 folder), framed low at 1.8x so no face shows | chip «٣ إصلاحات صغيرة» |
| 10.10–11.10 | **Real:** H07 cover bag | chip «غسيل لين ٤ مكيفات» |
| 11.10–12.23 | **Real:** H09 spray | |
| 12.23–13.30 | **Real:** A01 under-sink trap, one inset at 620 px wide, from y 300 to 902, over its own blur | chip «السباكة» |
| 13.30–14.37 | **Real:** H16 water heater | chip «السخان». A marker line strikes through «بعدين». |
| 14.37–21.27 | Phone screen (labelled «محادثة توضيحية»): the chat opens already 3 bubbles in (district «حيّنا الياسمين», «أرسلت لكم الصور»), then the list, the reply, the part photo and «موافق»; then the camera frames a real AC in its wash bag (H09), then the photo is sent | «نتفق أول» → «القطع بموافقتك المكتوبة» → «صورة وحدة تكفي» |
| 21.27–22.00 | **Real:** H17 crew leaving at night. The navy door leaf closes over it. | |
| 22.00–25.00 | End card | |

## Files

| File | What it holds |
|---|---|
| `shots.ts` | Slot to clip, in point, footage-log id and grade. Each slot has a white-balance gain and an exposure trim, then one shared house grade. |
| `Real.tsx` | Plays a graded real clip. The white balance is an SVG `feColorMatrix` referenced from the CSS filter chain. |
| `RealMacro.tsx` | S1: the real mixer still with the «بعدين» note on its neck, push-in, depth of field, warm grade. |
| `Macro.tsx` | The old drawn tap macro (read as a CCTV camera). It is no longer used; it is kept for reference. |
| `PhoneScreen.tsx` | Chat → camera viewfinder → photo flies into the chat. |
| `EndCardV4.tsx` | End card. Flat navy with no glow. The logo is built from the complete mark only. |
| `Day01v4.tsx` | Cut list, type, list chips, the corner mark, the trap inset and the sound. |

## Assets (`public/v2/day-01/v4/`)

- **`door-open-halfspeed.mp4`**: home47-orig 0–1.45 s, slowed with `setpts=2*PTS,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1` (motion-compensated interpolation, not generated), then x264 CRF 14.
- **`chat-part-trap.jpg`**: a 360x270 crop at (590, 985) of `videos/v2/footage/stills/S03-13.0.jpg`. It shows the trap and gloved hands, no face.
- **`macro-mixer.jpg`**: site32-orig at 12.43 s (the sharpest S03 frame on the mixer), a 450x800 crop at (540, 0), lanczos to 1080x1920. It shows the mixer, the bottle and the counter, no person.
- **`camera-ac.jpg`**: home47-orig at 17.45 s (H09), a 480x500 crop at (470, 480). It shows the wall-split coil in its wash bag. There is no face, and the unit's wiring is cropped out. It is used in the camera and in the sent-photo bubble.
- **`camera-mixer.jpg`**: the old camera frame. It is no longer used.
- **`monogram-white.png`**: a copy of `design/brand/towering-monogram-on-navy.png`, used as the corner mark.
- **`sfx/`**: two sounds from ElevenLabs `eleven_text_to_sound_v3`, flow `pRTi0cEKmk6v4uoZQfcG`, 2 takes each, 8 credits in total.
  - `shutter.wav`, from generation `nrWc63uG…`
  - `marker-strike.wav`, from generation `MOCAd4Fu…`

  The raw mp3s are kept next to them.

## Render

```
npx remotion render Day01v4 ../out/v2/day-01-v4.mp4 --crf=18 --audio-bitrate=192k --color-space=bt709 --concurrency=4
npx remotion still Day01v4 ../out/v2/day-01-v4-cover.png --frame=30
```

Re-measure loudness with `ffmpeg -i ../out/v2/day-01-v4.mp4 -af ebur128=peak=true -f null -` and adjust `MASTER_DB` if needed. The target is about -14 LUFS with a true peak of -1 dBTP or lower.
