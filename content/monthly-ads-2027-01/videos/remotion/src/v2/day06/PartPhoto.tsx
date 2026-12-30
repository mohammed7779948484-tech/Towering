import React from 'react';

/*
 * The "photo" the technician sends in the chat: a new mixer cartridge standing on a white
 * counter by the mixer's foot. Drawn (no real shot of a cartridge exists), framed like a phone photo: shallow focus,
 * warm white balance, grain. It sits inside the chat that is labelled «محادثة توضيحية».
 */
export const PartPhoto: React.FC<{w: number; h: number}> = ({w, h}) => (
  <svg width={w} height={h} viewBox="0 0 420 315" preserveAspectRatio="xMidYMid slice" style={{display: 'block'}}>
    <defs>
      <linearGradient id="pp-bg" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#D9CDBD" />
        <stop offset="0.6" stopColor="#B3A593" />
        <stop offset="1" stopColor="#7E7264" />
      </linearGradient>
      <filter id="pp-bokeh" x="-50%" y="-50%" width="200%" height="200%">
        <feGaussianBlur stdDeviation="9" />
      </filter>
      <filter id="pp-sh" x="-50%" y="-50%" width="200%" height="200%">
        <feGaussianBlur stdDeviation="6" />
      </filter>
      <filter id="pp-grain">
        <feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="6" />
        <feColorMatrix type="saturate" values="0" />
        <feComponentTransfer>
          <feFuncA type="linear" slope="0.18" />
        </feComponentTransfer>
      </filter>
      <linearGradient id="pp-palm" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#3D66CF" />
        <stop offset="1" stopColor="#1A347A" />
      </linearGradient>
      <linearGradient id="pp-knit" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#F3F1EC" />
        <stop offset="1" stopColor="#BDB8AE" />
      </linearGradient>
      <linearGradient id="pp-body" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#8C9196" />
        <stop offset="0.25" stopColor="#F4F5F6" />
        <stop offset="0.45" stopColor="#D4D7DA" />
        <stop offset="0.8" stopColor="#8A8F95" />
        <stop offset="1" stopColor="#5A5F66" />
      </linearGradient>
      <linearGradient id="pp-bodyv" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#9DA2A8" />
        <stop offset="0.18" stopColor="#F6F7F8" />
        <stop offset="0.45" stopColor="#D6D9DC" />
        <stop offset="0.85" stopColor="#8E939A" />
        <stop offset="1" stopColor="#61666D" />
      </linearGradient>
      <linearGradient id="pp-brassv" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#6E5326" />
        <stop offset="0.25" stopColor="#F0D08A" />
        <stop offset="0.5" stopColor="#B98E44" />
        <stop offset="1" stopColor="#4A3512" />
      </linearGradient>
      <linearGradient id="pp-brass" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#6E5326" />
        <stop offset="0.3" stopColor="#F0D08A" />
        <stop offset="0.55" stopColor="#B98E44" />
        <stop offset="1" stopColor="#5A4118" />
      </linearGradient>
    </defs>
    <rect width={420} height={315} fill="url(#pp-bg)" />
    {/* out-of-focus bathroom behind: a white tile edge, a chrome glint */}
    <rect x={-20} y={30} width={460} height={40} fill="#F2EEE8" opacity={0.6} filter="url(#pp-bokeh)" />
    <circle cx={350} cy={60} r={22} fill="#FFFFFF" opacity={0.7} filter="url(#pp-bokeh)" />
    <circle cx={60} cy={90} r={14} fill="#FFFFFF" opacity={0.45} filter="url(#pp-bokeh)" />
    {/* white marble counter, the out-of-focus mixer foot behind */}
    <path d="M 0 150 L 420 132 L 420 315 L 0 315 Z" fill="#EEEAE4" />
    <path d="M 20 260 C 120 230, 200 250, 330 214" stroke="#B9B2A8" strokeWidth={2} opacity={0.6} fill="none" />
    <path d="M 220 300 C 280 280, 330 290, 410 262" stroke="#C4BDB2" strokeWidth={1.5} opacity={0.6} fill="none" />
    <g filter="url(#pp-bokeh)" opacity={0.85}>
      <rect x={300} y={20} width={60} height={130} fill="#9EA5AE" />
      <rect x={312} y={20} width={10} height={130} fill="#FFFFFF" />
      <ellipse cx={330} cy={148} rx={48} ry={9} fill="#C9CED4" />
    </g>
    {/* the new cartridge, standing on the counter */}
    <g transform="translate(168 238)">
      <ellipse cx={8} cy={4} rx={98} ry={20} fill="#3A332B" opacity={0.45} filter="url(#pp-sh)" />
      {/* base */}
      <path d="M -74 -10 L 74 -10 L 74 0 A 74 15 0 0 1 -74 0 Z" fill="#3B3F46" />
      <rect x={-76} y={-22} width={152} height={13} fill="#14161A" />
      {/* body */}
      <rect x={-70} y={-110} width={140} height={90} fill="url(#pp-bodyv)" />
      <path d="M -70 -22 A 70 13 0 0 0 70 -22" fill="none" stroke="#6E737A" strokeWidth={1.5} />
      {[-38, 0, 38].map((x) => (
        <rect key={x} x={x - 7} y={-76} width={14} height={22} rx={3} fill="#555B63" opacity={0.8} />
      ))}
      <ellipse cx={0} cy={-110} rx={70} ry={14} fill="#E7E9EC" />
      {/* brass collar */}
      <rect x={-40} y={-140} width={80} height={30} fill="url(#pp-brassv)" />
      <ellipse cx={0} cy={-110} rx={40} ry={8} fill="#7A5B26" />
      <ellipse cx={0} cy={-140} rx={40} ry={8} fill="#F3D58F" />
      {/* splined stem */}
      <rect x={-17} y={-196} width={34} height={56} fill="url(#pp-brassv)" />
      {[-12, -6, 0, 6, 12].map((x) => (
        <rect key={x} x={x - 0.8} y={-196} width={1.6} height={40} fill="#5A4118" opacity={0.7} />
      ))}
      <ellipse cx={0} cy={-196} rx={17} ry={4} fill="#F7DDA0" />
      <rect x={-56} y={-104} width={8} height={78} fill="#FFFFFF" opacity={0.7} />
    </g>
    <rect width={420} height={315} filter="url(#pp-grain)" />
    <rect width={420} height={315} fill="#FFB060" opacity={0.06} />
  </svg>
);
