<!-- model=gemini-helium usage=[{"modality": "TEXT", "tokenCount": 730}, {"modality": "AUDIO", "tokenCount": 2717}] files=['mix_v5.mp3', 'score_only.mp3'] -->
### 1) Music
- **Believable vs. MIDI:** Behind VO and SFX on a phone it mostly passes, but in `score_only` both cues sound like a clean, tightly quantized sample-library mockup rather than a live Riyadh session. Rigid grid timing, flat velocity curves, and a static dry room give it away—especially after the opening bars of each cue.
- **Weakest instruments & exact fixes:**
  - **Fretted lute (weakest):** Sounds thin, keyboard-plucked, and dead-even in decay, with none of the micro-timing, pick variation, or natural resonance of a real player. *Fix:* humanize velocities (±15–20%) and drag notes slightly off-grid, soften `2.5–4 kHz` by 2–3 dB, vary decay/articulation, and thin repeated notes.
  - **Marimba (close second):** Bright, plinky, and robotic in its busy repeating pattern (most noticeable in Cue 2). *Fix:* roll off attack harshness around `3–5 kHz`, lower velocity on off-beats, and drop note density under speech.
  - **Claps:** Very dry/stock-tight; a touch of micro-spread (tiny timing offsets between layers) and a gentle `4 kHz` shelf down would stop them sounding brittle.
- **Cue 1 comedic build (`0:00–13.55`):** Structurally yes—adding layers climbs nicely and the hard dead-cut on the falling heater at `13.55` is great comedy. On its own, though, the music escalates fairly politely; the SFX crashes do most of the frantic heavy lifting.
- **Cue 2 relief & Gulf feel (`30.49–52.4`):** Yes—the major lift feels like immediate relief, and the 3+3+2 pulse reads Gulf without turning into desert cliché. Slightly generic upbeat-explainer at full tilt (`30.5–37s`, `42–46s`) mostly because of the bright marimba/clap groove.
- **Final button (`~52.0–52.4`):** **Slightly unsatisfying and a beat too late.** There is a noticeable pause after *"أبوك"* ends (`~50.8s`), and the stinger itself is crisp/thin rather than a firm comedic wink.

---

### 2) Masking & Exact Transcriptions
- **`3.4–5.2`:** **"ترى مكيف الصالة كله غبار"** — mostly intelligible, **but** the crash/rattle tail (`~3.1–4.1`) sits directly over **"ترى مكيف"**, forcing a slight catch-up.
- **`5.1–6.8`:** **"و[مسكة / مكتبة؟] بابي طاحت"** — **weakest line in the spot.** Because of the frantic high-pitched delivery crammed straight onto the tail of *"غبار"* at `5.1`, the noun consonants smear and are genuinely ambiguous on first listen (*"بابي طاحت"* is clear; the broken object is not).
- **`12.2–13.6`:** **"شيّكوا على السخان"** — clear overall, though **"شيّكوا"** launches tight out of the preceding crash tail (`~11.4–12.1`) and the heater impact at `13.55` butts right against the tail of **"السخان"**.
- **`24.5–29.5`:** **"بمئتين وتسعة وأربعين ريال، شامل الضريبة. — الحبة؟ — لا، الزيارة..."** (cuts off mid-*"الزيارة كلها"*, which finishes just before `30.5`). **No masking at all**—music is out and every word is crisp.
- **`37.3–41.4`:** **"أي ريال زيادة بدون موافقتك المكتوبة... الزيارة مجانية."** **Cleanest music-backed section**—thinning the arrangement lets the guarantee breathe effortlessly.
- **`42.2–45.9`:** **"صور اللي خربان، واكتب اسم حيك، وأرسلها لنا واتساب."** Intelligible, **but** the returning claps/marimba/lute crowd `2–5 kHz` just enough to make **"اسم حيك"** and **"وأرسلها"** slightly busier than ideal.

---

### 3) Balance Against Speech (30–46s)
- **`30.5–37.3` (Services):** VO stays clearly on top, though the dense marimba/claps/lute run slightly hot beneath a fast Arabic list. Dropping music ~1.5–2 dB (or dynamic EQ ducking `1.5–4 kHz` keyed to VO) will make the copy pop effortlessly.
- **`37.3–41.4` (Guarantee):** **Nailed.** Pulling the groove down sells trust and clarity.
- **`42.2–46.0` (WhatsApp CTA):** The energy jump is right creatively, but the upper-mid percussion/plucks crowd the VO a bit too closely. Apply the same light ducking/carve as `30.5–37.3`.
- **SFX (30–46s):** Non-intrusive; music presence is the only real competitor here.

---

### 4) Phone-Speaker Issues
- **Harsh/spiky (`2.5–6 kHz`):** Metallic crash peaks (`3.2–4.1`, `11.3–12.0`, `13.55`, and especially the tower collapse `19.3–21.5`) will pierce or trigger phone limiting at high scroll volume. The shouted child/girl line (`5.1–6.8`) is borderline sharp, and the dry clap/marimba transients in Cue 2 can read brittle/clacky.
- **Boxy/thumpy (`120–250 Hz`):** Slight low-mid crowding between the warm male VO and the darbuka/pizzicato body during `30.5–37s`. Keep impact thuds tight below `200 Hz` rather than boxy.
- **Pacing/edits:** The cramped entry at `5.1` hurts intelligibility; the dead gap between *"أبوك"* (`~50.8`) and the final button (`~52.0–52.4`) risks feeling like a Snapchat stall before viewers swipe away.

---

### 5) Three Changes That Matter Most
1. **Clean up `5.1–6.8` and tame crash harshness (`3.2–4.1`, `11.4–12.1`, `19.3–21.5`):** Give the `5.1` line a cleaner gap/breath (`~80–120 ms` + subtle `2–4 kHz` presence/de-harshing so the noun reads on first pass), and carve `3–5 kHz` + tighter peak limiting on the metal crashes so they slam without piercing a phone speaker or stepping on *"ترى مكيف"* and *"شيّكوا"*.
2. **De-MIDI the lute/marimba and carve Cue 2 under VO (`30.5–37.3`, `42.2–46.0`):** Humanize velocity/timing on the lute and marimba, soften `2.5–4 kHz` transient bite, and duck the music ~1.5–2 dB (or dynamic mid-carve) under the services list and WhatsApp CTA.
3. **Tighten and weight the final button (`~50.8–52.4`):** Pull the stinger ~0.4–0.6s closer to *"أبوك"* and anchor it with a firmer low-mid *dum*/pizz hit so the joke lands decisively before the swipe.