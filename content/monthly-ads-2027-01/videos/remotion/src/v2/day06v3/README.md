# Day 06 v3: «تِك… تِك» (Tue 5 Jan 2027, winter-visit day)

Composition `Day06v3`, in its own root (`entry.ts` → `Root06.tsx`), so `src/Root.tsx` is untouched. 712 frames at 30 fps (23.733 s), 1080x1920. Fully drawn: «المشاهد توضيحية» on a dark chip bottom-left on every drawn shot, «محادثة توضيحية» on the phone beats, nothing on the end card.

v3 answers `videos/v2/day-06/critic-v2.md`. Sound is the v3 mix: `videos/v2/day-06/audio/v3/mix-v3.wav`, copied with its `timeline.json` to `public/v2/day-06v3/`. Every cut and action frame is read from that timeline (words by name, effects by cue).

## Cut list

| Time (s) | Frames | Shot | On screen |
|---|---|---|---|
| 0.00–2.07 | 0–62 | **S1 macro**: moonlit chrome single-lever mixer, a drop already falling on frame 0; one small ripple in the basin per drip (no frame-wide rings). Slow push-in. | «الحنفية تعدّ / معك الليل؟», «الليل؟» goes orange once |
| 2.07–3.67 | 62–110 | **S2**: pull out to the bathroom, track down the corridor into the bedroom | |
| 3.67–5.70 | 110–171 | **S3 bedroom**, lifted about 1.5 stops: bed, duvet turns on «وطار», then the nightstand: phone face up at ٢:١٤ and the glass trembling on the far drips. No black frames. | |
| 5.70–10.60 | 171–318 | **S4 the visit, a new framing** (mixer on the left third, tight on the bonnet, warm work light from the right as light only): the gloved hand lifts the lever off (6.00 s), a spanner and second hand on the hex bonnet nut, two turns (7.26 / 7.46 s), the bonnet goes, the worn limescaled cartridge is pulled out (8.05 s) and held up. No drop from here on. | the visit's three slots: «الخلاط اللي ينقّط ✓», «تصليحة ثانية؟», «وثالثة؟», pill «زيارة الشتاء» (no price) |
| 10.60–15.90 | 318–477 | **S5 chat** (screen only, 1:2.1): opens on «خلاط الحمّام ينقّط طول الليل» / «حيّاك، وش أنسب وقت لك؟», the technician's photo arrives (gloved blue-coated palm holding the old cartridge, the new one standing on a towel, flash falloff, slight tilt), it opens full width, «موافق» goes out | «القطعة… بكلمة منك» |
| 15.90–16.50 | 477–495 | **S6a**: closer and higher than S4: the new cartridge pushed home (16.03 s), lever back on (16.33 s) | |
| 16.50–17.00 | 495–510 | **S6b macro** on the dry aerator, check pops (16.62 s) | |
| 17.00–20.93 | 511–628 | **S7 the viewer's own move**: a phone held in a hand, thumb holds the mic, the waveform spikes orange on the two drips heard through the phone mic, the note is sent, the reply «وصلنا الصوت، وش أنسب وقت لك؟» | «صوت التنقيط يكفي» |
| 20.93–23.73 | 628–712 | **End card** (`EndCard06`): logo, «زيارة الشتاء», «أرسل صوت التنقيط **واتساب**», voice-note chip, 053 996 3335, «داخل مدينة الرياض», «نرد عربي وEnglish» | |

## Craft changes against v2

- Textures: `tools/make_textures.py` writes `public/v2/day-06v3/plaster.png`, `linen.png`, `grain.png` (seamless, procedural, no AI). Plaster on walls and floor, linen on duvet and towel, grain on chrome and the cartridge; limescale crust is an SVG turbulence filter.
- Exposure: night grade lifted; the bedroom and corridor read on a phone in daylight.
- No sonar rings, no star/mashrabiya pattern fills.
- The repair is the right one for a dripping single-lever mixer: lever off, bonnet nut off, cartridge out, approval, new cartridge in, lever on, dry spout.
- The gloved hand has fingers of different widths and lengths, a thumb, press shadows and grime on the knit.

## Render

```
npx remotion render src/v2/day06v3/entry.ts Day06v3 ../out/v2/day-06-v3.mp4 --codec=h264 --crf=18 --audio-codec=aac --audio-bitrate=192k --color-space=bt709 --concurrency=2
```
