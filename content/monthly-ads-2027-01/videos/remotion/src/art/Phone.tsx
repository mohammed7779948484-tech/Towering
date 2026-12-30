import React from 'react';
import {Img, staticFile, useCurrentFrame} from 'remotion';
import {C, FONT} from '../lib/brand';
import {rise} from '../lib/anim';

/**
 * A flat phone with a chat-app screen in brand colours (WhatsApp-style layout, not WhatsApp's look or logo).
 * Text inside is real HTML, so Arabic shapes exactly as in Chrome.
 */
export const Phone: React.FC<{
  width?: number;
  height?: number;
  title?: string;
  label?: string;
  bottom?: boolean;
  children: React.ReactNode;
  style?: React.CSSProperties;
}> = ({width = 600, height = 1060, title = 'تاورينج ستراكشر', label, bottom = false, children, style}) => (
  <div
    style={{
      width,
      height,
      borderRadius: 72,
      background: C.deep,
      padding: 18,
      boxSizing: 'border-box',
      boxShadow: '0 30px 80px rgba(0,0,0,0.35)',
      ...style,
    }}
  >
    <div
      dir="rtl"
      lang="ar"
      style={{
        width: '100%',
        height: '100%',
        borderRadius: 56,
        background: C.mist,
        overflow: 'hidden',
        display: 'flex',
        flexDirection: 'column',
        fontFamily: FONT,
      }}
    >
      <div style={{background: C.navy, padding: '46px 30px 22px', display: 'flex', alignItems: 'center', gap: 18}}>
        <div style={{width: 74, height: 74, borderRadius: 37, background: C.white, display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none'}}>
          <Img src={staticFile('brand/towering-monogram-color.png')} style={{height: 54}} />
        </div>
        <div style={{display: 'flex', flexDirection: 'column'}}>
          <div style={{color: C.white, fontWeight: 700, fontSize: 36, lineHeight: 1.3}}>{title}</div>
          {label ? <div style={{color: C.orangeSoft, fontWeight: 500, fontSize: 26, lineHeight: 1.3}}>{label}</div> : null}
        </div>
      </div>
      <div style={{flex: 1, minHeight: 0, overflow: 'hidden', padding: '26px 24px', display: 'flex', flexDirection: 'column', justifyContent: bottom ? 'flex-end' : 'flex-start', gap: 18}}>{children}</div>
    </div>
  </div>
);

/**
 * One chat bubble. side 'them' = Towering (left in RTL), 'me' = the phone's owner (right in RTL).
 * Pops in at `start` (frame local to the enclosing Sequence).
 */
export const Bubble: React.FC<{side: 'them' | 'me'; start: number; children: React.ReactNode; maxWidth?: number}> = ({
  side,
  start,
  children,
  maxWidth = 470,
}) => {
  const frame = useCurrentFrame();
  const p = rise(frame, start, 10);
  if (frame < start) return null;
  const me = side === 'me';
  return (
    <div style={{display: 'flex', flex: 'none', justifyContent: me ? 'flex-start' : 'flex-end'}}>
      <div
        style={{
          maxWidth,
          background: me ? '#DCE7F2' : C.white,
          borderRadius: 26,
          borderTopRightRadius: me ? 6 : 26,
          borderTopLeftRadius: me ? 26 : 6,
          padding: '14px 20px 16px',
          color: C.ink,
          fontSize: 34,
          fontWeight: 500,
          lineHeight: 1.45,
          boxShadow: '0 4px 12px rgba(12,36,64,0.10)',
          opacity: p,
          translate: `0px ${(1 - p) * 30}px`,
          scale: `${0.94 + 0.06 * p}`,
        }}
      >
        {children}
      </div>
    </div>
  );
};

/** Flat thumbnail scenes used as "photos" in the mock report. All drawn, nothing photographed. */
export const Thumb: React.FC<{kind: 'tap' | 'filter' | 'valve' | 'door'; w?: number}> = ({kind, w = 420}) => {
  const h = Math.round(w * 0.56);
  return (
    <svg width={w} height={h} viewBox="0 0 420 236" style={{display: 'block', borderRadius: 18}}>
      <rect width={420} height={236} fill={kind === 'filter' ? '#DDE7F1' : '#E7EDF3'} />
      {kind === 'tap' ? (
        <g>
          <rect x={250} y={70} width={110} height={52} rx={20} fill={C.navy} />
          <rect x={290} y={30} width={20} height={50} rx={10} fill={C.orange} transform="rotate(-10 300 70)" />
          <path d="M256 92 H150 Q124 92 124 118 V140" fill="none" stroke={C.navy} strokeWidth={26} strokeLinecap="round" />
          <ellipse cx={150} cy={210} rx={120} ry={18} fill="#C9D4DF" />
        </g>
      ) : null}
      {kind === 'filter' ? (
        <g>
          <rect x={60} y={40} width={300} height={156} rx={14} fill={C.white} stroke={C.navy} strokeWidth={5} />
          {Array.from({length: 9}, (_, i) => (
            <line key={i} x1={80 + i * 32} y1={50} x2={80 + i * 32} y2={186} stroke={C.navy} strokeWidth={2} opacity={0.3} />
          ))}
          {Array.from({length: 4}, (_, i) => (
            <line key={`h${i}`} x1={68} y1={70 + i * 32} x2={352} y2={70 + i * 32} stroke={C.navy} strokeWidth={2} opacity={0.3} />
          ))}
        </g>
      ) : null}
      {kind === 'valve' ? (
        <g>
          <rect x={250} y={10} width={130} height={226} rx={30} fill={C.white} stroke="#C9D4DF" strokeWidth={4} />
          <path d="M250 170 H120 V236" fill="none" stroke={C.navy} strokeWidth={20} strokeLinecap="round" />
          <rect x={150} y={150} width={56} height={40} rx={8} fill={C.soft} />
          <rect x={168} y={120} width={20} height={34} rx={6} fill={C.orange} />
          <circle cx={120} cy={222} r={9} fill="#8FB4D9" />
        </g>
      ) : null}
      {kind === 'door' ? (
        <g>
          <rect x={130} y={10} width={180} height={226} rx={6} fill={C.white} stroke={C.navy} strokeWidth={6} />
          <rect x={250} y={120} width={44} height={12} rx={6} fill={C.orange} />
        </g>
      ) : null}
    </svg>
  );
};
