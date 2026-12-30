import React from 'react';
import {C} from '../lib/brand';

// Fixed pseudo-random dust specks (deterministic, so every render is the same).
const specks = Array.from({length: 70}, (_, i) => {
  const a = Math.sin(i * 12.9898) * 43758.5453;
  const b = Math.sin(i * 78.233) * 12345.6789;
  return {x: 110 + (a - Math.floor(a)) * 500, y: -130 + (b - Math.floor(b)) * 120, r: 4 + ((i * 7) % 9)};
});

/**
 * Wall split AC unit, flat. `heat` 0..1 shows warm-air waves, `lift` 0..1 slides the filter up out of the unit,
 * `dust` 0..1 how dirty the filter is, `wash` 0..1 water spray that clears the dust. `t` drives the loops.
 */
export const ACUnit: React.FC<{t: number; heat?: number; lift?: number; dust?: number; wash?: number; width?: number}> = ({
  t,
  heat = 0,
  lift = 0,
  dust = 0.9,
  wash = 0,
  width = 760,
}) => {
  const fy = 210 - lift * 290; // filter offset: hidden inside the body at 0, above the unit at 1
  const dirt = dust * (1 - wash);
  return (
    <svg width={width} height={(width * 700) / 720} viewBox="0 -260 720 700" style={{overflow: 'visible'}}>
      {/* filter (behind the body so it emerges from the top) */}
      <g transform={`translate(0 ${fy})`}>
        <rect x={90} y={-150} width={540} height={170} rx={18} fill={C.mist} stroke={C.navy} strokeWidth={6} />
        {Array.from({length: 13}, (_, i) => (
          <line key={`v${i}`} x1={110 + i * 41.5} y1={-140} x2={110 + i * 41.5} y2={10} stroke={C.navy} strokeWidth={2} opacity={0.25} />
        ))}
        {Array.from({length: 5}, (_, i) => (
          <line key={`h${i}`} x1={100} y1={-125 + i * 30} x2={620} y2={-125 + i * 30} stroke={C.navy} strokeWidth={2} opacity={0.25} />
        ))}
        <rect x={90} y={-150} width={540} height={170} rx={18} fill={C.dust} opacity={0.55 * dirt} />
        {specks.map((s, i) => (
          <circle key={i} cx={s.x} cy={s.y} r={s.r} fill="#7A6E60" opacity={0.75 * dirt} />
        ))}
        {/* tab */}
        <rect x={330} y={-176} width={60} height={30} rx={10} fill={C.navy} />
      </g>
      {/* body */}
      <rect x={30} y={40} width={660} height={240} rx={44} fill={C.white} />
      <rect x={30} y={40} width={660} height={240} rx={44} fill="none" stroke="#C9D4DF" strokeWidth={4} />
      <line x1={70} y1={120} x2={650} y2={120} stroke="#DDE5EE" strokeWidth={4} />
      <rect x={96} y={226} width={528} height={26} rx={13} fill={C.navy} />
      <rect x={110} y={250} width={500} height={14} rx={7} fill={C.soft} opacity={0.8} />
      <circle cx={630} cy={84} r={10} fill={heat > 0.1 ? C.orange : '#9FB0C2'} />
      {/* warm air */}
      {[0, 1, 2].map((k) => (
        <path
          key={k}
          d={`M${190 + k * 170} 300 q 30 40 0 80 q -30 40 0 80`}
          fill="none"
          stroke={C.orange}
          strokeWidth={12}
          strokeLinecap="round"
          strokeDasharray="40 30"
          strokeDashoffset={-(t * 3 + k * 20)}
          opacity={heat * (0.75 - k * 0.1)}
        />
      ))}
      {/* wash spray */}
      {wash > 0 && wash < 1
        ? Array.from({length: 18}, (_, i) => {
            const ph = ((t * 2 + i * 13) % 40) / 40;
            const x = 120 + ((i * 53) % 480);
            const y = fy - 200 + ph * 220;
            return <path key={i} transform={`translate(${x} ${y})`} d="M0 -14 C5 -6 9 0 9 5 A9 9 0 0 1 -9 5 C-9 0 -5 -6 0 -14 Z" fill="#8FB4D9" opacity={(1 - ph) * Math.min(1, wash * 5, (1 - wash) * 5)} />;
          })
        : null}
    </svg>
  );
};
