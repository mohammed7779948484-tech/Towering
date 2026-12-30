import React from 'react';
import {C} from '../lib/brand';

// Drawn majlis floor for day 17. All flat and illustrative: no real home, no before/after photo.

const DULL = '#BDB6AA';
const SHINY = '#F5F2EC';

// Floor trapezoid in perspective: back edge y=400 (x 140..760), front edge y=900 (x -120..1020).
const FLOOR = 'M140 400 L760 400 L1020 900 L-120 900 Z';
const rowsY = [400, 450, 515, 600, 720, 900];
const xAt = (x0: number, y: number) => {
  // a grid line that starts at x0 on the back edge and fans out toward the viewer
  const k = (y - 400) / 500;
  return 450 + (x0 - 450) * (1 + 1.2 * k);
};

const Tiles: React.FC<{fill: string; vein: number; gloss: number}> = ({fill, vein, gloss}) => (
  <g>
    <path d={FLOOR} fill={fill} />
    {/* marble veins */}
    <g fill="none" stroke="#8C8478" strokeWidth={3} opacity={vein} strokeLinecap="round">
      <path d="M220 470 q60 -20 110 10 t120 0" />
      <path d="M520 560 q50 30 120 0 t90 30" />
      <path d="M60 760 q80 -40 170 0 t160 -20" />
      <path d="M600 820 q70 -30 140 10 t130 -10" />
      <path d="M330 660 q40 20 90 -5" />
    </g>
    {/* grout lines */}
    <g stroke="#9E978B" strokeWidth={3} opacity={0.7}>
      {rowsY.slice(1, -1).map((y) => (
        <line key={y} x1={xAt(140, y)} y1={y} x2={xAt(760, y)} y2={y} />
      ))}
      {[140, 263, 387, 512, 636, 760].map((x) => (
        <line key={x} x1={x} y1={400} x2={xAt(x, 900)} y2={900} />
      ))}
    </g>
    {/* gloss: soft reflections of the windows */}
    <g opacity={gloss}>
      <path d="M520 410 L600 410 L700 900 L560 900 Z" fill={C.white} opacity={0.75} />
      <path d="M640 410 L680 410 L800 900 L740 900 Z" fill={C.white} opacity={0.55} />
      <path d="M250 410 L290 410 L190 900 L120 900 Z" fill={C.white} opacity={0.45} />
    </g>
  </g>
);

const Sparkle: React.FC<{x: number; y: number; s: number}> = ({x, y, s}) => (
  <path
    transform={`translate(${x} ${y}) scale(${s})`}
    d="M0 -30 L7 -7 L30 0 L7 7 L0 30 L-7 7 L-30 0 L-7 -7 Z"
    fill={C.white}
  />
);

/**
 * The majlis: back wall with a woven-band strip, a floor seat with cushions, and a marble floor.
 * `shine` 0..1 polishes the whole floor; `sweep` 0..1 moves a floor polisher from right to left and
 * polishes only the floor it has passed (used when shine is 0). `t` drives the polisher's wobble.
 */
export const MajlisFloor: React.FC<{shine?: number; sweep?: number; t?: number; width?: number; sparkle?: number}> = ({
  shine = 0,
  sweep = -1,
  t = 0,
  width = 860,
  sparkle = 0,
}) => {
  const mx = sweep >= 0 ? 860 - sweep * 760 : -999; // polisher pad centre x
  const my = 720;
  return (
    <svg width={width} height={width} viewBox="0 0 900 900" style={{overflow: 'hidden', borderRadius: 44, flex: 'none'}}>
      <defs>
        <clipPath id="maj-floor">
          <path d={FLOOR} />
        </clipPath>
        <clipPath id="maj-polished">
          <rect x={mx} y={380} width={1200} height={540} />
        </clipPath>
      </defs>
      {/* wall */}
      <rect width={900} height={420} fill="#E4E9EF" />
      <rect x={560} y={70} width={200} height={190} rx={12} fill="#CFE0F0" stroke={C.white} strokeWidth={10} />
      <line x1={660} y1={70} x2={660} y2={260} stroke={C.white} strokeWidth={8} />
      {/* woven band (sadu-style geometry, generic) */}
      <rect x={0} y={286} width={900} height={40} fill={C.navy} />
      {Array.from({length: 23}, (_, i) => (
        <path key={i} d={`M${i * 40} 306 l20 -14 l20 14 l-20 14 z`} fill={i % 3 === 0 ? C.white : C.orange} />
      ))}
      {/* floor seat and cushions */}
      <rect x={60} y={330} width={780} height={58} rx={14} fill={C.navy} />
      {[110, 300, 490, 680].map((x) => (
        <rect key={x} x={x} y={236} width={130} height={100} rx={24} fill={C.soft} />
      ))}
      {[200, 580].map((x) => (
        <rect key={x} x={x} y={262} width={90} height={74} rx={20} fill={C.orange} />
      ))}
      {/* floor: dull, then polished on top (all of it with shine, or what the polisher passed) */}
      <g clipPath="url(#maj-floor)">
        <Tiles fill={DULL} vein={0.35} gloss={0} />
        <g opacity={Math.max(shine, sweep >= 0 ? 1 : 0)} clipPath={sweep >= 0 && shine < 1 ? 'url(#maj-polished)' : undefined}>
          <Tiles fill={SHINY} vein={0.55} gloss={1} />
        </g>
      </g>
      {/* sparkles */}
      <g opacity={sparkle}>
        <Sparkle x={600} y={520} s={1.1} />
        <Sparkle x={250} y={640} s={0.8} />
        <Sparkle x={720} y={780} s={0.7} />
      </g>
      {/* floor polisher */}
      {sweep >= 0 && sweep <= 1 ? (
        <g transform={`translate(${mx} ${my + Math.sin(t / 2) * 3})`}>
          <ellipse cx={0} cy={36} rx={150} ry={40} fill="#0A1E34" opacity={0.25} />
          <line x1={10} y1={0} x2={150} y2={-300} stroke="#8496AA" strokeWidth={22} strokeLinecap="round" />
          <line x1={105} y1={-318} x2={205} y2={-272} stroke={C.navy} strokeWidth={30} strokeLinecap="round" />
          <ellipse cx={0} cy={20} rx={140} ry={34} fill={C.orange} />
          <path d="M-130 0 Q0 -60 130 0 L130 16 Q0 -40 -130 16 Z" fill={C.navy} />
          <rect x={-130} y={0} width={260} height={20} fill={C.navy} />
        </g>
      ) : null}
    </svg>
  );
};

/** Round magnifier over a tile close-up: veins, a scratch, and a small "?" (we look before we polish). */
export const TileLens: React.FC<{size?: number; p?: number; ok?: number}> = ({size = 420, p = 1, ok = 0}) => (
  <svg width={size} height={size} viewBox="0 0 420 420" style={{flex: 'none', opacity: p, scale: `${0.85 + 0.15 * p}`}}>
    <rect x={250} y={250} width={44} height={170} rx={22} fill={C.navy} transform="rotate(-45 272 335)" />
    <circle cx={190} cy={190} r={170} fill={DULL} stroke={C.white} strokeWidth={22} />
    <clipPath id="lens-c">
      <circle cx={190} cy={190} r={160} />
    </clipPath>
    <g clipPath="url(#lens-c)" fill="none" strokeLinecap="round">
      <path d="M40 120 q80 -30 150 10 t160 -10" stroke="#8C8478" strokeWidth={5} />
      <path d="M60 260 q60 30 140 0 t140 20" stroke="#8C8478" strokeWidth={4} />
      <line x1={190} y1={30} x2={190} y2={360} stroke="#9E978B" strokeWidth={6} />
      <path d="M90 190 l140 -60" stroke={C.white} strokeWidth={4} opacity={0.8} />
    </g>
    <circle cx={300} cy={80} r={46} fill={ok > 0.5 ? C.orange : C.navy} />
    {ok > 0.5 ? (
      <path d="M280 82 l14 14 l26 -30" fill="none" stroke={C.white} strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" />
    ) : (
      <text x={300} y={100} textAnchor="middle" fontSize={56} fontWeight={700} fill={C.white} fontFamily="Plex Arabic">
        ؟
      </text>
    )}
  </svg>
);

/** One tile with a stain that fades with `clean` 0..1 but never fully: some stains don't all come out. */
export const StainTile: React.FC<{clean?: number; size?: number}> = ({clean = 0, size = 360}) => (
  <svg width={size} height={size} viewBox="0 0 360 360" style={{flex: 'none', borderRadius: 28}}>
    <rect width={360} height={360} fill={DULL} />
    <rect width={360} height={360} fill={SHINY} opacity={clean} />
    <path d="M30 100 q80 -30 150 10 t160 -10 M40 270 q60 30 140 0 t140 20" fill="none" stroke="#8C8478" strokeWidth={4} opacity={0.5} />
    <path
      d="M150 150 c30 -40 90 -20 90 20 c0 30 30 40 10 70 c-20 30 -70 20 -90 0 c-30 -10 -50 -60 -10 -90 Z"
      fill="#7C5B3E"
      opacity={0.75 - 0.45 * clean}
    />
    <rect x={4} y={4} width={352} height={352} rx={26} fill="none" stroke={C.white} strokeWidth={8} />
  </svg>
);
