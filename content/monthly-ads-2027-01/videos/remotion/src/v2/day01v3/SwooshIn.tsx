import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {evolvePath} from '@remotion/paths';
import {C} from '../../lib/brand';
import {lerp} from '../lib/motion';

/**
 * Logo sting lead-in over the shared EndCard (frame 0 = card's first frame): an orange swoosh stroke
 * sweeps right→left across the whole card on the door's latch, then winds down into the logo position
 * (centre 540, 470) while the card's own swoosh reveal takes over. Fills the card's first frames,
 * which on the shared card are near-empty navy.
 */
export const SwooshIn: React.FC = () => {
  const f = useCurrentFrame();
  if (f > 22) return null;
  const d = 'M1180 620 C 900 300, 420 260, 250 470 C 130 620, 330 760, 540 690 C 700 640, 720 520, 640 470';
  const draw = lerp(f, [0, 9], [0.35, 1], (t) => 1 - Math.pow(1 - t, 3));
  const ev = evolvePath(draw, d);
  const shrink = lerp(f, [7, 18], [0, 1], (t) => t * t * (3 - 2 * t));
  const s = 1 - 0.78 * shrink;
  const o = lerp(f, [14, 21], [1, 0]);
  const glow = lerp(f, [0, 6, 18], [0, 0.55, 0]);
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <AbsoluteFill style={{background: `radial-gradient(40% 22% at 50% 25%, rgba(219,82,36,${0.35 * glow}), rgba(219,82,36,0) 70%)`}} />
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0}}>
        <g transform={`translate(540 470) scale(${s}) translate(-540 -470)`} opacity={o}>
          <path d={d} fill="none" stroke={C.orange} strokeWidth={34 + 10 * shrink} strokeLinecap="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
        </g>
      </svg>
    </AbsoluteFill>
  );
};
