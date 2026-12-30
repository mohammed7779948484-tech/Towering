# Day 03 v3 «الدفا يمرّ من الفلتر» (Sat 2 Jan 2027, winter-visit day)

Composition `Day03v3`, registered by its own root (`entry.ts` → `Root03.tsx`), so `src/Root.tsx` is untouched. 22.9 s, 687 frames at 30 fps, 1080x1920. Nothing here is published. Fixes `videos/v2/day-03/critic-v2.md` (score 4.5/10).

## The one idea

Everything before the end card is real Towering footage, cut on the sound team's cues. The film follows one unit through the visit: the closed unit, the lifted panel and its filter bays, a soft dust fall when the bays are tapped, the bag, the spray, the washed coil, a small repair, the heater. Then it switches to the customer's side. Their own majlis AC is photographed on the shutter sound. The photo flies into the WhatsApp pill on the sent sound, and the pill opens on the reply sound. There is no phone mock-up, viewfinder or chat, so the ending is not day 01's.

## Sound

`public/v2/day-03/mix.wav` (unchanged from v2, = `videos/v2/day-03/audio/mix-preview.wav`). The picture was changed to fit the sound, and the sound was not moved. Measured on the render (ffmpeg ebur128): **-14.0 LUFS integrated, true peak -2.3 dBTP, LRA 4.4 LU**, the same as v2.

## Cut list

Clips are cut, cropped and retimed from the read-only originals with `tools/prep.sh`. The retimes use ffmpeg `minterpolate`, which interpolates the real frames and generates nothing. The output goes to `public/v2/day-03v3/`. Grade: each clip gets its own measured white balance, then the house grade. There is no sharpening.

| Frames (s) | Shot | Source | Sound it carries | On screen |
|---|---|---|---|---|
| 0–100 (0–3.3) | **H11**: the closed unit, technician from behind reaching over its top (the test run after refit), tight push 1.30→1.40x on the unit | home47-orig 20.78 s, 0.55x | remote beep f2, warm airflow | «الدفا يمرّ من الفلتر»; «الفلتر» sweeps orange on «فلتره» (the only sweep in the film) |
| 100–158 (3.3–5.3) | **H05 wide**: the panel lifted, filter bays, nobody in crop | home47-orig 7.22 s, crop 460x818, 0.55x | panel-open on the cut, filter-slide | «والمكيف يشتغل عليه / كل ليلة» from «تراه» |
| 158–222 (5.3–7.4) | **H05 close**: cut-in on the bays; a camera knock on the tap; a soft drawn dust fall leaves the bay lip (labelled «المشاهد توضيحية») | same take, crop 360x640 | dust-tap on the cut | same line |
| 222–261 (7.4–8.7) | **H08**: the wash bag over the unit | home47-orig 14.35 s, crop 580x1031 | | «بالموية… داخل كيس» |
| 261–301 (8.7–10.0) | **A02**: spray mist inside the bag (both faces and the wall switch plates are outside the crop) | ac-short 5.55 s, crop 306x544 | spray hiss on the cut | same line |
| 301–364 (10.0–12.1) | **H10**: bag off, washed coil, technician from behind | home47-orig 18.62 s, 0.81x | panel-close snap f342 as he reaches over the top | none (the VO carries «لين أربع مكيفات جدارية») |
| 364–413 (12.1–13.8) | **H06**: gloved hand and cordless screwdriver at the opened unit, head outside crop | home47-orig 10.25 s, crop 460x818, 0.77x | tick 1 | «من القائمة: / خلاط · سيفون · شطاف / مقبض باب», set low on the plain wall |
| 413–472 (13.8–15.7) | **A04**: technician at the wall water heater, from behind | ac-short 14.85 s, crop 340x604 | ticks 2, 3 | «بالنظر،» then «من جهة الموية» |
| 472–553 (15.7–18.4) | **H03 crop**: the majlis AC, closed, cove light, nobody in crop (the customer's photo). The white flash and freeze come on the shutter, and the photo settles as a card over the dimmed room (labelled) | home47-orig 3.62 s, crop 490x871 top-left, 0.6x | shutter f488, sent f547 | |
| 540–687 (18.0–22.9) | **End card** (its own build): navy rises; the photo lands as a thumbnail in the pill; CTA «صورة من جوالك… / ونرتّب زيارتك»; the pill opens to 053 996 3335 on the reply sound; the mark arrives on the logo sting; «داخل مدينة الرياض», «عربي وEnglish», chip «زيارة الشتاء». Block centred at 345–1464 px | — | received f591, sting f606 | |

## Against the critic's list

| # | Item | v3 |
|---|---|---|
| M1 | clear face 0–3.8 s | The drill/profile shot is gone. Every shot is from behind, hands only, or empty. A02's two faces are cropped out. |
| M2 | text reads the VO | The list cards that read the VO are gone. Type now adds to the voice: how the wash is done («بالموية… داخل كيس»), which repairs («من القائمة: …»), and how the check is done («بالنظر، من جهة الموية»). The scope numbers stay in the VO only. |
| M3 | 8 s synthetic filter | The mesh texture, the bracket rectangle and the blue wash-out are deleted. The beat is carried by real H05 (panel and bays), H08, A02 and H10, all full frame. The only drawn element is a sparse, warm-grey, soft-focus dust fall on the tap (2 s, labelled). |
| S4 | the customer's photo was the opening clip | The photo is H03: a different moment, the majlis AC closed, no ladder, nobody in frame. |
| S5 | composited dust dots on the opening | Removed. The opening is untouched footage. |
| S6 | 3 s dead hold | The longest shot is 3.3 s of moving footage (the opening). The filter beat is cut in two: wide on the panel-open sound, then close on the tap, with a camera knock. |
| S7 | squat phone | No phone anywhere. |
| S8 | top-heavy end card | The block runs 345–1464 px, around the optical centre. |
| S9 | beep and airflow over a drill | They now play over the closed unit at the test run. The drill shot is gone. |
| N10 | dust-tap with nothing tapping | The tap is the cut-in, with a camera knock and the dust fall. |
| N11 | the same colour-wipe on every card | It is used once, on «الفلتر». |
| N12 | label over the caption zone | It now sits at y 560 (dust shot) and y 240 (photo card), not low on the frame. |
| family | same ending and CTA as day 01 | Its own ending (photo → pill) and its own CTA line, which is in the spirit of L5 but not its words. |

Producer rules: the first frame has motion and the headline. No shot is used twice; the thumbnail in the pill is the same frozen frame as the photo card. No price, 249 or ريال appears on any frame. No socket, switch or wiring is in any crop. Real shots carry no label. The dust shot and the photo card are labelled. Safe zones: type sits between 250 and 1250 px, at left 60 and right ≥150. The mark bug is at y 1400 and the end-card block ends at 1464.

## Footage overlap with other days (please check)

- **H11** (opening) is the same moment as day 09 v3's refit print (H11 full frame, `src/v2/day09v3/shots.ts`). Day 03 frames it tighter (1.3–1.4x on the unit), but a follower may recognise it.
- **H03** is day 01's sofa shot. Day 03 uses only a top-left crop of the empty AC, at a different moment of the take.
- **H08** and **H10** are allocated as post stills (H08: days 02 and 30; H10: day 16, and day 11 as video). With day 03 this makes three uses, against `allocation.md` rule 2. If the stills stay, swap them there or accept.

## Files

| File | What it holds |
|---|---|
| `Day03v3.tsx` | cut list, type, labels, photo beat, audio |
| `DustReal.tsx` | the dust fall on the tap (deterministic particles plus haze) |
| `EndCard03.tsx` | this film's end card and the pill the photo lands in |
| `tools/prep.sh` | cuts, crops and retimes the 9 clips into `public/v2/day-03v3/` |

## Render

```
cd videos/remotion
bash src/v2/day03v3/tools/prep.sh /mnt/project-files/towering-monthly/tiktok-source public/v2/day-03v3
npx remotion render src/v2/day03v3/entry.ts Day03v3 ../out/v2/day-03-v3.mp4 --codec=h264 --crf=18 --audio-codec=aac --audio-bitrate=192k --color-space=bt709 --concurrency=2
```

Outputs are `videos/out/v2/day-03-v3.mp4` (1080x1920, 30 fps, 22.9 s, H.264 bt709 + AAC 192k), `-cover.png` (0.8 s) and `-contact.png` (one frame every 0.5 s). A full-resolution render took about 17 min at concurrency 2 while another render was running.

## Still weak

- The dust fall is very faint at phone size. It is honest, but it barely carries «غبرة». A real 10-second phone macro of a dusty filter from the next job would beat it.
- The opening holds on one moving shot for 3.3 s. It is clear, but it is not the strongest hook. It is also day 09's H11 moment.
- A04 is low-res (3.2x upscale), and the technician's head is against the heater, which reads a little oddly.
- About 2 s of the end card (18.0-20.0 s) show only the CTA and the landed photo before the mark arrives.
- I cannot hear, so the mix was checked only by measurement.
