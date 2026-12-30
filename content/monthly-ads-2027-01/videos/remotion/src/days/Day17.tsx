import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../lib/brand';
import {lerp, rise} from '../lib/anim';
import {Bg, EndCard, IllustrativeNote, Pill, Safe, Words} from '../lib/ui';
import {OptionalBed, Timeline} from '../lib/xfade';
import {MajlisFloor, StainTile, TileLens} from '../art/Majlis';

// Day 17 - 2027-01-16 - dull majlis marble (MNT-06 polishing). We look first; some stains may not all come out.
// Drawn only: no before/after shown as Towering work. No offer, no price. 21 s.
export const DAY17_FRAMES = 630;

const ArtTag: React.FC<{text?: string}> = ({text = 'مثال توضيحي'}) => (
  <div
    dir="rtl"
    style={{
      position: 'absolute',
      top: 18,
      right: 18,
      fontFamily: FONT,
      fontSize: 28,
      fontWeight: 600,
      color: C.white,
      background: 'rgba(12,36,64,0.75)',
      borderRadius: 999,
      padding: '6px 20px 8px',
    }}
  >
    {text}
  </div>
);

const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Words text="رخام المجلس…" start={-40} size={110} />
        <Words text="*طفى لمعانه؟*" start={-20} stagger={4} size={120} />
        <div style={{flex: 1}} />
        <div style={{position: 'relative', display: 'flex', justifyContent: 'center', marginBottom: 60, translate: `0px ${lerp(frame, [0, 120], [12, -8])}px`}}>
          <MajlisFloor shine={0} width={860} />
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const Look: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Words text="قبل أي شي:" start={-4} size={64} weight={600} color={C.orangeSoft} />
        <Words text="مو كل أرضية *تناسب الجلي*" start={2} size={96} />
        <div style={{height: 16}} />
        <Words text="نشوفها أول… ونقول لك" start={40} size={64} weight={600} />
        <div style={{flex: 1}} />
        <div style={{display: 'flex', justifyContent: 'center'}}>
          <TileLens size={560} p={rise(frame, 16, 14)} ok={frame > 92 ? 1 : 0} />
        </div>
        <div style={{flex: 1}} />
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const Polish: React.FC = () => {
  const frame = useCurrentFrame();
  const sweep = lerp(frame, [14, 112], [0, 1]);
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Pill text="تنظيف الأرضيات" start={-4} />
        <div style={{height: 18}} />
        <Words text="جلي وتلميع *للرخام والبورسلان*" start={0} size={90} />
        <div style={{flex: 1}} />
        <div style={{position: 'relative', display: 'flex', justifyContent: 'center', marginBottom: 60}}>
          <MajlisFloor sweep={frame < 118 ? sweep : -1} shine={frame < 118 ? 0 : 1} t={frame} sparkle={rise(frame, 112, 10)} width={860} />
          <ArtTag />
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const Stain: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Words text="وبعض البقع…" start={-4} size={90} />
        <Words text="*ممكن ما تطلع كلها*" start={4} size={96} />
        <div style={{height: 36}} />
        <div style={{display: 'flex', justifyContent: 'center'}}>
          <div style={{position: 'relative'}}>
            <StainTile clean={lerp(frame, [20, 70], [0, 1])} size={440} />
            <ArtTag />
          </div>
        </div>
        <div style={{height: 40}} />
        <Words text="نقول لك قبل نبدأ… *ونتفق على الشغل وسعره*" start={44} size={60} weight={600} accent={C.orangeSoft} />
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

export const Day17: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <OptionalBed day="day-17" />
      <Timeline
        fps={fps}
        total={DAY17_FRAMES}
        scenes={[
          {name: 'Hook', at: 0, el: <Hook />},
          {name: 'Look first', at: 4, el: <Look />},
          {name: 'Polish', at: 8.5, el: <Polish />, enter: 'fade'},
          {name: 'Stains', at: 13, el: <Stain />},
          {name: 'End card', at: 16.5, el: <EndCard kicker="صوّر الأرضية وقل لنا المساحة التقريبية" sub="مع اسم حيّك" />, enter: 'rise'},
        ]}
      />
    </AbsoluteFill>
  );
};
