/*
 * Day 03 v2 shot slots. Same Slot shape and grade pipeline as day 01 v4 (imported, not copied).
 * White balance measured on 2026-12-30 from each clip's mid-tones (luma 50-200) toward the house point
 * (R/G about 1.09, B/G about 0.92), gains capped at +-8 %, then the shared house grade.
 *
 * Sources (read-only originals in /mnt/project-files/towering-monthly/tiktok-source/; log ids from
 * videos/v2/footage/log.md):
 *   H06 home47-orig 9.50-11.83 s  on the ladder, hands inside the opened wall split (masked profile, from behind)
 *   A02 ac-short    4.53-9.43 s   wall split washed inside the blue cover bag (576-px source: inset at 1.32x only)
 *   A04 ac-short    14.77-16.80 s technician at a wall water heater, from behind (low-res: inset at 1.3x)
 *   H05 home47-orig 7.20-9.43 s   one still at src 9.37 s (clip 2.17 s): the opened unit alone, for the viewfinder
 *
 * Never in frame: the wall socket under H06 (clip y ~1280, pushed out by the 1.53x top-anchored scale),
 * the switch plates and cable under A02 (crop stops at y 620), the cable on A04's left wall (crop from x 190),
 * the socket in H05 (crop stops at y 1250). Faces: A02's ladder technician is cropped out (crop starts at x 222).
 */
import type {Slot} from '../day01v4/shots';

const L = 'v2/footage/';

export const SLOTS = {
  hook: {
    id: 'd3hook',
    log: 'H06',
    file: 'v2/day-03/H06-halfspeed.mp4',
    source: 'home47',
    fileStartSrc: 9.5,
    inSrc: 9.5,
    fileStretch: 2,
    what: 'technician on the ladder, hands inside the opened wall split; half speed (motion-compensated interpolation), top-anchored 1.53x so the socket below is out of frame',
    wb: [0.971, 1.08],
    exp: 0.95,
    grade: {push: [1.53, 1.64], origin: '50% 0%'},
  },
  wash: {
    id: 'd3wash',
    log: 'A02',
    file: L + 'A02.mp4',
    source: 'acshort',
    fileStartSrc: 4.53,
    inSrc: 4.53,
    what: 'spray gun on the coil inside the blue cover bag; crop x 222-484, y 170-620 of the 484x860 clip',
    wb: [1.073, 0.92],
    exp: 1.0,
  },
  heater: {
    id: 'd3heater',
    log: 'A04',
    file: L + 'A04.mp4',
    source: 'acshort',
    fileStartSrc: 14.77,
    inSrc: 14.9,
    what: 'technician at the wall water heater, from behind; crop x 190-484, y 220-600',
    wb: [1.07, 0.92],
    exp: 0.9,
  },
} satisfies Record<string, Slot>;

/** The A02 and A04 crops, in clip pixels (484x860), and the display scale. */
export const CROP = {
  wash: {x: 222, y: 170, w: 262, h: 450, k: 1.32},
  heater: {x: 190, y: 220, w: 294, h: 380, k: 1.3},
};
