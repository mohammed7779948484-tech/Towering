import React from 'react';
import {AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../lib/brand';
import {lerp, rise} from '../lib/anim';
import {Bg, EndCard, IllustrativeNote, Pill, Safe, Scene, Words, XF} from '../lib/ui';
import {ACUnit} from '../art/AC';
import {Moon} from '../art/Props';
import {IconAC, IconEye, IconReport, IconWrench} from '../art/Icons';
import {SoundBed} from '../lib/sound';

// Day 03 - 2027-01-02 - winter heat mode on split ACs; the filter wash is one of four items. 21 s.
export const DAY03_FRAMES = 630;

const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Scene fadeIn={false}>
      <Bg tone="night" />
      <Safe>
        <div style={{display: 'flex', justifyContent: 'flex-end', height: 0, translate: `0px ${lerp(frame, [0, 120], [0, -12])}px`}}>
          <div style={{marginTop: -10}}>
            <Moon size={110} />
          </div>
        </div>
        <Words text="الليلة بتشغّل المكيف *دفا…*" start={-40} size={96} style={{paddingTop: 120}} />
        <div style={{height: 14}} />
        <Words text="متى آخر مرة *انغسل فلتره؟*" start={-20} stagger={4} size={96} />
        <div style={{display: 'flex', justifyContent: 'center', marginTop: -150, translate: `0px ${lerp(frame, [0, 120], [10, -10])}px`}}>
          <ACUnit t={frame} heat={1} lift={0} width={800} />
        </div>
      </Safe>
      <IllustrativeNote />
    </Scene>
  );
};

const Filter: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Scene>
      <Bg tone="night" />
      <Safe>
        <Words text="فلتره شايل *غبار الصيف كله…*" start={0} size={92} />
        <div style={{height: 10}} />
        <Words text="والمكيف يشتغل عليه كل ليلة." start={30} size={56} weight={500} color={C.white} />
        <div style={{height: 60}} />
        <div style={{display: 'flex', justifyContent: 'center'}}>
          <ACUnit t={frame} heat={lerp(frame, [0, 30], [1, 0.2])} lift={rise(frame, 14, 30)} dust={1} width={800} />
        </div>
      </Safe>
      <IllustrativeNote />
    </Scene>
  );
};

const Wash: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Scene>
      <Bg tone="navy" />
      <Safe>
        <Pill text="من زيارة الشتاء" start={0} />
        <div style={{height: 22}} />
        <Words text="غسيل لين *٤ مكيفات جدارية*" start={6} size={92} />
        <div style={{height: 10}} />
        <Words text="المكيفات الجدارية (سبليت) فقط" start={30} size={46} weight={500} color={C.orangeSoft} />
        <div style={{height: 60}} />
        <div style={{display: 'flex', justifyContent: 'center'}}>
          <ACUnit t={frame} heat={0} lift={1} dust={1} wash={lerp(frame, [14, 96], [0, 1])} width={800} />
        </div>
      </Safe>
      <IllustrativeNote />
    </Scene>
  );
};

const rows = [
  {Icon: IconAC, text: 'غسيل لين ٤ مكيفات جدارية', hot: true},
  {Icon: IconWrench, text: '٣ إصلاحات صغيرة من القائمة', hot: false},
  {Icon: IconEye, text: 'فحص بصري للسباكة والسخان من جهة الموية', hot: false},
  {Icon: IconReport, text: 'تقرير بالصور على واتساب', hot: false},
];

const OneOfFour: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Scene>
      <Bg tone="navy" />
      <Safe style={{justifyContent: 'center'}}>
        <Words text="والغسيل *بند واحد من أربعة*" start={0} size={88} />
        <div style={{height: 10}} />
        <Words text="بزيارة وحدة:" start={14} size={60} weight={600} color={C.white} />
        <div style={{height: 34}} />
        <div style={{display: 'flex', flexDirection: 'column', gap: 20}}>
          {rows.map(({Icon, text, hot}, i) => {
            const p = rise(frame, 20 + i * 10, 12);
            return (
              <div
                key={text}
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: 24,
                  background: hot ? C.orange : C.white,
                  borderRadius: 30,
                  padding: '20px 28px',
                  opacity: p,
                  translate: `${(1 - p) * -40}px 0px`,
                }}
              >
                <div style={{width: 96, height: 96, borderRadius: 24, background: hot ? C.white : C.mist, display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none'}}>
                  <Icon size={76} />
                </div>
                <div style={{fontFamily: FONT, fontSize: 48, fontWeight: 600, color: hot ? C.white : C.ink, lineHeight: 1.35}}>{text}</div>
              </div>
            );
          })}
        </div>
      </Safe>
    </Scene>
  );
};

export const Day03: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <SoundBed day="day-03" />
      <Sequence name="Hook" durationInFrames={4 * fps + XF}>
        <Hook />
      </Sequence>
      <Sequence name="Dusty filter" from={4 * fps} durationInFrames={4 * fps + XF}>
        <Filter />
      </Sequence>
      <Sequence name="Wash" from={8 * fps} durationInFrames={4 * fps + XF}>
        <Wash />
      </Sequence>
      <Sequence name="One of four" from={12 * fps} durationInFrames={5 * fps + XF}>
        <OneOfFour />
      </Sequence>
      <Sequence name="End card" from={17 * fps}>
        <EndCard kicker="صوّر مكيفاتك وقل لنا كم عددها" sub="مع اسم حيّك" />
      </Sequence>
    </AbsoluteFill>
  );
};
