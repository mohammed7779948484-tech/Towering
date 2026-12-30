import React from 'react';
import {Cam, layerTransform, W, H} from '../lib/camera';
import {lerp, rand, wobble} from '../lib/motion';
import {Drop} from './props';

/*
 * Day 01 world: one Riyadh villa cut as a section at the last sunset of 2026.
 * World units = screen px at camera s=1 (full view centred 540,960).
 *  roof y 560-672 · upper floor 672-1060 (bedroom x130-560 | bathroom x575-990)
 *  slab 1060-1090 · ground floor 1090-1500 (majlis x130-760 | entrance x775-990) · ground 1500+
 * Nothing electrical is ever the subject: the heater is a tank with water valves and pipes only.
 */

export const PAL = {
  sand: '#E9DCC6',
  sandShade: '#D9C8AC',
  sandLight: '#F3EADB',
  tile: '#D7C7AE',
  grout: '#C4B193',
  poche: '#A8916F',
  pocheLight: '#BFAE93',
  duskTop: '#3E3560',
  duskMid: '#5B4A7A',
  duskLow: '#C9776A',
  duskHorizon: '#F2A65A',
  sun: '#FFD08A',
  chromeDark: '#7E8790',
  chrome: '#C8CED4',
  wood: '#8A5A3B',
  woodLight: '#A36F4B',
  brass: '#C9A15B',
  sadu: '#9C2F25',
  cream: '#EFE3CF',
};

export const Defs: React.FC = () => (
  <defs>
    <linearGradient id="skyG" gradientUnits="userSpaceOnUse" x1="0" y1="-300" x2="0" y2="1520">
      <stop offset="0" stopColor="#2B2850" />
      <stop offset="0.28" stopColor={PAL.duskMid} />
      <stop offset="0.58" stopColor={PAL.duskLow} />
      <stop offset="0.82" stopColor={PAL.duskHorizon} />
      <stop offset="1" stopColor="#FFD9A0" />
    </linearGradient>
    <radialGradient id="sunGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#FFF1C9" stopOpacity="1" />
      <stop offset="0.25" stopColor={PAL.sun} stopOpacity="0.9" />
      <stop offset="1" stopColor={PAL.duskHorizon} stopOpacity="0" />
    </radialGradient>
    <linearGradient id="groundG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#D8B585" />
      <stop offset="1" stopColor="#A9804F" />
    </linearGradient>
    <linearGradient id="wallUp" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#EFE3CE" />
      <stop offset="1" stopColor="#DECCAF" />
    </linearGradient>
    <linearGradient id="wallMajlis" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#E9D6B8" />
      <stop offset="1" stopColor="#D6BE98" />
    </linearGradient>
    <linearGradient id="tileG" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#E0D1B9" />
      <stop offset="1" stopColor="#CDBB9E" />
    </linearGradient>
    <pattern id="bathTiles" patternUnits="userSpaceOnUse" x="575" y="672" width="46" height="92">
      <rect width="46" height="92" fill="none" />
      <path d="M46 0 V92 M0 92 H46" stroke={PAL.grout} strokeWidth="0.7" />
      <path d="M4 10 L 30 60" stroke="#FFFFFF" strokeWidth="0.5" opacity="0.18" />
    </pattern>
    <linearGradient id="chromeV" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#6D757D" />
      <stop offset="0.3" stopColor="#E9EEF2" />
      <stop offset="0.5" stopColor="#A7B0B8" />
      <stop offset="0.78" stopColor="#F7F9FA" />
      <stop offset="1" stopColor="#FFC98A" />
    </linearGradient>
    <linearGradient id="chromeH" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#FFD7A0" />
      <stop offset="0.25" stopColor="#F4F7F9" />
      <stop offset="0.6" stopColor="#97A1AA" />
      <stop offset="1" stopColor="#5F6870" />
    </linearGradient>
    <linearGradient id="mirrorG" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#F5E7DA" />
      <stop offset="0.45" stopColor="#E9CDB9" />
      <stop offset="1" stopColor="#CFA996" />
    </linearGradient>
    <linearGradient id="woodG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor={PAL.woodLight} />
      <stop offset="1" stopColor="#734A30" />
    </linearGradient>
    <linearGradient id="noteFace" x1="0" y1="0" x2="0.3" y2="1">
      <stop offset="0" stopColor="#E8612F" />
      <stop offset="1" stopColor="#D24B1F" />
    </linearGradient>
    <radialGradient id="dropBody" cx="0.4" cy="0.35" r="0.75">
      <stop offset="0" stopColor="#F2FBFF" />
      <stop offset="0.5" stopColor="#BFE3EE" />
      <stop offset="1" stopColor="#7FB4C6" />
    </radialGradient>
    <linearGradient id="dropSunset" x1="0" y1="1" x2="0" y2="0">
      <stop offset="0" stopColor="#5B4A7A" />
      <stop offset="0.6" stopColor="#F2A65A" />
      <stop offset="1" stopColor="#FFE1A8" />
    </linearGradient>
    <linearGradient id="lightWedge" x1="1" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#FFD59A" stopOpacity="0.55" />
      <stop offset="1" stopColor="#FFD59A" stopOpacity="0" />
    </linearGradient>
    <linearGradient id="porcelain" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#E7E2DA" />
      <stop offset="0.45" stopColor="#FFFFFF" />
      <stop offset="1" stopColor="#D8D1C6" />
    </linearGradient>
    <linearGradient id="acG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#FBFAF8" />
      <stop offset="1" stopColor="#E3E0DA" />
    </linearGradient>
    <linearGradient id="brassG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#9C7638" />
      <stop offset="0.45" stopColor="#F1D58E" />
      <stop offset="1" stopColor="#A8813F" />
    </linearGradient>
    <linearGradient id="copperG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#9E5A33" />
      <stop offset="0.5" stopColor="#E3A16F" />
      <stop offset="1" stopColor="#8C4C2A" />
    </linearGradient>
    <linearGradient id="steelG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#7C8C99" />
      <stop offset="0.5" stopColor="#C3CFD8" />
      <stop offset="1" stopColor="#6E7E8B" />
    </linearGradient>
    <linearGradient id="tankG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#CFCBC3" />
      <stop offset="0.4" stopColor="#F6F3EE" />
      <stop offset="1" stopColor="#B9B4AA" />
    </linearGradient>
    <linearGradient id="heaterG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#FFFFFF" />
      <stop offset="0.55" stopColor="#E9E6E0" />
      <stop offset="1" stopColor="#BDB7AD" />
    </linearGradient>
    <pattern id="mashrabiya" patternUnits="userSpaceOnUse" width="16" height="16">
      <rect width="16" height="16" fill="#6B4A33" />
      <path d="M8 1 L15 8 L8 15 L1 8 Z" fill="#F7C877" />
      <circle cx="8" cy="8" r="2.2" fill="#6B4A33" />
    </pattern>
    <pattern id="mashLight" patternUnits="userSpaceOnUse" width="22" height="22" patternTransform="skewX(-28)">
      <path d="M11 2 L20 11 L11 20 L2 11 Z" fill="#FFD48A" opacity="0.5" />
    </pattern>
    <pattern id="sadu" patternUnits="userSpaceOnUse" width="24" height="12">
      <rect width="24" height="12" fill={PAL.sadu} />
      <path d="M0 6 L6 1 L12 6 L18 1 L24 6 L18 11 L12 6 L6 11 Z" fill="#F3E6CF" />
      <path d="M6 4 L8 6 L6 8 L4 6 Z M18 4 L20 6 L18 8 L16 6 Z" fill="#1E1A1A" />
    </pattern>
    <linearGradient id="toolboxG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#24507E" />
      <stop offset="1" stopColor="#123150" />
    </linearGradient>
    <filter id="soft8" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="8" />
    </filter>
    <filter id="soft3" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="3" />
    </filter>
  </defs>
);

/** Sky + sun + palms; drawn on its own parallax layer. */
export const SkyLayer: React.FC<{f: number}> = ({f}) => {
  const sunY = 1338 + lerp(f, [0, 450], [0, 26]);
  const palm = (x: number, base: number, h: number, flip = 1, seed = 0) => {
    const sway = 3 * wobble(f / 40, seed);
    const topX = x + 18 * flip + sway;
    const topY = base - h;
    const frond = (ang: number, len: number, i: number) => {
      const a = (ang * Math.PI) / 180;
      const ex = topX + Math.cos(a) * len;
      const ey = topY + Math.sin(a) * len;
      const cx = topX + Math.cos(a) * len * 0.5;
      const cy = topY + Math.sin(a) * len * 0.5 - 26;
      return <path key={i} d={`M${topX} ${topY} Q ${cx} ${cy} ${ex} ${ey} Q ${cx + 6} ${cy + 16} ${topX} ${topY + 4} Z`} fill="#3E3157" />;
    };
    return (
      <g>
        <path d={`M${x - 7} ${base} Q ${x + 10 * flip} ${base - h * 0.5} ${topX - 3} ${topY} L ${topX + 4} ${topY} Q ${x + 16 * flip} ${base - h * 0.5} ${x + 7} ${base} Z`} fill="#3E3157" />
        {[200, 235, 270, 305, 340, 160, 125, 20].map((ang, i) => frond(ang + sway * 2, 90 + (i % 3) * 18, i))}
      </g>
    );
  };
  return (
    <g>
      <rect x={-3000} y={-3000} width={7080} height={4520} fill="url(#skyG)" />
      <circle cx={70} cy={sunY} r={230} fill="url(#sunGlow)" opacity={0.75} />
      <circle cx={70} cy={sunY} r={52} fill="#FFE6B0" />
      {/* thin cloud strokes */}
      <path d="M520 360 C 640 350, 760 356, 880 350" stroke="#F7B98A" strokeWidth={5} strokeLinecap="round" opacity={0.35} />
      <path d="M180 470 C 300 462, 360 466, 470 460" stroke="#F7B98A" strokeWidth={4} strokeLinecap="round" opacity={0.3} />
      {palm(42, 1500, 640, 1, 1)}
      {palm(1052, 1500, 560, -1, 2)}
      {palm(1010, 1500, 820, -1, 3)}
    </g>
  );
};

const Cornice: React.FC<{x: number; w: number; y: number}> = ({x, w, y}) => (
  <g>
    <rect x={x} y={y} width={w} height={8} fill="#F6EEDF" />
    <rect x={x} y={y + 8} width={w} height={5} fill="#E7D9C1" />
    <rect x={x} y={y + 13} width={w} height={3} fill="#F6EEDF" />
    <rect x={x} y={y + 16} width={w} height={2} fill="#CDB997" opacity={0.7} />
  </g>
);

/** Wall-split AC, front view. louvre opens 0..1; mist adds the wash sweep. */
export const SplitAC: React.FC<{x: number; y: number; w: number; f: number; open: number; mist?: number; dirt?: number}> = ({x, y, w, f, open, mist = -1, dirt = 1}) => {
  const h = w * 0.3;
  const sweep = mist >= 0 && mist <= 1 ? mist : -1;
  return (
    <g>
      <rect x={x + 3} y={y + 5} width={w} height={h} rx={h * 0.22} fill="#5A4630" opacity={0.15} />
      <rect x={x} y={y} width={w} height={h} rx={h * 0.22} fill="url(#acG)" />
      <rect x={x + 4} y={y + h * 0.12} width={w - 8} height={h * 0.08} rx={2} fill="#FFFFFF" opacity={0.8} />
      {/* grille lines */}
      {Array.from({length: 6}, (_, i) => (
        <rect key={i} x={x + w * 0.08} y={y + h * (0.3 + i * 0.07)} width={w * 0.84} height={0.8} fill="#CFCBC3" />
      ))}
      {/* dust on the grille, washes away */}
      {Array.from({length: 14}, (_, i) => (
        <circle key={i} cx={x + w * (0.1 + 0.8 * rand(i + x))} cy={y + h * (0.32 + 0.4 * rand(i * 3 + y))} r={0.9 + rand(i) * 1.1} fill="#8E8576" opacity={0.55 * dirt} />
      ))}
      {/* louvre */}
      <g transform={`translate(${x + w * 0.06} ${y + h * 0.84}) rotate(${open * 22})`}>
        <rect x={0} y={-1.5} width={w * 0.88} height={3.4} rx={1.5} fill="#D9D5CE" />
      </g>
      <rect x={x} y={y + h * 0.8} width={w} height={1} fill="#BDB8AF" />
      <circle cx={x + w * 0.9} cy={y + h * 0.62} r={1.4} fill="#7FB4C6" opacity={0.8} />
      {sweep >= 0 ? (
        <g>
          {Array.from({length: 26}, (_, i) => {
            const px = x + w * (1 - sweep) + (rand(i) - 0.5) * w * 0.18;
            const py = y + h * (0.1 + 0.9 * rand(i * 7));
            return <circle key={i} cx={px} cy={py} r={1.4 + rand(i * 5) * 2.4} fill="#EAF7FC" opacity={0.85} />;
          })}
          <rect x={x + w * (1 - sweep) - w * 0.1} y={y - 4} width={w * 0.2} height={h + 8} fill="#DFF3FA" opacity={0.55} rx={6} />
          <path d={`M${x + w * (1 - sweep)} ${y + h + 30} L ${x + w * (1 - sweep) - 16} ${y - 2} L ${x + w * (1 - sweep) + 16} ${y - 2} Z`} fill="#EAF7FC" opacity={0.35} />
        </g>
      ) : null}
    </g>
  );
};

export type VillaState = {
  f: number;
  /** drops falling from the spout: impact frames */
  impacts: number[];
  /** frame at which the forming drop is frozen (photo), optional */
  freeze?: number;
  acOpen: number;
  acMist: (i: number) => number; // per AC 0..1 sweep, -1 none
  acDirt: (i: number) => number;
  pipeGlow: number; // -1 none, 0..1 travel
  towelBlur: number;
  steam: boolean;
};

/** Mixer + basin + drops. Drop hangs from the spout tip at (784, 897). */
const Mixer: React.FC<{st: VillaState}> = ({st}) => {
  const f = st.freeze ?? st.f;
  const tipX = 784;
  const tipY = 895;
  const basinY = 922;
  // current drop: forms after the previous impact, swells, falls 3 frames before its impact
  const next = st.impacts.find((i) => i >= f - 0.0001);
  const prev = [...st.impacts].reverse().find((i) => i < f);
  const drops: React.ReactNode[] = [];
  if (next !== undefined) {
    const release = next - 3;
    if (f < release) {
      const born = prev !== undefined ? prev + 4 : release - 90;
      const g = Math.max(0, Math.min(1, (f - born) / Math.max(1, release - born)));
      const r = 1.4 + 4.4 * Math.pow(g, 0.7);
      const jig = 0.06 * Math.sin(f * 0.9) * g;
      drops.push(<Drop key="hang" x={tipX} y={tipY + r * 0.95} r={r} stretch={1 + 0.25 * g + jig} />);
    } else {
      const t = (f - release) / 3;
      const y = tipY + 4.5 + (basinY - tipY - 4) * t * t;
      drops.push(<Drop key="fall" x={tipX} y={y} r={5} stretch={1.35} />);
    }
  }
  // ripples and crowns from past impacts
  const rings = st.impacts
    .filter((i) => f >= i && f < i + 34)
    .map((i) => {
      const t = (f - i) / 34;
      const crown = f - i < 9;
      return (
        <g key={i}>
          <ellipse cx={tipX} cy={basinY + 1} rx={3 + 40 * t} ry={0.8 + 6.5 * t} fill="none" stroke="#FFFFFF" strokeWidth={0.9 * (1 - t)} opacity={0.9 * (1 - t)} />
          <ellipse cx={tipX} cy={basinY + 1} rx={1 + 26 * t} ry={0.4 + 4.2 * t} fill="none" stroke="#BFE3EE" strokeWidth={0.6 * (1 - t)} opacity={0.8 * (1 - t)} />
          {crown
            ? Array.from({length: 6}, (_, k) => {
                const ct = (f - i) / 9;
                const ang = Math.PI + (k / 5) * Math.PI;
                const dx = Math.cos(ang) * 9 * ct;
                const dy = -Math.sin(ang) * -1 * 0 - 9 * Math.sin(ct * Math.PI) * (0.6 + 0.4 * rand(k + i));
                return <circle key={k} cx={tipX + dx} cy={basinY + dy} r={0.9 * (1 - ct * 0.6)} fill="#E8F7FC" />;
              })
            : null}
        </g>
      );
    });
  return (
    <g>
      {/* counter */}
      <rect x={676} y={938} width={208} height={13} fill="#F4EFE7" />
      <path d="M690 942 C 720 946, 760 940, 800 945 S 850 941, 880 946" stroke="#C9C1B4" strokeWidth={0.6} fill="none" opacity={0.6} />
      <rect x={676} y={950} width={208} height={2} fill="#C9C0B2" />
      {/* soft cast shadow of the mixer on the tiles (sun from the high window, right) */}
      <path d="M800 878 C 790 876, 778 880, 772 892 L 770 940 L 796 940 L 798 884 Z" fill="#6B5236" opacity={0.16} filter="url(#soft3)" transform="translate(-14 4)" />
      {/* mixer body */}
      <rect x={805} y={876} width={13} height={64} rx={2} fill="url(#chromeV)" />
      <rect x={801} y={934} width={21} height={5} rx={2} fill="url(#chromeH)" />
      {/* lever */}
      <path d="M809 872 L 834 864 L 835 868 L 812 878 Z" fill="url(#chromeH)" />
      <rect x={803} y={870} width={17} height={8} rx={3} fill="url(#chromeV)" />
      {/* spout: arcs forward-left over the bowl */}
      <path d="M806 882 C 796 880, 788 882, 786 890 L 786 894 L 781.5 894 L 781.5 889 C 783 877, 795 874, 806 876 Z" fill="url(#chromeH)" />
      <path d="M781.5 894 L 786 894 L 786 895.4 L 781.5 895.4 Z" fill="#6B737B" />
      {/* gold sun rim on the spout lip and body edge */}
      <path d="M782.5 888 C 784 879, 794 876.5, 804 877" stroke="#FFC67E" strokeWidth={0.8} fill="none" opacity={0.95} />
      <rect x={816.4} y={878} width={1.2} height={58} fill="#FFC67E" opacity={0.8} />
      {/* soft reflection of the mixer on the counter */}
      <rect x={805} y={939} width={13} height={10} fill="#AEB6BD" opacity={0.18} />
      {/* vessel basin */}
      <path d="M742 922 C 744 934, 758 940, 790 940 C 822 940, 836 934, 838 922 Z" fill="url(#porcelain)" />
      <ellipse cx={790} cy={922} rx={48} ry={8} fill="#FBFAF7" />
      <ellipse cx={790} cy={922.8} rx={44} ry={6.4} fill="#D9E6EA" />
      <ellipse cx={790} cy={923.4} rx={38} ry={4.6} fill="#C8DCE2" opacity={0.7} />
      <ellipse cx={800} cy={921.6} rx={18} ry={1.6} fill="#FFFFFF" opacity={0.55} />
      {rings}
      {drops}
    </g>
  );
};

/** The whole section. Children are drawn on top inside the same camera (notes, checks, hand). */
export const VillaWorld: React.FC<{st: VillaState; children?: React.ReactNode}> = ({st, children}) => {
  const {f} = st;
  const pg = st.pipeGlow;
  const pipePath = 'M720 612 H 958 V 1000';
  const hotPath = 'M720 622 H 970 V 990';
  return (
    <g>
      {/* ground and sand-stone boundary */}
      <rect x={-2000} y={1500} width={5080} height={1400} fill="url(#groundG)" />
      <path d="M-2000 1530 H 3080" stroke="#C59E6C" strokeWidth={2} opacity={0.6} />
      {Array.from({length: 40}, (_, i) => (
        <ellipse key={i} cx={-200 + rand(i) * 1500} cy={1540 + rand(i * 3) * 360} rx={6 + rand(i * 5) * 14} ry={1.4} fill="#B98E5C" opacity={0.35} />
      ))}

      {/* ===== building envelope (cut) ===== */}
      <rect x={110} y={560} width={900} height={970} fill={PAL.poche} />

      {/* parapet elevation behind the roof */}
      <rect x={130} y={600} width={860} height={40} fill="#E6D5B8" />
      {Array.from({length: 22}, (_, i) => (
        <path key={i} d={`M${130 + i * 39.1} 600 l 19.5 -22 l 19.5 22 Z`} fill="#DCC8A6" />
      ))}
      <rect x={130} y={634} width={860} height={6} fill="#CDB794" />

      {/* roof: water tank */}
      <rect x={812} y={515} width={118} height={125} fill="url(#tankG)" />
      <ellipse cx={871} cy={515} rx={59} ry={10} fill="#ECE8E2" />
      <ellipse cx={871} cy={515} rx={20} ry={4} fill="#CFCAC1" />
      {[548, 585, 618].map((y) => (
        <rect key={y} x={812} y={y} width={118} height={3} fill="#BDB7AD" opacity={0.6} />
      ))}
      <rect x={826} y={636} width={90} height={4} fill="#9F9688" />
      {/* roof: water heater tank (horizontal), on a stand. Water side only: inlet, outlet, valves */}
      <rect x={576} y={622} width={8} height={18} fill="#8B8172" />
      <rect x={700} y={622} width={8} height={18} fill="#8B8172" />
      <rect x={560} y={574} width={160} height={52} rx={26} fill="url(#heaterG)" />
      <rect x={566} y={580} width={148} height={6} rx={3} fill="#FFFFFF" opacity={0.8} />
      <ellipse cx={714} cy={600} rx={7} ry={25} fill="#D6D1C8" />
      {/* roof slab, floor slab, foundation (cut poché with light edge) */}
      <rect x={110} y={640} width={900} height={32} fill={PAL.poche} />
      <rect x={110} y={640} width={900} height={3} fill={PAL.pocheLight} />
      <rect x={110} y={1060} width={900} height={30} fill={PAL.poche} />
      <rect x={110} y={1060} width={900} height={3} fill={PAL.pocheLight} />
      <rect x={110} y={1500} width={900} height={30} fill="#9A8363" />

      {/* ===== upper floor: bedroom ===== */}
      <rect x={130} y={672} width={430} height={388} fill="url(#wallUp)" />
      <Cornice x={130} w={430} y={672} />
      {/* window with dusk outside */}
      <rect x={196} y={772} width={140} height={160} fill="#8A7468" />
      <rect x={202} y={778} width={128} height={148} fill="url(#skyG)" />
      <path d="M210 926 Q 240 860 262 840 M262 840 q -30 -6 -46 8 M262 840 q 22 -18 46 -10 M262 840 q -6 -26 -26 -36 M262 840 q 18 -2 30 16" stroke="#4A3A5E" strokeWidth={3} fill="none" />
      <rect x={264} y={778} width={4} height={148} fill="#8A7468" />
      <path d="M188 770 C 200 820, 196 880, 186 940 L 214 940 C 210 880, 214 820, 212 770 Z" fill="#CDB89A" />
      <path d="M344 770 C 332 820, 336 880, 346 940 L 318 940 C 322 880, 318 820, 320 770 Z" fill="#C4AE8F" />
      {/* bed */}
      <rect x={300} y={872} width={232} height={96} rx={10} fill="#B39A7C" />
      <rect x={308} y={880} width={216} height={80} rx={8} fill="#C2AA8B" />
      <rect x={286} y={958} width={262} height={70} rx={6} fill="#F4EEE4" />
      <rect x={286} y={1000} width={262} height={28} rx={4} fill="#E6DDCF" />
      <rect x={318} y={936} width={80} height={30} rx={12} fill="#FBF7F0" />
      <rect x={430} y={936} width={80} height={30} rx={12} fill="#FBF7F0" />
      <rect x={286} y={1028} width={262} height={26} fill="#8A5A3B" />
      <rect x={232} y={986} width={46} height={68} fill="url(#woodG)" />
      {/* rug */}
      <rect x={160} y={1052} width={380} height={8} fill="#9C2F25" opacity={0.8} />

      {/* partition bedroom|bathroom */}
      <rect x={560} y={672} width={15} height={388} fill={PAL.poche} />

      {/* ===== upper floor: bathroom ===== */}
      <rect x={575} y={672} width={415} height={388} fill="url(#tileG)" />
      <rect x={575} y={672} width={415} height={388} fill="url(#bathTiles)" />
      <Cornice x={575} w={415} y={672} />
      {/* high window, sunset light */}
      <rect x={880} y={706} width={82} height={62} fill="#8A7468" />
      <rect x={885} y={711} width={72} height={52} fill="url(#skyG)" />
      <rect x={885} y={711} width={72} height={52} fill="url(#mashrabiya)" opacity={0.55} />
      <polygon points="885,768 957,768 870,1040 640,1040" fill="url(#lightWedge)" opacity={0.8} />
      {/* door with handle */}
      <rect x={588} y={796} width={74} height={244} fill="#7A5236" />
      <rect x={592} y={800} width={66} height={240} fill="url(#woodG)" />
      <rect x={600} y={814} width={50} height={96} fill="none" stroke="#6E4A31" strokeWidth={2} />
      <rect x={600} y={926} width={50} height={100} fill="none" stroke="#6E4A31" strokeWidth={2} />
      <rect x={638} y={906} width={20} height={5} rx={2} fill="url(#brassG)" />
      <circle cx={652} cy={908} r={4} fill="url(#brassG)" />
      {/* mirror */}
      <rect x={688} y={698} width={184} height={166} rx={8} fill="#B8A27E" />
      <rect x={693} y={703} width={174} height={156} rx={6} fill="url(#mirrorG)" />
      <path d="M712 703 L 760 703 L 704 859 L 693 859 L 693 760 Z" fill="#FFFFFF" opacity={0.16} />
      <path d="M800 703 L 818 703 L 762 859 L 744 859 Z" fill="#FFFFFF" opacity={0.12} />
      {/* reflection of the dusk window in the mirror */}
      {/* vanity cabinet */}
      <rect x={690} y={952} width={180} height={88} fill="url(#woodG)" />
      {Array.from({length: 9}, (_, i) => (
        <path key={i} d={`M690 ${962 + i * 9} C 730 ${960 + i * 9 + (i % 3)}, 800 ${964 + i * 9}, 870 ${961 + i * 9}`} stroke="#6E4A31" strokeWidth={0.5} fill="none" opacity={0.35} />
      ))}
      <rect x={696} y={958} width={82} height={76} fill="none" stroke="#6E4A31" strokeWidth={1.6} />
      <rect x={782} y={958} width={82} height={76} fill="none" stroke="#6E4A31" strokeWidth={1.6} />
      <rect x={770} y={988} width={3} height={16} fill="url(#brassG)" />
      <rect x={787} y={988} width={3} height={16} fill="url(#brassG)" />
      <Mixer st={st} />
      {/* towel on a ring (foreground occluder in the close-up) */}
      <g filter={st.towelBlur > 0.5 ? 'url(#soft3)' : undefined} opacity={1}>
        <circle cx={676} cy={892} r={9} fill="none" stroke="url(#chromeH)" strokeWidth={2.4} />
        <path d="M666 898 C 664 930, 668 960, 664 990 L 690 990 C 686 960, 690 930, 688 898 Z" fill="#F3EBDD" />
        <path d="M666 978 L 690 978" stroke="#9C2F25" strokeWidth={3} />
        <path d="M672 900 C 672 930, 674 960, 672 988" stroke="#E2D6C3" strokeWidth={2} fill="none" />
      </g>
      {/* WC + shattaf */}
      <rect x={918} y={938} width={56} height={36} rx={6} fill="url(#porcelain)" />
      <path d="M906 990 C 906 976, 918 972, 946 972 C 974 972, 986 976, 986 990 C 984 1012, 970 1026, 958 1032 L 958 1040 L 934 1040 L 934 1032 C 922 1026, 908 1012, 906 990 Z" fill="url(#porcelain)" />
      <rect x={906} y={986} width={80} height={6} rx={3} fill="#F7F4EF" />
      <rect x={956} y={930} width={12} height={10} rx={2} fill="url(#chromeV)" />
      <path d="M962 940 C 964 980, 940 990, 930 1004" stroke="#B5BDC4" strokeWidth={2.4} fill="none" />
      <rect x={958} y={918} width={8} height={16} rx={3} fill="url(#chromeV)" />
      <rect x={575} y={1040} width={415} height={20} fill="#CDBB9E" />
      {/* pipes from tank to heater and down into the bathroom */}
      <path d="M871 640 V 652 H 760 V 612 H 720" stroke="url(#steelG)" strokeWidth={6.5} fill="none" />
      <path d={pipePath} stroke="#8FA3B5" strokeWidth={6.5} fill="none" strokeLinejoin="round" />
      <path d={hotPath} stroke="#C27A4A" strokeWidth={6.5} fill="none" strokeLinejoin="round" />
      {/* valves (cold: blue wheel, hot: red wheel) */}
      <g>
        <rect x={738} y={606} width={10} height={12} fill="#5F6E7B" />
        <rect x={741} y={596} width={4} height={10} fill="#5F6E7B" />
        <ellipse cx={743} cy={595} rx={9} ry={3} fill="#2F6EA8" />
        <rect x={750} y={616} width={10} height={12} fill="#7A5B45" />
        <rect x={753} y={606} width={4} height={10} fill="#7A5B45" />
        <ellipse cx={755} cy={605} rx={9} ry={3} fill="#B83A2A" />
      </g>
      {pg >= 0 ? (
        <g filter="url(#soft3)">
          <path d={pipePath} stroke="#FFB36B" strokeWidth={10} fill="none" strokeDasharray="70 1200" strokeDashoffset={-pg * 640 + 60} opacity={0.85} />
          <path d={hotPath} stroke="#FFD08A" strokeWidth={10} fill="none" strokeDasharray="70 1200" strokeDashoffset={-pg * 640 + 30} opacity={0.75} />
        </g>
      ) : null}

      {/* pipe clamps on the wall */}
      {[720, 800, 880, 960].map((y) => (
        <rect key={y} x={952} y={y} width={24} height={5} rx={2} fill="#9AA6B0" />
      ))}

      {/* ===== ground floor: majlis ===== */}
      <rect x={130} y={1090} width={630} height={410} fill="url(#wallMajlis)" />
      <Cornice x={130} w={630} y={1090} />
      {/* mashrabiya window */}
      <rect x={352} y={1146} width={176} height={196} fill="#5A3C29" />
      <rect x={360} y={1154} width={160} height={180} fill="url(#skyG)" />
      <rect x={360} y={1154} width={160} height={180} fill="url(#mashrabiya)" opacity={0.88} />
      <rect x={436} y={1154} width={8} height={180} fill="#5A3C29" />
      <path d="M352 1146 Q 440 1110 528 1146 Z" fill="#5A3C29" />
      {/* patterned light falling on the floor and cushions */}
      <polygon points="360,1334 520,1334 740,1500 430,1500" fill="url(#lightWedge)" opacity={0.8} />
      <polygon points="360,1334 520,1334 740,1500 430,1500" fill="url(#mashLight)" opacity={0.5} />
      {/* floor cushions (جلسة أرضية) with sadu strip */}
      <rect x={140} y={1384} width={610} height={66} rx={10} fill="#7E2A22" />
      {[150, 270, 390, 510, 630].map((x) => (
        <rect key={x} x={x} y={1390} width={110} height={56} rx={12} fill="#9C3A2E" />
      ))}
      <rect x={140} y={1446} width={610} height={46} rx={6} fill={PAL.cream} />
      <rect x={140} y={1468} width={610} height={12} fill="url(#sadu)" />
      <rect x={140} y={1492} width={610} height={8} fill="#D8C7AA" />
      {/* dallah and finjan tray */}
      <ellipse cx={612} cy={1491} rx={50} ry={6} fill="url(#brassG)" />
      <path d="M592 1488 C 590 1470, 594 1458, 600 1452 L 598 1444 L 612 1440 L 616 1448 C 626 1456, 628 1474, 626 1488 Z" fill="url(#brassG)" />
      <path d="M600 1452 C 588 1450, 580 1446, 572 1436" stroke="#B28E4C" strokeWidth={4} fill="none" strokeLinecap="round" />
      <path d="M624 1458 C 636 1460, 638 1474, 626 1480" stroke="#B28E4C" strokeWidth={3} fill="none" />
      <rect x={638} y={1478} width={9} height={9} rx={2} fill="#F6F1E8" />
      <rect x={650} y={1478} width={9} height={9} rx={2} fill="#F6F1E8" />
      {st.steam
        ? [0, 1].map((k) => {
            const t = ((f + k * 22) % 44) / 44;
            return (
              <path
                key={k}
                d={`M572 ${1432 - t * 40} c ${6 * Math.sin(t * 6 + k)} -10, ${-6 * Math.sin(t * 5)} -18, 0 -28`}
                stroke="#FFFFFF"
                strokeWidth={2.4}
                fill="none"
                strokeLinecap="round"
                opacity={0.5 * Math.sin(t * Math.PI)}
              />
            );
          })
        : null}
      {/* plant */}
      <path d="M716 1440 C 700 1400, 690 1380, 694 1350 M720 1440 C 724 1396, 740 1370, 756 1356 M718 1440 C 712 1400, 716 1376, 722 1340" stroke="#5E7A4A" strokeWidth={5} fill="none" strokeLinecap="round" />
      <rect x={702} y={1440} width={34} height={44} rx={4} fill="#B98E5C" />

      {/* partition majlis|entrance */}
      <rect x={760} y={1090} width={15} height={410} fill={PAL.poche} />
      {/* ===== ground floor: entrance ===== */}
      <rect x={775} y={1090} width={215} height={410} fill="#D8CFC2" />
      <Cornice x={775} w={215} y={1090} />
      {Array.from({length: 8}, (_, i) => (
        <rect key={i} x={775} y={1130 + i * 46} width={215} height={1} fill="#C7BCAD" />
      ))}
      <rect x={812} y={1186} width={146} height={314} fill="#6E4A31" />
      <rect x={818} y={1192} width={134} height={308} fill="url(#woodG)" />
      {[0, 1].map((r) =>
        [0, 1].map((c) => <rect key={`${r}${c}`} x={828 + c * 62} y={1206 + r * 150} width={52} height={130} fill="none" stroke="#6E4A31" strokeWidth={2} />),
      )}
      <rect x={834} y={1348} width={24} height={6} rx={3} fill="url(#brassG)" />
      <rect x={790} y={1488} width={180} height={12} rx={3} fill="#9C2F25" opacity={0.85} />

      {/* ACs: 0,1 bedroom · 2,3 majlis */}
      <SplitAC x={170} y={704} w={150} f={f} open={st.acOpen} mist={st.acMist(0)} dirt={st.acDirt(0)} />
      <SplitAC x={372} y={712} w={150} f={f} open={st.acOpen} mist={st.acMist(1)} dirt={st.acDirt(1)} />
      <SplitAC x={160} y={1124} w={150} f={f} open={st.acOpen} mist={st.acMist(2)} dirt={st.acDirt(2)} />
      <SplitAC x={584} y={1124} w={150} f={f} open={st.acOpen} mist={st.acMist(3)} dirt={st.acDirt(3)} />

      {/* exterior wall faces */}
      <rect x={110} y={560} width={20} height={970} fill="#9A8363" />
      <rect x={990} y={560} width={20} height={970} fill="#9A8363" />
      <rect x={1006} y={560} width={4} height={970} fill="#E7A86A" opacity={0.55} />
      {children}
    </g>
  );
};

/** Full world: sky layer at parallax 0.35, building at 1. */
export const VillaShot: React.FC<{cam: Cam; st: VillaState; children?: React.ReactNode; over?: React.ReactNode}> = ({cam, st, children, over}) => (
  <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', inset: 0}}>
    <Defs />
    <g transform={layerTransform(cam, 0.35)}>
      <SkyLayer f={st.f} />
    </g>
    <g transform={layerTransform(cam, 1)}>
      <VillaWorld st={st}>{children}</VillaWorld>
    </g>
    {over}
  </svg>
);
