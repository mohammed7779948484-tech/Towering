import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {rand, wobble} from '../lib/motion';

/*
 * Drawn dust (composited over the real H06 shot and the drawn filter), all deterministic.
 *  - Puff: on the remote beep, a breath of grey dust leaves the unit's lower vent and drifts at the lens.
 *  - Fall: on the tap, clumps drop off the filter with gravity and tumble.
 *  - Motes: slow specks in the light, so a held frame is never still.
 */

type P = {x: number; y: number; r: number; o: number; blur: number};

const Speck: React.FC<{p: P; warm?: boolean}> = ({p, warm}) => (
  <div
    style={{
      position: 'absolute',
      left: p.x - p.r,
      top: p.y - p.r,
      width: p.r * 2,
      height: p.r * 2,
      borderRadius: '50%',
      opacity: p.o,
      filter: p.blur > 0.4 ? `blur(${p.blur.toFixed(1)}px)` : undefined,
      background: warm
        ? 'radial-gradient(circle at 40% 35%, rgba(255,236,206,1) 0%, rgba(214,196,170,0.9) 45%, rgba(170,156,138,0) 100%)'
        : 'radial-gradient(circle at 40% 35%, rgba(196,186,170,1) 0%, rgba(150,141,128,0.85) 50%, rgba(120,112,102,0) 100%)',
    }}
  />
);

/** Puff from a vent line [x0, x1] at height y, starting at frame `at`. */
export const DustPuff: React.FC<{at: number; x0: number; x1: number; y: number; n?: number}> = ({at, x0, x1, y, n = 240}) => {
  const f = useCurrentFrame();
  const t = f - at;
  if (t < 0) return null;
  const out: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) {
    const born = Math.floor(rand(i * 3.1) * 14); // emitted over the first ~0.5 s
    const age = t - born;
    if (age < 0) continue;
    const sx = x0 + rand(i * 7.7) * (x1 - x0);
    const near = rand(i * 1.3); // 0 far (small, sharp) .. 1 near the lens (big, soft)
    const v0 = 9 + 16 * rand(i * 5.9) + near * 10;
    // fast exit from the vent, then it hangs in the air and drifts (air drag)
    const travel = (v0 * (1 - Math.exp(-age / 11))) * 11;
    const fan = (sx - 540) / 540;
    const px = sx + fan * travel * (0.35 + near * 0.6) + wobble(age / 30 + i, i) * 22 * Math.min(1, age / 20);
    const py = y + travel * (0.55 + 0.4 * near) - age * 0.25 + wobble(age / 40 + i * 0.3, i + 9) * 14;
    const grow = 1 + near * 2.6 * Math.min(1, age / 26);
    const r = (1.0 + Math.pow(rand(i * 2.2), 2) * 4.0) * grow;
    const life = 1 - Math.min(1, Math.max(0, (age - 50 - rand(i) * 60) / 30));
    const o = Math.min(1, age / 3) * life * (0.3 + 0.4 * rand(i * 9.1));
    if (o <= 0.01) continue;
    out.push(<Speck key={i} p={{x: px, y: py, r, o, blur: near * 5 + (r > 10 ? 2 : 0)}} warm={rand(i * 4.4) > 0.8} />);
  }
  // the breath itself: a grey haze that leaves the vent and thins out
  const hz = Math.min(1, t / 5) * Math.max(0, 1 - t / 70);
  const spread = 1 + t / 30;
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div style={{position: 'absolute', left: x0 - 40, width: x1 - x0 + 80, top: y - 20 + t * 2.2, height: 160 * spread, borderRadius: '50%', background: 'radial-gradient(50% 50% at 50% 30%, rgba(170,162,150,0.85) 0%, rgba(170,162,150,0) 100%)', opacity: hz * 0.55, filter: 'blur(26px)'}} />
      {out}
    </AbsoluteFill>
  );
};

/** Clumps knocked off the filter by a tap at `at`. */
export const DustFall: React.FC<{at: number; n?: number; seed?: number}> = ({at, n = 46, seed = 0}) => {
  const f = useCurrentFrame();
  const t = f - at;
  if (t < 0) return null;
  const out: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) {
    const k = i + seed * 100;
    const born = Math.floor(rand(k * 1.9) * 5);
    const age = t - born;
    if (age < 0) continue;
    const x = 120 + rand(k * 3.3) * 840 + wobble(age / 20 + k, k) * 18;
    const y0 = 520 + rand(k * 6.1) * 900;
    const g = 0.55 + rand(k) * 0.6;
    const y = y0 + 0.5 * g * age * age * 0.35 + age * 2;
    const r = 3 + rand(k * 8.8) * 9;
    const o = Math.max(0, 1 - age / (26 + rand(k * 2.7) * 20)) * 0.9;
    if (o <= 0.01 || y > 2000) continue;
    // clumps are irregular: two overlapping specks
    out.push(<Speck key={`a${i}`} p={{x, y, r, o, blur: 0.6}} />);
    out.push(<Speck key={`b${i}`} p={{x: x + r * 0.7, y: y - r * 0.4, r: r * 0.7, o: o * 0.8, blur: 0.8}} />);
  }
  // a soft cloud that hangs where the clumps left
  const cloud = Math.max(0, Math.min(1, t / 4)) * Math.max(0, 1 - t / 40) * 0.35;
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <AbsoluteFill style={{background: 'radial-gradient(60% 30% at 50% 60%, rgba(190,182,170,1) 0%, rgba(190,182,170,0) 70%)', opacity: cloud, filter: 'blur(30px)'}} />
      {out}
    </AbsoluteFill>
  );
};

/** Floating motes in a light beam. */
export const Motes: React.FC<{n?: number; seed?: number; opacity?: number}> = ({n = 36, seed = 1, opacity = 1}) => {
  const f = useCurrentFrame();
  const out: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) {
    const k = i + seed * 50;
    const near = rand(k * 3.7);
    const x = rand(k * 1.1) * 1080 + wobble(f / 90 + k, k) * 60 + f * (0.3 + near * 0.6);
    const y = rand(k * 2.3) * 1920 + wobble(f / 110 + k * 0.7, k + 3) * 80 - f * 0.4;
    const r = 1.5 + near * 7;
    const tw = 0.5 + 0.5 * Math.sin(f / (14 + rand(k) * 20) + k);
    out.push(<Speck key={i} p={{x: ((x % 1100) + 1100) % 1100 - 10, y: ((y % 1940) + 1940) % 1940 - 10, r, o: (0.25 + 0.5 * tw) * opacity, blur: near * 4}} warm />);
  }
  return <AbsoluteFill style={{pointerEvents: 'none'}}>{out}</AbsoluteFill>;
};
