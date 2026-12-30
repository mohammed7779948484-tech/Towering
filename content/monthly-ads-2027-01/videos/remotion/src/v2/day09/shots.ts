/*
 * Day 09 v2 «تقرير بالصور»: every real picture in the film, its source and its grade.
 *
 * Sources (read-only originals, /mnt/project-files/towering-monthly/tiktok-source/):
 *   home47  = hq/home47-orig.mp4 (1080x1920 HEVC)   - one visit, wall-split AC in a majlis
 *   acshort = ac-short.mp4 (logged clips are 484x860, logo cropped)
 * Footage log ids: videos/v2/footage/log.md. None of day 01's shots (H01 H03 H07 H09 A01 H16 H17 S01 S03).
 *
 * Files in public/v2/day-09/ (built with ffmpeg, no AI, no sharpening):
 *   H15-wipe-half.mp4  home47 28.77-30.30 s, crop 540x960 @ (0,560) so the technician's face is out of frame,
 *                      lanczos to 1080x1920, half speed by motion-compensated interpolation (minterpolate mci)
 *   H14-screws.mp4     home47 26.57-28.47 s, crop 600x1067 @ (160,570): hands, drill and arm, face above the crop
 *   A05-courtyard.mp4  log clip A05 (ac-short 16.87-19.70 s), lanczos 484x860 -> 1080x1920
 *   stills/print-H15.jpg  frame 42 of H15-wipe-half.mp4 (= the freeze frame)
 *   stills/print-H14.jpg  frame 30 of H14-screws.mp4 (= the freeze frame)
 *   stills/note-A04.jpg   log clip A04 at 1.0 s, crop 190x320 @ (110,240): heater and the technician's back;
 *                         the wall socket and cable below and the extractor fan to the right are cropped out
 *   stills/part-H12.jpg   home47 22.9 s, crop 680x430 @ (130,500): filter lifted out of the opened unit, gloved
 *                         hands; no wiring in frame, the face (x > 840) cropped out
 *   stills/camera-H04.jpg home47 6.3 s, crop 434x414 @ (0,180): majlis wall-split AC and the wall below it;
 *                         the crew (y > 700) and the wall socket (y 845-905) are below the crop, and a thin
 *                         white line (possibly a cable) just right of the unit (x 437-463) is outside it
 *
 * Grade: per-shot white balance (red and blue gain against green, capped at +-8 %) and exposure, measured on
 * mid-tones 2026-12-30 toward R/G 1.09, B/G 0.92, luma ~115; then day 01 v4's house grade (HOUSE_GRADE).
 */
import type {Slot} from '../day01v4/shots';

const D = 'v2/day-09/';

export const SHOTS = {
  courtyard: {
    id: 'd09-courtyard',
    log: 'A05',
    file: D + 'A05-courtyard.mp4',
    source: 'acshort',
    fileStartSrc: 16.87,
    inSrc: 17.0,
    what: 'night courtyard: crew carry the ladder and toolbox out, one sweeps the floor (backs, far)',
    wb: [1.04, 1.0],
    exp: 0.98,
  },
  wipe: {
    id: 'd09-wipe',
    log: 'H15',
    file: D + 'H15-wipe-half.mp4',
    source: 'home47',
    fileStartSrc: 28.77,
    inSrc: 28.77,
    fileStretch: 2,
    what: 'final wipe of the indoor unit with a cloth (gloved hand, arm, unit; face cropped out)',
    wb: [0.96, 1.08],
    exp: 0.99,
  },
  screws: {
    id: 'd09-screws',
    log: 'H14',
    file: D + 'H14-screws.mp4',
    source: 'home47',
    fileStartSrc: 26.57,
    inSrc: 26.9,
    what: 'cordless driver on the unit panel screws (hands and arm only)',
    wb: [0.97, 1.08],
    exp: 1.05,
  },
  note: {
    id: 'd09-note',
    log: 'A04',
    file: D + 'stills/note-A04.jpg',
    source: 'acshort',
    fileStartSrc: 0,
    inSrc: 0,
    what: 'technician (from behind) at a wall water heater: a check, nothing more',
    wb: [1.07, 0.92],
    exp: 0.95,
  },
  part: {
    id: 'd09-part',
    log: 'H12',
    file: D + 'stills/part-H12.jpg',
    source: 'home47',
    fileStartSrc: 0,
    inSrc: 0,
    what: 'AC filter lifted out of the opened indoor unit by gloved hands',
    wb: [1.0, 1.08],
    exp: 1.04,
  },
  camera: {
    id: 'd09-camera',
    log: 'H04',
    file: D + 'stills/camera-H04.jpg',
    source: 'home47',
    fileStartSrc: 0,
    inSrc: 0,
    what: 'a majlis wall-split AC under a lit cornice, no person',
    wb: [1.0, 1.08],
    exp: 0.95,
  },
  room: {
    id: 'd09-room',
    log: 'H04',
    file: 'v2/footage/H04.mp4',
    source: 'home47',
    fileStartSrc: 5.5,
    inSrc: 5.5,
    what: 'the same majlis, heavily blurred behind the phone in the CTA (the room the viewfinder frames)',
    wb: [1.0, 1.06],
    exp: 0.9,
  },
} satisfies Record<string, Slot>;

/** frame of the half-speed wipe file where it freezes into the first print */
export const WIPE_FREEZE = 42;
/** H14 file frames: play from SCREWS_IN, freeze at SCREWS_FREEZE (= print-H14.jpg) */
export const SCREWS_IN = 10;
export const SCREWS_FREEZE = 30;
