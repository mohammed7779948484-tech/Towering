# Day 03 v2 «فلتر الدفا» (Sat 2 Jan 2027, winter-visit day)

Composition `Day03v2`, registered by its own root (`entry.ts` → `Root03.tsx`), so `src/Root.tsx` is untouched. 22.9 s, 687 frames at 30 fps, 1080x1920. Nothing here is published.

## The one idea

Summer dust is a drawn layer. It puffs out of the real unit on the remote beep. On «تراه شايل غبرة الصيف» it becomes the filter itself, seen close. On «نغسل», the real spray in A02 washes it off the real footage and off the filter at the same time. After that, the world is the clean, wet filter until the end card. The day-01 checklist-chip layout is not used. L4 is set as type (a big «٣», then «+» lines) over the clean filter.

## Sound

`public/v2/day-03/mix.wav` is a copy of the sound team's `videos/v2/day-03/audio/mix-preview.wav`: Ziyad's VO, the ducked bed and the real-object effects, already placed on their cue times. The picture is cut to those cues (`SFX` in `Day03v2.tsx`); the sound was not moved. There are no whooshes. `MASTER_DB = 0`.

Render measurement (ffmpeg ebur128): **-14.0 LUFS integrated, true peak -2.3 dBTP, LRA 4.4 LU**.

## Cut list (frames from `timeline.json` word times)

| Time (s) | Frames | Shot | Source in/out | On screen |
|---|---|---|---|---|
| 0.00–4.33 | 0–130 | **Real H06**: a technician on the ladder, hands inside the opened wall split. Masked profile, mostly from behind. Played at half speed. | home47-orig 9.50–11.60 s (clip 0–2.1 s), retimed 0.5x with `minterpolate` (motion-compensated interpolation, not generated) to `public/v2/day-03/H06-halfspeed.mp4`. Top-anchored push 1.53→1.64x, so the wall socket under the unit stays out of frame. | «الدفا بيمرّ من الفلتر» from frame 0; «الفلتر» sweeps orange on «فلتره». A drawn dust puff leaves the vent on the remote beep (f2). Orange corner brackets snap onto the filter slot on the panel click (f100). The small Towering mark sits bottom-left. |
| 3.53–4.33 | 106–130 | The drawn filter slides out of the slot and comes at the lens until it fills the frame (clip-path plus scale). It rides the filter-slide sound (f114). | procedural | |
| 4.33–7.60 | 130–228 | **Drawn**: the dusty filter, close. Coil fins behind a nylon mesh, plastic ribs, felted grey-brown dust and lint, all in perspective with drift. On the dust tap (f158) the filter jolts and clumps fall. | `tools/make_assets.py` (numpy noise, seeded, no AI) | «والمكيف بيشتغل عليه كل ليلة», with «كل ليلة» in orange |
| 7.60–11.40 | 228–342 | **Real A02** inset over the filter, pulled back and softened. A drawn dust film sits on the footage and washes off from the gun's nozzle outward (f259–309). The filter behind turns from dusty to clean and wet along a ragged wash edge (f261–339, under the spray hiss). | ac-short 4.53–8.26 s (clip 0–3.73 s, starting at f231). Crop x 222–484, y 170–620 of the 484x860 clip at 1.32x (346x594 px). The ladder technician's face is left of the crop; the switch plates and cable are below it. | pill «زيارة الشتاء» on «بزيارة»; «لين ٤ مكيفات سبليت» on «أربع» |
| 11.40–13.77 | 342–413 | **Drawn**: the clean filter. It seats home with a jolt on the panel-close snap (f342). The inset drops out. | — | «٣» pops on the tick (f366) with «تصليحات صغيرة»; then «من القائمة: خلاط · سيفون · شطاف · مقبض باب» |
| 13.77–15.73 | 413–472 | **Real A04** inset, from behind: the technician at a wall water heater. | ac-short 14.90–16.80 s (clip 0.13 s to the end). Crop x 190–484, y 220–600 at 1.3x. The cable on the left wall is outside the crop. | «+ فحص السباكة» on tick 2 (f430); «+ والسخان» on tick 3 (f453); «بالنظر، من جهة الموية» (a check, never a repair) |
| 15.73–20.10 | 472–603 | Phone (`PhoneScreen` from day 01 v4, imported). The camera is open on a real AC, the shutter fires on «صوّر» (f488), the photo flies into the chat on «وأرسلها», and the reply «وصلت، حيّاك» lands on the received sound (f591). The chat is labelled «محادثة توضيحية». | viewfinder and sent photo: H05 still, home47-orig 9.37 s (clip 2.17 s), crop (60, 250, 960x1000). It shows the opened unit with nobody in frame; the socket is below the crop. | «صورة لكل مكيف», with «لكل مكيف» in orange on the shutter |
| 20.10–22.90 | 603–687 | `EndCardV4` (imported) with a «زيارة الشتاء» outline pill and no price. The logo sting transient (f606) lands as the mark fades up. | — | |

«المشاهد توضيحية» (30 px) shows from f0 to f472, because every one of those frames carries drawn or composited dust or filter art. The phone has its own label.

Each real shot is used once. Shots shared with day 01 (H01, H03, H07, H09, A01, H16, H17, S01, S03) are not used. No socket, switch or wiring is visible, and no price, 249 or ريال appears on any frame.

## Files

| File | What it holds |
|---|---|
| `Day03v2.tsx` | cut list, type, filter world, insets, phone beat, end card, audio |
| `shots.ts` | slots (white balance measured per clip and capped at ±8 %, then the day-01 house grade) and the inset crops |
| `Filter.tsx` | the drawn filter as SVG layers (dry, wet, dust) with a threshold mask driven by a wash-order map; the inset dust film; a decode preload that holds the frame until images are ready |
| `Dust.tsx` | the dust puff, falling clumps and motes (deterministic) |
| `tools/make_assets.py` | builds `filter-clean/wet/dust/wash.png`, `inset-dust/wash.png` and `camera-ac.jpg` in `public/v2/day-03/` |

## Render

```
cd videos/remotion
python3 -I src/v2/day03/tools/make_assets.py public/v2/day-03 <H05 frame at clip 2.17 s as PNG>
npx remotion render src/v2/day03/entry.ts Day03v2 ../out/v2/day-03-v2.mp4 --codec=h264 --crf=18 --audio-codec=aac --audio-bitrate=192k --color-space=bt709 --concurrency=4
```

A full-resolution render takes about 10.5 min on 4 cores. The cover is frame 24 (`out/v2/day-03-v2-cover.png`); the contact sheet shows one frame per second (`-contact.png`).
