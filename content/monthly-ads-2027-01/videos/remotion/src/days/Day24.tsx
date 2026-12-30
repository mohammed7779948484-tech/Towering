import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../lib/brand';
import {lerp, rise} from '../lib/anim';
import {Bg, EndCard, IllustrativeNote, Pill, Safe, Words} from '../lib/ui';
import {OptionalBed, Timeline} from '../lib/xfade';
import {ArtTag} from '../lib/b2ui';
import {GuestView, HeightAccess, SurfaceSwatch} from '../art/B2';

// Day 24 - 2027-01-23 - «الضيف أول ما يدخل… يشوف الأرضية والقزاز.» Floor polishing + glass cleaning (MNT-06).
// Method by surface; not every floor suits polishing; high glass only where safe access allows.
// Drawn only: no before/after shown as Towering work. No offer, no price. 21 s.
export const DAY24_FRAMES = 630;

const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe style={{paddingBottom: 60}}>
        <Words text="الضيف أول ما يدخل…" start={-40} size={88} />
        <Words text="يشوف *الأرضية والقزاز.*" start={-24} stagger={4} size={96} />
        <div style={{flex: 1}} />
        <div style={{display: 'flex', justifyContent: 'center', translate: `0px ${lerp(frame, [0, 120], [12, -8])}px`}}>
          <GuestView uid="d24h" width={780} />
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const surfaces = [
  {kind: 'marble' as const, label: 'رخام'},
  {kind: 'porcelain' as const, label: 'بورسلان'},
  {kind: 'glass' as const, label: 'قزاز'},
];

const Surface: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Words text="قبل أي شي:" start={-4} size={64} weight={600} color={C.orangeSoft} />
        <Words text="الطريقة *على حسب السطح*" start={2} size={84} />
        <div style={{height: 50}} />
        <div style={{display: 'flex', justifyContent: 'center', gap: 40}}>
          {surfaces.map((s, i) => {
            const p = rise(frame, 16 + i * 10, 12);
            return (
              <div key={s.kind} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14, opacity: p, translate: `0px ${(1 - p) * 40}px`}}>
                <SurfaceSwatch kind={s.kind} size={240} />
                <div style={{fontFamily: FONT, fontSize: 52, fontWeight: 700, color: C.white}}>{s.label}</div>
              </div>
            );
          })}
        </div>
        <div style={{height: 60}} />
        <Words text="ومو كل أرضية *تناسب الجلي*" start={60} size={72} />
        <Words text="نشوفها أول… ونقول لك" start={80} size={60} weight={600} color={C.orangeSoft} />
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const Clean: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe style={{paddingBottom: 60}}>
        <Pill text="تنظيف الأرضيات والزجاج" start={-4} />
        <div style={{height: 18}} />
        <Words text="جلي وتلميع للأرضية…" start={0} size={84} />
        <Words text="*وتنظيف القزاز*" start={50} size={84} />
        <div style={{flex: 1}} />
        <div style={{position: 'relative', display: 'flex', justifyContent: 'center'}}>
          <GuestView uid="d24c" glass={lerp(frame, [8, 58], [0, 1])} floor={lerp(frame, [58, 125], [0, 1])} t={frame} width={760} />
          <ArtTag />
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const SafeAccess: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Words text="والقزاز العالي؟" start={-4} size={96} />
        <Words text="ننظفه *إذا الوصول آمن*" start={6} size={84} />
        <div style={{height: 30}} />
        <div style={{display: 'flex', justifyContent: 'center'}}>
          <HeightAccess width={480} p={rise(frame, 20, 10)} warn={rise(frame, 34, 10)} />
        </div>
        <div style={{height: 30}} />
        <Words text="ونتفق على الشغل *وسعره قبل نبدأ*" start={50} size={60} weight={600} accent={C.orangeSoft} />
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

export const Day24: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <OptionalBed day="day-24" />
      <Timeline
        fps={fps}
        total={DAY24_FRAMES}
        scenes={[
          {name: 'Hook', at: 0, el: <Hook />},
          {name: 'By surface', at: 4, el: <Surface />},
          {name: 'Clean', at: 8.5, el: <Clean />, enter: 'fade'},
          {name: 'Safe access', at: 13, el: <SafeAccess />},
          {name: 'End card', at: 16.5, el: <EndCard kicker="صوّر المجلس وقل لنا نوع الأرضية" sub="مع اسم حيّك" />, enter: 'rise'},
        ]}
      />
    </AbsoluteFill>
  );
};
