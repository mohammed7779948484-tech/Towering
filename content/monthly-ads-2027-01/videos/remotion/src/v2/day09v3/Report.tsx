import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {evolvePath} from '@remotion/paths';
import {C, FONT} from '../../lib/brand';
import {lerp, pop, springIn} from '../lib/motion';
import {gradeOf} from '../day01v4/Real';
import {SHOTS, STILL} from './shots';

/*
 * Day 09 v3: the drawn phone (screen only, no hand), real phone proportions (1:2.1).
 * One screen, one thread from top to bottom, labelled «مثال توضيحي»:
 *   «اللي خلّصناه»  two rows; each photo is a real still that arrived as a print from the footage
 *   «ملاحظة الفني»   the technician's note on a real photo (the filter), an orange ring drawn round it; on «قطعة»
 *                     the same card opens its part question with «موافق» / «أفكّر فيها»
 *   the customer's reply «بشوف وأرد عليكم», then the customer's own photo (the outdoor unit) as a new message.
 * The film ends on this page: the pressed «أفكّر فيها», the reply and the photo (no camera, no viewfinder).
 * The screen is laid out in a 752-wide design space and scaled into the phone (DS).
 * All frame numbers are absolute film frames.
 */

export const PH = {x: 195, y: 380, w: 600, h: 1260, r: 84, bezel: 12};
export const SX = PH.x + PH.bezel; // 207
export const SY = PH.y + PH.bezel; // 392
const SWPX = PH.w - PH.bezel * 2; // 576
const SHPX = PH.h - PH.bezel * 2; // 1236
export const DW = 752;
export const DS = SWPX / DW; // 0.766
export const DH = Math.round(SHPX / DS); // 1614
const STATUS_H = 56;
const HEADER_H = 144;
export const FEED_TOP = STATUS_H + HEADER_H; // 200 (design)

const CARD_X = 22;
const CARD_W = DW - 44; // 708
const ROW_H = 300;
const PHOTO = 276;
const NOTE_PH = 400; // note photo height
export const LAYOUT = {
  label1: 20,
  row1: 84,
  row2: 404,
  label2: 740,
  note: 804,
  reply: 1640,
  photo: 1744,
};
const PHOTO_OUT = 430; // the customer's photo (square)

export type ReportTimes = {
  dock1: number;
  dock2: number;
  scrollNote: number;
  note: number;
  ring: number;
  part: number;
  tap: number;
  reply: number;
  scrollEnd: number;
  send: number;
  ticks: number;
};

const ease3 = (x: number) => 1 - Math.pow(1 - x, 3);
/** feed scroll (design px) at film frame f */
export const scrollAt = (f: number, t: ReportTimes) =>
  lerp(f, [t.scrollNote - 4, t.scrollNote + 12], [0, 470], ease3) +
  lerp(f, [t.part - 6, t.part + 10], [0, 700 - 470], ease3) +
  lerp(f, [t.scrollEnd, t.scrollEnd + 14], [0, 1150 - 700], ease3);

/** design rect (feed content coords) -> film rect, for a given scroll */
export const toFilm = (r: {x: number; y: number; w: number; h: number}, scroll: number) => ({
  x: SX + r.x * DS,
  y: SY + (FEED_TOP + r.y - scroll) * DS,
  w: r.w * DS,
  h: r.h * DS,
});
/** the photo of a done-row (rows 1-2), content coords */
export const rowPhoto = (rowY: number) => ({x: CARD_X + CARD_W - 12 - PHOTO, y: rowY + 12, w: PHOTO, h: PHOTO});
/** the customer's photo in its bubble, content coords */
export const outPhoto = {x: CARD_X + 12, y: LAYOUT.photo + 12, w: PHOTO_OUT, h: PHOTO_OUT};

const Ticks: React.FC<{on: boolean; f: number; at?: number}> = ({on, f, at}) => {
  const s = at !== undefined && f >= at ? 1 + 0.35 * Math.max(0, Math.sin(Math.min(1, (f - at) / 8) * Math.PI)) : 1;
  return (
    <svg width={50} height={28} viewBox="0 0 46 26" style={{flex: 'none', scale: `${s}`}}>
      {[0, 13].map((dx) => (
        <path key={dx} d={`M${4 + dx} 14 L ${11 + dx} 21 L ${26 + dx} 5`} fill="none" stroke={on ? C.orange : '#8D96A0'} strokeWidth={3.6} strokeLinecap="round" strokeLinejoin="round" />
      ))}
    </svg>
  );
};

const Check: React.FC<{f: number; at: number}> = ({f, at}) => {
  const c = pop(f, at);
  const tick = 'M20 33 L29 42 L46 24';
  const ev = evolvePath(lerp(f, [at + 2, at + 9], [0, 1]), tick);
  return (
    <svg width={70} height={70} viewBox="0 0 66 66" style={{flex: 'none', overflow: 'visible'}}>
      <g transform={`translate(33 33) scale(${Math.max(0, c)}) translate(-33 -33)`}>
        <circle cx={33} cy={33} r={30} fill={C.orange} />
        <path d={tick} fill="none" stroke="#FFFFFF" strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
      </g>
    </svg>
  );
};

const Header: React.FC = () => (
  <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: FEED_TOP, background: C.navy}}>
    <div dir="rtl" lang="ar" style={{position: 'absolute', top: STATUS_H + 26, right: 28, left: 28, display: 'flex', alignItems: 'center', gap: 20}}>
      <div style={{width: 88, height: 88, borderRadius: 44, background: '#FFFFFF', display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none'}}>
        <Img src={staticFile('brand/towering-monogram-color.png')} style={{height: 64}} />
      </div>
      <div style={{fontFamily: FONT, color: '#FFFFFF', lineHeight: 1.2}}>
        <div style={{fontSize: 46, fontWeight: 700}}>تقرير الزيارة</div>
        <div style={{fontSize: 32, fontWeight: 500, opacity: 0.82}}>تاورينج ستراكشر · مثال توضيحي</div>
      </div>
    </div>
  </div>
);

const Label: React.FC<{y: number; text: string; f: number; at: number}> = ({y, text, f, at}) => {
  const p = at <= 0 ? 1 : springIn(f, at, 30, 200, 0.6);
  if (p <= 0) return null;
  return (
    <div dir="rtl" lang="ar" style={{position: 'absolute', top: y, right: CARD_X + 6, fontFamily: FONT, fontWeight: 700, fontSize: 44, lineHeight: '60px', color: C.navy, opacity: p, translate: `${(1 - p) * 30}px 0px`}}>
      {text}
    </div>
  );
};

const Photo: React.FC<{src: string; filter: string; w: number; h: number; pos?: string; children?: React.ReactNode}> = ({src, filter, w, h, pos = '50% 50%', children}) => (
  <div style={{position: 'relative', width: w, height: h, borderRadius: 18, overflow: 'hidden', flex: 'none', background: '#D8CFC2'}}>
    <Img src={staticFile(src)} style={{width: w, height: h, objectFit: 'cover', objectPosition: pos, filter}} />
    {children}
  </div>
);

const Caption: React.FC<{f: number; at: number; children: React.ReactNode; size?: number}> = ({f, at, children, size = 46}) => {
  const p = springIn(f, at, 30, 200, 0.6);
  return (
    <div dir="rtl" lang="ar" style={{fontFamily: FONT, fontWeight: 700, fontSize: size, lineHeight: 1.3, color: C.ink, opacity: p, translate: `0px ${(1 - p) * 16}px`}}>
      {children}
    </div>
  );
};

/** A done-row: photo on the right (RTL start), caption and check on the left; it fades up under the docking print. */
const Row: React.FC<{y: number; f: number; at: number; src: string; slot: typeof SHOTS.wipe | typeof SHOTS.refit; pos: string; text: string}> = ({y, f, at, src, slot, pos, text}) => {
  const p = lerp(f, [at - 8, at], [0, 1]);
  if (p <= 0) return null;
  return (
    <div dir="rtl" style={{position: 'absolute', top: y, left: CARD_X, width: CARD_W, height: ROW_H, borderRadius: 26, background: '#FFFFFF', boxShadow: '0 6px 16px rgba(60,40,20,0.12)', opacity: p, display: 'flex', alignItems: 'center', gap: 24, padding: '0 12px', boxSizing: 'border-box'}}>
      {/* the print itself is drawn at film level until it docks; the row's photo takes over on the dock frame */}
      <div style={{opacity: f >= at ? 1 : 0}}>
        <Photo src={src} filter={gradeOf(slot)} w={PHOTO} h={PHOTO} pos={pos} />
      </div>
      <div style={{flex: 1, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 16, paddingLeft: 8}}>
        <Caption f={f} at={at + 2}>{text}</Caption>
        <Check f={f} at={at + 4} />
      </div>
    </div>
  );
};

/** The next row while it loads: grey photo frame and two bars with a slow shimmer. */
const Skeleton: React.FC<{y: number; f: number; from: number; to: number}> = ({y, f, from, to}) => {
  const o = lerp(f, [from, from + 8, to - 4, to], [0, 1, 1, 0]);
  const sh = ((f - from) % 40) / 40;
  const bar = (w: number) => <div style={{width: w, height: 32, borderRadius: 16, background: '#E7E0D5'}} />;
  return (
    <div dir="rtl" style={{position: 'absolute', top: y, left: CARD_X, width: CARD_W, height: ROW_H, borderRadius: 26, background: '#FFFFFF', opacity: o * 0.9, display: 'flex', alignItems: 'center', gap: 24, padding: '0 12px', boxSizing: 'border-box', overflow: 'hidden'}}>
      <div style={{width: PHOTO, height: PHOTO, borderRadius: 18, background: '#E7E0D5', flex: 'none'}} />
      <div style={{display: 'flex', flexDirection: 'column', gap: 18, alignItems: 'flex-start'}}>
        {bar(250)}
        {bar(160)}
      </div>
      <div style={{position: 'absolute', top: 0, bottom: 0, width: 220, left: `${110 - sh * 140}%`, background: 'linear-gradient(90deg, rgba(255,255,255,0) 0%, rgba(255,255,255,0.7) 50%, rgba(255,255,255,0) 100%)'}} />
    </div>
  );
};

/** The note card while it loads: a grey photo block and two bars, same shimmer. */
const NoteSkeleton: React.FC<{y: number; f: number; from: number; to: number}> = ({y, f, from, to}) => {
  const o = lerp(f, [from, from + 10, to - 4, to], [0, 1, 1, 0]);
  const sh = ((f - from) % 46) / 46;
  return (
    <div dir="rtl" style={{position: 'absolute', top: y, left: CARD_X, width: CARD_W, height: 590, borderRadius: 26, background: '#FFFFFF', opacity: o * 0.9, padding: 12, boxSizing: 'border-box', overflow: 'hidden'}}>
      <div style={{width: CARD_W - 24, height: NOTE_PH, borderRadius: 18, background: '#E7E0D5'}} />
      <div style={{display: 'flex', flexDirection: 'column', gap: 18, alignItems: 'flex-start', marginTop: 26, paddingRight: 8}}>
        <div style={{width: 150, height: 44, borderRadius: 14, background: '#F1D3C5'}} />
        <div style={{width: 420, height: 34, borderRadius: 17, background: '#E7E0D5'}} />
      </div>
      <div style={{position: 'absolute', top: 0, bottom: 0, width: 260, left: `${110 - sh * 140}%`, background: 'linear-gradient(90deg, rgba(255,255,255,0) 0%, rgba(255,255,255,0.7) 50%, rgba(255,255,255,0) 100%)'}} />
    </div>
  );
};

/** The ring the technician drew round the filter on the note photo (photo coords, 684 x 400). */
const Ring: React.FC<{f: number; at: number; w: number; h: number}> = ({f, at, w, h}) => {
  const d = 'M 668 258 C 676 186, 610 150, 540 152 C 446 156, 392 210, 400 278 C 408 346, 486 382, 566 374 C 640 366, 680 326, 664 250';
  const ev = evolvePath(lerp(f, [at, at + 14], [0, 1], (t) => 1 - (1 - t) * (1 - t)), d);
  return (
    <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
      <path d={d} fill="none" stroke={C.orange} strokeWidth={10} strokeLinecap="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} style={{filter: 'drop-shadow(0 2px 4px rgba(0,0,0,0.35))'}} />
    </svg>
  );
};

const ReportPage: React.FC<{f: number; t: ReportTimes}> = ({f, t}) => {
  const scroll = scrollAt(f, t);
  const S = SHOTS;
  const noteIn = lerp(f, [t.note - 8, t.note], [0, 1]);
  const partOpen = lerp(f, [t.part - 2, t.part + 10], [0, 1], ease3);
  const btnIn = springIn(f, t.part + 8, 30);
  const press = f >= t.tap && f < t.tap + 8 ? Math.sin(((f - t.tap) / 8) * Math.PI) : 0;
  const ripple = lerp(f, [t.tap, t.tap + 14], [0, 1]);
  const chosen = f >= t.tap + 3;
  const reply = springIn(f, t.reply, 30, 200, 0.7);
  const outIn = lerp(f, [t.send - 8, t.send - 2], [0, 1]);
  const NOTE_BASE = 590; // padding, photo 400, tag, one caption line
  const PART_H = 210;
  return (
    <AbsoluteFill style={{background: '#EFE6D8'}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: FEED_TOP, bottom: 0, overflow: 'hidden'}}>
        <div style={{position: 'absolute', left: 0, right: 0, top: -scroll, height: 2400}}>
          <Label y={LAYOUT.label1} text="اللي خلّصناه" f={f} at={0} />
          <Row y={LAYOUT.row1} f={f} at={t.dock1} src={STILL.wipe} slot={S.wipe} pos="50% 22%" text="مسح واجهة المكيف" />
          {f >= t.dock1 + 6 && f < t.dock2 ? <Skeleton y={LAYOUT.row2} f={f} from={t.dock1 + 6} to={t.dock2 - 4} /> : null}
          <Row y={LAYOUT.row2} f={f} at={t.dock2} src={STILL.refit} slot={S.refit} pos="58% 56%" text="تثبيت الغطاء" />
          <Label y={LAYOUT.label2} text="ملاحظة الفني" f={f} at={t.dock2 + 10} />
          {f >= t.dock1 + 10 && f < t.note ? <NoteSkeleton y={LAYOUT.note} f={f} from={t.dock1 + 10} to={t.note - 2} /> : null}
          {noteIn > 0 ? (
            <div dir="rtl" style={{position: 'absolute', top: LAYOUT.note, left: CARD_X, width: CARD_W, height: NOTE_BASE + PART_H * partOpen, borderRadius: 26, background: '#FFFFFF', boxShadow: '0 6px 16px rgba(60,40,20,0.12)', opacity: noteIn, translate: `0px ${(1 - noteIn) * 30}px`, padding: 12, boxSizing: 'border-box', overflow: 'hidden'}}>
              <Photo src={STILL.filter} filter={gradeOf(S.filter)} w={CARD_W - 24} h={NOTE_PH} pos="50% 60%">
                {f >= t.ring ? <Ring f={f} at={t.ring} w={CARD_W - 24} h={NOTE_PH} /> : null}
              </Photo>
              <div style={{marginTop: 20, paddingRight: 8, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 14}}>
                <div style={{opacity: springIn(f, t.note + 2, 30), padding: '2px 20px', borderRadius: 14, background: C.orange, color: '#FFFFFF', fontFamily: FONT, fontWeight: 700, fontSize: 40, lineHeight: 1.4}}>ملاحظة</div>
                <Caption f={f} at={t.note + 4} size={50}>
                  الفلتر قرّب وقت تبديله
                </Caption>
              </div>
              {partOpen > 0 ? (
                <div style={{position: 'absolute', left: 12, right: 12, top: NOTE_BASE - 6, opacity: partOpen}}>
                  <div style={{height: 2, background: '#E9E1D5', marginBottom: 18}} />
                  <Caption f={f} at={t.part + 2} size={44}>
                    <span style={{color: C.muted, fontWeight: 600}}>قطعة مقترحة: </span>فلتر جديد
                  </Caption>
                  <div style={{display: 'flex', gap: 18, marginTop: 18, opacity: btnIn, translate: `0px ${(1 - btnIn) * 20}px`}}>
                    <div style={{flex: 1, height: 88, borderRadius: 44, background: C.orange, color: '#FFFFFF', fontFamily: FONT, fontWeight: 700, fontSize: 42, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: chosen ? 0.4 : 1}}>موافق</div>
                    <div style={{position: 'relative', overflow: 'hidden', flex: 1, height: 88, borderRadius: 44, border: `4px solid ${C.navy}`, background: chosen ? C.navy : '#FFFFFF', color: chosen ? '#FFFFFF' : C.navy, fontFamily: FONT, fontWeight: 700, fontSize: 42, display: 'flex', alignItems: 'center', justifyContent: 'center', boxSizing: 'border-box', scale: `${1 - 0.06 * press}`}}>
                      أفكّر فيها
                      {ripple > 0 && ripple < 1 ? <div style={{position: 'absolute', left: '50%', top: '50%', width: 240, height: 240, marginLeft: -120, marginTop: -120, borderRadius: 120, background: 'rgba(255,255,255,0.5)', scale: `${0.2 + 0.9 * ripple}`, opacity: 1 - ripple}} /> : null}
                    </div>
                  </div>
                </div>
              ) : null}
            </div>
          ) : null}
          {reply > 0 ? (
            <div style={{position: 'absolute', top: LAYOUT.reply, left: CARD_X, display: 'flex', opacity: reply, translate: `0px ${(1 - reply) * 24}px`}}>
              <div dir="rtl" style={{background: '#FCE3D6', borderRadius: 30, borderTopLeftRadius: 8, padding: '12px 26px 10px', fontFamily: FONT, fontWeight: 600, fontSize: 46, color: C.ink, display: 'flex', alignItems: 'center', gap: 14, boxShadow: '0 4px 10px rgba(60,40,20,0.12)'}}>
                بشوف وأرد عليكم
                <Ticks on={f >= t.reply + 10} f={f} at={t.reply + 10} />
              </div>
            </div>
          ) : null}
          {outIn > 0 ? (
            <div style={{position: 'absolute', top: LAYOUT.photo, left: CARD_X, width: PHOTO_OUT + 24, background: '#FCE3D6', borderRadius: 30, borderTopLeftRadius: 8, padding: 12, boxSizing: 'border-box', boxShadow: '0 4px 10px rgba(60,40,20,0.12)', opacity: outIn}}>
              <div style={{width: PHOTO_OUT, height: PHOTO_OUT, borderRadius: 18, overflow: 'hidden', background: '#E2D6C6'}}>
                {f >= t.send ? <Img src={staticFile(STILL.outdoor)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 35%', filter: gradeOf(S.outdoor)}} /> : null}
              </div>
              <div dir="rtl" style={{display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginTop: 8, padding: '0 6px', height: 40}}>
                <span style={{fontFamily: FONT, fontWeight: 600, fontSize: 36, color: C.ink, opacity: lerp(f, [t.send + 6, t.send + 14], [0, 1])}}>وهذا وش فيه؟</span>
                <Ticks on={f >= t.ticks} f={f} at={t.ticks} />
              </div>
            </div>
          ) : null}
        </div>
      </div>
      <Header />
    </AbsoluteFill>
  );
};

export const PhoneReport: React.FC<{f: number; t: ReportTimes}> = ({f, t}) => (
  <div style={{position: 'absolute', left: PH.x, top: PH.y, width: PH.w, height: PH.h, borderRadius: PH.r, background: 'linear-gradient(135deg, #2A2F36 0%, #12161B 60%, #2B3138 100%)', boxShadow: '0 40px 90px rgba(0,0,0,0.5), inset 0 0 0 2px #444C55'}}>
    <div style={{position: 'absolute', left: PH.bezel, top: PH.bezel, width: SWPX, height: SHPX, borderRadius: PH.r - PH.bezel, overflow: 'hidden', background: '#EFE6D8'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: DW, height: DH, scale: `${DS}`, transformOrigin: '0 0'}}>
        <ReportPage f={f} t={t} />
        {/* the island */}
        <div style={{position: 'absolute', left: DW / 2 - 80, top: 14, width: 160, height: 44, borderRadius: 22, background: '#0B0D10'}} />
      </div>
      <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(115deg, rgba(255,255,255,0.07) 0%, rgba(255,255,255,0) 30%)', pointerEvents: 'none'}} />
    </div>
  </div>
);
