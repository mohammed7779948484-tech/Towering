import React from 'react';
import {HIT, IMPACTS, MIX, dropAt} from './world';
import {LIP} from './world';
import {staticFile} from 'remotion';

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

export type MixerPose = {
  /** lever: lift (world units up), x shift, rotation (deg, + = blade down); hidden when `leverGone` */
  leverLift: number;
  leverX: number;
  leverRot: number;
  leverGone?: boolean;
  /** hex bonnet nut + dome cap: lift (units up) and x shift; hidden when `bonnetGone` */
  bonnetLift: number;
  bonnetX: number;
  bonnetGone?: boolean;
  /** the cartridge: lift out of the bore (units), x shift, tilt, which one */
  cartLift: number;
  cartX: number;
  cartRot: number;
  cartWorn: boolean;
};
export const SEATED: MixerPose = {leverLift: 0, leverX: 0, leverRot: 0, bonnetLift: 0, bonnetX: 0, cartLift: 0, cartX: 0, cartRot: 0, cartWorn: true};

/**
 * A single-lever mixer cartridge (ceramic-disc type) in local units, origin at the bottom of its body:
 * plastic body with inlet ports and black seals, brass collar, splined brass stem. `worn` adds limescale
 * crust, a flattened and nicked base seal and water beads.
 */
export const Cartridge: React.FC<{worn: boolean; warm: number}> = ({worn, warm}) => (
  <g>
    <defs>
      <linearGradient id={`ct-body-${worn ? 'w' : 'n'}`} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor={worn ? '#6E7178' : '#7A8088'} />
        <stop offset="0.2" stopColor={worn ? '#C9C6BE' : '#F3F5F7'} />
        <stop offset="0.45" stopColor={worn ? '#AEACA5' : '#D9DDE1'} />
        <stop offset="0.85" stopColor={worn ? '#6E6E6A' : '#8C939B'} />
        <stop offset="1" stopColor="#4C5056" />
      </linearGradient>
      <linearGradient id="ct-brass" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#5A4218" />
        <stop offset="0.28" stopColor={mix('#E8C67E', '#FFE0A8', warm)} />
        <stop offset="0.55" stopColor="#A9823C" />
        <stop offset="1" stopColor="#3E2C10" />
      </linearGradient>
      <pattern id="ct-scale" width={90} height={90} patternUnits="userSpaceOnUse">
        <image href={staticFile('v2/day-06v3/grain.png')} width={90} height={90} />
      </pattern>
      <filter id="ct-crust" x="-20%" y="-20%" width="140%" height="140%">
        <feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="3" seed="11" result="n" />
        <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.93  0 0 0 0 0.91  0 0 0 0 0.84  0 0 0 2.6 -1.35" result="c" />
        <feComposite in="c" in2="SourceGraphic" operator="in" />
      </filter>
    </defs>
    {/* base seal */}
    <rect x={-36} y={-8} width={72} height={8} rx={3} fill="#15171B" />
    {worn ? <path d="M 8 -8 L 16 -2 L 22 -8 Z" fill="#6E7178" /> : null}
    {/* plastic body */}
    <rect x={-38} y={-118} width={76} height={110} rx={4} fill={`url(#ct-body-${worn ? 'w' : 'n'})`} />
    {[-20, 0, 20].map((x) => (
      <rect key={x} x={x - 6} y={-60} width={12} height={20} rx={3} fill="#3E434A" opacity={0.85} />
    ))}
    <rect x={-38} y={-92} width={76} height={6} fill="#1A1C20" />
    <rect x={-31} y={-112} width={6} height={98} fill="#FFFFFF" opacity={worn ? 0.25 : 0.7} />
    {/* limescale on the worn one: chalky crust on the lower body and in the ports */}
    {worn ? (
      <g>
        <rect x={-38} y={-62} width={76} height={56} fill="#EFEADB" filter="url(#ct-crust)" />
        <rect x={-38} y={-118} width={76} height={110} fill="url(#ct-scale)" opacity={0.28} style={{mixBlendMode: 'multiply'}} />
        <circle cx={-14} cy={-24} r={3.2} fill="#FFFFFF" opacity={0.85} />
        <circle cx={18} cy={-70} r={2.4} fill="#FFFFFF" opacity={0.8} />
      </g>
    ) : null}
    {/* brass collar and the splined stem */}
    <rect x={-26} y={-146} width={52} height={28} fill="url(#ct-brass)" />
    <rect x={-26} y={-146} width={52} height={3} fill="#FFE7B4" opacity={0.6} />
    <rect x={-12} y={-200} width={24} height={54} fill="url(#ct-brass)" />
    {[0, 1, 2, 3, 4, 5].map((k) => (
      <rect key={k} x={-12} y={-196 + k * 7} width={24} height={2} fill="#2A1E0C" opacity={0.55} />
    ))}
    {worn ? <rect x={-26} y={-134} width={52} height={10} fill="#3F4A3A" opacity={0.35} /> : null}
  </g>
);

/** the mixer, posed for the cartridge swap (see MixerPose) */
export const MixerBody: React.FC<{f: number; warm: number; pose?: MixerPose}> = ({warm, pose = SEATED}) => {
  const {x0, x1, base, bodyTop, nutTop, capTop, cx} = MIX;
  const P = pose;
  const bonnetOpen = P.bonnetGone || P.bonnetLift > 0.5;
  return (
    <g>
      <defs>
        <Chrome id="mx-body" warm={warm} />
        <Chrome id="mx-spout" warm={warm} vertical />
        <Chrome id="mx-lever" warm={warm} vertical />
        <filter id="mx-soft" x="-50%" y="-50%" width="200%" height="200%">
          <feGaussianBlur stdDeviation="6" />
        </filter>
        <filter id="mx-soft2" x="-50%" y="-50%" width="200%" height="200%">
          <feGaussianBlur stdDeviation="2" />
        </filter>
        <pattern id="mx-grain" width={160} height={160} patternUnits="userSpaceOnUse">
          <image href={staticFile('v2/day-06v3/grain.png')} width={160} height={160} />
        </pattern>
        <clipPath id="mx-bore">
          <rect x={cx - 200} y={bodyTop - 900} width={400} height={906} />
        </clipPath>
      </defs>
      {/* contact shadow on the counter */}
      <ellipse cx={cx + 20} cy={base + 6} rx={110} ry={20} fill="#000" opacity={0.55} filter="url(#mx-soft)" />
      {/* base plate */}
      <ellipse cx={cx} cy={base} rx={72} ry={15} fill="#C9D8F0" />
      <ellipse cx={cx} cy={base - 3} rx={66} ry={11} fill="url(#mx-body)" />
      {/* body */}
      <rect x={x0} y={bodyTop} width={x1 - x0} height={base - bodyTop - 4} fill="url(#mx-body)" />
      <rect x={x0} y={bodyTop} width={x1 - x0} height={base - bodyTop - 4} fill="url(#mx-grain)" opacity={0.12} style={{mixBlendMode: 'overlay'}} />
      {/* spout: from the body's left side to the aerator */}
      <path d={`M ${x0 + 4} -2162 L 74 -2162 C 44 -2162 30 -2150 30 -2128 L 30 -2118 L ${x0 + 4} -2118 Z`} fill="url(#mx-spout)" />
      <rect x={28} y={-2118} width={48} height={18} rx={4} fill="#1A2436" />
      <rect x={32} y={-2104} width={40} height={6} rx={3} fill="#4C5C78" />
      {/* aerator mesh catching light */}
      <rect x={34} y={-2100} width={36} height={3} rx={1.5} fill="#9FB2D2" opacity={0.6} />
      <rect x={x0 - 4} y={-2166} width={10} height={52} fill="#05090F" opacity={0.5} filter="url(#mx-soft2)" />
      {/* the open bore and the cartridge (only what is above the body top shows) */}
      {bonnetOpen ? <ellipse cx={cx} cy={bodyTop + 1} rx={44} ry={8} fill="#0A0F18" /> : null}
      <g clipPath={P.cartLift < 130 ? 'url(#mx-bore)' : undefined}>
        <g transform={`translate(${cx + P.cartX} ${bodyTop + 110 - P.cartLift}) rotate(${P.cartRot})`}>
          <Cartridge worn={P.cartWorn} warm={warm} />
        </g>
      </g>
      {bonnetOpen ? <path d={`M ${x0 + 2} ${bodyTop} A ${(x1 - x0) / 2 - 2} 8 0 0 0 ${x1 - 2} ${bodyTop}`} fill="none" stroke="#DDE8FA" strokeWidth={3} opacity={0.7} /> : null}
      {/* hex bonnet nut and dome cap (unscrewed with the spanner, lifted off) */}
      {!P.bonnetGone ? (
        <g transform={`translate(${P.bonnetX} ${-P.bonnetLift})`}>
          <rect x={x0 - 8} y={nutTop} width={x1 - x0 + 16} height={bodyTop - nutTop} fill="url(#mx-body)" />
          {[x0 + 22, cx, x1 - 22].map((x) => (
            <rect key={x} x={x - 1.5} y={nutTop} width={3} height={bodyTop - nutTop} fill="#05090F" opacity={0.55} />
          ))}
          <path d={`M ${x0 + 4} ${nutTop} C ${x0 + 10} ${capTop + 4}, ${x1 - 10} ${capTop + 4}, ${x1 - 4} ${nutTop} Z`} fill="url(#mx-body)" />
          <rect x={x0 - 8} y={bodyTop - 3} width={x1 - x0 + 16} height={3} fill="#05090F" opacity={0.6} />
        </g>
      ) : null}
      {/* the lever: hub over the stem, blade back and up */}
      {!P.leverGone ? (
        <g transform={`translate(${P.leverX} ${-P.leverLift}) rotate(${P.leverRot} ${cx} ${capTop})`}>
          <path d={`M ${cx - 46} ${capTop + 4} L ${cx - 42} ${capTop - 40} C ${cx - 30} ${capTop - 52}, ${cx + 30} ${capTop - 54}, ${cx + 40} ${capTop - 44} L ${cx + 46} ${capTop + 4} Z`} fill="url(#mx-body)" />
          <path d={`M ${cx + 24} ${capTop - 46} L ${cx + 222} ${capTop - 92} C ${cx + 234} ${capTop - 94}, ${cx + 238} ${capTop - 80}, ${cx + 228} ${capTop - 74} L ${cx + 30} ${capTop - 18} Z`} fill="url(#mx-lever)" />
          <path d={`M ${cx + 28} ${capTop - 40} L ${cx + 222} ${capTop - 86}`} stroke="#F4F8FF" strokeWidth={3} strokeOpacity={0.8} />
          {/* hot/cold index dot on the hub */}
          <circle cx={cx - 22} cy={capTop - 20} r={5} fill="#C9472A" opacity={0.85} />
        </g>
      ) : null}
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
      {/* four curled fingers in front of the bar: index to little finger, each its own width and length */}
      {([
        [-68, 19, 54],
        [-24, 23, 64],
        [21, 23, 66],
        [64, 21, 60],
      ] as const).map(([x, hw, len], i) => (
        <g key={x}>
          <path d={`M ${x - hw} -10 C ${x - hw - 2} 30, ${x - hw + 3} ${len - 8}, ${x} ${len} C ${x + hw - 3} ${len - 8}, ${x + hw + 2} 30, ${x + hw} -10 Z`} fill="url(#hd-fing)" />
          <path d={`M ${x - hw} -10 C ${x - hw - 2} 30, ${x - hw + 3} ${len - 8}, ${x} ${len} C ${x + hw - 3} ${len - 8}, ${x + hw + 2} 30, ${x + hw} -10 Z`} fill="url(#hd-knitp)" />
          {/* shadow where the fingers press together */}
          <path d={`M ${x + hw} -6 C ${x + hw + 2} 24, ${x + hw - 2} ${len - 14}, ${x + hw - 8} ${len - 6}`} stroke="#1E2534" strokeOpacity={0.42} strokeWidth={5} fill="none" />
          {/* knuckle crease and the coated tip tucking under */}
          <path d={`M ${x - hw + 5} 20 Q ${x} 27 ${x + hw - 5} 20`} stroke="#2F384A" strokeOpacity={0.45} strokeWidth={3} fill="none" />
          <path d={`M ${x - hw + 9} ${len - 10} Q ${x} ${len + 4} ${x + hw - 9} ${len - 10} L ${x + hw - 13} ${len - 2} Q ${x} ${len + 6} ${x - hw + 13} ${len - 2} Z`} fill="#1F3A86" opacity={0.85 - i * 0.05} />
        </g>
      ))}
      {/* the thumb along the near side, wrapping the bar */}
      <path d="M -88 -6 C -116 4, -124 34, -108 52 C -96 64, -76 58, -70 40 L -74 4 Z" fill="url(#hd-fing)" />
      <path d="M -88 -6 C -116 4, -124 34, -108 52 C -96 64, -76 58, -70 40 L -74 4 Z" fill="url(#hd-knitp)" />
      {/* knuckle highlights and wear on the knit (grey grime on the working fingers) */}
      {[-68, -24, 21, 64].map((x) => (
        <ellipse key={x} cx={x - 4} cy={-14} rx={16} ry={8} fill="#FFFFFF" opacity={0.16 + warm * 0.12} />
      ))}
      <ellipse cx={-30} cy={40} rx={22} ry={10} fill="#4A4F58" opacity={0.18} />
      <ellipse cx={30} cy={-40} rx={30} ry={12} fill="#4A4F58" opacity={0.12} />
    </g>
  );
};

/**
 * Open-ended spanner seen from the side as it grips the hex bonnet nut: the head wraps the nut's front
 * (local origin = nut centre), the handle runs off to the right. `turn` 0..1 swings the handle toward
 * camera (foreshortening) as the nut is loosened.
 */
export const Spanner: React.FC<{warm: number; turn: number}> = ({warm, turn}) => (
  <g transform={`scale(${1 - 0.18 * turn} 1)`}>
    <defs>
      <Chrome id="sp-steel" warm={warm} vertical />
      <filter id="sp-sh" x="-20%" y="-50%" width="140%" height="200%">
        <feGaussianBlur stdDeviation="5" />
      </filter>
    </defs>
    <rect x={-60} y={-4} width={640} height={30} rx={14} fill="#000" opacity={0.35} filter="url(#sp-sh)" />
    {/* head: two jaw cheeks either side of the nut, joined behind it */}
    <path d="M -70 -26 C -70 -34, -62 -38, -52 -38 L 70 -38 C 86 -38, 98 -26, 98 -12 L 98 12 C 98 26, 86 38, 70 38 L -52 38 C -62 38, -70 34, -70 26 Z" fill="url(#sp-steel)" />
    <rect x={-70} y={-18} width={150} height={36} fill="#0A1222" opacity={0.55} />
    <rect x={-66} y={-34} width={160} height={6} rx={3} fill="#F1F6FF" opacity={0.55} />
    {/* handle */}
    <path d="M 96 -16 L 560 -12 C 576 -11, 584 -6, 584 0 C 584 6, 576 11, 560 12 L 96 16 Z" fill="url(#sp-steel)" />
    <path d="M 150 -5 L 420 -3 L 420 3 L 150 5 Z" fill="#0A1222" opacity={0.4} />
    <text x={260} y={9} fontFamily="Plex Arabic" fontSize={16} fontWeight={700} fill="#0A1222" opacity={0.45}>19</text>
  </g>
);
