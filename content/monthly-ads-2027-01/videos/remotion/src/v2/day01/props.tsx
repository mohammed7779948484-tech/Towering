import React from 'react';
import {evolvePath} from '@remotion/paths';
import {C, FONT} from '../../lib/brand';
import {lerp, pop, rand, wobble} from '../lib/motion';

/* All props draw in WORLD units (the villa section), so the one camera frames them. */

export type NoteSpec = {
  id: string;
  x: number; // centre of the note
  y: number;
  rot: number; // resting rotation, degrees
  size?: number;
  /** frame the hand pinches it; undefined = stays on */
  peel?: number;
  /** direction it leaves in after the peel (world units over ~14 frames) */
  away?: {dx: number; dy: number};
  /** a single flap (on «بعدين») */
  flap?: number;
  /** «قائمة بعدين»: the note swells once, as one item of the list */
  list?: number;
};

/**
 * Orange sticky note «بعدين». Adhesive band on top, curled bottom-left corner with its own shadow,
 * flutter while the camera moves. Peel: it hinges up off its top edge, follows the hand, crumples
 * into a ball and drops out under gravity.
 */
export const StickyNote: React.FC<{n: NoteSpec; f: number; flutter: number}> = ({n, f, flutter}) => {
  const size = n.size ?? 56;
  const h = size / 2;
  const fl = flutter * 2.2 * wobble(f / 9, n.id.length + n.x);
  const flap = n.flap === undefined ? 0 : (f >= n.flap ? Math.sin(Math.min(1, (f - n.flap) / 14) * Math.PI) * Math.exp(-(f - n.flap) / 18) : 0);
  let tx = 0;
  let ty = 0;
  let lift = 0; // 0 flat, 1 hinged up
  let crumple = 0;
  let spin = 0;
  let alpha = 1;
  if (n.peel !== undefined && f >= n.peel - 2) {
    const t = f - n.peel;
    lift = lerp(t, [-2, 3], [0, 1]);
    const a = n.away ?? {dx: 60, dy: 40};
    const move = lerp(t, [0, 8], [0, 1], (x) => 1 - (1 - x) * (1 - x));
    tx = a.dx * move;
    ty = a.dy * move;
    crumple = lerp(t, [4, 11], [0, 1]);
    if (t > 11) {
      const g = t - 11;
      ty += 0.9 * g * g;
      tx += a.dx * 0.06 * g;
      spin = g * 24;
    }
    spin += lerp(t, [0, 11], [0, 160]);
    alpha = lerp(t, [26, 32], [1, 0]);
    if (t > 32) return null;
  }
  const rot = n.rot + fl - flap * 9 + spin;
  const lp = n.list === undefined || f < n.list ? 0 : Math.sin(Math.min(1, (f - n.list) / 12) * Math.PI);
  const sc = 1 + 0.45 * lp;
  // crumpled ball: an irregular polygon the square collapses into
  const ballR = size * 0.24;
  const pts = Array.from({length: 11}, (_, i) => {
    const an = (i / 11) * Math.PI * 2;
    const r = ballR * (0.78 + 0.36 * rand(i + n.x));
    return [Math.cos(an) * r, Math.sin(an) * r];
  });
  const sq = [
    [-h, -h],
    [h, -h],
    [h, h],
    [-h, h],
  ];
  const poly = pts
    .map(([px, py], i) => {
      const s = sq[Math.floor((i / pts.length) * 4)];
      const x = s[0] + (px - s[0]) * crumple;
      const y = s[1] + (py - s[1]) * crumple;
      return `${x.toFixed(2)},${y.toFixed(2)}`;
    })
    .join(' ');
  const skewLift = lift * (1 - crumple);
  return (
    <g transform={`translate(${n.x + tx} ${n.y + ty}) rotate(${rot}) scale(${sc})`} opacity={alpha}>
      {/* contact shadow on the surface it sticks to */}
      {crumple < 0.5 ? <rect x={-h + 2} y={-h + 3} width={size} height={size} fill="#3B2A1A" opacity={0.18 * (1 - lift)} rx={1} /> : null}
      <g transform={`translate(0 ${-h}) scale(1 ${1 - 0.35 * skewLift}) skewX(${-10 * skewLift}) translate(0 ${h})`}>
        {crumple > 0.02 ? (
          <polygon points={poly} fill="url(#noteFace)" stroke="#B8401A" strokeWidth={0.6} />
        ) : (
          <>
            <path d={`M${-h} ${-h} H${h} V${h - size * 0.16} Q${h - size * 0.05} ${h - size * 0.02} ${h - size * 0.2} ${h} H${-h} Z`} fill="url(#noteFace)" />
            <rect x={-h} y={-h} width={size} height={size * 0.2} fill="#F07A4E" opacity={0.9} />
            {/* curled corner */}
            <path d={`M${h} ${h - size * 0.16} Q${h - size * 0.05} ${h - size * 0.02} ${h - size * 0.2} ${h} Q${h - size * 0.1} ${h - size * 0.12} ${h} ${h - size * 0.16} Z`} fill="#F6A07E" />
            <text
              x={0}
              y={size * 0.16}
              textAnchor="middle"
              fontFamily={FONT}
              fontWeight={700}
              fontSize={size * 0.3}
              fill="#FFFFFF"
              direction="rtl"
              transform="rotate(-3)"
            >
              بعدين
            </text>
          </>
        )}
      </g>
    </g>
  );
};

/** Orange check that pops where a note was; tick drawn with evolvePath. */
export const WorldCheck: React.FC<{x: number; y: number; at: number; f: number; r?: number; pulse?: number}> = ({x, y, at, f, r = 22, pulse}) => {
  if (f < at) return null;
  const p = pop(f, at);
  const tick = `M${-r * 0.45} ${r * 0.02} L${-r * 0.1} ${r * 0.36} L${r * 0.48} ${-r * 0.32}`;
  const ev = evolvePath(lerp(f, [at + 2, at + 9], [0, 1]), tick);
  const pu = pulse === undefined ? 0 : Math.sin(lerp(f, [pulse, pulse + 12], [0, Math.PI]));
  const ring = lerp(f, [at, at + 16], [0, 1]);
  return (
    <g transform={`translate(${x} ${y}) scale(${Math.max(0, p) * (1 + 0.1 * pu)})`}>
      <circle r={r * (1 + ring * 0.9)} fill="none" stroke={C.orange} strokeWidth={r * 0.12} opacity={0.6 * (1 - ring)} />
      <circle r={r + 2.5} fill="#FFFFFF" opacity={0.9} />
      <circle r={r} fill={C.orange} />
      <path d={tick} fill="none" stroke="#FFFFFF" strokeWidth={r * 0.2} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
    </g>
  );
};

export type HandKey = {f: number; x: number; y: number; a: number; pinch?: number};

const handAt = (keys: HandKey[], f: number) => {
  if (f <= keys[0].f) return keys[0];
  if (f >= keys[keys.length - 1].f) return keys[keys.length - 1];
  let i = 0;
  while (keys[i + 1].f <= f) i++;
  const a = keys[i];
  const b = keys[i + 1];
  const t0 = (f - a.f) / (b.f - a.f);
  const t = t0 * t0 * (3 - 2 * t0);
  return {f, x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t, a: a.a + (b.a - a.a) * t, pinch: (a.pinch ?? 0) + ((b.pinch ?? 0) - (a.pinch ?? 0)) * t};
};

/**
 * The technician: a navy sleeve with an orange cuff stripe and a grey work glove. No face, ever.
 * Local frame: fingertips at (0,0), arm extends to +x; `a` rotates it, `scale` sizes it in world units.
 */
export const TechHand: React.FC<{keys: HandKey[]; f: number; scale?: number}> = ({keys, f, scale = 1}) => {
  const k = handAt(keys, f);
  const pinch = k.pinch ?? 0;
  return (
    <g transform={`translate(${k.x} ${k.y}) rotate(${k.a}) scale(${scale})`}>
      {/* soft cast shadow on the wall */}
      <path d="M10 14 C 40 30, 100 34, 300 40 L 300 84 C 130 80, 50 64, 6 34 Z" fill="#2A1C10" opacity={0.14} transform="translate(8 10)" />
      {/* sleeve: navy work shirt, orange cuff stripe */}
      <path d="M92 -26 L 320 -36 L 326 46 L 98 34 Z" fill="#1B3F66" />
      <path d="M92 -26 L 320 -36 L 322 -14 L 94 -6 Z" fill="#26507E" opacity={0.7} />
      <path d="M92 -26 L 106 -26 L 112 35 L 98 34 Z" fill={C.orange} />
      <path d="M118 -27 L 124 -27 L 130 35 L 124 35 Z" fill={C.orange} opacity={0.85} />
      <g transform="scale(1.5)">
        {/* glove: palm + back */}
        <path d="M8 -6 C 10 -24, 30 -30, 62 -24 L 68 26 C 44 32, 20 30, 10 22 Z" fill="#5E7487" />
        <path d="M14 -10 C 20 -22, 36 -25, 60 -21 L 62 0 C 40 -4, 24 -2, 14 4 Z" fill="#7B91A3" />
        <path d={`M14 ${-6 + pinch * 3} C 0 ${-10 + pinch * 4}, -10 ${-6 + pinch * 6}, -12 ${-1 + pinch * 6} C -12 ${4 + pinch * 4}, 0 ${6 + pinch * 2}, 14 ${4}`} fill="#6A8194" />
        <path d={`M18 ${20 - pinch * 4} C 4 ${20 - pinch * 8}, -8 ${14 - pinch * 9}, -11 ${8 - pinch * 6} C -8 ${4 - pinch * 4}, 4 ${7 - pinch * 2}, 20 ${11}`} fill="#556B7E" />
        <path d="M30 -18 C 40 -16, 50 -16, 58 -18" stroke="#4A5F71" strokeWidth={2} fill="none" opacity={0.6} />
        <path d="M24 2 C 34 4, 46 4, 60 2" stroke="#4A5F71" strokeWidth={1.4} fill="none" opacity={0.5} />
        <rect x={56} y={-24} width={10} height={50} rx={3} fill="#4C6174" />
      </g>
    </g>
  );
};

/** One water drop. Body cyan with a refracted, upside-down sunset and a white specular. */
export const Drop: React.FC<{x: number; y: number; r: number; stretch?: number}> = ({x, y, r, stretch = 1}) => (
  <g transform={`translate(${x} ${y}) scale(${1 / Math.sqrt(stretch)} ${stretch})`}>
    <path d={`M0 ${-r * 1.9} C ${r * 0.45} ${-r * 1.1}, ${r} ${-r * 0.55}, ${r} 0 A ${r} ${r} 0 1 1 ${-r} 0 C ${-r} ${-r * 0.55}, ${-r * 0.45} ${-r * 1.1}, 0 ${-r * 1.9} Z`} fill="url(#dropBody)" />
    <ellipse cx={0} cy={r * 0.28} rx={r * 0.62} ry={r * 0.42} fill="url(#dropSunset)" opacity={0.85} />
    <ellipse cx={-r * 0.38} cy={-r * 0.3} rx={r * 0.2} ry={r * 0.34} fill="#FFFFFF" opacity={0.9} />
    <circle cx={r * 0.4} cy={r * 0.5} r={r * 0.09} fill="#FFFFFF" opacity={0.7} />
  </g>
);
