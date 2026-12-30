import React from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {Audio} from '@remotion/media';
import {C, FONT} from '../../lib/brand';
import tlJson from '../../../public/v2/day-09/timeline.json';
import {makeTimeline, Timeline} from '../lib/timeline';
import {HOUSE, SNAP, lerp, springIn} from '../lib/motion';
import {Grain} from '../lib/fx';
import {Slot} from '../day01v4/shots';
import {WbFilter, gradeOf} from '../day01v4/Real';
import {EndCardV4} from '../day01v4/EndCardV4';
import {SHOTS, SCREWS_FREEZE, SCREWS_IN, WIPE_FREEZE} from './shots';
import {LAYOUT, PH, PhoneReport, ReportTimes, photoRect} from './Report';

/*
 * Day 09 v2 «تقرير بالصور» - Fri 8 Jan 2027. No offer, no price.
 * One idea: the real footage freezes into photo prints, and the prints become the pages of the visit report.
 *   0.0  the crew leave a night courtyard (A05); the report notification drops on the buzz.
 *   2.2  «وش تعرف عن اللي سوّاه؟»: the final wipe of the AC (H15) - it freezes into a print, the print drops
 *        into the report (drawn phone, «مثال توضيحي») on «تقرير».
 *   7.7  «سوّينا»: the camera dives into that print and it plays again (the cloth sound); then the panel screws
 *        (H14) freeze on the panel snap and fly back in as the second print.
 *   9.7  the technician's note (A04 still, an orange ring), 13.3 the part photo (H12 still) with the decision
 *        buttons; «والقرار» presses «أفكّر فيها».
 *  16.9  the viewer's own camera on a real majlis AC (H04 still), «؟» draws, shutter, sent on WhatsApp.
 *  21.1  end card (EndCardV4, no offer pill).
 * Every time is read from public/v2/day-09/timeline.json (the sound team's word times). The picture follows the
 * sound team's finished mix (mix.wav = videos/v2/day-09/audio/mix-preview.wav): footage audio is stripped.
 */
const T = makeTimeline(tlJson as unknown as Timeline);
export const DAY09V2_FRAMES = T.frames; // 723 (24.1 s)

const A = {
  wsh: T.word(1, 'وش'), // 68
  sawwah: T.word(1, 'سوّاه؟', 'end'), // 104
  baad: T.word(2, 'بعد'), // 124
  taqrir: T.word(2, 'تقرير'), // 188
  sawwayna: T.word(2, 'سوّينا'), // 233
  l2end: T.line(2, 'end'), // 262
  wakul: T.word(3, 'وكل'), // 291
  intabah: T.word(3, 'انتبه'), // 317
  l3end: T.line(3, 'end'), // 352
  walaw: T.word(4, 'ولو'), // 384
  qitaa: T.word(4, 'قطعة؟'), // 399
  walqarar: T.word(4, 'والقرار'), // 463
  lak: T.word(4, 'لك', 'start', 1), // 480
  fih: T.word(5, 'فيه'), // 507
  muhayyirak: T.word(5, 'محيّرك'), // 519
  sawwirh: T.word(5, 'صوّره،'), // 561
  arsilh: T.word(5, 'وأرسله'), // 582
  whatsapp: T.word(5, 'واتساب.'), // 603
  l5end: T.line(5, 'end'), // 618
};

const CUT = {
  wipe: A.wsh - 2, // 66: courtyard -> the wipe, on «وش»
  freeze1: A.sawwah + 4, // 108: the wipe freezes into a print (the bed enters at 3.76 s)
  phoneIn: A.baad - 2, // 122
  fly1: A.taqrir - 16, // 172
  dock1: A.taqrir, // 188: print 1 lands, ping
  dive1: A.sawwayna - 2, // 231: dive into print 1, it plays again (cloth wipe at 233)
  screws: A.sawwayna + 22, // 255: cut to the panel screws
  freeze2: 275, // 9.17 s: the panel snap = the second freeze
  dock2: 297,
  note: A.intabah, // 317: ping
  part: A.qitaa, // 399: ping
  camera: A.fih - 2, // 505
  outro: A.l5end - 6, // 612
  end: T.endCard, // 633
};

const TIMES: ReportTimes = {
  dock1: CUT.dock1,
  dock2: CUT.dock2,
  note: CUT.note,
  ring: CUT.note + 7,
  scroll1: CUT.note,
  part: CUT.part,
  scroll2: CUT.part,
  tap: A.walqarar - 4,
  reply: A.walqarar,
  camera: CUT.camera,
  q: A.muhayyirak,
  shutter: A.sawwirh,
  send: A.arsilh,
  ticks: A.whatsapp,
};

type Rect = {x: number; y: number; w: number; h: number};
const FULL: Rect = {x: 0, y: 0, w: 1080, h: 1920};
const mix = (a: Rect, b: Rect, t: number): Rect => ({x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t, w: a.w + (b.w - a.w) * t, h: a.h + (b.h - a.h) * t});

// ======================================================================================
// Real pictures
// ======================================================================================
/** A full-frame graded clip; `trim` = file frames skipped. Use inside a Sequence. */
const Clip: React.FC<{slot: Slot; trim: number; rate?: number; push?: [number, number]; dur: number; origin?: string; blur?: number; dim?: number}> = ({slot, trim, rate = 1, push = [1, 1], dur, origin = '50% 50%', blur = 0, dim = 0}) => {
  const f = useCurrentFrame();
  const s = lerp(f, [0, dur], push);
  const extra = [blur ? `blur(${blur}px)` : '', dim ? `brightness(${1 - dim})` : ''].join(' ');
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <AbsoluteFill style={{scale: `${s * (blur ? 1.08 : 1)}`, transformOrigin: origin}}>
        <OffthreadVideo src={staticFile(slot.file)} muted trimBefore={trim} playbackRate={rate} style={{width: 1080, height: 1920, objectFit: 'cover', filter: gradeOf(slot, extra)}} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/** A frozen print, full frame, behind the phone: it softens and dims as the phone comes up. */
const FrozenBg: React.FC<{src: string; slot: Slot; from: number}> = ({src, slot, from}) => {
  const f = useCurrentFrame();
  const k = lerp(f, [from, from + 16], [0, 1], HOUSE);
  const drift = Math.sin(f / 40) * 6;
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <Img src={staticFile(src)} style={{width: 1080, height: 1920, objectFit: 'cover', scale: `${1 + 0.1 * k}`, translate: `${drift}px 0px`, filter: gradeOf(slot, `blur(${22 * k}px) brightness(${1 - 0.42 * k})`)}} />
    </AbsoluteFill>
  );
};

/** A print in flight: white paper margin, soft shadow, a small tilt; its picture is the frozen frame. */
const PrintCard: React.FC<{r: Rect; src: string; slot: Slot; border: number; rot: number; pos: string; radius?: number; shadow?: number}> = ({r, src, slot, border, rot, pos, radius = 18, shadow = 1}) => (
  <div
    style={{
      position: 'absolute',
      left: r.x - border,
      top: r.y - border,
      width: r.w + border * 2,
      height: r.h + border * 2,
      padding: border,
      background: '#FBF8F2',
      borderRadius: radius * (border > 1 ? 0.4 : 1),
      rotate: `${rot}deg`,
      boxShadow: `0 ${30 * shadow}px ${70 * shadow}px rgba(0,0,0,${0.45 * shadow})`,
      boxSizing: 'border-box',
    }}
  >
    <div style={{width: r.w, height: r.h, overflow: 'hidden', borderRadius: radius * (border > 1 ? 0.3 : 1)}}>
      <Img src={staticFile(src)} style={{width: r.w, height: r.h, objectFit: 'cover', objectPosition: pos, filter: gradeOf(slot)}} />
    </div>
  </div>
);

const HOVER1: Rect = {x: 320, y: 520, w: 420, h: 747};
const SLOT1 = photoRect(LAYOUT.row1);
const SLOT2 = photoRect(LAYOUT.row2);
const HOVER2: Rect = {x: 330, y: 560, w: 400, h: 711};

/** Print 1: the wipe's frozen frame lifts off the screen (f108), hovers over the rising phone, lands on «تقرير». */
const Print1: React.FC = () => {
  const f = useCurrentFrame();
  if (f < CUT.freeze1 || f >= CUT.dock1 + 1) return null;
  const lift = lerp(f, [CUT.freeze1, CUT.freeze1 + 14], [0, 1], HOUSE);
  const fly = lerp(f, [CUT.fly1, CUT.dock1], [0, 1], HOUSE);
  const drift = {x: Math.sin((f - CUT.freeze1) / 18) * 6 * (1 - fly), y: Math.cos((f - CUT.freeze1) / 23) * 5 * (1 - fly)};
  let r = mix(FULL, HOVER1, lift);
  r = mix(r, SLOT1, fly);
  r = {...r, x: r.x + drift.x, y: r.y + drift.y};
  return <PrintCard r={r} src="v2/day-09/stills/print-H15.jpg" slot={SHOTS.wipe} border={16 * lift * (1 - fly)} rot={-2.5 * lift * (1 - fly) + 1.2 * Math.sin(fly * Math.PI)} pos="50% 22%" shadow={lift * (1 - 0.6 * fly)} />;
};

/** Dive 1: the camera pushes into print 1 in the report; it opens to full frame and the wipe plays on. */
const Dive1: React.FC = () => {
  const t = useCurrentFrame(); // local: 0 = CUT.dive1
  const k = lerp(t, [0, 12], [0, 1], SNAP);
  const r = mix(SLOT1, FULL, k);
  // the 9:16 picture inside the (square -> 9:16) window, cover-fitted, anchored 22 % from the top like the print
  const iw = Math.max(r.w, r.h * 0.5625);
  const ih = iw / 0.5625;
  return (
    <div style={{position: 'absolute', left: r.x, top: r.y, width: r.w, height: r.h, overflow: 'hidden', borderRadius: 18 * (1 - k), boxShadow: k < 1 ? '0 20px 60px rgba(0,0,0,0.45)' : undefined}}>
      <div style={{position: 'absolute', left: (r.w - iw) / 2, top: -(ih - r.h) * 0.22, width: iw, height: ih}}>
        <OffthreadVideo src={staticFile(SHOTS.wipe.file)} muted trimBefore={WIPE_FREEZE} style={{width: '100%', height: '100%', objectFit: 'cover', filter: gradeOf(SHOTS.wipe)}} />
      </div>
    </div>
  );
};

/** Print 2: the screws shot freezes on the panel snap, shrinks to a print and flies back into row 2. */
const Print2: React.FC = () => {
  const f = useCurrentFrame();
  if (f < CUT.freeze2 || f >= CUT.dock2 + 1) return null;
  const lift = lerp(f, [CUT.freeze2, CUT.freeze2 + 9], [0, 1], HOUSE);
  const fly = lerp(f, [CUT.freeze2 + 8, CUT.dock2], [0, 1], HOUSE);
  let r = mix(FULL, HOVER2, lift);
  r = mix(r, SLOT2, fly);
  return <PrintCard r={r} src="v2/day-09/stills/print-H14.jpg" slot={SHOTS.screws} border={14 * lift * (1 - fly)} rot={2 * lift * (1 - fly)} pos="50% 0%" shadow={lift * (1 - 0.6 * fly)} />;
};

// ======================================================================================
// Type and overlays
// ======================================================================================
const WHITE_SHADOW = '0 3px 18px rgba(0,0,0,0.5)';

/** One static line in the upper safe band (never word by word); the key part sweeps orange at `hotAt`. */
const TopLine: React.FC<{text: string; hot?: string; at: number; out: number; hotAt?: number; size?: number}> = ({text, hot, at, out, hotAt, size = 100}) => {
  const f = useCurrentFrame();
  const p = springIn(f, at, 30, 200, 0.6);
  const o = lerp(f, [out, out + 7], [0, 1]);
  if (p <= 0 || o >= 1) return null;
  const sweep = hot === undefined ? 0 : hotAt === undefined ? 1 : lerp(f, [hotAt, hotAt + 7], [0, 1]);
  const parts = hot ? text.split(hot) : [text];
  return (
    <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, right: 150, top: 240, fontFamily: FONT, fontWeight: 700, fontSize: size, lineHeight: 1.3, color: '#FFFFFF', textAlign: 'right', textShadow: WHITE_SHADOW, opacity: p * (1 - o), translate: `0px ${(1 - p) * 30 - o * 30}px`, filter: `blur(${(1 - p) * 6 + o * 4}px)`}}>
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
          <span style={{fontSize: 40, fontWeight: 500, color: C.ink, opacity: 0.8}}>٤ صور وملاحظة</span>
          <span style={{fontSize: 30, fontWeight: 500, color: C.muted}}>مثال توضيحي</span>
        </div>
      </div>
    </div>
  );
};

/** Small white Towering mark, bottom-left inside the safe zone, on the full-frame real shots. */
const CornerMark: React.FC = () => <Img src={staticFile('v2/day-09/monogram-white.png')} style={{position: 'absolute', left: 60, top: 1392, height: 96, opacity: 0.92, filter: 'drop-shadow(0 2px 8px rgba(0,0,0,0.5))'}} />;

// ======================================================================================
// The phone layer: rises in, leaves for the dive, comes back, pushes into the note, zooms into the end card
// ======================================================================================
const PhoneLayer: React.FC = () => {
  const f = useCurrentFrame();
  const rise = springIn(f, CUT.phoneIn, 30, 200, 0.8);
  const back = lerp(f, [CUT.freeze2 + 2, CUT.freeze2 + 14], [0, 1], HOUSE);
  const visible = f < CUT.dive1 + 12 || f >= CUT.freeze2 + 2;
  if (!visible) return null;
  const inP = f < CUT.freeze2 ? rise : back;
  // a slow push toward the note card through the dive-2 gap, released before the part
  const push = lerp(f, [CUT.note + 10, A.l3end + 14], [0, 1], HOUSE) * (1 - lerp(f, [A.walaw - 10, A.walaw + 2], [0, 1], HOUSE));
  const out = lerp(f, [CUT.outro, CUT.end], [0, 1], (t) => t * t);
  const s = (f < CUT.freeze2 ? 1 : 1.06 - 0.06 * back) * (1 + 0.06 * push) * (1 + 1.9 * out);
  const ty = f < CUT.freeze2 ? (1 - rise) * 900 : 0;
  const navy = lerp(f, [CUT.outro + 6, CUT.end], [0, 1]);
  return (
    <AbsoluteFill style={{opacity: f < CUT.freeze2 ? Math.min(1, rise * 1.5) : back}}>
      <AbsoluteFill style={{translate: `0px ${ty}px`, scale: `${s}`, transformOrigin: `${PH.x + PH.w / 2}px 1000px`}}>
        <PhoneReport f={f} t={TIMES} />
      </AbsoluteFill>
      {navy > 0 ? <AbsoluteFill style={{background: C.navy, opacity: navy}} /> : null}
    </AbsoluteFill>
  );
};

// ======================================================================================

export const Day09v2: React.FC = () => {
  const S = SHOTS;
  return (
    <AbsoluteFill style={{background: '#0B1626'}}>
      {Object.values(S).map((s) => (
        <WbFilter key={s.id} slot={s} />
      ))}

      {/* L1: real night courtyard, then the real wipe */}
      <Sequence name="real: A05 courtyard (crew leave)" durationInFrames={CUT.wipe}>
        <Clip slot={S.courtyard} trim={4} dur={CUT.wipe} push={[1.06, 1.0]} origin="45% 60%" />
      </Sequence>
      <Sequence name="real: H15 wipe (half speed) until the freeze" from={CUT.wipe} durationInFrames={CUT.freeze1 - CUT.wipe}>
        <Clip slot={S.wipe} trim={WIPE_FREEZE - (CUT.freeze1 - CUT.wipe)} dur={CUT.freeze1 - CUT.wipe} />
      </Sequence>
      <Sequence name="mark on real shots (hook)" durationInFrames={CUT.freeze1}>
        <CornerMark />
      </Sequence>

      {/* L2: the frozen wipe behind the report */}
      <Sequence name="frozen H15 behind the phone" from={CUT.freeze1} durationInFrames={CUT.dive1 + 12 - CUT.freeze1}>
        <Sequence from={-CUT.freeze1} layout="none">
          <FrozenBg src="v2/day-09/stills/print-H15.jpg" slot={S.wipe} from={CUT.freeze1} />
        </Sequence>
      </Sequence>

      {/* the frozen screws behind the report, then the room behind the camera */}
      <Sequence name="frozen H14 behind the phone" from={CUT.freeze2} durationInFrames={CUT.camera + 6 - CUT.freeze2}>
        <Sequence from={-CUT.freeze2} layout="none">
          <FrozenBg src="v2/day-09/stills/print-H14.jpg" slot={S.screws} from={CUT.freeze2} />
        </Sequence>
      </Sequence>
      <Sequence name="H04 majlis, blurred, behind the camera" from={CUT.camera} durationInFrames={CUT.end - CUT.camera}>
        <CamBg />
      </Sequence>

      <PhoneLayer />
      <Print1 />

      {/* dive 1 into print 1, then the screws, full frame */}
      <Sequence name="dive into print 1: H15 plays on" from={CUT.dive1} durationInFrames={CUT.screws - CUT.dive1}>
        <Dive1 />
      </Sequence>
      <Sequence name="real: H14 panel screws until the snap" from={CUT.screws} durationInFrames={CUT.freeze2 - CUT.screws}>
        <Clip slot={S.screws} trim={SCREWS_FREEZE - (CUT.freeze2 - CUT.screws)} dur={CUT.freeze2 - CUT.screws} push={[1.0, 1.03]} origin="40% 20%" />
      </Sequence>
      <Sequence name="mark on real shots (dive)" from={CUT.dive1 + 12} durationInFrames={CUT.freeze2 - CUT.dive1 - 12}>
        <CornerMark />
      </Sequence>
      <Print2 />

      {/* type */}
      <Sequence name="notification" durationInFrames={CUT.freeze1 + 8}>
        <Notification />
      </Sequence>
      <TopLine text="كل خطوة… بصورة" hot="بصورة" at={A.baad} hotAt={CUT.dock1} out={CUT.dive1 - 6} />
      <TopLine text="ملاحظاته مكتوبة" hot="مكتوبة" at={A.wakul} hotAt={CUT.note + 2} out={A.walaw - 8} />
      <TopLine text="ما نركّب شي إلا بموافقتك" hot="بموافقتك" at={A.walaw} hotAt={A.lak} out={CUT.camera - 4} size={74} />

      <Sequence name="end card" from={CUT.end}>
        <EndCardV4 />
      </Sequence>
      <Grain opacity={0.035} />
      <Audio name="mix (VO Ziyad + bed + real-object SFX, sound team)" src={staticFile('v2/day-09/mix.wav')} />
    </AbsoluteFill>
  );
};

const CamBg: React.FC = () => {
  const f = useCurrentFrame();
  const fade = lerp(f, [0, 6], [0, 1]);
  return (
    <AbsoluteFill style={{opacity: fade}}>
      <Clip slot={SHOTS.room} trim={9} rate={0.45} dur={CUT.end - CUT.camera} blur={26} dim={0.45} />
    </AbsoluteFill>
  );
};
