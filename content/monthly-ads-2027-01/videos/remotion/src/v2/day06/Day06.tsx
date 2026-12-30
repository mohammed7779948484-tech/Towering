import React from 'react';
import {AbsoluteFill, Img, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {Audio} from '@remotion/media';
import {evolvePath} from '@remotion/paths';
import {C, FONT} from '../../lib/brand';
import tlJson from '../../../public/v2/day-06/timeline.json';
import {makeTimeline, Timeline} from '../lib/timeline';
import {CamKey, Cam, WorldSvg, camAt, camSpeed, layerTransform} from '../lib/camera';
import {clamp, dbToGain, lerp, pop, springIn} from '../lib/motion';
import {Grain, Vignette} from '../lib/fx';
import {IllustratedLabel} from '../lib/type';
import {BackLayer, FgLayer, MidLayer, PhoneGlow} from './House';
import {Drop, GlovedHand, MixerBody, Rings, Spanner} from './Mixer';
import {LEVER_ON, LIP, MIX} from './world';
import {Msg, Phone06} from './Phone06';
import {EndCard06} from './EndCard06';
import {interpolate} from 'remotion';

/*
 * Day 06 v2 «تِك… تِك» - Tue 5 Jan 2027 (winter-visit day). A drawn night film in one continuous house:
 * the drip's sound rings roll out of the bathroom to the sleepless bed, the fix is heard as silence,
 * then the part photo, the written «موافق», and the voice note of the drip. Every frame below is read
 * from timeline.json; nothing is hard-coded in seconds.
 */
const T = makeTimeline(tlJson as unknown as Timeline);
export const DAY06_FRAMES = T.frames; // 712 (23.733 s)

const A = {
  tik1: T.word(1, 'تِك…'),
  tik2: T.word(1, 'تِك…', 'start', 1),
  tar: T.word(1, 'وطار'),
  nasallih: T.word(2, 'نصلّح'),
  khallat: T.word(2, 'الخلاط،'),
  khallatEnd: T.word(2, 'الخلاط،', 'end'),
  thalath: T.word(2, 'ثلاث'),
  tasleehat: T.word(2, 'تصليحات'),
  sagheera: T.word(2, 'صغيرة'),
  bizyara: T.word(2, 'بزيارة'),
  l2end: T.line(2, 'end'),
  walaw: T.word(3, 'ولو'),
  qita: T.word(3, 'قطعة؟'),
  soorat: T.word(3, 'صورتها،'),
  wama: T.word(4, 'وما'),
  wafaqt: T.word(4, 'وافقت'),
  kitaba: T.word(4, 'كتابة.'),
  l4end: T.line(4, 'end'),
  khudh: T.word(5, 'خذ'),
  tasjeel: T.word(5, 'تسجيل'),
  arsilh: T.word(5, 'وأرسله'),
  whatsapp: T.word(5, 'واتساب.'),
};

// sound cues already placed in the mix (timeline.json sfx_cues), as frames, for the picture to land on
const SND = {
  wrench: Math.round(5.69 * 30), // 171
  handle: LEVER_ON, // 209
  tick: Math.round(10.39 * 30), // 312
  recv: Math.round(11.3 * 30), // 339
  sent: Math.round(15.83 * 30), // 475
  dripA: Math.round(17.16 * 30), // 515
  dripB: Math.round(17.89 * 30), // 537
  voiceSent: Math.round(19.04 * 30), // 571
  reply: Math.round(20.69 * 30), // 621
};

const CUT = {
  travel: A.tik1 - 2, // 64: the camera rides the ring out of the bathroom
  whip: 160, // back to the bathroom: lands for the spanner on «نصلّح»
  fix: SND.wrench, // 171
  phone: A.walaw - 4, // 318: the phone rises over the bathroom
  rec: A.tasjeel, // 512: recorder on «تسجيل»
  zoom: SND.reply - 3, // 618: the screen fills the frame
  end: T.endCard, // 622
};

const lin = (t: number) => t;
const accel = (t: number) => t * t;
const decel = (t: number) => 1 - (1 - t) * (1 - t);

const KEYS: CamKey[] = [
  {f: 0, x: 160, y: -2100, s: 1.6},
  {f: CUT.travel - 2, x: 168, y: -2096, s: 1.7, ease: lin},
  {f: 84, x: 760, y: -2950, s: 0.32},
  {f: 110, x: 7050, y: -2500, s: 0.4},
  {f: 124, x: 6980, y: -2420, s: 0.43, ease: lin},
  {f: 150, x: 6150, y: -1430, s: 0.9},
  {f: CUT.whip, x: 6156, y: -1426, s: 0.92, ease: lin},
  {f: 165, x: 3300, y: -2400, s: 0.42, ease: accel},
  {f: CUT.fix, x: 330, y: -2100, s: 1.22, ease: decel},
  {f: CUT.phone, x: 320, y: -2104, s: 1.3, ease: lin},
  {f: 346, x: 3900, y: -2700, s: 0.5},
  {f: 490, x: 4300, y: -2550, s: 0.55, ease: lin},
  {f: 522, x: 6050, y: -1500, s: 0.8},
  {f: 712, x: 6080, y: -1480, s: 0.86, ease: lin},
];

// ======================================================================================================
// The fix choreography (world units round the bonnet nut)
// ======================================================================================================
const NUT = {x: MIX.x1 + 8, y: (MIX.nutTop + MIX.bodyTop) / 2};

const fixState = (f: number) => {
  const enter = lerp(f, [158, CUT.fix], [1, 0], decel);
  const leave = lerp(f, [203, 214], [0, 1], accel);
  const bump = (a: number, b: number, c: number) => lerp(f, [a, b], [0, 1]) - lerp(f, [b, c], [0, 1]);
  const turn = bump(174, 184, 189) + bump(189, 199, 203);
  const spannerOn = f >= 158 && f < 215;
  // lever: on in the night shots, off (above frame) in the fix, lowered back on and seated on the click
  const raised = f < 158 ? 0 : f < LEVER_ON - 4 ? -14 : lerp(f, [LEVER_ON - 4, LEVER_ON], [-14, 0], accel);
  const settle = f >= LEVER_ON ? Math.sin(Math.min(1, (f - LEVER_ON) / 6) * Math.PI) * Math.exp(-(f - LEVER_ON) / 5) * 2.5 : 0;
  return {enter, leave, turn, spannerOn, leverOff: 0, leverRot: raised + settle};
};

const Hero: React.FC<{f: number; warm: number}> = ({f, warm}) => {
  const st = fixState(f);
  const badge = pop(f, SND.tick);
  const tick = 'M -14 0 L -4 10 L 16 -12';
  const ev = evolvePath(lerp(f, [SND.tick + 2, SND.tick + 9], [0, 1]), tick);
  return (
    <g>
      <MixerBody f={f} warm={warm} leverOff={st.leverOff} leverRot={st.leverRot} />
      <Drop f={f} />
      {st.spannerOn ? (
        <g transform={`translate(${NUT.x + st.enter * 700 + st.leave * 800} ${NUT.y + st.enter * 120 - st.leave * 40}) rotate(${36 - st.turn * 5}) scale(${1 - 0.14 * st.turn} 1)`}>
          <Spanner warm={warm} />
          <g transform="translate(430 0) scale(0.9)">
            <GlovedHand warm={warm} />
          </g>
        </g>
      ) : null}
      {/* the dry spout: a check where the drop used to hang */}
      {badge > 0 ? (
        <g transform={`translate(${LIP.x} ${LIP.y + 58}) scale(${Math.max(0, badge)})`} opacity={lerp(f, [CUT.phone + 4, CUT.phone + 12], [1, 0])}>
          <circle r={36} fill="#FFFFFF" />
          <circle r={31} fill={C.orange} />
          <path d={tick} fill="none" stroke="#FFFFFF" strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
        </g>
      ) : null}
    </g>
  );
};

/** the whole house through one camera; `extraBlur` softens everything (behind the phone) */
const World: React.FC<{f: number; cam: Cam; extraBlur?: number}> = ({f, cam, extraBlur = 0}) => {
  const sp = camSpeed(KEYS, f);
  const mb = Math.min(10, Math.hypot(sp.dx, sp.dy) * 0.05 + sp.ds * 0.012);
  const back = Math.max(0, Math.min(9, (cam.s - 0.6) * 8));
  const warm = lerp(f, [166, 186], [0, 1]) * lerp(f, [CUT.phone, CUT.phone + 20], [1, 0.4]);
  const bl = (b: number) => {
    const t = b + mb + extraBlur;
    return t > 0.3 ? `blur(${t.toFixed(2)}px)` : 'none';
  };
  return (
    <AbsoluteFill>
      <WorldSvg cam={cam} style={{filter: `brightness(0.66) contrast(1.15) saturate(1.12) ${bl(back).replace('none', '')}`}}>
        <BackLayer f={f} />
      </WorldSvg>
      <WorldSvg cam={cam} style={{filter: `brightness(0.78) contrast(1.1) ${bl(0).replace('none', '')}`}}>
        <MidLayer f={f} />
      </WorldSvg>
      <WorldSvg cam={cam} style={{filter: bl(0)}}>
        <Hero f={f} warm={warm} />
      </WorldSvg>
      <WorldSvg cam={cam} style={{filter: bl(0), mixBlendMode: 'screen'}}>
        <PhoneGlow f={f} />
        <Rings f={f} s={cam.s} />
      </WorldSvg>
      {/* warm work light from the right in the fix shot (light only: no fixture, no cable) */}
      {warm > 0 ? (
        <AbsoluteFill style={{background: 'radial-gradient(70% 45% at 96% 38%, rgba(255,210,160,0.34), rgba(255,210,160,0) 70%)', opacity: warm, mixBlendMode: 'screen'}} />
      ) : null}
      <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, filter: `blur(${(16 + mb + extraBlur).toFixed(1)}px)`}}>
        <g transform={layerTransform(cam, 1.25)}>
          <FgLayer />
        </g>
      </svg>
      <Vignette strength={0.55} color="2,6,14" />
    </AbsoluteFill>
  );
};

// ======================================================================================================
// Type: one static line at a time, never word by word, never the VO's words
// ======================================================================================================
const Line: React.FC<{lines: string[]; hot?: string; at: number; out?: number; hotAt?: number; size?: number; top?: number}> = ({lines, hot, at, out, hotAt, size = 104, top = 236}) => {
  const f = useCurrentFrame();
  const p = at <= 0 ? 1 : springIn(f, at, 30, 200, 0.6);
  const o = out === undefined ? 0 : lerp(f, [out, out + 8], [0, 1]);
  if (p <= 0 || o >= 1) return null;
  const sweep = hotAt === undefined ? 1 : lerp(f, [hotAt, hotAt + 8], [0, 1]);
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
        fontWeight: 700,
        fontSize: size,
        lineHeight: 1.3,
        color: '#FFFFFF',
        textAlign: 'right',
        textShadow: '0 4px 24px rgba(2,8,20,0.75)',
        opacity: p * (1 - o),
        translate: `0px ${(1 - p) * 30 - o * 40}px`,
        filter: `blur(${(1 - p) * 6 + o * 6}px)`,
      }}
    >
      {lines.map((ln, i) => {
        if (!hot || !ln.includes(hot)) return <div key={i}>{ln}</div>;
        const [a, b] = ln.split(hot);
        return (
          <div key={i}>
            {a}
            <span style={{position: 'relative', display: 'inline-block'}}>
              {hot}
              <span aria-hidden style={{position: 'absolute', inset: 0, color: C.orange, clipPath: `inset(0 0 0 ${(1 - sweep) * 100}%)`, whiteSpace: 'nowrap'}}>
                {hot}
              </span>
            </span>
            {b}
          </div>
        );
      })}
    </div>
  );
};

// ======================================================================================================
// «من ثلاث تصليحات»: the visit's three slots. The mixer takes one; the other two are the viewer's.
// ======================================================================================================
const Slot: React.FC<{f: number; at: number; text: string; done?: boolean}> = ({f, at, text, done}) => {
  const p = springIn(f, at - 2, 30);
  if (p <= 0) return null;
  const c = pop(f, at);
  const tick = 'M22 37 L32 47 L50 27';
  const ev = evolvePath(lerp(f, [at + 3, at + 10], [0, 1]), tick);
  return (
    <div dir="rtl" style={{display: 'flex', alignItems: 'center', gap: 16, height: 84, opacity: p * (done ? 1 : 0.92), translate: `${(1 - p) * 60}px 0px`}}>
      <svg width={66} height={66} viewBox="0 0 72 72" style={{flex: 'none', overflow: 'visible'}}>
        <g transform={`translate(36 36) scale(${Math.max(0, c)}) translate(-36 -36)`}>
          {done ? (
            <>
              <circle cx={36} cy={36} r={32} fill="#FFFFFF" />
              <circle cx={36} cy={36} r={28} fill={C.orange} />
              <path d={tick} fill="none" stroke="#FFFFFF" strokeWidth={6.5} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
            </>
          ) : (
            <circle cx={36} cy={36} r={28} fill="none" stroke="rgba(255,255,255,0.8)" strokeWidth={4} strokeDasharray="9 7" />
          )}
        </g>
      </svg>
      <div
        style={{
          height: 74,
          padding: '0 28px',
          borderRadius: 37,
          background: done ? 'rgba(10,22,40,0.88)' : 'rgba(10,22,40,0.6)',
          border: done ? 'none' : '2px dashed rgba(255,255,255,0.45)',
          color: '#FFFFFF',
          fontFamily: FONT,
          fontWeight: 700,
          fontSize: 48,
          lineHeight: '72px',
          whiteSpace: 'nowrap',
          boxShadow: '0 10px 26px rgba(0,0,0,0.35)',
        }}
      >
        {text}
      </div>
    </div>
  );
};

const VisitSlots: React.FC = () => {
  const f = useCurrentFrame();
  const out = lerp(f, [CUT.phone + 2, CUT.phone + 10], [0, 1]);
  if (f < A.thalath - 4 || out >= 1) return null;
  const pill = pop(f, A.bizyara);
  return (
    <div style={{position: 'absolute', right: 150, top: 236, display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 8, opacity: 1 - out, translate: `0px ${-out * 40}px`}}>
      <div style={{height: 70, display: 'flex', alignItems: 'center'}}>
        {pill > 0 ? (
          <div dir="rtl" lang="ar" style={{height: 66, padding: '0 30px', borderRadius: 33, background: C.orange, color: '#FFFFFF', fontFamily: FONT, fontWeight: 700, fontSize: 42, lineHeight: '64px', scale: `${0.7 + 0.3 * Math.min(1.1, pill)}`, opacity: Math.min(1, pill * 1.6), transformOrigin: 'right center'}}>
            زيارة الشتاء
          </div>
        ) : null}
      </div>
      <Slot f={f} at={A.thalath} text="الخلاط اللي ينقّط" done />
      <Slot f={f} at={A.tasleehat} text="تصليحة ثانية؟" />
      <Slot f={f} at={A.sagheera} text="وثالثة؟" />
    </div>
  );
};

/** small white Towering mark, bottom-left above the label */
const CornerMark: React.FC<{from: number; to: number}> = ({from, to}) => {
  const f = useCurrentFrame();
  const o = lerp(f, [from, from + 8], [0, 0.9]) * lerp(f, [to - 6, to], [1, 0]);
  if (o <= 0) return null;
  return <Img src={staticFile('v2/day-06/monogram-white.png')} style={{position: 'absolute', left: 60, top: 1372, height: 64, opacity: o, filter: 'drop-shadow(0 2px 8px rgba(0,0,0,0.5))'}} />;
};

// ======================================================================================================
// L3-L5: the phone
// ======================================================================================================
const PRE = CUT.phone - 40;
/** the customer taps the photo on «صورتها» and closes it before typing */
const VIEW: [number, number] = [A.soorat + 2, A.wama + 34];
const SPIKES = [SND.dripA, SND.dripB];
const MSGS: Msg[] = [
  {at: PRE, side: 'in', est: 60, chip: 'أمس'},
  {at: PRE, side: 'out', est: 150, text: 'السلام عليكم، زيارة الشتاء تشمل الخلاط؟', ticksAt: PRE},
  {at: PRE, side: 'in', est: 150, text: 'وعليكم السلام، إيه من التصليحات الصغيرة'},
  {at: PRE, side: 'in', est: 60, chip: 'اليوم'},
  {at: PRE, side: 'out', est: 150, text: 'خلاط الحمّام ينقّط طول الليل', ticksAt: PRE},
  {at: PRE, side: 'in', est: 100, text: 'حيّاك، نمرّك الصبح'},
  {at: SND.recv, side: 'in', est: 470, photo: true, text: 'الخرطوشة تالفة. هذي البديلة،\nنركّبها؟'},
  {at: A.kitaba - 1, typing: [VIEW[1] + 4, A.kitaba - 1], side: 'out', est: 110, text: 'موافق', ticksAt: SND.sent + 6},
  {at: SND.voiceSent - 2, side: 'out', est: 130, voice: {spikes: [4, 25], dur: '0:03'}, ticksAt: A.whatsapp + 2},
  {at: SND.reply - 1, side: 'in', est: 100, text: 'وصلنا الصوت. وش حيّك؟'},
];

const PhoneBeat: React.FC = () => {
  const g = useCurrentFrame();
  const f = g + CUT.phone;
  const rise = springIn(g, 0, 30, 200, 0.8);
  const lift = springIn(f, CUT.rec - 8, 30, 200, 0.9);
  const zoom = lerp(f, [CUT.zoom, CUT.end + 8], [0, 1], (t) => t * t * (3 - 2 * t));
  const sc = (1 + 0.1 * lift) * (1 + 2.4 * zoom);
  return (
    <AbsoluteFill
      style={{
        translate: `0px ${(1 - rise) * 1300 - 90 * lift}px`,
        scale: `${sc}`,
        transformOrigin: '540px 1010px',
      }}
    >
      <Phone06 f={f} msgs={MSGS} recAt={CUT.rec} sendAt={SND.voiceSent - 3} spikes={SPIKES} viewer={VIEW} />
    </AbsoluteFill>
  );
};

// ======================================================================================================

export const Day06v2: React.FC = () => {
  const f = useCurrentFrame();
  const cam = camAt(KEYS, f);
  const behind = lerp(f, [CUT.phone, CUT.phone + 14], [0, 22]);
  const dim = lerp(f, [CUT.phone, CUT.phone + 14], [0, 0.45]);
  return (
    <AbsoluteFill style={{background: '#050C18'}}>
      {f < CUT.end + 10 ? (
        <AbsoluteFill>
          <World f={f} cam={cam} extraBlur={behind} />
          <AbsoluteFill style={{background: '#040A16', opacity: dim}} />
        </AbsoluteFill>
      ) : null}

      <Sequence name="S1 hook type" durationInFrames={CUT.travel + 12}>
        <Line lines={['الحنفية تعدّ', 'معك الليل؟']} hot="الليل؟" at={0} hotAt={A.tik1 - 43} out={CUT.travel} size={108} />
      </Sequence>
      <Sequence name="S4 the visit's three slots" from={A.thalath - 4} durationInFrames={CUT.phone + 12 - (A.thalath - 4)}>
        <Sequence from={-(A.thalath - 4)} layout="none">
          <VisitSlots />
        </Sequence>
      </Sequence>

      <Sequence name="S5-S6 phone (part photo, موافق, voice note)" from={CUT.phone} durationInFrames={CUT.end + 12 - CUT.phone}>
        <PhoneBeat />
        <Sequence from={-CUT.phone} layout="none">
          <Line lines={['القطعة…', 'بكلمة منك']} hot="بكلمة منك" at={A.walaw} hotAt={A.kitaba} out={CUT.rec - 10} size={100} />
          <Line lines={['صوت التنقيط يكفي']} hot="يكفي" at={CUT.rec - 4} hotAt={SND.dripA} out={CUT.zoom} size={96} />
        </Sequence>
      </Sequence>

      <Sequence name="end card" from={CUT.end}>
        <AbsoluteFill style={{opacity: interpolate(f, [CUT.end, CUT.end + 6], [0, 1], clamp)}}>
          <EndCard06 />
        </AbsoluteFill>
      </Sequence>

      <CornerMark from={CUT.fix} to={CUT.end} />
      <IllustratedLabel color="rgba(255,255,255,0.62)" />
      <Grain opacity={0.06} />

      {/* the finished day-06 mix (VO, ducked bed, night room tone, real-object effects), already at -14 LUFS */}
      <Audio name="day-06 mix (timeline.json cues)" src={staticFile('v2/day-06/mix-preview.wav')} volume={dbToGain(MASTER_DB)} />
    </AbsoluteFill>
  );
};

const MASTER_DB = 0;
