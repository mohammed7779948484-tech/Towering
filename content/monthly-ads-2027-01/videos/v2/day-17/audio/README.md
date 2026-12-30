# Day 17 (Sat 16 Jan 2027) v2: audio, «لمعة الرخام» (no offer)

This folder holds the complete audio for the remade day-17 9:16 video: voice, music, real-object sound effects, a cue timeline and a preview mix. Everything was made with ElevenLabs (MCP); the mix was done locally with ffmpeg and numpy. **Nothing here has been published.** The pipeline is the one used on days 01/03/06/09.

## Files

| File | What it is |
|---|---|
| `vo.wav` | VO stem: 48 kHz, 24-bit, mono, 23.8 s. First word at 0.35 s, last word ends at 20.34 s. -16 LUFS. |
| `music.wav` / `music-ducked.wav` | The bed (enters at 1.83 s), unducked and as ducked in the preview. |
| `sfx/*.wav` | One file per effect, trimmed to ~5 ms before onset, -1.5 dBFS peak. |
| `sfx-bus.wav` | All cues at their mix gains (reference). |
| `mix-preview.wav` | VO + ducked music + SFX bus, 23.8 s, stereo. |
| `timeline.json` | Words with start/end, lines, cues, music gains (per line), margins, loudness, notes. |
| `raw/` | Both takes of every line (and of the replaced L2), the music take, 2 takes of each new effect, `shared_*` copies from days 01/09. |
| `tools/` | `build.py` + `config.json` (rebuild), `analyze.py`, `speechspan.py`, `generations.json`. |

Rebuild: `python3 -I tools/build.py` from this folder.

## Voice

Ziyad - Natural Saudi Arabic (`pNGUEZc2WLum9bjP611g`, owner-approved), `eleven_v4`; L1 `[softly]`, the rest `[warmly]`.

| Line | Text spoken | Take | On the timeline (s) |
|---|---|---|---|
| L1 | تمشي بالمجلس… والرخام ولا كأنه رخام؟ | b (+8 dB trim) | 0.35 – 4.17 |
| L2 | مو كل رخام يتحمّل الجلي، نشوفه أول. | v2 a | 4.79 – 7.83 |
| L3 | نجليه ونلمّعه، رخام كان أو بورسلان. | b | 8.47 – 12.15 |
| L4 | وبعض البقع يمكن ما تروح كلها… نصارحك فيها قبل ما نبدأ. | a | 12.79 – 17.05 |
| L5 | صوّرها من قريب، وأرسلها لنا واتساب. | a | 17.70 – 20.34 |

- Speech **17.78 s** (cap 18), 36 words, **2.02 words/s**.
- Suggested film length **23.83 s**. End card from 20.84 s.
- **Hook:** a slipper lands on the dull marble at 0.08 s; the first word comes at 0.35 s.
- **True-to-life moment:** two footsteps across your own majlis (0.08 and 0.74 s) under «تمشي بالمجلس…».
- The `[softly]` L1 came out 11 dB under the other lines, too quiet for a hook. It is trimmed +8 dB and now sits about 3 dB under them, so it still sounds softer.
- L2 was first «بس مو كل رخام يتحمّل الجلي، فنشوفه أول ونعلّمك.», which took speech to 18.9 s, over the cap. It was shortened and generated once more (L2v2). The first two takes are in `raw/`.
- In L4 the model said «قبل **ما** نبدأ», which is natural Najdi. The text follows what was spoken.

### Script changes from the storyboard (for the motion team)

| Storyboard VO | VO used |
|---|---|
| رخام المجلس طفى لمعانه؟ | تمشي بالمجلس… والرخام ولا كأنه رخام؟ |
| قبل أي شي: مو كل أرضية تناسب الجلي، نشوفها أول ونقول لك. | مو كل رخام يتحمّل الجلي، نشوفه أول. |
| جلي وتلميع للرخام والبورسلان. | نجليه ونلمّعه، رخام كان أو بورسلان. |
| وبعض البقع ممكن ما تطلع كلها، ونقول لك قبل نبدأ. | وبعض البقع يمكن ما تروح كلها… نصارحك فيها قبل ما نبدأ. |
| صوّر الأرضية وأرسلها واتساب. | صوّرها من قريب، وأرسلها لنا واتساب. |

Anchor map: «رخام المجلس» → L1 «بالمجلس… والرخام»; «طفى» → L1 «ولا كأنه رخام» (~3.4 s); «قبل أي شي» is no longer spoken, but the screen can keep it; «مو كل» unchanged (L2, 4.79 s); «نشوفها» → L2 «نشوفه» (check at 7.02 s); «جلي» → L3 «نجليه» (8.47 s); «للرخام والبورسلان» → L3 «رخام كان أو بورسلان»; «البقع» unchanged (13.2 s); «ممكن ما تطلع» → L4 «يمكن ما تروح»; «ونقول لك» → L4 «نصارحك»; «صوّر» → L5 «صوّرها».

### Rules check

After 7 Jan: **no offer, no price**. The honest limits are spoken: not every marble suits polishing and we look first; some stains may not all come out, and we say so before we start. There is no before/after claim and no warranty. Nothing electrical: the polisher is heard, but its cord is never mentioned.

## Transcription check (independent, Scribe v1 on fresh assets)

| Line | Scribe heard | Result |
|---|---|---|
| L1 | تمشي بالمجلس والرخام ولا كأنه رخام | 6/6, 0.72 |
| L2 | مو كل رخام يتحمل الجلي. نشوفه أول | 7/7, 0.95 |
| L3 | نجليه ونلمعه رخام كان أو بورسلان | 6/6, 0.67 |
| L4 | وبعض البقع يمكن ما تروح كلها. نصاححك فيها قبل ما نبدأ | 11/11; «نصارحك» written «نصاححك», 0.96 |
| L5 | صورها من قريب وأرسلها لنا WhatsApp | 6/6, 0.95 |

## Music

- `eleven_music_v2_5`, instrumental, 24 s, **1 take**: slow solo oud on a gentle maqam phrase, a glassy bell-like pad, a little qanun shimmer, a soft frame-drum pulse, ~80 BPM.
- The take starts almost silent and builds (-51 dB in second 0, -16 to -24 dB from second 4). That suits the storyboard's "opens up at S3". It enters at 1.83 s so its oud resolve lands on the end card.
- Because the bed's level drifts, ducking sets **one gain per line** (`per_line`, clamped ±6 dB) so each line sits about 15 dB over it. The gains are L1 +0.2, L2 -0.9, L3 -4.9, L4 -9.9 and L5 -2.4 dB, with -1.8 dB between lines and -0.8 dB on the end card. Voice over music: L2 15.2, L3 15.0, L4 15.0, L5 15.2 dB. Under L1 it is 29 dB because the bed is still fading in there.

## Sound effects (real objects only, no whooshes)

New (2 takes each): **footstep** (b, one crisp slipper slap on stone) and **polisher** (b, a steady hum with pad swishes). Reused: cloth wipe as the buff (day 09), shutter (day 09), one soft tick, msg sent and sting (day 01). Not made: `finger-squeak`, `shimmer`, `magnifier-glint`, `sparkle-tick` ×4, `swish`, `soft-tone-down`.

| Time (s) | Effect | Tied to |
|---|---|---|
| 0.08 | footstep on marble | f2 |
| 0.74 | second footstep | under «تمشي بالمجلس» |
| 7.02 | soft check | «نشوفه» («؟» turns into a check) |
| 8.27 | polisher hum, 3.6 s, kept low | from just before «نجليه» |
| 13.17 | cloth buff, first pass | «البقع» |
| 14.41 | cloth buff, second pass (quieter) | «تروح» |
| 17.70 | shutter | «صوّرها» |
| 19.08 | message sent | «وأرسلها» |
| 21.14 | logo sting | end card |

## Mix and loudness (ffmpeg)

`mix-preview.wav`: **-14.1 LUFS integrated** (ebur128), **true peak -1.5 dBTP**, LRA 4.5 LU. `loudnorm`: -14.3 LUFS / -1.5 dBTP. Recipe: mix gain -0.5 dB, limiter at -1.6 dBFS.

## Credits

About **589 credits**: speech 12 takes 292 (incl. 44 for the shortened L2), Scribe 5 × 103, music 1 take 180, SFX 4 takes 14. No retries. Flow: "Towering day-17 v2 audio" (`u0YlAaEClmdzn3XPeZOp`).

## What needs the owner's ear

1. **L1 after the +8 dB trim**: does it still sound like a soft, relatable aside, and is it free of breath noise?
2. **«نصارحك»** in L4: is the ر clear? Scribe heard «نصاححك».
3. **«ولا كأنه رخام»**: does it land as "doesn't even look like marble any more"?
4. **The polisher**: a floor machine on stone, not a vacuum? Is it low enough under L3?
5. **The oud bed**: a refined majlis, not stock "Arabic" music?
