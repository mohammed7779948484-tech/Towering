import React from 'react';
import {AbsoluteFill, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {Audio} from '@remotion/media';
import {C, FONT} from '../../lib/brand';
import tlJson from '../../../public/v2/day-01/timeline.json';
import {makeTimeline, Timeline} from '../lib/timeline';
import {camAt, camSpeed, CamKey, project, Cam} from '../lib/camera';
import {HOUSE, SNAP, lerp, pop, prog, springIn, dbToGain} from '../lib/motion';
import {TimedLine, IllustratedLabel} from '../lib/type';
import {Grain, MoveBlur, Vignette} from '../lib/fx';
import {CueTrack, Cue, MusicBed} from '../lib/sound';
import {EndCard} from '../lib/EndCard';
import {Defs, VillaShot, VillaState, VillaWorld} from './Villa';
import {HandKey, NoteSpec, StickyNote, TechHand, WorldCheck} from './props';
import {ChatHeader, ChatStack, ComposeBar, HandBack, HandFront, Msg, PhoneBody, SCREEN} from './Phone';

/*
 * Day 01 v2 «قائمة بعدين» - 31 Dec 2026. Every cut and reveal reads timeline.json (VO word times).
 * Shots: S1 hook on the drop · S2 the note on the mirror · S3 dollhouse pull-out · S4 the visit ticks
 * the notes off · S5 scope first in chat · S6 shoot and send · S7 shared end card.
 */
const T = makeTimeline(tlJson as unknown as Timeline);
export const DAY01V2_FRAMES = T.frames; // 750 (25.0 s)

// ---- anchor frames (all from the VO) ----
const A = {
  akhir: T.word(1, 'آخر'),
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
  l2end: T.line(2, 'end'),
  qabl: T.word(3, 'قبل'),
  naakid: T.word(3, 'نأكد'),
  walqita: T.word(3, 'والقطع'),
  bimuwafaqa: T.word(3, 'بموافقتك'),
  maktuba: T.word(3, 'المكتوبة.'),
  sawwirha: T.word(4, 'صوّرها'),
  arsilha: T.word(4, 'وأرسلها'),
  whatsapp: T.word(4, 'واتساب.'),
  l4end: T.line(4, 'end'),
  end: T.endCard,
};

// ---- shot boundaries ----
const CUT_PHONE = A.qabl - 2; // S5 starts 2 frames before «قبل»
const CUT_SHOOT = A.sawwirha - 2; // S6
const CUT_END = A.end; // S7
const SHUTTER = A.sawwirha + 13; // shutter fires late in «صوّرها»
const SEND = A.arsilha + 5; // send on «وأرسلها»
const REPLY = A.l4end + 1; // reply right after «واتساب»

// ---- the villa camera (S1-S4) ----
const CAM: CamKey[] = [
  {f: 0, x: 784, y: 905, s: 9},
  {f: 8, x: 784, y: 905, s: 9.2},
  {f: 16, x: 784, y: 902, s: 10.6, ease: SNAP}, // snap push on the next drop
  {f: A.lilhin - 4, x: 786, y: 900, s: 11.2},
  {f: A.baadeen1 - 2, x: 800, y: 836, s: 4.2}, // slow tilt up the mirror, landing on the note for «بعدين»
  {f: A.l1end - 6, x: 802, y: 840, s: 4.6},
  {f: A.ziyara - 2, x: 540, y: 960, s: 1.0}, // the dollhouse pull-out lands 2 f before «زيارة»
  {f: A.thalath - 12, x: 556, y: 930, s: 1.13}, // slow push while «قائمة بعدين» lights the notes
  {f: A.thalath - 2, x: 790, y: 880, s: 2.3}, // C1 bathroom
  {f: A.ghaseel - 11, x: 794, y: 884, s: 2.36},
  {f: A.ghaseel - 2, x: 420, y: 940, s: 1.35}, // C2 both floors, four ACs
  {f: A.fahs - 10, x: 424, y: 944, s: 1.38},
  {f: A.fahs - 2, x: 905, y: 800, s: 2.1}, // C3 pipe run
  {f: A.sakhan - 10, x: 902, y: 796, s: 2.16},
  {f: A.sakhan - 2, x: 690, y: 610, s: 3.0}, // C4 heater valves (water side only)
  {f: A.l2end - 8, x: 688, y: 612, s: 3.08},
  {f: A.l2end + 8, x: 540, y: 960, s: 1.0}, // all ticked
  {f: CUT_PHONE, x: 540, y: 960, s: 0.985},
];

// ---- the notes «بعدين» ----
const NOTES: NoteSpec[] = [
  {id: 'mirror', x: 838, y: 770, rot: 6, size: 58, flap: A.baadeen1, peel: A.thalath + 2, away: {dx: 70, dy: 90}},
  {id: 'door', x: 648, y: 890, rot: -7, peel: A.thalath + 10, away: {dx: -30, dy: 100}},
  {id: 'shattaf', x: 950, y: 908, rot: 8, peel: A.thalath + 18, away: {dx: 50, dy: 100}},
  {id: 'acbed', x: 505, y: 782, rot: -5, peel: A.ghaseel + 3, away: {dx: 60, dy: 120}},
  {id: 'acmaj', x: 712, y: 1192, rot: 7, peel: A.ghaseel + 12, away: {dx: 70, dy: 120}},
  {id: 'pipe', x: 950, y: 830, rot: -6, peel: A.fahs + 6, away: {dx: 60, dy: 90}},
  {id: 'heater', x: 640, y: 598, rot: 5, size: 50, peel: A.sakhan - 3, away: {dx: 50, dy: 60}},
];

const CHECKS = [
  {x: 838, y: 770, at: A.thalath + 5},
  {x: 648, y: 890, at: A.thalath + 13},
  {x: 950, y: 908, at: A.islahat + 13},
  {x: 447, y: 784, at: A.ghaseel + 21},
  {x: 659, y: 1194, at: A.ghaseel + 29},
  {x: 245, y: 776, at: A.ghaseel + 33},
  {x: 235, y: 1196, at: A.mukayifat},
  {x: 950, y: 830, at: A.sibaka},
  {x: 640, y: 598, at: A.sakhan + 1, r: 20},
];
const PULSE = A.l2end + 6;

const HAND_C1: HandKey[] = [
  {f: A.thalath - 8, x: 1120, y: 1240, a: 34},
  {f: A.thalath, x: 836, y: 776, a: 30},
  {f: A.thalath + 3, x: 838, y: 778, a: 30, pinch: 1},
  {f: A.thalath + 8, x: 650, y: 896, a: 18, pinch: 0.2},
  {f: A.thalath + 11, x: 652, y: 896, a: 18, pinch: 1},
  {f: A.thalath + 16, x: 948, y: 914, a: 40, pinch: 0.2},
  {f: A.thalath + 19, x: 950, y: 914, a: 40, pinch: 1},
  {f: A.thalath + 32, x: 1150, y: 1250, a: 40, pinch: 1},
];
const HAND_C2: HandKey[] = [
  {f: A.ghaseel - 4, x: 900, y: 1660, a: 40},
  {f: A.ghaseel + 2, x: 505, y: 786, a: 36},
  {f: A.ghaseel + 4, x: 506, y: 788, a: 36, pinch: 1},
  {f: A.ghaseel + 10, x: 712, y: 1196, a: 30, pinch: 0.2},
  {f: A.ghaseel + 13, x: 714, y: 1198, a: 30, pinch: 1},
  {f: A.ghaseel + 26, x: 1000, y: 1700, a: 34, pinch: 1},
];
const HAND_C3: HandKey[] = [
  {f: A.fahs, x: 1160, y: 1160, a: 30},
  {f: A.fahs + 5, x: 950, y: 834, a: 26},
  {f: A.fahs + 7, x: 951, y: 836, a: 26, pinch: 1},
  {f: A.fahs + 18, x: 1170, y: 1120, a: 30, pinch: 1},
];
const HAND_C4: HandKey[] = [
  {f: A.sakhan - 10, x: 900, y: 800, a: 34},
  {f: A.sakhan - 4, x: 640, y: 602, a: 28},
  {f: A.sakhan - 2, x: 641, y: 603, a: 28, pinch: 1},
  {f: A.sakhan + 8, x: 900, y: 820, a: 34, pinch: 1},
];

// drops hitting the basin (the drip SFX lands on each impact)
const IMPACTS = [3, A.hanafiya + 3, A.tanqqut, 900];

const villaState = (f: number, freeze?: number): VillaState => ({
  f,
  impacts: IMPACTS,
  freeze,
  acOpen: f > A.ghaseel - 8 && f < A.fahs ? 1 : 0.15 + 0.1 * Math.sin(f / 18),
  acMist: (i) => {
    const s = [A.ghaseel + 5, A.ghaseel + 13, A.ghaseel + 17, A.ghaseel + 21][[1, 3, 0, 2].indexOf(i)];
    return f < s || f > s + 16 ? -1 : (f - s) / 16;
  },
  acDirt: (i) => {
    const s = [A.ghaseel + 5, A.ghaseel + 13, A.ghaseel + 17, A.ghaseel + 21][[1, 3, 0, 2].indexOf(i)];
    return lerp(f, [s, s + 16], [1, 0]);
  },
  pipeGlow: f >= A.fahs && f <= A.sibaka + 10 ? (f - A.fahs) / (A.sibaka + 10 - A.fahs) : -1,
  towelBlur: f < A.l1end ? 1 : 0,
  steam: true,
});

// ---- toolbox on the ground in the full view; latch opens on «تخلّص» ----
const Toolbox: React.FC<{f: number}> = ({f}) => {
  const inP = prog(f, A.ziyara + 4, 16);
  const latch = pop(f, A.tkhallis);
  const lid = lerp(f, [A.tkhallis, A.tkhallis + 8], [0, 1], HOUSE);
  const out = prog(f, A.thalath - 14, 12);
  const x = 610 + (1 - inP) * 520 + out * 30;
  return (
    <g transform={`translate(${x} 1590)`}>
      <ellipse cx={150} cy={176} rx={170} ry={14} fill="#5A3E22" opacity={0.35} />
      <rect x={0} y={40} width={300} height={130} rx={12} fill="url(#toolboxG)" />
      <rect x={0} y={40} width={300} height={10} fill="#2E5D8E" />
      <rect x={14} y={110} width={272} height={4} fill="#0E2740" opacity={0.6} />
      {/* lid hinged at the back (right) */}
      <g transform={`translate(300 40) rotate(${-14 * lid}) translate(-300 -40)`}>
        <rect x={-4} y={0} width={308} height={46} rx={10} fill="#1E4A75" />
        <rect x={110} y={-22} width={80} height={24} rx={10} fill="none" stroke={C.orange} strokeWidth={10} />
      </g>
      {/* tools peeking out once the lid lifts */}
      <g opacity={lid}>
        <rect x={40} y={20} width={90} height={10} rx={4} fill="#B8C2CA" />
        <rect x={150} y={14} width={12} height={34} rx={4} fill={C.orange} />
      </g>
      {/* latches */}
      {[44, 232].map((lx) => (
        <g key={lx} transform={`translate(${lx} 46) rotate(${-70 * Math.min(1, latch)})`}>
          <rect x={-8} y={0} width={16} height={26} rx={3} fill="#C3CFD8" />
          <rect x={-8} y={0} width={16} height={6} rx={2} fill="#8D9BA6" />
        </g>
      ))}
    </g>
  );
};

const HAND_LATCH: HandKey[] = [
  {f: A.tkhallis - 9, x: 1000, y: 1800, a: 20},
  {f: A.tkhallis - 1, x: 870, y: 1650, a: 22},
  {f: A.tkhallis + 2, x: 868, y: 1648, a: 22, pinch: 1},
  {f: A.tkhallis + 14, x: 1100, y: 1860, a: 22, pinch: 1},
];

// ---- screen-space label beside a check ----
const CheckLabel: React.FC<{cam: Cam; wx: number; wy: number; text: string; at: number; until: number; side: 'left' | 'right' | 'below'; f: number}> = ({cam, wx, wy, text, at, until, side, f}) => {
  const p = springIn(f, at + 3, 30);
  const o = lerp(f, [until, until + 6], [1, 0]);
  if (p <= 0 || o <= 0) return null;
  const pt = project(cam, wx, wy);
  const r = 22 * cam.s + 18;
  const w = text.length * 29 + 64;
  let left = side === 'left' ? pt.x - r - w : side === 'right' ? pt.x + r : pt.x - w / 2;
  let top = side === 'below' ? pt.y + r : pt.y - 46;
  left = Math.max(64, Math.min(926 - w, left));
  top = Math.max(226, Math.min(1400, top));
  return (
    <div
      dir="rtl"
      lang="ar"
      style={{
        position: 'absolute',
        left,
        top,
        width: w,
        height: 92,
        borderRadius: 46,
        background: C.navy,
        color: '#FFFFFF',
        fontFamily: FONT,
        fontSize: 52,
        fontWeight: 700,
        lineHeight: '88px',
        textAlign: 'center',
        opacity: Math.min(p, o),
        translate: `${(1 - p) * (side === 'left' ? 30 : -30)}px 0px`,
        boxShadow: '0 10px 24px rgba(40,24,10,0.25)',
      }}
    >
      {text}
    </div>
  );
};

const VillaPart: React.FC = () => {
  const f = useCurrentFrame();
  const cam = camAt(CAM, f);
  const sp = camSpeed(CAM, f);
  const st = villaState(f);
  const flutter = Math.min(1, (Math.abs(sp.dx) + Math.abs(sp.dy) + sp.ds) / 8) + 0.35;
  const notesFlap = (n: NoteSpec, i: number): NoteSpec => ({...n, list: A.qaima + [0, 3, 6, 9, 12, 15, 18][i]});
  // hook type (S1-S2) and the sky line (S3/S4 bookend)
  const hookOut = A.l1end - 2;
  const fullAgain = f >= A.l2end;
  return (
    <AbsoluteFill>
      <MoveBlur id="villaBlur" dx={sp.dx + sp.ds * 0.25} dy={sp.dy + sp.ds * 0.25}>
        <VillaShot cam={cam} st={st}>
          {NOTES.map((n, i) => (
            <StickyNote key={n.id} n={notesFlap(n, i)} f={f} flutter={flutter} />
          ))}
          {CHECKS.map((c, i) => (
            <WorldCheck key={i} x={c.x} y={c.y} at={c.at} f={f} r={c.r} pulse={PULSE + i * 2} />
          ))}
          <Toolbox f={f} />
          <TechHand keys={HAND_LATCH} f={f} scale={0.62} />
          {f > A.thalath - 10 && f < A.ghaseel ? <TechHand keys={HAND_C1} f={f} scale={0.42} /> : null}
          {f > A.ghaseel - 6 && f < A.fahs ? <TechHand keys={HAND_C2} f={f} scale={0.62} /> : null}
          {f > A.fahs - 2 && f < A.sakhan - 10 ? <TechHand keys={HAND_C3} f={f} scale={0.46} /> : null}
          {f > A.sakhan - 12 && f < A.l2end + 6 ? <TechHand keys={HAND_C4} f={f} scale={0.34} /> : null}
        </VillaShot>
      </MoveBlur>
      <Vignette strength={0.22} />
      {/* S1 hook */}
      {f < A.ziyara ? (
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
            out={hookOut + 3}
            style={{position: 'absolute', top: 0, left: 0, right: 0}}
          />
        </div>
      ) : null}
      {/* S3 sky line, back again over the ticked villa */}
      {f >= A.ziyara - 2 && f < CUT_PHONE ? (
        <div style={{position: 'absolute', left: 60, right: 150, top: 262}}>
          <TimedLine
            words={fullAgain ? [{w: 'زيارة', at: A.l2end + 4}, {w: 'وحدة', at: A.l2end + 7, hot: true}] : [{w: 'زيارة', at: A.ziyara - 1}, {w: 'وحدة', at: A.wahda - 1, hot: true}]}
            size={120}
            color="#FFFFFF"
            out={fullAgain ? undefined : A.thalath - 12}
            outDy={-80}
            shadow="0 4px 26px rgba(40,20,50,0.45)"
          />
        </div>
      ) : null}
      {/* labels beside each check: one or two words, never the VO */}
      <CheckLabel cam={cam} f={f} wx={838} wy={770} text="الحنفية" at={CHECKS[0].at} until={A.ghaseel - 10} side="left" />
      <CheckLabel cam={cam} f={f} wx={648} wy={890} text="المقبض" at={CHECKS[1].at} until={A.ghaseel - 10} side="right" />
      <CheckLabel cam={cam} f={f} wx={950} wy={908} text="الشطّاف" at={CHECKS[2].at} until={A.ghaseel - 10} side="left" />
      <CheckLabel cam={cam} f={f} wx={420} wy={1075} text="المكيفات" at={A.mukayifat - 3} until={A.fahs - 10} side="below" />
      <CheckLabel cam={cam} f={f} wx={950} wy={830} text="السباكة" at={A.sibaka} until={A.sakhan - 10} side="left" />
      <CheckLabel cam={cam} f={f} wx={640} wy={598} text="السخان" at={A.sakhan + 1} until={A.l2end + 2} side="below" />
    </AbsoluteFill>
  );
};

// ---- small world windows (chat photo, viewfinder) ----
const WorldWindow: React.FC<{vb: [number, number, number, number]; w: number; h: number; f: number; freeze?: number; notes?: boolean}> = ({vb, w, h, f, freeze, notes}) => (
  <svg width={w} height={h} viewBox={vb.join(' ')} preserveAspectRatio="xMidYMid slice" style={{display: 'block'}}>
    <Defs />
    <VillaWorld st={{...villaState(f, freeze), towelBlur: 0}}>
      {notes ? <StickyNote n={{...NOTES[0], peel: undefined, flap: undefined}} f={f} flutter={0} /> : null}
    </VillaWorld>
  </svg>
);

/** S5: scope first. Majlis behind, phone in hand, chat in big type. */
const ChatPart: React.FC = () => {
  const g = useCurrentFrame();
  const f = g + CUT_PHONE;
  const bgCam = camAt([{f: 0, x: 236, y: 1372, s: 3.0}, {f: 150, x: 250, y: 1368, s: 3.2}], g);
  // two developments in one shot: slow push, then a closer push onto the bubbles on «والقطع»
  const push = lerp(g, [0, A.walqita - 4 - CUT_PHONE], [1, 1.05]) + 0.15 * prog(g, A.walqita - 4 - CUT_PHONE, 14);
  const msgs: Msg[] = [
    {
      at: A.qabl,
      side: 'out',
      est: 430,
      photo: <WorldWindow vb={[728, 700, 168, 118]} w={400} h={280} f={A.tanqqut - 20} notes />,
      text: 'الحنفية والشطّاف والمقبض',
      ticksOrange: A.naakid - 4,
    },
    {at: A.naakid, side: 'in', est: 150, text: 'الثلاثة تنصلح بالزيارة'},
    {at: A.walqita, side: 'in', est: 220, text: 'الخلاط يبي قطعة،\nما نركّبها إلا بموافقتك'},
    {at: A.maktuba, side: 'out', est: 150, text: 'موافق', seal: A.maktuba + 4, ticksOrange: A.maktuba + 10},
  ];
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{filter: 'blur(13px)', scale: '1.05'}}>
        <VillaShot cam={bgCam} st={villaState(f)} />
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(246,232,210,0.55) 0%, rgba(246,232,210,0.15) 40%, rgba(60,30,10,0.12) 100%)'}} />
      <AbsoluteFill style={{scale: `${push}`, transformOrigin: '600px 1560px'}}>
        <HandBack />
        <PhoneBody>
          <AbsoluteFill style={{background: 'radial-gradient(120% 60% at 50% 30%, #F4ECDF, #E9DDCA)'}} />
          <ChatStack msgs={msgs} f={f} bottom={SCREEN.h - 880} />
          <ChatHeader />
          <ComposeBar top={890} f={f} />
        </PhoneBody>
        <HandFront />
        {/* warm window light falling across hand and phone */}
        <AbsoluteFill style={{background: 'linear-gradient(118deg, rgba(255,214,150,0) 30%, rgba(255,214,150,0.22) 46%, rgba(255,214,150,0) 62%)', mixBlendMode: 'soft-light'}} />
      </AbsoluteFill>
      <div style={{position: 'absolute', left: 60, right: 150, top: 236}}>
        {f < A.walqita + 2 ? (
          <TimedLine words={[{w: 'نتفق', at: A.qabl + 1 - CUT_PHONE}, {w: 'أول', at: A.qabl + 7 - CUT_PHONE, hot: true}]} size={112} out={A.walqita - 6 - CUT_PHONE} />
        ) : null}
        {f >= A.walqita - 4 ? (
          <TimedLine
            words={[
              {w: 'القطع', at: A.walqita - 1 - CUT_PHONE},
              {w: 'بموافقتك', at: A.bimuwafaqa - 1 - CUT_PHONE},
              {w: 'المكتوبة', at: A.maktuba - 1 - CUT_PHONE, hot: true},
            ]}
            size={80}
            style={{whiteSpace: 'nowrap'}}
          />
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

/** S6: point the phone at the drip, shoot, send. The screen then pushes in to become the end card ground. */
const ShootPart: React.FC = () => {
  const g = useCurrentFrame();
  const f = g + CUT_SHOOT;
  const bgCam = camAt([{f: 0, x: 790, y: 880, s: 3.0}, {f: 80, x: 786, y: 890, s: 3.2}], g);
  const shot = SHUTTER;
  const flash = lerp(f, [shot, shot + 1, shot + 4], [0, 1, 0]);
  const toChat = prog(f, shot + 3, 12);
  const sent = SEND;
  const fly = prog(f, sent + 1, 12);
  const pushIn = prog(f, A.l4end + 5, 14, HOUSE);
  const navy = lerp(f, [A.l4end + 7, CUT_END], [0, 1]);
  const reply = REPLY;
  const lock = pop(f, A.sawwirha);
  // photo thumbnail: full screen -> compose preview -> bubble
  const thumbW = 400;
  const thumbH = 300;
  const vfW = SCREEN.w;
  const vfH = SCREEN.h;
  const k = toChat;
  const replyP = springIn(f, reply, 30, 200, 0.7);
  const pw = vfW + (thumbW - vfW) * k;
  const ph = vfH + (thumbH - vfH) * k;
  const px = 40 * k;
  const py = 560 * k - 30 * fly - 170 * replyP;
  const msgs: Msg[] = [{at: reply, side: 'in', est: 150, text: 'وصلت، حيّاك'}];
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{filter: 'blur(7px)', scale: '1.04'}}>
        <VillaShot cam={bgCam} st={villaState(f)} />
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'rgba(250,236,214,0.25)'}} />
      <AbsoluteFill style={{scale: `${1 + pushIn * 1.55}`, transformOrigin: '595px 1060px', translate: `0px ${-pushIn * 40}px`}}>
        <HandBack />
        <PhoneBody>
          {/* chat UI underneath, revealed as the camera UI leaves */}
          <AbsoluteFill style={{opacity: toChat}}>
            <AbsoluteFill style={{background: 'radial-gradient(120% 60% at 50% 30%, #F4ECDF, #E9DDCA)'}} />
            <ChatHeader />
            <ChatStack msgs={msgs} f={f} bottom={SCREEN.h - 880} />
            <ComposeBar top={890} f={f} sendPop={sent} />
            <div dir="ltr" style={{position: 'absolute', left: 58, top: py + ph + 8, display: 'flex', gap: 8, opacity: fly}}>
              <svg width={46} height={26} viewBox="0 0 46 26">
                {[0, 13].map((dx) => (
                  <path key={dx} d={`M${4 + dx} 14 L ${11 + dx} 21 L ${26 + dx} 5`} fill="none" stroke={f >= A.whatsapp ? C.orange : '#8D96A0'} strokeWidth={3.6} strokeLinecap="round" strokeLinejoin="round" />
                ))}
              </svg>
            </div>
          </AbsoluteFill>
          {/* the photo: live viewfinder, then frozen at the shutter, shrinking into the chat */}
          <div style={{position: 'absolute', left: px, top: py, width: pw, height: ph, borderRadius: 4 + 24 * k, overflow: 'hidden', boxShadow: k > 0.05 ? '0 6px 16px rgba(60,40,20,0.2)' : undefined}}>
            <WorldWindow vb={[740, 850, 92, 110]} w={pw} h={ph} f={f} freeze={f >= shot ? shot : undefined} />
            {/* camera UI */}
            <AbsoluteFill style={{opacity: 1 - k}}>
              <svg width={vfW} height={vfH} style={{position: 'absolute', inset: 0}}>
                {[
                  [200, 470, 1, 1],
                  [400, 470, -1, 1],
                  [200, 720, 1, -1],
                  [400, 720, -1, -1],
                ].map(([x, y, sx, sy], i) => (
                  <path key={i} d={`M${x} ${y + 40 * sy} V ${y} H ${x + 40 * sx}`} stroke={C.orange} strokeWidth={6} fill="none" strokeLinecap="round" transform={`translate(${(300 - x) * (1 - Math.min(1, lock)) * 0.25} ${(595 - y) * (1 - Math.min(1, lock)) * 0.25})`} />
                ))}
                <circle cx={vfW / 2} cy={1020} r={62} fill="none" stroke="#FFFFFF" strokeWidth={8} />
                <circle cx={vfW / 2} cy={1020} r={50 - 8 * lerp(f, [shot - 2, shot, shot + 3], [0, 1, 0])} fill="#FFFFFF" />
              </svg>
            </AbsoluteFill>
            <AbsoluteFill style={{background: '#FFFFFF', opacity: flash}} />
          </div>
          <AbsoluteFill style={{background: C.navy, opacity: navy}} />
        </PhoneBody>
        <HandFront />
      </AbsoluteFill>
      <AbsoluteFill style={{background: C.navy, opacity: lerp(f, [CUT_END - 5, CUT_END], [0, 1])}} />
      <div style={{position: 'absolute', left: 60, right: 150, top: 236, opacity: 1 - pushIn}}>
        <TimedLine words={[{w: 'صوّر', at: A.sawwirha - 1 - CUT_SHOOT}, {w: 'العطل', at: A.sawwirha + 5 - CUT_SHOOT, hot: true}]} size={116} />
      </div>
    </AbsoluteFill>
  );
};

const LabelLayer: React.FC = () => {
  const f = useCurrentFrame();
  // dark ink on the light sets, white on the dusk sky / navy end card
  const onSky = f >= A.ziyara - 2 && f < CUT_PHONE && camAt(CAM, f).s < 1.6;
  const white = onSky || f >= CUT_END - 4;
  // over the phone shots the hand and phone fill the lower left, so the label moves under the headline
  const phoneShot = f >= CUT_PHONE && f < CUT_END - 4;
  return <IllustratedLabel top={phoneShot ? 362 : 1452} color={white ? 'rgba(255,255,255,0.72)' : 'rgba(20,56,92,0.66)'} />;
};

// ---- sound: VO, ducked bed, and only the objects' own sounds ----
const CUES: Cue[] = [
  {sfx: 'drip', at: IMPACTS[0], gainDb: -7, why: 'cold open: first drop hits the basin'},
  {sfx: 'drip', at: IMPACTS[1], gainDb: -14, why: 'second drop, on «الحنفية»'},
  {sfx: 'drip', at: IMPACTS[2], gainDb: -11, why: 'third drop, on «تنقّط»'},
  {sfx: 'note-peel', at: A.baadeen1, gainDb: -22, rate: 1.25, why: 'note on the mirror flaps on «بعدين»'},
  {sfx: 'whoosh', at: A.l1end - 2, gainDb: -19, lead: 1, why: 'the one air move: dollhouse pull-out'},
  {sfx: 'toolbox-latch', at: A.tkhallis, gainDb: -13, lead: 8, why: 'toolbox latch flips on «تخلّص»'},
  {sfx: 'note-peel', at: NOTES[0].peel!, gainDb: -13, why: 'peel: mirror note'},
  {sfx: 'note-peel', at: NOTES[1].peel!, gainDb: -16, rate: 1.08, why: 'peel: door handle note'},
  {sfx: 'note-peel', at: NOTES[2].peel!, gainDb: -15, rate: 0.94, why: 'peel: shattaf note'},
  {sfx: 'tick', at: A.islahat, gainDb: -16, why: 'checks land on «إصلاحات»'},
  {sfx: 'note-crumple', at: A.thalath + 24, gainDb: -12, why: 'glove crumples the three notes'},
  {sfx: 'note-peel', at: NOTES[3].peel!, gainDb: -16, rate: 1.04, why: 'peel: bedroom AC note'},
  {sfx: 'note-peel', at: NOTES[4].peel!, gainDb: -17, rate: 0.97, why: 'peel: majlis AC note'},
  {sfx: 'tick', at: A.mukayifat, gainDb: -15, why: 'ACs washed, on «مكيفات»'},
  {sfx: 'note-crumple', at: A.ghaseel + 22, gainDb: -16, rate: 1.1, why: 'AC notes crumpled'},
  {sfx: 'note-peel', at: NOTES[5].peel!, gainDb: -16, rate: 1.1, why: 'peel: pipe note'},
  {sfx: 'tick', at: A.sibaka, gainDb: -15, why: 'pipe run checked, on «السباكة»'},
  {sfx: 'note-peel', at: NOTES[6].peel!, gainDb: -16, rate: 0.92, why: 'peel: heater note'},
  {sfx: 'tick', at: A.sakhan + 1, gainDb: -13, rate: 1.12, why: 'last check, on «السخان»'},
  {sfx: 'msg-sent', at: A.qabl, gainDb: -13, why: 'photo + list sent, on «قبل»'},
  {sfx: 'msg-received', at: A.naakid, gainDb: -13, why: 'reply on «نأكد»'},
  {sfx: 'msg-received', at: A.walqita, gainDb: -14, why: 'part question on «والقطع»'},
  {sfx: 'msg-sent', at: A.maktuba, gainDb: -12, why: '«موافق» on «المكتوبة»'},
  {sfx: 'msg-sent', at: SEND, gainDb: -11, why: 'photo sent on «وأرسلها»'},
  {sfx: 'tick', at: SHUTTER, gainDb: -18, rate: 1.6, why: 'phone shutter click in «صوّرها»'},
  {sfx: 'msg-received', at: REPLY, gainDb: -12, why: 'reply arrives after «واتساب»'},
  {sfx: 'logo-sting', at: CUT_END + 1, gainDb: -7, why: 'end card logo sting'},
];

// master trim so the render lands near -14 LUFS with true peak under -1 dBTP (measured on the render)
const MASTER_DB = -0.6;

const Sound: React.FC = () => (
  <>
    <Audio name="VO (Ziyad)" src={staticFile('v2/day-01/vo.wav')} volume={dbToGain(MASTER_DB)} />
    <MusicBed src="v2/day-01/music-ducked.wav" frames={[0, 14, 52, 150, 172, 700, 750]} db={[-60, -60, -2, -2, 0, 0, 0].map((d) => d + MASTER_DB)} />
    <CueTrack dir="v2/day-01" cues={CUES.map((c) => ({...c, gainDb: c.gainDb + MASTER_DB}))} />
  </>
);

export const Day01v2: React.FC = () => (
  <AbsoluteFill style={{background: '#E9DCC6'}}>
    <Sequence name="S1-S4 villa" durationInFrames={CUT_PHONE}>
      <VillaPart />
    </Sequence>
    <Sequence name="S5 scope first (chat)" from={CUT_PHONE} durationInFrames={CUT_SHOOT - CUT_PHONE}>
      <ChatPart />
    </Sequence>
    <Sequence name="S6 shoot and send" from={CUT_SHOOT} durationInFrames={CUT_END - CUT_SHOOT}>
      <ShootPart />
    </Sequence>
    <Sequence name="S7 end card" from={CUT_END}>
      <EndCard
        glow="#F2A65A"
        cta={[
          {w: 'أرسل', at: 24},
          {w: 'صورها', at: 28},
          {w: 'واتساب', at: 32, hot: true},
        ]}
      />
    </Sequence>
    <Grain opacity={0.05} />
    <LabelLayer />
    <Sound />
  </AbsoluteFill>
);
