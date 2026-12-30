import {Easing, interpolate, spring} from 'remotion';

/** House curve for moves (look bible §7). */
export const HOUSE = Easing.bezier(0.33, 0, 0.2, 1);
/** Snap push curve. */
export const SNAP = Easing.bezier(0.7, 0, 0.2, 1);

export const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

/** 0 -> 1 between a and a+dur on the house curve. */
export const prog = (f: number, a: number, dur: number, easing = HOUSE) =>
  interpolate(f, [a, a + dur], [0, 1], {...clamp, easing});

/** Type entrance: spring with no bounce, 0 before `at`. */
export const springIn = (f: number, at: number, fps = 30, damping = 200, mass = 0.6) =>
  f < at ? 0 : spring({frame: f - at, fps, config: {damping, mass}});

/** Object pop: one small overshoot (checks, pins, latch). */
export const pop = (f: number, at: number, fps = 30) =>
  f < at ? 0 : spring({frame: f - at, fps, config: {damping: 12, stiffness: 180}});

export const lerp = (f: number, i: number[], o: number[], easing?: (t: number) => number) =>
  interpolate(f, i, o, {...clamp, easing});

export const dbToGain = (db: number) => Math.pow(10, db / 20);

/** Deterministic pseudo-random in [0,1). */
export const rand = (seed: number) => {
  const x = Math.sin(seed * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
};

/** Smooth value noise in [-1,1] (cheap stand-in for noise2D, used for flutter and drift). */
export const wobble = (t: number, seed = 0) => {
  const i = Math.floor(t);
  const fr = t - i;
  const s = fr * fr * (3 - 2 * fr);
  const a = rand(i + seed * 101) * 2 - 1;
  const b = rand(i + 1 + seed * 101) * 2 - 1;
  return a + (b - a) * s;
};
