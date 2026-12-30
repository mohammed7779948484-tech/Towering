import React from 'react';
import {N, NIGHT, GLASS_HITS} from './world';
import {lerp} from '../lib/motion';

/*
 * The night house, back to front. Drawn in world units (see world.ts). No outlines: every surface has a
 * base, a shade and a light, and the only key light is the moon through mashrabiya screens (plus the
 * phone in the bedroom, and a warm work light in the fix shot).
 */

/** Mashrabiya light: the holes of an eight-point-star lattice, as a fill pattern. */
export const MashPattern: React.FC<{id: string; size?: number; color?: string; skew?: number}> = ({id, size = 180, color = N.glow, skew = 0}) => {
  const c = size / 2;
  const a = size * 0.27;
  const sq = (rot: number) => `translate(${c} ${c}) rotate(${rot}) translate(${-a} ${-a})`;
  return (
    <pattern id={id} width={size} height={size} patternUnits="userSpaceOnUse" patternTransform={`skewX(${skew})`}>
      <rect transform={sq(0)} width={a * 2} height={a * 2} rx={a * 0.18} fill={color} />
      <rect transform={sq(45)} width={a * 2} height={a * 2} rx={a * 0.18} fill={color} />
      {[0, size].map((x) =>
        [0, size].map((y) => <rect key={`${x}-${y}`} x={x - a * 0.42} y={y - a * 0.42} width={a * 0.84} height={a * 0.84} rx={a * 0.1} fill={color} transform={`rotate(45 ${x} ${y})`} />),
      )}
    </pattern>
  );
};

/** dark lattice of a mashrabiya screen seen against the moonlit glass */
const LatticePattern: React.FC<{id: string; size?: number}> = ({id, size = 96}) => {
  const c = size / 2;
  const a = size * 0.3;
  return (
    <pattern id={id} width={size} height={size} patternUnits="userSpaceOnUse">
      <rect width={size} height={size} fill="#08111F" />
      <rect x={c - a} y={c - a} width={a * 2} height={a * 2} rx={6} fill="#000" transform={`rotate(0 ${c} ${c})`} fillOpacity={0} />
      <path
        d={`M ${c} ${c - a * 1.25} L ${c + a * 0.45} ${c - a * 0.45} L ${c + a * 1.25} ${c} L ${c + a * 0.45} ${c + a * 0.45} L ${c} ${c + a * 1.25} L ${c - a * 0.45} ${c + a * 0.45} L ${c - a * 1.25} ${c} L ${c - a * 0.45} ${c - a * 0.45} Z`}
        fill="#DDEBFF"
      />
      {[0, size].map((x) => [0, size].map((y) => <circle key={`${x}-${y}`} cx={x} cy={y} r={a * 0.32} fill="#DDEBFF" />))}
    </pattern>
  );
};

/** one mashrabiya window: frame, moonlit glass, lattice, soft bloom */
const MashWindow: React.FC<{x: number; y: number; w: number; h: number; id: string}> = ({x, y, w, h, id}) => (
  <g>
    <rect x={x - 60} y={y - 60} width={w + 120} height={h + 120} rx={24} fill="#0A1426" />
    <rect x={x - 26} y={y - 26} width={w + 52} height={h + 52} rx={14} fill="#26395C" />
    <rect x={x} y={y} width={w} height={h} fill={`url(#${id}-lat)`} opacity={0.85} />
    <rect x={x} y={y} width={w} height={h} fill={`url(#${id}-moon)`} style={{mixBlendMode: 'multiply'}} />
    <defs>
      <LatticePattern id={`${id}-lat`} />
      <radialGradient id={`${id}-moon`} cx="0.35" cy="0.3" r="0.9">
        <stop offset="0" stopColor="#FFFFFF" />
        <stop offset="0.5" stopColor="#B9CCEA" />
        <stop offset="1" stopColor="#4C628A" />
      </radialGradient>
    </defs>
  </g>
);

/** stepped gypsum cornice along the ceiling */
const Cornice: React.FC<{x0: number; x1: number}> = ({x0, x1}) => (
  <g>
    <rect x={x0} y={-6000} width={x1 - x0} height={90} fill="#1A2E4F" />
    <rect x={x0} y={-5910} width={x1 - x0} height={40} fill="#132541" />
    <rect x={x0} y={-5870} width={x1 - x0} height={22} fill="#20385E" />
    <rect x={x0} y={-5848} width={x1 - x0} height={50} fill="#0F203A" />
  </g>
);

/** a wall cut in section between two rooms: dark poché with a lit cut face */
const WallCut: React.FC<{x: number}> = ({x}) => (
  <g>
    <rect x={x} y={-6400} width={150} height={6400} fill="#03070F" />
    <rect x={x + 150} y={-6400} width={10} height={6400} fill="#1F3457" opacity={0.7} />
    <rect x={x - 6} y={-6400} width={6} height={6400} fill="#2B4570" opacity={0.6} />
  </g>
);

// =====================================================================================================
// BACK: walls, tiles, mirror, windows, wall light, the sadu print
// =====================================================================================================
export const BackLayer: React.FC<{f: number}> = () => (
  <g>
    <defs>
      <linearGradient id="bk-wall" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#0A1629" />
        <stop offset="0.55" stopColor={N.wallTop} />
        <stop offset="1" stopColor={N.wallLow} />
      </linearGradient>
      <linearGradient id="bk-wall2" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#09142A" />
        <stop offset="1" stopColor="#152B4C" />
      </linearGradient>
      <linearGradient id="bk-floor" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#14284A" />
        <stop offset="0.25" stopColor="#0C1A31" />
        <stop offset="1" stopColor="#040A14" />
      </linearGradient>
      <pattern id="bk-tile" width={1200} height={2400} patternUnits="userSpaceOnUse" x={-1000} y={-1880}>
        <rect width={1200} height={2400} fill="#000" fillOpacity={0} />
        <rect x={0} y={0} width={1200} height={2400} fill="none" stroke="#FFFFFF" strokeOpacity={0.05} strokeWidth={6} />
      </pattern>
      <MashPattern id="bk-mash" size={170} skew={-22} />
      <MashPattern id="bk-mash2" size={210} skew={18} />
      <MashPattern id="bk-mash3" size={190} skew={-10} />
      <radialGradient id="bk-mirrorglow" cx="0.3" cy="0.35" r="0.55">
        <stop offset="0" stopColor="#9DB4DA" stopOpacity={0.55} />
        <stop offset="1" stopColor="#9DB4DA" stopOpacity={0} />
      </radialGradient>
      <linearGradient id="bk-mirror" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#22385E" />
        <stop offset="0.55" stopColor="#12233F" />
        <stop offset="1" stopColor="#1A2E50" />
      </linearGradient>
      <linearGradient id="bk-beam" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor={N.glow} stopOpacity={0.16} />
        <stop offset="1" stopColor={N.glow} stopOpacity={0} />
      </linearGradient>
      <filter id="bk-soft" x="-10%" y="-10%" width="120%" height="120%">
        <feGaussianBlur stdDeviation="10" />
      </filter>
      <filter id="bk-soft2" x="-20%" y="-20%" width="140%" height="140%">
        <feGaussianBlur stdDeviation="60" />
      </filter>
      <radialGradient id="bk-poolg" cx="0.3" cy="0.45" r="0.6">
        <stop offset="0" stopColor="#FFFFFF" />
        <stop offset="0.6" stopColor="#FFFFFF" stopOpacity={0.55} />
        <stop offset="1" stopColor="#FFFFFF" stopOpacity={0.08} />
      </radialGradient>
      <mask id="bk-pool" maskUnits="userSpaceOnUse" x={-1000} y={-3800} width={2800} height={2000}>
        <rect x={-1000} y={-3800} width={2800} height={2000} fill="url(#bk-poolg)" />
      </mask>
      <pattern id="bk-sadu" width={240} height={300} patternUnits="userSpaceOnUse">
        <rect width={240} height={300} fill="#5B2A2A" />
        <rect y={0} width={240} height={40} fill="#1A1416" />
        <rect y={120} width={240} height={60} fill="#D9CDB8" />
        <path d="M0 180 L60 120 L120 180 L180 120 L240 180 Z" fill="#7E3A30" />
        <path d="M0 120 L60 180 L120 120 L180 180 L240 120" fill="none" stroke="#1A1416" strokeWidth={12} />
        <rect y={250} width={240} height={20} fill="#D9CDB8" />
        <circle cx={60} cy={80} r={14} fill="#D9CDB8" />
        <circle cx={180} cy={80} r={14} fill="#D9CDB8" />
      </pattern>
    </defs>
    {/* the dark beyond */}
    <rect x={-6000} y={-9000} width={20000} height={14000} fill={N.ink} />
    {/* ceiling */}
    <rect x={-3000} y={-8000} width={14000} height={2000} fill="#060D1A" />

    {/* ---------- BATHROOM (x -2600..1500) ---------- */}
    <rect x={-2600} y={-6000} width={4100} height={6000} fill="url(#bk-wall)" />
    <rect x={-2600} y={-6000} width={4100} height={6000} fill="url(#bk-tile)" />
    {/* marble veins on the large tiles */}
    {[
      'M -2400 -1500 C -1900 -1900, -1700 -2600, -1200 -3000 S -600 -3900, -500 -4600',
      'M 700 -500 C 900 -1200, 1200 -1500, 1100 -2300',
      'M -1600 -5400 C -1200 -5000, -900 -4900, -300 -4700',
    ].map((d, i) => (
      <path key={i} d={d} fill="none" stroke="#C9D8F0" strokeOpacity={0.06} strokeWidth={10} />
    ))}
    <MashWindow x={-2050} y={-5500} w={760} h={820} id="bk-w1" />
    {/* moon beam from the high window down to the vanity */}
    <polygon points="-2050,-4680 -1290,-4680 1500,-1880 -400,-1880" fill="url(#bk-beam)" />
    {/* the mirror: dark glass with the window's reflection */}
    <rect x={-1020} y={-4420} width={2040} height={1990} rx={8} fill="#0D1B31" />
    <rect x={-1000} y={-4400} width={2000} height={1950} rx={4} fill="url(#bk-mirror)" />
    <rect x={-1000} y={-4400} width={2000} height={1950} rx={4} fill="url(#bk-mirrorglow)" />
    <rect x={-860} y={-4250} width={520} height={560} rx={12} fill="#AFC4E6" opacity={0.28} filter="url(#bk-soft)" />
    <rect x={-860} y={-4250} width={520} height={560} fill="url(#bk-w1-lat)" opacity={0.16} />
    <polygon points="-1000,-4400 -300,-4400 600,-2450 -100,-2450" fill="#CFE3FF" opacity={0.05} />
    <rect x={-1000} y={-4400} width={2000} height={1950} rx={4} fill="none" stroke="#7D93BA" strokeOpacity={0.35} strokeWidth={10} />
    <path d="M -980 -2470 L 980 -2470" stroke="#AFC4E6" strokeOpacity={0.35} strokeWidth={8} />
    <path d="M -985 -4380 L -985 -2480" stroke="#AFC4E6" strokeOpacity={0.18} strokeWidth={6} />
    {/* patterned moonlight on the backsplash behind the mixer, and on the wall right of the mirror */}
    <g opacity={0.5} filter="url(#bk-soft)" mask="url(#bk-pool)">
      <polygon points="-420,-2440 1180,-2440 1500,-1882 -100,-1882" fill="url(#bk-mash)" />
      <polygon points="1060,-3600 1500,-3600 1500,-2440 1180,-2440" fill="url(#bk-mash)" />
    </g>
    <polygon points="-420,-2440 1180,-2440 1500,-1882 -100,-1882" fill={N.glow} opacity={0.06} filter="url(#bk-soft2)" />
    {/* towel ring and a hand towel (fabric weave) */}
    <circle cx={-1750} cy={-3150} r={70} fill="none" stroke="#8EA3C6" strokeWidth={18} />
    <path d="M -1890 -3090 C -1880 -2600, -1900 -2400, -1870 -2150 L -1620 -2150 C -1600 -2400, -1620 -2650, -1610 -3090 Z" fill="#2E4569" />
    <path d="M -1890 -3090 C -1880 -2600, -1900 -2400, -1870 -2150 L -1790 -2150 C -1800 -2500, -1800 -2800, -1810 -3090 Z" fill="#203454" />
    <rect x={-1870} y={-2330} width={250} height={40} fill="#3D5A84" opacity={0.7} />
    <Cornice x0={-2600} x1={1500} />

    {/* ---------- CORRIDOR (x 1650..5300) ---------- */}
    <rect x={1650} y={-6000} width={3650} height={6000} fill="url(#bk-wall2)" />
    <rect x={1650} y={-260} width={3650} height={260} fill="#0B1830" />
    <rect x={1650} y={-270} width={3650} height={14} fill="#28426A" opacity={0.6} />
    {/* framed sadu weave */}
    <rect x={2620} y={-4120} width={820} height={1060} fill="#05080F" opacity={0.55} transform="translate(30 40)" filter="url(#bk-soft)" />
    <rect x={2620} y={-4120} width={820} height={1060} fill="#1B1410" />
    <rect x={2670} y={-4070} width={720} height={960} fill="#B4AA98" />
    <rect x={2740} y={-4000} width={580} height={820} fill="url(#bk-sadu)" />
    <rect x={2740} y={-4000} width={580} height={820} fill="#0C1A33" opacity={0.42} />
    {/* moonlight through a mashrabiya behind the camera, laid across the corridor wall */}
    <g opacity={0.55} filter="url(#bk-soft)">
      <polygon points="2150,-4300 2850,-4300 3350,-280 2650,-280" fill="url(#bk-mash2)" />
      <polygon points="3700,-4600 4350,-4600 4850,-280 4200,-280" fill="url(#bk-mash2)" />
    </g>
    <Cornice x0={1650} x1={5300} />

    {/* ---------- BEDROOM (x 5450..11000) ---------- */}
    <rect x={5450} y={-6000} width={5600} height={6000} fill="url(#bk-wall)" />
    {/* wall panels */}
    {[5700, 7500, 9300].map((x) => (
      <rect key={x} x={x} y={-5500} width={1500} height={4900} rx={10} fill="none" stroke="#24406A" strokeOpacity={0.5} strokeWidth={14} />
    ))}
    <MashWindow x={7650} y={-5150} w={1500} h={1700} id="bk-w2" />
    <g opacity={0.55} filter="url(#bk-soft)">
      <polygon points="7300,-3400 9200,-3400 9600,-1500 7700,-1500" fill="url(#bk-mash3)" />
    </g>
    <polygon points="7650,-3450 9150,-3450 9800,-1200 7000,-1200" fill={N.glow} opacity={0.05} />
    <Cornice x0={5450} x1={11000} />

    {/* floor: porcelain with the moon's reflection */}
    <rect x={-3000} y={0} width={14000} height={3000} fill="url(#bk-floor)" />
    {[180, 520, 1100, 1900].map((y, i) => (
      <rect key={y} x={-3000} y={y} width={14000} height={6 + i * 3} fill="#9FB6D9" opacity={0.05} />
    ))}
    {[-1800, -600, 600, 1800, 3000, 4200, 5400, 6600, 7800, 9000].map((x) => (
      <rect key={x} x={x} y={0} width={6} height={3000} fill="#9FB6D9" opacity={0.035} />
    ))}
    <ellipse cx={3100} cy={420} rx={900} ry={160} fill={N.glow} opacity={0.06} filter="url(#bk-soft2)" />

    <WallCut x={1500} />
    <WallCut x={5300} />
  </g>
);

// =====================================================================================================
// MID: vanity + basin, console + dallah, nightstand + glass + phone, bed
// =====================================================================================================
const Vanity: React.FC = () => (
  <g>
    <defs>
      <linearGradient id="md-top" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#1E2B44" />
        <stop offset="0.7" stopColor="#33476A" />
        <stop offset="1" stopColor="#45597E" />
      </linearGradient>
      <linearGradient id="md-edge" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#7C8FB2" />
        <stop offset="1" stopColor="#25344F" />
      </linearGradient>
      <linearGradient id="md-cab" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#1A2A44" />
        <stop offset="0.45" stopColor="#24395A" />
        <stop offset="1" stopColor="#14223A" />
      </linearGradient>
      <radialGradient id="md-bowl" cx="0.58" cy="0.75" r="0.75">
        <stop offset="0" stopColor="#8FA4C8" />
        <stop offset="0.45" stopColor="#3E5378" />
        <stop offset="1" stopColor="#0E1A2E" />
      </radialGradient>
      <linearGradient id="md-sheen" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#E6F0FF" stopOpacity={0} />
        <stop offset="0.5" stopColor="#E6F0FF" stopOpacity={0.5} />
        <stop offset="1" stopColor="#E6F0FF" stopOpacity={0} />
      </linearGradient>
      <linearGradient id="md-rim" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#2A3B5A" />
        <stop offset="0.75" stopColor="#5E7398" />
        <stop offset="1" stopColor="#B9CBE6" />
      </linearGradient>
      <filter id="md-soft" x="-20%" y="-50%" width="140%" height="200%">
        <feGaussianBlur stdDeviation="14" />
      </filter>
      <filter id="md-soft3" x="-20%" y="-50%" width="140%" height="200%">
        <feGaussianBlur stdDeviation="4" />
      </filter>
    </defs>
    {/* floating vanity: shadow on the wall and floor */}
    <rect x={-1250} y={-520} width={2500} height={260} fill="#000" opacity={0.45} filter="url(#md-soft)" />
    <ellipse cx={0} cy={120} rx={1500} ry={90} fill="#000" opacity={0.5} filter="url(#md-soft)" />
    {/* cabinet */}
    <rect x={-1250} y={-1640} width={2500} height={1140} fill="url(#md-cab)" />
    <rect x={-1250} y={-1100} width={2500} height={10} fill="#0B1527" />
    <rect x={-6} y={-1640} width={12} height={1140} fill="#0B1527" />
    {/* finger-pull grooves catching the moon */}
    <rect x={-1180} y={-1590} width={1100} height={14} rx={7} fill="#5B7099" opacity={0.22} />
    <rect x={80} y={-1590} width={1100} height={14} rx={7} fill="#5B7099" opacity={0.18} />
    {/* wood grain */}
    {[-1100, -900, -650, -380, 200, 450, 700, 980].map((x, i) => (
      <path key={x} d={`M ${x} -1060 C ${x + 30} -900, ${x - 20} -700, ${x + 10} -520`} stroke="#38507A" strokeOpacity={0.18 + (i % 3) * 0.05} strokeWidth={6} fill="none" />
    ))}
    {/* stone counter: top strip (seen from above) and its front edge */}
    <rect x={-1300} y={-1884} width={2600} height={186} fill="url(#md-top)" />
    {[
      'M -1250 -1800 C -900 -1830, -700 -1760, -380 -1790',
      'M 420 -1860 C 700 -1820, 950 -1870, 1260 -1810',
      'M 500 -1740 C 800 -1760, 1000 -1720, 1200 -1735',
    ].map((d, i) => (
      <path key={i} d={d} fill="none" stroke="#DCE6F6" strokeOpacity={0.14} strokeWidth={5} />
    ))}
    <rect x={-1300} y={-1700} width={2600} height={62} fill="url(#md-edge)" />
    <rect x={-1300} y={-1700} width={2600} height={6} fill="#D8E4F7" opacity={0.3} />
    {/* moon sheen along the counter top */}
    <rect x={-700} y={-1876} width={1800} height={40} fill="url(#md-sheen)" opacity={0.35} filter="url(#md-soft3)" />
    {/* the basin, cut into the counter */}
    <ellipse cx={0} cy={-1790} rx={374} ry={82} fill="url(#md-rim)" />
    <ellipse cx={0} cy={-1788} rx={358} ry={72} fill="url(#md-bowl)" />
    <ellipse cx={-30} cy={-1812} rx={300} ry={44} fill="#16243D" opacity={0.55} filter="url(#md-soft3)" />
    {/* wet film round the drain */}
    <ellipse cx={20} cy={-1772} rx={120} ry={20} fill="#C9D9F2" opacity={0.25} />
    {/* drain */}
    <ellipse cx={0} cy={-1772} rx={42} ry={10} fill="#C8D6EC" />
    <ellipse cx={0} cy={-1771} rx={32} ry={6.5} fill="#101C30" />
    <path d="M -24 -1772 L 24 -1772 M -18 -1769 L 18 -1769" stroke="#8597B5" strokeWidth={2} />
  </g>
);

const Console: React.FC = () => (
  <g>
    <defs>
      <linearGradient id="md-brass" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#3D3426" />
        <stop offset="0.3" stopColor="#9B8A69" />
        <stop offset="0.42" stopColor="#D8CBAE" />
        <stop offset="0.6" stopColor="#6E6048" />
        <stop offset="1" stopColor="#2A2419" />
      </linearGradient>
    </defs>
    <ellipse cx={4150} cy={60} rx={800} ry={60} fill="#000" opacity={0.5} filter="url(#md-soft)" />
    <rect x={3600} y={-1620} width={1100} height={70} fill="#2A2018" />
    <rect x={3600} y={-1620} width={1100} height={10} fill="#5E4C3A" />
    {[3650, 4610].map((x) => (
      <rect key={x} x={x} y={-1550} width={40} height={1550} fill="#1A140F" />
    ))}
    <rect x={3650} y={-420} width={1000} height={30} fill="#1A140F" />
    {/* tray with two finjan cups */}
    <ellipse cx={4380} cy={-1640} rx={230} ry={30} fill="#6E6048" />
    <ellipse cx={4380} cy={-1646} rx={210} ry={24} fill="#3B3226" />
    {[4300, 4450].map((x) => (
      <path key={x} d={`M ${x - 40} -1720 L ${x + 40} -1720 L ${x + 26} -1656 L ${x - 26} -1656 Z`} fill="#CDD8EA" opacity={0.85} />
    ))}
    {/* the dallah */}
    <g transform="translate(3920 -1620) scale(2.3)">
      <ellipse cx={0} cy={2} rx={70} ry={10} fill="#000" opacity={0.4} />
      <path d="M -62 0 C -82 -50 -74 -110 -32 -140 L -22 -205 C -44 -212 -44 -236 0 -242 C 44 -236 44 -212 22 -205 L 32 -140 C 74 -110 82 -50 62 0 Z" fill="url(#md-brass)" />
      <path d="M -22 -170 C -60 -190 -90 -230 -122 -262 L -112 -268 C -78 -238 -46 -210 -20 -196 Z" fill="url(#md-brass)" />
      <path d="M 34 -196 C 92 -190 100 -80 52 -50" fill="none" stroke="#6E6048" strokeWidth={9} strokeLinecap="round" />
      <path d="M -8 -242 L 0 -275 L 8 -242 Z" fill="#B9A984" />
      <circle cx={0} cy={-280} r={8} fill="#D8CBAE" />
      <path d="M -60 -40 L 60 -40" stroke="#2A2419" strokeWidth={5} opacity={0.6} />
    </g>
  </g>
);

/** duvet hump: before and after the turn-over on «وطار» */
const duvetPath = (k: number) => {
  // control heights blend between shape A (on the near side) and shape B (turned, further away)
  const m = (a: number, b: number) => a + (b - a) * k;
  return `M 6560 -1180 C ${m(6900, 6950)} ${m(-1520, -1330)}, ${m(7350, 7500)} ${m(-1700, -1560)}, ${m(7800, 8050)} ${m(-1520, -1640)} C ${m(8250, 8450)} ${m(-1360, -1560)}, 8900 -1300, 9600 -1250 L 9750 -1050 C 9700 -900, 9720 -700, 9700 -560 L 6600 -560 C 6580 -760, 6540 -980, 6560 -1180 Z`;
};

const Bed: React.FC<{f: number}> = ({f}) => {
  // «وطار» (4.04 s, f 121): the duvet turns over. Nobody is shown.
  const k = lerp(f, [121, 142], [0, 1], (t) => 1 - Math.pow(1 - t, 3));
  const settle = f > 121 ? Math.sin(Math.min(1, (f - 121) / 22) * Math.PI) * 0.08 : 0;
  return (
    <g>
      <defs>
        <linearGradient id="md-duvet" x1="0" y1="0" x2="0.3" y2="1">
          <stop offset="0" stopColor="#5D7398" />
          <stop offset="0.45" stopColor="#3B5079" />
          <stop offset="1" stopColor="#1C2C49" />
        </linearGradient>
        <linearGradient id="md-head" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#1E3050" />
          <stop offset="1" stopColor="#2B4268" />
        </linearGradient>
        <radialGradient id="md-pillow" cx="0.4" cy="0.3" r="0.8">
          <stop offset="0" stopColor="#9FB2D2" />
          <stop offset="1" stopColor="#4D6189" />
        </radialGradient>
        <MashPattern id="md-mash" size={190} skew={-10} />
        <pattern id="md-weave" width={16} height={16} patternUnits="userSpaceOnUse">
          <path d="M0 8 H16 M8 0 V16" stroke="#FFFFFF" strokeOpacity={0.05} strokeWidth={3} />
        </pattern>
      </defs>
      {/* headboard (upholstered, tufted) */}
      <rect x={6480} y={-2700} width={3500} height={1600} rx={60} fill="url(#md-head)" />
      {[6900, 7500, 8100, 8700, 9300].map((x) => (
        <rect key={x} x={x} y={-2620} width={16} height={1440} fill="#14223C" opacity={0.7} />
      ))}
      {/* mattress top */}
      <path d="M 6500 -1240 L 9950 -1240 L 10050 -1000 L 6420 -1000 Z" fill="#33496F" />
      {/* pillows */}
      <path d="M 6600 -1430 C 6620 -1560, 7400 -1580, 7480 -1440 C 7500 -1330, 7460 -1240, 7440 -1200 L 6640 -1200 C 6600 -1260, 6590 -1340, 6600 -1430 Z" fill="url(#md-pillow)" />
      <path d="M 7560 -1420 C 7580 -1540, 8340 -1560, 8420 -1430 C 8440 -1330, 8410 -1250, 8390 -1210 L 7600 -1210 C 7560 -1270, 7550 -1340, 7560 -1420 Z" fill="url(#md-pillow)" opacity={0.85} />
      {/* duvet */}
      <g transform={`translate(0 ${settle * -30})`}>
        <path d={duvetPath(k)} fill="url(#md-duvet)" />
        <path d={duvetPath(k)} fill="url(#md-weave)" />
        <clipPath id="md-duvclip"><path d={duvetPath(k)} /></clipPath>
        <g clipPath="url(#md-duvclip)" opacity={0.5}>
          <polygon points="7350,-1800 9300,-1800 9700,-500 7750,-500" fill="url(#md-mash)" filter="url(#md-soft3)" />
        </g>
        {/* fold folds */}
        <path d={`M ${6700 + 200 * k} -1000 C ${7100 + 200 * k} -1080, ${7500 + 150 * k} -980, ${7900 + 100 * k} -1060`} fill="none" stroke="#1A2944" strokeOpacity={0.6} strokeWidth={22} />
        <path d="M 6600 -620 L 9700 -620" stroke="#A9BCDB" strokeOpacity={0.25} strokeWidth={10} />
      </g>
      {/* the duvet's turned-back edge, near the nightstand */}
      <path d={`M 6560 -1180 C 6620 ${-1240 - 40 * k}, ${6780 + 30 * k} ${-1250 - 60 * k}, ${6900 + 60 * k} ${-1200 - 50 * k} L ${6880 + 40 * k} -1110 Z`} fill="#8DA2C6" opacity={0.75} />
      <rect x={6420} y={-560} width={3700} height={560} fill="#111E34" />
      <ellipse cx={8200} cy={60} rx={2100} ry={70} fill="#000" opacity={0.5} filter="url(#md-soft)" />
    </g>
  );
};

const Nightstand: React.FC<{f: number}> = ({f}) => {
  // the phone wakes (face up) just before the duvet turns; the glass trembles when each ring reaches it
  const on = lerp(f, [116, 121], [0, 1]) * lerp(f, [160, 166], [1, 0]);
  const tremble = GLASS_HITS.reduce((acc, h) => acc + (f >= h ? Math.exp(-(f - h) / 7) * Math.sin((f - h) * 1.9) : 0), 0);
  const ripple = GLASS_HITS.reduce((acc, h) => (f >= h && f < h + 18 ? (f - h) / 18 : acc), -1);
  const P = NIGHT.phone;
  const Gl = NIGHT.glass;
  return (
    <g>
      <defs>
        <linearGradient id="md-ns" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#1B2B46" />
          <stop offset="0.5" stopColor="#263B5E" />
          <stop offset="1" stopColor="#15233C" />
        </linearGradient>
        <linearGradient id="md-nstop" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#18263F" />
          <stop offset="1" stopColor="#2A3D60" />
        </linearGradient>
        <linearGradient id="md-glass" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#CFE3FF" stopOpacity={0.55} />
          <stop offset="0.2" stopColor="#CFE3FF" stopOpacity={0.12} />
          <stop offset="0.75" stopColor="#CFE3FF" stopOpacity={0.06} />
          <stop offset="0.9" stopColor="#CFE3FF" stopOpacity={0.4} />
          <stop offset="1" stopColor="#CFE3FF" stopOpacity={0.1} />
        </linearGradient>
        <radialGradient id="md-screen" cx="0.5" cy="0.4" r="0.8">
          <stop offset="0" stopColor="#3C5C93" />
          <stop offset="1" stopColor="#14284D" />
        </radialGradient>
      </defs>
      <ellipse cx={6030} cy={50} rx={520} ry={50} fill="#000" opacity={0.55} filter="url(#md-soft)" />
      {/* top surface seen from above, slab edge, body, drawer */}
      <path d="M 5640 -1330 L 6420 -1330 L 6480 -1150 L 5580 -1150 Z" fill="url(#md-nstop)" />
      <rect x={5580} y={-1150} width={900} height={56} fill="#34486D" />
      <rect x={5580} y={-1150} width={900} height={5} fill="#9FB6D9" opacity={0.35} />
      <rect x={5600} y={-1094} width={860} height={1094} fill="url(#md-ns)" />
      <rect x={5650} y={-1020} width={760} height={380} rx={10} fill="#1F3253" />
      <rect x={5950} y={-860} width={160} height={14} rx={7} fill="#6D84AC" opacity={0.7} />
      <rect x={5650} y={-600} width={760} height={420} rx={10} fill="#1C2E4D" />
      {/* the phone, face up */}
      <g>
        <path d={`M ${P.x - 175} ${P.y + 66} L ${P.x + 165} ${P.y + 66} L ${P.x + 135} ${P.y - 60} L ${P.x - 140} ${P.y - 60} Z`} fill="#05090F" />
        <path d={`M ${P.x - 160} ${P.y + 58} L ${P.x + 150} ${P.y + 58} L ${P.x + 124} ${P.y - 52} L ${P.x - 128} ${P.y - 52} Z`} fill="url(#md-screen)" opacity={on} />
        <g opacity={on}>
          <text
            x={P.x}
            y={P.y + 16}
            textAnchor="middle"
            fontFamily="Plex Arabic"
            fontWeight={600}
            fontSize={118}
            fill="#F2F7FF"
            transform={`translate(${P.x} ${P.y}) scale(1 0.44) translate(${-P.x} ${-P.y})`}
          >
            ٢:١٤
          </text>
        </g>
        <path d={`M ${P.x - 175} ${P.y + 66} L ${P.x + 165} ${P.y + 66} L ${P.x + 165} ${P.y + 78} L ${P.x - 175} ${P.y + 78} Z`} fill="#1B2433" />
      </g>
      {/* glass of water */}
      <g transform={`translate(${tremble * 2.5} 0)`}>
        <ellipse cx={Gl.x} cy={Gl.y + 2} rx={78} ry={14} fill="#000" opacity={0.35} />
        <path d={`M ${Gl.x - 70} ${Gl.y - 230} L ${Gl.x + 70} ${Gl.y - 230} L ${Gl.x + 60} ${Gl.y} L ${Gl.x - 60} ${Gl.y} Z`} fill="url(#md-glass)" />
        <path d={`M ${Gl.x - 66} ${Gl.y - 150} L ${Gl.x + 66} ${Gl.y - 150} L ${Gl.x + 60} ${Gl.y} L ${Gl.x - 60} ${Gl.y} Z`} fill="#8EA9D6" opacity={0.22} />
        <ellipse cx={Gl.x} cy={Gl.y - 150 + tremble * 3} rx={66} ry={12} fill="#CFE3FF" opacity={0.45} />
        {ripple >= 0 ? <ellipse cx={Gl.x} cy={Gl.y - 150 + tremble * 3} rx={10 + 52 * ripple} ry={2 + 9 * ripple} fill="none" stroke="#FFFFFF" strokeOpacity={0.7 * (1 - ripple)} strokeWidth={3} /> : null}
        <ellipse cx={Gl.x} cy={Gl.y - 230} rx={70} ry={12} fill="none" stroke="#DDEBFF" strokeOpacity={0.6} strokeWidth={4} />
      </g>
    </g>
  );
};

export const MidLayer: React.FC<{f: number}> = ({f}) => (
  <g>
    <Vanity />
    <Console />
    <Bed f={f} />
    <Nightstand f={f} />
  </g>
);

/** foreground door jambs: always soft, they whip past during the travel */
export const FgLayer: React.FC = () => (
  <g>
    {[1560, 5360].map((x) => (
      <g key={x}>
        <rect x={x - 120} y={-7000} width={240} height={9000} fill="#02050B" />
        <rect x={x - 120} y={-7000} width={14} height={9000} fill="#3A5682" opacity={0.6} />
      </g>
    ))}
  </g>
);

/** phone light on the wall, the headboard and the duvet edge (screen-blend layer) */
export const PhoneGlow: React.FC<{f: number}> = ({f}) => {
  const on = lerp(f, [116, 121], [0, 1]) * lerp(f, [160, 166], [1, 0]);
  if (on <= 0) return null;
  const P = NIGHT.phone;
  return (
    <g opacity={on}>
      <defs>
        <radialGradient id="fx-phone" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor={N.glow} stopOpacity={0.75} />
          <stop offset="0.35" stopColor={N.glow} stopOpacity={0.22} />
          <stop offset="1" stopColor={N.glow} stopOpacity={0} />
        </radialGradient>
      </defs>
      <ellipse cx={P.x} cy={P.y - 380} rx={900} ry={760} fill="url(#fx-phone)" />
      <ellipse cx={P.x} cy={P.y - 40} rx={360} ry={120} fill="url(#fx-phone)" />
    </g>
  );
};
