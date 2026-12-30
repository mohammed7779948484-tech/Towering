# Look bible v2 - Towering shorts, January 2027

One brand, twelve worlds. Written 2026-12-30 by the motion director for the v2 remake of the 12 shorts (days 01, 03, 06, 09, 11, 15, 17, 20, 22, 24, 27, 29). Rules come from [../../../_shared/ad-rules.md](../../../_shared/ad-rules.md) and win over anything here. Tokens, fonts and safe zones come from [../../../toolkit/design-system.md](../../../toolkit/design-system.md); this file says how they move.

## 1. What was wrong with v1 (frames checked 2026-12-30)

Contact sheets of day-01, day-06 and day-17 at one frame every 3 s:

- Every film is the same navy gradient with the same orange arc bottom-left and grey tower bars bottom-right. No film has a place.
- Props are small flat icons floating centre-screen (a tap 25 % of frame width, a 14 %-wide toolbox). 40-60 % of every frame is empty navy.
- Text sits in one top-right block at 52-64 px; the frame below it is dead.
- A white card arrives empty for a beat before its rows (day-01 at ~4 s): a dead frame.
- The end card is the same static stack every film, and it is half the film's last 4 s.
- No voice; the pad carries nothing; cuts are on a clock, not on words.

## 2. The idea in one line

**We are inside the customer's own Riyadh villa, one room per film, and the camera walks to the problem.** Every film is a real-feeling illustrated room, drawn big, layered, lit, with the problem object filling a third or more of the frame, and Arabic type that is part of the set, not a caption over it.

## 3. Illustration style: layered 2.5D flat

- **Flat shapes, real light.** Vector flat fills, no outlines, but every surface has three values: base, shade (base -12 % L), light (base +10 % L). One soft key light per room (window, pendant, under-cabinet strip), drawn as a 20-35 % opacity gradient wedge plus a 6-10 % opacity bloom.
- **Texture.** A grain overlay on every frame: `@remotion/noise` `noise2D` at 2 px cells, 4-6 % opacity, re-seeded every 2 frames (film-like, never static). Surfaces get material passes: marble veins (`@remotion/paths` curves at 8 % opacity), wood grain stripes, tile grout lines, fabric weave (repeating 4 px pattern at 5 %).
- **Riyadh villa, not generic.** Recurring cues: majlis floor cushions (جلسة أرضية) and sadu-pattern strip, gypsum cornice with a step profile, mashrabiya-pattern window screen casting patterned light, beige porcelain floors 60x120, wall-split AC above a window, roof water tank silhouette, palm and sand-stone wall through windows, brass and chrome mixers, dallah and finjan on a tray. No people's faces: we show hands, sleeves (white thobe cuff, a technician's navy sleeve with an orange cuff stripe), shadows and silhouettes.
- **Scale.** The hero object takes 35-60 % of frame height in its hero shot. Nothing important is smaller than 20 % of frame width. No floating icon on an empty field, ever.
- **Label.** «المشاهد توضيحية» stays on every film, 30 px, 60 % white or 60 % ink, bottom-left inside the safe zone (x 60-400, y 1460-1490), for the whole film.

### Layer stack (every room scene, back to front)

| z | Layer | Parallax factor | Blur when not in focus |
|---|---|---|---|
| L0 | sky/outside through window, wall colour field | 0.15 | 0-2 px |
| L1 | back wall details: tiles, cornice, mashrabiya, AC unit | 0.35 | 2-6 px |
| L2 | mid furniture: vanity, counter, sofa, door | 0.6 | 0-8 px |
| L3 | hero object (mixer, filter, hinge, tank valve) | 1.0 | 0 px in focus |
| L4 | foreground occluder: towel edge, plant leaf, door frame, cushion | 1.4 | 10-18 px (always soft) |
| FX | light wedges, dust motes, steam, water, sparkle | own | n/a |
| TYPE | kinetic type plane | 0 (locked to screen) or 0.8 (set type) | n/a |

Build each layer as an absolutely positioned 1.25x oversized group so pans never show an edge.

## 4. Camera

The camera is a single transform on the scene root: `translate(x,y) scale(s)`, layers multiply x/y by their parallax factor. Moves:

| Move | Spec | Use |
|---|---|---|
| Push-in | scale 1.00 → 1.12 over 2-4 s, ease `Easing.bezier(0.33,0,0.2,1)` | the problem shot, every film |
| Snap push | scale 1.0 → 1.35 in 8 frames, `Easing.bezier(0.7,0,0.2,1)`, plus 3-frame motion blur | the hook's "look at this" |
| Lateral pan | x ±220-420 px over 1-1.6 s, same bezier | room-to-room in one continuous set |
| Rack focus | two layers swap blur 0↔10 px over 10-14 frames | type → object, object → phone |
| Whip | x 1080 px in 6 frames with `@remotion/motion-blur` `<CameraMotionBlur shutterAngle={180} samples={8}>` | scene change between two rooms |
| Drift | ±6 px sine on x/y, 4 s period | any held frame, so nothing is ever static |

Camera never stops dead: after any move, drift continues. Holds longer than 0.8 s without drift or an element moving are a bug.

## 5. Colour: one brand, a world per film

Brand constants on every film: orange `#DB5224` is the one accent (key word, check, pin, cursor, the problem's highlight); navy `#14385C` is the type colour on light grounds and the end-card ground; white `#FFFFFF` type on dark grounds. IBM Plex Sans Arabic only.

Each film gets its own ground palette (backgrounds are never the v1 navy gradient except the end card):

| Film | World | Ground / walls | Secondary | Type colour | Light |
|---|---|---|---|---|---|
| 01 | year-end villa, bathroom → majlis → entrance | warm sand `#E9DCC6`, tile `#D7C7AE` | dusk window `#F2A65A` → `#5B4A7A` | navy | low gold sunset through window, last sun of 2026 |
| 03 | bedroom with split AC, late winter afternoon ("tonight" is coming) | off-white `#F4F1EC`, wall `#E6E1D8` | cool grey filter dust `#9AA3AD` | navy | white daylight, dust motes in beam |
| 06 | master bathroom at 2 a.m., heard from the bedroom down a dark corridor | night blue `#0E1E36` → `#1B3358` | moonlight `#9FB6D9`, phone glow `#CFE3FF` | white | moon wedge through mashrabiya, phone light |
| 09 | majlis, report on phone | dates-brown majlis `#6B4A33`, sadu red `#9C2F25` | cream cushions `#EFE3CF` | white on dark, navy on cards | warm pendant |
| 11 | bedroom, heater-on smell, AC first run | dusty rose-beige `#E7D3C8` | steam/haze white 30 % | navy | hazy, soft, then clear |
| 15 | entrance/majlis door | stone `#D8CFC2`, wood door `#8A5A3B` | brass `#C9A15B` | navy | side window, hard shadow |
| 17 | majlis marble floor, worm's-eye camera | marble white `#F3F1EE`, veins `#B9B4AE` | gold reflections `#E8C98A` | navy | glossy sweep (specular band) |
| 20 | over-the-shoulder phone, any room | mint-grey `#DCE5E2` | phone UI white | navy | flat, clean |
| 22 | majlis prepared for Ramadan | deep green `#1F3B33` + lantern gold `#E2B35C` | crescent cream `#F5E9C8` | white | lantern pools, warm |
| 24 | living room floors and glass, bright morning | sky `#CFE6F5`, floor `#E8E2D8` | glass cyan `#BFE3EE` | navy | strong window light, caustic glints |
| 27 | kitchen cream | kitchen cream `#F1E6D2`, cabinets `#C9B79C` | chrome `#C8CED4` | navy | under-cabinet strip light |
| 29 | living room wall, paint | chalk `#F2EFE9` | scuff grey `#A7A09A`, fresh paint white | navy | soft side light, roller sheen |

Each film's palette goes in `brand.ts` as `worlds.dayNN` so animators never pick colours by eye.

## 6. Type: choreography that fills the frame

Scale on the 1080x1920 canvas:

| Role | Size | Weight | Use |
|---|---|---|---|
| Hook | 104-120 px | 700 | first 2 s, max 2 lines, max 4 words a line |
| Beat line | 72-92 px | 700 | the one idea of a shot |
| Body / list item | 52-60 px | 600 | list rows, chat text set big |
| Small (label, CTA sub) | 40-44 px | 500 | «نرد عربي وEnglish», «داخل مدينة الرياض» |
| Micro | 30 px | 500 | «المشاهد توضيحية» only |

Nothing in a film is below 40 px except the 30 px label. Line height 1.3 (Plex Arabic reaches past tighter lines). No `letter-spacing` on Arabic. No `overflow:hidden` on text.

Choreography rules:

1. **Word by word, on the voice.** Beat lines enter word-group by word-group as the VO says them (from `timeline.json`, below). Each group: rise 40 px + opacity 0→1 + blur 8→0 px over 9 frames, `spring({damping: 200, mass: 0.6})`. RTL: groups enter from the right edge first.
2. **The key word turns orange and grows.** One word per beat (the noun or verb that matters) scales 1.0 → 1.08 and colour-sweeps to orange via a clip-path wipe right→left over 8 frames, landing on the stressed syllable.
3. **Type is in the set when it can be.** Text written on the mirror's fog, on a sticky note on the fridge, painted on the wall, embossed on the marble, glowing on the phone. Set type takes the layer's parallax (0.8) and perspective skew up to 6°.
4. **Fill the frame.** Every frame has type or the hero object (or both) covering at least 55 % of the safe area. A text block sits in the upper safe band (y 220-760) or lower band (y 1000-1480), never centred and small.
5. **Exits are motivated.** Type leaves by the next camera move (it pans out with the set), by a wipe that the hero object makes (water drop, roller stroke, cloth wipe), or by breaking into the next line. Never a plain fade to nothing.
6. **Max 7 words on screen at once** except the list beat (max 4 rows of ≤ 5 words).
7. Digits: Arabic-Indic (٣ ٤), never a leading ٠. No price, no 249, no ريال, on any frame (R7). The 249 offer lives only in caption and pinned comment.

## 7. Motion rules

- **Easing.** House curve `Easing.bezier(0.33, 0, 0.2, 1)` for moves; entrances `spring({damping: 200})` (no bounce) for type, `spring({damping: 12, stiffness: 180})` (one small overshoot) for objects that "pop" (checks, pins, toolbox lid). Linear only for drift, water fall and grain.
- **Overlap.** The next element starts before the last finishes: offset 3-5 frames between word groups, 6 frames between list rows, camera move starts 4 frames before the cut it motivates.
- **No dead frames.** At every frame at least one of: camera drift, a moving FX (motes, drip, steam, shine), a type animation. Checked by stepping the render at 5-frame intervals.
- **No empty navy between scenes.** Scene changes are one of: match cut, whip pan with motion blur, wipe by an object (a hand, water sheet, roller, cloth, door swing), or a continuous camera move through the set. Crossfades only between two full frames and ≤ 6 frames. Never a dip to a colour.
- **Match cuts** (shape or motion carries over): drip circle → check circle → WhatsApp send button; tap handle rotation → toolbox latch rotation; phone camera shutter → photo landing in chat; AC louvre swing → page turn.
- **Holds.** An idea holds ≥ 0.6 s after its last word lands, ≤ 1.4 s.
- **Transitions library.** `@remotion/transitions` `TransitionSeries` with `slide()`, `wipe()`, `clockWipe()` and custom presentations (object wipe = a mask that follows the object's path). Timing via `springTiming({config:{damping:200}, durationInFrames: 10-14})`.
- **Shapes and lines.** `@remotion/shapes` for check circles, pins and badges; `@remotion/paths` `evolvePath` for drawing checkmarks, report underlines, path of a water drop, and marble veins.
- **Lottie** (`@remotion/lottie`) only for the logo sting if a designer delivers one; otherwise the sting is built in React (section 10). No text in Lottie.
- **3D.** Not used. `@remotion/three` costs render time and adds nothing a layered 2.5D room doesn't give here.
- fps 30. Resolution 1080x1920. Render at CRF 18, H.264, AAC 48 kHz 192 kbps.

## 8. Sound: VO and SFX drive the cuts

### timeline.json (contract with the sound team)

Each film has `videos/v2/day-NN/audio/timeline.json` produced by the sound team from the final VO (ElevenLabs alignment or forced alignment). Shape:

```json
{
  "fps": 30,
  "vo": "audio/vo.mp3",
  "lead_in_s": 0.4,
  "lines": [
    {"id": "L1", "start": 0.40, "end": 4.10,
     "words": [{"w": "آخر", "start": 0.40, "end": 0.62}, ...]}
  ],
  "sfx": [{"id": "drip-1", "file": "sfx/drip.mp3", "at": 0.00, "gain_db": -6}]
}
```

Animators import it and never hard-code a word time. Helper: `wordFrame(lineId, wordIndexOrText, 'start'|'end')` returns a frame.

### Cut rules

- A **cut or camera move lands 2 frames before the first word** of the line it belongs to (eye leads ear).
- A **key-word colour sweep lands on the word's start**; a **pop/check lands on the word's start**, its SFX on the same frame.
- A list row lands on its item's first word, one row per item, never all at once.
- A line's type leaves no earlier than 8 frames after the line's `end`.
- Leave 0.25-0.5 s of no speech between lines; the SFX fills it (a whoosh on the move, the object's own sound).
- The film may start with 0.3-0.5 s of SFX before the first word: that sound is the scroll-stopper.

### Mix

| Element | Level | Notes |
|---|---|---|
| VO | -16 LUFS integrated target for the master, VO peaks -3 dBFS | always on top |
| Music bed | -26 to -30 dB under VO, duck a further 4 dB while VO speaks | warm, sparse; ends with the logo sting resolve |
| SFX | -10 to -18 dB, object sounds louder in the hook | each SFX lands on a picture frame |
| Room tone | -40 dB | per room: bathroom reverb, majlis soft, night silence + fridge hum |

Every SFX in a storyboard is named with its cue id so the sound team can generate or pick it (ElevenLabs sound effects) and place it in `timeline.json`.

### Burned-in captions

Films are watched sound-off, so the on-screen beat lines must carry the message by themselves. Separately, a small caption track (44 px, 600, white on 70 % navy pill, y 1330-1480) shows the VO line verbatim only where the on-screen type differs from what is spoken. Keep it out of the hook's first 2 s (the hook type does that job).

## 9. Structure of a 22-25 s film

| Part | Time | Job |
|---|---|---|
| Hook | 0-2.0 s | sound + motion + big type; the problem in close-up |
| Problem → turn | 2-6 s | camera pulls to show the room; the line that names our answer |
| Proof beats | 6-15 s | 2-4 concrete beats, each with its own move or match cut |
| Trust line | 15-18 s | scope first, written approval, photo report (as the record allows) |
| CTA | 18-20 s | the WhatsApp action, in the set (phone in hand) |
| End card | last 3.0 s | shared animated end card + logo sting |

## 10. End card system (shared, animated)

Duration 3.0 s (90 frames). Ground: brand navy `#14385C` with the film's world colour as a 12 % radial glow from the top-right, plus grain. It arrives by the film's last move (the phone screen zooms to fill the frame and becomes the card, or the door closes onto it); never a cut to navy from nothing.

| Frame | What happens | SFX |
|---|---|---|
| 0-14 | The orange swoosh of the logo draws itself (`evolvePath`, right→left) across the upper card, from 120 % width down to logo size, landing at the logo position (centre x 540, y 470, logo 220 px tall) | `logo-sting` swoosh rise |
| 10-22 | Tower bars rise from the swoosh baseline, staggered 3 frames, `spring({damping: 14})` | three soft ticks inside the sting |
| 20-30 | Wordmark «TOWERING STRUCTURE» and «تاورينج ستراكشر» slide up 24 px, 600, 40 px | sting resolve chord |
| 26-40 | CTA line (from the film, 84 px, 700, white, key word orange), e.g. «صوّرها وأرسلها واتساب» | none |
| 34-46 | WhatsApp pill: orange `#DB5224`, 96 px tall, white 56 px «053 996 3335» with WhatsApp glyph; pops `spring({damping: 12})` | `pop-soft` |
| 42-54 | Small lines 40 px: «نرد عربي وEnglish» · «داخل مدينة الرياض»; on days with the offer optional «زيارة الشتاء» pill above the CTA (no price) | none |
| 54-90 | Hold with life: the pill breathes 1.00 ↔ 1.03 every 30 frames, grain runs, glow drifts | music tail |

All end-card text inside the safe zone (x 60-930, y 220-1500). «المشاهد توضيحية» stays bottom-left.

The end card is a component `<EndCard cta=… keyWord=… world="day01" offerPill={bool} />` shared by all films.

## 11. The twelve worlds at a glance

| Film | Room | Signature move | Hook frame (0 s) |
|---|---|---|---|
| [01](../storyboards/day-01.md) | villa at the last sunset of 2026 | dollhouse pull-out from one drop to the whole villa section; «بعدين» sticky notes ticked off | a swollen drop at a sunlit spout |
| [03](../storyboards/day-03.md) | off-white bedroom, late afternoon | dive through the AC filter into a dust landscape, washed clean | louvres open, dust cloud blows at camera |
| [06](../storyboards/day-06.md) | night bathroom → corridor → bedroom | the drip's sound ring travels through the dark house | one moonlit drop, «تِك…» |
| [09](../storyboards/day-09.md) | evening majlis | dive into each report photo and out again | door closes, phone buzzes |
| [11](../storyboards/day-11.md) | rose-beige bedroom in haze | the smell ribbon writes «ريحة؟»; the clean-air ribbon un-writes it | smoke leaving the vent |
| [15](../storyboards/day-15.md) | stone corridor, wooden door | x-ray door cut-away; door swing as the wipe | door bounces back ajar, then the shove |
| [17](../storyboards/day-17.md) | majlis marble, worm's-eye | the room appears mirrored as the polish passes; type in the reflection | a finger draws one shining stripe in a dull floor |
| [20](../storyboards/day-20.md) | mint-grey bathroom through a phone | the viewfinder is the frame; shutter is the cut; prints fill a strip | focus square on a drip, shutter on «يصوّر» |
| [22](../storyboards/day-22.md) | dark villa, night-green | the lantern walk: rooms exist only in its light | the lantern ignites |
| [24](../storyboards/day-24.md) | bright morning majlis, guest POV | squeegee wipes the lens itself | front door swings open on a dull room |
| [27](../storyboards/day-27.md) | kitchen cream, Ramadan evening | the counter slices open as a section to follow the water under the sink | rushed mixer + steaming pot, then stop |
| [29](../storyboards/day-29.md) | chalk living room | the paint roller is every cut and paints the type on | macro scuff, sofa arm scrapes the wall |

## 12. Checks before a film is called done

1. Frames every 5 frames stepped through: no dead frame, no empty ground, no dip to colour.
2. Contact sheet at 1 frame/s: every frame has the hero object or type over ≥ 55 % of the safe area.
3. Type ≥ 40 px (except the 30 px label), Arabic joins, nothing clipped, inside the safe zone (render with guides).
4. Each cut within ±2 frames of its word in `timeline.json`.
5. Rules: no price/249/ريال on any frame; nothing electrical (no sockets, switches, wires, breaker boxes, light-fixture repair shown being worked on: a ceiling light may exist in a room but is never the subject); no «الدفع بعد»; installments only as «متاح التقسيط»; offer mentions only on days 01-08 (only day 01, 03, 06 here); no warranty, speed, 24/7, counts, "best".
6. Mix at -16 LUFS, VO intelligible on phone speaker.

## 13. Libraries (Context7 checked 2026-12-30)

| Package | For | Install into `videos/remotion` (same version as `remotion`, 4.0.552) |
|---|---|---|
| `@remotion/transitions` | `TransitionSeries`, `slide`, `wipe`, `clockWipe`, `fade`, custom presentations, `springTiming` | yes |
| `@remotion/motion-blur` | `CameraMotionBlur` on whips and snap pushes; `Trail` for falling drops | yes |
| `@remotion/noise` | grain, dust-mote drift, steam wobble, drift paths | yes |
| `@remotion/paths` | `evolvePath` for checks, swoosh, underlines, veins; `getPointAtLength` for drop paths | yes |
| `@remotion/shapes` | circles, pins, rounded rects, stars for sparkle | yes |
| `@remotion/lottie` | only if a designed logo sting arrives | optional |
| `@remotion/three` | not used | no |

API notes from the Context7 read (remotion.dev docs):
- `<CameraMotionBlur shutterAngle samples>`: defaults 180 / 10, recommended samples 5-10; children must be absolutely positioned (`AbsoluteFill`); it renders `samples` sub-frames, so wrap only the whip/snap-push sequences, never the whole film, and it slightly shifts colours: check orange against `#DB5224` after it.
- `<Trail layers lagInFrames trailOpacity>` (all required): for falling drops use `layers={5} lagInFrames={0.4} trailOpacity={0.5}`.
- `springTiming({config, durationInFrames, durationRestThreshold})`: set `durationRestThreshold: 0.001` so the spring isn't cut off; `clockWipe({width, height})` needs the video size from `useVideoConfig()`.
- `evolvePath(progress, d)` returns `strokeDasharray` / `strokeDashoffset` for a `<path>`; progress 0 → 1 draws it.
