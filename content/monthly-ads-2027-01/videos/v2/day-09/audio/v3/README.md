# Day 09 audio v3 (Fri 8 Jan 2027, no offer)

This is v2's audio (see `../README.md`) with the critic's fixes. Build it with `python3 -I tools/build.py` from this folder. That writes `vo.wav`, `music*.wav`, `sfx/`, `sfx-bus.wav`, `mix-preview.wav` and `timeline-v3.json`. Nothing here has been published.

## Voice-over

| Line | Text | Take |
|---|---|---|
| L1 | الفني طلع… وش تعرف عن اللي سوّاه؟ | v2 b (`../raw/L1_b_*`) |
| **L2** | **بعد الزيارة، يوصلك تقرير بالصور: وش سوّينا بالضبط،** | **v3 a, one take: `raw/L2v3_a_kzvi3jx5.mp3` (gen `kzvi3jx5bWNQtBdHJuMH`)**, Ziyad `pNGUEZc2WLum9bjP611g`, `eleven_v4`, `[warmly]` |
| L3-L5 | unchanged from v2 | v2 b takes, same times |

- **L2 drops «زيارة الشتاء»:** day 09 posts after the offer closes on 7 Jan.
- **Scribe heard all 8 words**, with language confidence 0.983. It ended the line with «؟», as on v2, so check by ear that «وش سوّينا بالضبط،» sounds like a list and not a question.
- **Word times** in `timeline-v3.json` come from that Scribe pass.
- **L3 is pinned at its v2 time** (first word 9.71 s), so the gap before L3 is about 1.4 s.

**Owner must confirm:** L2 now promises a photo report after *every* visit. The how-we-work page says only "a short report after". If the photo report is not standard, change L2 to «يوصلك تقرير قصير…» (one new take).

## Sound effects (only what the picture makes)

| t (s) | Effect | Picture |
|---|---|---|
| 0.33 | toolbox clack | A05: the toolbox set down on the tile |
| 0.47 | phone buzz | notification drops |
| 2.24 | cloth wipe | H15: the one wipe shot |
| 5.86 | received | print 1 lands, on «تقرير» |
| 10.57 | received (quiet) | note card arrives, on «انتبه» |
| 15.42 | sent | «أفكّر فيها» pressed, reply sent |
| 18.69 | shutter | S07 freezes with a white flash, on «صوّره» |
| 19.49 | sent | the photo lands in the thread |
| 21.41 | logo sting | end card |

These cues were dropped from v2:
- the door close (there is no door in shot);
- the third ping on «قطعة»;
- the AC panel snap. The picture at 7.3-8.6 s is now H14, a cordless driver, and there is no true driver sound in the library, so the cut rides the music.

## Mix

The mix measures **-14.1 LUFS integrated, -1.9 dBTP true peak, LRA 4.8 LU** (on the rendered MP4: -14.1 LUFS, -2.0 dBTP). Voice over music: L2 15.2, L3 14.9, L4 14.6, L5 16.1 dB.

## Credits

The v3 L2 take and its Scribe check were made in an earlier session; their exact cost is not logged here. At v2 rates that is about 25 + 20 credits. The rebuild that dropped the panel snap was local: 0 credits.
