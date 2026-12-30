/*
 * Day 09 v3 «تقرير بالصور»: every real picture in the film, its source and its grade.
 *
 * Sources (read-only originals, /mnt/project-files/towering-monthly/tiktok-source/):
 *   home47 = hq/home47-orig.mp4 (1080x1920)   site32 = hq/site32-orig.mp4 (1080x1920)   acshort = ac-short.mp4
 * Footage log ids: videos/v2/footage/log.md.
 * Not used here (days 01/03 full frame): H01 H03 H07 H09 A01 H16 H17 S01 S03, A02 H03 H05 H06 H08 H10 H11 A04
 * (day 03 v3 opens on H11 at home47 20.78 s, so v3's first cut used it twice in the month: replaced by H14,
 * day 09's own allocation in footage/allocation.md; its second use is day 22, tighter).
 * Each shot appears once in the film (the prints are the same take paused, then shown small in the report).
 *
 * Files (public/v2/day-09/ = v2 files reused unchanged; public/v2/day-09/v3/ = new, ffmpeg only, no AI, no sharpening):
 *   A05-courtyard.mp4      (v2) log clip A05, lanczos 484x860 -> 1080x1920
 *   H15-wipe-half.mp4      (v2) home47 28.77-30.30 s, crop 540x960 @ (0,560), half speed (minterpolate mci)
 *   v3/H14-driver.mp4      home47 26.85-28.45 s, crop 470x836 @ (0,112), lanczos to 1080x1920: gloved hand and a
 *                          cordless driver fastening the front cover of the wall unit; the technician's head is
 *                          right of x 470 (only a few hairs at the edge), so no face
 *   v3/stills/print-H14.jpg  frame 42 of H14-driver.mp4 (= the freeze)
 *   stills/part-H12.jpg    (v2) home47 22.9 s, crop 680x430 @ (130,500): filter lifted out of the opened unit
 *   v3/S07-outdoor-slow.mp4  site32 17.10-17.78 s, crop 404x718 @ (66,100): the dusty grille of an outdoor AC unit
 *                          at night, no person and no spray gun in the crop (the crew and the gun are right of x 470;
 *                          the face only enters after 17.9 s); lanczos to 1080x1920, 3x slower (minterpolate mci)
 *   v3/stills/photo-S07.jpg  frame 56 of S07-outdoor-slow.mp4 (= the freeze on «صوّره»)
 *
 * Grade: per-shot white balance (red, blue gain against green) and exposure, measured on mid-tones 2026-12-30;
 * then day 01 v4's house grade.
 */
import type {Slot} from '../day01v4/shots';

const D = 'v2/day-09/';
const V3 = 'v2/day-09/v3/';

export const SHOTS = {
  courtyard: {id: 'd09v3-courtyard', log: 'A05', file: D + 'A05-courtyard.mp4', source: 'acshort', fileStartSrc: 16.87, inSrc: 17.0, what: 'night courtyard: the crew carry the ladder and toolbox out and set the toolbox down (backs, far)', wb: [1.04, 1.0], exp: 0.98},
  wipe: {id: 'd09v3-wipe', log: 'H15', file: D + 'H15-wipe-half.mp4', source: 'home47', fileStartSrc: 28.77, inSrc: 28.77, fileStretch: 2, what: 'final wipe of the indoor unit with a cloth (gloved hand, arm; face cropped out)', wb: [0.96, 1.08], exp: 0.99},
  refit: {id: 'd09v3-refit', log: 'H14', file: V3 + 'H14-driver.mp4', source: 'home47', fileStartSrc: 26.85, inSrc: 26.92, what: 'gloved hand and a cordless driver fastening the front cover of the wall unit (no face)', wb: [0.97, 1.08], exp: 1.03},
  filter: {id: 'd09v3-filter', log: 'H12', file: D + 'stills/part-H12.jpg', source: 'home47', fileStartSrc: 0, inSrc: 0, what: 'AC filter lifted out of the opened indoor unit by gloved hands', wb: [1.0, 1.08], exp: 1.04},
  outdoor: {id: 'd09v3-outdoor', log: 'S07', file: V3 + 'S07-outdoor-slow.mp4', source: 'site32', fileStartSrc: 17.1, inSrc: 17.1, fileStretch: 3, what: 'the dusty grille of an outdoor AC unit at night, nobody in frame', wb: [1.01, 1.06], exp: 1.22},
} satisfies Record<string, Slot>;

export const STILL = {
  wipe: D + 'stills/print-H15.jpg', // = H15-wipe-half.mp4 frame 42
  refit: V3 + 'stills/print-H14.jpg', // = H14-driver.mp4 frame 42
  filter: D + 'stills/part-H12.jpg',
  outdoor: V3 + 'stills/photo-S07.jpg', // = S07-outdoor-slow.mp4 frame 56
};

/** file frame of the half-speed wipe where it freezes into the first print */
export const WIPE_FREEZE = 42;
/** H14-driver.mp4: plays from REFIT_IN, freezes at REFIT_FREEZE (= print-H14.jpg) */
export const REFIT_IN = 2;
export const REFIT_FREEZE = 42;
/** S07-outdoor-slow.mp4 frame where it freezes on «صوّره» (= photo-S07.jpg) */
export const OUTDOOR_FREEZE = 56;
