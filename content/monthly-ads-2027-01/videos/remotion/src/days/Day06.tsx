import React from 'react';
import {AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../lib/brand';
import {lerp, rise} from '../lib/anim';
import {Bg, Check, EndCard, IllustrativeNote, Pill, Safe, Scene, Words, XF} from '../lib/ui';
import {DROP_FALL, Tap, dropTimes} from '../art/Tap';
import {Moon} from '../art/Props';
import {Bubble, Phone, Thumb} from '../art/Phone';
import {SoundBed} from '../lib/sound';

// Day 06 - 2027-01-05 - the dripping mixer at night, sound-led open (burned-in «تِك» for sound-off). 20 s.
export const DAY06_FRAMES = 600;

// Hook drops: the Tap runs at t = frame + HOOK_OFFSET, so a drop is already falling at frame 0.
const HOOK_PERIOD = 22;
const HOOK_OFFSET = DROP_FALL;
const HOOK_LEN = 150;
/** Landing frames in the hook, in composition time. scripts/make_audio.py puts a plink on each. */
export const hookLandings = dropTimes(HOOK_PERIOD, 0, HOOK_LEN + HOOK_OFFSET)
  .map((s) => s - HOOK_OFFSET + DROP_FALL)
  .filter((f) => f >= 0 && f < HOOK_LEN - 8);

const Tik: React.FC<{at: number; i: number}> = ({at, i}) => {
  const frame = useCurrentFrame();
  const d = frame - at;
  if (d < 0 || d > 24) return null;
  const p = rise(frame, at, 6);
  const x = [520, 300, 610, 380, 560, 260, 470][i % 7];
  return (
    <div
      dir="rtl"
      style={{
        position: 'absolute',
        left: x,
        top: 1270 - d * 3,
        fontFamily: FONT,
        fontWeight: 700,
        fontSize: 60,
        color: C.orangeSoft,
        opacity: p * lerp(frame, [at + 12, at + 24], [1, 0]),
        scale: `${0.8 + 0.2 * p}`,
      }}
    >
      تِك
    </div>
  );
};

const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Scene fadeIn={false}>
      <Bg tone="night" />
      <Safe>
        <div style={{display: 'flex', justifyContent: 'flex-end', height: 0}}>
          <div style={{marginTop: -10}}>
            <Moon size={100} />
          </div>
        </div>
        <Words text="تِك… تِك… *تِك…*" start={-40} size={120} style={{paddingTop: 110}} />
        <div style={{height: 8}} />
        <Words text="الحنفية *تعدّ معك الليل؟*" start={-10} stagger={4} size={92} />
        <div style={{height: 40}} />
        <div style={{display: 'flex', justifyContent: 'center'}}>
          <Tap t={frame + HOOK_OFFSET} period={HOOK_PERIOD} first={0} width={700} />
        </div>
      </Safe>
      {hookLandings.map((f, i) => (
        <Tik key={f} at={f} i={i} />
      ))}
      <IllustrativeNote />
    </Scene>
  );
};

/** Drops in the Fix scene stop once the spanner starts; landings (scene-local) for the audio. */
export const FIX_UNTIL = 40;
export const fixLandings = dropTimes(HOOK_PERIOD, 0, FIX_UNTIL).map((s) => s + DROP_FALL);

const Fix: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Scene>
      <Bg tone="navy" />
      <Safe>
        <Pill text="من قائمة زيارة الشتاء" start={0} />
        <div style={{height: 22}} />
        <Words text="تصليح الخلاط *اللي ينقّط*" start={4} size={92} />
        <div style={{height: 8}} />
        <Words text="واحد من ٣ إصلاحات صغيرة بالزيارة" start={24} size={52} weight={500} color={C.white} />
        <div style={{height: 30}} />
        <div style={{position: 'relative', display: 'flex', justifyContent: 'center'}}>
          <Tap t={frame} period={HOOK_PERIOD} first={0} until={FIX_UNTIL} width={660} fixed={rise(frame, 44, 50)} />
          <div style={{position: 'absolute', top: 40, right: 40}}>
            <Check start={100} size={110} />
          </div>
        </div>
      </Safe>
      <IllustrativeNote />
    </Scene>
  );
};

const NewPart: React.FC = () => (
  <Scene>
    <Bg tone="navy" />
    <Safe>
      <Words text="يبي له *خلاط جديد؟*" start={0} size={92} />
      <div style={{height: 24}} />
      <div style={{display: 'flex', justifyContent: 'center'}}>
        <Phone width={620} height={760} label="محادثة توضيحية" bottom>
          <Bubble side="them" start={12}>
            <Thumb kind="tap" w={430} />
            <div style={{marginTop: 8}}>الخلاط يبي تبديل. هذي صورته، والقطعة بفاتورة المحل. توافق؟</div>
          </Bubble>
          <Bubble side="me" start={50}>موافق، ركّبوه</Bubble>
        </Phone>
      </div>
      <div style={{height: 28}} />
      <Words text="القطعة ما تنركّب إلا *بموافقتك المكتوبة*" start={64} size={58} weight={600} accent={C.orangeSoft} />
    </Safe>
  </Scene>
);

export const Day06: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <SoundBed day="day-06" />
      <Sequence name="Hook" durationInFrames={HOOK_LEN + XF}>
        <Hook />
      </Sequence>
      <Sequence name="Fix" from={HOOK_LEN} durationInFrames={5 * fps + XF}>
        <Fix />
      </Sequence>
      <Sequence name="New part" from={HOOK_LEN + 5 * fps} durationInFrames={5 * fps + XF}>
        <NewPart />
      </Sequence>
      <Sequence name="End card" from={HOOK_LEN + 10 * fps}>
        <EndCard kicker="سجّل صوت التنقيط وصوّر الخلاط" sub="مع اسم حيّك" />
      </Sequence>
    </AbsoluteFill>
  );
};
