import React from 'react';
import {AbsoluteFill, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {Audio} from '@remotion/media';
import {evolvePath} from '@remotion/paths';
import {C, FONT} from '../../lib/brand';
import tlJson from '../../../public/v2/day-01/timeline.json';
import {makeTimeline, Timeline} from '../lib/timeline';
import {camAt, camSpeed, CamKey} from '../lib/camera';
import {SNAP, lerp, pop, prog, springIn, dbToGain} from '../lib/motion';
import {TimedLine, IllustratedLabel} from '../lib/type';
import {Grain, MoveBlur, Vignette} from '../lib/fx';
import {CueTrack, Cue, MusicBed} from '../lib/sound';
import {EndCard} from '../lib/EndCard';
import {SwooshIn} from './SwooshIn';
import {Defs, VillaShot, VillaState, VillaWorld} from '../day01/Villa';
import {NoteSpec, StickyNote} from '../day01/props';
import {ChatHeader, ChatStack, Msg} from '../day01/Phone';
import {SLOTS} from './shots';
import {RealShot, SlotVideo, trimOf} from './Real';

/*
 * Day 01 v3 «قائمة بعدين» - 31 Dec 2026. Same VO, music and drawn hook as v2; from «زيارة» on, the film is
 * real Towering footage (shots.ts maps every slot to a clip and in point) with motion graphics on top.
 * Every cut reads timeline.json. Real shots carry no «المشاهد توضيحية»; the drawn hook and chat do.
 */
const T = makeTimeline(tlJson as unknown as Timeline);
export const DAY01V3_FRAMES = T.frames; // 750 (25.0 s)

const A = {
  lilhin: T.word(1, 'وللحين'),
  hanafiya: T.word(1, 'الحنفية'),
  baadeen1: T.word(1, 'بعدين'),
  tanqqut: T.word(1, 'تنقّط؟'),
  l1end: T.line(1, 'end'),
  ziyara: T.word(2, 'زيارة'),
  wahda: T.word(2, 'وحدة'),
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
  sawwirha: T.word(4, 'صوّرها'),
  arsilha: T.word(4, 'وأرسلها'),
  whatsapp: T.word(4, 'واتساب.'),
  l4end: T.line(4, 'end'),
};

// ---- the cut list (frames); each cut is 2 frames before its anchor word unless noted ----
const CUT = {
  door: A.ziyara - 2, // 172: hard cut on the last drop's impact
  toolbox: A.tkhallis - 2, // 202: lid lets go on «تخلّص»
  fix: A.thalath - 2, // 256
  acCover: A.ghaseel - 2, // 303
  acSpray: A.ghaseel + 28, // 333: on the bag settling, 8 f before «مكيفات»
  sink: A.fahs - 2, // 367
  heater: A.sakhan - 2, // 399
  chat: A.qabl - 2, // 431
  refit: A.walqita - 2, // 504
  wipe: A.maktuba - 4, // 541: on the hand's move, «المكتوبة» lands on the cloth
  leave: A.sawwirha - 2, // 579
  doorClose: A.l4end - 4, // 640: navy door leaf starts to swing in, after «واتساب» has landed
  end: A.l4end + 12, // 656: end card
};

// ======================================================================================
// HOOK (drawn, from v2): the drip, the «بعدين» note on the mirror, then the eye falls with the last drop
// ======================================================================================
const HOOK_CAM: CamKey[] = [
  {f: 0, x: 784, y: 905, s: 9},
  {f: 8, x: 784, y: 905, s: 9.2},
  {f: 16, x: 784, y: 902, s: 10.6, ease: SNAP},
  {f: A.lilhin - 4, x: 786, y: 900, s: 11.2},
  {f: A.baadeen1 - 2, x: 800, y: 836, s: 4.2}, // tilt up the mirror onto the note for «بعدين»
  {f: A.l1end, x: 803, y: 843, s: 4.55},
];
/** hook cut: from the note back to the spout for the last drop (a cut, so the note never crosses the type) */
const HOOK_CUT = A.l1end - 6; // 152
const HOOK_CAM_B: CamKey[] = [
  {f: HOOK_CUT, x: 785, y: 908, s: 9.0},
  {f: CUT.door, x: 785, y: 904, s: 9.6},
];
const hookCam = (f: number) => (f < HOOK_CUT ? HOOK_CAM : HOOK_CAM_B);
const IMPACTS = [3, A.hanafiya + 3, A.tanqqut, CUT.door, 2000];
const NOTES: NoteSpec[] = [
  {id: 'mirror', x: 838, y: 770, rot: 6, size: 58, flap: A.baadeen1},
  {id: 'door', x: 648, y: 890, rot: -7},
  {id: 'shattaf', x: 950, y: 908, rot: 8},
];
const hookState = (f: number, freeze?: number): VillaState => ({
  f,
  impacts: IMPACTS,
  freeze,
  acOpen: 0.15 + 0.1 * Math.sin(f / 18),
  acMist: () => -1,
  acDirt: () => 1,
  pipeGlow: -1,
  towelBlur: 1,
  steam: true,
});

const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const cam = camAt(hookCam(f), f);
  const sp = f >= HOOK_CUT - 1 && f <= HOOK_CUT ? {dx: 0, dy: 0, ds: 0} : camSpeed(hookCam(f), f);
  const flutter = Math.min(1, (Math.abs(sp.dx) + Math.abs(sp.dy) + sp.ds) / 8) + 0.35;
  return (
    <AbsoluteFill>
      <MoveBlur id="hookBlur" dx={sp.dx + sp.ds * 0.25} dy={sp.dy + sp.ds * 0.25}>
        <VillaShot cam={cam} st={hookState(f)}>
          {NOTES.map((n) => (
            <StickyNote key={n.id} n={n} f={f} flutter={flutter} />
          ))}
        </VillaShot>
      </MoveBlur>
      <Vignette strength={0.22} />
      <div style={{position: 'absolute', left: 60, right: 150, top: 236}}>
        <TimedLine
          words={[
            {w: 'آخر', at: -14},
            {w: 'يوم', at: -11},
            {w: 'في', at: -9},
            {w: '٢٠٢٦', at: -7},
          ]}
          size={116}
          out={A.lilhin - 6}
        />
        <TimedLine
          words={[
            {w: 'وللحين', at: A.tanqqut - 6},
            {w: 'تنقّط؟', at: A.tanqqut - 2, hot: true},
          ]}
          size={116}
          style={{position: 'absolute', top: 0, left: 0, right: 0}}
        />
      </div>
      <IllustratedLabel />
    </AbsoluteFill>
  );
};

// ======================================================================================
// Overlays on real footage
// ======================================================================================

/** Dark band behind white type at the top of a real shot (eye-level with the platform UI, never over faces). */
const TopScrim: React.FC<{h?: number; a?: number}> = ({h = 760, a = 0.58}) => (
  <AbsoluteFill style={{pointerEvents: 'none', background: `linear-gradient(180deg, rgba(8,16,28,${a}) 0px, rgba(8,16,28,${a * 0.55}) ${h * 0.45}px, rgba(8,16,28,0) ${h}px)`}} />
);
const BottomScrim: React.FC = () => (
  <AbsoluteFill style={{pointerEvents: 'none', background: 'linear-gradient(0deg, rgba(8,16,28,0.42) 0px, rgba(8,16,28,0.18) 380px, rgba(8,16,28,0) 760px)'}} />
);

const WHITE_SHADOW = '0 3px 18px rgba(0,0,0,0.45)';

/** One list row: orange check (pop + drawn tick) and a one-word label, RTL. */
const Row: React.FC<{text: string; at: number; f: number}> = ({text, at, f}) => {
  const p = springIn(f, at - 3, 30);
  if (p <= 0) return null;
  const c = pop(f, at);
  const tick = 'M22 37 L32 47 L50 27';
  const ev = evolvePath(lerp(f, [at + 2, at + 9], [0, 1]), tick);
  const ring = lerp(f, [at, at + 16], [0, 1]);
  return (
    <div dir="rtl" style={{display: 'flex', alignItems: 'center', gap: 16, height: 86, opacity: p, translate: `${(1 - p) * 60}px 0px`}}>
      <svg width={72} height={72} viewBox="0 0 72 72" style={{flex: 'none', overflow: 'visible'}}>
        <circle cx={36} cy={36} r={30 * (1 + ring * 0.7)} fill="none" stroke={C.orange} strokeWidth={4} opacity={0.7 * (1 - ring)} />
        <g transform={`translate(36 36) scale(${Math.max(0, c)}) translate(-36 -36)`}>
          <circle cx={36} cy={36} r={32} fill="#FFFFFF" />
          <circle cx={36} cy={36} r={28} fill={C.orange} />
          <path d={tick} fill="none" stroke="#FFFFFF" strokeWidth={6.5} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
        </g>
      </svg>
      <div style={{height: 76, padding: '0 28px', borderRadius: 38, background: 'rgba(20,56,92,0.9)', color: '#FFFFFF', fontFamily: FONT, fontWeight: 700, fontSize: 48, lineHeight: '74px', whiteSpace: 'nowrap', boxShadow: '0 8px 22px rgba(0,0,0,0.25)'}}>
        {text}
      </div>
    </div>
  );
};

const ROWS = [
  {t: '٣ إصلاحات', at: A.islahat},
  {t: '٤ مكيفات', at: A.mukayifat},
  {t: 'السباكة', at: A.sibaka},
  {t: 'السخان', at: A.sakhan},
];
const NOTE_IN = A.qaima;
const NOTE_PEEL = A.sakhan + 10; // the list is cleared: the note peels off and crumples

/** «قائمة بعدين»: the hook's sticky note comes back as the list's header; the visit ticks it off. */
const VisitList: React.FC = () => {
  const f = useCurrentFrame();
  const slap = pop(f, NOTE_IN);
  const noteIn = f >= NOTE_IN;
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      {noteIn ? (
        <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
          <Defs />
          <g transform={`translate(828 1012) scale(${0.6 + 0.4 * Math.min(1.2, slap)}) translate(-828 -1012)`} opacity={Math.min(1, slap * 2)}>
            <StickyNote n={{id: 'list', x: 828, y: 1012, rot: 5, size: 150, peel: NOTE_PEEL, away: {dx: 70, dy: -30}}} f={f} flutter={0.25} />
          </g>
        </svg>
      ) : null}
      <div style={{position: 'absolute', right: 150, top: 1104, display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 8}}>
        {ROWS.map((r) => (
          <Row key={r.t} text={r.t} at={r.at} f={f} />
        ))}
      </div>
    </AbsoluteFill>
  );
};

/** S4 insert: the low-res under-sink clip as a framed photo card at native size (no upscale), logo cropped. */
const TrapCard: React.FC<{dur: number}> = ({dur}) => {
  const f = useCurrentFrame();
  const p = springIn(f, 0, 30, 18, 0.7);
  const crop = {y: 40, h: 760, w: 576};
  const border = 14;
  return (
    <div
      style={{
        position: 'absolute',
        left: 186,
        top: 300,
        width: crop.w + border * 2,
        height: crop.h + border * 2,
        background: '#FBF7F0',
        borderRadius: 18,
        padding: border,
        boxShadow: '0 30px 70px rgba(0,0,0,0.45)',
        rotate: `${-2.5 + (1 - p) * -6}deg`,
        translate: `0px ${(1 - p) * 900}px`,
        scale: `${1 + 0.02 * lerp(f, [0, dur], [0, 1])}`,
      }}
    >
      <div style={{width: crop.w, height: crop.h, overflow: 'hidden', borderRadius: 6, position: 'relative'}}>
        <OffthreadVideo
          src={staticFile(SLOTS.trapCard.file)}
          muted
          trimBefore={trimOf(SLOTS.trapCard)}
          style={{position: 'absolute', left: 0, top: -crop.y, width: 576, height: 1024, filter: 'contrast(1.07) saturate(1.05) sepia(0.07)'}}
        />
      </div>
    </div>
  );
};

/** Photo inside the customer's chat bubble: the same drawn tap from the hook, with its note. */
const TapPhoto: React.FC = () => (
  <svg width={420} height={290} viewBox="728 700 168 118" preserveAspectRatio="xMidYMid slice" style={{display: 'block'}}>
    <Defs />
    <VillaWorld st={{...hookState(A.tanqqut - 20), towelBlur: 0}}>
      <StickyNote n={{...NOTES[0], flap: undefined}} f={0} flutter={0} />
    </VillaWorld>
  </svg>
);

/** L3 first half: scope agreed in chat before the visit. Screen only, no drawn hand. */
const ChatPart: React.FC = () => {
  const g = useCurrentFrame();
  const f = g + CUT.chat;
  const dur = CUT.refit - CUT.chat;
  const inP = springIn(g, 0, 30, 200, 0.8);
  const push = 1 + 0.035 * lerp(g, [0, dur], [0, 1]);
  const msgs: Msg[] = [
    {at: A.qabl, side: 'out', est: 440, photo: <TapPhoto />, text: 'الحنفية والشطّاف والمقبض', ticksOrange: A.naakid - 4},
    {at: A.naakid, side: 'in', est: 150, text: 'الثلاثة تنصلح بالزيارة'},
  ];
  return (
    <AbsoluteFill>
      <SlotVideo slot={SLOTS.chatBg} dur={dur} blur={24} dim={0.3} />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(8,16,28,0.55) 0%, rgba(8,16,28,0.2) 45%, rgba(8,16,28,0.45) 100%)'}} />
      <div
        style={{
          position: 'absolute',
          left: 120,
          top: 400,
          width: 760,
          height: 1040,
          borderRadius: 56,
          overflow: 'hidden',
          background: 'radial-gradient(120% 60% at 50% 30%, #F4ECDF, #E9DDCA)',
          boxShadow: '0 40px 90px rgba(0,0,0,0.5), 0 0 0 10px rgba(18,22,27,0.92)',
          translate: `0px ${(1 - inP) * 260}px`,
          opacity: Math.min(1, inP * 1.6),
          scale: `${push}`,
          rotate: '-1.5deg',
        }}
      >
        <ChatStack msgs={msgs} f={f} bottom={56} />
        <ChatHeader />
      </div>
      <div style={{position: 'absolute', left: 60, right: 150, top: 236}}>
        <TimedLine words={[{w: 'نتفق', at: A.qabl + 1 - CUT.chat}, {w: 'أول', at: A.qabl + 7 - CUT.chat, hot: true}]} size={116} color="#FFFFFF" shadow={WHITE_SHADOW} />
      </div>
      <IllustratedLabel top={1462} color="rgba(255,255,255,0.72)" />
    </AbsoluteFill>
  );
};

/** «موافق» with the orange seal: the written approval, landing on «المكتوبة». */
const ApprovalSticker: React.FC<{at: number}> = ({at}) => {
  const f = useCurrentFrame();
  if (f < at) return null;
  const p = pop(f, at);
  const seal = pop(f, at + 5);
  const ev = evolvePath(lerp(f, [at + 7, at + 14], [0, 1]), 'M14 25 L22 33 L36 17');
  return (
    <div dir="rtl" style={{position: 'absolute', left: 80, top: 1150, display: 'flex', alignItems: 'center', gap: 16, padding: '18px 30px 18px 22px', background: '#FFFFFF', borderRadius: 34, borderBottomLeftRadius: 8, boxShadow: '0 18px 40px rgba(0,0,0,0.35)', scale: `${Math.max(0, p)}`, transformOrigin: '0% 100%'}}>
      <span style={{fontFamily: FONT, fontWeight: 700, fontSize: 56, color: C.ink, lineHeight: 1.2}}>موافق</span>
      <svg width={52} height={52} viewBox="0 0 50 50" style={{scale: `${Math.max(0, seal)}`}}>
        <circle cx={25} cy={25} r={23} fill={C.orange} />
        <path d="M14 25 L22 33 L36 17" fill="none" stroke="#FFFFFF" strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
      </svg>
    </div>
  );
};

/** L4 → end card: the dark door leaf swings closed from the right and becomes the navy card. */
const DoorClose: React.FC = () => {
  const f = useCurrentFrame();
  const dur = CUT.end - CUT.doorClose;
  const p = lerp(f, [0, dur], [0, 1], (t) => t * t * (3 - 2 * t));
  const x = 1080 * (1 - p);
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div style={{position: 'absolute', top: 0, bottom: 0, left: x, width: 1200, background: `linear-gradient(90deg, #0B2036 0px, ${C.navy} 46px, ${C.navy} 100%)`, boxShadow: '-40px 0 60px rgba(0,0,0,0.45)'}} />
    </AbsoluteFill>
  );
};

// ======================================================================================
// Sound: VO, ducked bed, the objects' own sounds. Footage audio is stripped.
// ======================================================================================
const CUES: Cue[] = [
  {sfx: 'drip', at: IMPACTS[0], gainDb: -7, why: 'cold open: first drop hits the basin'},
  {sfx: 'drip', at: IMPACTS[1], gainDb: -14, why: 'second drop, on «الحنفية»'},
  {sfx: 'drip', at: IMPACTS[2], gainDb: -11, why: 'third drop, on «تنقّط»'},
  {sfx: 'note-peel', at: A.baadeen1, gainDb: -22, rate: 1.25, why: 'note on the mirror flaps on «بعدين»'},
  {sfx: 'drip', at: CUT.door, gainDb: -6, rate: 0.85, why: 'last drop lands = the hard cut to the real door'},
  {sfx: 'toolbox-latch', at: CUT.toolbox + 2, gainDb: -11, lead: 8, why: 'real toolbox lid lets go on «تخلّص»'},
  {sfx: 'note-peel', at: NOTE_IN, gainDb: -15, rate: 0.9, why: 'the «بعدين» note slaps onto the frame on «قائمة»'},
  {sfx: 'tick', at: A.islahat, gainDb: -15, why: 'check 1 on «إصلاحات»'},
  {sfx: 'tick', at: A.mukayifat, gainDb: -15, why: 'check 2 on «مكيفات»'},
  {sfx: 'tick', at: A.sibaka, gainDb: -15, why: 'check 3 on «السباكة»'},
  {sfx: 'tick', at: A.sakhan, gainDb: -13, rate: 1.12, why: 'check 4 on «السخان»'},
  {sfx: 'note-crumple', at: NOTE_PEEL + 5, gainDb: -14, why: 'list cleared: note crumples'},
  {sfx: 'msg-sent', at: A.qabl, gainDb: -13, why: 'photo + list sent, on «قبل»'},
  {sfx: 'msg-received', at: A.naakid, gainDb: -13, why: 'reply on «نأكد»'},
  {sfx: 'msg-sent', at: A.maktuba, gainDb: -12, why: '«موافق» on «المكتوبة»'},
  {sfx: 'logo-sting', at: CUT.end + 1, gainDb: -7, why: 'end card logo sting'},
];

// master trim, set from the ebur128 measurement of the render (target -14 LUFS, TP <= -1 dBTP)
const MASTER_DB = -0.6;

const Sound: React.FC = () => (
  <>
    <Audio name="VO (Ziyad)" src={staticFile('v2/day-01/vo.wav')} volume={dbToGain(MASTER_DB)} />
    <MusicBed src="v2/day-01/music-ducked.wav" frames={[0, 14, 52, 150, 172, 700, 750]} db={[-60, -60, -2, -2, 0, 0, 0].map((d) => d + MASTER_DB)} />
    <CueTrack dir="v2/day-01" cues={CUES.map((c) => ({...c, gainDb: c.gainDb + MASTER_DB}))} />
    {/* spray gun on the coil: starts with the spray shot, fades as the cut to the sink lands */}
    <Sequence name="spray-hiss (AC wash shot)" from={CUT.acSpray - 1} durationInFrames={CUT.sink - CUT.acSpray + 10}>
      <Audio src={staticFile('v2/day-01/v3-sfx/spray-hiss.wav')} volume={(fr) => dbToGain(-17 + MASTER_DB) * lerp(fr, [0, 3, CUT.sink - CUT.acSpray - 2, CUT.sink - CUT.acSpray + 9], [0, 1, 1, 0])} />
    </Sequence>
    {/* door closing onto the end card: latch transient (0.13 s into the file) on the card's first frame */}
    <Sequence name="door-close (door leaf wipe)" from={CUT.end - 4}>
      <Audio src={staticFile('v2/day-01/v3-sfx/door-close.wav')} volume={dbToGain(-13 + MASTER_DB)} />
    </Sequence>
  </>
);

// ======================================================================================

export const Day01v3: React.FC = () => {
  const S = SLOTS;
  return (
    <AbsoluteFill style={{background: '#0B1626'}}>
      <Sequence name="S1 hook (drawn, from v2)" durationInFrames={CUT.door}>
        <Hook />
      </Sequence>

      {/* L2: the visit, real footage */}
      <RealShot slot={S.door} from={CUT.door} to={CUT.toolbox} />
      <RealShot slot={S.toolbox} from={CUT.toolbox} to={CUT.fix} />
      <RealShot slot={S.toolboxTail} from={CUT.fix} to={CUT.acCover} dim={0.38}>
        <TrapCard dur={CUT.acCover - CUT.fix} />
      </RealShot>
      <RealShot slot={S.acCover} from={CUT.acCover} to={CUT.acSpray} />
      <RealShot slot={S.acSpray} from={CUT.acSpray} to={CUT.sink} />
      <RealShot slot={S.sink} from={CUT.sink} to={CUT.heater} />
      <RealShot slot={S.heater} from={CUT.heater} to={CUT.chat} />
      <Sequence name="L2 type: «زيارة وحدة»" from={CUT.door} durationInFrames={CUT.fix - CUT.door}>
        <TopScrim />
        <div style={{position: 'absolute', left: 60, right: 150, top: 236}}>
          <TimedLine
            words={[
              {w: 'زيارة', at: A.ziyara - 1 - CUT.door},
              {w: 'وحدة', at: A.wahda - 1 - CUT.door, hot: true},
            ]}
            size={120}
            color="#FFFFFF"
            shadow={WHITE_SHADOW}
            out={A.thalath - 12 - CUT.door}
            outDy={-70}
          />
        </div>
      </Sequence>
      <Sequence name="L2 list (note + 4 checks)" from={CUT.toolbox} durationInFrames={CUT.chat - CUT.toolbox}>
        <BottomScrim />
        <Sequence from={-CUT.toolbox} layout="none">
          <VisitList />
        </Sequence>
      </Sequence>

      {/* L3 */}
      <Sequence name="S8 scope in chat (drawn screen)" from={CUT.chat} durationInFrames={CUT.refit - CUT.chat}>
        <ChatPart />
      </Sequence>
      <RealShot slot={S.refit} from={CUT.refit} to={CUT.wipe} />
      <RealShot slot={S.wipe} from={CUT.wipe} to={CUT.leave} />
      <Sequence name="L3 type: «القطع بموافقتك المكتوبة»" from={CUT.refit} durationInFrames={CUT.leave - CUT.refit}>
        <TopScrim h={820} />
        <div style={{position: 'absolute', left: 60, right: 150, top: 236}}>
          <TimedLine
            words={[
              {w: 'القطع', at: A.walqita - 1 - CUT.refit},
              {w: 'بموافقتك', at: A.bimuwafaqa - 1 - CUT.refit},
              {w: 'المكتوبة', at: A.maktuba - 1 - CUT.refit, hot: true},
            ]}
            size={104}
            color="#FFFFFF"
            shadow={WHITE_SHADOW}
          />
        </div>
        <Sequence from={-CUT.refit} layout="none">
          <ApprovalSticker at={A.maktuba} />
        </Sequence>
      </Sequence>

      {/* L4 */}
      <RealShot slot={S.leave} from={CUT.leave} to={CUT.leave + 60} holdTo={CUT.end} />
      <Sequence name="L4 type: CTA on the night sky" from={CUT.leave} durationInFrames={CUT.end - CUT.leave}>
        <TopScrim a={0.4} />
        <div style={{position: 'absolute', left: 60, right: 150, top: 236}}>
          <TimedLine
            words={[
              {w: 'صوّرها', at: A.sawwirha - 1 - CUT.leave},
              {w: 'وأرسلها', at: A.arsilha - 1 - CUT.leave},
              {w: 'واتساب', at: A.whatsapp - 1 - CUT.leave, hot: true},
            ]}
            size={112}
            color="#FFFFFF"
            shadow={WHITE_SHADOW}
          />
        </div>
      </Sequence>
      <Sequence name="door leaf closes onto the card" from={CUT.doorClose} durationInFrames={CUT.end - CUT.doorClose}>
        <DoorClose />
      </Sequence>

      <Sequence name="S7 end card" from={CUT.end}>
        <EndCard
          glow="#F2A65A"
          cta={[
            {w: 'أرسل', at: 24},
            {w: 'صورها', at: 28},
            {w: 'واتساب', at: 32, hot: true},
          ]}
        />
        <SwooshIn />
      </Sequence>
      <Grain opacity={0.04} />
      <Sound />
    </AbsoluteFill>
  );
};
