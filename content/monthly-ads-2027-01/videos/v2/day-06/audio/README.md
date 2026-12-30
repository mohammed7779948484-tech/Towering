# Day 06 (Tue 5 Jan 2027) v2: audio, «تِك… تِك»

Complete audio for the remade day-06 9:16 night film: voice, a sparse music bed, night room tone, real-object effects, a cue timeline and a preview mix. Everything was made with ElevenLabs (MCP), and the mix was done locally with ffmpeg and numpy. **Nothing here has been published.** The pipeline is the same as day 01, with the critic's notes applied.

## Files

| File | What it is |
|---|---|
| `vo.wav` | VO stem: 48 kHz, 24-bit, mono, 23.733 s. The first word (the whispered «تِك») is at 2.20 s and the last word ends at 20.24 s. Integrated loudness is -16 LUFS. |
| `music.wav` | Sparse bed, unducked. It enters at 5.35 s with a 1.5 s fade-in. |
| `music-ducked.wav` | The bed with the ducking envelope used in the preview mix. |
| `sfx/*.wav` | One file per effect, trimmed to about 5 ms before onset and normalised to a -1.5 dBFS peak. |
| `sfx/room-tone.wav` | Night room tone, looped to full length (0.5 s crossfade). It is at its mix level, 34 dB under the voice. Place it at 0 s. |
| `sfx-bus.wav` | All cues placed at their mix gains, room tone included. For reference only. |
| `mix-preview.wav` | VO + ducked music + SFX bus, 23.733 s, stereo. |
| `timeline.json` | Every word with its start and end, lines, cues, music gains, margins, loudness and notes. |
| `raw/` | Original downloads: both takes of each line, 2 takes of each effect, the music take, and `shared_d01_*` copies of the reused day-01 effects. |
| `tools/` | `build.py` plus `config.json` rebuild everything. The engine is identical to day 03 and day 09. |

To build, run `python3 -I tools/build.py` from this folder.

## Voice

- Ziyad - Natural Saudi Arabic, `pNGUEZc2WLum9bjP611g`, model `eleven_v4`.
- L1 is `[whispers]` for the «تِك» and `[softly]` for «وطار النوم». L2 to L5 are `[warmly]`.
- I picked by measurement. For L1, take a was chosen because it has a clear silent beat after the second «تِك».
- **L1 is lifted by +8 dB.** The whisper measured about 14 dB under the other lines and would get lost on phone speakers. After the lift it sits about 6 dB under the rest, which is still intimate.

| Line | Text spoken | Take | On the timeline (s) |
|---|---|---|---|
| L1 | تِك… تِك… وطار النوم؟ | a | 2.18 – 5.10 |
| L2 | نصلّح لك الخلاط، وهو من ثلاث تصليحات صغيرة بزيارة الشتاء. | a | 5.60 – 10.24 |
| L3 | ولو يبي قطعة؟ نرسل لك صورتها، | a | 10.69 – 13.01 |
| L4 | وما نركّبها إلا إذا وافقت كتابة. | b | 13.26 – 16.28 |
| L5 | خذ تسجيل للصوت بجوالك، وأرسله لنا واتساب. | b | 16.78 – 20.24 |

- Speech totals **16.36 s** with 33 words, which is **2.02 words/s**.
- The hook has 2.2 s of drips with no words, as the storyboard asks.
- Suggested film length is **23.733 s**: the VO end plus 3.5 s, rounded to whole frames. The end card starts at 20.74 s.

### Script changes from the storyboard (for the motion team)

The storyboard VO read the on-screen text word for word in L1, L2, L4 and L5. That is the day-01 critic's must-fix #2 and breaks voice.md.

| Storyboard VO | VO used |
|---|---|
| تِك… تِك… الحنفية تعدّ معك الليل؟ | تِك… تِك… وطار النوم؟ |
| تصليح الخلاط اللي ينقّط واحد من ثلاث إصلاحات بزيارة الشتاء. | نصلّح لك الخلاط، وهو من ثلاث تصليحات صغيرة بزيارة الشتاء. |
| ولو يبي قطعة؟ نرسل لك صورتها، | unchanged |
| وما تنركّب إلا بموافقتك المكتوبة. | وما نركّبها إلا إذا وافقت كتابة. |
| سجّل صوت التنقيط وأرسله واتساب. | خذ تسجيل للصوت بجوالك، وأرسله لنا واتساب. |

The on-screen line «الحنفية تعدّ معك الليل؟» can stay as it is; the voice no longer reads it.

Anchor words for the cut:

| Storyboard anchor | Use this word instead |
|---|---|
| «تصليح» | L2 «نصلّح» |
| «ينقّط» (the last drop) | the end of L2 «الخلاط», which is also where the drip stops |
| «واحد من ثلاث» | L2 «ثلاث» |
| «وما تنركّب» | L4 «وما» |
| «المكتوبة» | L4 «كتابة» |
| «سجّل» | L5 «تسجيل» |

«الشتاء», «قطعة», «صورتها», «وأرسله» and «واتساب» are unchanged.

**Drip timing.** The hook drips land at 0.05, 0.78 and 1.51 s. The two whispered «تِك» land on drips at 2.18 and 3.00 s. Their spacing is 0.82 s, the voice's own pace, not the storyboard's 0.73 s, so the drip rings for drips 4 and 5 should follow `timeline.json`.

### Rules check

- No price is spoken; it is an offer day, so the price lives in the caption.
- The mixer repair is named as one of the three small repairs in the winter visit, which is accurate.
- The part is sent as a photo and fitted only with written approval, which matches the visit page.
- Nothing electrical is mentioned, and nothing is said about night or emergency service.

## Transcription check (independent)

Each chosen take was attached as a fresh asset and transcribed with Scribe v1.

| Line | Scribe heard | Result |
|---|---|---|
| L1 | تك تك وطار النوم | 4/4. Language confidence was 0.81, which is low but expected for a whisper plus onomatopoeia. |
| L2 | نصلح لك الخلاط وهو من ثلاث تصليحات صغيرة بزيارة الشتاء | 10/10, 0.99 |
| L3 | ولو يبي قطعة نرسل لك صورتها | 6/6, 0.98 |
| L4 | وما نركبها إلا إذا وافقت كتابة | 6/6, 0.98 |
| L5 | خذ تسجيل للصوت بجوالك وأرسله لنا WhatsApp. | 7/7, 0.93 |

## Music and room tone

- **The film is near-silent until the fix.** From 0 to 5.35 s there is only night room tone (a far fridge hum), the drips and the duvet.
- The music bed enters as the camera whips back to the bathroom. That follows the storyboard: "the fix warms the film".
- Music: `eleven_music_v2_5`, instrumental, 1 take to save budget. It is a very sparse low pad with a few felt-piano notes and long silences, and a low oud phrase in the second half. Its LRA is 13 LU, so it is meant to breathe.
- The build skips 3.1 s into the take so its own decay (at about 21.1 s in the take) lands on the end card.
- Voice-over-music margin per line: L2 15.9, L3 19.7, L4 13.7, L5 15.7 dB. L3 is higher because the bed has a rest there. Between lines the music lifts 4 dB, and on the end card 5 dB.
- The room tone is a 10 s seamless-loop generation (`loop: true`), looped with a 0.5 s crossfade, 34 dB under the voice.

## Sound effects (real objects only)

New effects were made with `eleven_text_to_sound_v3`, 2 takes each.

| Effect | Take | Why |
|---|---|---|
| drip | a | a single plink with about 0.2 s of natural bathroom tail; the other take was a dry 70 ms tick |
| wrench | a | a grip clink, then two turns |
| mixer-handle | b | a clean metal turn-click |
| duvet | a | |
| room tone | a | |

Two effects are derived from these:
- **drip-far** is the same drip low-passed at 1.8 kHz, so it sounds heard from the bedroom down the corridor.
- **The fix is heard as silence.** No drip plays after the mixer handle.

The storyboard's `drip-reverse`, `whoosh-track`, `whoosh-whip` and `rec-start` were not made: no whooshes and no designed effects. tick, msg-sent, msg-received and logo-sting are reused from day 01.

| Time (s) | Effect | Tied to |
|---|---|---|
| 0.05 / 0.78 / 1.51 | drip | wordless hook |
| 2.18 / 3.00 | drip | the two «تِك» |
| 3.73 / 4.46 / 5.19 | far drip | the ring travels to the bedroom |
| 4.04 | duvet turns over | «وطار» |
| 5.69 | wrench | «نصلّح» |
| 6.98 | mixer handle back on | end of «الخلاط»; silence from here |
| 10.39 | check tick | end of L2 |
| 11.30 | message received | «قطعة» |
| 15.83 | message sent («موافق») | «كتابة» |
| 17.16 / 17.89 | faint drips under the voice-note recorder | «تسجيل» |
| 19.04 | message sent (voice note) | «وأرسله» |
| 20.69 | reply received | after the VO |
| 21.09 | logo sting | end card |

## Mix and loudness

- Preview: **-14.0 LUFS integrated** (ebur128), **true peak -1.4 dBTP**, LRA 9.2 LU. The LRA is high on purpose: the hook is quiet. `loudnorm` reads -14.2 LUFS and -1.4 dBTP.
- Recipe: mix gain -0.5 dB, then a limiter at -1.6 dBFS.

## Credits

Day 06 used **about 570 credits**:

| Item | Credits |
|---|---|
| Speech, 10 takes | 234 |
| Scribe, 5 transcriptions | 97 |
| Music, 1 take | 187 |
| SFX, 10 takes | 52 |

Every call was made once and nothing failed. The flow is "Towering day-06 v2 audio" (`RNFipdVmdwZogVJdQxtP`). The account total for all three days is 2,210 credits.

## What needs the owner's ear

1. **The whisper.** Does «تِك… تِك…» read as the sound of the drip, playful and quiet, and not creepy? Is +8 dB the right level? Also check «وطار النوم؟» (soft, a little amused).
2. **Najdi words.** Check «نصلّح» (the shadda), «نركّبها», «وافقت كتابة» (natural, or does it want «بموافقتك»?), «بجوالك» and «واتساب».
3. **The drips.** Are they real-sounding plinks with the bathroom tail, not synthetic? Do the far drips read as "from the next room"?
4. **The music.** Is it near-silent enough for 2 a.m., and does the oud phrase come through? Check that there is nothing vocal-like.
5. The hook is about 2 s of drips with no voice. Check on a phone that it doesn't feel empty.
