# Day 06 v2: «تِك… تِك» (Tue 5 Jan 2027, winter-visit day)

Composition `Day06v2`, registered in its own root (`entry.ts` → `Root06.tsx`) so it renders without touching `src/Root.tsx`. It is 23.733 s long: 712 frames at 30 fps, 1080x1920. It is a drawn night film with no real footage, so it carries «المشاهد توضيحية» for the whole film, and the chat carries «محادثة توضيحية».

**The idea:** each drip is a sound ring. The rings roll out of the bathroom, down the dark corridor and reach the nightstand, where the glass of water trembles on each far drip and the phone wakes at ٢:١٤. On the fix, the last rings collapse back into the spout and the hanging drop is drawn back up, so the room goes still. Later the same drip comes back only as two spikes in the voice-note waveform.

## Cut list

Every frame is read from `public/v2/day-06/timeline.json` (a copy of `videos/v2/day-06/audio/timeline.json`). No frame is hard-coded in seconds.

| Time (s) | Frames | Shot | On screen |
|---|---|---|---|
| 0.00–2.07 | 0–62 | **S1 macro**: a moonlit single-lever chrome basin mixer, about 40 % of the frame height, with mashrabiya moonlight behind it in soft focus. On frame 0 a drop is already falling; it hits at f 2, and the ripple and sound ring start at the hit. More drops at f 23 and f 45 (the hook drips). Slow push-in from 1.6 to 1.7. | «الحنفية تعدّ / معك الليل؟», with «الليل؟» sweeping orange on drip 2. The VO doesn't say these words. |
| 2.07–3.67 | 62–110 | **S2 the ring travels**: on the first whispered «تِك» the camera pulls out of the macro to the whole bathroom, then tracks right, past the wall cut and a soft door jamb, down the corridor (dallah on the console, framed sadu weave, moonlight stripes) and into the bedroom. The rings from drips 4 and 5 overtake the camera. | none |
| 3.67–5.33 | 110–160 | **S3 bedroom**: the wide bed under the mashrabiya window. The phone wakes on the nightstand (f 116), and the duvet turns over on «وطار» (f 121). Nobody is shown. Then a push to the nightstand: the phone face up at ٢:١٤ and the glass, whose water trembles and ripples as each ring arrives (f 112 / 134 / 156, the far drips). | ٢:١٤ on the lock screen (set type) |
| 5.33–5.70 | 160–171 | Whip back left through the house, with motion blur. | |
| 5.70–10.60 | 171–318 | **S4 the fix**: a medium shot of the mixer in warm work light. That is light only, with no fixture or cable. A gloved hand turns a spanner on the bonnet nut twice (the wrench sound), and the spanner leaves. The lever clicks down on the mixer-handle sound (f 209). The hanging drop is drawn back up and the echo rings collapse into the spout. From here on no drop falls. | f 228: the visit's three slots appear. «الخلاط اللي ينقّط» is ticked; «تصليحة ثانية؟» and «وثالثة؟» are dashed. The «زيارة الشتاء» pill (no price) appears on «بزيارة». At f 312 a check pops on the dry spout (the tick sound). |
| 10.60–17.07 | 318–512 | **S5 phone** (screen only, night theme, «محادثة توضيحية»). The phone rises over the bathroom, and the house behind it goes to deep blur and slides to the corridor. The chat opens a few bubbles in: «أمس» «زيارة الشتاء تشمل الخلاط؟», «اليوم» «خلاط الحمّام ينقّط طول الليل». On «قطعة» the technician's photo of the new cartridge arrives (drawn, standing on a white counter) with «الخرطوشة تالفة. هذي البديلة، نركّبها؟». On «صورتها» the customer taps it, and the photo opens full width with a slow push-in, then closes again (f 377–432). The customer types, and «موافق» goes out on «كتابة». | «القطعة… / بكلمة منك», with «بكلمة منك» sweeping orange on «كتابة» |
| 17.07–20.60 | 512–618 | **S6 voice note**: the phone lifts and grows. On «تسجيل» the compose bar becomes the recorder. Its live waveform spikes orange on the two faint drips (f 515, 537), and a ring pulses out of the mic button on each one. On «وأرسله» the note is sent with the spikes in its waveform, and its ticks turn orange on «واتساب». The reply «وصلنا الصوت. وش حيّك؟» arrives on the received sound. | «صوت التنقيط يكفي», with «يكفي» orange on the first spike |
| 20.60–21.00 | 618–630 | The phone screen zooms to fill the frame and crossfades (6 f) into the card. | |
| 20.74–23.73 | 622–712 | **End card** (`EndCard06`): the day-01 v4 system with the logo built from the complete mark, the wordmark, the «زيارة الشتاء» outline pill, the CTA «أرسل صوت التنقيط **واتساب**», the 053 996 3335 pill, «داخل مدينة الرياض» and «نرد عربي وEnglish». No price. | |

There is also a small white Towering mark bottom-left from 5.7 s to the end card, and «المشاهد توضيحية» bottom-left for the whole film.

## Rules check

- Frames show no price, no 249 and no ريال.
- Nothing electrical appears. The bedroom has no lamp, cable or switch, and the work light is a light pool only.
- The mixer is named only as a visit item. The part is fitted only after «موافق».
- No person is shown: only a duvet, and a gloved hand with its sleeve.
- No on-screen line reads the VO, there is no word-by-word type, and there are no whooshes.
- No shot is used twice. The house is one continuous set, and each beat sees a different part of it.

## Files

| File | What it holds |
|---|---|
| `world.ts` | World units, the drip clock (impacts, the hanging drop in the fix, lever on), and the ring speeds tuned so each ring reaches the glass on a far drip |
| `House.tsx` | Back layer (walls, tiles, mirror, mashrabiya windows and patterned moonlight, sadu print, floor), mid layer (vanity and basin, console and dallah, bed and duvet turn, nightstand, phone, glass), foreground jambs, phone glow |
| `Mixer.tsx` | Chrome mixer, drop, splash, ripples, sound rings and echo rings, the gloved hand, the spanner |
| `Phone06.tsx`, `PartPhoto.tsx` | Night-theme chat, typing dots, recorder with live waveform, voice-note bubble, the drawn cartridge photo |
| `EndCard06.tsx` | EndCardV4 with the winter pill and the day's CTA |
| `Day06.tsx` | Camera keys, the fix choreography, type, the slots card, the phone beat, sound |

Camera: one camera (`src/v2/lib/camera.tsx`) on the whole house. The back layer gets shallow focus by zoom, the foreground jambs are always soft, and fast moves get a directional blur. The night grade is applied to the back and mid layers only, so the chrome and the moonlight stay bright.

Audio: `public/v2/day-06/mix-preview.wav`, the sound team's finished mix (VO Ziyad, ducked bed, room tone and every cue from `timeline.json`, limited). The picture is cut to its cue times, so the mix is used as one stem.

## Render

```
npx remotion render src/v2/day06/entry.ts Day06v2 ../out/v2/day-06-v2.mp4 --codec=h264 --crf=18 --audio-codec=aac --audio-bitrate=192k --color-space=bt709 --concurrency=4
```
