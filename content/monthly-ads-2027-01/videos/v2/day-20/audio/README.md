# Day 20 (Tue 19 Jan 2027) v2: audio, «قبل، أثناء، بعد» (no offer)

This folder holds the complete audio for the remade day-20 9:16 video: voice, music, real-object sound effects, a cue timeline and a preview mix. Everything was made with ElevenLabs (MCP); the mix was done locally with ffmpeg and numpy. **Nothing here has been published.** The pipeline is the one used on days 01/03/06/09.

## Files

| File | What it is |
|---|---|
| `vo.wav` | VO stem: 48 kHz, 24-bit, mono, 24.6 s. First word at 0.35 s, last word ends at 21.09 s. -16 LUFS. |
| `music.wav` / `music-ducked.wav` | The bed (enters at 4.30 s), unducked and as ducked in the preview. |
| `sfx/*.wav` | One file per effect, trimmed to ~5 ms before onset, -1.5 dBFS peak. |
| `sfx-bus.wav` | All cues at their mix gains (reference). |
| `mix-preview.wav` | VO + ducked music + SFX bus, 24.6 s, stereo. |
| `timeline.json` | Words with start/end, lines, cues, music gains, margins, loudness, notes. |
| `raw/` | Both takes of every line (and of the replaced L3), the music take, `shared_*` copies of effects from days 01/06/09/15. |
| `tools/` | `build.py` + `config.json` (rebuild), `analyze.py`, `speechspan.py`, `generations.json`. |

Rebuild: `python3 -I tools/build.py` from this folder.

## Voice

Ziyad - Natural Saudi Arabic (`pNGUEZc2WLum9bjP611g`, owner-approved), `eleven_v4`, `[warmly]` on every line. Here the voice is **the technician talking while he works**.

| Line | Text spoken | Take | On the timeline (s) |
|---|---|---|---|
| L1 | لحظة… خلني أصوّره قبل لا أفكه. | b | 0.35 – 3.05 |
| L2 | أول صورة: مثل ما لقيناه. | b | 3.73 – 5.81 |
| L3 | والثانية وهو مفكوك: وش لقينا فيه. | v2 a | 6.87 – 9.99 |
| L4 | والثالثة بعد ما خلّصنا. | a | 10.93 – 12.91 |
| L5 | ونوريك الصور… كل خطوة قدامك. | a | 13.65 – 16.59 |
| L6 | وعندك شي يبيله تصليح؟ صوّره، وأرسله لنا واتساب. | b | 17.27 – 21.09 |

- Speech **17.22 s** (cap 18), 34 words, **1.97 words/s**.
- Gaps of 0.9 s and 0.8 s around L3 leave room for the take-apart and put-back sounds.
- Suggested film length **24.60 s**. End card from 21.59 s.
- **Hook:** a drip at 0.05 s, the first word at 0.35 s, and shutter 1 on «أصوّره» at 1.51 s. That shutter is the loudest frame.
- **True-to-life moment:** «لحظة…», the technician stopping himself to take the photo first, then the toolbox latch (3.43 s).
- L3 was first «الثانية وهو مفكوك، تبيّن وش لقينا.». Scribe heard «…ضفكوك. تبين وش لقينا؟», where «تبين» means "do you want". So it was rewritten and generated once more (L3v2). The first takes are in `raw/`.
- L6 is written «يبيله», one word as spoken; the prompt had «يبي له».

### Script changes from the storyboard (for the motion team)

The storyboard VO read the on-screen type almost line for line.

| Storyboard VO | VO used |
|---|---|
| قبل يفك أي شي… يصوّر. | لحظة… خلني أصوّره قبل لا أفكه. |
| صورة قبل: وش كان الوضع. | أول صورة: مثل ما لقيناه. |
| صورة أثناء: وش انفك، ووش لقى. | والثانية وهو مفكوك: وش لقينا فيه. |
| وصورة بعد: وش انسوّى. | والثالثة بعد ما خلّصنا. |
| نصوّر لك الشغل، عشان تشوف بعينك. | ونوريك الصور… كل خطوة قدامك. |
| صوّر لنا الأعطال وأرسلها واتساب. | وعندك شي يبيله تصليح؟ صوّره، وأرسله لنا واتساب. |

Anchor map (shutters):
- «يصوّر» → L1 «أصوّره» (shutter 1, 1.51 s).
- «قبل» (print 1) → L2 «أول صورة».
- «أثناء» → L3 «والثانية» (shutter 2, 6.87 s). «وش انفك / ووش لقى» → L3 «مفكوك» / «وش لقينا».
- «بعد» → L4 «والثالثة» (shutter 3, 10.93 s). «انسوّى» → L4 «خلّصنا» (check at 12.96 s).
- «نصوّر / بعينك» → L5 «ونوريك الصور / قدامك».
- L6 «صوّره» (shutter 4, 19.15 s).

### Rules check

After 7 Jan: **no offer, no price**. The wording is «نوريك الصور», not a report promise. «وش انسوّى» was avoided because on day 09 Scribe heard it as «وش نسوي». Gloved hand only, nothing electrical.

## Transcription check (independent, Scribe v1 on fresh assets)

| Line | Scribe heard | Result |
|---|---|---|
| L1 | لحظة خلني أصوره قبل لا أفكه | 6/6, 0.99 |
| L2 | أول صورة مثل ما لقيناه | 5/5, 0.95 |
| L3 (v2) | والثانية وهو مفكوك. وش لقينا فيه؟ | 6/6, 0.98; it ends with «؟» (see below) |
| L4 | والثالثة بعد ما خلصنا | 4/4, 0.81 |
| L5 | ونوريك الصور كل خطوة قدامك | 5/5, 0.97 |
| L6 | وعندك شي يبيله تصليح؟ صوره وارسله لنا WhatsApp. | 8/8, 0.85 |

Scribe punctuated L3 with a question mark, so «وش لقينا فيه» may be heard as a light question. That still fits, as if he is showing the customer, but please check it.

## Music

- `eleven_music_v2_5`, instrumental, 24 s, **1 take**: a soft wooden-click pulse, muted marimba, electric-piano chords, warm bass and a shaker at ~100 BPM. It is very steady (LRA 5.8 LU).
- The hook is music-free: drip, shutter, toolbox. The bed enters at 4.30 s so its resolve lands on the end card.
- Ducking: -14.0 dB under voice, -10.0 dB between lines, -9.0 dB on the end card. Voice over music: L2 18.0, L3 15.1, L4 14.3, L5 13.5, L6 16.6 dB.

## Sound effects (real objects only, no whooshes; all reused)

No new effects were generated. The objects are the same as on earlier days:
- the drip (day 06);
- the phone shutter (day 09);
- the toolbox latch (day 01);
- the screwdriver (day 15), here the lever's cap screw;
- the cloth (day 09);
- the mixer lever (day 06);
- one soft tick, msg sent/received and the sting (day 01).

Not made: `focus-beep`, `print-drop`, `print-slide`, `callout-draw`, `strip-complete`, `whoosh-whip`, `iris-close`. They are UI or whoosh sounds.

| Time (s) | Effect | Tied to |
|---|---|---|
| 0.05 | drip | f0 |
| 1.51 | shutter 1 | «أصوّره» |
| 3.43 | toolbox latch | after L1 |
| 4.21 | drip (print 1 is still live) | «صورة» |
| 6.05 | screwdriver, cap screw out | gap before L3 |
| 6.68 | cartridge set on a cloth | gap before L3 |
| 6.87 | shutter 2 | «والثانية» |
| 10.34 | lever goes back on | after L3 |
| 10.93 | shutter 3 | «والثالثة» |
| 12.96 | soft check | end of «خلّصنا» |
| 13.58 | message received (customer's phone) | L5 start |
| 19.15 | shutter 4 | «صوّره» |
| 20.01 | message sent | «وأرسله» |
| 21.89 | logo sting | end card |

## Mix and loudness (ffmpeg)

`mix-preview.wav`: **-14.0 LUFS integrated** (ebur128), **true peak -2.4 dBTP**, LRA 3.4 LU. `loudnorm`: -14.5 LUFS / -2.4 dBTP. Recipe: mix gain -0.4 dB, limiter at -1.6 dBFS.

## Credits

About **582 credits**: speech 14 takes 278 (incl. 42 for the rewritten L3), Scribe 7 × 124 (incl. one for L3v2), music 1 take 180, SFX 0. No retries. Flow: "Towering day-20 v2 audio" (`9GFqwb5Ui0bgz6PnXnL4`).

## What needs the owner's ear

1. **«لحظة…»**: does it sound like a technician mid-task, not an announcer?
2. **L3 «وش لقينا فيه»**: statement or light question, and is either fine?
3. **Four shutters**: are they too many? Shutters 2 and 3 are 2 dB quieter than shutter 1.
4. **«يبيله تصليح»** and **«قدامك»**: natural Najdi?
