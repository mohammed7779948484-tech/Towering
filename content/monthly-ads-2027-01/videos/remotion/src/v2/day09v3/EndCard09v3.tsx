import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../../lib/brand';
import {lerp, pop, springIn} from '../lib/motion';
import {Grain} from '../lib/fx';

/** Generic speech-bubble glyph (not the WhatsApp logo). */
const ChatGlyph: React.FC<{size: number}> = ({size}) => (
  <svg width={size} height={size} viewBox="0 0 56 56" style={{flex: 'none'}}>
    <path d="M28 6 C14.7 6 5 15.2 5 27 c0 4.6 1.5 8.8 4.1 12.2 L6.5 50 l11.3-3.6 C20.9 47.9 24.4 48.7 28 48.7 c13.3 0 23-9.2 23-21 S41.3 6 28 6 Z" fill="none" stroke="#fff" strokeWidth={4.5} strokeLinejoin="round" />
    <path d="M19 24 h18 M19 32 h12" stroke="#fff" strokeWidth={4.5} strokeLinecap="round" />
  </svg>
);

/**
 * Day 09 v3 end card: the family look (flat navy, complete logo, orange WhatsApp pill) with this film's own line
 * «محتار؟ اسألنا بصورة» (answers L5 «فيه شي محيّرك…؟ صوّره، وأرسله لنا واتساب» without repeating it), and the
 * whole block dropped to the optical centre of the safe area (critic: lower half was empty).
 */
export const EndCard09v3: React.FC<{phone?: string}> = ({phone = '053 996 3335'}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const mark = springIn(f, 0, fps, 200, 0.7);
  const markO = lerp(f, [0, 6], [0, 1]);
  const markBlur = lerp(f, [0, 7], [10, 0]);
  const wm = springIn(f, 8, fps);
  const cta = springIn(f, 14, fps);
  const hot = lerp(f, [22, 30], [0, 1]);
  const pill = pop(f, 22, fps);
  const small = (d: number) => springIn(f, 28 + d, fps);
  const breathe = 1 + 0.025 * (0.5 - 0.5 * Math.cos((Math.max(0, f - 46) / 30) * Math.PI * 2)) * lerp(f, [46, 52], [0, 1]);
  const Y = 110; // block offset vs day 01's card
  const logoH = 280;
  const logoW = (294 / 420) * logoH;
  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.navy} 0%, #11304F 100%)`}}>
      <div style={{position: 'absolute', left: 540 - logoW / 2, top: 440 + Y - logoH / 2, width: logoW, height: logoH, opacity: markO, filter: `blur(${markBlur}px)`, translate: `0px ${(1 - mark) * 30}px`, scale: `${1.08 - 0.08 * mark}`}}>
        {['bar-1', 'bar-2', 'bars-left', 'bars-right', 'swoosh'].map((p) => (
          <Img key={p} src={staticFile(`v2/brand/${p}.png`)} style={{position: 'absolute', inset: 0, width: logoW, height: logoH}} />
        ))}
      </div>
      <Img src={staticFile('v2/brand/wordmark-white.png')} style={{position: 'absolute', left: 540 - 250, top: 612 + Y, width: 500, opacity: wm, translate: `0px ${(1 - wm) * 20}px`}} />
      <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, right: 60, top: 790 + Y, textAlign: 'center', fontFamily: FONT, fontWeight: 700, fontSize: 88, lineHeight: 1.3, color: C.white, opacity: cta, translate: `0px ${(1 - cta) * 26}px`}}>
        محتار؟ اسألنا{' '}
        <span style={{position: 'relative', display: 'inline-block'}}>
          بصورة
          <span aria-hidden style={{position: 'absolute', inset: 0, color: C.orange, clipPath: `inset(0 0 0 ${(1 - hot) * 100}%)`, whiteSpace: 'nowrap'}}>
            بصورة
          </span>
        </span>
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 960 + Y, display: 'flex', justifyContent: 'center'}}>
        <div style={{height: 108, padding: '0 48px', borderRadius: 999, background: C.orange, display: 'flex', alignItems: 'center', gap: 22, scale: `${Math.max(0, pill) * breathe}`, opacity: Math.min(1, pill * 1.5), boxShadow: '0 14px 30px rgba(0,0,0,0.22)'}}>
          <ChatGlyph size={58} />
          <span dir="ltr" style={{fontFamily: FONT, fontWeight: 700, fontSize: 60, color: C.white, lineHeight: 1}}>
            {phone}
          </span>
        </div>
      </div>
      <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, right: 60, top: 1120 + Y, textAlign: 'center', fontFamily: FONT, color: C.white, lineHeight: 1.35}}>
        <div style={{fontSize: 50, fontWeight: 700, opacity: small(0), translate: `0px ${(1 - small(0)) * 18}px`}}>واتساب · داخل مدينة الرياض</div>
        <div style={{fontSize: 42, fontWeight: 500, color: 'rgba(255,255,255,0.9)', opacity: small(5), translate: `0px ${(1 - small(5)) * 18}px`}}>نرد عربي وEnglish</div>
      </div>
      <Grain opacity={0.05} />
    </AbsoluteFill>
  );
};
