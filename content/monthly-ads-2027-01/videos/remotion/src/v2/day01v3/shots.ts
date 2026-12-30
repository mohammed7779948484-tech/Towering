/*
 * Day 01 v3 shot slots: the one place that maps each slot of the edit to a real clip and its in point.
 * To swap in a better original later: point `file` at the new clip, set `fileStartSrc` to the source
 * second where that file begins (0 for a full original), and leave `inSrc` (the source second the slot
 * opens on) as it is. Slot timing (`from`, `to`) is in frames and comes from the VO anchors in Day01v3.
 *
 * Sources (read-only originals, /mnt/project-files/towering-monthly/tiktok-source/):
 *   home47  = hq/home47-orig.mp4 (1080x1920 HEVC, 47.4 s)  - one visit, night, wall-split AC
 *   site32  = hq/site32-orig.mp4 (1080x1920 H.264, 32 s)   - crew montage
 *   acshort = ac-short.mp4      (576x1024 H.264, 23 s)    - under-sink trap; used only as a framed insert
 * The files in public/v2/day-01/footage/ are H.264 yuv420p, audio stripped, cut from those originals
 * with a few frames of handle (see README in the day01v3 folder for the ffmpeg line).
 *
 * Never used: home47 30.3-38.2 s (wall sockets = electrical, not offered), site32 11.0-12.1 s and
 * 19.6-21.4 s (sockets/switch plates), site32 21.4-22.8 s (concealed/ceiling AC, not offered).
 */

export type Grade = {
  /** CSS filter chain applied on top of the house grade */
  extra?: string;
  /** slow push over the slot: scale at slot start -> end */
  push?: [number, number];
  /** transform-origin for the push, in % of frame */
  origin?: string;
  /** shift the frame (px) before scaling, to keep a subject clear of type */
  dx?: number;
  dy?: number;
};

export type Slot = {
  id: string;
  file: string; // under public/
  source: 'home47' | 'site32' | 'acshort';
  /** source second where `file` starts */
  fileStartSrc: number;
  /** source second shown on the slot's first frame */
  inSrc: number;
  playbackRate?: number;
  what: string;
  grade?: Grade;
};

const F = 'v2/day-01/footage/';

export const SLOTS = {
  door: {
    id: 'door',
    file: F + 'home47-door.mp4',
    source: 'home47',
    fileStartSrc: 0,
    inSrc: 0.5,
    what: 'crew in blue overalls arriving through the front door at night (toolbox, bucket)',
    grade: {push: [1.0, 1.035], origin: '45% 55%'},
  },
  toolbox: {
    id: 'toolbox',
    file: F + 'site32-toolbox.mp4',
    source: 'site32',
    fileStartSrc: 4.25,
    inSrc: 4.58, // the lid latch lets go at src ~4.65 = «تخلّص»
    what: 'toolbox opened on the floor, crew around it',
    grade: {push: [1.0, 1.03], origin: '50% 80%'},
  },
  toolboxTail: {
    id: 'toolboxTail',
    file: F + 'site32-toolbox.mp4',
    source: 'site32',
    fileStartSrc: 4.25,
    inSrc: 6.38, // continues the toolbox shot under the insert card
    what: 'toolbox shot continues (behind the under-sink photo card)',
    grade: {push: [1.03, 1.06], origin: '50% 80%'},
  },
  trapCard: {
    id: 'trapCard',
    file: F + 'acshort-trap.mp4',
    source: 'acshort',
    fileStartSrc: 0,
    inSrc: 0.3,
    what: 'under-sink trap work with a bucket (low-res source, shown as a framed card at ~1.05x, logo cropped off)',
  },
  acCover: {
    id: 'acCover',
    file: F + 'home47-acwash.mp4',
    source: 'home47',
    fileStartSrc: 11.9,
    inSrc: 12.3,
    what: 'blue wash bag going on over the opened wall-split AC',
    grade: {push: [1.0, 1.04], origin: '40% 25%'},
  },
  acSpray: {
    id: 'acSpray',
    file: F + 'home47-acwash.mp4',
    source: 'home47',
    fileStartSrc: 11.9,
    inSrc: 16.55,
    what: 'AC wash: spray gun on the coil inside the bag (hero)',
    grade: {push: [1.02, 1.07], origin: '55% 22%'},
  },
  sink: {
    id: 'sink',
    file: F + 'site32-sink.mp4',
    source: 'site32',
    fileStartSrc: 12.1,
    inSrc: 12.12,
    what: 'technician under a kitchen sink, bucket under the trap',
    grade: {push: [1.0, 1.035], origin: '45% 60%'},
  },
  heater: {
    id: 'heater',
    file: F + 'home47-heater.mp4',
    source: 'home47',
    fileStartSrc: 38.2,
    inSrc: 38.3,
    what: 'technician looking up at the water heater (no wiring or socket in frame)',
    grade: {push: [1.0, 1.04], origin: '35% 20%'},
  },
  chatBg: {
    id: 'chatBg',
    file: F + 'home47-refit.mp4',
    source: 'home47',
    fileStartSrc: 22.6,
    inSrc: 22.65,
    playbackRate: 0.62,
    what: 'filter going back in, heavily blurred behind the chat screen',
  },
  refit: {
    id: 'refit',
    file: F + 'home47-refit.mp4',
    source: 'home47',
    fileStartSrc: 22.6,
    inSrc: 24.22,
    what: 'close: refitting the AC front panel',
    grade: {push: [1.0, 1.035], origin: '60% 30%'},
  },
  wipe: {
    id: 'wipe',
    file: F + 'home47-refit.mp4',
    source: 'home47',
    fileStartSrc: 22.6,
    inSrc: 28.8,
    what: 'finishing: wiping the closed AC with a cloth',
    grade: {push: [1.0, 1.03], origin: '45% 35%'},
  },
  leave: {
    id: 'leave',
    file: F + 'home47-leave.mp4',
    source: 'home47',
    fileStartSrc: 45.4,
    inSrc: 45.4,
    what: 'crew walking out through the front door into the night',
    grade: {push: [1.0, 1.04], origin: '50% 45%'},
  },
} satisfies Record<string, Slot>;

/** House grade for every real clip: warm, a touch of contrast, no sharpening. */
export const HOUSE_GRADE = 'contrast(1.07) saturate(1.05) sepia(0.07) brightness(1.01)';
