import React from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {Audio} from '@remotion/media';
import {evolvePath} from '@remotion/paths';
import {C, FONT} from '../../lib/brand';
import tlJson from '../../../public/v2/day-01/timeline.json';
import {makeTimeline, Timeline} from '../lib/timeline';
import {lerp, pop, springIn, dbToGain} from '../lib/motion';
import {Grain} from '../lib/fx';
import {CueTrack, Cue, MusicBed} from '../lib/sound';
import {SLOTS} from './shots';
import {RealShot, SlotVideo, WbFilter, gradeOf, trimOf} from './Real';
import {MixerMacro} from './RealMacro';
import {Bubble, PhoneScreen} from './PhoneScreen';
import {EndCardV5} from './EndCardV5';

/*
 * Day 01 v6 «قائمة بعدين» - 31 Dec 2026. v6 = v5 with a new opening (0-5.73 s): spout-tip close-up cut on «وللحين»
 * to the mixer, a shaded lens drop instead of the drawn icon, the «بعدين» note slapping on on «بعدين». Rest = v5.
 * v5 notes:
 * Opens on the real kitchen mixer from frame 0 (bottle removed, fast push-in, rack focus, a drawn drop that
 * falls on each drip sound, labelled «المشاهد توضيحية»), then the real door arrival H01 ONCE, as the payoff on «زيارة», the scope and the written approval in one phone screen that turns into the
 * camera for the CTA, the crew leaving, the end card. Every cut reads timeline.json. No word-by-word type.
 */
const T = makeTimeline(tlJson as unknown as Timeline);
export const DAY01V6_FRAMES = T.frames; // 750 (25.0 s)

const A = {
  walilheen: T.word(1, 'وللحين'),
  hanafiya: T.word(1, 'الحنفية'),
  baadeen1: T.word(1, 'بعدين'),
  tanqqut: T.word(1, 'تنقّط؟'),
  ziyara: T.word(2, 'زيارة'),
  tkhallis: T.word(2, 'تخلّص'),
  qaima: T.word(2, 'قائمة'),
  thalath: T.word(2, 'ثلاث'),
  islahat: T.word(2, 'إصلاحات'),
  ghaseel: T.word(2, 'وغسيل'),
  mukayifat: T.word(2, 'مكيفات،'),
  fahs: T.word(2, 'وفحص'),
  sibaka: T.word(2, 'للسباكة'),
  sakhan: T.word(2, 'والسخان.'),
  qabl: T.word(3, 'قبل'),
  naakid: T.word(3, 'نأكد'),
  walqita: T.word(3, 'والقطع'),
  bimuwafaqa: T.word(3, 'بموافقتك'),
  maktuba: T.word(3, 'المكتوبة.'),
  maktubaEnd: T.word(3, 'المكتوبة.', 'end'),
  sawwirha: T.word(4, 'صوّرها'),
  arsilha: T.word(4, 'وأرسلها'),
  whatsapp: T.word(4, 'واتساب.'),
  l4end: T.line(4, 'end'),
};

// ---- the cut list (frames): cuts sit 2 frames before their anchor word unless noted ----
const CUT = {
  door: A.ziyara - 2, // 172: the last drip sound = the cut to the real door (its only appearance)
  sofa: A.tkhallis - 2, // 202
  toolbox: A.thalath - 2, // 256: the lid lets go a frame after the cut
  acCover: A.ghaseel - 2, // 303
  acSpray: A.ghaseel + 28, // 333
  trap: A.fahs - 2, // 367
  heater: A.sakhan - 2, // 399
  chat: A.qabl - 2, // 431: phone screen (L3 + L4)
  leave: A.l4end - 6, // 638: crew leaving at night, after «واتساب» has landed and its ticks turned
  doorClose: A.l4end - 2, // 642: navy door leaf swings closed over the doorway shot
  end: A.l4end + 16, // 660: end card
};
const PHONE = {
  camera: A.maktubaEnd + 3, // 566: after «المكتوبة» is spoken, the screen becomes the camera
  shutter: A.sawwirha + 3, // 584: on the stressed syllable of «صوّرها»
  send: A.arsilha, // 603: the photo flies into the chat on «وأرسلها»
  ticks: A.whatsapp + 2, // 631: sent ticks on «واتساب»
};
const DROP1 = A.tanqqut; // 141: drip sound + the orange sweep on «تنقّط»
// v6: the opening is two shots: the spout-tip close-up, cut on «وللحين» to the mixer; the note slaps on on «بعدين»
const CUT_A = A.walilheen - 2; // 58
const NOTE_LAND = A.baadeen1 + 1; // 130
// the drawn drops land (and the drip sound plays) on these frames: cold open, «الحنفية», «تنقّط», and the cut
const DRIPS = {open: 8, hanafiya: 87, tanqqut: DROP1, cut: CUT.door};
const STRIKE = A.sakhan + 8; // 409: «بعدين» struck through when the last check lands

// ======================================================================================
// Type: one static line at a time (never word by word)
// ======================================================================================
const StaticLine: React.FC<{
  text: string;
  hot?: string;
  at: number;
  out?: number;
  size?: number;
  color?: string;
  hotAt?: number;
  shadow?: string;
}> = ({text, hot, at, out, size = 112, color = C.navy, hotAt, shadow}) => {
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
        top: 236,
        fontFamily: FONT,
        fontWeight: 700,
        fontSize: size,
        lineHeight: 1.3,
        color,
        textAlign: 'right',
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

const WHITE_SHADOW = '0 3px 18px rgba(0,0,0,0.45)';
const NAVY_SHADOW = '0 2px 14px rgba(255,248,236,0.55)';

// ======================================================================================
// The visit list: «بعدين» note + four checks, the note struck through on the last check
// ======================================================================================
const Row: React.FC<{text: string; at: number; f: number}> = ({text, at, f}) => {
  const p = springIn(f, at - 3, 30);
  if (p <= 0) return null;
  const c = pop(f, at);
  const tick = 'M22 37 L32 47 L50 27';
  const ev = evolvePath(lerp(f, [at + 2, at + 9], [0, 1]), tick);
  return (
    <div dir="rtl" style={{display: 'flex', alignItems: 'center', gap: 14, height: 84, opacity: p, translate: `${(1 - p) * 60}px 0px`}}>
      <svg width={68} height={68} viewBox="0 0 72 72" style={{flex: 'none', overflow: 'visible'}}>
        <g transform={`translate(36 36) scale(${Math.max(0, c)}) translate(-36 -36)`}>
          <circle cx={36} cy={36} r={32} fill="#FFFFFF" />
          <circle cx={36} cy={36} r={28} fill={C.orange} />
          <path d={tick} fill="none" stroke="#FFFFFF" strokeWidth={6.5} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
        </g>
      </svg>
      <div style={{height: 72, padding: '0 26px', borderRadius: 36, background: 'rgba(20,56,92,0.92)', color: '#FFFFFF', fontFamily: FONT, fontWeight: 700, fontSize: 44, lineHeight: '70px', whiteSpace: 'nowrap', boxShadow: '0 8px 22px rgba(0,0,0,0.25)'}}>
        {text}
      </div>
    </div>
  );
};

const ROWS = [
  {t: '٣ إصلاحات صغيرة', at: A.islahat},
  {t: 'غسيل لين ٤ مكيفات', at: A.mukayifat},
  {t: 'السباكة', at: A.sibaka},
  {t: 'السخان', at: A.sakhan},
];

/** The paper «بعدين» note as the list's header: slaps on with «قائمة», gets a marker line through it on the last check. */
const ListNote: React.FC<{f: number}> = ({f}) => {
  if (f < A.qaima) return null;
  const slap = pop(f, A.qaima);
  const s = 150;
  const strike = 'M 22 84 C 52 78, 92 70, 132 66';
  const ev = evolvePath(lerp(f, [STRIKE, STRIKE + 5], [0, 1], (t) => 1 - (1 - t) * (1 - t)), strike);
  const settle = f >= STRIKE ? Math.sin(Math.min(1, (f - STRIKE) / 8) * Math.PI) * Math.exp(-(f - STRIKE) / 10) : 0;
  return (
    <div style={{position: 'absolute', left: 830 - s / 2, top: 1012 - s / 2, width: s, height: s, rotate: `${5 + 3 * settle}deg`, scale: `${0.7 + 0.3 * Math.min(1.1, slap)}`, opacity: Math.min(1, slap * 2)}}>
      <svg width={s} height={s} viewBox="0 0 150 150" style={{overflow: 'visible'}}>
        <defs>
          <linearGradient id="lnote" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#F28A52" />
            <stop offset="0.5" stopColor="#E2622C" />
            <stop offset="1" stopColor="#C94F1E" />
          </linearGradient>
        </defs>
        <path d="M 4 10 H 150 V 154 H 30 L 4 128 Z" fill="#000" opacity={0.28} />
        <path d="M 0 0 H 146 V 146 H 26 L 0 120 Z" fill="url(#lnote)" />
        <rect x={0} y={0} width={146} height={20} fill="#000" opacity={0.07} />
        <path d="M 0 120 L 26 146 Q 6 140 0 120 Z" fill="#F6B38C" />
        <text x={74} y={90} textAnchor="middle" direction="rtl" fontFamily={FONT} fontWeight={700} fontSize={44} fill="#2A140A" transform="rotate(-4 74 80)">
          بعدين
        </text>
        <path d={strike} fill="none" stroke={C.navy} strokeWidth={9} strokeLinecap="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
      </svg>
    </div>
  );
};

const VisitList: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <ListNote f={f} />
      <div style={{position: 'absolute', right: 150, top: 1108, display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 6}}>
        {ROWS.map((r) => (
          <Row key={r.t} text={r.t} at={r.at} f={f} />
        ))}
      </div>
    </AbsoluteFill>
  );
};

/** Small white Towering mark, bottom-left inside the safe zone, on the real shots from ~7.5 s. */
const CornerMark: React.FC<{from: number}> = ({from}) => {
  const f = useCurrentFrame();
  const o = lerp(f, [from, from + 8], [0, 0.92]);
  if (o <= 0) return null;
  return <Img src={staticFile('v2/day-01/v4/monogram-white.png')} style={{position: 'absolute', left: 60, top: 1392, height: 96, opacity: o, filter: 'drop-shadow(0 2px 8px rgba(0,0,0,0.45))'}} />;
};

// ======================================================================================
// «وفحص للسباكة»: the low-res under-sink clip as one clean inset (no tilt, no border), over its own blur
// ======================================================================================
const TrapInset: React.FC<{dur: number}> = ({dur}) => {
  const f = useCurrentFrame();
  const slot = SLOTS.trap;
  const p = springIn(f, 0, 30, 200, 0.6);
  const crop = {y: 390, h: 470, w: 484};
  const k = 1.281; // 484 -> 620 px
  const W = Math.round(crop.w * k);
  const H = Math.round(crop.h * k);
  const push = 1 + 0.03 * lerp(f, [0, dur], [0, 1]);
  return (
    <AbsoluteFill>
      <WbFilter slot={slot} />
      <AbsoluteFill style={{overflow: 'hidden'}}>
        <OffthreadVideo src={staticFile(slot.file)} muted trimBefore={trimOf(slot)} style={{width: 1080, height: 1920, objectFit: 'cover', filter: gradeOf(slot, 'blur(28px) brightness(0.62)'), scale: '1.1'}} />
      </AbsoluteFill>
      <div style={{position: 'absolute', left: 170, top: 300, width: W, height: H, overflow: 'hidden', borderRadius: 22, boxShadow: '0 26px 60px rgba(0,0,0,0.45)', opacity: Math.min(1, p * 1.4), translate: `0px ${(1 - p) * 40}px`}}>
        <OffthreadVideo
          src={staticFile(slot.file)}
          muted
          trimBefore={trimOf(slot)}
          style={{position: 'absolute', left: 0, top: -crop.y * k, width: crop.w * k, height: 860 * k, filter: gradeOf(slot), scale: `${push}`, transformOrigin: '50% 60%'}}
        />
      </div>
    </AbsoluteFill>
  );
};

// ======================================================================================
// L3 + L4: the phone screen
// ======================================================================================
const PRE = CUT.chat - 60; // already in the thread when the phone comes on screen
const MSGS: Bubble[] = [
  // earlier in the (illustrative) thread, so the screen is full from its first frame
  {at: PRE, side: 'in', est: 60, chip: 'اليوم'},
  {at: PRE, side: 'out', est: 200, text: 'السلام عليكم، حيّنا الياسمين. تقدرون تجون هالأسبوع؟', ticksAt: PRE},
  {at: PRE, side: 'in', est: 200, text: 'وعليكم السلام، حيّاك. وش اللي تبي ينصلح؟'},
  {at: PRE, side: 'out', est: 130, text: 'أرسلت لكم الصور', ticksAt: PRE},
  {at: A.qabl, side: 'out', est: 130, text: 'الحنفية والشطّاف والمقبض', ticksAt: A.naakid - 4},
  {at: A.naakid, side: 'in', est: 130, text: 'الثلاثة تنصلح بالزيارة'},
  {at: A.walqita, side: 'in', est: 450, photo: {src: 'v2/day-01/v4/chat-part-trap.jpg', w: 400, h: 300}, text: 'القطعة هذي تحتاج تبديل. نركّبها؟'},
  {at: A.bimuwafaqa + 10, side: 'out', est: 130, text: 'موافق', ticksAt: A.maktuba},
  {at: PHONE.send, side: 'out', est: 490, photo: {src: 'v2/day-01/v5/camera-ac-h02.jpg', w: 400, h: 416}, flyIn: true, ticksAt: PHONE.ticks},
];

const PhoneBeat: React.FC = () => {
  const g = useCurrentFrame();
  const f = g + CUT.chat;
  const inP = springIn(g, 0, 30, 200, 0.8);
  return (
    <AbsoluteFill>
      <SlotVideo slot={SLOTS.chatBg} dur={CUT.leave - CUT.chat} blur={26} dim={0.42} />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(8,16,28,0.6) 0%, rgba(8,16,28,0.25) 40%, rgba(8,16,28,0.5) 100%)'}} />
      <AbsoluteFill style={{translate: `0px ${(1 - inP) * 220}px`, opacity: Math.min(1, inP * 1.6)}}>
        <Sequence from={-CUT.chat} layout="none">
          <PhoneScreen msgs={MSGS} cameraOpen={PHONE.camera} shutter={PHONE.shutter} backToChat={PHONE.send} />
        </Sequence>
      </AbsoluteFill>
      <Sequence from={-CUT.chat} layout="none">
        <StaticLine text="نتفق أول" hot="أول" at={A.qabl + 1} out={A.walqita - 6} color="#FFFFFF" shadow={WHITE_SHADOW} />
        <StaticLine text="القطع بموافقتك المكتوبة" hot="بموافقتك المكتوبة" at={A.walqita} hotAt={A.bimuwafaqa + 10} out={PHONE.camera - 4} size={84} color="#FFFFFF" shadow={WHITE_SHADOW} />
        <StaticLine text="صورة وحدة تكفي" hot="وحدة" at={PHONE.camera + 2} size={96} color="#FFFFFF" shadow={WHITE_SHADOW} />
      </Sequence>
    </AbsoluteFill>
  );
};

/** L4 -> end card: the dark door leaf swings closed from the right over the doorway shot and becomes the navy card. */
const DoorClose: React.FC = () => {
  const f = useCurrentFrame();
  const dur = CUT.end - CUT.doorClose;
  const p = lerp(f, [0, dur], [0, 1], (t) => t * t * (3 - 2 * t));
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div style={{position: 'absolute', top: 0, bottom: 0, left: 1080 * (1 - p), width: 1200, background: `linear-gradient(90deg, #0B2036 0px, ${C.navy} 46px, ${C.navy} 100%)`, boxShadow: '-40px 0 60px rgba(0,0,0,0.45)'}} />
    </AbsoluteFill>
  );
};

// ======================================================================================
// Sound: VO, the music bed raised under the voice, and only real-object sounds. Footage audio stripped.
// ======================================================================================
const V4 = 'v2/day-01/v4/sfx/';
const CUES: Cue[] = [
  {sfx: 'note-peel', at: NOTE_LAND, lead: 3, gainDb: -15, rate: 0.95, why: 'v6: the «بعدين» note slaps onto the mixer neck on «بعدين» (onset = its landing frame)'},
  {sfx: 'drip', at: DRIPS.open, gainDb: -8, why: 'cold open: the first drawn drop lands at 0.27 s, before «آخر» settles'},
  {sfx: 'drip', at: DRIPS.hanafiya, gainDb: -11, why: 'second drawn drop lands on «الحنفية» (2.89 s)'},
  {sfx: 'drip', at: DRIPS.tanqqut, gainDb: -8, why: 'third drawn drop lands on «تنقّط»'},
  {sfx: 'drip', at: DRIPS.cut, gainDb: -7, rate: 0.85, why: 'fourth drop is seen falling; its landing = the hard cut to the real door'},
  {sfx: 'note-peel', at: A.qaima, gainDb: -15, rate: 0.9, why: 'the «بعدين» note slaps onto the frame on «قائمة»'},
  {sfx: 'toolbox-latch', at: CUT.toolbox + 2, gainDb: -11, lead: 8, why: 'real toolbox lid lets go on the cut'},
  {sfx: 'tick', at: A.islahat, gainDb: -16, why: 'check 1'},
  {sfx: 'tick', at: A.mukayifat, gainDb: -16, why: 'check 2'},
  {sfx: 'tick', at: A.sibaka, gainDb: -16, why: 'check 3'},
  {sfx: 'tick', at: A.sakhan, gainDb: -14, rate: 1.12, why: 'check 4'},
  {sfx: 'msg-sent', at: A.qabl, gainDb: -15, why: 'phone on screen: list sent'},
  {sfx: 'msg-received', at: A.naakid, gainDb: -15, why: 'phone on screen: reply'},
  {sfx: 'msg-received', at: A.walqita, gainDb: -15, why: 'phone on screen: part photo arrives'},
  {sfx: 'msg-sent', at: A.bimuwafaqa + 10, gainDb: -14, why: 'phone on screen: «موافق» sent'},
  {sfx: 'msg-sent', at: PHONE.send + 6, gainDb: -15, why: 'phone on screen: photo sent'},
  {sfx: 'tick', at: PHONE.ticks, gainDb: -20, rate: 1.3, why: 'phone on screen: ticks turn on «واتساب»'},
  {sfx: 'logo-sting', at: CUT.end + 1, gainDb: -7, why: 'end card logo'},
];

/** music-ducked.wav sits -21 dB under the voice and -6 dB on the end card: raise the bed 5.5 dB under the
 * voice and pull the end card so it lands only ~4 dB above the bed. */
const MUSIC = {frames: [0, CUT.end - 8, CUT.end + 6, 750], db: [5.5, 5.5, -5.5, -5.5]};

// master trim, set from the ebur128 measurement of the render (target -14 LUFS, TP <= -1 dBTP)
const MASTER_DB = -0.8; // v4 render 1 at -0.6 measured -13.8 LUFS, TP -1.6 dBTP; render 2 (real mixer) at -0.8: -14.0 LUFS, TP -1.8 dBTP

const Sound: React.FC = () => (
  <>
    <Audio name="VO (Ziyad)" src={staticFile('v2/day-01/vo.wav')} volume={dbToGain(MASTER_DB)} />
    <MusicBed src="v2/day-01/music-ducked.wav" frames={MUSIC.frames} db={MUSIC.db.map((d) => d + MASTER_DB)} />
    <CueTrack dir="v2/day-01" cues={CUES.map((c) => ({...c, gainDb: c.gainDb + MASTER_DB}))} />
    <Sequence name="spray-hiss (AC wash shot)" from={CUT.acSpray - 1} durationInFrames={CUT.trap - CUT.acSpray + 10}>
      <Audio src={staticFile('v2/day-01/v3-sfx/spray-hiss.wav')} volume={(fr) => dbToGain(-17 + MASTER_DB) * lerp(fr, [0, 3, CUT.trap - CUT.acSpray - 2, CUT.trap - CUT.acSpray + 9], [0, 1, 1, 0])} />
    </Sequence>
    <Sequence name="marker strike through «بعدين»" from={STRIKE}>
      <Audio src={staticFile(V4 + 'marker-strike.wav')} volume={dbToGain(-13 + MASTER_DB)} />
    </Sequence>
    <Sequence name="camera shutter on «صوّرها»" from={PHONE.shutter}>
      <Audio src={staticFile(V4 + 'shutter.wav')} volume={dbToGain(-11 + MASTER_DB)} />
    </Sequence>
    <Sequence name="door-close (door leaf over the doorway)" from={CUT.end - 4}>
      <Audio src={staticFile('v2/day-01/v3-sfx/door-close.wav')} volume={dbToGain(-13 + MASTER_DB)} />
    </Sequence>
  </>
);

// ======================================================================================

export const Day01v6: React.FC = () => {
  const S = SLOTS;
  return (
    <AbsoluteFill style={{background: '#0B1626'}}>
      {/* L1: the real mixer from frame 0 (one shot until «زيارة») */}
      <Sequence name="S1 real: spout-tip close-up -> mixer (S03 still, bottle removed) + lens drops + «بعدين» note slap" durationInFrames={CUT.door}>
        <MixerMacro cutA={CUT_A} noteLandAt={NOTE_LAND} dur={CUT.door} impacts={[DRIPS.open, DRIPS.hanafiya, DRIPS.tanqqut, DRIPS.cut]} />
        <StaticLine text="آخر يوم في ٢٠٢٦" hot="٢٠٢٦" at={0} out={CUT_A - 7} size={118} shadow={NAVY_SHADOW} />
        <StaticLine text="وللحين تنقّط؟" hot="تنقّط؟" at={A.walilheen - 1} hotAt={DROP1} size={116} shadow={NAVY_SHADOW} />
      </Sequence>

      {/* L2: the visit, real footage */}
      <RealShot slot={S.door} from={CUT.door} to={CUT.sofa} />
      <RealShot slot={S.sofa} from={CUT.sofa} to={CUT.toolbox} />
      <RealShot slot={S.toolbox} from={CUT.toolbox} to={CUT.acCover} />
      <RealShot slot={S.acCover} from={CUT.acCover} to={CUT.acSpray} />
      <RealShot slot={S.acSpray} from={CUT.acSpray} to={CUT.trap} />
      <Sequence name="real: A01 trap inset" from={CUT.trap} durationInFrames={CUT.heater - CUT.trap}>
        <TrapInset dur={CUT.heater - CUT.trap} />
      </Sequence>
      <RealShot slot={S.heater} from={CUT.heater} to={CUT.chat} />
      <Sequence name="L2 type: «زيارة وحدة»" from={CUT.door} durationInFrames={CUT.toolbox - CUT.door}>
        <Sequence from={-CUT.door} layout="none">
          <StaticLine text="زيارة وحدة" hot="وحدة" at={A.ziyara - 1} hotAt={A.ziyara + 8} out={A.thalath - 12} size={120} shadow={NAVY_SHADOW} />
        </Sequence>
      </Sequence>
      <Sequence name="L2 list (note + 4 checks) + corner mark" from={CUT.sofa} durationInFrames={CUT.chat - CUT.sofa}>
        <AbsoluteFill style={{pointerEvents: 'none', background: 'linear-gradient(0deg, rgba(8,16,28,0.4) 0px, rgba(8,16,28,0.16) 420px, rgba(8,16,28,0) 820px)'}} />
        <Sequence from={-CUT.sofa} layout="none">
          <VisitList />
          <CornerMark from={225} />
        </Sequence>
      </Sequence>

      {/* L3 + L4: one phone screen */}
      <Sequence name="L3+L4 phone screen (chat -> camera -> send)" from={CUT.chat} durationInFrames={CUT.leave - CUT.chat}>
        <PhoneBeat />
      </Sequence>

      {/* bridge + end */}
      <RealShot slot={S.leave} from={CUT.leave} to={CUT.end} />
      <Sequence name="door leaf closes onto the card" from={CUT.doorClose} durationInFrames={CUT.end - CUT.doorClose}>
        <DoorClose />
      </Sequence>
      <Sequence name="end card" from={CUT.end}>
        <EndCardV5 />
      </Sequence>
      <Grain opacity={0.035} />
      <Sound />
    </AbsoluteFill>
  );
};
