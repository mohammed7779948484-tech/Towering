import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../../lib/brand';
import {lerp, pop, springIn} from '../lib/motion';
import {Grain} from '../lib/fx';
import {VoiceBody} from './Phone06';

/** Generic speech-bubble glyph (not the WhatsApp logo). */
const ChatGlyph: React.FC<{size: number}> = ({size}) => (
  <svg width={size} height={size} viewBox="0 0 56 56" style={{flex: 'none'}}>
    <path d="M28 6 C14.7 6 5 15.2 5 27 c0 4.6 1.5 8.8 4.1 12.2 L6.5 50 l11.3-3.6 C20.9 47.9 24.4 48.7 28 48.7 c13.3 0 23-9.2 23-21 S41.3 6 28 6 Z" fill="none" stroke="#fff" strokeWidth={4.5} strokeLinejoin="round" />
    <path d="M19 24 h18 M19 32 h12" stroke="#fff" strokeWidth={4.5} strokeLinecap="round" />
  </svg>
);

/**
 * Day 06 v3 end card (block lowered to the optical centre, a voice-note bubble under the CTA, no scene label):
 * Day 06 end card: the day-01 v4 system (EndCardV4) with the «زيارة الشتاء» pill (no price) and the day's CTA.
 * Day 01 v4 end card. Flat navy (no glow). The logo sting builds only from the complete mark: all five
 * pieces stacked as one image fade up from soft focus and settle together, so no lone arc, bar
 * or shard is ever on screen; then the wordmark, one static CTA line, the WhatsApp pill and two lines.
 */
export const EndCard06: React.FC<{phone?: string}> = ({phone = '053 996 3335'}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const mark = springIn(f, 0, fps, 200, 0.7);
  const markO = lerp(f, [0, 6], [0, 1]);
  const markBlur = lerp(f, [0, 7], [10, 0]);
  const wm = springIn(f, 8, fps);
  const cta = springIn(f, 14, fps);
  const pill = pop(f, 20, fps);
  const small = (d: number) => springIn(f, 26 + d, fps);
  const breathe = 1 + 0.025 * (0.5 - 0.5 * Math.cos((Math.max(0, f - 44) / 30) * Math.PI * 2)) * lerp(f, [44, 50], [0, 1]);
  const logoH = 260;
  const logoW = (294 / 420) * logoH;
  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.navy} 0%, #11304F 100%)`}}>
      <div
        style={{
          position: 'absolute',
          left: 540 - logoW / 2,
          top: 470 - logoH / 2,
          width: logoW,
          height: logoH,
          opacity: markO,
          filter: `blur(${markBlur}px)`,
          translate: `0px ${(1 - mark) * 30}px`,
          scale: `${1.08 - 0.08 * mark}`,
        }}
      >
        {['bar-1', 'bar-2', 'bars-left', 'bars-right', 'swoosh'].map((p) => (
          <Img key={p} src={staticFile(`v2/brand/${p}.png`)} style={{position: 'absolute', inset: 0, width: logoW, height: logoH}} />
        ))}
      </div>
      <Img src={staticFile('v2/brand/wordmark-white.png')} style={{position: 'absolute', left: 540 - 270, top: 618, width: 540, opacity: wm, translate: `0px ${(1 - wm) * 20}px`}} />
      <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, right: 150, top: 660, textAlign: 'center', paddingLeft: 90, fontFamily: FONT, fontWeight: 600, fontSize: 40, color: 'rgba(255,255,255,0.86)', opacity: wm, translate: `0px ${(1 - wm) * 20}px`}}>
        تاورينج ستراكشر
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 736, display: 'flex', justifyContent: 'center', opacity: cta, translate: `0px ${(1 - cta) * 20}px`}}>
        <div dir="rtl" lang="ar" style={{height: 64, padding: '0 30px', borderRadius: 32, border: '3px solid rgba(255,255,255,0.55)', fontFamily: FONT, fontWeight: 600, fontSize: 40, lineHeight: '58px', color: C.white}}>زيارة الشتاء</div>
      </div>
      <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, right: 60, top: 812, textAlign: 'center', fontFamily: FONT, fontWeight: 700, fontSize: 78, lineHeight: 1.3, color: C.white, opacity: cta, translate: `0px ${(1 - cta) * 26}px`}}>
        أرسل صوت التنقيط <span style={{color: C.orange}}>واتساب</span>
      </div>
      {/* the thing to send: a voice note whose waveform carries the two drips */}
      <div style={{position: 'absolute', left: 0, right: 0, top: 944, display: 'flex', justifyContent: 'center', opacity: small(-6), translate: `0px ${(1 - small(-6)) * 18}px`}}>
        <div style={{height: 104, padding: '0 34px', borderRadius: 52, background: '#5E2B17', display: 'flex', alignItems: 'center', boxShadow: '0 10px 24px rgba(0,0,0,0.25)'}}>
          <VoiceBody spikes={[9, 19]} dur="0:07" k={1.1} bars={26} hot />
        </div>
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 1088, display: 'flex', justifyContent: 'center'}}>
        <div style={{height: 108, padding: '0 48px', borderRadius: 999, background: C.orange, display: 'flex', alignItems: 'center', gap: 22, scale: `${Math.max(0, pill) * breathe}`, opacity: Math.min(1, pill * 1.5), boxShadow: '0 14px 30px rgba(0,0,0,0.22)'}}>
          <ChatGlyph size={58} />
          <span dir="ltr" style={{fontFamily: FONT, fontWeight: 700, fontSize: 60, color: C.white, lineHeight: 1}}>
            {phone}
          </span>
        </div>
      </div>
      <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, right: 60, top: 1236, textAlign: 'center', fontFamily: FONT, color: C.white, lineHeight: 1.35}}>
        <div style={{fontSize: 52, fontWeight: 700, opacity: small(0), translate: `0px ${(1 - small(0)) * 18}px`}}>داخل مدينة الرياض</div>
        <div style={{fontSize: 42, fontWeight: 500, color: 'rgba(255,255,255,0.9)', opacity: small(5), translate: `0px ${(1 - small(5)) * 18}px`}}>نرد عربي وEnglish</div>
      </div>
      <Grain opacity={0.05} />
    </AbsoluteFill>
  );
};
