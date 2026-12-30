import React from 'react';
import {AbsoluteFill, Freeze, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {Audio} from '@remotion/media';
import {C, FONT} from '../../lib/brand';
import tlJson from '../../../public/v2/day-03/timeline.json';
import {makeTimeline, Timeline} from '../lib/timeline';
import {lerp, pop, springIn, dbToGain, HOUSE, SNAP} from '../lib/motion';
import {Grain} from '../lib/fx';
import {DustFallReal} from './DustReal';
import {EndCard03, THUMB} from './EndCard03';

/*
 * Day 03 v3 «الدفا يمرّ من الفلتر» - Sat 2 Jan 2027 (winter-visit day). 22.9 s, 687 frames.
 * Every frame up to the end card is real footage (home47-orig hq + ac-short), cut to the sound team's
 * cues in timeline.json; the mix is unchanged (public/v2/day-03/mix.wav). The only drawn element on real
 * footage is a soft dust fall on the tap (labelled). The film ends on its own beat: the customer's own AC
 * photographed in the room, the photo flies into the WhatsApp pill on the end card, the pill opens on the
 * reply sound. No phone mock-up, no viewfinder, no chat.
 */
const T = makeTimeline(tlJson as unknown as Timeline);
export const DAY03V3_FRAMES = T.frames; // 687

const A = {
  filtarah: T.word(1, 'فلتره؟'), // 101
  tarah: T.word(2, 'تراه'), // 130
  bizyara: T.word(3, 'بزيارة'), // 224
  naghsil: T.word(3, 'نغسل'), // 263
  makayifat: T.word(3, 'مكيفات'), // 301
  thalath: T.word(4, 'ثلاث'), // 365
  wafahs: T.word(4, 'وفحص'), // 416
  arsilha: T.word(5, 'وأرسلها'), // 544
};

/** Sound cues as placed in mix.wav (timeline.json sfx_cues, transient times), in frames. */
const SFX = {
  beep: 2,
  panelOpen: 100,
  filterSlide: 114,
  dustTap: 158,
  spray: 261,
  panelClose: 342,
  tick1: 366,
  tick2: 430,
  tick3: 453,
  shutter: 488,
  sent: 547,
  received: 591,
  sting: 606,
};

const CUT = {
  open: 0, // H11 closed unit, technician from behind (beep + warm air)
  panel: SFX.panelOpen, // 100 H05 wide: the lifted panel, filter bays (panel-open sound on the cut)
  tap: SFX.dustTap, // 158 H05 close: cut-in on the bays, dust falls on the tap
  bag: A.bizyara - 2, // 222 H08 wash bag over the unit
  spray: SFX.spray, // 261 A02 spray mist inside the bag
  coil: A.makayifat, // 301 H10 the washed coil; panel-close snap at 342 as he reaches over the top
  hands: SFX.tick1 - 2, // 364 H06 hands and screwdriver (small repairs)
  heater: A.wafahs - 3, // 413 A04 water heater, from behind
  room: 472, // H03 the majlis AC: the customer's photo (shutter 488)
  card: A.arsilha - 4, // 540 photo flies to the WhatsApp pill; navy comes up
};

// ======================================================================================
// Real clips: one grade chain (measured balance, then the house grade). No sharpening.
// ======================================================================================
const HOUSE_GRADE = 'contrast(1.05) saturate(1.04) sepia(0.06)';
const D = 'v2/day-03v3/';

type Clip = {id: string; file: string; wb: [number, number]; exp: number; log: string};
/* wb measured 2026-12-30 (mid-tones toward R/G 1.09, B/G 0.92, capped +-8 %), then 60 % of the
 * correction kept for the warm home47 night clips so the cove-light warmth (the «دفا») stays. */
const CLIPS = {
  open: {id: 'open', log: 'H11', file: D + 'H11-open.mp4', wb: [0.992, 1.048], exp: 1.0},
  wide: {id: 'wide', log: 'H05', file: D + 'H05-wide.mp4', wb: [0.974, 1.048], exp: 1.02},
  close: {id: 'close', log: 'H05', file: D + 'H05-close.mp4', wb: [0.974, 1.048], exp: 1.02},
  bag: {id: 'bag', log: 'H08', file: D + 'H08-bag.mp4', wb: [1.012, 1.03], exp: 1.02},
  mist: {id: 'mist', log: 'A02', file: D + 'A02-mist.mp4', wb: [1.059, 0.957], exp: 1.0},
  coil: {id: 'coil', log: 'H10', file: D + 'H10-coil.mp4', wb: [0.981, 1.048], exp: 1.0},
  hands: {id: 'hands', log: 'H06', file: D + 'H06-hands.mp4', wb: [0.978, 1.048], exp: 1.0},
  heater: {id: 'heater', log: 'A04', file: D + 'A04-heater.mp4', wb: [1.06, 0.94], exp: 0.92},
  room: {id: 'room', log: 'H03', file: D + 'H03-room.mp4', wb: [0.969, 1.048], exp: 1.0},
} satisfies Record<string, Clip>;

const Wb: React.FC<{c: Clip}> = ({c}) => (
  <svg width={0} height={0} style={{position: 'absolute'}} aria-hidden>
    <filter id={`wb3-${c.id}`} colorInterpolationFilters="sRGB">
      <feColorMatrix type="matrix" values={`${c.wb[0]} 0 0 0 0  0 1 0 0 0  0 0 ${c.wb[1]} 0 0  0 0 0 1 0`} />
    </filter>
  </svg>
);
const gradeOf = (c: Clip, extra = '') => `url(#wb3-${c.id}) brightness(${c.exp}) ${HOUSE_GRADE} ${extra}`.trim();

/** A real clip, full frame, inside a Sequence (local frame 0 = clip start). */
const Real: React.FC<{
  c: Clip;
  dur: number;
  trim?: number;
  rate?: number;
  push?: [number, number];
  origin?: string;
  drift?: [number, number];
  blur?: number;
  dim?: number;
  shake?: (f: number) => [number, number];
}> = ({c, dur, trim = 0, rate = 1, push = [1, 1], origin = '50% 50%', drift = [0, 0], blur = 0, dim = 0, shake}) => {
  const f = useCurrentFrame();
  const s = lerp(f, [0, dur], push, HOUSE);
  const dx = lerp(f, [0, dur], [0, drift[0]]);
  const dy = lerp(f, [0, dur], [0, drift[1]]);
  const [sx, sy] = shake ? shake(f) : [0, 0];
  const extra = [blur > 0 ? `blur(${blur}px)` : '', dim > 0 ? `brightness(${1 - dim})` : ''].join(' ');
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#111'}}>
      <Wb c={c} />
      <AbsoluteFill style={{transform: `translate(${dx + sx}px, ${dy + sy}px) scale(${s * (blur > 0 ? 1.08 : 1)})`, transformOrigin: origin}}>
        <OffthreadVideo src={staticFile(c.file)} muted trimBefore={trim} playbackRate={rate} style={{width: 1080, height: 1920, filter: gradeOf(c, extra)}} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Shot: React.FC<{from: number; to: number; name: string; children: React.ReactNode}> = ({from, to, name, children}) => (
  <Sequence name={name} from={from} durationInFrames={to - from}>
    {children}
  </Sequence>
);

// ======================================================================================
// Type: one static line at a time, a few words that add to the voice (never read it back)
// ======================================================================================
const LIGHT_SHADOW = '0 2px 18px rgba(255,248,236,0.85), 0 0 3px rgba(255,248,236,0.6)';

const Line: React.FC<{
  children: React.ReactNode;
  at: number;
  out?: number;
  size?: number;
  top?: number;
  color?: string;
  weight?: number;
  right?: number;
}> = ({children, at, out, size = 104, top = 250, color = C.navy, weight = 700, right = 150}) => {
  const f = useCurrentFrame();
  const p = at <= 0 ? 1 : springIn(f, at, 30, 200, 0.6);
  const o = out === undefined ? 0 : lerp(f, [out, out + 6], [0, 1]);
  if (p <= 0 || o >= 1) return null;
  return (
    <div
      dir="rtl"
      lang="ar"
      style={{
        position: 'absolute',
        left: 60,
        right,
        top,
        fontFamily: FONT,
        fontWeight: weight,
        fontSize: size,
        lineHeight: 1.28,
        color,
        textAlign: 'right',
        textShadow: LIGHT_SHADOW,
        opacity: p * (1 - o),
        translate: `0px ${(1 - p) * 28 - o * 24}px`,
        filter: `blur(${(1 - p) * 5 + o * 4}px)`,
      }}
    >
      {children}
    </div>
  );
};

/** The one keyword sweep of the film: «الفلتر» turns orange as the voice says «فلتره». */
const Sweep: React.FC<{text: string; at: number}> = ({text, at}) => {
  const f = useCurrentFrame();
  const s = lerp(f, [at, at + 7], [0, 1]);
  return (
    <span style={{position: 'relative', display: 'inline-block'}}>
      {text}
      <span aria-hidden style={{position: 'absolute', inset: 0, color: C.orange, clipPath: `inset(0 0 0 ${(1 - s) * 100}%)`, whiteSpace: 'nowrap'}}>
        {text}
      </span>
    </span>
  );
};

/** Soft warm scrim behind the top type, only where a light wall needs help. */
const TopScrim: React.FC<{from: number; to: number; strength?: number}> = ({from, to, strength = 0.5}) => {
  const f = useCurrentFrame();
  const o = lerp(f, [from, from + 6, to - 6, to], [0, 1, 1, 0]);
  return <AbsoluteFill style={{pointerEvents: 'none', opacity: o * strength, background: 'linear-gradient(180deg, rgba(250,244,234,0.95) 0px, rgba(250,244,234,0.7) 330px, rgba(250,244,234,0) 640px)'}} />;
};

/** «المشاهد توضيحية» only while something drawn or staged is on screen. */
const Label: React.FC<{from: number; to: number; top?: number}> = ({from, to, top = 560}) => {
  const f = useCurrentFrame();
  if (f < from || f >= to) return null;
  const o = lerp(f, [from, from + 4], [0, 1]);
  return (
    <div dir="rtl" lang="ar" style={{position: 'absolute', left: 60, top, opacity: o, padding: '4px 16px 6px', borderRadius: 10, background: 'rgba(15,34,56,0.45)', fontFamily: FONT, fontWeight: 500, fontSize: 30, color: 'rgba(255,255,255,0.94)'}}>
      المشاهد توضيحية
    </div>
  );
};

const Mark: React.FC<{from: number; to: number}> = ({from, to}) => {
  const f = useCurrentFrame();
  const o = lerp(f, [from, from + 8, to - 6, to], [0, 0.85, 0.85, 0]);
  return <Img src={staticFile('v2/day-01/v4/monogram-white.png')} style={{position: 'absolute', left: 60, top: 1400, height: 72, opacity: o, filter: 'drop-shadow(0 2px 8px rgba(0,0,0,0.5))'}} />;
};

// ======================================================================================
// L5: the customer's photo (shutter), and its flight into the end card's pill (sent)
// ======================================================================================

const PhotoBeat: React.FC = () => {
  // local frame 0 = CUT.room (472)
  const g = useCurrentFrame();
  const f = g + CUT.room;
  const shot = SFX.shutter - CUT.room; // 16
  const settle = lerp(f, [SFX.shutter, SFX.shutter + 14], [0, 1], HOUSE);
  const fly = lerp(f, [CUT.card, CUT.card + 13], [0, 1], SNAP);
  const flash = lerp(f, [SFX.shutter - 1, SFX.shutter, SFX.shutter + 6], [0, 0.9, 0]);
  // photo box: full frame -> 0.72 card -> thumbnail in the pill
  const k0 = lerp(settle, [0, 1], [1, 0.72]);
  const k = lerp(fly, [0, 1], [k0, THUMB.w / 1080]);
  const cx = lerp(fly, [0, 1], [540, THUMB.cx]);
  const cy = lerp(fly, [0, 1], [960 - settle * 30, THUMB.cy]);
  const rot = lerp(settle, [0, 1], [0, -2.5]) * (1 - fly);
  const radius = lerp(fly, [0, 1], [40 * settle, 12]);
  const photoOn = f >= SFX.shutter;
  return (
    <AbsoluteFill>
      {/* the room: live until the shutter, then it carries on behind the photo, soft and dim */}
      <AbsoluteFill style={{opacity: 1 - fly}}>
        <Real c={CLIPS.room} dur={90} push={[1.0, 1.05]} origin="30% 25%" blur={photoOn ? 18 * settle : 0} dim={photoOn ? 0.45 * settle : 0} />
      </AbsoluteFill>
      {photoOn ? (
        <div
          style={{
            position: 'absolute',
            left: cx - 540 * k,
            top: cy - 960 * k,
            width: 1080 * k,
            height: 1920 * k,
            rotate: `${rot}deg`,
            borderRadius: radius,
            overflow: 'hidden',
            boxShadow: `0 ${30 * k}px ${80 * k}px rgba(0,0,0,0.45)`,
          }}
        >
          <div style={{width: 1080, height: 1920, scale: `${k}`, transformOrigin: '0 0'}}>
            <Freeze frame={shot}>
              <Real c={CLIPS.room} dur={90} push={[1.0, 1.05]} origin="30% 25%" />
            </Freeze>
          </div>
        </div>
      ) : null}
      <AbsoluteFill style={{background: '#FFFFFF', opacity: flash}} />
    </AbsoluteFill>
  );
};

/** The landed photo, inside the pill: the same frozen frame of H03 at the shutter. */
const PhotoThumb: React.FC = () => (
  <div style={{width: 1080, height: 1920, scale: `${THUMB.w / 1080}`, transformOrigin: '0 0'}}>
    <Sequence from={CUT.room} layout="none">
      <Freeze frame={SFX.shutter - CUT.room}>
        <Real c={CLIPS.room} dur={90} push={[1.0, 1.05]} origin="30% 25%" />
      </Freeze>
    </Sequence>
  </div>
);

// ======================================================================================

export const Day03v3: React.FC = () => {
  const tapShake = (g: number) => {
    // the tap: a small knock of the camera, decaying (local frame of the close shot; tap at 0)
    const e = Math.exp(-g / 5) * Math.sin((g / 3.2) * Math.PI);
    return [e * 3, e * 7] as [number, number];
  };
  return (
    <AbsoluteFill style={{background: '#111'}}>
      {/* L1: the unit, closed; it beeps into heat mode (beep f2, warm air under the line) */}
      <Shot name="real: H11 closed unit, from behind (home47 20.78 s, 0.55x)" from={CUT.open} to={CUT.panel}>
        <Real c={CLIPS.open} dur={CUT.panel} rate={0.93} push={[1.3, 1.4]} origin="38% 46%" drift={[0, 10]} />
        <TopScrim from={0} to={CUT.panel} strength={0.45} />
      </Shot>
      {/* «فلتره»: cut on the panel-open sound to the lifted panel and the filter bays */}
      <Shot name="real: H05 lifted panel, filter bays (home47 7.22 s, 0.55x)" from={CUT.panel} to={CUT.tap}>
        <Real c={CLIPS.wide} dur={CUT.tap - CUT.panel} push={[1.0, 1.07]} origin="45% 55%" />
      </Shot>
      {/* «غبرة»: cut-in on the tap, a soft dust fall from the bays */}
      <Shot name="real: H05 close on the bays + drawn dust fall (labelled)" from={CUT.tap} to={CUT.bag}>
        <Real c={CLIPS.close} dur={CUT.bag - CUT.tap} trim={58} rate={0.92} push={[1.0, 1.05]} origin="50% 50%" shake={tapShake} />
        <DustFallReal />
        <TopScrim from={0} to={CUT.bag - CUT.tap} strength={0.35} />
      </Shot>
      {/* «بزيارة»: the wash bag goes over the unit */}
      <Shot name="real: H08 wash bag (home47 14.35 s)" from={CUT.bag} to={CUT.spray}>
        <Real c={CLIPS.bag} dur={CUT.spray - CUT.bag} trim={4} push={[1.0, 1.04]} origin="40% 30%" />
        <TopScrim from={0} to={CUT.spray - CUT.bag} strength={0.4} />
      </Shot>
      {/* «نغسل»: the spray, on the hiss */}
      <Shot name="real: A02 spray mist in the bag (ac-short 5.55 s)" from={CUT.spray} to={CUT.coil}>
        <Real c={CLIPS.mist} dur={CUT.coil - CUT.spray} trim={3} push={[1.02, 1.07]} origin="55% 40%" />
        <TopScrim from={0} to={CUT.coil - CUT.spray} strength={0.35} />
      </Shot>
      {/* «مكيفات جدارية»: the washed coil; the panel-close snap lands as he reaches over the top */}
      <Shot name="real: H10 washed coil, from behind (home47 18.62 s, 0.81x)" from={CUT.coil} to={CUT.hands}>
        <Real c={CLIPS.coil} dur={CUT.hands - CUT.coil} push={[1.0, 1.05]} origin="30% 30%" />
      </Shot>
      {/* «ثلاث تصليحات صغيرة»: hands and a screwdriver, on tick 1 */}
      <Shot name="real: H06 hands + screwdriver (home47 10.25 s, 0.77x)" from={CUT.hands} to={CUT.heater}>
        <Real c={CLIPS.hands} dur={CUT.heater - CUT.hands} rate={0.96} push={[1.03, 1.08]} origin="35% 45%" />
        <TopScrim from={0} to={CUT.heater - CUT.hands} strength={0.45} />
      </Shot>
      {/* «وفحص للسباكة والسخان»: the water heater, from behind */}
      <Shot name="real: A04 water heater, from behind (ac-short 14.85 s)" from={CUT.heater} to={CUT.room}>
        <Real c={CLIPS.heater} dur={CUT.room - CUT.heater} push={[1.02, 1.07]} origin="40% 35%" />
      </Shot>
      <Sequence name="end card (own CTA; pill opens on the reply sound)" from={CUT.card}>
        <Sequence from={-CUT.card} layout="none">
          <EndCard03 start={CUT.card} received={SFX.received} sting={SFX.sting} thumb={<PhotoThumb />} />
        </Sequence>
      </Sequence>
      {/* L5: the customer's own AC in the room; shutter; the photo flies into the pill */}
      <Shot name="real: H03 the majlis AC (customer's photo) + flight to the pill" from={CUT.room} to={CUT.card + 14}>
        <PhotoBeat />
      </Shot>

      {/* type */}
      <Sequence name="type L1" durationInFrames={CUT.panel + 6}>
        <Line at={0} out={CUT.panel} size={108}>
          الدفا يمرّ من <Sweep text="الفلتر" at={A.filtarah - 2} />
        </Line>
      </Sequence>
      <Sequence name="type L2" from={A.tarah} durationInFrames={CUT.bag - A.tarah + 2}>
        <Sequence from={-A.tarah} layout="none">
          <Line at={A.tarah + 2} out={CUT.bag - 6} size={96}>
            والمكيف يشتغل عليه
            <br />
            <span style={{color: C.orange}}>كل ليلة</span>
          </Line>
        </Sequence>
      </Sequence>
      <Sequence name="type L3" from={CUT.bag} durationInFrames={CUT.coil - CUT.bag + 2}>
        <Sequence from={-CUT.bag} layout="none">
          <Line at={CUT.bag + 3} out={CUT.coil - 6} size={92}>
            بالموية… داخل كيس
          </Line>
        </Sequence>
      </Sequence>
      <Sequence name="type L4a: which repairs" from={SFX.tick1 - 2} durationInFrames={CUT.heater - SFX.tick1 + 4}>
        <Sequence from={-(SFX.tick1 - 2)} layout="none">
          <Line at={SFX.tick1} out={CUT.heater - 4} size={50} weight={600} color={C.ink} top={1010} right={330}>
            من القائمة:
          </Line>
          <Line at={SFX.tick1 + 3} out={CUT.heater - 4} size={70} top={1082} right={330}>
            خلاط · سيفون · شطاف
            <br />
            مقبض باب
          </Line>
        </Sequence>
      </Sequence>
      <Sequence name="type L4b: how the check is done" from={SFX.tick2 - 2} durationInFrames={CUT.room - SFX.tick2 + 2}>
        <Sequence from={-(SFX.tick2 - 2)} layout="none">
          <Line at={SFX.tick2} out={CUT.room - 5} size={84}>
            بالنظر،
          </Line>
          <Line at={SFX.tick3} out={CUT.room - 5} size={84} top={358}>
            <span style={{color: C.orange}}>من جهة الموية</span>
          </Line>
        </Sequence>
      </Sequence>

      <Label from={CUT.tap} to={CUT.bag} />
      <Label from={SFX.shutter} to={CUT.card + 6} top={240} />
      <Mark from={10} to={SFX.shutter} />
      <Grain opacity={0.035} />
      <Audio name="mix (VO Ziyad + ducked bed + real-object SFX, unchanged from v2)" src={staticFile('v2/day-03/mix.wav')} volume={dbToGain(MASTER_DB)} />
    </AbsoluteFill>
  );
};

const MASTER_DB = 0;
