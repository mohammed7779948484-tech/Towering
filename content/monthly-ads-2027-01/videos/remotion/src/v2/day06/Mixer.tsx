import React from 'react';
import {HIT, IMPACTS, LEVER_ON, LIP, MIX, N, RINGS, dropAt} from './world';
import {lerp} from '../lib/motion';

/*
 * The hero: a single-lever chrome basin mixer, drawn big (in the macro it is 40 % of the frame height).
 * Chrome is built from banded gradients that reflect the room: the moonlit window on the left edge, the
 * dark room in the middle, a cool rim on the right; in the fix shot a warm work light adds a second
 * reflection from the right. Plus the drop, its splash, the sound rings, the gloved hand and the spanner.
 */

const Chrome: React.FC<{id: string; warm: number; vertical?: boolean}> = ({id, warm, vertical}) => (
  <linearGradient id={id} x1="0" y1="0" x2={vertical ? '0' : '1'} y2={vertical ? '1' : '0'}>
    <stop offset="0" stopColor="#1A2741" />
    <stop offset="0.1" stopColor="#7C93BA" />
    <stop offset="0.17" stopColor="#F2F7FF" />
    <stop offset="0.24" stopColor="#8FA6CC" />
    <stop offset="0.36" stopColor="#24344F" />
    <stop offset="0.56" stopColor="#0C1526" />
    <stop offset="0.72" stopColor="#2E4060" />
    <stop offset="0.84" stopColor={warm > 0 ? mix('#B9CBE8', '#FFD8AE', warm) : '#B9CBE8'} />
    <stop offset="0.9" stopColor={warm > 0 ? mix('#55688A', '#B27A4E', warm) : '#55688A'} />
    <stop offset="1" stopColor="#141F33" />
  </linearGradient>
);

const hex = (c: string) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));
const mix = (a: string, b: string, t: number) => {
  const A = hex(a);
  const B = hex(b);
  return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * t).toString(16).padStart(2, '0')).join('');
};

/** lever angle: seated = 0. `leverY` lifts it off the stem (fix shot). */
export const MixerBody: React.FC<{f: number; warm: number; leverOff: number; leverRot: number}> = ({warm, leverOff, leverRot}) => {
  const {x0, x1, base, bodyTop, nutTop, capTop, stemTop, cx} = MIX;
  return (
    <g>
      <defs>
        <Chrome id="mx-body" warm={warm} />
        <Chrome id="mx-spout" warm={warm} vertical />
        <Chrome id="mx-lever" warm={warm} vertical />
        <linearGradient id="mx-brass" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#4A3A1E" />
          <stop offset="0.35" stopColor="#D9B46A" />
          <stop offset="0.6" stopColor="#7A5E2E" />
          <stop offset="1" stopColor="#3A2C16" />
        </linearGradient>
        <filter id="mx-soft" x="-50%" y="-50%" width="200%" height="200%">
          <feGaussianBlur stdDeviation="6" />
        </filter>
        <filter id="mx-soft2" x="-50%" y="-50%" width="200%" height="200%">
          <feGaussianBlur stdDeviation="2" />
        </filter>
      </defs>
      {/* contact shadow on the counter */}
      <ellipse cx={cx + 20} cy={base + 6} rx={110} ry={20} fill="#000" opacity={0.55} filter="url(#mx-soft)" />
      {/* base plate */}
      <ellipse cx={cx} cy={base} rx={72} ry={15} fill="#BFD0EC" />
      <ellipse cx={cx} cy={base - 3} rx={66} ry={11} fill="url(#mx-body)" />
      {/* body */}
      <rect x={x0} y={bodyTop} width={x1 - x0} height={base - bodyTop - 4} fill="url(#mx-body)" />
      {/* spout: from the body's left side to the aerator */}
      <path d={`M ${x0 + 4} -2162 L 74 -2162 C 44 -2162 30 -2150 30 -2128 L 30 -2118 L ${x0 + 4} -2118 Z`} fill="url(#mx-spout)" />
      <rect x={28} y={-2118} width={48} height={18} rx={4} fill="#1A2436" />
      <rect x={32} y={-2104} width={40} height={6} rx={3} fill="#4C5C78" />
      {/* where the spout meets the body: a soft occlusion */}
      <rect x={x0 - 4} y={-2166} width={10} height={52} fill="#05090F" opacity={0.5} filter="url(#mx-soft2)" />
      {/* hex bonnet nut and cap */}
      <rect x={x0 - 8} y={nutTop} width={x1 - x0 + 16} height={bodyTop - nutTop} fill="url(#mx-body)" />
      {[x0 + 22, cx, x1 - 22].map((x) => (
        <rect key={x} x={x - 1.5} y={nutTop} width={3} height={bodyTop - nutTop} fill="#05090F" opacity={0.55} />
      ))}
      <path d={`M ${x0 + 4} ${nutTop} C ${x0 + 10} ${capTop + 4}, ${x1 - 10} ${capTop + 4}, ${x1 - 4} ${nutTop} Z`} fill="url(#mx-body)" />
      {/* brass splined stem (shows when the lever is off) */}
      <rect x={cx - 12} y={stemTop} width={24} height={capTop - stemTop + 6} fill="url(#mx-brass)" />
      {[0, 1, 2, 3].map((k) => (
        <rect key={k} x={cx - 12} y={stemTop + 4 + k * 7} width={24} height={2} fill="#2A1E0C" opacity={0.6} />
      ))}
      {/* the lever: hub over the stem, blade back and up */}
      <g transform={`translate(0 ${-leverOff}) rotate(${leverRot} ${cx} ${capTop})`} opacity={leverOff > 260 ? 0 : 1}>
        <path d={`M ${cx - 46} ${capTop + 4} L ${cx - 42} ${capTop - 40} C ${cx - 30} ${capTop - 52}, ${cx + 30} ${capTop - 54}, ${cx + 40} ${capTop - 44} L ${cx + 46} ${capTop + 4} Z`} fill="url(#mx-body)" />
        <path d={`M ${cx + 24} ${capTop - 46} L ${cx + 222} ${capTop - 92} C ${cx + 234} ${capTop - 94}, ${cx + 238} ${capTop - 80}, ${cx + 228} ${capTop - 74} L ${cx + 30} ${capTop - 18} Z`} fill="url(#mx-lever)" />
        <path d={`M ${cx + 28} ${capTop - 40} L ${cx + 222} ${capTop - 86}`} stroke="#F4F8FF" strokeWidth={3} strokeOpacity={0.8} />
      </g>
      {/* environment reflections: the moonlit window as a soft white streak on the body's left */}
      <rect x={x0 + 14} y={bodyTop + 10} width={9} height={base - bodyTop - 30} fill="#FFFFFF" opacity={0.75} filter="url(#mx-soft2)" />
      <rect x={60} y={-2158} width={140} height={6} rx={3} fill="#FFFFFF" opacity={0.7} filter="url(#mx-soft2)" />
      {warm > 0 ? <rect x={x1 - 18} y={bodyTop + 30} width={7} height={base - bodyTop - 60} fill="#FFE2C4" opacity={0.7 * warm} filter="url(#mx-soft2)" /> : null}
      {/* reflection of the basin on the body's foot */}
      <rect x={x0} y={base - 60} width={x1 - x0} height={50} fill="#C8D7EF" opacity={0.12} />
    </g>
  );
};

/** the drop at the aerator, falling, and its splash and ripple in the basin */
export const Drop: React.FC<{f: number}> = ({f}) => {
  const d = dropAt(f);
  const lastHit = [...IMPACTS].reverse().find((I) => f >= I && f < I + 18);
  return (
    <g>
      <defs>
        <radialGradient id="dr-body" cx="0.35" cy="0.3" r="0.8">
          <stop offset="0" stopColor="#FFFFFF" stopOpacity={0.95} />
          <stop offset="0.25" stopColor="#B8CCEC" stopOpacity={0.6} />
          <stop offset="0.7" stopColor="#2A3E62" stopOpacity={0.55} />
          <stop offset="1" stopColor="#DDEBFF" stopOpacity={0.9} />
        </radialGradient>
        <clipPath id="dr-basin">
          <ellipse cx={0} cy={-1788} rx={356} ry={70} />
        </clipPath>
      </defs>
      {d.mode !== 'none' ? (
        <g transform={`translate(${LIP.x} ${d.y})`}>
          {d.mode === 'fall'
            ? [3, 2, 1].map((k) => (
                <ellipse key={k} cx={0} cy={-k * 12} rx={10 * d.size} ry={14 * d.stretch} fill="#CFE3FF" opacity={0.12 * (4 - k)} />
              ))
            : null}
          {d.mode === 'form' ? (
            // a hanging drop: a neck from the aerator, a round belly
            <path
              d={`M -6 0 C -6 ${6 * d.stretch}, ${-14 * d.size} ${10 * d.stretch}, ${-14 * d.size} ${18 * d.size * d.stretch} A ${14 * d.size} ${14 * d.size} 0 1 0 ${14 * d.size} ${18 * d.size * d.stretch} C ${14 * d.size} ${10 * d.stretch}, 6 ${6 * d.stretch}, 6 0 Z`}
              fill="url(#dr-body)"
            />
          ) : (
            <ellipse cx={0} cy={0} rx={11} ry={14 * d.stretch} fill="url(#dr-body)" />
          )}
          <circle cx={d.mode === 'form' ? -5 * d.size : -4} cy={d.mode === 'form' ? 14 * d.size * d.stretch : -4} r={3.2 * Math.max(0.6, d.size)} fill="#FFFFFF" />
        </g>
      ) : null}
      {lastHit !== undefined ? <Splash age={f - lastHit} /> : null}
      {/* ripple on the wet film in the basin, from every recent impact */}
      <g clipPath="url(#dr-basin)">
        {IMPACTS.filter((I) => f >= I && f < I + 26).map((I) => {
          const a = f - I;
          return <ellipse key={I} cx={HIT.x} cy={HIT.y} rx={10 + a * 9} ry={(10 + a * 9) * 0.2} fill="none" stroke="#EAF2FF" strokeWidth={3} strokeOpacity={0.7 * (1 - a / 26)} />;
        })}
      </g>
    </g>
  );
};

const Splash: React.FC<{age: number}> = ({age}) => {
  if (age > 9) return null;
  const pts = [-1, -0.45, 0.1, 0.6, 1.05];
  return (
    <g>
      {pts.map((p, i) => {
        const vx = p * 6;
        const vy = -9 + Math.abs(p) * 3;
        const x = HIT.x + vx * age;
        const y = HIT.y + vy * age + 0.9 * age * age;
        return <circle key={i} cx={x} cy={y} r={3.4 - age * 0.25} fill="#E8F1FF" opacity={1 - age / 10} />;
      })}
      <ellipse cx={HIT.x} cy={HIT.y} rx={16 + age * 3} ry={4 + age * 0.6} fill="#FFFFFF" opacity={0.5 * (1 - age / 9)} />
    </g>
  );
};

/**
 * Sound rings in world space. `echo` is the fix shot's held echo of the night: three rings round the
 * drop that collapse into the spout when the lever seats, so the room goes still.
 */
export const Rings: React.FC<{f: number; s: number}> = ({f, s}) => {
  const sw = 4 / s; // screen-constant stroke
  const echoIn = lerp(f, [164, 176], [0, 1]);
  const collapse = lerp(f, [LEVER_ON, LEVER_ON + 20], [0, 1], (t) => t * t * (3 - 2 * t));
  const echoOn = f >= 164 && f < LEVER_ON + 22;
  return (
    <g style={{mixBlendMode: 'screen'}}>
      <defs>
        <filter id="rg-glow" x="-20%" y="-20%" width="140%" height="140%">
          <feGaussianBlur stdDeviation={Math.max(2, 10 / s)} />
        </filter>
      </defs>
      {RINGS.map((r) => {
        const age = f - r.t0;
        if (age < 0 || age > r.life) return null;
        const rad = 30 + r.v * age;
        const a = r.a * Math.pow(1 - age / r.life, 1.3) * Math.min(1, age / 2 + 0.3);
        return (
          <g key={r.t0} opacity={a}>
            <circle cx={HIT.x} cy={HIT.y} r={rad} fill="none" stroke={N.moon} strokeWidth={sw * 5} opacity={0.35} filter="url(#rg-glow)" />
            <circle cx={HIT.x} cy={HIT.y} r={rad} fill="none" stroke="#DCE8FF" strokeWidth={sw * 1.4} />
            <circle cx={HIT.x} cy={HIT.y} r={rad * 0.93} fill="none" stroke={N.moon} strokeWidth={sw * 0.8} opacity={0.4} />
          </g>
        );
      })}
      {echoOn
        ? [170, 380].map((R, i) => {
            const breathe = 1 + 0.025 * Math.sin(f / 9 + i);
            const rad = Math.max(0, R * breathe * (1 - collapse));
            const a = 0.3 * echoIn * (1 - collapse * collapse) * (1 - i * 0.2);
            return <circle key={R} cx={LIP.x} cy={(LIP.y + HIT.y) / 2} r={rad} fill="none" stroke="#DCE8FF" strokeWidth={sw * 1.2} opacity={a} />;
          })
        : null}
    </g>
  );
};

/**
 * A technician's gloved hand in a fist round a bar along local x through (0,0), back of the hand to
 * camera: white knit glove (the real crew's), the blue palm coating only where the fingertips tuck under
 * the bar; navy sleeve with an orange cuff stripe going off to the lower right. `warm` lights it.
 */
export const GlovedHand: React.FC<{warm: number}> = ({warm}) => {
  const knitA = mix('#B9C3D3', '#F1E2CE', warm);
  const knitB = mix('#6C788F', '#A68E76', warm);
  return (
    <g>
      <defs>
        <linearGradient id="hd-back" x1="0" y1="0" x2="0.4" y2="1">
          <stop offset="0" stopColor={knitA} />
          <stop offset="0.7" stopColor={knitB} />
          <stop offset="1" stopColor="#3C465A" />
        </linearGradient>
        <radialGradient id="hd-fing" cx="0.35" cy="0.25" r="0.9">
          <stop offset="0" stopColor={knitA} />
          <stop offset="0.65" stopColor={knitB} />
          <stop offset="1" stopColor="#2F384A" />
        </radialGradient>
        <linearGradient id="hd-sleeve" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#23406E" />
          <stop offset="1" stopColor="#0B1730" />
        </linearGradient>
        <pattern id="hd-knitp" width={7} height={7} patternUnits="userSpaceOnUse">
          <path d="M0 3.5 Q1.75 0 3.5 3.5 T7 3.5" stroke="#FFFFFF" strokeOpacity={0.13} strokeWidth={1.2} fill="none" />
        </pattern>
        <filter id="hd-ao" x="-30%" y="-30%" width="160%" height="160%">
          <feGaussianBlur stdDeviation="8" />
        </filter>
      </defs>
      {/* sleeve and cuff, off to the lower right */}
      <path d="M 110 -40 C 200 -60, 420 20, 560 120 L 470 330 C 330 220, 190 150, 120 110 Z" fill="url(#hd-sleeve)" />
      <path d="M 110 -40 C 132 -45, 152 -44, 170 -38 L 168 128 C 148 122, 132 116, 120 110 Z" fill="#DB5224" />
      <path d="M 170 -38 C 300 -20, 440 50, 560 120" stroke="#3B5D94" strokeWidth={5} strokeOpacity={0.5} fill="none" />
      {/* soft contact shadow of the fist on the bar */}
      <ellipse cx={0} cy={18} rx={110} ry={30} fill="#000" opacity={0.35} filter="url(#hd-ao)" />
      {/* back of the hand and wrist */}
      <path d="M -88 -18 C -96 -66, -40 -96, 20 -96 C 80 -96, 128 -70, 132 -30 L 128 100 C 96 120, -40 122, -80 96 Z" fill="url(#hd-back)" />
      <path d="M -88 -18 C -96 -66, -40 -96, 20 -96 C 80 -96, 128 -70, 132 -30 L 128 100 C 96 120, -40 122, -80 96 Z" fill="url(#hd-knitp)" />
      {/* tendons under the knit */}
      {[-40, 0, 40, 76].map((x) => (
        <path key={x} d={`M ${x + 30} -70 C ${x + 18} -50, ${x + 6} -34, ${x} -16`} stroke="#FFFFFF" strokeOpacity={0.12} strokeWidth={6} strokeLinecap="round" fill="none" />
      ))}
      {/* four curled fingers in front of the bar */}
      {[-66, -22, 22, 64].map((x, i) => (
        <g key={x}>
          <path d={`M ${x - 23} -10 C ${x - 25} 30, ${x - 20} 58, ${x} 66 C ${x + 20} 58, ${x + 25} 30, ${x + 23} -10 Z`} fill="url(#hd-fing)" />
          <path d={`M ${x - 23} -10 C ${x - 25} 30, ${x - 20} 58, ${x} 66 C ${x + 20} 58, ${x + 25} 30, ${x + 23} -10 Z`} fill="url(#hd-knitp)" />
          {/* knuckle crease and the coated tip tucking under */}
          <path d={`M ${x - 18} 22 Q ${x} 28 ${x + 18} 22`} stroke="#2F384A" strokeOpacity={0.45} strokeWidth={3} fill="none" />
          <path d={`M ${x - 14} 56 Q ${x} 70 ${x + 14} 56 L ${x + 10} 64 Q ${x} 72 ${x - 10} 64 Z`} fill="#1F3A86" opacity={0.85 - i * 0.05} />
        </g>
      ))}
      {/* knuckle highlights */}
      {[-66, -22, 22, 64].map((x) => (
        <ellipse key={x} cx={x - 4} cy={-14} rx={18} ry={9} fill="#FFFFFF" opacity={0.16 + warm * 0.12} />
      ))}
    </g>
  );
};

/** adjustable spanner, jaws round the bonnet nut at local (0,0), handle along +x */
export const Spanner: React.FC<{warm: number}> = ({warm}) => (
  <g>
    <defs>
      <Chrome id="sp-steel" warm={warm} vertical />
    </defs>
    <path d="M -150 -40 C -150 -58, -120 -62, -96 -56 L -10 -44 L -10 44 L -96 56 C -120 62, -150 58, -150 40 L -150 22 L -60 20 L -60 -20 L -150 -22 Z" fill="url(#sp-steel)" />
    <path d="M -10 -50 C 30 -58, 70 -50, 90 -30 L 90 30 C 70 50, 30 58, -10 50 Z" fill="url(#sp-steel)" />
    {/* worm screw */}
    {[10, 22, 34, 46].map((x) => (
      <rect key={x} x={x} y={30} width={4} height={18} fill="#0A1222" opacity={0.7} />
    ))}
    <path d="M 88 -24 L 540 -17 C 556 -16, 564 -8, 564 0 C 564 8, 556 16, 540 17 L 88 24 Z" fill="url(#sp-steel)" />
    <path d="M 130 -6 L 360 -4 L 360 4 L 130 6 Z" fill="#0A1222" opacity={0.45} />
  </g>
);
