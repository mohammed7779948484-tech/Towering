import {Easing, interpolate} from 'remotion';

export const ease = Easing.bezier(0.16, 1, 0.3, 1);
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

/** 0 -> 1 between start and start+dur, eased. */
export const rise = (frame: number, start: number, dur = 12) =>
  interpolate(frame, [start, start + dur], [0, 1], {...clamp, easing: ease});

/** 1 -> 0 between start and start+dur. */
export const fall = (frame: number, start: number, dur = 10) =>
  interpolate(frame, [start, start + dur], [1, 0], {...clamp, easing: Easing.in(Easing.cubic)});

export const lerp = (frame: number, input: number[], output: number[]) =>
  interpolate(frame, input, output, clamp);
