import React from 'react';
import {AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../lib/brand';
import {lerp, rise} from '../lib/anim';
import {Bg, Check, EndCard, IllustrativeNote, Pill, Safe, Scene, Words, XF} from '../lib/ui';
import {Tap} from '../art/Tap';
import {Toolbox} from '../art/Props';
import {Bubble, Phone, Thumb} from '../art/Phone';
import {IconCistern, IconHandle, IconShattaf, IconTap} from '../art/Icons';
import {SoundBed} from '../lib/sound';

// Day 01 - 2026-12-31 - the home's «بعدين» list, solved in one winter visit. 22 s.
export const DAY01_FRAMES = 660;

const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Scene fadeIn={false}>
      <Bg tone="navy" />
      <Safe>
        <Words text="آخر يوم بـ٢٠٢٦…" start={-40} size={104} />
        <div style={{height: 10}} />
        <Words text="وللحين الحنفية اللي قلت عنها *«بعدين»* تنقّط؟" start={-14} stagger={3} size={86} lineHeight={1.38} />
        <div style={{flex: 1}} />
        <div style={{display: 'flex', justifyContent: 'center', translate: `0px ${lerp(frame, [0, 120], [10, -10])}px`}}>
          <Tap t={frame + 14} period={30} first={0} width={760} />
        </div>
      </Safe>
      <IllustrativeNote />
    </Scene>
  );
};

const items = [
  {Icon: IconTap, text: 'الحنفية تنقّط'},
  {Icon: IconCistern, text: 'السيفون يهرّب'},
  {Icon: IconShattaf, text: 'الشطّاف يسرّب'},
  {Icon: IconHandle, text: 'مقبض الباب مرتخي'},
];

const LaterList: React.FC = () => {
  const frame = useCurrentFrame();
  const swap = rise(frame, 92, 12);
  return (
    <Scene>
      <Bg tone="navy" />
      <Safe style={{justifyContent: 'center'}}>
        <div style={{position: 'relative', height: 270}}>
          <div style={{position: 'absolute', inset: 0, opacity: 1 - swap}}>
            <Words text="قائمة *«بعدين»* بكل بيت:" start={0} size={88} />
          </div>
          <div style={{position: 'absolute', inset: 0, opacity: swap}}>
            <Words text="زيارة وحدة… *وتخلص القائمة*" start={92} size={88} />
          </div>
        </div>
        <div
          style={{
            background: C.white,
            borderRadius: 40,
            padding: '24px 40px',
            display: 'flex',
            flexDirection: 'column',
            boxShadow: '0 24px 60px rgba(0,0,0,0.25)',
          }}
        >
          {items.map(({Icon, text}, i) => {
            const p = rise(frame, 14 + i * 12, 12);
            const done = rise(frame, 104 + i * 9, 10);
            return (
              <div
                key={text}
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: 26,
                  padding: '34px 0',
                  borderBottom: i < items.length - 1 ? `3px solid ${C.mist}` : 'none',
                  opacity: p,
                  translate: `${(1 - p) * -40}px 0px`,
                }}
              >
                <Icon size={110} />
                <div style={{flex: 1, fontFamily: FONT, fontSize: 62, fontWeight: 600, color: done > 0.5 ? C.muted : C.ink, lineHeight: 1.3}}>
                  {text}
                </div>
                <div style={{width: 72, height: 72, borderRadius: 36, border: `4px solid ${C.mist}`, position: 'relative', flex: 'none'}}>
                  <div style={{position: 'absolute', inset: -4}}>
                    <Check start={104 + i * 9} size={72} />
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      </Safe>
      <IllustrativeNote />
    </Scene>
  );
};

const bundle = ['٣ إصلاحات صغيرة من القائمة', 'غسيل لين ٤ مكيفات جدارية', 'فحص بصري للسباكة والسخان من جهة الموية', 'تقرير بالصور على واتساب'];

const Bundle: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Scene>
      <Bg tone="navy" />
      <Safe>
        <Pill text="زيارة الشتاء" start={0} />
        <div style={{height: 22}} />
        <Words text="وش تشمل الزيارة؟" start={4} size={92} />
        <div style={{height: 26}} />
        <div style={{display: 'flex', flexDirection: 'column', gap: 22}}>
          {bundle.map((b, i) => {
            const p = rise(frame, 16 + i * 10, 12);
            return (
              <div key={b} style={{display: 'flex', alignItems: 'center', gap: 22, opacity: p, translate: `0px ${(1 - p) * 30}px`}}>
                <div
                  style={{
                    width: 74,
                    height: 74,
                    borderRadius: 20,
                    background: C.orange,
                    color: C.white,
                    fontFamily: FONT,
                    fontWeight: 700,
                    fontSize: 44,
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    flex: 'none',
                  }}
                >
                  {['١', '٢', '٣', '٤'][i]}
                </div>
                <div style={{fontFamily: FONT, fontSize: 50, fontWeight: 600, color: C.white, lineHeight: 1.35}}>{b}</div>
              </div>
            );
          })}
        </div>
        <div style={{flex: 1}} />
        <div style={{display: 'flex', justifyContent: 'center'}}>
          <Toolbox open={rise(frame, 40, 20)} width={400} />
        </div>
      </Safe>
      <IllustrativeNote />
    </Scene>
  );
};

const Process: React.FC = () => (
  <Scene>
    <Bg tone="navy" />
    <Safe style={{alignItems: 'stretch'}}>
      <Words text="قبل نجيك… *نأكد لك* وش ينصلح" start={0} size={84} />
      <div style={{height: 26}} />
      <div style={{display: 'flex', justifyContent: 'center'}}>
        <Phone width={620} height={760} label="محادثة توضيحية">
          <Bubble side="me" start={14}>
            <Thumb kind="tap" w={430} />
            <div style={{marginTop: 8}}>الحنفية والسيفون، وحيّنا الياسمين</div>
          </Bubble>
          <Bubble side="them" start={42}>
            وصلت الصور. الاثنين من قائمة الزيارة، ونرتّب الموعد معك.
          </Bubble>
        </Phone>
      </div>
      <div style={{height: 30}} />
      <Words text="والقطع *بموافقتك المكتوبة*" start={60} size={60} weight={600} color={C.white} accent={C.orangeSoft} />
    </Safe>
  </Scene>
);

export const Day01: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <SoundBed day="day-01" />
      <Sequence name="Hook" durationInFrames={4 * fps + XF}>
        <Hook />
      </Sequence>
      <Sequence name="Later list" from={4 * fps} durationInFrames={6 * fps + XF}>
        <LaterList />
      </Sequence>
      <Sequence name="Bundle" from={10 * fps} durationInFrames={Math.round(4.4 * fps) + XF}>
        <Bundle />
      </Sequence>
      <Sequence name="Process" from={Math.round(14.4 * fps)} durationInFrames={4 * fps + XF}>
        <Process />
      </Sequence>
      <Sequence name="End card" from={Math.round(18.4 * fps)}>
        <EndCard kicker="صوّر قائمة «بعدين» حقتك" sub="مع اسم حيّك" />
      </Sequence>
    </AbsoluteFill>
  );
};
