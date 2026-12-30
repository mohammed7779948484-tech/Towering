import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../../lib/brand';
import {lerp, pop, prog, springIn} from './motion';
import {TimedLine, TWord} from './type';
import {Grain} from './fx';

/** Generic speech-bubble glyph (not the WhatsApp logo). */
const ChatGlyph: React.FC<{size: number}> = ({size}) => (
  <svg width={size} height={size} viewBox="0 0 56 56" style={{flex: 'none'}}>
    <path
      d="M28 6 C14.7 6 5 15.2 5 27 c0 4.6 1.5 8.8 4.1 12.2 L6.5 50 l11.3-3.6 C20.9 47.9 24.4 48.7 28 48.7 c13.3 0 23-9.2 23-21 S41.3 6 28 6 Z"
      fill="none"
      stroke="#fff"
      strokeWidth={4.5}
      strokeLinejoin="round"
    />
    <path d="M19 24 h18 M19 32 h12" stroke="#fff" strokeWidth={4.5} strokeLinecap="round" />
  </svg>
);

/**
 * Shared animated end card (bible §10). Frame 0 is the first frame of the card; the film's last
 * move must already have filled the screen with navy. Logo sting: the orange swoosh draws itself
 * (conic reveal around the monogram), tower bars rise from the swoosh, the side arms slide in,
 * then wordmark, CTA, WhatsApp pill and the two small lines. No price, ever (R7).
 */
export const EndCard: React.FC<{cta: TWord[]; glow: string; phone?: string}> = ({cta, glow, phone = '053 996 3335'}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const sw = prog(f, 0, 16);
  const bar = (d: number) => springIn(f, 9 + d, fps, 14, 0.7);
  const arms = springIn(f, 14, fps, 16, 0.7);
  const wm = springIn(f, 20, fps);
  const pill = pop(f, 34, fps);
  const small = (d: number) => springIn(f, 42 + d, fps);
  const breathe = 1 + 0.03 * (0.5 - 0.5 * Math.cos(((Math.max(0, f - 54)) / 30) * Math.PI * 2)) * lerp(f, [54, 60], [0, 1]);
  const glowX = 78 + 4 * Math.sin(f / 40);
  const logoH = 300;
  const logoW = (294 / 420) * logoH;
  const piece = (src: string, style: React.CSSProperties) => (
    <Img src={staticFile(`v2/brand/${src}.png`)} style={{position: 'absolute', inset: 0, width: logoW, height: logoH, ...style}} />
  );
  return (
    <AbsoluteFill style={{background: C.navy}}>
      <AbsoluteFill style={{background: `radial-gradient(95% 60% at ${glowX}% 4%, ${glow} 0%, rgba(20,56,92,0) 75%)`, opacity: 0.32}} />
      <AbsoluteFill style={{background: 'radial-gradient(90% 60% at 50% 110%, rgba(8,24,44,0.55), rgba(8,24,44,0) 70%)'}} />
      {/* monogram, centre x 540, y 470 */}
      <div style={{position: 'absolute', left: 540 - logoW / 2, top: 470 - logoH / 2, width: logoW, height: logoH, overflow: 'hidden', paddingBottom: 0}}>
        {piece('bar-1', {translate: `0px ${(1 - bar(0)) * 260}px`})}
        {piece('bar-2', {translate: `0px ${(1 - bar(3)) * 260}px`})}
        {piece('bars-left', {translate: `${(1 - arms) * -90}px 0px`, opacity: arms})}
        {piece('bars-right', {translate: `${(1 - arms) * 90}px 0px`, opacity: arms})}
      </div>
      <div style={{position: 'absolute', left: 540 - logoW / 2, top: 470 - logoH / 2, width: logoW, height: logoH}}>
        {piece('swoosh', {
          WebkitMaskImage: `conic-gradient(from 300deg at 50% 66%, #000 ${sw * 360}deg, transparent ${sw * 360 + 0.01}deg)`,
          maskImage: `conic-gradient(from 300deg at 50% 66%, #000 ${sw * 360}deg, transparent ${sw * 360 + 0.01}deg)`,
          scale: `${1.25 - 0.25 * sw}`,
        })}
      </div>
      <Img
        src={staticFile('v2/brand/wordmark-white.png')}
        style={{position: 'absolute', left: 540 - 270, top: 652, width: 540, opacity: wm, translate: `0px ${(1 - wm) * 24}px`}}
      />
      <div
        dir="rtl"
        lang="ar"
        style={{position: 'absolute', left: 60, right: 150, top: 694, textAlign: 'center', paddingLeft: 90, fontFamily: FONT, fontWeight: 600, fontSize: 40, color: 'rgba(255,255,255,0.82)', opacity: wm, translate: `0px ${(1 - wm) * 24}px`}}
      >
        تاورينج ستراكشر
      </div>
      <div style={{position: 'absolute', left: 60, right: 60, top: 820}}>
        <TimedLine words={cta} size={84} color={C.white} align="center" />
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 990, display: 'flex', justifyContent: 'center'}}>
        <div
          style={{
            height: 108,
            padding: '0 48px',
            borderRadius: 999,
            background: C.orange,
            display: 'flex',
            alignItems: 'center',
            gap: 22,
            scale: `${Math.max(0, pop(f, 34, fps)) * breathe}`,
            opacity: Math.min(1, pill * 1.5),
            boxShadow: '0 18px 40px rgba(0,0,0,0.25)',
          }}
        >
          <ChatGlyph size={58} />
          <span dir="ltr" style={{fontFamily: FONT, fontWeight: 700, fontSize: 60, color: C.white, lineHeight: 1}}>
            {phone}
          </span>
        </div>
      </div>
      <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, right: 60, top: 1150, textAlign: 'center', fontFamily: FONT, fontWeight: 500, fontSize: 44, color: C.white, lineHeight: 1.3}}>
        <div style={{opacity: small(0), translate: `0px ${(1 - small(0)) * 20}px`}}>نرد عربي وEnglish</div>
        <div style={{opacity: small(5), translate: `0px ${(1 - small(5)) * 20}px`, color: 'rgba(255,255,255,0.78)'}}>داخل مدينة الرياض</div>
      </div>
      <Grain opacity={0.06} />
    </AbsoluteFill>
  );
};
