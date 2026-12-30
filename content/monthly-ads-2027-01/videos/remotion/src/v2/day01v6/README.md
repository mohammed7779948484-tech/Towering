# Day 01 v6: v5 with a better opening

Composition `Day01v6`, registered only in its own entry `src/v2/day01v6/entry.ts` (not in `src/Root.tsx`). 25.0 s, 750 frames at 30 fps, 1080x1920. Same VO, music and sound files as v5. Everything from the cut to the door (frame 172, «زيارة») on is v5 unchanged. The only sound change is where the paper note sound sits.

## What changed from v5 (0 to 5.73 s, `RealMacro.tsx`)

| | v5 | v6 |
|---|---|---|
| shots | one mixer framing, 0 to 172 | **A** 0–58: extreme close-up on the spout tip (scale 2.55 → 2.75 of the still, handheld drift, slight focus breathing); **B** 58–172 (cut on «وللحين» 1.99 s, 2 frames early): the v5 mixer framing with a short push-in (1.10 → 1.30, fast start, easing out) and a 5-frame focus settle on the cut |
| close-up plate | none | `public/v2/day-01/v6/macro-tip.jpg`: a 460x818 crop of the cleaned still at (180, 760), denoised, Lanczos-upscaled to 1080x1920, gentle unsharp mask; `macro-tip-mask.png` is the same crop of the focus mask. Recipe `recipe/macro-tip.py`. No AI |
| the drop | flat cartoon icon, navy outline | a shaded **lens**: inside its outline the plate behind it, inverted and minified (fisheye, x -2.7 / y -2.5), soft fresnel edge darkening (no stroke), a thin bright rim strongest at the bottom, a soft caustic at the lower left, one small specular highlight from the warm light at the upper right, a faint contact shadow; graded with the plate (`WARM`) and blurred to its softness (1.7 px in A, 0.9 px in B) |
| drip motion | grow, stretch, fall | grows on the aerator (radius ~ cube root of time), necks and stretches in the last 6 frames, leaves a residue that recoils, falls under gravity as a near-sphere with one wobble and a vertical 180-degree-shutter smear (capsule plus vertical blur, opacity falling with smear length) |
| landing | two navy rings, three cartoon droplets | a 4-frame crown, six beads thrown off it (shutter-smeared), a fading wet ring, and a wet spot that stays on the ledge and grows a little per drip; blurred like the out-of-focus ledge |
| «بعدين» note | on the neck from frame 0, corner lifts on «بعدين» | appears only in shot B: thrown onto the neck in 5 frames, **lands on frame 130** («بعدين» 4.31 s), squash-bounce, then the corner curls once |
| note sound | `note-peel` at «بعدين» −22 dB, rate 1.25 | `note-peel` onset on the landing frame 130 (lead 3), −15 dB, rate 0.95 |
| headline | «آخر يوم في ٢٠٢٦» out at 52 | out at 51, gone by the cut at 58; «وللحين تنقّط؟» in on 59, orange sweep on «تنقّط» 141 (unchanged) |

Drip impact frames unchanged: 8 (off screen in the close-up: heard, and its wet spot is on the ledge in shot B), 87 («الحنفية»), 141 («تنقّط»), 172 (the cut takes its landing). «المشاهد توضيحية» stays on both shots. The door shot H01 is still used once (5.73–6.73 s); no flash-cut of it was added.

## Render

```
npx remotion render src/v2/day01v6/entry.ts Day01v6 ../out/v2/day-01-v6.mp4 --codec=h264 --crf=18 --audio-codec=aac --audio-bitrate=192k --color-space=bt709 --concurrency=4
npx remotion still src/v2/day01v6/entry.ts Day01v6 ../out/v2/day-01-v6-cover.png --frame=30
```
