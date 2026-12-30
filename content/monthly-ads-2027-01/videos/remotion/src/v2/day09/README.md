# Day 09 v2: «تقرير بالصور» (Fri 8 Jan 2027, no offer)

Composition `Day09v2`, registered by its own root (`entry.ts` → `Root09.tsx`), so `src/Root.tsx` is untouched. 24.1 s = 723 frames at 30 fps, 1080x1920.

**One idea:** the real footage freezes into photo prints, and the prints become the pages of the visit report. The report is a drawn phone screen labelled «مثال توضيحي» (no names, no address, no numbers). Each photo in it is a real still from Towering's own footage and is captioned only with what it shows. Nothing is shown as before/after.

Sound is the sound team's finished mix (`public/v2/day-09/mix.wav` = `videos/v2/day-09/audio/mix-preview.wav`). The picture is cut to its cue list and to the word times in `public/v2/day-09/timeline.json` (a copy of the audio folder's file). Footage audio is stripped. No whooshes.

Reuses `../lib/*` and imports `Slot`, `WbFilter`, `gradeOf` and `EndCardV4` from `../day01v4/`. Nothing in other days' folders was edited.

## Cut list

Frames are film frames. "Src" is the original's second.

| Time (s) | Frames | Picture | Source, in/out | Type / UI | Sound cue it meets |
|---|---|---|---|---|---|
| 0.00–2.20 | 0–66 | **Real:** night courtyard. The crew carry the ladder and toolbox out, and one sweeps. Slow push 1.06→1.0. | A05 = ac-short 17.0–19.2 (from file frame 4) | Lock-screen notification drops on the buzz (f14) with a small shake: «تاورينج ستراكشر / وصلك تقرير الزيارة / ٤ صور وملاحظة · مثال توضيحي». Corner mark. | door 0.20, toolbox 0.32, buzz 0.47 |
| 2.20–3.60 | 66–108 | **Real:** the final wipe of the indoor unit (glove, cloth, arm). It is cropped so the face is out. Cut on «وش». | H15 = home47 28.77–29.47 (half-speed file frames 0–42) | The notification stays, then lifts away at the freeze. | |
| 3.60–6.27 | 108–188 | The wipe **freezes into a print**: a paper margin grows and the print tilts and hovers. The phone rises behind it with «تقرير الزيارة». The print lands in row 1 on «تقرير». | `stills/print-H15.jpg` (= frame 42). Background is the same frame, blurred. | «كل خطوة… بصورة», with «بصورة» turning orange on the landing. Row 1: «مسح واجهة المكيف» ✓. A loading row (grey skeleton) waits under it. | bed enters 3.76; ping 6.28 |
| 7.70–8.50 | 231–255 | **Dive:** the camera pushes into print 1 and it plays again, full frame. | H15 = home47 29.47–29.87 (half-speed file frames 42–66) | Corner mark | cloth wipe 7.78 |
| 8.50–9.17 | 255–275 | **Real:** a cordless driver on the unit's panel screws (hands and arm only). | H14 = home47 26.9–27.57 (file frames 10–30) | Corner mark | |
| 9.17–9.90 | 275–297 | H14 **freezes on the panel snap**, shrinks to a print and flies back into row 2. | `stills/print-H14.jpg` (= frame 30) | Row 2: «ربط غطاء المكيف» ✓ | panel snap 9.17 |
| 9.70–12.80 | 291–384 | The report scrolls to «ملاحظة الفني». The note row has a real still of the technician from behind at a water heater; an orange ring draws round the tank. Slow push into the phone through the 1 s gap. | `stills/note-A04.jpg` = A04 (ac-short 15.77) crop | «ملاحظاته مكتوبة» («مكتوبة» orange on «انتبه»). Tag «ملاحظة». Caption «السخان: فحص من جهة الموية». | ping 10.57 |
| 12.80–16.90 | 384–507 | Scroll to «قطع الغيار»: a real still of an AC filter lifted out by gloved hands. Below it are the buttons «موافق» and «أفكّر فيها». On «والقرار» the viewer presses «أفكّر فيها» and the reply «بشوف وأرد عليكم» goes out. | `stills/part-H12.jpg` = H12 (home47 22.9) crop | «ما نركّب شي إلا بموافقتك» («بموافقتك» orange on «لك»). Caption «الفلتر يحتاج تبديل؟». | ping 13.35; sent 15.42 |
| 16.83–19.40 | 505–582 | The screen turns into the viewer's own camera on a real majlis wall-split AC. An orange «؟» draws on «محيّرك», and the shutter fires on «صوّره». The background is the same majlis, heavily blurred. | `stills/camera-H04.jpg` = H04 (home47 6.3) crop; background H04 clip (home47 5.8 on, at 0.45x, blur 26) | «مثال توضيحي» in the camera bar | shutter 18.69 |
| 19.40–20.40 | 582–612 | The chat with Towering: the report is a message in the thread (4 thumbnails, «تقرير الزيارة»). The photo flies in from the camera thumbnail and its ticks turn orange on «واتساب». | same stills | Header «تاورينج ستراكشر · مثال توضيحي» | sent 19.49 |
| 20.40–21.10 | 612–633 | The phone zooms toward the lens and the frame darkens to navy. | | | |
| 21.10–24.10 | 633–723 | `EndCardV4`: logo, «أرسل صورها واتساب», «053 996 3335», «داخل مدينة الرياض», «نرد عربي وEnglish». No offer pill. | | | logo sting 21.41 |

Shots used: A05, H15, H14 (all three are day 09's allocation), plus stills from A04 (a spare), H12 and H04. Each appears once. None of day 01's shots are used (H01, H03, H07, H09, A01, H16, H17, S01, S03). The 2.2–3.6 s and 7.7–8.5 s pieces are **one** H15 take, split by its own freeze: the print is that take paused.

## Files (`public/v2/day-09/`)

All built with ffmpeg from the originals in `/mnt/project-files/towering-monthly/tiktok-source/`. There is no AI generation and no sharpening. Crops and what they leave out are in `shots.ts`.

| File | What it is |
|---|---|
| `H15-wipe-half.mp4` | H15 cropped 540x960 @ (0,560), lanczos to 1080x1920, and slowed to half speed with motion-compensated interpolation (`minterpolate mci`) |
| `H14-screws.mp4` | H14 cropped 600x1067 @ (160,570), lanczos to 1080x1920 |
| `A05-courtyard.mp4` | log clip A05, lanczos 484x860 → 1080x1920 |
| `stills/*.jpg` | the two freeze frames, plus three crops: A04, H12 and H04 |
| `mix.wav`, `timeline.json` | copies from `videos/v2/day-09/audio/` |
| `monogram-white.png` | copy of the day-01 corner mark |

Grade: each shot gets a white-balance gain and an exposure trim (in `shots.ts`), then day 01 v4's house grade.

## Render

```
npx remotion render src/v2/day09/entry.ts Day09v2 ../out/v2/day-09-v2.mp4 --codec=h264 --crf=18 --audio-codec=aac --audio-bitrate=192k --color-space=bt709 --concurrency=4
```

Cover is frame 45 (1.5 s: the courtyard plus the notification): `../out/v2/day-09-v2-cover.png`. The contact sheet is 1 frame per second: `../out/v2/day-09-v2-contact.png`.

Loudness (ebur128 on the MP4): **-14.0 LUFS** integrated, true peak **-2.1 dBTP**, LRA 3.2 LU.

## Rules check

- No price, 249, ريال or offer appears on any frame. The end card has no offer pill.
- Nothing electrical is shown:
  - The A04 crop leaves out the socket and cable below and the extractor fan beside the heater.
  - The H04 crop leaves out the wall socket and a thin line beside the AC.
  - The heater is captioned as a check from the water side only.
  - H13 is not used.
- Faces:
  - H15 and H14 are cropped so the masked profile is out of frame.
  - A04 shows the technician's back, and A05 shows small backs.
  - The H04 background is blurred at 26 px.
- Labels:
  - Real full-frame shots carry the corner mark and no «المشاهد توضيحية».
  - Every drawn screen carries «مثال توضيحي»: the notification, the report header, the camera bar and the chat header.
- The on-screen lines add to the voice-over rather than repeat it, and nothing is word-by-word.

## Open points

- **H12** is day 11's hero. It is used here as a still (a different framing), which is its second use in the month. If day 11 objects, swap it for another fixture still.
- **The part card.** «الفلتر يحتاج تبديل؟» is an example question. The photo shows a filter being taken out, not a damaged one.
- **Owner checks:**
  - crew consent;
  - whether naming «زيارة الشتاء» (in the voice-over) on 8 Jan is acceptable — the audio README asks the same.
