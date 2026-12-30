/*
 * Day 01 v4 shot slots: the one place that maps each slot of the edit to a real clip, its in point and
 * its grade. To swap in a better original later: point `file` at the new clip, set `fileStartSrc` to the
 * source second where that file begins (0 for a full original), and leave `inSrc` as it is.
 *
 * Sources (read-only originals, /mnt/project-files/towering-monthly/tiktok-source/):
 *   home47  = hq/home47-orig.mp4 (1080x1920 HEVC, 47.4 s)  - one visit, night, wall-split AC
 *   site32  = hq/site32-orig.mp4 (1080x1920 H.264, 32 s)   - crew montage (one villa)
 *   acshort = ac-short.mp4      (576x1024; logged clip A01 is 484x860, logo cropped) - same villa's sink
 * Footage log ids (videos/v2/footage/log.md) are given per slot.
 *
 * Never used: home47 30.3-38.2 s (sockets), site32 11.0-12.1 s and 19.6-21.4 s (switch plates),
 * site32 21.4-22.8 s (concealed AC), H13 (wiring).
 *
 * One grade for every real shot (GRADE below): each slot first gets a white-balance gain (`wb`, red and
 * blue against green) and an exposure trim (`exp`), measured from the clip's mid-tones (2026-12-30) to
 * bring all shots to one warm-neutral point (R/G about 1.09, B/G about 0.92, luma about 115; the gains
 * are capped at +-8 % so the blue overalls stay blue). Then the shared house grade. No sharpening.
 */

export type Grade = {
  /** slow push over the slot: scale at slot start -> end */
  push?: [number, number];
  /** transform-origin for the push, in % of frame */
  origin?: string;
  dx?: number;
  dy?: number;
};

export type Slot = {
  id: string;
  log: string;
  file: string; // under public/
  source: 'home47' | 'site32' | 'acshort';
  /** source second where `file` starts */
  fileStartSrc: number;
  /** source second shown on the slot's first frame */
  inSrc: number;
  /** playback rate of the file (the retimed door file already runs at half speed) */
  playbackRate?: number;
  /** seconds of source per second of file (2 for the half-speed door) */
  fileStretch?: number;
  what: string;
  /** white balance: red and blue gain against green */
  wb: [number, number];
  /** exposure trim (CSS brightness) */
  exp: number;
  grade?: Grade;
};

const F = 'v2/day-01/footage/';
const L = 'v2/footage/';

export const SLOTS = {
  doorOpen: {
    id: 'doorOpen',
    log: 'H01',
    file: 'v2/day-01/v4/door-open-halfspeed.mp4',
    source: 'home47',
    fileStartSrc: 0,
    inSrc: 0,
    fileStretch: 2,
    what: 'night front door, two technicians at the threshold with toolbox and bucket (src 0-1.42 s, retimed to half speed with motion-compensated interpolation)',
    wb: [1.058, 0.92],
    exp: 0.98,
    grade: {push: [1.06, 1.0], origin: '42% 48%'},
  },
  door: {
    id: 'door',
    log: 'H01',
    file: F + 'home47-door.mp4',
    source: 'home47',
    fileStartSrc: 0,
    inSrc: 0.85,
    what: 'the same door, now at real speed: the lead technician steps in',
    wb: [1.058, 0.92],
    exp: 0.98,
    grade: {push: [1.0, 1.03], origin: '45% 55%'},
  },
  sofa: {
    id: 'sofa',
    log: 'H03',
    file: L + 'H03.mp4',
    source: 'home47',
    fileStartSrc: 3.6,
    inSrc: 3.6,
    what: 'three technicians pull the sofa out from the wall under the split AC',
    wb: [0.983, 1.04],
    exp: 0.99,
    grade: {push: [1.0, 1.035], origin: '50% 40%'},
  },
  toolbox: {
    id: 'toolbox',
    log: 'S01',
    file: F + 'site32-toolbox.mp4',
    source: 'site32',
    fileStartSrc: 4.25,
    inSrc: 4.62, // lid lets go at src ~4.65 = 1 frame after the cut
    what: 'cantilever toolbox opened on the floor; framed low (1.8x) on the box and hands so the standing crew faces are out of frame',
    wb: [0.971, 1.03],
    exp: 0.93,
    grade: {push: [1.78, 1.82], origin: '72% 100%'},
  },
  acCover: {
    id: 'acCover',
    log: 'H07',
    file: F + 'home47-acwash.mp4',
    source: 'home47',
    fileStartSrc: 11.9,
    inSrc: 12.3,
    what: 'blue wash bag going on over the opened wall-split AC',
    wb: [0.994, 1.06],
    exp: 1.02,
    grade: {push: [1.0, 1.04], origin: '40% 25%'},
  },
  acSpray: {
    id: 'acSpray',
    log: 'H09',
    file: F + 'home47-acwash.mp4',
    source: 'home47',
    fileStartSrc: 11.9,
    inSrc: 16.55,
    what: 'AC wash: spray gun on the coil inside the bag',
    wb: [1.01, 0.964],
    exp: 1.05,
    grade: {push: [1.02, 1.07], origin: '55% 22%'},
  },
  trap: {
    id: 'trap',
    log: 'A01',
    file: L + 'A01.mp4',
    source: 'acshort',
    fileStartSrc: 0,
    inSrc: 0.4,
    what: 'under-sink trap loosened over a blue bucket (low-res: shown as an inset at 1.3x, cropped below the face)',
    wb: [1.061, 0.93],
    exp: 1.06,
  },
  heater: {
    id: 'heater',
    log: 'H16',
    file: F + 'home47-heater.mp4',
    source: 'home47',
    fileStartSrc: 38.2,
    inSrc: 38.3,
    what: 'technician looking up at the water heater (no wiring or socket in frame)',
    wb: [1.066, 0.92],
    exp: 1.06,
    grade: {push: [1.0, 1.04], origin: '35% 20%'},
  },
  chatBg: {
    id: 'chatBg',
    log: 'H11-H12 area',
    file: F + 'home47-refit.mp4',
    source: 'home47',
    fileStartSrc: 22.6,
    inSrc: 22.65,
    playbackRate: 0.5,
    what: 'AC refit, heavily blurred behind the phone screen',
    wb: [0.98, 1.06],
    exp: 1.0,
  },
  leave: {
    id: 'leave',
    log: 'H17',
    file: L + 'H17.mp4',
    source: 'home47',
    fileStartSrc: 45.4,
    inSrc: 45.9,
    what: 'from the doorway at night, the crew walk away down the steps to the cars',
    wb: [0.971, 0.947],
    exp: 1.0,
    grade: {push: [1.0, 1.03], origin: '50% 45%'},
  },
} satisfies Record<string, Slot>;

/** House grade on top of each slot's balance: warm, gentle contrast, no sharpening. */
export const HOUSE_GRADE = 'contrast(1.05) saturate(1.04) sepia(0.06)';
