import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT, SAFE} from './brand';
import {fall, lerp, rise} from './anim';

type Tone = 'navy' | 'night' | 'mist';

/** Full-bleed background. Decorative bars and arc stay in the margins, not behind text. */
export const Bg: React.FC<{tone?: Tone}> = ({tone = 'navy'}) => {
  const frame = useCurrentFrame();
  const bg =
    tone === 'mist'
      ? `linear-gradient(180deg, ${C.white} 0%, ${C.mist} 100%)`
      : tone === 'night'
        ? `radial-gradient(120% 70% at 70% 10%, ${C.soft} 0%, ${C.deep} 55%, #071729 100%)`
        : `linear-gradient(160deg, ${C.soft} 0%, ${C.navy} 45%, ${C.deep} 100%)`;
  const drift = lerp(frame, [0, 900], [0, -60]);
  return (
    <AbsoluteFill style={{background: bg}}>
      {tone !== 'mist' ? (
        <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
          <g opacity={0.07} fill={C.white} transform={`translate(0 ${drift})`}>
            <rect x={960} y={1380} width={60} height={700} rx={30} />
            <rect x={880} y={1500} width={60} height={600} rx={30} />
          </g>
          <circle cx={-40} cy={1960} r={260} fill="none" stroke={C.orange} strokeWidth={46} opacity={0.85} />
        </svg>
      ) : null}
    </AbsoluteFill>
  );
};

/** The 9:16 safe area. Everything readable goes inside. */
export const Safe: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => (
  <div
    dir="rtl"
    lang="ar"
    style={{
      position: 'absolute',
      top: SAFE.top,
      bottom: SAFE.bottom,
      left: SAFE.left,
      right: SAFE.right,
      fontFamily: FONT,
      display: 'flex',
      flexDirection: 'column',
      ...style,
    }}
  >
    {children}
  </div>
);

/** Crossfade length in frames. Each scene's <Sequence> runs XF frames past the next scene's start,
 *  so the incoming scene fades in over the outgoing one (no dip to an empty frame). */
export const XF = 8;

/** Fades a scene in at its start (crossfade over the scene below). fadeOut is off by default. */
export const Scene: React.FC<{children: React.ReactNode; fadeIn?: boolean; fadeOut?: boolean}> = ({
  children,
  fadeIn = true,
  fadeOut = false,
}) => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const a = fadeIn ? rise(frame, 0, XF) : 1;
  const b = fadeOut ? fall(frame, durationInFrames - XF, XF) : 1;
  return <AbsoluteFill style={{opacity: Math.min(a, b)}}>{children}</AbsoluteFill>;
};

/**
 * Kinetic Arabic line: split on spaces (never on letters, so joining is kept), each word rises in.
 * Wrap a word in *stars* to colour it orange. `start` may be negative so a hook is already on screen at frame 0.
 */
export const Words: React.FC<{
  text: string;
  start?: number;
  stagger?: number;
  size?: number;
  weight?: number;
  color?: string;
  accent?: string;
  align?: 'right' | 'center';
  lineHeight?: number;
  style?: React.CSSProperties;
}> = ({text, start = 0, stagger = 3, size = 92, weight = 700, color = C.white, accent = C.orange, align = 'right', lineHeight = 1.4, style}) => {
  const frame = useCurrentFrame();
  // *stars* may wrap one word or several words in a row.
  let inHot = false;
  const words = text.split(' ').map((w) => {
    const opens = w.startsWith('*');
    const closes = w.endsWith('*') && (w.length > 1 || !opens);
    const hot = inHot || opens;
    if (opens) inHot = true;
    if (closes) inHot = false;
    return {word: w.replace(/^\*/, '').replace(/\*$/, ''), hot};
  });
  return (
    <div
      dir="rtl"
      lang="ar"
      style={{fontFamily: FONT, fontSize: size, fontWeight: weight, color, lineHeight, textAlign: align, ...style}}
    >
      {words.map(({word, hot}, i) => {
        const p = rise(frame, start + i * stagger, 12);
        return (
          <React.Fragment key={i}>
            <span
              style={{
                display: 'inline-block',
                opacity: p,
                translate: `0px ${(1 - p) * 36}px`,
                color: hot ? accent : undefined,
              }}
            >
              {word}
            </span>
            {i < words.length - 1 ? ' ' : null}
          </React.Fragment>
        );
      })}
    </div>
  );
};

export const Pill: React.FC<{text: string; start?: number; bg?: string; color?: string; size?: number}> = ({
  text,
  start = 0,
  bg = C.orange,
  color = C.white,
  size = 40,
}) => {
  const frame = useCurrentFrame();
  const p = rise(frame, start, 10);
  return (
    <div style={{display: 'flex', justifyContent: 'flex-start'}}>
      <div
        dir="rtl"
        style={{
          fontFamily: FONT,
          fontWeight: 600,
          fontSize: size,
          lineHeight: 1.3,
          color,
          background: bg,
          borderRadius: 999,
          padding: '10px 34px 14px',
          opacity: p,
          scale: `${0.9 + 0.1 * p}`,
        }}
      >
        {text}
      </div>
    </div>
  );
};

/** Small round orange check that pops in. */
export const Check: React.FC<{start: number; size?: number}> = ({start, size = 64}) => {
  const frame = useCurrentFrame();
  const p = rise(frame, start, 9);
  return (
    <svg width={size} height={size} viewBox="0 0 64 64" style={{flex: 'none', scale: `${0.4 + 0.6 * p}`, opacity: p}}>
      <circle cx={32} cy={32} r={30} fill={C.orange} />
      <path
        d="M18 33 L28 43 L47 22"
        fill="none"
        stroke={C.white}
        strokeWidth={7}
        strokeLinecap="round"
        strokeLinejoin="round"
        strokeDasharray={50}
        strokeDashoffset={50 * (1 - rise(frame, start + 3, 8))}
      />
    </svg>
  );
};

/** Generic chat-bubble glyph (not the WhatsApp logo). */
export const ChatGlyph: React.FC<{size?: number; color?: string}> = ({size = 56, color = C.white}) => (
  <svg width={size} height={size} viewBox="0 0 56 56" style={{flex: 'none'}}>
    <path
      d="M28 6 C14.7 6 5 15.2 5 27 c0 4.6 1.5 8.8 4.1 12.2 L6.5 50 l11.3-3.6 C20.9 47.9 24.4 48.7 28 48.7 c13.3 0 23-9.2 23-21 S41.3 6 28 6 Z"
      fill="none"
      stroke={color}
      strokeWidth={4.5}
      strokeLinejoin="round"
    />
    <path d="M19 24 h18 M19 32 h12" stroke={color} strokeWidth={4.5} strokeLinecap="round" />
  </svg>
);

/**
 * End card: logo, day-specific kicker, the fixed CTA «أرسل صور الأعطال واتساب», the WhatsApp number,
 * languages line, Riyadh line and the «المشاهد توضيحية» note. No price (R7).
 */
export const EndCard: React.FC<{kicker: string; sub?: string; riyadh?: boolean}> = ({kicker, sub, riyadh = true}) => {
  const frame = useCurrentFrame();
  const logo = rise(frame, 0, 14);
  const pill = rise(frame, 22, 12);
  const pulse = 1 + 0.025 * Math.sin(Math.max(0, frame - 40) / 6);
  return (
    <Scene>
      <Bg tone="navy" />
      <Safe style={{alignItems: 'center', justifyContent: 'center', gap: 0}}>
        <Img
          src={staticFile('brand/towering-logo-on-navy.png')}
          style={{width: 470, opacity: logo, translate: `0px ${(1 - logo) * 30}px`}}
        />
        <div style={{height: 50}} />
        <Words text={kicker} start={8} size={52} weight={600} color={C.orangeSoft} align="center" />
        <div style={{height: 14}} />
        <Words text="أرسل صور الأعطال *واتساب*" start={14} size={88} align="center" lineHeight={1.3} />
        {sub ? (
          <>
            <div style={{height: 8}} />
            <Words text={sub} start={20} size={46} weight={500} color={C.white} align="center" />
          </>
        ) : null}
        <div style={{height: 44}} />
        <div
          style={{
            display: 'flex',
            alignItems: 'center',
            gap: 22,
            background: C.orange,
            borderRadius: 999,
            padding: '18px 46px 20px',
            opacity: pill,
            scale: `${(0.9 + 0.1 * pill) * pulse}`,
          }}
        >
          <ChatGlyph size={60} />
          <span dir="ltr" style={{fontFamily: FONT, fontWeight: 700, fontSize: 66, color: C.white, lineHeight: 1.2}}>
            053 996 3335
          </span>
        </div>
        <div style={{height: 36}} />
        <Words text="نرد عربي وEnglish" start={30} size={44} weight={500} color={C.white} align="center" />
        {riyadh ? (
          <Words text="داخل مدينة الرياض" start={34} size={40} weight={500} color={C.orangeSoft} align="center" />
        ) : null}
        <div style={{height: 70}} />
        <div style={{fontFamily: FONT, fontSize: 30, fontWeight: 500, color: C.white, opacity: 0.7 * rise(frame, 36, 10)}}>
          المشاهد توضيحية
        </div>
      </Safe>
    </Scene>
  );
};

/** Small persistent «المشاهد توضيحية» note at the bottom of the safe area. */
export const IllustrativeNote: React.FC<{dark?: boolean}> = ({dark = true}) => (
  <div
    dir="rtl"
    style={{
      position: 'absolute',
      bottom: SAFE.bottom + 6,
      right: SAFE.right,
      fontFamily: FONT,
      fontSize: 30,
      fontWeight: 500,
      color: dark ? C.white : C.muted,
      opacity: 0.7,
    }}
  >
    المشاهد توضيحية
  </div>
);
