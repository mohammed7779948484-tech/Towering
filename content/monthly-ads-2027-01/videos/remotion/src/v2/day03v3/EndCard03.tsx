import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {C, FONT} from '../../lib/brand';
import {lerp, pop, springIn, HOUSE} from '../lib/motion';
import {Grain} from '../lib/fx';

/** Thumbnail box inside the WhatsApp pill: the customer's photo lands here (Day03v3 flies it in). */
export const THUMB = {cx: 352, cy: 1106, w: 64, h: 114};
const PILL = {left: 252, top: 1042, w: 576, h: 128};

/**
 * Day 03 end card, its own build (not the day 01/09 card): the CTA comes first while the voice still
 * talks, the photo has already landed in the pill, the pill opens on the reply sound, and the mark
 * arrives on the logo sting. The block sits on the optical centre (345-1464 px). No price.
 * Frames are film frames (the parent Sequence is offset back to 0).
 */
export const EndCard03: React.FC<{start: number; received: number; sting: number; thumb: React.ReactNode; phone?: string}> = ({start, received, sting, thumb, phone = '053 996 3335'}) => {
  const f = useCurrentFrame();
  const bg = lerp(f, [start, start + 12], [0, 1], HOUSE);
  const cta = springIn(f, start + 12, 30);
  const thumbOn = f >= start + 13;
  const open = lerp(f, [received - 1, received + 9], [0, 1], (t) => 1 - Math.pow(1 - t, 3));
  const num = springIn(f, received + 4, 30);
  const markAt = sting - 4;
  const mark = springIn(f, markAt, 30, 200, 0.7);
  const markO = lerp(f, [markAt, markAt + 6], [0, 1]);
  const markBlur = lerp(f, [markAt, markAt + 7], [10, 0]);
  const wm = springIn(f, sting + 4, 30);
  const small = (d: number) => springIn(f, sting + 10 + d, 30);
  const visit = pop(f, sting + 22);
  const logoH = 250;
  const logoW = (294 / 420) * logoH;
  // the pill grows rightwards out of the thumbnail
  const thumbBox = {left: THUMB.cx - THUMB.w / 2 - 10, top: THUMB.cy - THUMB.h / 2 - 7, w: THUMB.w + 20, h: THUMB.h + 14};
  const pl = lerp(open, [0, 1], [thumbBox.left, PILL.left]);
  const pt = lerp(open, [0, 1], [thumbBox.top, PILL.top]);
  const pw = lerp(open, [0, 1], [thumbBox.w, PILL.w]);
  const ph = lerp(open, [0, 1], [thumbBox.h, PILL.h]);
  return (
    <AbsoluteFill style={{opacity: bg}}>
      <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.navy} 0%, #11304F 100%)`}} />
      {/* mark, on the sting */}
      <div style={{position: 'absolute', left: 540 - logoW / 2, top: 470 - logoH / 2, width: logoW, height: logoH, opacity: markO, filter: `blur(${markBlur}px)`, translate: `0px ${(1 - mark) * 24}px`, scale: `${1.06 - 0.06 * mark}`}}>
        {['bar-1', 'bar-2', 'bars-left', 'bars-right', 'swoosh'].map((p) => (
          <Img key={p} src={staticFile(`v2/brand/${p}.png`)} style={{position: 'absolute', inset: 0, width: logoW, height: logoH}} />
        ))}
      </div>
      <Img src={staticFile('v2/brand/wordmark-white.png')} style={{position: 'absolute', left: 540 - 250, top: 640, width: 500, opacity: wm, translate: `0px ${(1 - wm) * 16}px`}} />
      <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, right: 60, top: 682, textAlign: 'center', fontFamily: FONT, fontWeight: 600, fontSize: 36, color: 'rgba(255,255,255,0.82)', opacity: wm}}>
        تاورينج ستراكشر
      </div>
      {/* own CTA (talks around L5, does not read it back) */}
      <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, right: 60, top: 768, textAlign: 'center', fontFamily: FONT, fontWeight: 700, fontSize: 88, lineHeight: 1.22, color: C.white, opacity: cta, translate: `0px ${(1 - cta) * 24}px`}}>
        صورة من جوالك…
        <br />
        <span style={{color: C.orange}}>ونرتّب زيارتك</span>
      </div>
      {/* the pill: thumbnail first, it opens on the reply sound */}
      {thumbOn ? (
        <>
          <div style={{position: 'absolute', left: pl, top: pt, width: pw, height: ph, borderRadius: 999, background: open > 0 ? C.orange : 'rgba(255,255,255,0.16)', boxShadow: '0 14px 30px rgba(0,0,0,0.22)'}} />
          <div style={{position: 'absolute', left: THUMB.cx - THUMB.w / 2, top: THUMB.cy - THUMB.h / 2, width: THUMB.w, height: THUMB.h, borderRadius: 12, overflow: 'hidden', boxShadow: '0 0 0 3px rgba(255,255,255,0.9)'}}>{thumb}</div>
          <div dir="ltr" style={{position: 'absolute', left: 408, top: PILL.top, height: PILL.h, display: 'flex', alignItems: 'center', fontFamily: FONT, fontWeight: 700, fontSize: 60, color: C.white, lineHeight: 1, opacity: num * open, translate: `${(1 - num) * -16}px 0px`}}>
            {phone}
          </div>
        </>
      ) : null}
      <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, right: 60, top: 1206, textAlign: 'center', fontFamily: FONT, color: C.white, lineHeight: 1.35}}>
        <div style={{fontSize: 52, fontWeight: 700, opacity: small(0), translate: `0px ${(1 - small(0)) * 16}px`}}>داخل مدينة الرياض</div>
        <div style={{fontSize: 42, fontWeight: 500, color: 'rgba(255,255,255,0.9)', opacity: small(5), translate: `0px ${(1 - small(5)) * 16}px`}}>عربي وEnglish</div>
      </div>
      <div style={{position: 'absolute', top: 1380, left: 60, right: 60, display: 'flex', justifyContent: 'center', opacity: Math.min(1, visit * 1.5)}}>
        <div dir="rtl" lang="ar" style={{height: 80, padding: '0 36px', borderRadius: 40, border: `4px solid ${C.orange}`, color: C.white, fontFamily: FONT, fontWeight: 700, fontSize: 44, lineHeight: '72px', scale: `${0.86 + 0.14 * Math.min(1.1, visit)}`}}>
          زيارة الشتاء
        </div>
      </div>
      <Grain opacity={0.05} />
    </AbsoluteFill>
  );
};
