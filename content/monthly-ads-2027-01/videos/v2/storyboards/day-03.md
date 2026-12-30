# Day 03 v2 storyboard - «فلتر الدفا» (Sat 2 Jan 2027)

Source record: [../../../ads/day-03-2027-01-02.md](../../../ads/day-03-2027-01-02.md). Look: [../look/bible.md](../look/bible.md). Offer day (249 visit): offer only in caption and pinned comment; **no price, 249 or ريال on any frame**. Heat mode is a planning assumption: the film asks, it claims nothing about AC performance.

- Length: **23.0 s** (690 f). World: off-white bedroom `#F4F1EC` / `#E6E1D8`, late winter afternoon, a low white sun beam with dust motes; dust grey `#9AA3AD`; clean-mesh blue `#BFE3EE`. Type navy, key words orange.
- **Signature move: the dive through the filter.** The camera flies into the AC's louvres and through the filter mesh at macro scale, where summer dust is a landscape of grey fluff; a water mist sweeps it clean and the camera flies back out through clean mesh.

## VO (33 words, ~14.5 s of speech)

| Line | Text | Words | Est. (s) |
|---|---|---|---|
| L1 | «الليلة بتشغّل المكيف دفا… متى آخر مرة انغسل فلتره؟» | 9 | 0.40-4.30 |
| L2 | «فلتره شايل غبار الصيف كله.» | 5 | 4.70-6.90 |
| L3 | «زيارة الشتاء فيها غسيل لين أربع مكيفات جدارية،» | 7 | 7.40-10.50 |
| L4 | «ومعها ثلاث إصلاحات صغيرة، وفحص للسباكة والسخان.» | 7 | 10.80-13.90 |
| L5 | «صوّر مكيفاتك وأرسلها لنا واتساب.» | 5 | 14.40-16.60 |

End card starts at L5 end + 3.4 s (≈ 20.0 s). Cuts read anchors from `../day-03/audio/timeline.json`.

## Set

Bedroom wall (L1) with step cornice, a white wall split AC (L3 hero, 860 px wide in the hero shot) above a window with sheer curtain (L2, moving gently), bed headboard and a folded sadu throw (L2), bedside lamp unlit, a remote on the nightstand (L4 foreground, blurred 14 px). Sun beam wedge from the window across the AC, motes drifting (noise). Grain 5 %.

## Shots

### S1 - Hook: the remote (0.00-2.00 s, f 0-60)
- **Frame 0:** extreme close-up, the AC's vent fills the top 55 % of frame, louvres closed, a thin grey dust line along the lip lit by the sun beam; a thumb on a remote enters from bottom-right (foreground, soft). Type on: **«الليلة بتشغّل»** 116 px, navy, y 240-400.
- **f 0:** SFX `remote-beep` (two-tone). **f 4:** louvres swing open (`spring({damping: 12})`), a puff of grey dust blows out toward camera and drifts across the whole frame (particles 2-14 px, noise-driven), catching the sun. SFX `ac-start` hum + `dust-puff`.
- **Anchor «المكيف دفا»:** second line **«المكيف دفا…»** 104 px; «دفا» orange with a warm heat-shimmer under it (displacement wobble 3 px).
- Snap push 1.0 → 1.2 on the dust cloud f 20-28 (motion blur).

### S2 - The question (2.00-4.50 s, f 60-135)
- **Move:** rack focus: dust in front goes soft (0 → 14 px) and the AC's front panel comes sharp; camera eases back to show the whole unit and window.
- **Anchors «متى» → «فلتره»:** **«متى آخر مرة انغسل فلتره؟»** 88 px in two lines in the upper band, «فلتره» orange; on «فلتره» the front panel lifts (hinge rotate -24°) and the filter slides up 140 px, dusty grey.
- SFX `panel-click` on the panel lift.

### S3 - Dive (4.50-7.20 s, f 135-216)
- **Move (signature):** push from scale 1.0 to 6.0 into the filter in 22 frames (`CameraMotionBlur` shutterAngle 160 on frames 0-14), lands 2 f before L2 «فلتره». Inside: macro mesh as a navy-grey grid of fibres (L2), heaped grey fluff "dunes" (L3, 3 depth layers with parallax), a few lint threads hanging (L4, blurred), motes floating.
- **Type set in the dust (set type, parallax 0.8):** anchors «فلتره» → «الصيف»: **«غبار الصيف كله…»** 104 px, as if pressed into the fluff, with «الصيف» orange; the dust drifts through the letters.
- Life: fibres sway, motes drift. SFX `whoosh-dive` + low muffled room tone.

### S4 - The wash (7.20-10.70 s, f 216-321)
- **Anchor «زيارة»:** an orange outline pill **«زيارة الشتاء»** (56 px, no price) enters top band.
- **Anchor «غسيل»:** a sheet of fine water mist sweeps right → left across the macro landscape (particle sheet, `#BFE3EE`, 25 % opacity), the fluff dunes break up and wash down out of frame; behind the mist the mesh is clean and bright, light pours through. SFX `spray-mist` building to `water-wash`.
- **Type:** **«غسيل لين ٤ مكيفات جدارية»** 84 px, «غسيل» orange, enters word by word with anchors «غسيل», «لين أربع», «مكيفات جدارية».
- **Move out:** at «جدارية» end + 4 f, the camera flies back out through the clean mesh (scale 6 → 0.7 in 20 frames, motion blur) to a wide of the bedroom where the clean filter slides home (SFX `panel-click`), the sheer curtain lifts in clean airflow.

### S5 - It's one of four (10.70-14.20 s, f 321-426)
- **Move:** pull continues into a slow lateral pan left (x -320 px, 3 s) along the bedroom wall: a second AC on the far wall (wide shot shows two units = "rooms").
- **List** on a sand-white panel (lower band y 1040-1480, 56 px, 600, navy), entering with row 1:
  - Row 1 (already ticked, orange check): **«غسيل لين ٤ مكيفات»** enters on L4 start.
  - Row 2 anchor «ثلاث»: **«٣ إصلاحات صغيرة»** + check pop.
  - Row 3 anchor «للسباكة»: **«فحص السباكة»** + check pop.
  - Row 4 anchor «والسخان»: **«فحص السخان»** + check pop.
- Title above: **«بزيارة وحدة:»** 72 px.
- SFX `check-pop-1..3` stepping up in pitch.

### S6 - Count your ACs (14.20-20.00 s, f 426-600)
- **Transition:** louvre-swing match cut: the AC louvre sweeps down across frame and becomes the edge of a phone held in a white-thobe hand (hand + phone 70 % frame height), bedroom soft behind.
- Phone camera viewfinder frames the AC; **anchor «صوّر»:** shutter flash 3 f (`camera-shutter`), photo drops into a chat (labelled «محادثة توضيحية» 30 px) as a bubble with a small orange counter badge **«٤»** (number of units, no price), SFX `msg-sent` on «وأرسلها».
- **Type (upper band):** **«صوّر مكيفاتك… وأرسلها واتساب»** 96 px, «واتساب» orange.
- **16.8-19.2 s (no VO):** reply bubble **«وصلت الصور 👍 وش حيّك؟»** pops (SFX `msg-received`); the curtain behind keeps moving.
- **19.2-20.0 s:** phone screen zooms to fill and darkens to navy = end-card ground.

### S7 - End card (20.00-23.00 s, f 600-690)
`<EndCard world="day03" offerPill>`: pill **«زيارة الشتاء»** (no price); CTA **«صوّر مكيفاتك وأرسلها واتساب»** with «واتساب» orange; pill **«053 996 3335»**; **«نرد عربي وEnglish»** · **«داخل مدينة الرياض»**; logo sting (SFX `logo-sting`). Glow colour: clean-mesh blue at 12 %.

## SFX cues
`remote-beep` f 0 · `ac-start` f 4 · `dust-puff` f 4 · `panel-click` L1 «فلتره» · `whoosh-dive` S3 in · `spray-mist`→`water-wash` L3 «غسيل» · `whoosh-out` S4 out · `panel-click` filter home · `check-pop-1..3` L4 «ثلاث», «للسباكة», «والسخان» · `camera-shutter` L5 «صوّر» · `msg-sent` L5 «وأرسلها» · `msg-received` 16.8 s · `logo-sting` 20.0 s. Bed: airy soft pad + light marimba, ducked.

## Rules check
No price/249 on frames (R7) pass · offer shown only as «زيارة الشتاء» pill, day 03 is before 7 Jan (R3) pass · wall-split ACs only, no central/concealed, no refrigerant pass · heater only as a list row, no electrical (R5) pass · no performance claim about heating pass · chat labelled, film labelled «المشاهد توضيحية» pass.
