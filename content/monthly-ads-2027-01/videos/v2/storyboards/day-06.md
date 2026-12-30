# Day 06 v2 storyboard - «تِك… تِك» (Tue 5 Jan 2027)

Source record: [../../../ads/day-06-2027-01-05.md](../../../ads/day-06-2027-01-05.md). Look: [../look/bible.md](../look/bible.md). Offer day (249 visit, still before 7 Jan): offer only in caption and pinned comment; **no price, 249 or ريال on any frame**.

- Length: **23.0 s** (690 f). World: night blue `#0E1E36` → `#1B3358`, moonlight `#9FB6D9` through a mashrabiya screen (patterned light), phone glow `#CFE3FF`, chrome highlights white. Type white, key words orange.
- **Signature move: the sound travels.** Each drip makes a visible sound ring that rolls out of the bathroom, down the dark corridor and into the bedroom. The camera rides the ring in one long tracking move, from the drop to the sleepless bed and back.

## VO (31 words, ~13.5 s of speech; the hook opens on 3 drips, no words)

| Line | Text | Words | Est. (s) |
|---|---|---|---|
| L1 | «تِك… تِك… الحنفية تعدّ معك الليل؟» | 5 | 1.60-4.40 |
| L2 | «تصليح الخلاط اللي ينقّط واحد من ثلاث إصلاحات بزيارة الشتاء.» | 10 | 4.90-9.30 |
| L3 | «ولو يبي قطعة؟ نرسل لك صورتها،» | 6 | 9.80-12.40 |
| L4 | «وما تنركّب إلا بموافقتك المكتوبة.» | 5 | 12.60-14.80 |
| L5 | «سجّل صوت التنقيط وأرسله واتساب.» | 5 | 15.30-17.50 |

The VO reads «تِك… تِك…» in a near-whisper on the 4th and 5th drips; the drip SFX keeps time with it (interval 0.73 s). End card at L5 end + 2.5 s (≈ 20.0 s).

## Set (one continuous plan, camera tracks through it)

Left to right, 3400 px wide: master bathroom (vanity, chrome basin mixer, mirror, towel) → open door frame (L4 occluder) → dark corridor (L1 wall with mashrabiya-shadow stripes, a framed calligraphy print, L2 a console table) → bedroom (bed with rumpled duvet, nightstand with a phone face-down, a glass of water). Moonlight wedges cross the corridor. Grain 6 % (night), slight vignette.

## Shots

### S1 - Hook: three drips in the dark (0.00-1.60 s, f 0-48)
- **Frame 0:** black-blue frame except a single moonlit chrome spout, macro, 50 % of frame, a drop glowing at its lip (it catches the moon). Type already on: **«تِك…»** 120 px white, y 260.
- **f 0, 22, 44:** drop falls (Trail), hits basin; each hit emits a pale-blue sound ring (stroke 6 px, `#9FB6D9`, radius 40 → 1200 px over 30 f, opacity 0.9 → 0). Each hit adds one more **«تِك…»** to the line (right → left): «تِك… تِك… تِك…». SFX `drip-night-1..3` with bathroom reverb, each hit lands on its frame.
- Camera: push 1.0 → 1.08 with drift, so the dark never freezes.

### S2 - The ring travels (1.60-4.60 s, f 48-138)
- **Move (signature):** on drip 4 (f 48) the camera rides its sound ring: a 70-frame tracking pan right through the door frame (occluder whips past, blurred 18 px), down the corridor (moon stripes slide across at parallax 0.6), into the bedroom, house bezier, `CameraMotionBlur` shutterAngle 120 on the first 12 frames. Rings from drips 4-5 overtake the camera along the walls, lighting the calligraphy frame and the console as they pass.
- **Anchors «الحنفية» → «الليل»:** **«الحنفية تعدّ معك الليل؟»** 96 px white over the corridor wall (set type, parallax 0.8), «الليل» orange. Each word lights up as a ring passes it.
- Lands in the bedroom: the phone on the nightstand lights face-up showing the time **«٢:١٤»** (white 72 px on the lock screen); the duvet turns over (no person shown, only the duvet's movement). A ring reaches the glass of water: its surface trembles. SFX `duvet-rustle`, distant drips continue (filtered, quieter).

### S3 - The fix (4.60-9.50 s, f 138-285)
- **Transition:** whip pan back left down the corridor (8 f, motion blur) to the bathroom, now with a warm work light (orange-white `#FFE2C4` lamp clipped on the mirror: light only, no wiring) so the room warms up.
- **Anchor «تصليح»:** a navy sleeve with orange cuff enters with a spanner; lever off, cartridge turns (rotate 90°, 12 f), lever back on. Big type upper band: **«تصليح الخلاط اللي ينقّط»** 88 px white, «ينقّط» orange.
- **Anchor «ينقّط» + 6 f:** the last drop forms… and pulls back up into the spout (reverse, 10 f). SFX `spanner-ratchet` x2 then `drip-reverse` (a gentle suck-back).
- **Anchor «واحد من ثلاث»:** the sound rings in the room shrink back to zero and vanish = silence. Orange pill **«من قائمة زيارة الشتاء»** (44 px, no price) + line **«واحد من ٣ إصلاحات صغيرة»** 60 px.
- **Anchor «الشتاء» end + 8 f:** check pop on the dry spout (`check-pop`).

### S4 - A part? Your call (9.50-15.00 s, f 285-450)
- **Transition:** match cut: the check circle becomes the round camera bump of a phone in a hand (navy sleeve) held over the old cartridge.
- Phone UI (labelled «محادثة توضيحية» 30 px), bubbles 52 px:
  - Anchor «قطعة»: incoming bubble with a photo of the cartridge + **«الخلاط يبي قطعة. هذي صورتها»**. SFX `msg-received`.
  - Anchor «صورتها»: second line in the same bubble **«والقطعة بفاتورة المحل. توافق؟»**.
  - Anchor «المكتوبة»: outgoing bubble **«موافق»** (SFX `msg-sent`), small orange tick draws.
- **Type upper band:** anchor «ولو»: **«يبي قطعة؟»** 104 px; anchor «وما تنركّب»: **«ما تنركّب إلا بموافقتك المكتوبة»** 80 px, «المكتوبة» orange.
- Camera: slow push 1.0 → 1.06; the moonlight stripes drift across the phone.

### S5 - Record the drip (15.00-20.00 s, f 450-600)
- **Transition:** the phone tilts and we see its screen full: WhatsApp-style voice-note recorder. 
- **Anchor «سجّل»:** the record button (orange circle) pulses; a live waveform draws along the bar, each spike matching a drip (the S1 rings collapse into the waveform's spikes: shape match). SFX `rec-start`, faint drips under.
- **Anchor «وأرسله»:** voice-note bubble flies up (`msg-sent`). **Anchor «واتساب»:** delivery ticks turn orange.
- **Type:** **«سجّل صوت التنقيط… وأرسله واتساب»** 96 px white, «واتساب» orange.
- **17.8-19.2 s:** reply **«وصل 👍 وش حيّك؟»** (`msg-received`).
- **19.2-20.0 s:** screen zooms to fill, its dark UI becomes the navy end card.

### S6 - End card (20.00-23.00 s, f 600-690)
`<EndCard world="day06" offerPill>`: pill **«زيارة الشتاء»** (no price); CTA **«سجّل التنقيط وأرسله واتساب»**, «واتساب» orange; **«053 996 3335»**; **«نرد عربي وEnglish»** · **«داخل مدينة الرياض»**. Glow: moonlight 12 %. Sting.

## SFX cues
`drip-night-1..5` f 0, 22, 44, 66, 88 (timed to VO «تِك») · `whoosh-track` f 48 · `duvet-rustle` ~3.8 s · `whoosh-whip` S3 in · `spanner-ratchet` x2 L2 «تصليح» · `drip-reverse` L2 «ينقّط» · `check-pop` L2 end · `msg-received` L3 «قطعة» · `msg-sent` L4 «المكتوبة» · `rec-start` L5 «سجّل» · `msg-sent` L5 «وأرسله» · `msg-received` 17.8 s · `logo-sting` 20.0 s. Room tone: night silence + faint fridge hum far away. Bed: very sparse, enters only at S3 (the fix warms the film).

## Rules check
No price on frames (R7) pass · offer pill only, day 06 before 7 Jan (R3) pass · part with shop invoice and written approval only pass · work light shown as light only, no wiring or sockets (R5) pass · no speed/24h claim (a 2 a.m. scene shows the problem, not a night callout: VO promises nothing about night service) pass · labels on chat and film pass.
