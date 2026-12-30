# Day 15 (Thu 14 Jan 2027) v2: audio, «الباب اللي يبي دفّة» (no offer)

This folder holds the complete audio for the remade day-15 9:16 video: voice, music, real-object sound effects, a cue timeline and a preview mix. Everything was made with ElevenLabs (MCP); the mix was done locally with ffmpeg and numpy. **Nothing here has been published.** The pipeline is the one used on days 01/03/06/09.

## Files

| File | What it is |
|---|---|
| `vo.wav` | VO stem: 48 kHz, 24-bit, mono, 24.0 s. First word at 0.75 s, last word ends at 20.48 s. -16 LUFS. |
| `music.wav` / `music-ducked.wav` | The bed (enters at 2.67 s), unducked and as ducked in the preview. |
| `sfx/*.wav` | One file per effect, trimmed to ~5 ms before onset, -1.5 dBFS peak. |
| `sfx-bus.wav` | All cues at their mix gains (reference). |
| `mix-preview.wav` | VO + ducked music + SFX bus, 24.0 s, stereo. |
| `timeline.json` | Words with start/end, lines, cues, music gains, margins, loudness, notes. |
| `raw/` | Both takes of every line, the music take, 2 takes of each new effect, `shared_*` copies from days 01/06/09. |
| `tools/` | `build.py` + `config.json` (rebuild), `analyze.py`, `speechspan.py`, `generations.json`. |

Rebuild: `python3 -I tools/build.py` from this folder.

## Voice

Ziyad - Natural Saudi Arabic (`pNGUEZc2WLum9bjP611g`, owner-approved), `eleven_v4`; L1 `[curious]`, the rest `[warmly]`. 2 takes per line, shorter span chosen.

| Line | Text spoken | Take | On the timeline (s) |
|---|---|---|---|
| L1 | كل مرة لازم تدفّه بكتفك؟ | a | 0.75 – 2.69 |
| L2 | غالبًا برغي بالمفصلة مرخي، أو لسان القفل نازل شوي. | a | 3.67 – 8.51 |
| L3 | نشدّه، ونعدّل المقبض واللسان، لين يتسكّر لحاله. | a | 9.01 – 13.45 |
| L4 | نشوف صورته، ونتفق على الشغل وسعره قبل نبدأ. | b | 14.08 – 17.70 |
| L5 | صوّره، وأرسله لنا واتساب. | a | 18.32 – 20.48 |

- Speech **17.42 s** (cap 18), 33 words, **1.89 words/s**.
- Suggested film length **23.97 s**. End card from 20.98 s.
- **Hook:** the door hits the frame and bounces back at 0.20 s, before the first word (0.75 s).
- **True-to-life moment:** straight after «بكتفك؟» a shoulder shoves the door and the latch slams home (3.02 s), with a 0.8 s breath before L2.

### Script changes from the storyboard (for the motion team)

| Storyboard VO | VO used |
|---|---|
| باب الغرفة ما يتسكّر إلا بدفّة؟ | كل مرة لازم تدفّه بكتفك؟ |
| غالبًا السبب مفصلة مرتخية، أو لسان القفل ما يركب بمكانه. | غالبًا برغي بالمفصلة مرخي، أو لسان القفل نازل شوي. |
| نشد المفصلة، ونضبط المقبض واللسان، لين يتسكّر بدون دفّة. | نشدّه، ونعدّل المقبض واللسان، لين يتسكّر لحاله. |
| ونتفق معك على الشغل وسعره قبل نبدأ. | نشوف صورته، ونتفق على الشغل وسعره قبل نبدأ. |
| صوّر الباب وأرسله واتساب. | صوّره، وأرسله لنا واتساب. |

Anchor map: «بدفّة» → the shove now lands **after** L1 (3.02 s), not on a word; «غالبًا» unchanged; «مفصلة» → L2 «بالمفصلة»; «أو لسان» unchanged; «نشد» → L3 «نشدّه»; «ونضبط» → L3 «ونعدّل»; «لين يتسكّر» unchanged; «بدون» → L3 «لحاله» (latch click at 12.99 s); «ونتفق», «قبل» in L4; «صوّر» → L5 «صوّره».

L4 is the required scope sentence and S4's type says the same words. Please change the S4 card (for example «من الصورة نعرف الشغل» or «السعر قبل الشغل») so the voice doesn't read the screen.

### Rules check

After 7 Jan: **no offer, no price**. Single service quoted after seeing a photo («نشوف صورته، ونتفق على الشغل وسعره قبل نبدأ»). Hinge, handle and latch only; no locksmithing, no smart locks, nothing electrical; no report promise; cause hedged with «غالبًا».

## Transcription check (independent, Scribe v1 on fresh assets)

| Line | Scribe heard | Result |
|---|---|---|
| L1 | كل مرة لازم تدفعها بكتفك؟ | 5/5 in count; «تدفّه» written «تدفعها» (see below), 0.97 |
| L2 | غالباً برغي بالمفصلة مرخي أو لسان القفل نازل شوي | 9/9, 0.99 |
| L3 | نشده ونعدل المقبض واللسان لين يتسكر لحاله | 7/7, 0.88 |
| L4 | نشوف صورته ونتفق على الشغل وسعره قبل نبدأ. | 8/8, 0.82 |
| L5 | صوره وأرسله لنا WhatsApp | 4/4, 0.67 |

In Arabic «دفع» also means *push*, so «تدفعها بكتفك» still means "push it with your shoulder". But a listener could hear «تدفع» (pay). Take b of L1 is in `raw/` and was not transcribed.

## Music

- `eleven_music_v2_5`, instrumental, 24 s, **1 take**: plucked oud and muted nylon guitar trading a short figure, fingertip darbuka, far hand claps, shaker, ~96 BPM. Very steady (LRA 3.7 LU).
- It enters at 2.67 s, so its resolve lands on the end card; the hook is the door alone.
- Ducking: -12.4 dB under voice, -8.4 dB between lines, -7.4 dB on the end card. Voice over music: L2 15.4, L3 14.4, L4 15.2, L5 15.7 dB.

## Sound effects (real objects only, no whooshes)

New (2 takes each): **door-bump** (a), **door-shove** (a), **screwdriver** (a, six small turns), **smooth-close** (a, soft latch click). Reused: mixer handle as the brass-lever tighten (day 06), door close for the wipe into the end card (day 09), shutter (day 09), msg sent/received and sting (day 01). Not made: `whoosh-slide` ×2, `xray-hum`, `door-swing-wipe`, `check-pop`, `click-seat`.

| Time (s) | Effect | Tied to |
|---|---|---|
| 0.20 | door bumps the frame, bounces ajar | f6 |
| 3.02 | shoulder shove + latch slam | after «بكتفك؟» |
| 8.96 | screwdriver turns (onset) | «نشدّه» |
| 10.07 | brass lever tightened | «ونعدّل» |
| 12.99 | soft latch click, the door shuts by itself | «لحاله» |
| 18.32 | shutter | «صوّره» |
| 19.22 | message sent | «وأرسله» |
| 20.63 | message received | reply bubble |
| 21.03 | door closes across frame | into the end card |
| 21.48 | logo sting | end card |

## Mix and loudness (ffmpeg)

`mix-preview.wav`: **-13.9 LUFS integrated** (ebur128), **true peak -2.2 dBTP**, LRA 3.3 LU. `loudnorm`: -14.3 LUFS / -2.2 dBTP. Recipe: mix gain -0.7 dB, limiter at -1.6 dBFS.

## Credits

About **534 credits**: speech 10 takes 234, Scribe 5 × 102, music 1 take 180, SFX 8 takes 18. No retries. Flow: "Towering day-15 v2 audio" (`OLX3rVQm9srM6ShlLMxQ`).

## What needs the owner's ear

1. **L1 «تدفّه»**: does it sound like *push* and not *pay*? If not, take b in `raw/` may be clearer.
2. **The shove**: does it sound like a shoulder on a sticking wooden door, not a slammed cupboard?
3. **«برغي بالمفصلة مرخي»** and **«لسان القفل نازل شوي»**: are they natural Najdi?
4. **The latch click on «لحاله»**: soft enough to feel like relief?
