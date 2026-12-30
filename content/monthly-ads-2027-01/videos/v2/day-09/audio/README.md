# Day 09 (Fri 8 Jan 2027) v2: audio, «تقرير بالصور» (no offer)

This folder holds the complete audio for the remade day-09 9:16 video: voice, music, real-object effects, a cue timeline and a preview mix. Everything was made with ElevenLabs (MCP), and the mix was done locally with ffmpeg and numpy. **Nothing here has been published.** The pipeline is the same as day 01, with the critic's notes applied.

## Files

| File | What it is |
|---|---|
| `vo.wav` | VO stem: 48 kHz, 24-bit, mono, 24.1 s. The first word is at 0.85 s and the last word ends at 20.61 s. Integrated loudness is -16 LUFS. |
| `music.wav` | Music bed, unducked. It enters at 3.76 s with a 1.0 s fade-in. |
| `music-ducked.wav` | The bed with the ducking envelope used in the preview mix. |
| `sfx/*.wav` | One file per effect, trimmed to about 5 ms before onset, normalised to a -1.5 dBFS peak. |
| `sfx-bus.wav` | All cues at their mix gains. For reference only. |
| `mix-preview.wav` | VO + ducked music + SFX bus, 24.1 s, stereo. |
| `timeline.json` | Words, lines, cues, music gains, margins, loudness and notes. |
| `raw/` | Original downloads: both takes of each line, both first takes of the replaced L2, 2 takes of each effect, 2 music takes, and `shared_*` copies of effects from day 01 and day 03. |
| `tools/` | `build.py` and `config.json`. The engine is the same as on days 03 and 06. |

To build, run `python3 -I tools/build.py` from this folder.

## Voice

- Voice: Ziyad - Natural Saudi Arabic, `pNGUEZc2WLum9bjP611g`.
- Model: `eleven_v4`, with `[warmly]` on every line. L1 also has `[curious]` on the question.

| Line | Text spoken | Take | On the timeline (s) |
|---|---|---|---|
| L1 | الفني طلع… وش تعرف عن اللي سوّاه؟ | b | 0.81 – 3.61 |
| L2 | بعد زيارة الشتاء، يوصلك تقرير بالصور: وش سوّينا بالضبط، | v2 a | 4.06 – 8.72 |
| L3 | وكل شي انتبه له الفني. | b | 9.67 – 11.73 |
| L4 | ولو يبي قطعة؟ نرسل لك صورتها… والقرار لك. | b | 12.78 – 16.32 |
| L5 | فيه شي محيّرك بالبيت؟ صوّره، وأرسله لنا واتساب. | b | 16.87 – 20.61 |

- Speech totals **16.8 s**: 37 words at **2.2 words/s**. That is within the cap but the densest of the three days.
- Gaps between lines: 0.45, **0.95** (dive 1 into the bathroom), **1.05** (dive 2 to the roof) and 0.55 s.
- Suggested film length is **24.1 s**: VO end plus 3.5 s. The end card starts at 21.11 s.

### Script changes from the storyboard (for the motion team)

| Storyboard VO | VO used |
|---|---|
| طلع الفني… وش بقى بجوالك؟ | الفني طلع… وش تعرف عن اللي سوّاه؟ |
| تقرير بالصور: وش انسوّى بالضبط، | بعد زيارة الشتاء، يوصلك تقرير بالصور: وش سوّينا بالضبط، |
| ووش لاحظ الفني. | وكل شي انتبه له الفني. |
| ولو يبي قطعة؟ نرسل لك صورتها، والقرار لك. | unchanged («…» before «والقرار» for a beat) |
| صوّر الشي اللي محيّرك وأرسله واتساب. | فيه شي محيّرك بالبيت؟ صوّره، وأرسله لنا واتساب. |

Why the lines changed:
- **L1, L3 and L5** were reworded because the storyboard voice read the on-screen text word for word. That was the critic's must-fix #2 on day 01.
- **L2 now ties the photo report to the winter visit.** The rules allow «تقرير بالصور» only as part of what the winter visit includes, not as a promise for every job.
- **L2 was generated twice.** The first wording «وش انسوّى» ("what was done") was heard by Scribe as «وش نسوي» ("what do we do"), which changes the meaning. I rewrote it to «وش سوّينا» and generated it once more (2 takes). The first two takes are kept as `raw/L2_a_*` and `raw/L2_b_*`.

Anchor words that changed:

| Storyboard anchor | New anchor |
|---|---|
| «وش بقى» | L1 «وش» |
| «انسوّى» | L2 «سوّينا» |
| «لاحظ» | L3 «انتبه» |

«تقرير», «الفني», «قطعة» and «والقرار» are unchanged. «لك» is the last word of L4: word index 7, because «لك» also appears earlier in the line.

**L5 order changed.** «محيّرك» now comes before «صوّره», so the orange «؟» draws first, then the shutter, then «وأرسله» and «واتساب».

### Rules check

- There is **no offer and no price**: no 249, no limits, no booking terms.
- The winter visit is named only as the visit the report belongs to.
- There is a part only with a photo and «القرار لك».
- Nothing electrical. No warranty or speed claims.
- **The owner should confirm one thing:** is it fine to say «زيارة الشتاء» on 8 Jan, after the offer closes on 7 Jan? Visits still run until 21 Jan. If not, L2 needs another wording, and the photo report then has no confirmed case to attach to.

## Transcription check (independent)

Each chosen take was attached as a fresh asset and transcribed with Scribe v1.

| Line | Scribe heard | Result |
|---|---|---|
| L1 | الفني طلع. وش تعرف عن اللي سواه؟ | 7/7, language confidence 0.98 |
| L2 (v2) | بعد زيارة الشتاء يوصلك تقرير بالصور. وش سوينا بالضبط؟ | 9/9, 0.98 (see the question-mark note below) |
| L3 | وكل شيء انتبه له الفني | 5/5 («شي» written «شيء»), 0.95 |
| L4 | ولو يبي قطعة نرسل لك صورتها والقرار لك | 8/8, 0.98 |
| L5 | في شي محيرك بالبيت؟ صوره وأرسله لنا WhatsApp. | 8/8 («فيه» written «في»), 0.98 |

Scribe punctuated the end of L2 with «؟». It may be delivered with a rising, questioning tone. The intent is a list ("what we did, exactly,"), so the owner should check it.

## Music

- Model: `eleven_music_v2_5`, instrumental, 25 s, 2 takes. The prompt asked for a warm evening majlis feel: gentle oud, a soft frame drum (daf), light qanun, about 92 BPM, a steady level and a resolving oud phrase.
- **Take a was chosen.** Its per-second level is steadier (-12 to -15 dB) than take b's (-11 to -18 dB). Take b is kept.
- **The hook is music-free.** The door closing, the toolbox and the phone buzz carry the first 3.7 s. The bed enters as the report arrives (L2).
- The build starts 1.06 s into the take, so the take's own ending (about 21.0 s into the take) lands on the end card.
- Voice-over-music margin per line: L2 14.8, L3 15.1, L4 14.7 and L5 16.2 dB. The bed lifts 4 dB in the dive gaps and 5 dB on the end card.

## Sound effects (real objects only)

New effects were made with `eleven_text_to_sound_v3`, 2 takes each.

| Effect | Take | Notes |
|---|---|---|
| shutter | b | a full 86 ms shutter; shared with day 03 |
| cloth-wipe | b | several soft swishes |
| door-close | a | |
| phone-buzz | a | starts at once |

Reused effects:
- **AC panel closing:** generated on day 03 and shared here.
- **toolbox clack:** the day-01 toolbox latch, low-passed so it sounds outside the door.
- msg-sent, msg-received and logo-sting are the day-01 files.

Not made: whoosh-snap, whoosh-dive, whoosh-out, whoosh-whip, roof-wind, typing and ring-draw. That is because of the no-whoosh rule and the credit budget. The dives are carried by the gaps, the cloth, the panel and the music lift.

Message pings follow the phone on screen. The third received ping («قطعة») is kept quiet, at -19 dB, so the film is not a chain of pings.

| Time (s) | Effect | Tied to |
|---|---|---|
| 0.20 | door closes | f6 |
| 0.32 | toolbox outside | |
| 0.47 | phone buzzes | f14 |
| 6.28 | bubble 1 received | «تقرير» |
| 7.78 | cloth wipes the mixer (dive 1) | «سوّينا» |
| 9.17 | AC panel snaps shut | bubble 2, the clean filter |
| 10.57 | bubble 3 received | «انتبه» |
| 13.35 | bubble 4 received (quiet) | «قطعة» |
| 15.42 | reply sent | «والقرار» |
| 18.69 | shutter | «صوّره» |
| 19.49 | photo sent | «وأرسله» |
| 21.41 | logo sting | end card |

## Mix and loudness

- Preview mix: **-14.0 LUFS integrated** (ebur128), **true peak -2.0 dBTP**, LRA 3.2 LU.
- `loudnorm` reads -14.5 LUFS and -2.0 dBTP.
- Recipe: mix gain -0.4 dB, then a limiter at -1.6 dBFS.

## Credits

Day 09 used **about 825 credits**:

| Item | Credits |
|---|---|
| Speech, 12 takes (10 + 2 for the rewritten L2) | 308 |
| Scribe, 6 transcriptions | 125 |
| Music, 2 takes | 375 |
| SFX, 8 takes | 17 |

No call failed or was retried. The L2 regeneration was a new script line, not a retry of the same call. Flow: "Towering day-09 v2 audio" (`xPd1dDIaFQXIL63CeyWq`). The account total for all three days is 2,210 credits.

## What needs the owner's ear

1. **L2.** Check «وش سوّينا بالضبط،»: it should not sound like a question. Check also that «زيارة الشتاء» is fine to name on 8 Jan.
2. **L1 tone.** «وش تعرف عن اللي سوّاه؟» should sound curious and friendly, not suspicious of the technician.
3. **Najdi words.** «سوّاه», «يوصلك», «انتبه له», «محيّرك» and «واتساب».
4. **The music.** Does the oud and daf come through, and does it feel like a majlis evening rather than stock "Arabic" music? Is there no vocal-like texture?
5. **The dive gaps (about 1 s each).** Do they breathe, or feel empty, on phone speakers?
