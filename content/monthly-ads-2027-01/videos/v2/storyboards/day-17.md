# Day 17 v2 storyboard - «لمعة الرخام» (Sat 16 Jan 2027)

Source record: [../../../ads/day-17-2027-01-16.md](../../../ads/day-17-2027-01-16.md). Look: [../look/bible.md](../look/bible.md). **No offer, no price.** Service: floor and glass cleaning, marble and porcelain polishing (جلي وتلميع). Honest limits on screen: not every floor suits polishing, we look first; some stains may not all come out. The polishing is a drawing tagged «مثال توضيحي»; no before/after presented as Towering work.

- Length: **22.5 s** (675 f). World: majlis marble floor, marble white `#F3F1EE` with veins `#B9B4AE`, dulled state grey film `#CFCBC5` at 40 %, gold reflections `#E8C98A` from the window and a brass lantern, cushions cream with sadu red strip. Type navy, key words orange.
- **Signature move: the reflection reveal.** A worm's-eye camera skims the floor. Dull, the floor reflects nothing; as the polish pass sweeps, the room appears mirrored in the floor, and the film's type is written *in the reflection*: blurred and dull before, sharp and readable after.

## VO (34 words, ~15 s of speech)

| Line | Text | Words | Est. (s) |
|---|---|---|---|
| L1 | «رخام المجلس طفى لمعانه؟» | 4 | 0.50-2.40 |
| L2 | «قبل أي شي: مو كل أرضية تناسب الجلي، نشوفها أول ونقول لك.» | 12 | 2.90-7.70 |
| L3 | «جلي وتلميع للرخام والبورسلان.» | 4 | 8.30-10.20 |
| L4 | «وبعض البقع ممكن ما تطلع كلها، ونقول لك قبل نبدأ.» | 10 | 10.80-15.10 |
| L5 | «صوّر الأرضية وأرسلها واتساب.» | 4 | 15.60-17.40 |

End card at L5 end + 2.1 s (≈ 19.5 s).

## Set
Camera 6 cm above the floor looking across the majlis. L0 back wall and window (gold dusk), L1 sadu strip and floor cushions (جلسة أرضية), a dallah tray, the lantern, L2 the near cushions, L3 hero: the marble floor plane in perspective (fills the lower 60 % of frame) with its reflection layer (the room flipped, blur 0-14 px, opacity 0-55 % = the "shine" value), L4 foreground: a cushion tassel (blur 16 px). Specular band FX: a soft white diagonal band that travels across polished areas. Grain 4 %.

## Shots

### S1 - Hook: the dull floor (0.00-2.70 s, f 0-81)
- **Frame 0:** extreme low angle, the dull floor fills the bottom 60 %, a fingertip (thobe cuff) draws a line through the grey film and the line *shines* gold: one bright stripe of reflection in a dull floor. That stripe is the scroll-stopper. Type on: **«رخام المجلس…»** 112 px navy, y 240.
- **f 0-20:** the finger stripe draws right → left (`evolvePath`-driven mask), SFX `finger-squeak` (soft) + `shimmer`.
- **Anchor «طفى»:** line 2 **«طفى لمعانه؟»** 116 px; the type's own reflection appears under it in the dull floor: barely there (blur 12 px, 15 %). «لمعانه» orange.
- Camera skims forward 1.0 → 1.1 (dolly, low).

### S2 - Look first (2.70-8.00 s, f 81-240)
- **Move:** rack focus to a single tile close (magnifier ring drawn in white 6 px, 520 px across) as the camera glides to it.
- **Anchor «قبل»:** **«قبل أي شي:»** 92 px; **anchor «مو كل»:** **«مو كل أرضية تناسب الجلي»** 76 px, «مو كل» orange.
- Inside the magnifier: the tile's surface texture (veins, micro-scratches) and a «؟» badge; **anchor «نشوفها»:** the «؟» rotates into an orange check (`check-pop`). **Anchor «ونقول لك»:** type **«نشوفها أول… ونقول لك»** 84 px.
- SFX `magnifier-glint`, `check-pop`.

### S3 - The polish pass (8.00-10.60 s, f 240-318)
- Tag «مثال توضيحي» 30 px top-left of the floor area throughout S3-S4.
- **Anchor «جلي»:** a round floor polisher pad (the machine body cropped above frame, only the pad and a navy sleeve's arm on the handle) sweeps right → left across the floor in one 40-frame arc. Behind it: the grey film lifts, and the **reflection layer resolves** (blur 14 → 0, opacity 0 → 55 %): the lantern, window and cushions mirror in the floor; the specular band runs along behind the pad. SFX `polisher-hum` rising + `swish`.
- **Type in the reflection (signature):** the line **«جلي وتلميع»** 120 px navy stands upright above the floor and its mirror image sharpens in the polished marble as the pad passes; anchor «للرخام والبورسلان»: **«للرخام والبورسلان»** 72 px, «للرخام» orange.
- Sparkles (`@remotion/shapes` 4-point stars, 3-6 of them, 10-frame lives) on the reflection of the lantern.

### S4 - Honest about stains (10.60-15.40 s, f 318-462)
- **Move:** camera rises to 30 cm and tilts down on one tile with a brown tea stain (soft-edged, `#A27C5B` 35 %).
- **Anchor «البقع»:** the pad passes once: the stain fades to 60 %… **anchor «ممكن ما تطلع»:** second pass: fades to 35% and stays (a faint ghost remains). Type **«وبعض البقع… ممكن ما تطلع كلها»** 84 px, «ما تطلع كلها» orange.
- **Anchor «ونقول لك»:** type morphs to **«ونقول لك قبل نبدأ»** 96 px. Camera holds with drift; the specular band slides across once more (life).
- SFX `swish` x2, `soft-tone-down` (a gentle honest note, not a fail sound).

### S5 - Shoot the floor (15.40-19.50 s, f 462-585)
- **Transition:** the specular band grows into a full-frame white flash that is the phone's shutter (shape match). 
- Phone in hand above the floor, viewfinder framing the majlis floor. **Anchor «صوّر»:** shutter; **«وأرسلها»:** photo to chat («محادثة توضيحية»), with an added chip **«المساحة تقريبًا؟»** from the reply side; **«واتساب»:** ticks orange.
- **Type:** **«صوّر الأرضية… وأرسلها واتساب»** 92 px, «واتساب» orange.
- **18.6-19.5 s:** phone zooms to fill → navy.

### S6 - End card (19.50-22.50 s, f 585-675)
`<EndCard world="day17">`: CTA **«صوّر الأرضية وقل لنا المساحة»**, «المساحة» orange; **«053 996 3335»**; **«نرد عربي وEnglish»** · **«داخل مدينة الرياض»**. Glow: gold 12 %. Bonus: the logo's reflection appears faintly under it for 20 frames (callback), then fades.

## SFX cues
`finger-squeak` + `shimmer` f 0 · `magnifier-glint` L2 «قبل» · `check-pop` L2 «نشوفها» · `polisher-hum` + `swish` L3 «جلي» · `sparkle-tick` x4 · `swish` x2 L4 · `soft-tone-down` L4 «ممكن» · `camera-shutter` L5 «صوّر» · `msg-sent` «وأرسلها» · `logo-sting` 19.5 s. Room tone: majlis soft. Bed: warm oud + glassy pad that opens up at S3.

## Rules check
No offer/price (R3, R7) pass · limits stated on screen (not every floor, look first, stains may not all come out) pass · polishing tagged «مثال توضيحي», no before/after claimed as Towering work (G-05) pass · no warranty or "best" pass · polisher shown by pad and handle only, no cords or sockets (R5) pass.
