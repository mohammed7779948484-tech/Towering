import React from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {Audio} from '@remotion/media';
import {C, FONT} from '../../lib/brand';
import tlJson from '../../../public/v2/day-03/timeline.json';
import {makeTimeline, Timeline} from '../lib/timeline';
import {lerp, pop, springIn, dbToGain, HOUSE, SNAP} from '../lib/motion';
import {Grain} from '../lib/fx';
import {RealShot, WbFilter, gradeOf, trimOf} from '../day01v4/Real';
import {Bubble, PhoneScreen} from '../day01v4/PhoneScreen';
import {EndCardV4} from '../day01v4/EndCardV4';
import {SLOTS, CROP} from './shots';
import {FilterArt, FW, FH, InsetDust} from './Filter';
import {DustFall, DustPuff, Motes} from './Dust';

/*
 * Day 03 v2 «فلتر الدفا» - Sat 2 Jan 2027 (winter-visit day). 22.9 s, 687 frames.
 * One idea: summer dust as a drawn layer. It blows out of the real unit on the remote beep, it is the
 * filter itself on «غبرة الصيف», and the real spray (A02) washes it off the real footage and the filter
 * at once on «نغسل». From then on the world is the clean filter. Every cut and pop reads timeline.json;
 * the effects are already placed in the mix (videos/v2/day-03/audio), so the picture lands on them.
 */
const T = makeTimeline(tlJson as unknown as Timeline);
export const DAY03_FRAMES = T.frames; // 687

const A = {
  tadhkur: T.word(1, 'تذكر'), // 70
  filtarah: T.word(1, 'فلتره؟'), // 101
  tarah: T.word(2, 'تراه'), // 130
  ghubra: T.word(2, 'غبرة'), // 158
  bizyara: T.word(3, 'بزيارة'), // 224
  naghsil: T.word(3, 'نغسل'), // 263
  arba: T.word(3, 'أربع'), // 290
  jidariyaEnd: T.word(3, 'جدارية،', 'end'), // 336
  thalath: T.word(4, 'ثلاث'), // 365
  tasleehat: T.word(4, 'تصليحات'), // 376
  wafahs: T.word(4, 'وفحص'), // 416
  sibaka: T.word(4, 'للسباكة'), // 429
  sakhan: T.word(4, 'والسخان.'), // 452
  l4end: T.line(4, 'end'), // 470
  sawwir: T.word(5, 'صوّر'), // 488
  arsilha: T.word(5, 'وأرسلها'), // 544
  whatsapp: T.word(5, 'واتساب.'), // 566
};

/** Sound cues as placed in mix.wav (timeline.json sfx_cues, transient times), in frames. */
const SFX = {
  beep: 2, // 0.05 s remote beep
  panelOpen: 100, // 3.33
  filterSlide: 114, // 3.79
  dustTap: 158, // 5.28
  spray: 261, // 8.70 (onset) .. 339
  panelClose: 342, // 11.41
  tick1: 366, // 12.20
  tick2: 430, // 14.34
  tick3: 453, // 15.10
  shutter: 488, // 16.25
  sent: 547, // 18.23
  received: 591, // 19.69
  sting: 606, // 20.19
};

const CUT = {
  fly: 106, // drawn filter leaves the real unit (slide sound peaks at 114)
  macro: 130, // full-frame filter, on «تراه»
  wash: 228, // A02 inset rises, 4 frames after «بزيارة»
  l4: SFX.panelClose, // 342: the clean filter seats home with the snap
  heater: A.wafahs - 3, // 413
  phone: 472, // after «والسخان» (L4 ends 470)
  end: 603, // end card; logo sting transient (606) lands as the mark fades up
};
const A02_START = 231; // A02 src 0 here, so the visible spray (clip 0.8-3.6 s) spans the hiss (f261-339)

// ======================================================================================
// Type: one static line at a time, never word by word
// ======================================================================================
const Line: React.FC<{
  text: string;
  hot?: string;
  at: number;
  out?: number;
  size?: number;
  top?: number;
  color?: string;
  hotAt?: number;
  shadow?: string;
  weight?: number;
  align?: 'right' | 'center';
}> = ({text, hot, at, out, size = 104, top = 236, color = C.navy, hotAt, shadow, weight = 700, align = 'right'}) => {
  const f = useCurrentFrame();
  const p = at <= 0 ? 1 : springIn(f, at, 30, 200, 0.6);
  const o = out === undefined ? 0 : lerp(f, [out, out + 7], [0, 1]);
  if (p <= 0 || o >= 1) return null;
  const sweep = hot === undefined ? 0 : hotAt === undefined ? 1 : lerp(f, [hotAt, hotAt + 7], [0, 1]);
  const parts = hot ? text.split(hot) : [text];
  return (
    <div
      dir="rtl"
      lang="ar"
      style={{
        position: 'absolute',
        left: 60,
        right: 150,
        top,
        fontFamily: FONT,
        fontWeight: weight,
        fontSize: size,
        lineHeight: 1.3,
        color,
        textAlign: align,
        textShadow: shadow,
        opacity: p * (1 - o),
        translate: `0px ${(1 - p) * 30 - o * 30}px`,
        filter: `blur(${(1 - p) * 6 + o * 4}px)`,
      }}
    >
      {parts[0]}
      {hot ? (
        <span style={{position: 'relative', display: 'inline-block'}}>
          {hot}
          <span aria-hidden style={{position: 'absolute', inset: 0, color: C.orange, clipPath: `inset(0 0 0 ${(1 - sweep) * 100}%)`, whiteSpace: 'nowrap'}}>
            {hot}
          </span>
        </span>
      ) : null}
      {parts[1] ?? null}
    </div>
  );
};

const LIGHT_SHADOW = '0 2px 16px rgba(255,250,240,0.7)';

/** «المشاهد توضيحية» on every frame that carries drawn or composited graphics. */
const Label: React.FC<{to: number}> = ({to}) => {
  const f = useCurrentFrame();
  if (f >= to) return null;
  return (
    <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, top: 1452, padding: '4px 16px 6px', borderRadius: 10, background: 'rgba(15,34,56,0.42)', fontFamily: FONT, fontWeight: 500, fontSize: 30, color: 'rgba(255,255,255,0.92)'}}>
      المشاهد توضيحية
    </div>
  );
};

const Mark: React.FC<{left: number; top: number; h: number; from?: number}> = ({left, top, h, from = 0}) => {
  const f = useCurrentFrame();
  const o = lerp(f, [from, from + 8], [0, 0.92]);
  return <Img src={staticFile('v2/day-01/v4/monogram-white.png')} style={{position: 'absolute', left, top, height: h, opacity: o, filter: 'drop-shadow(0 2px 8px rgba(0,0,0,0.5))'}} />;
};

// ======================================================================================
// The filter world: f106 (leaves the real unit) .. f600, one continuous drawn object
// ======================================================================================
/** Where the filter slot sits on screen in the hook shot (H06 at ~1.58x, top anchored). */
const SLOT = {x0: 100, x1: 900, y0: 880, y1: 1080};

const filterState = (f: number) => {
  // scale of the art (1 = 1350 px wide on a 1080 frame, slightly oversize so drift never shows an edge)
  const s = lerp(f, [CUT.macro, CUT.wash - 6], [1.0, 1.07]) * lerp(f, [CUT.wash - 6, CUT.wash + 18], [1, 0.74], HOUSE);
  // the snap: the clean filter is pushed home and settles
  const seat = f >= CUT.l4 - 2 ? Math.sin(Math.min(1, (f - (CUT.l4 - 2)) / 10) * Math.PI) * Math.exp(-(f - (CUT.l4 - 2)) / 9) : 0;
  const tap = f >= SFX.dustTap ? Math.sin(Math.min(1, (f - SFX.dustTap) / 7) * Math.PI) * Math.exp(-(f - SFX.dustTap) / 8) : 0;
  const blur = lerp(f, [CUT.wash, CUT.wash + 16, CUT.l4, CUT.l4 + 10, CUT.phone, CUT.phone + 10], [0, 6, 6, 9, 9, 14]);
  const wash = lerp(f, [SFX.spray, SFX.spray + 78], [0, 1.18], (t) => 1 - Math.pow(1 - t, 1.6));
  return {s, seat, tap, blur, wash};
};

const FilterWorld: React.FC = () => {
  const f = useCurrentFrame();
  const st = filterState(f);
  const dx = Math.sin(f / 70) * 10 + st.tap * 4;
  const dy = Math.cos(f / 85) * 8 + st.tap * 22 + st.seat * 26;
  const s = st.s * (1 - st.seat * 0.025);
  return (
    <AbsoluteFill style={{background: '#2A2E33', overflow: 'hidden'}}>
      <AbsoluteFill style={{perspective: 1700, filter: st.blur > 0.3 ? `blur(${st.blur.toFixed(1)}px)` : undefined}}>
        <div
          style={{
            position: 'absolute',
            left: (1080 - FW) / 2,
            top: (1920 - FH) / 2,
            width: FW,
            height: FH,
            transform: `translate(${dx}px, ${dy}px) rotateX(20deg) rotateZ(${-3 + st.tap * 0.7}deg) scale(${s * 1.3})`,
            transformOrigin: '50% 45%',
          }}
        >
          <FilterArt id="world" wash={st.wash} />
        </div>
      </AbsoluteFill>
      {/* winter daylight from the window: one warm wedge across the filter, off-white veil in the top band */}
      <AbsoluteFill style={{background: 'linear-gradient(118deg, rgba(255,244,222,0.0) 20%, rgba(255,244,222,0.22) 38%, rgba(255,244,222,0.0) 58%)', mixBlendMode: 'screen'}} />
    </AbsoluteFill>
  );
};

/** Veils over the filter world so type reads, by beat. */
const WorldVeil: React.FC = () => {
  const f = useCurrentFrame();
  const top = lerp(f, [CUT.macro - 6, CUT.macro + 6], [0, 1]);
  const full = lerp(f, [CUT.wash, CUT.wash + 14, CUT.l4, CUT.l4 + 8], [0, 0.1, 0.1, 0.5]);
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(244,241,236,0.92) 0px, rgba(244,241,236,0.75) 380px, rgba(244,241,236,0) 760px)', opacity: top}} />
      <AbsoluteFill style={{background: '#F4F1EC', opacity: full}} />
    </AbsoluteFill>
  );
};

/** f106-130: the drawn filter slides out of the real unit's slot and comes at the lens to fill the frame. */
const FlyOut: React.FC<{children: React.ReactNode}> = ({children}) => {
  const f = useCurrentFrame();
  const p = lerp(f, [CUT.fly + 6, CUT.macro], [0, 1], SNAP);
  const rise = lerp(f, [CUT.fly, CUT.fly + 10], [0, 1], HOUSE);
  const o = lerp(f, [CUT.fly, CUT.fly + 3], [0, 1]);
  const box = {
    l: lerp(p, [0, 1], [SLOT.x0, 0]),
    r: lerp(p, [0, 1], [1080 - SLOT.x1, 0]),
    t: lerp(p, [0, 1], [SLOT.y0 - rise * 70, 0]),
    b: lerp(p, [0, 1], [1920 - SLOT.y1 + rise * 30, 0]),
  };
  const cx = (SLOT.x0 + SLOT.x1) / 2;
  const cy = (SLOT.y0 + SLOT.y1) / 2 - rise * 50;
  const k = lerp(p, [0, 1], [0.34, 1]);
  const mb = Math.sin(p * Math.PI) * 5;
  return (
    <AbsoluteFill style={{opacity: o, clipPath: `inset(${box.t}px ${box.r}px ${box.b}px ${box.l}px round ${lerp(p, [0, 1], [14, 0])}px)`, filter: mb > 0.4 ? `blur(${mb.toFixed(1)}px)` : undefined}}>
      <AbsoluteFill style={{transform: `translate(${(cx - 540) * (1 - p)}px, ${(cy - 960) * (1 - p)}px) scale(${k})`, transformOrigin: '50% 50%'}}>{children}</AbsoluteFill>
      <AbsoluteFill style={{boxShadow: `inset 0 0 0 ${lerp(p, [0, 0.6], [4, 0])}px rgba(255,255,255,0.7)`}} />
    </AbsoluteFill>
  );
};

/** Corner brackets on the real unit's filter slot, on «فلتره» (the panel click). */
const SlotBrackets: React.FC = () => {
  const f = useCurrentFrame();
  const at = A.filtarah - 1;
  if (f < at || f > CUT.fly + 8) return null;
  const p = pop(f, at);
  const o = lerp(f, [CUT.fly + 2, CUT.fly + 8], [1, 0]);
  const L = 54;
  const pad = 18 * (1 - Math.min(1, p));
  const corners = [
    [SLOT.x0 - pad, SLOT.y0 - pad, 1, 1],
    [SLOT.x1 + pad, SLOT.y0 - pad, -1, 1],
    [SLOT.x0 - pad, SLOT.y1 + pad, 1, -1],
    [SLOT.x1 + pad, SLOT.y1 + pad, -1, -1],
  ];
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, opacity: o * Math.min(1, p * 2)}}>
      {corners.map(([x, y, sx, sy], i) => (
        <path key={i} d={`M ${x} ${y + sy * L} L ${x} ${y} L ${x + sx * L} ${y}`} fill="none" stroke={C.orange} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" style={{filter: 'drop-shadow(0 2px 6px rgba(0,0,0,0.35))'}} />
      ))}
    </svg>
  );
};

// ======================================================================================
// Real insets (low-res sources shown at 1.3x, never more)
// ======================================================================================
const Inset: React.FC<{
  slot: (typeof SLOTS)['wash'] | (typeof SLOTS)['heater'];
  crop: {x: number; y: number; w: number; h: number; k: number};
  left: number;
  top: number;
  enter: number;
  exit?: number;
  children?: React.ReactNode;
  push?: number;
}> = ({slot, crop, left, top, enter, exit, children, push = 0.03}) => {
  const f = useCurrentFrame();
  const p = springIn(f, enter, 30, 200, 0.7);
  const e = exit === undefined ? 0 : lerp(f, [exit, exit + 7], [0, 1], (t) => t * t);
  const W = Math.round(crop.w * crop.k);
  const H = Math.round(crop.h * crop.k);
  const z = 1 + push * lerp(f, [enter, enter + 120], [0, 1]);
  return (
    <div
      style={{
        position: 'absolute',
        left,
        top,
        width: W,
        height: H,
        overflow: 'hidden',
        borderRadius: 26,
        boxShadow: '0 30px 70px rgba(20,24,30,0.42), 0 0 0 2px rgba(255,255,255,0.55)',
        opacity: Math.min(1, p * 1.5),
        translate: `0px ${(1 - p) * 90 + e * 1100}px`,
        filter: e > 0.05 ? `blur(${(e * 8).toFixed(1)}px)` : undefined,
      }}
    >
      <WbFilter slot={slot} />
      <div style={{position: 'absolute', inset: 0, scale: `${z}`, transformOrigin: '30% 35%'}}>
        <OffthreadVideo
          src={staticFile(slot.file)}
          muted
          trimBefore={trimOf(slot)}
          style={{position: 'absolute', left: -crop.x * crop.k, top: -crop.y * crop.k, width: 484 * crop.k, height: 860 * crop.k, maxWidth: 'none', filter: gradeOf(slot)}}
        />
      </div>
      {children}
      <Mark left={18} top={H - 74} h={56} from={enter + 6} />
    </div>
  );
};

const WASH = {left: Math.round((1080 - CROP.wash.w * CROP.wash.k) / 2), top: 560};
const HEAT = {left: Math.round((1080 - CROP.heater.w * CROP.heater.k) / 2), top: 640};

const WashInset: React.FC = () => {
  const f = useCurrentFrame();
  const w = Math.round(CROP.wash.w * CROP.wash.k);
  const h = Math.round(CROP.wash.h * CROP.wash.k);
  const wash = lerp(f, [SFX.spray - 2, SFX.spray + 50], [0, 1.25], (t) => 1 - Math.pow(1 - t, 1.4));
  return (
    <Sequence name="real: A02 wash inset (dust film washed off)" from={A02_START} durationInFrames={CUT.l4 + 10 - A02_START} layout="none">
      <Sequence from={-A02_START} layout="none">
        <Inset slot={SLOTS.wash} crop={CROP.wash} left={WASH.left} top={WASH.top} enter={CUT.wash} exit={CUT.l4 - 5}>
          <InsetDust id="a02" w={w} h={h} wash={wash} />
        </Inset>
      </Sequence>
    </Sequence>
  );
};

/** «زيارة الشتاء» outline pill (no price). */
const VisitPill: React.FC<{at: number; out?: number; top?: number; center?: boolean}> = ({at, out, top = 250, center}) => {
  const f = useCurrentFrame();
  const p = pop(f, at);
  const o = out === undefined ? 0 : lerp(f, [out, out + 6], [0, 1]);
  if (p <= 0 || o >= 1) return null;
  return (
    <div style={{position: 'absolute', top, left: 60, right: center ? 60 : 150, display: 'flex', justifyContent: center ? 'center' : 'flex-end', opacity: Math.min(1, p * 1.5) * (1 - o)}}>
      <div dir="rtl" lang="ar" style={{height: 84, padding: '0 38px', borderRadius: 42, border: `4px solid ${C.orange}`, background: center ? 'rgba(20,56,92,0.0)' : 'rgba(255,255,255,0.88)', color: center ? '#FFFFFF' : C.navy, fontFamily: FONT, fontWeight: 700, fontSize: 48, lineHeight: '76px', scale: `${0.85 + 0.15 * Math.min(1.1, p)}`}}>
        زيارة الشتاء
      </div>
    </div>
  );
};

// ======================================================================================
// L4: what else the visit carries (typographic over the clean filter, then the real heater inset)
// ======================================================================================
const PlusMark: React.FC<{at: number; size?: number}> = ({at, size = 70}) => {
  const f = useCurrentFrame();
  const c = Math.max(0, pop(f, at));
  return (
    <svg width={size} height={size} viewBox="0 0 72 72" style={{flex: 'none', overflow: 'visible'}}>
      <g transform={`translate(36 36) scale(${c}) rotate(${(1 - Math.min(1, c)) * -90}) translate(-36 -36)`}>
        <circle cx={36} cy={36} r={33} fill={C.orange} />
        <path d="M36 20 V52 M20 36 H52" stroke="#FFFFFF" strokeWidth={7} strokeLinecap="round" />
      </g>
    </svg>
  );
};

const BlockRepairs: React.FC = () => {
  const f = useCurrentFrame();
  const n = pop(f, SFX.tick1);
  const t1 = springIn(f, SFX.tick1 + 3, 30);
  const t2 = springIn(f, A.tasleehat + 4, 30);
  const out = lerp(f, [CUT.heater - 4, CUT.heater + 6], [0, 1], HOUSE);
  if (f < SFX.tick1 - 1 || out >= 1) return null;
  return (
    <div dir="rtl" lang="ar" style={{position: "absolute", left: 60, right: 150, top: 430, fontFamily: FONT, color: C.navy, opacity: 1 - out, translate: `0px ${-out * 160}px`}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 34}}>
        <div style={{fontSize: 400, fontWeight: 700, lineHeight: 1.05, color: C.orange, scale: `${0.6 + 0.4 * Math.min(1.08, n)}`, opacity: Math.min(1, n * 2), transformOrigin: '70% 60%'}}>٣</div>
        <div style={{fontSize: 92, fontWeight: 700, lineHeight: 1.22, opacity: t1, translate: `${(1 - t1) * -40}px 0px`}}>
          تصليحات
          <br />
          صغيرة
        </div>
      </div>
      <div style={{marginTop: 30, fontSize: 48, fontWeight: 600, color: C.ink, opacity: t2, translate: `0px ${(1 - t2) * 24}px`}}>من القائمة:</div>
      <div style={{marginTop: 6, fontSize: 52, fontWeight: 500, color: C.ink, lineHeight: 1.5, opacity: t2, translate: `0px ${(1 - t2) * 30}px`}}>خلاط · سيفون · شطاف · مقبض باب</div>
    </div>
  );
};

const CheckLines: React.FC = () => {
  const f = useCurrentFrame();
  const row = (text: string, at: number, sub?: string) => {
    const p = springIn(f, at - 2, 30);
    if (p <= 0) return null;
    return (
      <div style={{display: 'flex', alignItems: 'center', gap: 22, opacity: p, translate: `${(1 - p) * -50}px 0px`}}>
        <PlusMark at={at} />
        <div style={{fontSize: 84, fontWeight: 700, lineHeight: 1.3}}>
          {text}
          {sub ? <span style={{fontSize: 48, fontWeight: 500, color: C.muted}}> {sub}</span> : null}
        </div>
      </div>
    );
  };
  return (
    <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, right: 150, top: 250, fontFamily: FONT, color: C.navy, display: 'flex', flexDirection: 'column', gap: 6}}>
      {row('فحص السباكة', SFX.tick2)}
      {row('والسخان', SFX.tick3)}
    </div>
  );
};

// ======================================================================================
// L5: the phone (camera first, then the chat)
// ======================================================================================
const PRE = CUT.phone - 60;
const MSGS: Bubble[] = [
  {at: PRE, side: 'in', est: 60, chip: 'اليوم'},
  {at: PRE, side: 'out', est: 130, text: 'السلام عليكم، أبي زيارة الشتاء', ticksAt: PRE},
  {at: PRE, side: 'in', est: 130, text: 'حيّاك. كم مكيف سبليت عندكم؟'},
  {at: A.arsilha - 4, side: 'out', est: 490, photo: {src: 'v2/day-03/camera-ac.jpg', w: 400, h: 417}, flyIn: true, ticksAt: A.whatsapp + 2},
  {at: SFX.received, side: 'in', est: 130, text: 'وصلت، حيّاك'},
];
const PHONE = {camera: CUT.phone - 8, shutter: SFX.shutter, send: A.arsilha - 4}; // send 540: the photo lands as «وأرسلها» is said, sent sound 547

const PhoneBeat: React.FC = () => {
  const g = useCurrentFrame();
  const inP = springIn(g, 0, 30, 200, 0.8);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{translate: `0px ${(1 - inP) * 260}px`, opacity: Math.min(1, inP * 1.6)}}>
        <Sequence from={-CUT.phone} layout="none">
          <PhoneScreen msgs={MSGS} cameraOpen={PHONE.camera} shutter={PHONE.shutter} backToChat={PHONE.send} />
        </Sequence>
      </AbsoluteFill>
      <Sequence from={-CUT.phone} layout="none">
        <Line text="صورة لكل مكيف" hot="لكل مكيف" at={CUT.phone + 1} hotAt={SFX.shutter} size={96} shadow={LIGHT_SHADOW} />
      </Sequence>
    </AbsoluteFill>
  );
};

/** The end card with the «زيارة الشتاء» pill (no price). */
const EndCard: React.FC = () => {
  const f = useCurrentFrame();
  const o = lerp(f, [0, 5], [0, 1]);
  return (
    <AbsoluteFill style={{opacity: o}}>
      <EndCardV4 />
      <VisitPill at={32} top={1290} center />
    </AbsoluteFill>
  );
};

// ======================================================================================

export const Day03v2: React.FC = () => {
  return (
    <AbsoluteFill style={{background: '#1A1D21'}}>
      {/* L1: the real unit; the beep blows summer dust out of its vent */}
      <RealShot slot={SLOTS.hook} from={0} to={CUT.macro}>
        <DustPuff at={SFX.beep} x0={30} x1={900} y={1110} />
        <SlotBrackets />
        <Mark left={60} top={1330} h={84} from={10} />
      </RealShot>
      <Sequence name="L1 type" durationInFrames={CUT.macro}>
        <Line text="الدفا بيمرّ من الفلتر" hot="الفلتر" at={0} hotAt={A.filtarah - 2} out={CUT.fly + 2} size={108} shadow={LIGHT_SHADOW} />
      </Sequence>

      {/* the drawn filter leaves the slot and becomes the world (to the end card) */}
      <Sequence name="drawn filter world (fly-out, macro, wash, clean)" from={CUT.fly} durationInFrames={CUT.end + 6 - CUT.fly}>
        <Sequence from={-CUT.fly} layout="none">
          <FlyOut>
            <FilterWorld />
            <WorldVeil />
            <Motes n={30} opacity={0.8} />
          </FlyOut>
        </Sequence>
      </Sequence>

      {/* L2: summer dust; the tap knocks clumps off */}
      <Sequence name="L2 tap + type" from={CUT.macro} durationInFrames={CUT.wash + 10 - CUT.macro}>
        <Sequence from={-CUT.macro} layout="none">
          <DustFall at={SFX.dustTap} />
          <Line text="والمكيف بيشتغل عليه كل ليلة" hot="كل ليلة" at={CUT.macro + 2} out={CUT.wash - 8} size={92} />
        </Sequence>
      </Sequence>

      {/* L3: the visit; the real spray washes the dust off the footage and the filter at once */}
      <WashInset />
      <Sequence name="L3 pill + type" from={A.bizyara - 2} durationInFrames={CUT.l4 - A.bizyara + 2}>
        <Sequence from={-(A.bizyara - 2)} layout="none">
          <VisitPill at={A.bizyara} out={CUT.l4 - 6} />
          <Line text="لين ٤ مكيفات سبليت" hot="٤ مكيفات" at={A.arba - 2} out={CUT.l4 - 6} size={80} top={364} />
        </Sequence>
      </Sequence>

      {/* L4 */}
      <Sequence name="L4 three small repairs (type)" from={CUT.l4} durationInFrames={CUT.heater + 10 - CUT.l4}>
        <Sequence from={-CUT.l4} layout="none">
          <BlockRepairs />
        </Sequence>
      </Sequence>
      <Sequence name="L4 real: A04 heater inset + checks" from={CUT.heater} durationInFrames={CUT.phone - CUT.heater}>
        <Sequence from={-CUT.heater} layout="none">
          <Inset slot={SLOTS.heater} crop={CROP.heater} left={HEAT.left} top={HEAT.top} enter={CUT.heater} exit={CUT.phone - 6} push={0.035} />
          <CheckLines />
          <Line text="بالنظر، من جهة الموية" at={SFX.tick3 + 6} size={46} weight={500} top={1180} color={C.ink} align="center" />
        </Sequence>
      </Sequence>

      {/* L5 */}
      <Sequence name="L5 phone (camera -> chat)" from={CUT.phone} durationInFrames={CUT.end + 6 - CUT.phone}>
        <PhoneBeat />
      </Sequence>

      <Label to={CUT.phone} />

      <Sequence name="end card" from={CUT.end}>
        <EndCard />
      </Sequence>
      <Grain opacity={0.035} />
      <Audio name="mix (VO Ziyad + ducked bed + real-object SFX, placed by the sound team)" src={staticFile('v2/day-03/mix.wav')} volume={dbToGain(MASTER_DB)} />
    </AbsoluteFill>
  );
};

// master trim, set from the ebur128 measurement of the render (target -14 LUFS, TP <= -1 dBTP)
const MASTER_DB = 0;
