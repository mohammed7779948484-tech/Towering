# Day 03 (Sat 2 Jan 2027) v2: audio, «فلتر الدفا»

This folder holds the complete audio for the remade day-03 9:16 video: voice, music, real-object sound effects, a cue timeline and a preview mix. Everything was made with ElevenLabs (MCP), and the mix was done locally with ffmpeg and numpy. **Nothing here has been published.** The pipeline is the same as day 01, with the day-01 critic's notes applied (see "What changed since day 01").

## Files

| File | What it is |
|---|---|
| `vo.wav` | VO stem: 48 kHz, 24-bit, mono, 22.9 s. All 5 lines are placed on the final timeline. The first word starts at 0.30 s and the last word ends at 19.39 s. Integrated loudness is -16 LUFS. |
| `music.wav` | The music bed, unducked, starting at 0.3 s, with a 0.8 s fade-out at the end. |
| `music-ducked.wav` | The bed with the ducking envelope used in the preview mix. |
| `sfx/*.wav` | One file per effect. Each is trimmed to about 5 ms before onset and normalised to a -1.5 dBFS peak. |
| `sfx-bus.wav` | All cues placed at their cue times and mix gains. For reference only. |
| `mix-preview.wav` | VO + ducked music + SFX bus, 22.9 s, stereo. |
| `timeline.json` | Every VO word with its start and end, line boundaries, SFX cues with gains and reasons, music gains, measured voice-over-music margins, loudness and notes. |
| `raw/` | Original ElevenLabs downloads (both takes of every line, 4 takes of every effect, 2 music takes), plus `shared_*` copies of effects reused from day 01 and day 09. |
| `tools/` | `build.py` plus `config.json` rebuild everything from `raw/`. `analyze.py` and `speechspan.py` are the measurement scripts used to choose takes. |

To build, run `python3 -I tools/build.py` from this folder.

## Voice

- Voice: Ziyad - Natural Saudi Arabic, `pNGUEZc2WLum9bjP611g`, confirmed in `creative_list_voices`. The owner approved this voice.
- Model: `eleven_v4`. Each line starts with `[warmly]`; L1 adds `[curious]` before the question. There is no speed change.
- Each line was generated once with 2 variations. In every case the shorter take was chosen, by measured speech span.

| Line | Text spoken | Take | On the timeline (s) |
|---|---|---|---|
| L1 | بتشغّل المكيف دفا الليلة؟ تذكر متى غسلت فلتره؟ | a | 0.28 – 3.88 |
| L2 | تراه شايل غبرة الصيف كلها. | b | 4.28 – 6.96 |
| L3 | بزيارة الشتاء نغسل لين أربع مكيفات جدارية، | a | 7.41 – 11.21 |
| L4 | ومعها ثلاث تصليحات صغيرة، وفحص للسباكة والسخان. | b | 11.51 – 15.67 |
| L5 | صوّر المكيفات اللي عندك، وأرسلها لنا واتساب. | b | 16.17 – 19.39 |

- Speech is **17.46 s** of the 18 s cap, with 34 words, which is **1.95 words/s** against the 2.3 cap.
- Gaps between lines are 0.40, 0.45, 0.30 and 0.50 s. The 0.30 s gap is short because «ومعها» continues the previous sentence.
- Suggested film length is **22.9 s**: the VO end plus 3.5 s, rounded to whole frames. The end card starts at 19.89 s.

### Script changes from the storyboard (please pass these to the motion team)

The storyboard VO read the on-screen text almost word for word, for example «متى آخر مرة انغسل فلتره؟» both on screen and in the voice. That breaks voice.md and was the critic's must-fix #2 on day 01. The voice now says the same things in different, conversational words:

| Storyboard VO | VO used |
|---|---|
| الليلة بتشغّل المكيف دفا… متى آخر مرة انغسل فلتره؟ | بتشغّل المكيف دفا الليلة؟ تذكر متى غسلت فلتره؟ |
| فلتره شايل غبار الصيف كله. | تراه شايل غبرة الصيف كلها. |
| زيارة الشتاء فيها غسيل لين أربع مكيفات جدارية، | بزيارة الشتاء نغسل لين أربع مكيفات جدارية، |
| ومعها ثلاث إصلاحات صغيرة، وفحص للسباكة والسخان. | ومعها ثلاث تصليحات صغيرة، وفحص للسباكة والسخان. |
| صوّر مكيفاتك وأرسلها لنا واتساب. | صوّر المكيفات اللي عندك، وأرسلها لنا واتساب. |

Anchor words that changed:
- «المكيف دفا» is now L1 «دفا».
- «زيارة» is now L3 «بزيارة».
- «غسيل» is now L3 «نغسل».

Every other anchor is unchanged. That includes «فلتره», «الصيف», «لين أربع», «مكيفات جدارية», «ثلاث», «للسباكة», «والسخان», «صوّر», «وأرسلها» and «واتساب».

### Rules check

Day 03 is an offer day, but **no price, 249 or ريال is spoken**; the price lives in the caption. The script has nothing electrical. The heater appears only as «فحص… السخان», which matches the winter visit's water-side check. There is no report promise and no claim about heating performance; the hook asks a question and claims nothing.

## Transcription check (independent)

Each chosen take was attached to the flow as a fresh asset from its file URL and transcribed with Scribe v1. Attaching a fresh asset, rather than transcribing the TTS node, avoids the echo problem found on day 01.

| Line | Scribe heard | Result |
|---|---|---|
| L1 | بتشغل المكيف دفة الليلة؟ تذكر متى غسلت فلتره؟ | 8/8 words. «دفا» was written «دفة», which is the same sound with a different spelling. Language confidence 0.95. |
| L2 | تراه شايل غبرة الصيف كلها | 5/5, 0.97 |
| L3 | بزيارة الشتاء نغسل لين أربع مكيفات جدارية | 7/7, 0.995 |
| L4 | ومعها ثلاث تصليحات صغيرة وفحص للسباكة والسخان | 7/7, 0.99 |
| L5 | صور المكيفات اللي عندك وأرسلها لنا WhatsApp | 7/7 («واتساب» in Latin letters), 0.97 |

Word times in `timeline.json` come from this transcription. Scribe's word times are accurate to about ±40 ms.

## Music

- Model: `eleven_music_v2_5`, instrumental, 25 s, 2 takes. The prompt asked for a warm, airy bed: felt piano, light marimba, a warm pad, a faint touch of oud harmonics and a very soft shaker, about 90 BPM, ending on a resolving chord, with no vocals, no risers and no drums.
- I chose **take a**: its LRA is 2.6 LU against 3.7 LU for take b, and its per-second level is flatter (-14 to -16 dB). Its own ending decays at about 22.2 s, which lands on the end card. Take b is kept in `raw/`.
- **Ducking follows critic note #9, "a real bed".** The music gain is computed so the voice sits about 15 dB above it while speaking:
  - measured voice-over-music margin per line: L1 15.0, L2 13.5, L3 16.5, L4 14.6, L5 15.0 dB;
  - the music rises 4 dB between lines (only partly, because the gaps are short);
  - it rises 5 dB on the end card, not the 15 dB jump of day 01;
  - gains: -12.2 dB under the voice, -8.2 dB between lines, -7.2 dB on the end card.

## Sound effects (real objects only)

There are no whooshes. The storyboard's `whoosh-dive`, `whoosh-out` and `dust-puff` were not made. The dive is carried by the music, the dust tap and the spray hiss.

New effects were made with `eleven_text_to_sound_v3`, 4 takes each, and picked by measurement: onset, number of transients and tail.

| Effect | Take | Why |
|---|---|---|
| remote-beep | a | clean ~1.5 kHz beep, 60 ms |
| ac-airflow | a | louvre whirr, then steady air, then a clean decay |
| panel-open | c | a click plus a short creak (the other takes are a bare click) |
| filter-slide | d | most plastic body |
| dust-tap | c | two taps about 1 s apart |
| spray-hiss | a | one continuous hiss with no clicks |
| panel-close | a | one snap; it is shared with day 09 |

Reused effects:
- tick, msg-sent, msg-received and logo-sting are the day-01 files;
- the shutter was generated on day 09 and is shared here.

Cues in `timeline.json` → `sfx_cues`. Each cue time is the moment of the sound's transient. `file_start_s` gives where to place the file. For airflow and spray, the cue time is where the sound starts.

| Time (s) | Effect | Tied to |
|---|---|---|
| 0.05 | remote beep | the unit beeps into heat mode |
| 0.15 | warm airflow | under L1, fading by 3.8 s |
| 3.33 | panel opens | «فلتره» |
| 3.79 | filter slides out | end of «فلتره» |
| 5.28 | dust tap | «غبرة» |
| 8.70 | spray hiss, 2.6 s | «نغسل» |
| 11.41 | panel closes | after «جدارية»: the filter goes home |
| 12.20 / 14.34 / 15.10 | ticks, pitched 0 / +2 / +4 semitones | «ثلاث», «للسباكة», «والسخان» |
| 16.25 | shutter | «صوّر» |
| 18.23 | message sent | «وأرسلها» |
| 19.69 | message received | reply bubble |
| 20.19 | logo sting | end card |

## Mix and loudness

- Preview mix: **-14.0 LUFS integrated** (ffmpeg ebur128), **true peak -2.3 dBTP**, LRA 4.4 LU. ffmpeg `loudnorm` reads the same file at -14.4 LUFS and -2.3 dBTP.
- Recipe: mix gain of -0.6 dB, then a limiter at -1.6 dBFS.
- Re-measure loudness on the final render if the film is rebuilt from the stems.

## Credits

Day 03 used **about 822 credits**, taken from the per-generation prices:

| Item | Credits |
|---|---|
| Speech, 10 takes | 256 |
| Scribe, 5 transcriptions | 101 |
| Music, 2 takes | 375 |
| SFX, 28 takes | 90 |

The account went from 22,301 to 24,511 for all three days together (2,210 credits). Every generation call was made once and nothing failed. ElevenLabs flow: "Towering day-03 v2 audio" (`efZMdOPVV4826eYqaYXm`).

## What changed since day 01

These changes apply to days 03, 06 and 09, following the day-01 critic.

1. **No whooshes.** Every effect is a real object.
2. **Pings only with a phone on screen.** Message sounds play only where the storyboard shows a phone.
3. **The VO no longer reads the on-screen text.**
4. **The music is a real bed.** It sits about 15 dB under the voice, not 21 dB, and rises only about 5 dB on the end card.
5. **Effects land on their transient.** Each effect's loudest moment is placed exactly on its cue time (`align: peak`, with `file_start_s` in the timeline), not its file start.
6. **Independent transcription.** Each chosen take is transcribed with Scribe from a fresh asset, which avoids the TTS echo.

## What needs the owner's ear

I cannot hear. Every choice above was made by measurement, so please listen for these:

1. **Najdi delivery.** Does it sound like a neighbour talking, not an announcer? Check «بتشغّل» (the shadda), «دفا», «تراه», «غبرة», «لين», «تصليحات» and «واتساب».
2. **The L1 question intonation.** «الليلة؟ … فلتره؟» should sound like two light questions, not a warning.
3. **The music.** Does the faint oud and marimba come through? Is there no vocal-like texture? Does it sound like a cosy winter afternoon rather than stock music?
4. **The effects.** Does the "remote beep" sound like a real AC unit? Is the spray hiss water and not white noise?
5. Listen once on phone speakers.
