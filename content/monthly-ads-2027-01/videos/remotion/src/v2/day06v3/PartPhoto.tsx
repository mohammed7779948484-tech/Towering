import React from 'react';
import {Cartridge} from './Mixer';

/*
 * The "photo" the technician sends in the chat, drawn like a quick phone shot taken at the basin with the
 * flash on: a gloved palm (white knit, blue coating) holds the old cartridge, crusted with limescale and with
 * a nicked base seal; the new one stands on a folded hand towel beside it. Hard flash falloff, a slightly
 * tilted horizon, a little hand shake, sensor noise. It sits inside the chat labelled «محادثة توضيحية».
 */
export const PartPhoto: React.FC<{w: number; h: number}> = ({w, h}) => (
  <svg width={w} height={h} viewBox="0 0 420 315" preserveAspectRatio="xMidYMid slice" style={{display: 'block'}}>
    <defs>
      <radialGradient id="pp-flash" cx="0.5" cy="0.45" r="0.75">
        <stop offset="0" stopColor="#FFFFFF" stopOpacity={0.35} />
        <stop offset="0.5" stopColor="#FFFFFF" stopOpacity={0.05} />
        <stop offset="1" stopColor="#000000" stopOpacity={0.45} />
      </radialGradient>
      <linearGradient id="pp-counter" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#CFC8BE" />
        <stop offset="1" stopColor="#8F877C" />
      </linearGradient>
      <linearGradient id="pp-wall" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#5E5A55" />
        <stop offset="0.6" stopColor="#7C766E" />
        <stop offset="1" stopColor="#4C4843" />
      </linearGradient>
      <linearGradient id="pp-towel" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#E9E4DA" />
        <stop offset="1" stopColor="#B9B2A6" />
      </linearGradient>
      <linearGradient id="pp-knit" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#F4F2ED" />
        <stop offset="0.7" stopColor="#CFCBC2" />
        <stop offset="1" stopColor="#9E998F" />
      </linearGradient>
      <linearGradient id="pp-coat" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#3C63C6" />
        <stop offset="1" stopColor="#1C3478" />
      </linearGradient>
      <filter id="pp-bokeh" x="-50%" y="-50%" width="200%" height="200%">
        <feGaussianBlur stdDeviation="7" />
      </filter>
      <filter id="pp-sh" x="-50%" y="-50%" width="200%" height="200%">
        <feGaussianBlur stdDeviation="5" />
      </filter>
      <filter id="pp-shake" x="-5%" y="-5%" width="110%" height="110%">
        <feGaussianBlur stdDeviation="0.9 0.4" />
      </filter>
      <filter id="pp-noise">
        <feTurbulence type="fractalNoise" baseFrequency="1.3" numOctaves="2" seed="9" />
        <feColorMatrix type="saturate" values="0" />
        <feComponentTransfer>
          <feFuncA type="linear" slope="0.22" />
        </feComponentTransfer>
      </filter>
      <pattern id="pp-terry" width={6} height={6} patternUnits="userSpaceOnUse">
        <circle cx={3} cy={3} r={1.4} fill="#8F887C" opacity={0.35} />
      </pattern>
      <pattern id="pp-knitp" width={6} height={6} patternUnits="userSpaceOnUse">
        <path d="M0 3 Q1.5 0 3 3 T6 3" stroke="#8B867C" strokeOpacity={0.35} strokeWidth={1} fill="none" />
      </pattern>
    </defs>
    <g transform="rotate(-3 210 158)" filter="url(#pp-shake)">
      {/* tiled wall behind, out of focus, and the counter */}
      <rect x={-40} y={-40} width={500} height={190} fill="url(#pp-wall)" />
      <g filter="url(#pp-bokeh)" opacity={0.4}>
        <rect x={150} y={-40} width={4} height={190} fill="#3A3733" />
        <rect x={-40} y={70} width={500} height={4} fill="#3A3733" />
        {/* the open mixer body, far behind */}
        <rect x={322} y={30} width={46} height={120} fill="#A8ADB4" />
        <rect x={330} y={30} width={8} height={120} fill="#F4F6F8" />
        <ellipse cx={345} cy={30} rx={23} ry={5} fill="#22252A" />
      </g>
      <path d="M -40 150 L 460 140 L 460 360 L -40 360 Z" fill="url(#pp-counter)" />
      <path d="M -40 150 L 460 140" stroke="#ECE7DF" strokeWidth={3} opacity={0.7} />
      {/* water marks on the counter */}
      <ellipse cx={120} cy={290} rx={40} ry={8} fill="#FFFFFF" opacity={0.18} />
      <ellipse cx={300} cy={300} rx={22} ry={5} fill="#FFFFFF" opacity={0.15} />
      {/* folded hand towel with the new cartridge standing on it */}
      <path d="M 238 198 L 402 190 L 412 248 L 244 258 Z" fill="url(#pp-towel)" />
      <path d="M 238 198 L 402 190 L 412 248 L 244 258 Z" fill="url(#pp-terry)" />
      <path d="M 244 258 L 412 248 L 412 262 L 246 272 Z" fill="#A49C90" />
      <path d="M 250 230 L 405 222" stroke="#CFC8BC" strokeWidth={2} />
      <ellipse cx={330} cy={232} rx={34} ry={7} fill="#3A332B" opacity={0.4} filter="url(#pp-sh)" />
      <g transform="translate(326 230) scale(0.62)">
        <Cartridge worn={false} warm={0.4} />
      </g>
      {/* the gloved hand, palm up (white knit back and cuff, blue nitrile coating on the palm side), the old
          cartridge lying across it */}
      {/* knit cuff and wrist from the lower left */}
      <path d="M -30 360 L -30 300 C 0 286, 30 284, 56 292 L 88 360 Z" fill="url(#pp-knit)" />
      <path d="M -30 360 L -30 300 C 0 286, 30 284, 56 292 L 88 360 Z" fill="url(#pp-knitp)" />
      {[0, 1, 2, 3].map((i) => (
        <path key={i} d={`M ${-30 + i * 4} ${312 + i * 9} C ${4 + i * 4} ${298 + i * 9}, ${34 + i * 4} ${298 + i * 9}, ${62 + i * 6} ${306 + i * 9}`} stroke="#A7A196" strokeWidth={1.6} fill="none" opacity={0.6} />
      ))}
      {/* contact shadow of the hand on the counter */}
      <ellipse cx={150} cy={300} rx={130} ry={22} fill="#3A332B" opacity={0.35} filter="url(#pp-sh)" />
      {/* fingers, slightly curled, coated; drawn under the palm */}
      {[
        [150, 214, 196, 166, 15],
        [176, 222, 230, 176, 14],
        [196, 236, 254, 196, 13],
        [210, 254, 266, 226, 11],
      ].map(([x0, y0, x1, y1, r], i) => (
        <g key={i}>
          <path d={`M ${x0} ${y0} L ${x1} ${y1}`} stroke="#1C3478" strokeWidth={r * 2 + 3} strokeLinecap="round" />
          <path d={`M ${x0} ${y0} L ${x1} ${y1}`} stroke="url(#pp-coat)" strokeWidth={r * 2} strokeLinecap="round" />
          <path d={`M ${x0 + (x1 - x0) * 0.55 - 6} ${y0 + (y1 - y0) * 0.55 - 4} l 12 8`} stroke="#14275C" strokeWidth={1.6} opacity={0.7} />
          <path d={`M ${x0 + (x1 - x0) * 0.2} ${y0 + (y1 - y0) * 0.2 - r * 0.5} L ${x1 - 4} ${y1 - r * 0.5}`} stroke="#7FA0E8" strokeWidth={2} opacity={0.45} strokeLinecap="round" />
        </g>
      ))}
      {/* palm (coated) */}
      <path d="M 40 300 C 34 262, 70 222, 130 208 C 178 198, 222 222, 226 256 C 230 286, 196 304, 150 310 C 100 316, 46 316, 40 300 Z" fill="url(#pp-coat)" />
      <path d="M 70 244 C 110 226, 170 220, 214 236" stroke="#7FA0E8" strokeWidth={3} opacity={0.35} fill="none" />
      {/* palm creases and grime on the coating */}
      <path d="M 92 286 C 120 266, 160 258, 196 262" stroke="#122352" strokeWidth={2} opacity={0.7} fill="none" />
      <path d="M 110 300 C 128 284, 150 278, 172 282" stroke="#122352" strokeWidth={1.6} opacity={0.55} fill="none" />
      <ellipse cx={176} cy={290} rx={14} ry={5} fill="#6B6255" opacity={0.35} />
      {/* thumb across the lower edge */}
      <path d="M 200 300 C 230 300, 262 292, 282 278" stroke="#1C3478" strokeWidth={33} strokeLinecap="round" fill="none" />
      <path d="M 200 300 C 230 300, 262 292, 282 278" stroke="url(#pp-coat)" strokeWidth={30} strokeLinecap="round" fill="none" />
      {/* the old cartridge lying across the palm, its stem toward the fingers */}
      <ellipse cx={138} cy={262} rx={76} ry={12} fill="#0E1A3C" opacity={0.55} filter="url(#pp-sh)" />
      <g transform="translate(66 262) rotate(70) scale(0.62)">
        <Cartridge worn warm={0.4} />
      </g>
      {/* a few drops of water on the glove */}
      <circle cx={98} cy={292} r={3} fill="#FFFFFF" opacity={0.75} />
      <circle cx={206} cy={272} r={2.2} fill="#FFFFFF" opacity={0.65} />
    </g>
    <rect width={420} height={315} fill="url(#pp-flash)" />
    <rect width={420} height={315} filter="url(#pp-noise)" />
    <rect width={420} height={315} fill="#FFB060" opacity={0.05} />
  </svg>
);
