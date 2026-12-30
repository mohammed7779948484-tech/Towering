# Day 11 (Sun 10 Jan 2027) v2: audio, «ريحة الدفا» (no offer)

This folder holds the complete audio for the remade day-11 9:16 video: voice, music, real-object sound effects, a cue timeline and a preview mix. Everything was made with ElevenLabs (MCP); the mix was done locally with ffmpeg and numpy. **Nothing here has been published.** The pipeline is the one used on days 01/03/06/09.

## Files

| File | What it is |
|---|---|
| `vo.wav` | VO stem: 48 kHz, 24-bit, mono, 23.6 s. First word at 0.40 s, last word ends at 20.08 s. Integrated loudness -16 LUFS. |
| `music.wav` | The bed, unducked. It enters at 3.57 s and is low-passed (as if heard through the haze) until 12.42 s, then opens up. |
| `music-ducked.wav` | The bed with the ducking envelope used in the preview mix. |
| `sfx/*.wav` | One file per effect, trimmed to ~5 ms before onset, normalised to a -1.5 dBFS peak. |
| `sfx-bus.wav` | All cues at their mix gains (reference). |
| `mix-preview.wav` | VO + ducked music + SFX bus, 23.6 s, stereo. |
| `timeline.json` | Every VO word with start/end, lines, SFX cues tied to words, music gains, margins, loudness, notes. |
| `raw/` | Original downloads: both takes of every line (and of the replaced L2), the music take, 2 takes of each new effect, and `shared_*` copies of effects from days 01/03/09. |
| `tools/` | `build.py` + `config.json` rebuild everything from `raw/`; `analyze.py`, `speechspan.py` measure takes; `generations.json` maps files to ElevenLabs generation ids. |

Rebuild: `python3 -I tools/build.py` from this folder.

## Voice

Ziyad - Natural Saudi Arabic (`pNGUEZc2WLum9bjP611g`, owner-approved), `eleven_v4`. L1 has `[curious]`, the rest `[warmly]`. 2 takes per line; the shorter by measured speech span was chosen unless noted.

| Line | Text spoken | Take | On the timeline (s) |
|---|---|---|---|
| L1 | قلبت المكيف دفا… وش هالريحة؟ | a (+3 dB trim) | 0.40 – 3.02 |
| L2 | له شهور واقف، والغبرة غالبًا بالفلتر وجوّاه. | v2 b | 3.83 – 7.45 |
| L3 | نغسل الفلتر، وننظف الوحدة، والتصريف لو احتاج. | a | 8.04 – 12.02 |
| L4 | وقبل نبدأ، نتفق على الشغل وسعره. | a (keeps the comma pause) | 12.54 – 15.38 |
| L5 | صوّر مكيفاتك وأرسلها واتساب، وقل كم واحد عندك. | a | 16.02 – 20.08 |

- Speech **17.62 s** (cap 18), 33 words, **1.87 words/s** (cap 2.3).
- Suggested film length **23.57 s** (VO end + 3.5 s, whole frames). End card from 20.58 s.
- **Hook:** the remote beep at 0.05 s and the louvres/air at 0.15 s move the film before the first word (0.40 s).
- **True-to-life moment:** after «وش هالريحة؟» he sniffs the air once (3.37 s).
- L1 was 4.5 dB under the other lines, so it is trimmed +3 dB; it still reads as a light question.
- L2 was first written «المكيف له شهور واقف، والغبرة غالبًا بالفلتر وجوّا الوحدة.»; at 4.8 s it pushed speech to 18.7 s, over the cap, so it was shortened and generated once more (L2v2). The first two takes are in `raw/`.

### Script changes from the storyboard (for the motion team)

The storyboard VO read the on-screen type. The voice now says it in other words:

| Storyboard VO | VO used |
|---|---|
| أول ما تشغّل الدفا… تطلع ريحة؟ | قلبت المكيف دفا… وش هالريحة؟ |
| المكيف نايم من الصيف، وغالبًا الغبار متجمّع بالفلتر وداخل الوحدة. | له شهور واقف، والغبرة غالبًا بالفلتر وجوّاه. |
| ننظف الفلتر، والوحدة الداخلية، وخط التصريف إذا احتاج. | نغسل الفلتر، وننظف الوحدة، والتصريف لو احتاج. |
| ونتفق معك على الشغل وسعره قبل نبدأ. | وقبل نبدأ، نتفق على الشغل وسعره. |
| صوّر المكيف وأرسل نوعه وعدده واتساب. | صوّر مكيفاتك وأرسلها واتساب، وقل كم واحد عندك. |

Anchor map: «تشغّل الدفا» → L1 «دفا»; «ريحة» → L1 «هالريحة» (the smoke word should land at ~2.2 s); «نايم» → L2 «واقف»; «وغالبًا» → L2 «غالبًا»; «وداخل الوحدة» → L2 «وجوّاه»; L3 «الفلتر», «وننظف», «والتصريف»; «ونتفق» → L4 «نتفق» (after «وقبل نبدأ»); «صوّر», «واتساب» unchanged; «نوعه وعدده» → «كم واحد» (the type stays as the on-screen chip).

The S4 on-screen type «نتفق معك على الشغل وسعره / قبل نبدأ» still says nearly the same words as L4 (that line is a required scope sentence). Suggest a different S4 card, for example «السعر قبل الشغل».

### Rules check

Day 11 is after 7 Jan: **no offer, no price, no figure spoken**. The scope line «نتفق على الشغل وسعره قبل نبدأ» is said (reordered). Cause hedged with «غالبًا»; no promise the smell goes; no refrigerant, no warranty; nothing electrical; no report promise.

## Transcription check (independent)

Each chosen take was attached as a fresh asset from its file URL and transcribed with Scribe v1.

| Line | Scribe heard | Result |
|---|---|---|
| L1 | قلبت المكيف دفء. وش هالريحة؟ | 5/5 («دفا» spelled «دفء»), 0.93 |
| L2 | له شهور واقف والغبرة غالبًا بالفلتر وجواه | 7/7, 0.78 |
| L3 | نغسل الفلتر وننظف الوحدة والتصريف لو احتاج | 7/7, 0.97 |
| L4 | وقبل نبدأ نتفق على الشغل وسعره | 6/6, 0.89 |
| L5 | صور مكيفاتك وأرسلها WhatsApp وقل كم واحد عندك. | 8/8, 0.95 |

Word times in `timeline.json` come from this transcription (±40 ms).

## Music

- `eleven_music_v2_5`, instrumental, 24 s, **1 take** (budget): soft felt piano, warm low pad, faint nylon-guitar harmonics, a far brushed riq, ~84 BPM, resolving piano chord.
- The take's own ending decays about 19.6 s into it, so the build delays its entry to 3.57 s and lets the resolve land on the end card. The hook is carried by the AC itself.
- **Muffled → open:** the bed is low-passed at 900 Hz until L4 (12.42 s), then a 0.6 s crossfade opens it as the clean-air ribbon clears the haze (storyboard S4).
- Ducking: -9.4 dB under the voice, -5.4 dB between lines, -4.4 dB on the end card. Measured voice over music: L2 17.2, L3 15.6, L4 13.5, L5 14.7 dB.

## Sound effects (real objects only, no whooshes)

New (`eleven_text_to_sound_v3`, 2 takes each): **sniff** (take b, one clean sniff), **coil-brush** (take a, brush and foam strokes), **drain-rinse** (take a, gurgle plus splash). Reused: remote beep, airflow, panel open, filter slide, spray hiss, panel close (day 03); shutter (day 09); msg sent/received and logo sting (day 01). Not made: `whoosh-air`, `smoke-write`, `whoosh-air-clean`, check pops, `pop-soft`. Each cleaning row has its own real sound, so UI ticks would only clutter.

| Time (s) | Effect | Tied to |
|---|---|---|
| 0.05 | remote beep | the AC beeps into heat mode |
| 0.15 | warm airflow (3.2 s) | louvres open, the smell ribbon streams out |
| 3.37 | sniff | after «وش هالريحة؟» |
| 5.84 | panel opens | «غالبًا» |
| 6.37 | filter slides up | «بالفلتر» |
| 7.99 | water mist (1.3 s) | «نغسل» (row 1) |
| 9.37 | coil brush (1.2 s) | «وننظف» (row 2) |
| 10.76 | drain flush | «والتصريف» (row 3) |
| 12.27 | panel closes | after L3 |
| 12.42 | clean air (2.6 s) | L4 start, the hum steadies |
| 16.02 | shutter | «صوّر» |
| 17.42 | message sent | «وأرسلها» |
| 20.38 | message received | reply bubble |
| 20.88 | logo sting | end card |

## Mix and loudness (ffmpeg)

`mix-preview.wav`: **-14.0 LUFS integrated** (ebur128), **true peak -1.6 dBTP**, LRA 3.9 LU. `loudnorm` reads -14.3 LUFS / -1.6 dBTP. Recipe: mix gain -0.8 dB, limiter at -1.6 dBFS.

## Credits

About **604 credits** for day 11 (per-generation prices): speech 12 takes 304 (incl. 52 for the shortened L2), Scribe 5 × 104, music 1 take 180, SFX 6 takes 16. No call failed or was retried. Flow: "Towering day-11 v2 audio" (`QjyiBs4zPCWGudu4no5k`).

## What needs the owner's ear

I can't hear; every choice was made by measurement. Please check:
1. **«قلبت المكيف دفا…»**: is «قلبت» natural here, and does the ellipsis sound like a small surprise?
2. **«وجوّاه»** in L2 (Scribe's language score there was the lowest, 0.78).
3. **The sniff**: does it read as a person noticing a smell, not a cold?
4. **The muffled bed**: does it open up clearly at L4, or does the change go unnoticed on phone speakers?
5. **The coil brush**: brush on fins, not static?
