# Day 01 v5: v4 with a new opening

Composition `Day01v5`, registered only in its own entry `src/v2/day01v5/entry.ts` (not in `src/Root.tsx`). 25.0 s, 750 frames at 30 fps, 1080x1920. Same VO, music and sound files as v4. Everything after 5.73 s is v4 unchanged except the camera photo (see below).

## What changed from v4

Producer rule: something moves and the point is clear in the first second; no shot is used twice in one film.

| | v4 | v5 |
|---|---|---|
| 0.00–5.73 | H01 door at half speed (0–2.73), then the mixer still (2.73–5.73) | **the mixer still only**, from frame 0 to the cut on «زيارة» |
| spray bottle under the spout | in frame | removed: filled with the backsplash marble and ledge from beside it (OpenCV seamless clone, `recipe/clean-mixer.py`), then kept under the shallow-focus blur layer; only the mixer silhouette (`mixer-focus-mask.png`) is sharp |
| motion | slow push, nothing else | faster push from frame 0 (1.04 → 1.26, fast start, easing out), rack-focus settle in frames 0–15 (wall sharp → spout sharp, one small hunt) |
| the drip | heard only | a **drawn** drop on the graphic layer (flat fill, navy outline, white highlight, same style as the «بعدين» note) forms at the spout tip and falls 7 frames before each drip sound; a drawn splash ring and three flicked droplets on the ledge at the bottom of the frame |
| label | none on this shot | «المشاهد توضيحية» (the drop is drawn on a real photo) |
| headline | «آخر يوم في ٢٠٢٦» on the door, «وللحين تنقّط؟» from the cut at 2.73 | «آخر يوم في ٢٠٢٦» from frame 0, out at 1.73 s; «وللحين تنقّط؟» in on «وللحين» (1.97 s); orange sweep on «تنقّط» at 4.69 s; the note lifts on «بعدين» (4.31 s) |
| H01 door | 0–2.73 (half speed) and 5.73–6.73 | **once**: 5.73–6.73, the payoff on «زيارة» |
| phone camera / sent photo | `camera-ac.jpg` = home47 17.45 s, a frame of H09, which is also the AC-spray shot at 11.10 s | `camera-ac-h02.jpg` = home47 3.4 s (H02, the closed wall split, no person, maker's badge inpainted out). H02 is used nowhere else |

Drip sounds (impact frames): 8 (0.27 s, -8 dB), 87 (2.89 s, on «الحنفية», -11 dB), 141 (4.69 s, on «تنقّط», -8 dB), 172 (the cut, -7 dB, rate 0.85: the fourth drop is seen falling and the cut takes its landing).

## Assets (`public/v2/day-01/v5/`)

- `macro-mixer-clean.jpg`: v4's `macro-mixer.jpg` with the bottle removed (red cap pixels inpainted, then two seamless clones: marble from 482 px to the right, ledge from 272 px to the left). Recipe `recipe/clean-mixer.py`.
- `mixer-focus-mask.png`: alpha mask of the mixer for the sharp layer. Recipe `recipe/mixer-mask-and-ac.py`.
- `camera-ac-h02.jpg`: the camera frame and the sent photo. Recipe `recipe/mixer-mask-and-ac.py`.

No AI image or video generation; no new ElevenLabs calls.

## Render

```
npx remotion render src/v2/day01v5/entry.ts Day01v5 ../out/v2/day-01-v5.mp4 --codec=h264 --crf=18 --audio-codec=aac --audio-bitrate=192k --color-space=bt709 --concurrency=4
npx remotion still src/v2/day01v5/entry.ts Day01v5 ../out/v2/day-01-v5-cover.png --frame=30
```

Render 1 (2026-12-30, MASTER_DB -0.8): -14.0 LUFS integrated, true peak -1.8 dBTP, LRA 4.1 LU.
