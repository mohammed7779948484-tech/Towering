# Day 09 v3: «تقرير بالصور» (Fri 8 Jan 2027, no offer)

Composition `Day09v3`, registered by its own root (`entry.ts` → `Root09v3.tsx`), so `src/Root.tsx` is untouched. 24.1 s = 723 frames at 30 fps, 1080x1920. Fixes every MUST-FIX and SHOULD-FIX in `videos/v2/day-09/critic-v2.md`.

**One idea:** the real footage freezes into photos, and the photos become one visit report on the phone. The film ends on that report's last page (the pressed «أفكّر فيها», the customer's reply, the customer's own photo), then the end card. No viewfinder, no camera UI.

Sound is `videos/v2/day-09/audio/v3/mix-preview.wav` (copied to `public/v2/day-09/v3/mix-v3.wav`); word times from `audio/v3/timeline-v3.json` (copied to `public/v2/day-09/v3/`). Footage audio is stripped. No whooshes.

## Owner check (blocks posting)

**L2 now says «بعد الزيارة، يوصلك تقرير بالصور: وش سوّينا بالضبط،» — a photo report after every visit.** The 249 page promises a photo report for the winter visit; how-we-work only says "a short report after". The owner must confirm that a photo report goes out after every visit. If not, L2 changes to «يوصلك تقرير قصير…» (one new take).

Also still open: crew consent to appear (backs and hands only here).

## What changed from v2

| Critic item | v3 |
|---|---|
| MUST 1: «زيارة الشتاء» on 8 Jan | L2 is one new take without it (raw `audio/v3/raw/L2v3_a_kzvi3jx5.mp3`, Scribe 8/8 words). L3-L5 keep their v2 times. |
| MUST 2: wipe shot twice | H15 is shown once (2.2-3.6 s); after that it exists only as the print in row 1. |
| MUST 3: last scene unreadable | The puzzling thing is a real outdoor unit with dust caked on its grille (S07, nobody in frame), full frame on «فيه شي محيّرك بالبيت؟». It freezes on «صوّره» with a short white flash, then drops into the thread as the customer's photo with «وهذا وش فيه؟». No drawn «؟». |
| SHOULD 4: copied end beat and CTA | It ends on the report's last page, then the navy card with its own line «محتار؟ اسألنا بصورة». The block sits at the optical centre. |
| SHOULD 5: empty note | The note is the filter photo (H12 still) with a drawn ring: «الفلتر قرّب وقت تبديله». On «قطعة» the card opens «قطعة مقترحة: فلتر جديد» with «موافق» / «أفكّر فيها». |
| SHOULD 6: cross-film reuse | It uses none of day 01's shots (H01 H03 H07 H09 A01 H16 H17 S01 S03) or day 03 v3's (H03 H05 H06 H08 H10 H11 A02 A04). The earlier v3 cut used **H11**, which is day 03 v3's opening shot; it is replaced by **H14** (day 09's own allocation), cropped to the gloved hand and the cordless driver. No heater shot. |
| SHOULD 7: door/toolbox with no door | There is no door-close. The toolbox clack sits where the toolbox lands on the tile (A05). The cloth-wipe plays under the one wipe shot. The panel snap is dropped because the H14 picture is a driver and we have no true cordless-driver sound. The quiet third ping is dropped. |
| SHOULD 8: squat phone | The phone is 600x1260 (1:2.1), screen only. |
| NICE 9: same photo-shrink each time | There are three different moves: paper print with tilt and hover (1), a quick snap with no paper (2), and freeze + flash + drop into the thread (3). |

## Cut list (film seconds)

| Time | Picture | Source | Sound |
|---|---|---|---|
| 0.00-2.20 | Real: night courtyard, the crew carry the ladder and set the toolbox down. The notification drops at f14: «وصلك تقرير الزيارة / صور وملاحظة من الفني · مثال توضيحي». | A05 (ac-short 17.0) | toolbox 0.33, buzz 0.47 |
| 2.20-3.60 | Real: the final wipe of the indoor unit (glove, cloth). Face cropped out. | H15 (home47 28.77, half speed) | cloth 2.24 |
| 3.60-5.87 | The wipe freezes into a paper print, the phone rises, and the print lands in row 1 «مسح واجهة المكيف» ✓ on «تقرير». Top line «كل خطوة… بصورة». | still of H15 | ping 5.86 |
| 7.27-8.60 | Real: a gloved hand and a cordless driver fastening the front cover (no face). | H14 (home47 26.85, crop 470x836 @ 0,112) | music only |
| 8.60-9.07 | It freezes and snaps into row 2 «تثبيت الغطاء» ✓. | still of H14 | |
| 9.7-16.8 | «ملاحظة الفني»: the filter photo, a drawn ring, «الفلتر قرّب وقت تبديله». On «قطعة» the part question opens; on «والقرار» «أفكّر فيها» is pressed and «بشوف وأرد عليكم» goes out. Lines «ملاحظاته مكتوبة», «ما نركّب شي إلا بموافقتك». | still of H12 (home47 22.9 crop) | ping 10.57, sent 15.42 |
| 16.83-18.70 | Real, full frame: a dusty outdoor-unit grille at night, slow push. | S07 (site32 17.10, crop 404x718 @ 66,100, 3x slower) | |
| 18.70-19.47 | Freeze + white flash, and it drops into the thread with «وهذا وش فيه؟». The ticks turn orange on «واتساب». | still of S07 | shutter 18.69, sent 19.49 |
| 19.5-21.1 | It holds on the report's last page, then the phone pushes in and goes to navy. | | |
| 21.1-24.1 | End card: «محتار؟ اسألنا بصورة», 053 996 3335, «واتساب · داخل مدينة الرياض», «نرد عربي وEnglish». No offer. | | sting 21.41 |

## Files

- `public/v2/day-09/` holds the v2 files reused unchanged: `A05-courtyard.mp4`, `H15-wipe-half.mp4`, `stills/print-H15.jpg`, `stills/part-H12.jpg` and `monogram-white.png`.
- `public/v2/day-09/v3/` holds the new files, made with ffmpeg only (no AI, no sharpening): `H14-driver.mp4`, `stills/print-H14.jpg` (frame 42), `S07-outdoor-slow.mp4`, `stills/photo-S07.jpg` (frame 56), `mix-v3.wav` and `timeline-v3.json`.
- `stills/print-H11.jpg` is left over from the first v3 cut and is unused.

## Render

```
npx remotion render src/v2/day09v3/entry.ts Day09v3 ../out/v2/day-09-v3.mp4 --codec=h264 --crf=18 --audio-codec=aac --audio-bitrate=192k --color-space=bt709 --concurrency=2
```

Outputs:
- the cover `../out/v2/day-09-v3-cover.png`;
- the contact sheet `../out/v2/day-09-v3-contact.png`.

## Rules check

- **Offer and price.** No price, 249, ريال or «زيارة الشتاء» appears on screen or in the voice, and there is no offer pill.
- **Electrical.** Nothing electrical is shown. The S07 crop keeps the coil's small black sensor lead and clip on the left frame. It is part of the unit and is not wiring work, but a strict reviewer may flag it.
- **Faces.**
  - A05 shows small backs.
  - H15 and H14 are cropped clear of the face.
  - S07 has nobody in frame.
- **Labels.** The real shots are unlabelled and carry only the corner mark. The notification and the report header carry «مثال توضيحي».
- **Safe zones.**
  - The text stays inside top 236 / left 60 / right 150.
  - The phone body runs to y 1640. Everything that must be read on it sits above y 1350 when it matters.
