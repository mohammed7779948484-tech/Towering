# Day 01 (31 Dec 2026) v2: audio

Complete audio for the remade day-01 9:16 video: voice, music, sound effects, a cue timeline, and a preview mix. Everything was made with ElevenLabs (MCP), and the mix was done locally with ffmpeg and numpy. Nothing here has been published.

## Files

| File | What it is |
|---|---|
| `vo.wav` | VO stem, 48 kHz, 24-bit, mono, 25.0 s. All 4 lines are placed on the final timeline. First word starts at 0.25 s and the last word ends at 21.46 s. Integrated loudness is about -16 LUFS. |
| `music.wav` | Music bed, unducked, at its original level (about -14.4 LUFS). Stereo, 25.0 s, with a 0.8 s fade-out at the end. |
| `music-ducked.wav` | The same bed with the ducking envelope used in the preview mix: -21 dB under the voice, -11 dB between lines, -6 dB on the end card. |
| `sfx/*.wav` | One file per effect. Each is trimmed to about 5 ms before its onset and normalised to a -1.5 dBFS peak. Files: `drip`, `whoosh`, `tick`, `toolbox-latch`, `msg-sent`, `msg-received`, `logo-sting`. |
| `sfx-bus.wav` | All SFX cues placed at their cue times, at the mix gains used in the preview. Provided for reference only. |
| `mix-preview.wav` | VO + ducked music + SFX bus, 25.0 s, stereo. |
| `timeline.json` | For each VO word: text, start and end on the final timeline. Also line boundaries, SFX cue times with gains and reasons, music gains, and loudness numbers. |
| `raw/` | Original ElevenLabs downloads, including both takes of everything. `raw/tts_words.json` holds the TTS engine's own alignment. Its timings are not used; see the transcription section. |
| `tools/` | `build.py` rebuilds every deliverable from `raw/`. `analyze.py` and `speechspan.py` are the measurement scripts used to choose takes. |

To build: run `python3 -I tools/build.py` from this folder.

## Voice

- Voice: Ziyad - Natural Saudi Arabic, `pNGUEZc2WLum9bjP611g`, confirmed present in `creative_list_voices`.
- Model: `eleven_v4`, with the tag `[warmly]` at the start of each line and no speed change.
- Method: one take per line, 2 variations each. Take **b** was chosen for all 4 lines:
  - It is the shorter take in every case.
  - The L1 b take keeps the pause at «…».
  - Using one take letter keeps the voice consistent across lines.
- Gaps between lines: 0.45 s, 0.40 s and 0.50 s (the last one is a beat before the call to action).

| Line | Speech on the timeline (s) |
|---|---|
| L1 | 0.15 – 5.27 |
| L2 | 5.72 – 13.94 |
| L3 | 14.34 – 18.80 |
| L4 | 19.30 – 21.46 |

**Length is over target.** Spoken audio is about 20.0 s, and the VO ends at 21.46 s. The brief targeted 16–19 s. The tightened script read at a natural pace is still about 1–2.5 s longer than that. I did not speed it up.

If the VO must be shorter, the options are:
- tighten the line gaps to about 0.25 s, which saves about 0.5 s;
- trim the internal pause after «بعدين:» (0.34 s);
- cut words from the script.

With the current VO, the suggested film length is **25.0 s**: VO end plus 3.54 s of end card. The end card starts at about 21.96 s.

## Transcription check

The first attempt used `creative_transcribe_audio` on the TTS generations directly. It returned the TTS prompt text, `[warmly]` included, with the engine's own timings, so it was not an independent check.

I then attached the 4 chosen takes as fresh assets and transcribed them with Scribe v1. Those transcripts are real: they are billed and differ in timing and punctuation from the TTS output.

| Line | Scribe heard | Result |
|---|---|---|
| L1 | آخر يوم بالسنة. وللحين الحنفية اللي قلت عنها بعدين تنقط | all 10 words match |
| L2 | زيارة وحدة تخلص لك قائمة بعدين. ثلاث إصلاحات صغيرة وغسيل لين أربع مكيفات وفحص للسباكة والسخان | all 16 words match |
| L3 | قبل نجيك نأكد لك وش ينصلح والقطع بموافقتك المكتوبة. | all 9 words match |
| L4 | صورها وأرسلها لنا WhatsApp | all 4 match; «واتساب» was written in Latin letters, which is only how it was spelled |

All 39 words were recognised, and the `[warmly]` tag was not spoken. Scribe's language confidence was ara 0.96–0.997, with L4 at 0.89. The lower L4 score is probably because of "WhatsApp", but that is my guess.

Word times in `timeline.json` come from this independent transcription, not from the TTS alignment. The TTS alignment is shifted later by the tag: for example, it puts «آخر» at 0.34 s in the file, while the audio actually starts at about 0.1 s. Scribe's word times are themselves about ±40 ms. Each word's `text` field uses the script's spelling, and the `asr` field holds what Scribe heard.

**The owner needs to listen.** A transcript cannot judge Najdi pronunciation, stress, or whether the delivery sounds warm and natural or like an advert. Words to check:
- the shadda in «تنقّط» and «تخلّص»;
- «نأكد» (the hamza);
- «لين» (meaning "up to");
- «ينصلح»;
- that «واتساب» is said the Saudi way.

## Music

- Model: `eleven_music_v2_5`, instrumental, 25 s. The prompt asked for a modern warm Gulf pop bed with light oud and soft qanun over a gentle beat, about 96 BPM, uplifting, with no vocals and a resolving end.
- I generated 2 takes and chose **b** (`NxjYn8qb`). Its loudness range is 0.7 LU against 2.6 for take a, which makes it the steadier bed under a voice. It is also a little brighter, and its ending decays more (last 0.5 s at -17 dB RMS against -12.5 for take a).
- The beat estimate is about 89 BPM. Most of the energy is below 150 Hz, so the bed is bass-heavy.
- I cannot hear whether the oud or qanun actually comes through. **The owner should check that it sounds Gulf-tinged and that there is no vocal-like texture.**
- Take a is kept in `raw/`.

## Sound effects

All effects were made with `eleven_text_to_sound_v3`, 2 takes each. I chose by measurement (onset, single transient, tail), not by listening.

| Effect | Take chosen | Notes |
|---|---|---|
| drip | b | single transient at 0.17 s in the original |
| whoosh | b | |
| tick | b | onset right at the start |
| toolbox latch | b | |
| message sent | b | single blip |
| message received | a | two pops, 90 ms apart |
| logo sting | a | longer plucked tail, 1.9 s |

Cue times for each effect are in `timeline.json` → `sfx_cues`:
- drip at 0.05, 2.89 and 4.69 s;
- whoosh at 5.60, 14.22 and 19.18 s;
- toolbox latch at 6.80 s;
- ticks at 8.95, 11.43, 12.81 and 13.41 s, on «إصلاحات», «مكيفات», «السباكة» and «السخان»;
- message sent at 20.20 s, on «أرسلها»;
- message received at 21.66 s;
- logo sting at 22.01 s.

The `gain_db` value on each cue is the level used in the preview mix. Each cue time is the moment of the sound's transient: the files start about 5 ms before onset, so place each file at its cue time.

## Mix and loudness

- Ducking: the voice sits 16–19 dB above the music while speaking. Measured per line: L1 18.9 dB, L2 17.3, L3 16.0, L4 19.1.
- Between lines the music rises only a little, because the gaps are short (0.4–0.5 s) and the envelope releases over 0.35 s. It comes up fully on the end card.
- Preview mix: **-14.0 LUFS integrated** (ebur128), **true peak -1.9 dBTP**, LRA 4.2 LU. ffmpeg `loudnorm` reads the same file at -14.4 LUFS and -1.9 dBTP; its gating differs on a 25 s clip.
- Recipe: mix gain is -0.5 dB, followed by a limiter at -1.6 dBFS.
- If you rebuild the mix in Remotion from the stems, re-measure loudness on the final render.

## Credits

Credits used were 779 (account usage went from 21,504 to 22,283; the budget was 6,000):

| Item | Credits |
|---|---|
| Speech, 8 takes | 266 |
| Music, 2 takes | 375 |
| SFX, 14 takes | about 23 |
| Scribe, 4 real transcriptions | about 115 |
| First Scribe attempt (echoed the TTS) | 0 |

Every generation call was made once and nothing failed, so there were no retries. ElevenLabs flow: "Towering day-01 v2 audio" (`FKYKG9FB8VkPPsn8QoXe`).
