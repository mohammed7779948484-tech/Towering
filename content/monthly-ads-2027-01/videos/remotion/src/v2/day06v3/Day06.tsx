import React from 'react';
import {AbsoluteFill, Img, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {Audio} from '@remotion/media';
import {evolvePath} from '@remotion/paths';
import {C, FONT} from '../../lib/brand';
import tlJson from '../../../public/v2/day-06v3/timeline.json';
import {makeTimeline, Timeline} from '../lib/timeline';
import {CamKey, Cam, WorldSvg, camAt, camSpeed, layerTransform} from '../lib/camera';
import {clamp, lerp, pop, springIn} from '../lib/motion';
import {Grain, Vignette} from '../lib/fx';
import {BackLayer, FgLayer, MidLayer, PhoneGlow} from './House';
import {Drop, GlovedHand, MixerBody, MixerPose, SEATED, Spanner} from './Mixer';
import {LIP, MIX} from './world';
import {ChatPhone, CtaPhone, Msg} from './Phone06';
import {EndCard06} from './EndCard06';

/*
 * Day 06 v3 «تِك… تِك» - Tue 5 Jan 2027 (winter-visit day). A drawn night film in one continuous house.
 * Drips in the dark bathroom, the sleepless bed down the corridor, then the visit: lever off, bonnet nut
 * off, the worn cartridge out; its photo in the chat and the written «موافق»; the new cartridge in and a
 * dry, still spout. Last, the viewer's own move: hold the mic, record the drip, send it. Every sound frame
 * comes from public/v2/day-06v3/timeline.json (the v3 mix); words are read from it by name.
 */
const T = makeTimeline(tlJson as unknown as Timeline);
export const DAY06_FRAMES = T.frames; // 712 (23.733 s)

const A = {
  tik1: T.word(1, 'تِك…'),
  thalath: T.word(2, 'ثلاث'),
  tasleehat: T.word(2, 'تصليحات'),
  sagheera: T.word(2, 'صغيرة'),
  bizyara: T.word(2, 'بزيارة'),
  walaw: T.word(3, 'ولو'),
  soorat: T.word(3, 'صورتها،'),
  wama: T.word(4, 'وما'),
  kitaba: T.word(4, 'كتابة.'),
  tasjeel: T.word(5, 'تسجيل'),
  arsilh: T.word(5, 'وأرسله'),
  whatsapp: T.word(5, 'واتساب.'),
};

/** sound cues in the v3 mix (timeline.json sfx_cues), as frames */
const cue = (name: string, n = 0) => {
  const c = (tlJson as unknown as {sfx_cues: {sfx: string; t: number}[]}).sfx_cues.filter((x) => x.sfx === name).sort((a, b) => a.t - b.t)[n];
  return Math.round(c.t * 30);
};
const SND = {
  leverOff: cue('mixer-handle', 0), // 180
  wrench: cue('wrench'), // 201 clink, turns ~+17 / +23 f
  cartOut: cue('cartridge', 0), // 242
  recv: cue('msg-received', 0), // 339
  sent: cue('msg-sent', 0), // 475
  cartIn: cue('cartridge', 1), // 481
  seat: cue('mixer-handle', 1), // 490
  tick: cue('tick'), // 499
  dripA: cue('drip-phone', 0), // 515
  dripB: cue('drip-phone', 1), // 537
  voiceSent: cue('msg-sent', 1), // 571
  reply: cue('msg-received', 1), // 610
};

const CUT = {
  fix: 171, // hard cut from the bedroom on «نصلّح»
  phone: A.walaw - 4, // 318
  install: SND.sent + 2, // 477
  dry: 495,
  cta: A.tasjeel - 2, // 510
  end: 628,
};
const HARD_CUTS = [CUT.fix, CUT.install, CUT.dry, CUT.cta + 1];

const lin = (t: number) => t;
const decel = (t: number) => 1 - (1 - t) * (1 - t);
const accel = (t: number) => t * t;
const smooth = (t: number) => t * t * (3 - 2 * t);

const KEYS: CamKey[] = [
  {f: 0, x: 160, y: -2100, s: 1.6},
  {f: A.tik1 - 4, x: 168, y: -2096, s: 1.7, ease: lin},
  {f: 84, x: 760, y: -2950, s: 0.32},
  {f: 110, x: 7050, y: -2500, s: 0.4},
  {f: 124, x: 6980, y: -2420, s: 0.43, ease: lin},
  {f: 150, x: 6150, y: -1430, s: 0.9},
  {f: CUT.fix - 1, x: 6158, y: -1424, s: 0.95, ease: lin},
  // S4 the fix: tight on the bonnet, a new framing (the spout is out of frame)
  {f: CUT.fix, x: 332, y: -2262, s: 2.45},
  {f: CUT.phone, x: 322, y: -2270, s: 2.62, ease: lin},
  // behind the chat phone: the bathroom pulls back, out of focus
  {f: CUT.phone + 28, x: 900, y: -2600, s: 0.7},
  {f: CUT.install - 1, x: 1300, y: -2500, s: 0.74, ease: lin},
  // S6a the new cartridge in (closer, higher than S4)
  {f: CUT.install, x: 262, y: -2212, s: 3.7},
  {f: CUT.dry - 1, x: 262, y: -2220, s: 3.85, ease: lin},
  // S6b macro on the dry aerator
  {f: CUT.dry, x: 66, y: -2110, s: 4.3},
  {f: CUT.cta, x: 58, y: -2104, s: 4.75, ease: lin},
  // S7 behind the phone in the hand: the moonlit bedroom, far out of focus
  {f: CUT.cta + 1, x: 8200, y: -3000, s: 0.42},
  {f: 712, x: 8050, y: -2900, s: 0.45, ease: lin},
];

// ======================================================================================================
// The cartridge swap (world units round the mixer)
// ======================================================================================================
const NUT = {x: MIX.cx, y: (MIX.nutTop + MIX.bodyTop) / 2};
const CART_Y = MIX.bodyTop + 110; // cartridge local origin when seated

const bump = (f: number, a: number, b: number, c: number) => lerp(f, [a, b], [0, 1]) - lerp(f, [b, c], [0, 1]);

const poseAt = (f: number): MixerPose => {
  if (f < CUT.fix || (f >= CUT.phone && f < CUT.install)) return SEATED;
  if (f >= CUT.dry) return {...SEATED, cartWorn: false};
  if (f >= CUT.install) {
    const down = lerp(f, [CUT.install, SND.cartIn + 5], [118, 0], (t) => t * t * (3 - 2 * t));
    const twist = bump(f, SND.seat - 3, SND.seat, SND.seat + 4) * 5;
    return {...SEATED, leverGone: true, bonnetGone: true, cartWorn: false, cartLift: down, cartRot: twist};
  }
  // S4: lever off, then the bonnet nut with the spanner, then the worn cartridge up and out
  const lv = lerp(f, [SND.leverOff, SND.leverOff + 15], [0, 1], accel);
  const bn = lerp(f, [226, 240], [0, 1], accel);
  const up = lerp(f, [SND.cartOut - 1, SND.cartOut + 14], [0, 205], decel);
  const show = lerp(f, [SND.cartOut + 14, SND.cartOut + 32], [0, 1], smooth);
  const drift = f > SND.cartOut + 32 ? Math.sin((f - SND.cartOut) / 14) * 3 : 0;
  return {
    leverLift: 330 * lv,
    leverX: 280 * lv,
    leverRot: -16 * lv,
    leverGone: f >= SND.leverOff + 16,
    bonnetLift: 260 * bn,
    bonnetX: 380 * bn,
    bonnetGone: f >= 240,
    cartLift: up + 30 * show + drift,
    cartX: -34 * show,
    cartRot: -11 * show + drift * 0.6,
    cartWorn: true,
  };
};

const Hero: React.FC<{f: number; warm: number}> = ({f, warm}) => {
  const P = poseAt(f);
  const {cx, capTop} = MIX;
  // lever hand: a fist round the blade, rides the lever off
  const lvHand = f >= CUT.fix && f < SND.leverOff + 17;
  const lvIn = lerp(f, [CUT.fix, SND.leverOff - 2], [1, 0], decel);
  // spanner on the hex nut
  const spOn = f >= 192 && f < 241;
  const spIn = lerp(f, [192, SND.wrench], [1, 0], decel);
  const turn = bump(f, 210, 218, 220) + bump(f, 220, 224, 226);
  const bn = lerp(f, [226, 240], [0, 1], accel);
  // cartridge hand: grips the stem, pulls the old one, later pushes the new one home
  const ctOld = f >= SND.cartOut - 8 && f < CUT.phone;
  const ctNew = f >= CUT.install && f < CUT.dry;
  const ctIn = ctOld ? lerp(f, [SND.cartOut - 8, SND.cartOut - 1], [1, 0], decel) : 0;
  const ctOut = ctNew ? lerp(f, [SND.seat + 2, CUT.dry - 1], [0, 1], accel) : 0;
  const badge = pop(f, SND.tick);
  const tick = 'M -14 0 L -4 10 L 16 -12';
  const ev = evolvePath(lerp(f, [SND.tick + 2, SND.tick + 9], [0, 1]), tick);
  return (
    <g>
      <MixerBody f={f} warm={warm} pose={P} />
      <Drop f={f} />
      {lvHand ? (
        <g transform={`translate(${P.leverX} ${-P.leverLift}) rotate(${P.leverRot} ${cx} ${capTop})`}>
          <g transform={`translate(${cx + 128 + lvIn * 420} ${capTop - 70 + lvIn * 260}) rotate(-13) scale(0.5)`}>
            <GlovedHand warm={warm} />
          </g>
        </g>
      ) : null}
      {spOn ? (
        <g transform={`translate(${NUT.x + spIn * 520 + bn * 380} ${NUT.y + spIn * 60 - bn * 260}) rotate(${-14 + turn * 7}) scale(0.62)`}>
          <Spanner warm={warm} turn={turn} />
          <g transform={`translate(${420 * (1 - 0.18 * turn)} 2) scale(0.8)`}>
            <GlovedHand warm={warm} />
          </g>
        </g>
      ) : null}
      {ctOld || ctNew ? (
        <g transform={`translate(${cx + P.cartX} ${CART_Y - P.cartLift}) rotate(${P.cartRot})`}>
          <g transform={`translate(${-ctIn * 260 - ctOut * 200} ${-176 - ctIn * 300 - ctOut * 320}) rotate(-90) scale(0.42 -0.42)`}>
            <GlovedHand warm={warm} />
          </g>
        </g>
      ) : null}
      {/* the dry aerator: a small check where the drop used to hang */}
      {badge > 0 && f < CUT.cta + 1 ? (
        <g transform={`translate(${LIP.x + 34} ${LIP.y + 34}) scale(${0.3 * Math.max(0, badge)})`}>
          <circle r={36} fill="#FFFFFF" />
          <circle r={31} fill={C.orange} />
          <path d={tick} fill="none" stroke="#FFFFFF" strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
        </g>
      ) : null}
    </g>
  );
};

/** the whole house through one camera; `extraBlur` softens everything (behind a phone) */
const World: React.FC<{f: number; cam: Cam; extraBlur?: number}> = ({f, cam, extraBlur = 0}) => {
  const sp = camSpeed(KEYS, f);
  const nearCut = HARD_CUTS.some((c) => f >= c - 1 && f <= c);
  const mb = nearCut ? 0 : Math.min(10, Math.hypot(sp.dx, sp.dy) * 0.05 + sp.ds * 0.012);
  const back = Math.max(0, Math.min(7, (cam.s - 0.6) * 4));
  const inFix = (f >= CUT.fix && f < CUT.phone) || (f >= CUT.install && f < CUT.cta + 1);
  const warm = inFix ? 1 : 0;
  const bl = (b: number) => {
    const t = b + mb + extraBlur;
    return t > 0.3 ? `blur(${t.toFixed(2)}px)` : '';
  };
  return (
    <AbsoluteFill>
      <WorldSvg cam={cam} style={{filter: `brightness(${inFix ? 0.78 : 0.92}) contrast(1.14) saturate(1.1) ${bl(back)}`}}>
        <BackLayer f={f} />
      </WorldSvg>
      <WorldSvg cam={cam} style={{filter: `brightness(1.02) ${bl(inFix ? back * 0.5 : 0)}`}}>
        <MidLayer f={f} />
      </WorldSvg>
      <WorldSvg cam={cam} style={{filter: bl(0) || undefined}}>
        <Hero f={f} warm={warm} />
      </WorldSvg>
      <WorldSvg cam={cam} style={{filter: bl(0) || undefined, mixBlendMode: 'screen'}}>
        <PhoneGlow f={f} />
      </WorldSvg>
      {/* warm work light from the right in the fix shots (light only: no fixture, no cable), with a real falloff */}
      {warm > 0 ? (
        <>
          <AbsoluteFill style={{background: 'radial-gradient(85% 60% at 100% 34%, rgba(255,214,168,0.42), rgba(255,200,150,0.16) 45%, rgba(255,200,150,0) 75%)', mixBlendMode: 'screen'}} />
          <AbsoluteFill style={{background: 'radial-gradient(70% 55% at 0% 90%, rgba(4,9,18,0.55), rgba(4,9,18,0) 70%)'}} />
        </>
      ) : null}
      <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, filter: `blur(${(16 + mb + extraBlur).toFixed(1)}px)`}}>
        <g transform={layerTransform(cam, 1.25)}>
          <FgLayer />
        </g>
      </svg>
      <Vignette strength={0.58} color="2,6,14" />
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
        textShadow: '0 4px 24px rgba(2,8,20,0.8), 0 1px 3px rgba(2,8,20,0.6)',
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
    <div dir="rtl" style={{display: 'flex', alignItems: 'center', gap: 16, height: 84, opacity: p * (done ? 1 : 0.94), translate: `${(1 - p) * 60}px 0px`}}>
      <svg width={66} height={66} viewBox="0 0 72 72" style={{flex: 'none', overflow: 'visible'}}>
        <g transform={`translate(36 36) scale(${Math.max(0, c)}) translate(-36 -36)`}>
          {done ? (
            <>
              <circle cx={36} cy={36} r={32} fill="#FFFFFF" />
              <circle cx={36} cy={36} r={28} fill={C.orange} />
              <path d={tick} fill="none" stroke="#FFFFFF" strokeWidth={6.5} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
            </>
          ) : (
            <circle cx={36} cy={36} r={28} fill="rgba(10,22,40,0.45)" stroke="rgba(255,255,255,0.85)" strokeWidth={4} strokeDasharray="9 7" />
          )}
        </g>
      </svg>
      <div
        style={{
          height: 74,
          padding: '0 28px',
          borderRadius: 37,
          background: done ? 'rgba(10,22,40,0.9)' : 'rgba(10,22,40,0.72)',
          border: done ? 'none' : '2px dashed rgba(255,255,255,0.5)',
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
  return <Img src={staticFile('v2/day-06v3/monogram-white.png')} style={{position: 'absolute', left: 60, top: 1360, height: 60, opacity: o, filter: 'drop-shadow(0 2px 8px rgba(0,0,0,0.5))'}} />;
};

/** the scene label on a small dark chip, so it reads on any background */
const Label: React.FC<{text: string; top: number}> = ({text, top}) => (
  <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, top, padding: '4px 16px 6px', borderRadius: 12, background: 'rgba(4,10,20,0.6)', fontFamily: FONT, fontSize: 28, fontWeight: 500, color: 'rgba(255,255,255,0.86)', lineHeight: 1.3, whiteSpace: 'nowrap'}}>
    {text}
  </div>
);

// ======================================================================================================
// S5: the chat phone (screen only). It opens on the customer's message and goes straight to the photo.
// ======================================================================================================
const VIEW: [number, number] = [A.soorat + 2, A.wama + 22];
const CHAT: Msg[] = [
  {at: CUT.phone - 40, side: 'in', est: 56, chip: 'اليوم'},
  {at: CUT.phone - 40, side: 'out', est: 120, text: 'خلاط الحمّام ينقّط طول الليل', ticksAt: CUT.phone - 40},
  {at: CUT.phone - 40, side: 'in', est: 100, text: 'حيّاك، وش أنسب وقت لك؟'},
  {at: SND.recv, side: 'in', est: 520, photo: true, text: 'الخرطوشة تالفة. هذي البديلة،\nنركّبها؟'},
  {at: SND.sent - 1, typing: [VIEW[1] + 6, SND.sent - 1], side: 'out', est: 100, text: 'موافق', ticksAt: SND.sent + 6},
];
const CHAT_W = 500;

const ChatBeat: React.FC = () => {
  const g = useCurrentFrame();
  const f = g + CUT.phone;
  const rise = springIn(g, 0, 30, 200, 0.8);
  const drift = lerp(f, [CUT.phone, CUT.install], [0, 1]);
  return (
    <AbsoluteFill style={{translate: `0px ${(1 - rise) * 1400}px`}}>
      <div style={{position: 'absolute', left: 505 - CHAT_W / 2, top: 376, scale: `${1 + 0.03 * drift}`, transformOrigin: '50% 60%'}}>
        <ChatPhone f={f} msgs={CHAT} viewer={VIEW} w={CHAT_W} />
      </div>
    </AbsoluteFill>
  );
};

// ======================================================================================================
// S7: the viewer's own move. A phone in the hand, seen close: thumb on the mic, the drip in the waveform.
// ======================================================================================================
const CTA_MSGS: Msg[] = [
  {at: CUT.cta - 40, side: 'in', est: 56, chip: 'اليوم'},
  {at: SND.voiceSent - 1, side: 'out', est: 120, voice: {spikes: [4, 24], dur: '0:03'}, ticksAt: A.whatsapp + 2},
  {at: SND.reply - 1, side: 'in', est: 100, text: 'وصلنا الصوت، وش أنسب وقت لك؟'},
];
const CTA_W = 1000;

/** a left thumb from the lower-left reaching the mic, the palm behind the phone's corner, a white thobe cuff */
const Thumb: React.FC<{f: number; press: number}> = ({press}) => (
  <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
    <defs>
      <linearGradient id="th-skin" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#D9A27C" />
        <stop offset="0.5" stopColor="#B57A55" />
        <stop offset="1" stopColor="#7A4C33" />
      </linearGradient>
      <radialGradient id="th-screen" cx="0.8" cy="0.1" r="0.8">
        <stop offset="0" stopColor="#9FB8E6" stopOpacity={0.55} />
        <stop offset="1" stopColor="#9FB8E6" stopOpacity={0} />
      </radialGradient>
      <linearGradient id="th-nail" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#F2D3C0" />
        <stop offset="1" stopColor="#C99A82" />
      </linearGradient>
      <linearGradient id="th-cuff" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#B9C3D3" />
        <stop offset="0.5" stopColor="#F2F4F7" />
        <stop offset="1" stopColor="#9EA9BB" />
      </linearGradient>
      <filter id="th-sh" x="-30%" y="-30%" width="160%" height="160%">
        <feGaussianBlur stdDeviation="14" />
      </filter>
      <filter id="th-soft" x="-30%" y="-30%" width="160%" height="160%">
        <feGaussianBlur stdDeviation="2" />
      </filter>
    </defs>
    <g transform={`translate(${-6 * press} ${8 * press})`}>
      {/* shadow of the thumb on the screen */}
      <path d="M 40 1930 C 70 1760, 120 1620, 200 1500 C 230 1460, 270 1450, 290 1475 C 305 1500, 290 1540, 260 1580 C 200 1680, 170 1800, 170 1930 Z" fill="#000" opacity={0.35} filter="url(#th-sh)" transform="translate(26 22)" />
      {/* the palm mass and the cuff, off the bottom-left */}
      <path d="M -60 1760 C 40 1700, 120 1720, 190 1800 L 230 1960 L -60 1960 Z" fill="url(#th-skin)" />
      <path d="M -80 1850 C 20 1800, 120 1820, 220 1900 L 240 1990 L -80 1990 Z" fill="url(#th-cuff)" />
      {/* the thumb */}
      <path d="M 40 1930 C 70 1760, 120 1620, 200 1500 C 230 1460, 270 1450, 290 1475 C 305 1500, 290 1540, 260 1580 C 200 1680, 170 1800, 170 1930 Z" fill="url(#th-skin)" />
      <path d="M 40 1930 C 70 1760, 120 1620, 200 1500 C 230 1460, 270 1450, 290 1475 C 305 1500, 290 1540, 260 1580 C 200 1680, 170 1800, 170 1930 Z" fill="url(#th-screen)" style={{mixBlendMode: 'screen'}} />
      {/* knuckle crease and the nail */}
      <path d="M 150 1660 C 175 1650, 205 1660, 220 1680" stroke="#6E4330" strokeWidth={4} fill="none" opacity={0.5} filter="url(#th-soft)" />
      <path d="M 224 1492 C 240 1470, 268 1466, 280 1482 C 288 1496, 282 1518, 266 1532 C 250 1544, 228 1538, 222 1522 C 218 1512, 218 1500, 224 1492 Z" fill="url(#th-nail)" opacity={0.9} />
      <path d="M 236 1488 C 248 1478, 262 1478, 270 1486" stroke="#FFFFFF" strokeWidth={3} opacity={0.5} fill="none" />
    </g>
  </svg>
);

const CtaBeat: React.FC = () => {
  const g = useCurrentFrame();
  const f = g + CUT.cta;
  const recAt = A.tasjeel + 1;
  const sendAt = SND.voiceSent - 3;
  const inP = springIn(g, 0, 30, 200, 0.7);
  const press = f >= recAt && f < sendAt ? 1 : lerp(f, [recAt - 4, recAt], [0, 1]) * (f < recAt ? 1 : 0);
  const push = lerp(f, [CUT.cta, CUT.end], [0, 1]);
  const out = lerp(f, [CUT.end - 4, CUT.end + 6], [0, 1]);
  const ph = CTA_W * 2.1;
  return (
    <AbsoluteFill style={{opacity: 1 - out, scale: `${(1.06 - 0.06 * inP) * (1 + 0.035 * push)}`, transformOrigin: '30% 80%'}}>
      <div style={{position: 'absolute', left: 30, top: 1600 - ph, rotate: '-5deg', transformOrigin: '20% 95%'}}>
        <CtaPhone f={f} msgs={CTA_MSGS} w={CTA_W} recAt={recAt} sendAt={sendAt} spikes={[SND.dripA, SND.dripB]} />
      </div>
      <Thumb f={f} press={press} />
    </AbsoluteFill>
  );
};

// ======================================================================================================

export const Day06v3: React.FC = () => {
  const f = useCurrentFrame();
  const cam = camAt(KEYS, f);
  const inChat = f >= CUT.phone && f < CUT.install;
  const inCta = f >= CUT.cta + 1;
  const behind = inChat ? lerp(f, [CUT.phone, CUT.phone + 14], [0, 22]) : inCta ? 26 : 0;
  const dim = inChat ? lerp(f, [CUT.phone, CUT.phone + 14], [0, 0.45]) : inCta ? 0.3 : 0;
  return (
    <AbsoluteFill style={{background: '#050C18'}}>
      {f < CUT.end + 10 ? (
        <AbsoluteFill>
          <World f={f} cam={cam} extraBlur={behind} />
          <AbsoluteFill style={{background: '#040A16', opacity: dim}} />
        </AbsoluteFill>
      ) : null}

      <Sequence name="S1 hook type" durationInFrames={A.tik1 + 10}>
        <Line lines={['الحنفية تعدّ', 'معك الليل؟']} hot="الليل؟" at={0} hotAt={A.tik1 - 43} out={A.tik1 - 2} size={108} />
      </Sequence>
      <Sequence name="S4 the visit's three slots" from={A.thalath - 4} durationInFrames={CUT.phone + 12 - (A.thalath - 4)}>
        <Sequence from={-(A.thalath - 4)} layout="none">
          <VisitSlots />
        </Sequence>
      </Sequence>

      <Sequence name="S5 chat phone (photo, موافق)" from={CUT.phone} durationInFrames={CUT.install - CUT.phone}>
        <ChatBeat />
        <Sequence from={-CUT.phone} layout="none">
          <Line lines={['القطعة… بكلمة منك']} at={A.walaw} out={CUT.install - 9} size={84} />
        </Sequence>
      </Sequence>

      <Sequence name="S7 the phone in the hand (record, send)" from={CUT.cta + 1} durationInFrames={CUT.end + 10 - CUT.cta - 1}>
        <CtaBeat />
        <Sequence from={-(CUT.cta + 1)} layout="none">
          <Line lines={['صوت التنقيط يكفي']} at={CUT.cta + 3} out={CUT.end - 6} size={96} />
        </Sequence>
      </Sequence>

      <Sequence name="end card" from={CUT.end}>
        <AbsoluteFill style={{opacity: interpolate(f, [CUT.end, CUT.end + 6], [0, 1], clamp)}}>
          <EndCard06 />
        </AbsoluteFill>
      </Sequence>

      <CornerMark from={CUT.fix} to={CUT.cta} />
      {f < CUT.cta + 1 ? <Label text="المشاهد توضيحية" top={1440} /> : f < CUT.end ? <Label text="محادثة توضيحية" top={392} /> : null}
      <Grain opacity={0.06} />

      {/* the v3 day-06 mix (VO, ducked bed, night room tone, real-object effects), -14 LUFS, hook lifted */}
      <Audio name="day-06 v3 mix (timeline.json cues)" src={staticFile('v2/day-06v3/mix-v3.wav')} />
    </AbsoluteFill>
  );
};
