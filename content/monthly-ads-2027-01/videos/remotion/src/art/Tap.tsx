import React from 'react';
import {C} from '../lib/brand';
import {lerp} from '../lib/anim';

/** Frames from a drop's release to its landing in the basin. */
export const DROP_FALL = 16;

/** Release frames of each drop (local to the Tap's own timeline). Shared with the audio script. */
export const dropTimes = (period: number, first: number, until: number) => {
  const out: number[] = [];
  for (let s = first; s < until; s += period) out.push(s);
  return out;
};

/**
 * A wall-mounted basin mixer: flat white body, orange lever, spout on the left.
 * `t` is the local frame. Drops release at dropTimes(period, first, until) and ripple in the basin.
 */
export const Tap: React.FC<{
  t: number;
  period?: number;
  first?: number;
  until?: number;
  width?: number;
  onLight?: boolean;
  fixed?: number; // 0..1, shows a spanner turning and the tip drying
}> = ({t, period = 30, first = 6, until = 99999, width = 620, onLight = false, fixed = 0}) => {
  const tipX = 112;
  const tipY = 268;
  const basinY = 470;
  const body = onLight ? C.navy : C.white;
  const shade = onLight ? C.soft : '#D9E2EC';
  const drops = dropTimes(period, first, until);
  const last = drops.filter((s) => s <= t).pop();
  const next = drops.find((s) => s > t);
  // Growing bead at the tip while waiting for the next release.
  const bead = next !== undefined ? lerp(t, [last ?? next - period, next], [0.2, 1]) : 0;
  return (
    <svg width={width} height={(width * 520) / 520} viewBox="0 0 520 520" style={{overflow: 'visible'}}>
      {/* basin rim */}
      <ellipse cx={160} cy={basinY + 6} rx={170} ry={30} fill={onLight ? '#DDE5EE' : C.soft} opacity={0.9} />
      <ellipse cx={160} cy={basinY} rx={150} ry={22} fill={onLight ? C.mist : C.deep} />
      {/* wall flange */}
      <rect x={400} y={150} width={44} height={110} rx={14} fill={shade} />
      {/* body */}
      <rect x={236} y={160} width={180} height={88} rx={30} fill={body} />
      <rect x={236} y={226} width={180} height={22} rx={11} fill={shade} opacity={0.8} />
      {/* lever */}
      <g transform={`rotate(${-18 + 18 * fixed} 330 160)`}>
        <rect x={316} y={84} width={28} height={84} rx={14} fill={C.orange} />
        <circle cx={330} cy={162} r={26} fill={C.orange} />
      </g>
      {/* spout */}
      <path d={`M246 196 H${tipX + 40} Q${tipX} 196 ${tipX} 236 V${tipY - 6}`} fill="none" stroke={body} strokeWidth={40} strokeLinecap="round" />
      <rect x={tipX - 24} y={tipY - 14} width={48} height={16} rx={8} fill={shade} />
      {/* bead forming at the tip */}
      {bead > 0 ? <Drop x={tipX} y={tipY + 6 + 8 * bead} s={0.35 + 0.5 * bead} onLight={onLight} /> : null}
      {/* falling drops and ripples */}
      {drops.map((s) => {
        const d = t - s;
        if (d < 0 || d > DROP_FALL + 22) return null;
        if (d <= DROP_FALL) {
          const y = tipY + 14 + (basinY - tipY - 18) * (d / DROP_FALL) ** 2;
          return <Drop key={s} x={tipX} y={y} s={0.85} onLight={onLight} />;
        }
        const r = d - DROP_FALL;
        return (
          <ellipse
            key={s}
            cx={tipX}
            cy={basinY}
            rx={12 + r * 3.4}
            ry={4 + r * 0.9}
            fill="none"
            stroke={onLight ? C.navy : C.white}
            strokeWidth={4}
            opacity={1 - r / 22}
          />
        );
      })}
      {/* spanner while fixing */}
      {fixed > 0 && fixed < 1 ? (
        <g opacity={Math.min(1, fixed * 4, (1 - fixed) * 4)} transform={`rotate(${-30 + 60 * fixed} 300 330)`}>
          <Spanner x={210} y={300} />
        </g>
      ) : null}
    </svg>
  );
};

const Drop: React.FC<{x: number; y: number; s: number; onLight: boolean}> = ({x, y, s, onLight}) => (
  <path
    transform={`translate(${x} ${y}) scale(${s})`}
    d="M0 -26 C8 -12 16 -2 16 8 A16 16 0 0 1 -16 8 C-16 -2 -8 -12 0 -26 Z"
    fill={onLight ? '#8FB4D9' : C.white}
    stroke={onLight ? C.navy : 'none'}
    strokeWidth={2}
  />
);

export const Spanner: React.FC<{x: number; y: number; color?: string}> = ({x, y, color = C.orange}) => (
  <g transform={`translate(${x} ${y})`}>
    <rect x={0} y={-12} width={190} height={24} rx={12} fill={color} />
    <path d="M190 -34 a34 34 0 1 1 0 68 l0 -20 l-16 -14 l16 -14 z" fill={color} />
    <circle cx={14} cy={0} r={7} fill={C.deep} />
  </g>
);
