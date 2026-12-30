import React from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {Audio} from '@remotion/media';
import {C, FONT} from '../../lib/brand';
import tlJson from '../../../public/v2/day-09/v3/timeline-v3.json';
import {makeTimeline, Timeline} from '../lib/timeline';
import {HOUSE, SNAP, lerp, springIn} from '../lib/motion';
import {Grain} from '../lib/fx';
import {Slot} from '../day01v4/shots';
import {WbFilter, gradeOf} from '../day01v4/Real';
import {EndCard09v3} from './EndCard09v3';
import {OUTDOOR_FREEZE, REFIT_FREEZE, SHOTS, STILL, WIPE_FREEZE} from './shots';
import {LAYOUT, PH, PhoneReport, ReportTimes, outPhoto, rowPhoto, scrollAt, toFilm} from './Report';

/*
 * Day 09 v3 «تقرير بالصور» - Fri 8 Jan 2027. No offer, no price, no «زيارة الشتاء».
 * One idea: the real footage freezes into photos, and the photos become one visit report on the phone.
 *   0.0  night courtyard (A05): the crew set the toolbox down; the report notification drops on the buzz.
 *   2.2  «وش تعرف عن اللي سوّاه؟»: the final wipe (H15) freezes into a paper print; it lands in the report on «تقرير».
 *   7.3  «سوّينا»: cut to the cordless driver fastening the cover (H14); it freezes and snaps straight into row 2.
 *   9.7  the technician's note: the filter photo (H12) with a drawn ring and «الفلتر قرّب وقت تبديله»;
 *        on «قطعة» the card opens its part question; «والقرار» presses «أفكّر فيها» and the reply goes out.
 *  16.8  «فيه شي محيّرك بالبيت؟»: a real outdoor unit with a dusty grille (S07), full frame; it freezes on «صوّره»
 *        and drops into the same thread as the customer's own photo («وهذا وش فيه؟») on «وأرسله».
 *  20.4  the film rests on the report's last page (the pressed «أفكّر فيها», the reply, the photo), then the end card.
 * Times come from public/v2/day-09/v3/timeline-v3.json (the v3 mix's word times). Footage audio is stripped.
 */
const T = makeTimeline(tlJson as unknown as Timeline);
export const DAY09V3_FRAMES = T.frames; // 723 (24.1 s)

const A = {
  wsh: T.word(1, 'وش'), // 68
  sawwah: T.word(1, 'سوّاه؟', 'end'), // 104
  baad: T.word(2, 'بعد'), // 124
  taqrir: T.word(2, 'تقرير'), // 176
  sawwayna: T.word(2, 'سوّينا'), // 220
  wakul: T.word(3, 'وكل'), // 291
  intabah: T.word(3, 'انتبه'), // 317
  walaw: T.word(4, 'ولو'), // 384
  qitaa: T.word(4, 'قطعة؟'), // 399
  walqarar: T.word(4, 'والقرار'), // 463
  lak: T.word(4, 'لك', 'start', 1), // 480
  fih: T.word(5, 'فيه'), // 507
  sawwirh: T.word(5, 'صوّره،'), // 561
  arsilh: T.word(5, 'وأرسله'), // 582
  whatsapp: T.word(5, 'واتساب.'), // 603
  l5end: T.line(5, 'end'), // 618
};

const CUT = {
  wipe: A.wsh - 2, // 66
  freeze1: A.sawwah + 4, // 108
  phoneIn: A.baad - 2, // 122
  fly1: A.taqrir - 16, // 160
  dock1: A.taqrir, // 176 (ping)
  refit: A.sawwayna - 2, // 218: cut to the real refit
  freeze2: 258, // 8.60 s: the driver freeze (no SFX: we have no true cordless-driver sound, so the cut rides the music)
  dock2: 272,
  outdoor: A.fih - 2, // 505
  freeze3: A.sawwirh, // 561 (shutter)
  dock3: A.arsilh + 2, // 584 (sent 19.49 s)
  outro: A.l5end - 2, // 616
  end: T.endCard, // 633
};

const TIMES: ReportTimes = {
  dock1: CUT.dock1,
  dock2: CUT.dock2,
  scrollNote: A.intabah - 8,
  note: A.intabah,
  ring: A.intabah + 7,
  part: A.qitaa,
  tap: A.walqarar - 4,
  reply: A.walqarar,
  scrollEnd: CUT.outdoor + 10, // the page scrolls to its end while the outdoor shot covers it
  send: CUT.dock3,
  ticks: A.whatsapp,
};

type Rect = {x: number; y: number; w: number; h: number};
const FULL: Rect = {x: 0, y: 0, w: 1080, h: 1920};
const mix = (a: Rect, b: Rect, t: number): Rect => ({x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t, w: a.w + (b.w - a.w) * t, h: a.h + (b.h - a.h) * t});

// ======================================================================================
// Real pictures
// ======================================================================================
const Clip: React.FC<{slot: Slot; trim: number; push?: [number, number]; dur: number; origin?: string}> = ({slot, trim, push = [1, 1], dur, origin = '50% 50%'}) => {
  const f = useCurrentFrame();
  const s = lerp(f, [0, dur], push);
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <AbsoluteFill style={{scale: `${s}`, transformOrigin: origin}}>
        <OffthreadVideo src={staticFile(slot.file)} muted trimBefore={trim} style={{width: 1080, height: 1920, objectFit: 'cover', filter: gradeOf(slot)}} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/** A frozen frame, full frame, behind the phone: it softens and dims as the phone takes over. */
const FrozenBg: React.FC<{src: string; slot: Slot; from: number; scale?: number}> = ({src, slot, from, scale = 1}) => {
  const f = useCurrentFrame();
  const k = lerp(f, [from, from + 16], [0, 1], HOUSE);
  const drift = Math.sin(f / 40) * 6;
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <Img src={staticFile(src)} style={{width: 1080, height: 1920, objectFit: 'cover', scale: `${scale * (1 + 0.1 * k)}`, translate: `${drift * k}px 0px`, filter: gradeOf(slot, `blur(${22 * k}px) brightness(${1 - 0.42 * k})`)}} />
    </AbsoluteFill>
  );
};

/** A photo in flight; `border` > 0 gives it the paper margin of a print. */
const Flying: React.FC<{r: Rect; src: string; slot: Slot; border?: number; rot?: number; pos: string; radius?: number; shadow?: number; scale?: number}> = ({r, src, slot, border = 0, rot = 0, pos, radius = 14, shadow = 1, scale = 1}) => (
  <div style={{position: 'absolute', left: r.x - border, top: r.y - border, width: r.w + border * 2, height: r.h + border * 2, padding: border, background: border > 0.5 ? '#FBF8F2' : 'transparent', borderRadius: radius, rotate: `${rot}deg`, boxShadow: `0 ${30 * shadow}px ${70 * shadow}px rgba(0,0,0,${0.45 * shadow})`, boxSizing: 'border-box'}}>
    <div style={{width: r.w, height: r.h, overflow: 'hidden', borderRadius: radius * 0.8}}>
      <Img src={staticFile(src)} style={{width: r.w, height: r.h, objectFit: 'cover', objectPosition: pos, scale: `${scale}`, filter: gradeOf(slot)}} />
    </div>
  </div>
);

const HOVER1: Rect = {x: 330, y: 560, w: 400, h: 711};

/** Print 1: the wipe's frozen frame lifts off as a paper print, hovers over the rising phone, lands on «تقرير». */
const Print1: React.FC = () => {
  const f = useCurrentFrame();
  if (f < CUT.freeze1 || f >= CUT.dock1) return null;
  const lift = lerp(f, [CUT.freeze1, CUT.freeze1 + 14], [0, 1], HOUSE);
  const fly = lerp(f, [CUT.fly1, CUT.dock1], [0, 1], HOUSE);
  const drift = {x: Math.sin((f - CUT.freeze1) / 18) * 6 * (1 - fly), y: Math.cos((f - CUT.freeze1) / 23) * 5 * (1 - fly)};
  let r = mix(FULL, HOVER1, lift);
  r = mix(r, toFilm(rowPhoto(LAYOUT.row1), 0), fly);
  r = {...r, x: r.x + drift.x, y: r.y + drift.y};
  return <Flying r={r} src={STILL.wipe} slot={SHOTS.wipe} border={16 * lift * (1 - fly)} rot={-2.5 * lift * (1 - fly) + 1.2 * Math.sin(fly * Math.PI)} pos="50% 22%" radius={10 + 8 * fly} shadow={lift * (1 - 0.6 * fly)} />;
};

/** Print 2: the driver shot freezes and snaps straight into row 2 (no paper, no tilt: a quicker move). */
const Print2: React.FC = () => {
  const f = useCurrentFrame();
  if (f < CUT.freeze2 || f >= CUT.dock2) return null;
  const k = lerp(f, [CUT.freeze2 + 1, CUT.dock2], [0, 1], SNAP);
  const r = mix(FULL, toFilm(rowPhoto(LAYOUT.row2), 0), k);
  return <Flying r={r} src={STILL.refit} slot={SHOTS.refit} pos="58% 56%" radius={18 * k} shadow={0.6 * Math.sin(k * Math.PI)} />;
};

/** Print 3: the outdoor unit, frozen on «صوّره», drops into the thread as the customer's photo (on «وأرسله»). */
const Print3: React.FC = () => {
  const f = useCurrentFrame();
  if (f < CUT.freeze3 || f >= CUT.dock3) return null;
  const hold = lerp(f, [CUT.freeze3, CUT.freeze3 + 4], [0, 1]);
  const k = lerp(f, [CUT.freeze3 + 4, CUT.dock3], [0, 1], HOUSE);
  const target = toFilm(outPhoto, scrollAt(CUT.dock3, TIMES));
  const r = mix(mix(FULL, {x: 40, y: 70, w: 1000, h: 1778}, hold), target, k);
  return <Flying r={r} src={STILL.outdoor} slot={SHOTS.outdoor} pos="50% 35%" radius={4 + 14 * k} shadow={hold * (1 - 0.5 * k)} />;
};

/** A short, soft white flash: the customer's own phone taking the picture (no viewfinder drawn). */
const Flash: React.FC = () => {
  const f = useCurrentFrame();
  const o = lerp(f, [0, 1, 6], [0, 0.55, 0]);
  return <AbsoluteFill style={{background: '#FFFFFF', opacity: o}} />;
};

// ======================================================================================
// Type and overlays
// ======================================================================================
const WHITE_SHADOW = '0 3px 18px rgba(0,0,0,0.5)';

/** One static line in the upper safe band (never word by word); the key part sweeps orange at `hotAt`. */
const TopLine: React.FC<{text: string; hot?: string; at: number; out: number; hotAt?: number; size?: number}> = ({text, hot, at, out, hotAt, size = 96}) => {
  const f = useCurrentFrame();
  const p = springIn(f, at, 30, 200, 0.6);
  const o = lerp(f, [out, out + 7], [0, 1]);
  if (p <= 0 || o >= 1) return null;
  const sweep = hot === undefined ? 0 : hotAt === undefined ? 1 : lerp(f, [hotAt, hotAt + 7], [0, 1]);
  const parts = hot ? text.split(hot) : [text];
  return (
    <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, right: 150, top: 236, fontFamily: FONT, fontWeight: 700, fontSize: size, lineHeight: 1.3, color: '#FFFFFF', textAlign: 'right', textShadow: WHITE_SHADOW, opacity: p * (1 - o), translate: `0px ${(1 - p) * 30 - o * 30}px`, filter: `blur(${(1 - p) * 6 + o * 4}px)`}}>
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

/** The lock-screen notification that drops on the phone buzz (f14). Labelled «مثال توضيحي». */
const Notification: React.FC = () => {
  const f = useCurrentFrame();
  const at = 14;
  const p = springIn(f, at, 30, 200, 0.7);
  const out = lerp(f, [CUT.freeze1 - 4, CUT.freeze1 + 6], [0, 1], HOUSE);
  if (p <= 0 || out >= 1) return null;
  const shake = f >= at && f < at + 10 ? Math.sin((f - at) * 2.6) * 4 * (1 - (f - at) / 10) : 0;
  return (
    <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, width: 870, top: 240 + (1 - p) * -300 - out * 320, translate: `${shake}px 0px`, opacity: Math.min(1, p * 1.4), boxSizing: 'border-box', padding: '26px 30px', borderRadius: 40, background: 'rgba(250,247,242,0.94)', boxShadow: '0 18px 46px rgba(0,0,0,0.4)', display: 'flex', alignItems: 'center', gap: 24}}>
      <div style={{width: 104, height: 104, borderRadius: 26, background: C.navy, display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none'}}>
        <Img src={staticFile('v2/day-09/monogram-white.png')} style={{height: 74}} />
      </div>
      <div style={{flex: 1, fontFamily: FONT, lineHeight: 1.25}}>
        <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'baseline'}}>
          <span style={{fontSize: 40, fontWeight: 700, color: C.navy}}>تاورينج ستراكشر</span>
          <span style={{fontSize: 30, fontWeight: 500, color: C.muted}}>الآن</span>
        </div>
        <div style={{fontSize: 50, fontWeight: 700, color: C.ink}}>وصلك تقرير الزيارة</div>
        <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'baseline'}}>
          <span style={{fontSize: 40, fontWeight: 500, color: C.ink, opacity: 0.8}}>صور وملاحظة من الفني</span>
          <span style={{fontSize: 30, fontWeight: 500, color: C.muted}}>مثال توضيحي</span>
        </div>
      </div>
    </div>
  );
};

/** Small white Towering mark, bottom-left inside the safe zone, on the full-frame real shots. */
const CornerMark: React.FC = () => <Img src={staticFile('v2/day-09/monogram-white.png')} style={{position: 'absolute', left: 60, top: 1392, height: 96, opacity: 0.92, filter: 'drop-shadow(0 2px 8px rgba(0,0,0,0.5))'}} />;

// ======================================================================================
// The phone layer: rises in, stays (the full-frame real shots cut over it), leans in on the note, zooms out to navy
// ======================================================================================
const PhoneLayer: React.FC = () => {
  const f = useCurrentFrame();
  if (f < CUT.phoneIn) return null;
  const rise = springIn(f, CUT.phoneIn, 30, 200, 0.8);
  const settle2 = lerp(f, [CUT.freeze2, CUT.dock2], [1.03, 1], HOUSE);
  const settle3 = f >= CUT.freeze3 ? lerp(f, [CUT.freeze3, CUT.dock3], [1.04, 1], HOUSE) : 1;
  // a slow lean toward the note card, released before the part question
  const lean = lerp(f, [A.intabah + 6, A.walaw - 6], [0, 1], HOUSE) * (1 - lerp(f, [A.walaw - 6, A.qitaa - 4], [0, 1], HOUSE));
  const out = lerp(f, [CUT.outro, CUT.end], [0, 1], (t) => t * t);
  const s = (f < CUT.refit ? 1 : f < CUT.outdoor ? settle2 : settle3) * (1 + 0.05 * lean) * (1 + 1.9 * out);
  const ty = (1 - rise) * 900;
  const navy = lerp(f, [CUT.outro + 6, CUT.end], [0, 1]);
  return (
    <AbsoluteFill style={{opacity: Math.min(1, rise * 1.5)}}>
      <AbsoluteFill style={{translate: `0px ${ty}px`, scale: `${s}`, transformOrigin: `${PH.x + PH.w / 2}px ${f >= CUT.outro ? 900 : 1010}px`}}>
        <PhoneReport f={f} t={TIMES} />
      </AbsoluteFill>
      {navy > 0 ? <AbsoluteFill style={{background: C.navy, opacity: navy}} /> : null}
    </AbsoluteFill>
  );
};

// ======================================================================================

export const Day09v3: React.FC = () => {
  const S = SHOTS;
  return (
    <AbsoluteFill style={{background: '#0B1626'}}>
      {Object.values(S).map((s) => (
        <WbFilter key={s.id} slot={s} />
      ))}

      {/* backgrounds behind the phone: each frozen photo, softened */}
      <Sequence name="frozen H15 behind the phone" from={CUT.freeze1} durationInFrames={CUT.refit - CUT.freeze1}>
        <Sequence from={-CUT.freeze1} layout="none">
          <FrozenBg src={STILL.wipe} slot={S.wipe} from={CUT.freeze1} />
        </Sequence>
      </Sequence>
      <Sequence name="frozen H14 behind the phone" from={CUT.freeze2} durationInFrames={CUT.outdoor - CUT.freeze2}>
        <Sequence from={-CUT.freeze2} layout="none">
          <FrozenBg src={STILL.refit} slot={S.refit} from={CUT.freeze2} />
        </Sequence>
      </Sequence>
      <Sequence name="frozen S07 behind the phone" from={CUT.freeze3} durationInFrames={CUT.end - CUT.freeze3}>
        <Sequence from={-CUT.freeze3} layout="none">
          <FrozenBg src={STILL.outdoor} slot={S.outdoor} from={CUT.freeze3} scale={1.05} />
        </Sequence>
      </Sequence>

      <PhoneLayer />

      {/* real, full frame (they cut over the phone) */}
      <Sequence name="real: A05 courtyard (toolbox set down)" durationInFrames={CUT.wipe}>
        <Clip slot={S.courtyard} trim={4} dur={CUT.wipe} push={[1.06, 1.0]} origin="45% 60%" />
      </Sequence>
      <Sequence name="real: H15 wipe (half speed) until the freeze" from={CUT.wipe} durationInFrames={CUT.freeze1 - CUT.wipe}>
        <Clip slot={S.wipe} trim={WIPE_FREEZE - (CUT.freeze1 - CUT.wipe)} dur={CUT.freeze1 - CUT.wipe} />
      </Sequence>
      <Sequence name="mark (hook)" durationInFrames={CUT.freeze1}>
        <CornerMark />
      </Sequence>
      <Sequence name="real: H14 driver on the cover until the freeze" from={CUT.refit} durationInFrames={CUT.freeze2 - CUT.refit}>
        <Clip slot={S.refit} trim={REFIT_FREEZE - (CUT.freeze2 - CUT.refit)} dur={CUT.freeze2 - CUT.refit} push={[1.0, 1.04]} origin="62% 58%" />
        <CornerMark />
      </Sequence>
      <Sequence name="real: S07 dusty outdoor unit until «صوّره»" from={CUT.outdoor} durationInFrames={CUT.freeze3 - CUT.outdoor}>
        <Clip slot={S.outdoor} trim={OUTDOOR_FREEZE - (CUT.freeze3 - CUT.outdoor)} dur={CUT.freeze3 - CUT.outdoor} push={[1.06, 1.0]} origin="55% 40%" />
        <CornerMark />
      </Sequence>

      <Print1 />
      <Print2 />
      <Print3 />
      <Sequence name="shutter flash on «صوّره» (shutter SFX 18.69 s)" from={CUT.freeze3} durationInFrames={6}>
        <Flash />
      </Sequence>

      {/* type */}
      <Sequence name="notification" durationInFrames={CUT.freeze1 + 8}>
        <Notification />
      </Sequence>
      <TopLine text="كل خطوة… بصورة" hot="بصورة" at={A.baad} hotAt={CUT.dock1} out={CUT.refit - 7} />
      <TopLine text="ملاحظاته مكتوبة" hot="مكتوبة" at={A.wakul} hotAt={A.intabah + 2} out={A.walaw - 8} />
      <TopLine text="ما نركّب شي إلا بموافقتك" hot="بموافقتك" at={A.walaw} hotAt={A.lak} out={CUT.outdoor - 6} size={74} />

      <Sequence name="end card" from={CUT.end}>
        <EndCard09v3 />
      </Sequence>
      <Grain opacity={0.035} />
      <Audio name="mix v3 (VO Ziyad + bed + real-object SFX)" src={staticFile('v2/day-09/v3/mix-v3.wav')} />
    </AbsoluteFill>
  );
};
