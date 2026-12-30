# Day 01 v2 storyboard - «قائمة بعدين» (Thu 31 Dec 2026)

Source record: [../../../ads/day-01-2026-12-31.md](../../../ads/day-01-2026-12-31.md). Look: [../look/bible.md](../look/bible.md). Offer day (249 visit): offer stays in caption and pinned comment only; **no price, no 249, no ريال on any frame**.

- Length: **23.0 s** (690 frames @ 30 fps), 1080x1920.
- World: one villa at the last sunset of 2026. Warm sand `#E9DCC6`, tile `#D7C7AE`, window dusk `#F2A65A` → `#5B4A7A`, chrome `#C8CED4`, sticky-note orange `#DB5224` with a lighter top band `#F07A4E`. Type navy `#14385C` on light, white on the dusk sky.
- **Signature move: the dollhouse pull-out.** From an extreme close-up of one drop, one continuous camera pull reveals the whole villa as a cut-away section (roof, upper floor, ground floor) filling the 9:16 frame; orange «بعدين» sticky notes are stuck all over it, and the visit ticks them off one by one.

## VO (fixed)

| Line | Text | Est. start-end (s) |
|---|---|---|
| L1 | «آخر يوم بالسنة… وللحين الحنفية اللي قلت عنها بعدين تنقّط؟» | 0.40-3.90 |
| L2 | «زيارة وحدة تخلّص لك قائمة بعدين: ثلاث إصلاحات صغيرة، وغسيل لين أربع مكيفات، وفحص للسباكة والسخان.» | 4.30-10.70 |
| L3 | «قبل نجيك نأكد لك وش ينصلح، والقطع بموافقتك المكتوبة.» | 11.10-14.90 |
| L4 | «صوّرها وأرسلها لنا واتساب.» | 15.30-17.10 |

Times are estimates for blocking. Every cue below names its **anchor word**; the build reads real times from `../day-01/audio/timeline.json` and places cuts 2 frames before the anchor's start (bible §8). If the real VO runs longer, the end card start slides with L4's end + 2.9 s; film length = end card start + 3.0 s, max 25 s.

## The villa set (built once, used by shots 1-4)

A cut-away section 1080 wide x 2400 tall (camera frames 1080x1920 of it at scale 1, more when pushed in). Back to front:

- **L0 sky:** dusk gradient, low sun disc `#FFD08A` at the left edge, palm silhouettes `#5B4A7A` behind the roof parapet.
- **L1 structure:** sand-stone section walls with step-profile gypsum cornice in each room; slab lines `#BFAE93`.
  - **Roof (y 0-520):** parapet with triangular crenellation, water tank, the water heater's cold/hot pipe run coming down into the bathroom below (pipes and valves only: no cable, no plug, no switch).
  - **Upper floor (y 520-1260):** right: bathroom (beige porcelain wall tiles 60x120, vanity, chrome basin mixer, mirror, shattaf by the WC); left: bedroom with **two** wall-split ACs.
  - **Ground floor (y 1260-2100):** majlis with sadu strip along floor cushions (جلسة أرضية), dallah and finjan tray, **two** wall-split ACs, mashrabiya window throwing a patterned gold light wedge on the floor; far right: the entrance with a wooden door and brass handle.
- **L2 furniture**, **L3 hero objects** (mixer, door handle, shattaf, ACs, heater pipe valve), **L4 foreground:** a hand towel edge (bathroom), a palm leaf (majlis window), always 12-16 px blur.
- **Sticky notes «بعدين»:** six orange notes, handwritten-style text «بعدين» in white Plex Bold 44 px rotated -6° to +8°: on the mirror (by the mixer), on the shattaf, on the door handle, on one upper AC, on one majlis AC, on the heater pipe. Each flutters (rotate ±2°, noise-driven) while the camera moves.
- **Grain** 5 %, dust motes in the sun wedges.

## Shots

### S1 - Hook: the drop (0.00-2.00 s, f 0-60)

- **Frame 0 (scroll-stopper, it must read as a still):** extreme close-up, the chrome spout fills the upper 45 % of frame, warm gold sun rim-light on its lip; a fat water drop (`#BFE3EE` body, white specular, refracting a tiny upside-down sunset) hangs from the spout, 240 px tall, already swollen, centred x 560 y 760. Basin's wet surface below with 3 old ripple rings still fading. Type already on: **«آخر يوم بالسنة…»** 116 px, 700, navy, y 260-420, right-aligned at x 930.
- **f 0:** SFX `drip-1` (big, close, with a small bathroom reverb tail). The drop releases on f 0, falls with `Trail` motion blur (5 layers), hits the basin on f 9: splash crown (6 droplets, `@remotion/paths` arcs) + ring expands from 40 px to 900 px over 24 frames.
- **f 12-20 (anchor L1 «آخر»):** snap push 1.00 → 1.18 on the next forming drop (8 frames, motion blur) so the opening moves hard in the first half-second.
- **f 30-58 (anchors «وللحين» → «تنقّط»):** second line enters word-group by word-group under the first, 96 px: **«وللحين تنقّط؟»**, with **«تنقّط؟»** sweeping to orange on «تنقّط»'s start; the second drop falls on the same frame as «تنقّط» starts (SFX `drip-2`, softer). The splash ring from drop 1 still expanding underneath = no static frame.
- **Caption track:** off in the hook (rule: hook type does the job).

### S2 - The sticky note (2.00-4.20 s, f 60-126)

- **Move:** rack focus + pull. The mirror above the basin comes into focus (blur 10 → 0 px over 12 frames) while the spout goes soft (0 → 8 px); camera eases back 1.18 → 0.92 and tilts up 180 px.
- **Reveal:** on the mirror, the orange sticky note **«بعدين»** (now 300x300 px on screen, hero size), slightly curled at the corner, the mirror reflecting the dusk window.
- **Anchor «قلت عنها بعدين»:** on «بعدين» start, the note flaps once (rotate +6° and back, `spring({damping: 12})`) and a duplicate type line pops below it, 92 px: **«اللي قلت عنها «بعدين»»** with «بعدين» orange. SFX `paper-flap`.
- **Exit (f 112-126, gap before L2):** the line slides off right with the camera's start of the next move. SFX `whoosh-up` begins f 116.

### S3 - The dollhouse pull-out (4.20-6.60 s, f 126-198)

- **Move (signature):** continuous pull-out from scale 0.92 on the bathroom to scale 0.80 on the whole villa section (bottom of the set leaves room for type), 26 frames, house bezier, `CameraMotionBlur` shutterAngle 120 for the first 10 frames. Parallax: sky moves least, foreground towel edge sweeps out of frame left. Lands 2 frames before L2 «زيارة».
- **Revealed frame:** the full villa cut-away at sunset fills the frame from y 200 to y 1500; six orange «بعدين» notes dot it, all fluttering. The sun drops 20 px over the shot (last sunset).
- **Type (in the sky above the roof, white, set type with 0.8 parallax):** anchor «زيارة»: **«زيارة وحدة»** 112 px; anchor «تخلّص»: second line **«تخلّص قائمة «بعدين»»** 84 px, «بعدين» orange.
- **Life:** dallah steam curl in the majlis, AC louvres idle-swing, motes in the mashrabiya light.
- SFX: `whoosh-up` resolves on «زيارة»; room tone crossfades from bathroom reverb to open-air evening.

### S4 - Four checks (6.60-10.90 s, f 198-327)

The camera pushes to each zone of the villa in turn (short 14-frame pushes, scale 0.80 → 1.05 toward the zone, then re-frame to the next with a 12-frame lateral/vertical move). In each zone a navy sleeve with an orange cuff stripe (the technician's arm, no face) peels the sticky note; the note crumples and the orange **check circle** pops in its place (`@remotion/shapes` circle 150 px, `evolvePath` tick 8 frames, `spring({damping: 12, stiffness: 180})`). A list builds in the lower safe band (y 1040-1480), right-aligned, 56 px, 600, navy on a 92 % sand panel that slides up with row 1 (the panel enters with the row, never empty):

| Beat | Anchor word | Camera on | Peel + check | List row text | SFX |
|---|---|---|---|---|---|
| C1 | «ثلاث» | bathroom: mixer, shattaf, then the entrance door handle (three notes peel in a 4-frame ripple) | three small checks, then they merge into one big check over the bathroom | **«٣ إصلاحات صغيرة»** | `peel` x3 rapid + `check-pop-1` |
| C2 | «وغسيل» | upper bedroom + majlis ACs (vertical move down past the slab): louvres open, a fine water mist sweeps each unit, the dust flecks fall away | check over the four ACs (four small mist puffs, one check) | **«غسيل لين ٤ مكيفات»** | `spray-mist` + `check-pop-2` |
| C3 | «للسباكة» | the pipe run from the tank down the wall into the bathroom: a light sweep runs along the pipes (orange 30 % glow travelling) | check on the pipe junction | **«فحص السباكة»** | `pipe-flow` (soft water rush) + `check-pop-3` |
| C4 | «والسخان» | up to the roof heater's valve (the cold/hot inlet only) | last note peels, check pops | **«فحص السخان»** | `check-pop-4` (brightest, a step up in pitch) |

- Each list row enters on its anchor word (rise 40 px + blur 8 → 0, 9 frames); rows stack top to bottom, four max. Row 1 enters with the panel.
- **On-screen title above the list** (replaces the S3 sky type with a wipe from the first peeled note's crumple): **«زيارة وحدة فيها:»** 72 px.
- At C4 + 10 frames: all four checks pulse once together (scale 1.0 → 1.1 → 1.0), the villa's sky warms 5 %. Hold ≥ 0.6 s after «والسخان» ends.
- **Match cut out (f 315-327):** the C4 check circle grows and the camera pushes into it; the white circle becomes the round WhatsApp-style avatar ring on the phone in S5 (shape match).

### S5 - Scope first, parts by written approval (10.90-15.10 s, f 327-453)

- **Setting:** majlis cushion, close; a hand in a white thobe cuff holds a phone, the phone 70 % of frame height, tilted 4°, sadu strip and finjan tray soft (8 px) behind; the gold mashrabiya pattern falls across the hand.
- **Phone UI** (white chat, navy header «تاورينج ستراكشر», small label «محادثة توضيحية» 30 px under the header): bubbles set big, 52 px:
  - On anchor «قبل» (L3 start): outgoing bubble with a photo thumbnail of the dripping mixer + text **«الحنفية والمقبض والشطّاف»**. SFX `msg-sent`.
  - On anchor «نأكد»: incoming bubble **«ينصلحون بالزيارة ✓»**. SFX `msg-received`.
  - On anchor «والقطع»: incoming bubble **«الخلاط يبي قطعة: نرسل لك صورتها، ولا تنركّب إلا بموافقتك.»** (52 px, wraps to 3 lines inside the bubble).
  - On anchor «المكتوبة»: outgoing bubble **«موافق»** types in letter by letter (6 frames), SFX `msg-sent-2`; a small orange tick seal draws next to it.
- **On-screen beat type** (upper band, y 230-560, outside the phone, on the warm majlis wall, navy): anchor «قبل»: **«قبل نجيك…»** 96 px; anchor «نأكد»: **«نأكد لك وش ينصلح»** 84 px, «وش ينصلح» orange; at anchor «والقطع» this line breaks into **«والقطع بموافقتك المكتوبة»** 84 px, «المكتوبة» orange (the words morph by exit-rise / enter-rise with 4-frame overlap).
- **Camera:** slow push 1.00 → 1.08 across the shot plus drift; a rack focus at «والقطع» from the phone (sharp) to the type (sharp) with the phone going 3 px soft, then back at «المكتوبة».
- Hold 0.6 s after «المكتوبة».

### S6 - Shoot it, send it (15.10-20.00 s, f 453-600)

- **Transition in:** whip pan right with motion blur (6 frames) from the majlis back up to the bathroom (we are the phone now): **phone camera viewfinder** framing the dripping mixer from S1 (callback), corner brackets, the drop forming again.
- **Anchor «صوّرها»:** shutter: white flash 3 frames + `camera-shutter` SFX; frame freezes; the photo shrinks (16 frames, house bezier) into a chat thumbnail in a WhatsApp-style compose bar.
- **Anchor «وأرسلها»:** send button (orange circle) pops, the thumbnail flies up as a bubble. SFX `msg-sent` + short `whoosh-send`.
- **Anchor «واتساب»:** two delivery ticks turn orange; type in the upper band: **«صوّرها وأرسلها واتساب»** 104 px, 700, white on a navy 85 % band that unrolls right→left with the words (anchors «صوّرها», «وأرسلها», «واتساب»), «واتساب» orange.
- **17.6-19.2 s (no VO):** incoming bubble **«حيّاك 👋 وش حيّك؟»** pops (SFX `msg-received`), the drop in the photo keeps dripping as a live thumbnail (life in the hold). Caption track off.
- **19.2-20.0 s:** the phone screen zooms to fill the frame (scale to 2.4 in 22 frames, house bezier), its white UI darkens through brand navy: this *is* the end-card ground (no cut to navy from nothing).

### S7 - End card (20.00-23.00 s, f 600-690)

Shared `<EndCard>` (bible §10), world `day01` (gold dusk glow top-right):
- Logo sting: swoosh draws, tower bars rise, wordmark. SFX `logo-sting`.
- Pill above CTA: **«زيارة الشتاء»** (orange outline pill, 44 px, offer day, **no price**).
- CTA 84 px: **«أرسل صور الأعطال واتساب»**, «واتساب» orange.
- WhatsApp pill: **«053 996 3335»**.
- Small lines: **«نرد عربي وEnglish»** · **«داخل مدينة الرياض»**.
- «المشاهد توضيحية» stays bottom-left as through the whole film.

## SFX cue list (for `timeline.json`)

| Cue | At (anchor) | Character | Gain |
|---|---|---|---|
| `drip-1` | f 0 | fat close drop, bathroom reverb, slightly exaggerated | -6 dB |
| `drip-2` | L1 «تنقّط» | smaller drop | -10 dB |
| `paper-flap` | L1 «بعدين» | sticky note flick | -14 dB |
| `whoosh-up` | f 116 → L2 «زيارة» | airy rising whoosh for the pull-out | -12 dB |
| `peel` x3 | L2 «ثلاث» (4-frame ripple) | sticky note peel | -14 dB |
| `check-pop-1..4` | «ثلاث», «وغسيل», «للسباكة», «والسخان» | soft wooden pop + bright tick, pitch steps up each time | -10 dB |
| `spray-mist` | L2 «وغسيل» | light water mist | -16 dB |
| `pipe-flow` | L2 «للسباكة» | short soft water rush in pipe | -16 dB |
| `toolbox-clack` | under C1 (the technician's sleeve enters with a toolbox latch flick on the first peel) | metal latch clack | -14 dB |
| `msg-sent` / `msg-received` / `msg-sent-2` | L3 «قبل», «نأكد», «المكتوبة» | phone UI blips (original, not a WhatsApp sample) | -12 dB |
| `whoosh-whip` | S6 in | fast whip | -12 dB |
| `camera-shutter` | L4 «صوّرها» | phone shutter | -10 dB |
| `whoosh-send` | L4 «وأرسلها» | short send swoosh | -14 dB |
| `msg-received` | 17.6 s | reply blip | -12 dB |
| `logo-sting` | f 600 | swoosh rise + 3 ticks + warm resolve chord | -8 dB |

Music bed: warm, sparse oud-pluck + soft pad, 92 bpm, ducks under VO, resolves into the sting. Room tone: bathroom (S1-S2, S6), open evening (S3-S4), majlis soft (S5).

## Rules check (storyboard)

| Check | Result |
|---|---|
| No price / 249 / ريال on any frame (R7) | pass: offer only in caption and pinned comment; end card pill says «زيارة الشتاء» only |
| Electrical (R5) | pass: heater shown only by its water valves and pipes, no cables, sockets, switches or panels; ACs shown being washed only |
| Payment after service (R1), installments (R2), retired offer name (R4), concealed cistern (R6) | pass: none |
| Claims | pass: no speed, warranty, counts or "best"; chat labelled «محادثة توضيحية»; whole film labelled «المشاهد توضيحية» |
| Scope (live page) | pass: 3 small repairs, up to 4 wall-split ACs, visual plumbing and heater check, parts only with written approval |
| Type sizes | hook 116/96, beats 84-112, list 56, chat 52, small 40-44, label 30 |
