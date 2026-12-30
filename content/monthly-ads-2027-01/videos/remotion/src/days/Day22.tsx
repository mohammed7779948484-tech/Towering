import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {C} from '../lib/brand';
import {lerp, rise} from '../lib/anim';
import {Bg, EndCard, IllustrativeNote, Pill, Safe, Words} from '../lib/ui';
import {OptionalBed, Timeline} from '../lib/xfade';
import {CheckRow} from '../lib/b2ui';
import {ACUnit} from '../art/AC';
import {PushedDoor} from '../art/DoorParts';
import {MajlisFloor} from '../art/Majlis';
import {Crescent, KitchenSink, Lantern} from '../art/B2';

// Day 22 - 2027-01-21 - Phase B2 opener: «رمضان قرّب… والعزايم بتبدا. البيت جاهز؟»
// Quick montage of four single services (majlis AC MNT-02, kitchen mixer MNT-03, door MNT-05, marble MNT-06).
// No offer, no price, no date for Ramadan. 21 s.
export const DAY22_FRAMES = 630;

const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="night" />
      <Safe>
        <div style={{display: 'flex', justifyContent: 'flex-end', height: 0}}>
          <div style={{marginTop: -10, translate: `0px ${lerp(frame, [0, 120], [0, -10])}px`}}>
            <Crescent size={120} />
          </div>
        </div>
        <Words text="رمضان *قرّب…*" start={-40} size={116} style={{paddingTop: 120}} />
        <Words text="والعزايم بتبدا." start={-30} size={86} weight={600} color={C.orangeSoft} />
        <div style={{height: 10}} />
        <Words text="البيت *جاهز؟*" start={-20} stagger={4} size={124} />
        <div style={{flex: 1}} />
        <div style={{display: 'flex', justifyContent: 'center'}}>
          <Lantern width={400} glow={0.6 + 0.4 * Math.sin(frame / 8) ** 2} swing={Math.sin(frame / 18) * 4} />
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

/** One montage beat: number pill, label, short line, big drawing. */
const Beat: React.FC<{n: string; label: string; line: string; children: React.ReactNode}> = ({n, label, line, children}) => (
  <AbsoluteFill>
    <Bg tone="navy" />
    <Safe>
      <Pill text={n} start={-4} size={40} />
      <div style={{height: 16}} />
      <Words text={label} start={-2} stagger={3} size={100} />
      <Words text={line} start={6} size={56} weight={600} color={C.orangeSoft} />
      <div style={{flex: 1}} />
      <div style={{display: 'flex', justifyContent: 'center', alignItems: 'flex-end'}}>{children}</div>
      <div style={{flex: 1}} />
    </Safe>
    <IllustrativeNote />
  </AbsoluteFill>
);

const BeatAC: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Beat n="١ من ٤" label="مكيف *المجلس*" line="تنظيف الفلتر والوحدة الداخلية">
      <div style={{paddingTop: 120}}>
        <ACUnit t={frame} lift={lerp(frame, [10, 50], [0, 0.45])} dust={0.85} width={800} />
      </div>
    </Beat>
  );
};

const BeatMixer: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Beat n="٢ من ٤" label="خلاط *المطبخ*" line="ينقّط؟ نشيّك عليه">
      <KitchenSink t={frame} drip={1} width={760} />
    </Beat>
  );
};

const BeatDoor: React.FC = () => {
  const frame = useCurrentFrame();
  const shake = frame > 30 && frame < 42 ? Math.sin(frame * 2.2) * 8 : 0;
  return (
    <Beat n="٣ من ٤" label="باب *يعاند؟*" line="مفصلة أو مقبض… نضبطه">
      <PushedDoor close={lerp(frame, [0, 30], [0.5, 0.92])} hit={frame > 30 && frame < 50 ? 1 : 0} shake={shake} width={380} />
    </Beat>
  );
};

const BeatMarble: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Beat n="٤ من ٤" label="رخام *المجلس*" line="جلي وتلميع… نشوفه أول">
      <MajlisFloor sweep={lerp(frame, [6, 66], [0, 1])} t={frame} width={760} />
    </Beat>
  );
};

const List: React.FC = () => (
  <AbsoluteFill>
    <Bg tone="navy" />
    <Safe>
      <Words text="جهّز بيتك *قبل رمضان*" start={-4} size={96} />
      <div style={{height: 28}} />
      <div style={{display: 'flex', flexDirection: 'column', gap: 16}}>
        <CheckRow start={8}>مكيفات المجلس</CheckRow>
        <CheckRow start={16}>خلاط المطبخ</CheckRow>
        <CheckRow start={24}>الأبواب والمفصلات</CheckRow>
        <CheckRow start={32}>رخام المجلس</CheckRow>
      </div>
      <div style={{height: 36}} />
      <Words text="نتفق على الشغل *وسعره قبل نبدأ*" start={50} size={60} weight={700} />
      <div style={{height: 8}} />
      <Words text="والقطع… *بموافقتك المكتوبة*" start={70} size={60} weight={600} accent={C.orangeSoft} />
    </Safe>
    <IllustrativeNote />
  </AbsoluteFill>
);

export const Day22: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <OptionalBed day="day-22" />
      <Timeline
        fps={fps}
        total={DAY22_FRAMES}
        scenes={[
          {name: 'Hook', at: 0, el: <Hook />},
          {name: 'AC', at: 3.8, el: <BeatAC />},
          {name: 'Mixer', at: 5.8, el: <BeatMixer />},
          {name: 'Door', at: 7.8, el: <BeatDoor />},
          {name: 'Marble', at: 9.8, el: <BeatMarble />},
          {name: 'List', at: 12, el: <List />, enter: 'fade'},
          {name: 'End card', at: 16.5, el: <EndCard kicker="أرسل قائمتك، ونرتّب موعد قبل رمضان" sub="مع اسم حيّك" />, enter: 'rise'},
        ]}
      />
    </AbsoluteFill>
  );
};
