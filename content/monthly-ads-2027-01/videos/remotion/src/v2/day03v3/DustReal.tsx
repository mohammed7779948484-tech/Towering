import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {rand} from '../lib/motion';

/*
 * The one drawn element on real footage: a soft fall of dust from the filter bays of the real unit
 * (H05 close crop) on the tap. Particle-like, warm-lit like the cove light above, out of focus in depth,
 * falling under gravity with a little air drift; a faint haze where it leaves the bay. Deterministic.
 * Local frame 0 = the tap. Labelled «المشاهد توضيحية» in the film.
 */
const N = 72;
const EDGE = {x0: 190, x1: 950, y: 1112}; // bottom lip of the filter bays in the close crop (screen px)

type P = {x: number; y: number; vx: number; vy: number; r: number; blur: number; a: number; birth: number; life: number; ph: number};
const PARTS: P[] = Array.from({length: N}, (_, i) => {
  const big = i % 11 === 0;
  return {
    x: EDGE.x0 + rand(i * 3.1 + 1) * (EDGE.x1 - EDGE.x0),
    y: EDGE.y + (rand(i * 7.7 + 2) - 0.3) * 50,
    vx: (rand(i * 1.3 + 3) - 0.5) * 0.9,
    vy: 0.35 + rand(i * 5.9 + 4) * 1.5,
    r: big ? 11 + rand(i + 5) * 8 : 2.2 + rand(i * 2.3 + 6) * 3.4,
    blur: big ? 7 + rand(i + 7) * 4 : 0.9 + rand(i * 4.1 + 8) * 1.8,
    a: big ? 0.07 + rand(i + 9) * 0.06 : 0.28 + rand(i * 6.7 + 10) * 0.3,
    birth: Math.floor(rand(i * 9.3 + 11) * rand(i * 2.9 + 12) * 26), // most leave at once, a few trail
    life: 34 + rand(i * 8.1 + 13) * 30,
    ph: rand(i * 3.7 + 14) * 6.28,
  };
});

export const DustFallReal: React.FC = () => {
  const f = useCurrentFrame();
  const haze = f < 0 ? 0 : Math.min(1, f / 4) * Math.exp(-f / 22);
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      {/* the haze where the dust leaves the bay */}
      <div
        style={{
          position: 'absolute',
          left: 160,
          right: 120,
          top: EDGE.y - 40 + f * 1.2,
          height: 220 + f * 3,
          borderRadius: '50%',
          background: 'radial-gradient(closest-side, rgba(200,186,164,0.5), rgba(200,186,164,0))',
          opacity: haze * 0.55,
          filter: 'blur(22px)',
        }}
      />
      {PARTS.map((p, i) => {
        const t = f - p.birth;
        if (t < 0 || t > p.life) return null;
        const g = 0.035;
        const y = p.y + p.vy * t + 0.5 * g * t * t * (p.r > 8 ? 0.5 : 1);
        const x = p.x + p.vx * t + Math.sin(t / 9 + p.ph) * 6;
        const fade = Math.min(1, t / 3) * (1 - Math.pow(t / p.life, 2));
        // lit from above: brighter near the bay, darker as it falls away from the light
        const lit = 1 - Math.min(0.6, (y - EDGE.y) / 900);
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: x - p.r,
              top: y - p.r,
              width: p.r * 2,
              height: p.r * 2,
              borderRadius: '50%',
              background: `radial-gradient(circle, rgba(206,192,170,${(p.a * lit).toFixed(3)}) 0%, rgba(206,192,170,${(p.a * lit * 0.55).toFixed(3)}) 50%, rgba(206,192,170,0) 100%)`,
              opacity: fade,
              filter: p.blur > 0.4 ? `blur(${p.blur.toFixed(1)}px)` : undefined,
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};
