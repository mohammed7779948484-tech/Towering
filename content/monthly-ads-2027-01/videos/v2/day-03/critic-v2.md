# Critic, day-03-v2.mp4 («الدفا يمرّ من الفلتر», posts Sat 2 Jan 2027)

Independent cold review, 2026-12-30. Watched as frames only (6 fps contact sheets plus full-size frames at every cut). **I cannot hear**: audio is judged from loudness measurements and `audio/timeline.json`, not by ear. Storyboard and README not read.

File: `videos/out/v2/day-03-v2.mp4`, 1080x1920, 30 fps, 22.9 s, AAC 48 kHz stereo.

## Score: 4.5 / 10 (against a good human-made Saudi service ad)

The first 4 seconds are the best thing in the film: real crew, a real split unit open on a real Riyadh ceiling with cove lighting. Then the film abandons that footage for 12 seconds of a synthetic grey mesh texture with a postage-stamp real photo floating in the middle, a list that reads the voice-over back, a squashed phone mock-up, and a half-empty navy end card. A stranger would remember "an AC company ad", not "my filter is full of summer dust".

## Cold watch (what a scroller sees)

| Time | On screen | Verdict |
|---|---|---|
| 0.0-3.6 | Real: technician on a ladder at an open wall unit, drill in hand. Headline «الدفا يمرّ من الفلتر». White dust dots composited over the footage. Label «المشاهد توضيحية», logo bug mid-left. | Real and moving from frame 1. The dots look like a stock snow preset. Technician's face is clear in profile (eye, nose, beard, ear). |
| 3.3-4.2 | A flat grey rectangle with orange corner brackets grows out of the unit and fills the frame. | Cut-out with no perspective: reads as a UI scanner template, not a filter coming out. |
| 4.2-7.3 | Full-frame macro "dusty mesh" (pixel-grid blotches), headline «والمكيف بيشتغل عليه كل ليلة». | 3 s of almost no motion. The dust is drawn as darkened grid cells; it looks generated, not like a real filter. |
| 7.5-11.3 | Same mesh, chip «زيارة الشتاء», a ~340 px wide real photo (blue AC wash bag) in the centre, background washes blue, text «لين ٤ مكيفات سبليت». | The one real proof of the wash is a thumbnail in a sea of texture. Text repeats VO L3. |
| 12.0-15.5 | Pale blue blur. «٣ تصليحات صغيرة / من القائمة: خلاط · سيفون · شطاف · مقبض باب», then a real heater thumbnail, «فحص السباكة / والسخان». | Text repeats VO L4 word for word. Mostly empty frame. |
| 15.8-18.0 | Phone viewfinder, «صورة لكل مكيف», on an AC with its panel already lifted and the ladder hinges in shot. | It is the opening clip again (same unit, same lights, ladder). A customer's photo would not have the panel open and a ladder under it. |
| 18.2-20.2 | Chat mock-up «محادثة توضيحية»: customer asks for the winter visit, company asks how many splits, photo, «وصلت، حيّاك». | Clear. Phone frame is squat (about 1:1.35), not a phone shape. |
| 20.3-22.9 | Navy end card: logo, «أرسل صورها واتساب», 053 996 3335, «داخل مدينة الرياض», «نرد عربي وEnglish», chip «زيارة الشتاء». | Clean, legible, but everything sits in the top half; the lower ~700 px are empty navy. |

## Rule check

| Rule | Result |
|---|---|
| No price / 249 / ريال on any frame | Pass (none seen). |
| R1, R2, R4 | Pass. |
| R5 nothing electrical | Pass on what I could see (no sockets, switches or wiring; the heater shot shows the heater body and an exhaust fan). |
| R3 offer dates | Pass (posts 2 Jan). |
| Real unlabelled, drawn/composited labelled | Opening is real but has composited dust, so the label there is right. Mid-section correctly labelled. Chat labelled «محادثة توضيحية». OK. |
| No on-screen text repeating VO | **Fail** 7.5-15.5 s (see MUST-FIX 2). |
| No shot used twice | **Borderline fail**: opening clip reappears as the "customer's photo" 15.8-20.0 s. |
| No whooshes | Pass per timeline (no whoosh cues). |
| No karaoke | Pass (one keyword highlight per card, not word by word), but the same colour-wipe on every card is a tic. |
| No clear faces until crew consent | **Fail** 0.0-3.8 s: profile face clearly visible. |
| Safe zones (top 220, bottom 420, left 60, right 150) | Pass: headline top ~260 px, right edge ~925 px, label and logo bug end ~1490 px. |
| First second: motion and clear point | Motion yes. Point half-clear: you see AC service, the "dusty filter" idea lands only at 3.5 s. |

## Audio (measured, not heard)

- Integrated -14.0 LUFS, true peak -2.3 dBTP, LRA 4.4 LU. No clipping (sample peak -2.3 dBFS). Good delivery level.
- Over the speech span: VO stem -15.9 LUFS, ducked music -27.3, SFX bus -29.7, so the voice sits ~11 dB over the music. Fine.
- VO pace ~1.95 words/s: calm, matches voice.md. L1 «بتشغّل المكيف دفا الليلة؟ تذكر متى غسلت فلتره؟» is natural Najdi and the best line. L3-L4 «بزيارة الشتاء نغسل لين أربع مكيفات جدارية، ومعها ثلاث تصليحات صغيرة، وفحص للسباكة والسخان» is a spec list read aloud: ad-speak.
- Sync against picture is tight for the panel-open (3.33), ticks (12.2/14.34/15.1), shutter (16.25), sent (18.23), received (19.69).
- Picture/sound mismatches: remote-beep at 0.05 and warm airflow 0.15-3.75 play over a technician with a drill at a unit that is open and off; there is no remote on screen. Dust-tap at 5.28 plays over a static texture where nothing taps.

## Punch list (ordered by impact)

### MUST-FIX (blocks posting)

1. **0.0-3.8 s, clear face.** The technician's profile (eye, nose, beard, ear) is identifiable, and crew consent is not confirmed. Fix: reframe/crop so the head leaves frame (start the crop at the shoulders, the AC and hands carry the shot), or blur the face. If the owner confirms consent before 2 Jan, this item closes.
2. **7.5-15.5 s, on-screen text reads the VO.** «لين ٤ مكيفات سبليت» under «نغسل لين أربع مكيفات»; «٣ تصليحات صغيرة» under «ثلاث تصليحات صغيرة»; «فحص السباكة والسخان» under «وفحص للسباكة والسخان». Fix: either cut the list cards and let the VO carry the scope over real footage, or keep the cards and rewrite the VO to talk around them (for example L3-L4 «نغسلها كلها، لين أربع، ونشوف معها اللي يخرّ أو يرشح» and let the screen carry the itemised scope).
3. **3.3-11.3 s, synthetic filter replaces the real thing.** The grey bracket rectangle, the pixel-grid "dust" macro and the blue wash-out are the parts that read as AI slop, and they hold the frame for 8 s while the only real wash photo is ~340 px wide. Fix: get a real phone macro of a dirty split filter (any technician can shoot one in 10 s on the next job) and a real rinse shot; until then, run the real wash-bag footage full frame (it is vertical already) and drop the mesh texture entirely.

### SHOULD-FIX

4. **15.8-20.0 s, the "customer's photo" is the opening clip.** Same unit, same cove lights, panel already lifted, ladder hinges at the bottom. It breaks the story (a customer's photo of a closed unit) and the one-shot-once rule. Fix: use a different AC frame with the panel closed and no ladder (from another TikTok clip), or crop the ladder and panel out.
5. **0.0-3.6 s, composited dust dots.** White bokeh dots look like a template overlay and are the first thing that says "fake". Fix: remove them; if dust must show, use a real backlit puff or none.
6. **4.2-7.3 s, dead hold.** 3 s of near-static frame at the point where attention drops on TikTok. Fix: cut to 1.2-1.5 s or give it real motion (a hand pulling the filter, a finger wiping a stripe through the dust).
7. **Phone mock-up shape (15.8-20.2).** The frame is about 1:1.35 with a notch pill, which reads as a squashed phone. Fix: real phone proportions (about 1:2.05) or a straight full-frame screen recording, labelled.
8. **20.3-22.9 s, end card top-heavy.** Lower ~700 px is empty navy. Fix: drop the block to optical centre (logo top ~520 px) or add one real still (the clean unit) under the CTA, above the 420 px bottom zone.
9. **0.05-3.75 s, remote beep and airflow under a drill shot.** Fix: replace with the real sounds of the picture (ladder creak, panel lift, drill tick) or open on a remote/heat-mode beat if the beep stays.

### NICE

10. **5.28 s, dust-tap with nothing tapping on screen.** Sync it to a visible tap or drop it.
11. **Keyword colour-wipe on every card** (3.33 «الفلتر», 4.5 «كل ليلة», 16.3 «لكل»): same move each time. Use it once.
12. **«المشاهد توضيحية» label** sits right above where TikTok's caption block lands; with a long caption it will be covered. Move it to the top-left under the 220 px line, or keep it and accept.

## Family check (vs day-01-v5, day-06, day-09)

Shared beats with day-01-v5: navy end card, same CTA line «أرسل صورها واتساب» word for word, viewfinder → shutter → chat → end card in the same order, the same squat phone frame, the same heater and drill-at-AC source clips. Day 03 reads as "day 01 minus the good real footage". Give day 03 its own last beat (for example the clean filter clicking back in, real) and its own CTA line.
