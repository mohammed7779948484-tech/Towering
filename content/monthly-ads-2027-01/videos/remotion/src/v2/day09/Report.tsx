import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {evolvePath} from '@remotion/paths';
import {C, FONT} from '../../lib/brand';
import {lerp, pop, springIn} from '../lib/motion';
import {gradeOf} from '../day01v4/Real';
import {SHOTS} from './shots';

/*
 * The drawn phone (screen only, no hand) for day 09. Three states, all labelled «مثال توضيحي»:
 *   report: «تقرير الزيارة», a page of photo rows. Each row's photo is a real still that arrived as a print
 *           from the footage (the prints themselves fly at film level, in Day09v2.tsx).
 *   camera: the viewer's own phone camera on a real majlis AC (H04 still); an orange «؟» draws beside it.
 *   chat:   the report as a message in the thread, then the viewer's photo flies in, ticks turn orange.
 * All frame numbers are absolute film frames (`f` = film frame).
 */

export const PH = {x: 140, y: 440, w: 780, h: 1040, r: 64, bezel: 14};
export const SX = PH.x + PH.bezel; // 154
export const SY = PH.y + PH.bezel; // 454
export const SW = PH.w - PH.bezel * 2; // 752
export const SH = PH.h - PH.bezel * 2; // 1012
const HEADER_H = 150;
export const FEED_TOP = SY + HEADER_H; // film y of the feed's top edge (604)

// ---- report feed layout (content coordinates, from the feed's top edge) ----
const CARD_X = 22;
const CARD_W = SW - 44; // 708
const ROW_H = 364;
const PHOTO = 340;
export const LAYOUT = {
  label1: 14,
  row1: 78,
  row2: 458,
  label2: 838,
  row3: 902,
  label3: 1282,
  row4: 1346,
  reply: 1882,
};
/** film-space rect of a row's photo (rows 1-3), with feed scroll 0 */
export const photoRect = (rowY: number) => ({x: SX + CARD_X + CARD_W - 12 - PHOTO, y: FEED_TOP + rowY + 12, w: PHOTO, h: PHOTO});

export type ReportTimes = {
  dock1: number;
  dock2: number;
  note: number;
  ring: number;
  scroll1: number; // scroll to show row 3 lands here
  part: number;
  scroll2: number;
  tap: number;
  reply: number;
  camera: number;
  q: number;
  shutter: number;
  send: number;
  ticks: number;
};

const Ticks: React.FC<{on: boolean; f: number; at?: number}> = ({on, f, at}) => {
  const s = at !== undefined && f >= at ? 1 + 0.35 * Math.max(0, Math.sin(Math.min(1, (f - at) / 8) * Math.PI)) : 1;
  return (
    <svg width={44} height={24} viewBox="0 0 46 26" style={{flex: 'none', scale: `${s}`}}>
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
    <svg width={64} height={64} viewBox="0 0 66 66" style={{flex: 'none', overflow: 'visible'}}>
      <g transform={`translate(33 33) scale(${Math.max(0, c)}) translate(-33 -33)`}>
        <circle cx={33} cy={33} r={30} fill={C.orange} />
        <path d={tick} fill="none" stroke="#FFFFFF" strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
      </g>
    </svg>
  );
};

const Header: React.FC<{title: string}> = ({title}) => (
  <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: HEADER_H, background: C.navy}}>
    <div dir="rtl" lang="ar" style={{position: 'absolute', top: 40, right: 28, left: 28, display: 'flex', alignItems: 'center', gap: 20}}>
      <div style={{width: 84, height: 84, borderRadius: 42, background: '#FFFFFF', display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none'}}>
        <Img src={staticFile('brand/towering-monogram-color.png')} style={{height: 62}} />
      </div>
      <div style={{fontFamily: FONT, color: '#FFFFFF', lineHeight: 1.2}}>
        <div style={{fontSize: 42, fontWeight: 700}}>{title}</div>
        <div style={{fontSize: 30, fontWeight: 500, opacity: 0.82}}>مثال توضيحي</div>
      </div>
    </div>
  </div>
);

const Label: React.FC<{y: number; text: string; f: number; at: number}> = ({y, text, f, at}) => {
  const p = at <= 0 ? 1 : springIn(f, at, 30, 200, 0.6);
  if (p <= 0) return null;
  return (
    <div dir="rtl" lang="ar" style={{position: 'absolute', top: y, right: CARD_X + 6, fontFamily: FONT, fontWeight: 700, fontSize: 40, lineHeight: '56px', color: C.navy, opacity: p, translate: `${(1 - p) * 30}px 0px`}}>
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

/** One report row: photo on the right (RTL start), caption on the left; the card fades up under the docking print. */
const Row: React.FC<{y: number; f: number; at: number; photo: React.ReactNode; children: React.ReactNode}> = ({y, f, at, photo, children}) => {
  const p = lerp(f, [at - 8, at], [0, 1]);
  if (p <= 0) return null;
  return (
    <div dir="rtl" style={{position: 'absolute', top: y, left: CARD_X, width: CARD_W, height: ROW_H, borderRadius: 26, background: '#FFFFFF', boxShadow: '0 6px 16px rgba(60,40,20,0.12)', opacity: p, display: 'flex', alignItems: 'center', gap: 22, padding: '0 12px'}}>
      {photo}
      <div style={{flex: 1, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 14, paddingLeft: 10}}>{children}</div>
    </div>
  );
};

const Caption: React.FC<{f: number; at: number; children: React.ReactNode; size?: number}> = ({f, at, children, size = 42}) => {
  const p = springIn(f, at, 30, 200, 0.6);
  return (
    <div dir="rtl" lang="ar" style={{fontFamily: FONT, fontWeight: 700, fontSize: size, lineHeight: 1.3, color: C.ink, opacity: p, translate: `0px ${(1 - p) * 16}px`}}>
      {children}
    </div>
  );
};

/** The next row while it loads: a grey photo frame and two bars with a slow shimmer (the report is still coming in). */
const Skeleton: React.FC<{y: number; f: number; from: number; to: number}> = ({y, f, from, to}) => {
  const o = lerp(f, [from, from + 8, to - 4, to], [0, 1, 1, 0]);
  const sh = ((f - from) % 40) / 40;
  const bar = (w: number) => <div style={{width: w, height: 30, borderRadius: 15, background: '#E7E0D5'}} />;
  return (
    <div dir="rtl" style={{position: 'absolute', top: y, left: CARD_X, width: CARD_W, height: ROW_H, borderRadius: 26, background: '#FFFFFF', opacity: o * 0.9, display: 'flex', alignItems: 'center', gap: 22, padding: '0 12px', overflow: 'hidden'}}>
      <div style={{width: PHOTO, height: PHOTO, borderRadius: 18, background: '#E7E0D5', flex: 'none'}} />
      <div style={{display: 'flex', flexDirection: 'column', gap: 18, alignItems: 'flex-start'}}>
        {bar(250)}
        {bar(170)}
      </div>
      <div style={{position: 'absolute', top: 0, bottom: 0, width: 220, left: `${110 - sh * 140}%`, background: 'linear-gradient(90deg, rgba(255,255,255,0) 0%, rgba(255,255,255,0.7) 50%, rgba(255,255,255,0) 100%)'}} />
    </div>
  );
};

/** The orange ring the technician "drew" on the note photo (round the tank's lower, water side). */
const Ring: React.FC<{f: number; at: number}> = ({f, at}) => {
  const d = 'M 292 200 C 294 150, 238 136, 206 142 C 152 150, 128 198, 138 244 C 148 286, 214 298, 254 282 C 290 266, 300 238, 288 196';
  const ev = evolvePath(lerp(f, [at, at + 14], [0, 1], (t) => 1 - (1 - t) * (1 - t)), d);
  const pulse = f > at + 14 ? 1 + 0.04 * Math.sin(((f - at - 14) / 22) * Math.PI * 2) : 1;
  return (
    <svg width={PHOTO} height={PHOTO} viewBox="0 0 300 300" style={{position: 'absolute', inset: 0, overflow: 'visible', scale: `${pulse}`}}>
      <path d={d} fill="none" stroke={C.orange} strokeWidth={9} strokeLinecap="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} style={{filter: 'drop-shadow(0 2px 4px rgba(0,0,0,0.35))'}} />
    </svg>
  );
};

const ReportPage: React.FC<{f: number; t: ReportTimes}> = ({f, t}) => {
  const scroll = lerp(f, [t.scroll1 - 12, t.scroll1], [0, 420], (x) => 1 - Math.pow(1 - x, 3)) + lerp(f, [t.scroll2 - 12, t.scroll2], [0, 1120 - 420], (x) => 1 - Math.pow(1 - x, 3));
  const S = SHOTS;
  // the decision buttons
  const btnIn = springIn(f, t.part + 8, 30);
  const press = f >= t.tap && f < t.tap + 8 ? Math.sin(((f - t.tap) / 8) * Math.PI) : 0;
  const ripple = lerp(f, [t.tap, t.tap + 14], [0, 1]);
  const chosen = f >= t.tap + 3;
  const reply = springIn(f, t.reply, 30, 200, 0.7);
  return (
    <AbsoluteFill style={{background: '#EFE6D8'}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: HEADER_H, bottom: 0, overflow: 'hidden'}}>
        <div style={{position: 'absolute', left: 0, right: 0, top: -scroll, height: 2100}}>
          <Label y={LAYOUT.label1} text="اللي خلّصناه" f={f} at={0} />
          <Row y={LAYOUT.row1} f={f} at={t.dock1} photo={<Photo src={"v2/day-09/stills/print-H15.jpg"} filter={gradeOf(S.wipe)} w={PHOTO} h={PHOTO} pos="50% 22%" />}>
            <Caption f={f} at={t.dock1 + 2}>مسح واجهة المكيف</Caption>
            <Check f={f} at={t.dock1 + 4} />
          </Row>
          {f >= t.dock1 + 6 && f < t.dock2 ? <Skeleton y={LAYOUT.row2} f={f} from={t.dock1 + 6} to={t.dock2 - 6} /> : null}
          <Row y={LAYOUT.row2} f={f} at={t.dock2} photo={<Photo src="v2/day-09/stills/print-H14.jpg" filter={gradeOf(S.screws)} w={PHOTO} h={PHOTO} pos="50% 0%" />}>
            <Caption f={f} at={t.dock2 + 2}>ربط غطاء المكيف</Caption>
            <Check f={f} at={t.dock2 + 4} />
          </Row>
          <Label y={LAYOUT.label2} text="ملاحظة الفني" f={f} at={t.note - 6} />
          <Row
            y={LAYOUT.row3}
            f={f}
            at={t.note}
            photo={
              <Photo src={S.note.file} filter={gradeOf(S.note)} w={PHOTO} h={PHOTO} pos="50% 0%">
                {f >= t.ring ? <Ring f={f} at={t.ring} /> : null}
              </Photo>
            }
          >
            <div style={{opacity: springIn(f, t.note + 2, 30), padding: '2px 18px', borderRadius: 14, background: C.orange, color: '#FFFFFF', fontFamily: FONT, fontWeight: 700, fontSize: 40, lineHeight: 1.35}}>ملاحظة</div>
            <Caption f={f} at={t.note + 4} size={40}>
              السخان: فحص
              <br />
              من جهة الموية
            </Caption>
          </Row>
          <Label y={LAYOUT.label3} text="قطع الغيار" f={f} at={t.part - 6} />
          {f >= t.part - 8 ? (
            <div dir="rtl" style={{position: 'absolute', top: LAYOUT.row4, left: CARD_X, width: CARD_W, height: 520, borderRadius: 26, background: '#FFFFFF', boxShadow: '0 6px 16px rgba(60,40,20,0.12)', opacity: lerp(f, [t.part - 8, t.part], [0, 1]), padding: 12}}>
              <div style={{scale: `${0.92 + 0.08 * Math.min(1, pop(f, t.part))}`, transformOrigin: '50% 0%'}}>
                <Photo src={S.part.file} filter={gradeOf(S.part)} w={CARD_W - 24} h={290} pos="50% 45%" />
              </div>
              <div style={{marginTop: 12, paddingRight: 8}}>
                <Caption f={f} at={t.part + 3}>الفلتر يحتاج تبديل؟</Caption>
              </div>
              <div style={{display: 'flex', gap: 18, marginTop: 14, opacity: btnIn, translate: `0px ${(1 - btnIn) * 20}px`}}>
                <div style={{flex: 1, height: 84, borderRadius: 42, background: C.orange, color: '#FFFFFF', fontFamily: FONT, fontWeight: 700, fontSize: 40, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: chosen ? 0.45 : 1}}>موافق</div>
                <div style={{position: 'relative', flex: 1, height: 84, borderRadius: 42, border: `4px solid ${C.navy}`, background: chosen ? C.navy : '#FFFFFF', color: chosen ? '#FFFFFF' : C.navy, fontFamily: FONT, fontWeight: 700, fontSize: 40, display: 'flex', alignItems: 'center', justifyContent: 'center', boxSizing: 'border-box', scale: `${1 - 0.06 * press}`}}>
                  أفكّر فيها
                  {ripple > 0 && ripple < 1 ? <div style={{position: 'absolute', left: '50%', top: '50%', width: 220, height: 220, marginLeft: -110, marginTop: -110, borderRadius: 110, background: 'rgba(255,255,255,0.5)', scale: `${0.2 + 0.9 * ripple}`, opacity: 1 - ripple}} /> : null}
                </div>
              </div>
            </div>
          ) : null}
          {reply > 0 ? (
            <div style={{position: 'absolute', top: LAYOUT.reply, left: CARD_X, display: 'flex', opacity: reply, translate: `0px ${(1 - reply) * 24}px`}}>
              <div dir="rtl" style={{background: '#FCE3D6', borderRadius: 28, borderTopLeftRadius: 8, padding: '10px 24px 8px', fontFamily: FONT, fontWeight: 600, fontSize: 42, color: C.ink, display: 'flex', alignItems: 'center', gap: 14, boxShadow: '0 4px 10px rgba(60,40,20,0.12)'}}>
                بشوف وأرد عليكم
                <Ticks on={f >= t.reply + 10} f={f} at={t.reply + 10} />
              </div>
            </div>
          ) : null}
        </div>
      </div>
      <Header title="تقرير الزيارة" />
    </AbsoluteFill>
  );
};

// ---- camera: the viewer's own question ----
const VF_H = 716;
const QMARK = 'M 100 70 C 100 25, 20 20, 18 72 C 16 118, 62 118, 64 160';
const Camera: React.FC<{f: number; t: ReportTimes}> = ({f, t}) => {
  const frozen = f >= t.shutter;
  const ff = frozen ? t.shutter : f;
  const drift = {x: Math.sin((ff - t.camera) / 11) * 5, y: Math.cos((ff - t.camera) / 14) * 4};
  const zoom = lerp(ff, [t.camera, t.shutter], [1.14, 1.04]);
  const press = t.shutter <= f && f < t.shutter + 6 ? 1 - 0.14 * Math.sin(((f - t.shutter) / 6) * Math.PI) : 1;
  const flash = lerp(f, [t.shutter, t.shutter + 1, t.shutter + 5], [0, 0.85, 0]);
  const thumbIn = springIn(f, t.shutter + 3, 30, 200, 0.6);
  const focusOp = lerp(f, [t.camera + 3, t.camera + 6, t.shutter - 2, t.shutter], [0, 1, 1, 0]);
  const focusRing = lerp(f, [t.camera + 3, t.camera + 9], [1.3, 1]);
  const ev = evolvePath(lerp(f, [t.q, t.q + 12], [0, 1], (x) => 1 - (1 - x) * (1 - x)), QMARK);
  const dot = pop(f, t.q + 11);
  const qPulse = f > t.q + 14 ? 1 + 0.05 * Math.sin(((f - t.q - 14) / 20) * Math.PI * 2) : 1;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: 96, height: VF_H, overflow: 'hidden'}}>
        <Img src={staticFile(SHOTS.camera.file)} style={{position: 'absolute', left: -20, top: -20, width: SW + 40, height: VF_H + 40, objectFit: 'cover', objectPosition: '0% 50%', transform: `translate(${drift.x}px, ${drift.y}px) scale(${zoom})`, transformOrigin: '30% 40%', filter: gradeOf(SHOTS.camera)}} />
        {[1, 2].map((n) => (
          <React.Fragment key={n}>
            <div style={{position: 'absolute', left: (SW * n) / 3, top: 0, bottom: 0, width: 1.5, background: 'rgba(255,255,255,0.35)'}} />
            <div style={{position: 'absolute', top: (VF_H * n) / 3, left: 0, right: 0, height: 1.5, background: 'rgba(255,255,255,0.35)'}} />
          </React.Fragment>
        ))}
        <div style={{position: 'absolute', left: 200, top: 210, width: 190, height: 190, border: '3px solid #FFD24A', borderRadius: 6, opacity: focusOp, scale: `${focusRing}`}} />
        {/* the viewer's question, drawn beside the AC (Arabic «؟» = mirrored question mark) */}
        {f >= t.q ? (
          <svg width={140} height={220} viewBox="0 0 120 200" style={{position: 'absolute', left: 560, top: 440, overflow: 'visible', scale: `${qPulse}`, filter: 'drop-shadow(0 3px 6px rgba(0,0,0,0.4))'}}>
            <path d={QMARK} fill="none" stroke={C.orange} strokeWidth={17} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
            <circle cx={64} cy={190} r={11 * Math.max(0, dot)} fill={C.orange} />
          </svg>
        ) : null}
        <AbsoluteFill style={{background: '#FFFFFF', opacity: flash}} />
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 96, display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '24px 40px 0'}}>
        <svg width={30} height={40} viewBox="0 0 30 40">
          <path d="M18 2 L4 22 h10 l-3 16 l15 -22 h-10 z" fill="none" stroke="#FFFFFF" strokeWidth={2.6} strokeLinejoin="round" />
        </svg>
        <div style={{fontFamily: FONT, fontWeight: 500, fontSize: 30, color: '#FFD24A'}}>مثال توضيحي</div>
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 96 + VF_H, bottom: 0, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <div style={{width: 118, height: 118, borderRadius: 59, border: '6px solid #FFFFFF', display: 'flex', alignItems: 'center', justifyContent: 'center', scale: `${press}`}}>
          <div style={{width: 92, height: 92, borderRadius: 46, background: '#FFFFFF'}} />
        </div>
        <div style={{position: 'absolute', left: 52, width: 84, height: 84, borderRadius: 12, overflow: 'hidden', border: '2px solid rgba(255,255,255,0.8)', opacity: thumbIn, scale: `${0.6 + 0.4 * thumbIn}`}}>
          <Img src={staticFile(SHOTS.camera.file)} style={{width: 84, height: 84, objectFit: 'cover', objectPosition: '0% 50%', filter: gradeOf(SHOTS.camera)}} />
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---- chat: the report sits in the thread, the viewer's photo goes out ----
const OUT = {x: 24, y: 480, w: 356};
const Chat: React.FC<{f: number; t: ReportTimes}> = ({f, t}) => {
  const fly = springIn(f, t.send, 30, 200, 0.55);
  const landed = f >= t.send + 9;
  const thumbs = ['v2/day-09/stills/print-H15.jpg', 'v2/day-09/stills/print-H14.jpg', SHOTS.note.file, SHOTS.part.file];
  const grades = [SHOTS.wipe, SHOTS.screws, SHOTS.note, SHOTS.part];
  return (
    <AbsoluteFill style={{background: '#EFE6D8'}}>
      {/* the report, as it arrived in the thread */}
      <div dir="rtl" style={{position: 'absolute', right: 24, top: 182, width: 330, background: '#FFFFFF', borderRadius: 28, borderTopRightRadius: 8, padding: 12, boxShadow: '0 4px 10px rgba(60,40,20,0.12)'}}>
        <div style={{display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8}}>
          {thumbs.map((s, i) => (
            <div key={s} style={{height: 96, borderRadius: 12, overflow: 'hidden'}}>
              <Img src={staticFile(s)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: i === 1 ? '50% 0%' : '50% 25%', filter: gradeOf(grades[i])}} />
            </div>
          ))}
        </div>
        <div style={{fontFamily: FONT, fontWeight: 700, fontSize: 40, color: C.ink, marginTop: 10, paddingRight: 6}}>تقرير الزيارة</div>
      </div>
      {/* the viewer's photo */}
      <div style={{position: 'absolute', left: OUT.x, top: OUT.y, width: OUT.w + 24, background: '#FCE3D6', borderRadius: 28, borderTopLeftRadius: 8, padding: 12, boxShadow: '0 4px 10px rgba(60,40,20,0.12)', opacity: lerp(f, [t.send + 4, t.send + 8], [0, 1])}}>
        <div style={{width: OUT.w, height: OUT.w, borderRadius: 18, overflow: 'hidden', opacity: landed ? 1 : 0}}>
          <Img src={staticFile(SHOTS.camera.file)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '0% 50%', filter: gradeOf(SHOTS.camera)}} />
        </div>
        <div style={{display: 'flex', justifyContent: 'flex-start', marginTop: 6, height: 28}}>
          <Ticks on={f >= t.ticks} f={f} at={t.ticks} />
        </div>
      </div>
      {!landed ? (
        <div
          style={{
            position: 'absolute',
            left: lerp(fly, [0, 1], [52, OUT.x + 12]),
            top: lerp(fly, [0, 1], [96 + VF_H + 58, OUT.y + 12]),
            width: lerp(fly, [0, 1], [84, OUT.w]),
            height: lerp(fly, [0, 1], [84, OUT.w]),
            borderRadius: 18,
            overflow: 'hidden',
            boxShadow: '0 12px 30px rgba(0,0,0,0.35)',
          }}
        >
          <Img src={staticFile(SHOTS.camera.file)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '0% 50%', filter: gradeOf(SHOTS.camera)}} />
        </div>
      ) : null}
      {/* compose bar */}
      <div style={{position: 'absolute', left: 18, right: 18, bottom: 18, height: 92, display: 'flex', alignItems: 'center', gap: 14, direction: 'ltr'}}>
        <div style={{width: 86, height: 86, borderRadius: 43, background: C.orange, flex: 'none', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
          <svg width={40} height={40} viewBox="0 0 46 46">
            <path d="M6 22 L 40 8 L 28 40 L 22 26 Z" fill="#FFFFFF" />
          </svg>
        </div>
        <div style={{flex: 1, height: 80, borderRadius: 40, background: '#FFFFFF', boxShadow: '0 2px 6px rgba(60,40,20,0.1)'}} />
      </div>
      <Header title="تاورينج ستراكشر" />
    </AbsoluteFill>
  );
};

export const PhoneReport: React.FC<{f: number; t: ReportTimes}> = ({f, t}) => {
  const camIn = lerp(f, [t.camera, t.camera + 6], [0, 1]);
  const camOut = lerp(f, [t.send, t.send + 5], [0, 1]);
  return (
    <div style={{position: 'absolute', left: PH.x, top: PH.y, width: PH.w, height: PH.h, borderRadius: PH.r, background: 'linear-gradient(135deg, #2A2F36 0%, #12161B 60%, #2B3138 100%)', boxShadow: '0 40px 90px rgba(0,0,0,0.5), inset 0 0 0 2px #444C55'}}>
      <div style={{position: 'absolute', left: PH.bezel, top: PH.bezel, width: SW, height: SH, borderRadius: PH.r - PH.bezel, overflow: 'hidden', background: '#EFE6D8'}}>
        {f < t.camera + 6 ? <ReportPage f={f} t={t} /> : null}
        {f >= t.send ? <Chat f={f} t={t} /> : null}
        {f >= t.camera && f < t.send + 5 ? (
          <AbsoluteFill style={{opacity: camIn * (1 - camOut), scale: `${1 + 0.04 * (1 - camIn)}`}}>
            <Camera f={f} t={t} />
          </AbsoluteFill>
        ) : null}
        <div style={{position: 'absolute', left: SW / 2 - 64, top: 14, width: 128, height: 34, borderRadius: 18, background: '#0B0D10'}} />
        <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(115deg, rgba(255,255,255,0.08) 0%, rgba(255,255,255,0) 30%)', pointerEvents: 'none'}} />
      </div>
    </div>
  );
};
