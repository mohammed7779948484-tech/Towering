# Footage log: real Towering TikTok shots

Logged 2026-12-30 by the footage editor. Source: the company's own TikTok videos, as supplied by the owner in `/mnt/project-files/towering-monthly/tiktok-source/` (read-only, not in Git). Every row below was checked frame by frame (2 fps contact sheets in `contact-sheets/`, then full-res frames at the cut points). Cuts sit on detected scene changes with a 2-frame margin.

- Clips: `../../remotion/public/v2/footage/<id>.mp4` (H.264, yuv420p, CRF 18, no audio). Use in Remotion as `staticFile('v2/footage/<id>.mp4')`.
- Stills: `stills/<id>-<t>.jpg` (1080 wide, sharp, no clear face in focus).
- Check sheet of every clip (first, middle, last frame): `contact-clips.jpg`.

## Rules for describing this footage

- Say only what the shot shows: "a technician washing a wall split under a cover bag". Never "customer X's home", never before/after, never a job the shot doesn't show (no door, marble, paint or mixer repair appears anywhere).
- Never use the electrical segments (excluded below). Don't present H13 (open side compartment with wiring visible) as a hero.
- S08 / A03 show a ceiling hatch over a concealed (ducted) unit. Central and concealed AC are **excluded from the 249 visit**: don't use them in a 249 piece.
- Faces: most crew wear masks and caps. Rows marked face = yes show a recognisable technician face. Calendar day 20 says real footage only with the technician's consent: the owner should confirm the crew agreed to reuse (owner decision). No customer appears in any usable shot.
- Same job: site32, ac-short and facility75's real shots come from one villa (same kitchen sink with black mixer, ceiling hatch, glass stair, night courtyard). home47 is a different home (majlis with beige sofa).

## Sources

| source | size | verdict |
|---|---|---|
| `hq/home47-orig.mp4` | 1080x1920 HEVC, 47.4 s | use 0-30.3 s and 38.2-40.2 s and 45.4-47.4 s. Skip 30.3-38.2 (sockets, electrical), 40.2-43.8 (technician at a wall seam by an LED strip: task unclear, possibly electrical), 43.8-45.4 (feet on floor, unclear) |
| `hq/site32-orig.mp4` | 1080x1920 H.264, 32 s | use 4.2-11.0, 12.1-19.6, 21.4-24.6. Skip 0-4.2 (graphic intro with logo), 11.0-12.1 and 19.6-21.4 (wall switch/socket boxes with wires: electrical), 24.6-32 (logo end card) |
| `ac-short.mp4` | 576x1024, 23.1 s | use 0-3.3, 4.5-12.9, 14.8-19.7. Logo sits in the bottom 15%: all clips cropped to 484x860 from the top (9:16 kept). Skip 3.3-4.5 (technician turns and smiles to camera), 13.0-14.7 (whip pan, blurred), 19.8-23.1 (blur, logo end card) |
| `facility75.mp4` | 576x1024, 75 s | mostly generated/stock-looking shots plus Towering logo and price plates on top. Only real blue-overall shots without overlaid text are usable: F01. Everything else DO-NOT-USE (see below). Its prices are ignored |
| `damakjay.mp4` | 576x1024 | EXCLUDED on the brief (not scanned for use) |
| `site32b.mp4` | 576x1024 | EXCLUDED on the brief |
| `home47.mp4`, `site32a.mp4` | 576x1024 | low-res copies of the two hq files: not needed, use the hq versions |

## Shot log

Framing: W wide, M medium, MCU medium close, CU close. Sharpness from frame inspection plus a Laplacian check (relative within source). "Still" = a frame good enough for a post, with its exact time in the source.

### home47-orig (H): one home, a majlis with a beige sofa and a wall split; night

| id | in-out (s) | clip s | what it truly shows | subject | framing | motion | sharp | face in focus | issues | best use | still |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H01 | 0.00-1.83 | 1.8 | Two technicians in blue overalls step in at an open front door at night, one with a toolbox, one with a blue bucket | door arrival | W, eye level | handheld, steady | good | masked lead; 2nd tech's face partly visible | street and parked cars behind: check no plate or house number reads | **hero** (arrival) | no (face) |
| H02 | 1.90-3.53 | 1.6 | One technician pulls a section of the beige sofa away from the wall under the AC | sofa moving | W | handheld | good | no | none | insert / still | `stills/H02-3.4.jpg` (src 3.4) |
| H03 | 3.60-5.43 | 1.8 | Three technicians pull the sofa out from the wall; split AC visible above | sofa moving, care for the room | W | locked-ish | good | side faces, masked | none | hero/insert | no (faces) |
| H04 | 5.50-7.13 | 1.6 | Two technicians lift cushions and move the sofa clear | sofa moving | W | handheld | good | one profile (masked) | none | insert | no |
| H05 | 7.20-9.43 | 2.2 | Technician sets an aluminium ladder under the wall split, front panel lifted open | AC, ladder | M, low angle | handheld | ok | no (back/side) | none | insert / still | `stills/H05-7.5.jpg` (src 7.5) |
| H06 | 9.50-11.83 | 2.3 | On the ladder, technician works inside the opened indoor unit with a cordless screwdriver | AC opening | M, low angle | handheld | good | profile, masked | none | insert | no |
| H07 | 11.90-14.13 | 2.2 | Fitting the blue wash cover bag around the indoor unit, from behind | AC cover bag | M | handheld | ok | no | none | **hero** (cover) | `stills/H07-13.1.jpg` (src 13.1) |
| H08 | 14.20-16.37 | 2.2 | Cover bag in place over the unit, technician tucks its edge (closer framing) | AC cover bag | M | handheld | ok | no | none | insert / still | `stills/H08-15.4.jpg` (src 15.4) |
| H09 | 16.43-18.40 | 2.0 | Technician sprays water into the coil with a hand spray gun, inside the cover bag | AC wash | MCU, side-back | handheld | ok | no (cap, mask) | none | **hero** (wash) | `stills/H09-17.5.jpg` (src 17.5) |
| H10 | 18.60-20.40 | 1.8 | Bag off, coil exposed, technician on the ladder reaches over the unit | AC after wash | M | handheld | good | no | none | insert / still | `stills/H10-19.3.jpg` (src 19.3) |
| H11 | 20.73-22.53 | 1.8 | Unit closed, technician reaches over its top (refitting), from behind | AC refit | M, low angle | handheld | ok | no | none | insert | no |
| H12 | 22.60-24.13 | 1.5 | Front panel lifted, technician's hands at the filter area of the open unit | AC filter area | M | handheld | ok | profile, masked | dust on filter not visible | insert (filter beat) | no |
| H13 | 24.20-26.27 | 2.1 | Over-shoulder at the unit's right-side compartment, wiring visible | AC side compartment | MCU | handheld | soft | no | **wiring visible: electrical-adjacent** | avoid; not allocated | no |
| H14 | 26.57-28.47 | 1.9 | Technician drives the unit's panel screws with a cordless screwdriver | AC refit | M | handheld | ok | profile, partly visible | none | insert | no (face) |
| H15 | 28.77-30.30 | 1.5 | Technician wipes the indoor unit's front with a cloth | AC final wipe | M | handheld | ok | profile, partly visible | none | hero (end of work) | no (face) |
| H16 | 38.20-40.20 | 2.0 | Technician faces a wall-mounted water heater above kitchen cabinets, from behind | water heater moment | M | handheld | ok | no | the task itself is not visible: say "check", never "repair" or anything electrical | insert / still | `stills/H16-38.5.jpg` (src 38.5) |
| H17 | 45.40-47.40 | 2.0 | From the doorway at night, technicians walk away down the steps with a toolbox toward the cars | leaving at night | W | handheld, steady | good | no (backs) | street and parked cars: plates not legible at this size, check before a large still | **hero** (exit) | `stills/H17-46.5.jpg` (src 46.5) |

### site32-orig (S): one villa, modern interior

| id | in-out (s) | clip s | what it truly shows | subject | framing | motion | sharp | face in focus | issues | best use | still |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S01 | 4.27-7.97 | 3.7 | Crew of five opens a cantilever toolbox on the floor; ladder, spray mop, cleaning products | toolbox opening | W | handheld | good | yes, several (some masked) | brand labels visible on a bag and a mop pack | hero (start of work) | `stills/S01-7.3.jpg` (src 7.3, cropped to toolbox and hands, no faces) |
| S02 | 8.03-10.97 | 2.9 | Technician on a ladder works at a wall split's open front; two crew hold and watch | AC, ladder | W, low angle | handheld | good | yes, two standing crew (masked) | none | insert (crop to top half to drop faces) | no |
| S03 | 12.13-13.20 | 1.1 | Technician kneels at an open kitchen sink cabinet, hands at the drain trap, blue bucket under it | under-sink (plumbing) | M | handheld | good | no (cap, mask, looking down) | short, 1.1 s | hero (plumbing) / still | `stills/S03-13.0.jpg` (src 13.0) |
| S04 | 13.27-14.47 | 1.2 | Technician mops a light porcelain floor beside a glass stair with a spray mop | floor cleaning | W | handheld | ok | frontal but masked + cap | it is mopping, **not polishing** | insert | no |
| S05 | 14.53-15.63 | 1.1 | Technician cleans a glass stair balustrade with a long squeegee | glass cleaning | M | handheld | ok | no | brush motion blur in some frames | hero (glass) / still | `stills/S05-15.3.jpg` (src 15.3) |
| S06 | 15.70-16.93 | 1.2 | Close: gloved hands at a wall unit opened down to its fan housing | AC opened | CU | handheld | soft | yes in last 0.4 s (16.5+) | soft; trim to 15.7-16.4 to avoid the face | insert | no |
| S07 | 17.10-19.60 | 2.5 | Night: technician washes an outdoor AC unit's fins with a pressure gun; bucket and water bottle at its foot | outdoor unit washing | MCU | handheld | ok | yes from 18.5 | outdoor unit not named in the 249 list: use only where the topic allows | insert / still | `stills/S07-17.2.jpg` (src 17.2) |
| S08 | 21.40-22.77 | 1.4 | Kitchen: technician on a ladder, head and arms inside a ceiling access hatch; second holds the ladder | ceiling hatch (concealed unit) | W | handheld | good | no | **concealed AC: outside the 249 visit** | not allocated to 249 pieces | no |
| S09 | 22.83-24.60 | 1.8 | Night courtyard: one technician cleans the stone floor along a lit glass facade | outdoor floor cleaning | W | handheld | soft | no (far) | night grain | insert | no |

### ac-short (A): same villa as site32; cropped 484x860 (9:16) to drop the logo

| id | in-out (s) | clip s | what it truly shows | subject | framing | motion | sharp | face in focus | issues | best use | still |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A01 | 0.00-3.30 | 3.3 | Technician kneels at the kitchen sink cabinet loosening the drain trap over a blue bucket (same sink as S03, other angle) | under-sink (plumbing) | M | handheld | ok (low-res) | yes, side face with mask on chin | low-res: insert size only; logo cropped | insert (day 01) | no (low-res, face) |
| A02 | 4.53-9.43 | 4.9 | Technician on a ladder sprays a wall split inside a blue cover bag; a second technician steadies the ladder | AC wash | W | handheld | ok (low-res) | yes, both (one smiling, one masked) | low-res | hero (AC wash, second home) | no |
| A03 | 9.50-12.90 | 3.4 | Kitchen ceiling hatch, technician inside it on a ladder (same as S08) | ceiling hatch (concealed unit) | W | handheld | ok | no | **concealed AC: outside the 249 visit** | not allocated | no |
| A04 | 14.77-16.80 | 2.0 | Technician on a ladder, head against a wall water heater by an exhaust fan | water heater moment | M | handheld | ok (low-res) | no | say "check" only | spare insert | no |
| A05 | 16.87-19.70 | 2.8 | Night courtyard: crew carry a ladder and toolbox, one cleans the floor | crew on site / leaving | W | handheld | ok (low-res) | no (far) | slight blur near the end | insert | no |

### facility75 (F)

| id | in-out (s) | clip s | what it truly shows | subject | framing | motion | sharp | face in focus | issues | best use | still |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F01 | 61.60-63.20 | 1.6 | Technician on a ladder at a wall water heater (continuation of A04, same villa); top logo cropped, starts after the text plate clears | water heater moment | M | handheld | ok (low-res) | no (face turns to camera after 63.3: excluded) | say "check" only | spare insert | no |

DO-NOT-USE in facility75 (generated or stock look, or text/price plates; logo on every frame): 0-4.9 building facade · 5.0-7.9 heater pipes close-up · 8.0-9.4 ceiling fan vent · 9.4-14.9 man in shemagh at a desk, office worker · 15.0-18.9 man with a trolley case at an office door · 19.0-20.9 technician and man at a boiler · 21.0-22.9 valve with a torch · 23.0-26.9 anemometer at a vent · 27.0-29.9 tablet in a corridor · 30.0-35.9 man walking through a lobby · 36.0-39.9 kitchen sink with a man in dark uniform (price plate) · 40.0-43.4 real ceiling hatch (same as S08) under price/text plates · 43.5-51.9 trolley case and floor scrubber (price plate) · 52.0-54.4 man sweeping a courtyard (price plate) · 54.5-57.9 real night courtyard (same as A05) under price plates · 58.0-61.5 real heater shot under a text plate · 63.3-65.4 heater technician turns to face the camera · 65.4-75.0 office, lobby, logo end card.

## Count

- home47-orig: 17 usable shots (H01-H17), H13 logged but not allocated.
- site32-orig: 9 (S01-S09), S08 logged but not allocated.
- ac-short: 5 (A01-A05), A03 logged but not allocated.
- facility75: 1 (F01).
- damakjay, site32b: 0 (excluded).
- Total: 32 clips cut, 29 allocatable; 12 post stills.

Real footage covers: door arrival, sofa moving, wall-split opening, cover bag, wash, refit, wipe; under-sink trap (one kitchen); water heater "moment" (no visible work); toolbox and ladder; outdoor unit wash; floor mopping and glass balustrade cleaning; leaving at night.

Real footage does **not** cover: dusty filter close-up, dripping tap/mixer, mixer replacement, visible leak, shattaf, cistern, door hinge or handle, marble polishing, polishing machine, wall paint touch-up, hairline cracks, a technician photographing, a phone report, a customer.
