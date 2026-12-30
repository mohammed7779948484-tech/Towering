import React from 'react';
import {Img, staticFile} from 'remotion';
import {C, FONT} from '../../lib/brand';
import {lerp, pop, springIn} from '../lib/motion';

/* Screen-space phone held in one hand (white thobe cuff). Phone box: x 280-910, y 600-1960, tilted. */
export const PHONE = {x: 280, y: 600, w: 630, h: 1360, r: 70, bezel: 15, tilt: -3};
export const SCREEN = {w: PHONE.w - PHONE.bezel * 2, h: PHONE.h - PHONE.bezel * 2};

const skin = '#C68B63';
const skinShade = '#A66D4A';

/** Palm and sleeve behind the phone. */
export const HandBack: React.FC = () => (
  <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
    <defs>
      <linearGradient id="thobe" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#FFFFFF" />
        <stop offset="1" stopColor="#E4E0D8" />
      </linearGradient>
    </defs>
    {/* palm behind the lower phone */}
    <path d="M330 1980 C 320 1820, 360 1700, 470 1640 C 600 1580, 800 1590, 900 1660 C 960 1720, 980 1850, 990 1980 Z" fill={skinShade} />
    {/* sleeve and cuff from the bottom-right */}
    <path d="M760 1990 C 800 1860, 900 1790, 1100 1760 L 1120 1990 Z" fill="url(#thobe)" />
    <path d="M780 1990 C 820 1880, 905 1815, 1100 1790" stroke="#D6D1C7" strokeWidth={6} fill="none" />
    <circle cx={905} cy={1880} r={9} fill="#E9E5DD" stroke="#CFC9BD" strokeWidth={2} />
  </svg>
);

const Finger: React.FC<{x: number; y: number; len: number; w: number; rot: number; id: string}> = ({x, y, len, w, rot, id}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot})`}>
    <defs>
      <linearGradient id={`fg-${id}`} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#E0A97F" />
        <stop offset="0.55" stopColor={skin} />
        <stop offset="1" stopColor={skinShade} />
      </linearGradient>
    </defs>
    {/* cast shadow on the glass */}
    <path d={`M${-10} ${w * 0.5} H ${len - w * 0.45} a ${w * 0.5} ${w * 0.5} 0 0 0 0 ${-w * 0.02}`} stroke="#2A1608" strokeWidth={w * 0.5} opacity={0.18} transform="translate(8 12)" strokeLinecap="round" />
    <path d={`M-30 0 H ${len - w * 0.5} A ${w * 0.5} ${w * 0.5} 0 0 1 ${len - w * 0.5} ${w} H -30 Z`} fill={`url(#fg-${id})`} />
    {/* knuckle crease and nail */}
    <path d={`M${len * 0.42} ${w * 0.18} q 5 ${w * 0.32} 0 ${w * 0.64}`} stroke={skinShade} strokeWidth={2.2} fill="none" opacity={0.7} />
    <rect x={len - w * 0.86} y={w * 0.16} width={w * 0.56} height={w * 0.46} rx={w * 0.2} fill="#EBC3A4" />
    <rect x={len - w * 0.8} y={w * 0.2} width={w * 0.2} height={w * 0.12} rx={w * 0.06} fill="#FFFFFF" opacity={0.35} />
  </g>
);

/** Fingertips over the left edge and the thumb over the right edge, in front of the phone. */
export const HandFront: React.FC = () => (
  <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
    <defs>
      <linearGradient id="thumbG" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#E0A97F" />
        <stop offset="0.6" stopColor={skin} />
        <stop offset="1" stopColor={skinShade} />
      </linearGradient>
    </defs>
    <Finger id="a" x={232} y={1574} len={96} w={62} rot={-8} />
    <Finger id="b" x={226} y={1660} len={104} w={66} rot={-3} />
    <Finger id="c" x={228} y={1752} len={92} w={64} rot={4} />
    {/* thumb */}
    <path d="M1030 1990 C 1000 1860, 962 1740, 918 1640 C 898 1596, 874 1560, 852 1552 C 832 1546, 822 1566, 830 1590 C 846 1640, 870 1720, 880 1800 C 890 1880, 900 1950, 906 1990 Z" fill="url(#thumbG)" />
    <path d="M834 1580 C 828 1560, 846 1548, 862 1560 C 872 1570, 872 1592, 860 1600 C 848 1604, 838 1596, 834 1580 Z" fill="#EBC3A4" />
    <path d="M884 1700 q 20 -6 34 4" stroke={skinShade} strokeWidth={2.4} fill="none" opacity={0.6} />
    <path d="M940 1720 C 960 1800, 980 1900, 990 1990" stroke={skinShade} strokeWidth={14} fill="none" opacity={0.3} />
  </svg>
);

/** The phone body; children render inside the screen in screen-local px. */
export const PhoneBody: React.FC<{children: React.ReactNode; light?: number}> = ({children, light = 0}) => (
  <div
    style={{
      position: 'absolute',
      left: PHONE.x,
      top: PHONE.y,
      width: PHONE.w,
      height: PHONE.h,
      borderRadius: PHONE.r,
      background: 'linear-gradient(135deg, #2A2F36 0%, #12161B 60%, #2B3138 100%)',
      boxShadow: '0 40px 90px rgba(40,20,8,0.45), inset 0 0 0 2px #444C55',
      rotate: `${PHONE.tilt}deg`,
    }}
  >
    <div
      style={{
        position: 'absolute',
        left: PHONE.bezel,
        top: PHONE.bezel,
        width: SCREEN.w,
        height: SCREEN.h,
        borderRadius: PHONE.r - PHONE.bezel,
        overflow: 'hidden',
        background: '#EFE6D8',
      }}
    >
      {children}
      {/* glass sheen + the gold window light across the glass */}
      <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(115deg, rgba(255,255,255,0.10) 0%, rgba(255,255,255,0) 32%, rgba(255,214,150,0.10) 70%, rgba(255,255,255,0) 100%)', opacity: 1 + light}} />
      <div style={{position: 'absolute', left: SCREEN.w / 2 - 70, top: 18, width: 140, height: 38, borderRadius: 20, background: '#0B0D10'}} />
    </div>
  </div>
);

export const ChatHeader: React.FC = () => (
  <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 214, background: C.navy}}>
    <div dir="rtl" lang="ar" style={{position: 'absolute', top: 70, right: 34, left: 34, display: 'flex', alignItems: 'center', gap: 22}}>
      <div style={{width: 104, height: 104, borderRadius: 52, background: '#FFFFFF', display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none'}}>
        <Img src={staticFile('brand/towering-monogram-color.png')} style={{height: 78}} />
      </div>
      <div style={{fontFamily: FONT, color: '#FFFFFF', lineHeight: 1.25}}>
        <div style={{fontSize: 44, fontWeight: 700}}>تاورينج ستراكشر</div>
        <div style={{fontSize: 30, fontWeight: 500, opacity: 0.8}}>محادثة توضيحية</div>
      </div>
    </div>
  </div>
);

const Ticks: React.FC<{orange: number}> = ({orange}) => (
  <svg width={46} height={26} viewBox="0 0 46 26" style={{flex: 'none'}}>
    {[0, 13].map((dx) => (
      <path key={dx} d={`M${4 + dx} 14 L ${11 + dx} 21 L ${26 + dx} 5`} fill="none" stroke={orange > 0.5 ? C.orange : '#8D96A0'} strokeWidth={3.6} strokeLinecap="round" strokeLinejoin="round" />
    ))}
  </svg>
);

export type Msg = {
  at: number;
  side: 'out' | 'in';
  text?: string;
  photo?: React.ReactNode;
  /** estimated rendered height, used only to make the stack glide instead of jump */
  est: number;
  seal?: number;
  ticksOrange?: number;
};

/** Bubbles stacked from the bottom of the chat area; each new one pushes the stack up smoothly. */
export const ChatStack: React.FC<{msgs: Msg[]; f: number; bottom: number}> = ({msgs, f, bottom}) => (
  <div dir="rtl" lang="ar" style={{position: 'absolute', left: 0, right: 0, bottom, display: 'flex', flexDirection: 'column', justifyContent: 'flex-end', gap: 0}}>
    {msgs.map((m, i) => {
      const p = springIn(f, m.at, 30, 200, 0.7);
      if (p <= 0) return null;
      const b = pop(f, m.at);
      return (
        <div key={i} style={{maxHeight: m.est * 1.15 * p + 1, overflow: p < 0.999 ? 'hidden' : 'visible', display: 'flex', justifyContent: m.side === 'out' ? 'flex-end' : 'flex-start', padding: '0 26px'}}>
          <div
            style={{
              marginTop: 20,
              maxWidth: 470,
              background: m.side === 'out' ? '#FCE3D6' : '#FFFFFF',
              borderRadius: 30,
              borderTopLeftRadius: m.side === 'out' ? 8 : 30,
              borderTopRightRadius: m.side === 'in' ? 8 : 30,
              padding: m.photo ? '12px 12px 14px' : '16px 26px 12px',
              fontFamily: FONT,
              fontSize: 48,
              fontWeight: 600,
              lineHeight: 1.32,
              color: C.ink,
              boxShadow: '0 4px 10px rgba(60,40,20,0.12)',
              scale: `${0.86 + 0.14 * Math.min(1, b)}`,
              transformOrigin: m.side === 'out' ? 'left bottom' : 'right bottom',
            }}
          >
            {m.photo ? <div style={{borderRadius: 22, overflow: 'hidden', marginBottom: m.text ? 10 : 0}}>{m.photo}</div> : null}
            {m.text ? <div style={{padding: m.photo ? '0 12px' : 0, whiteSpace: 'pre-line'}}>{m.text}</div> : null}
            <div style={{display: 'flex', justifyContent: 'flex-start', alignItems: 'center', gap: 10, marginTop: 2, direction: 'ltr', paddingLeft: m.photo ? 10 : 0}}>
              {m.side === 'out' ? <Ticks orange={m.ticksOrange === undefined ? 0 : f >= m.ticksOrange ? 1 : 0} /> : null}
              {m.seal !== undefined && f >= m.seal ? (
                <svg width={44} height={44} viewBox="0 0 44 44" style={{scale: `${Math.max(0, pop(f, m.seal))}`}}>
                  <circle cx={22} cy={22} r={19} fill={C.orange} />
                  <path d="M13 22.5 L 19.5 29 L 31 15" fill="none" stroke="#FFFFFF" strokeWidth={4.4} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={30} strokeDashoffset={30 * (1 - lerp(f, [m.seal + 2, m.seal + 9], [0, 1]))} />
                </svg>
              ) : null}
            </div>
          </div>
        </div>
      );
    })}
  </div>
);

export const ComposeBar: React.FC<{top: number; sendPop?: number; f: number}> = ({top, sendPop, f}) => {
  const s = sendPop === undefined ? 0 : pop(f, sendPop);
  const glow = sendPop === undefined ? 0 : lerp(f, [sendPop, sendPop + 4, sendPop + 14], [0, 1, 0]);
  return (
    <div style={{position: 'absolute', left: 20, right: 20, top, height: 104, display: 'flex', alignItems: 'center', gap: 16, direction: 'ltr'}}>
      <div style={{width: 96, height: 96, borderRadius: 48, background: C.orange, flex: 'none', display: 'flex', alignItems: 'center', justifyContent: 'center', scale: `${1 + 0.18 * glow}`, boxShadow: `0 0 0 ${glow * 16}px rgba(219,82,36,${0.25 * glow})`}}>
        <svg width={46} height={46} viewBox="0 0 46 46" style={{rotate: `${-12 * s}deg`}}>
          <path d="M6 22 L 40 8 L 28 40 L 22 26 Z" fill="#FFFFFF" />
        </svg>
      </div>
      <div style={{flex: 1, height: 88, borderRadius: 44, background: '#FFFFFF', boxShadow: '0 2px 6px rgba(60,40,20,0.1)'}} />
    </div>
  );
};
