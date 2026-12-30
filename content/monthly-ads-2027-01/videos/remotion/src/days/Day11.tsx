import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../lib/brand';
import {lerp, rise} from '../lib/anim';
import {Bg, Check, EndCard, IllustrativeNote, Pill, Safe, Words} from '../lib/ui';
import {OptionalBed, Timeline} from '../lib/xfade';
import {ACSmell, SmellBadge} from '../art/ACSmell';
import {Moon} from '../art/Props';
import {Bubble, Phone} from '../art/Phone';
import {IconDrain, IconFilter, IconIndoor} from '../art/IconsB1';

// Day 11 - 2027-01-10 - a smell when the AC's heat mode starts (MNT-02: filter + indoor unit cleaning). No offer, no price. 21 s.
export const DAY11_FRAMES = 630;

const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="night" />
      <Safe>
        <div style={{display: 'flex', justifyContent: 'flex-end', height: 0}}>
          <div style={{marginTop: -6, translate: `0px ${lerp(frame, [0, 120], [0, -10])}px`}}>
            <Moon size={100} />
          </div>
        </div>
        <Words text="أول ما تشغّل *الدفا…*" start={-40} size={104} style={{paddingTop: 110}} />
        <Words text="تطلع *ريحة؟*" start={-24} stagger={4} size={120} />
        <div style={{position: 'relative', display: 'flex', justifyContent: 'center', marginTop: 30}}>
          <ACSmell t={frame} heat={1} smell={lerp(frame, [0, 30], [0.6, 1])} width={820} />
          <div style={{position: 'absolute', left: 10, top: 250}}>
            <SmellBadge size={150} p={rise(frame, 20, 12)} />
          </div>
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const Why: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="night" />
      <Safe>
        <Words text="المكيف *نايم من الصيف…*" start={-4} size={92} />
        <div style={{height: 12}} />
        <Words text="وغالبًا الغبار متجمّع *بالفلتر* وداخل الوحدة" start={26} stagger={3} size={60} weight={600} accent={C.orangeSoft} />
        <div style={{height: 40}} />
        <div style={{display: 'flex', justifyContent: 'center'}}>
          <ACSmell t={frame} heat={lerp(frame, [0, 30], [1, 0.2])} lift={rise(frame, 18, 30)} dust={1} smell={lerp(frame, [0, 40], [1, 0.35])} width={820} />
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const rows = [
  {Icon: IconFilter, text: 'تنظيف الفلتر'},
  {Icon: IconIndoor, text: 'تنظيف الوحدة الداخلية'},
  {Icon: IconDrain, text: 'تنظيف خط التصريف إذا احتاج'},
];

const Do: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Pill text="صيانة المكيفات" start={-4} />
        <div style={{height: 20}} />
        <Words text="وش *نسوي؟*" start={0} size={96} />
        <div style={{height: 26}} />
        <div style={{display: 'flex', flexDirection: 'column', gap: 18}}>
          {rows.map(({Icon, text}, i) => {
            const p = rise(frame, 18 + i * 10, 12);
            return (
              <div
                key={text}
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: 24,
                  background: C.white,
                  borderRadius: 30,
                  padding: '18px 26px',
                  opacity: p,
                  translate: `${(1 - p) * -40}px 0px`,
                }}
              >
                <div style={{width: 96, height: 96, borderRadius: 24, background: C.mist, display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none'}}>
                  <Icon size={76} />
                </div>
                <div style={{flex: 1, fontFamily: FONT, fontSize: 50, fontWeight: 600, color: C.ink, lineHeight: 1.35}}>{text}</div>
                <Check start={44 + i * 10} size={64} />
              </div>
            );
          })}
        </div>
        <div style={{flex: 1}} />
        <div style={{display: 'flex', justifyContent: 'center', marginBottom: -40}}>
          <ACSmell t={frame} heat={0} lift={1} dust={1} wash={lerp(frame, [20, 110], [0, 1])} smell={0} fresh={rise(frame, 100, 20)} width={560} />
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const ACPhoto: React.FC<{w?: number}> = ({w = 430}) => (
  <svg width={w} height={Math.round(w * 0.56)} viewBox="0 0 420 236" style={{display: 'block', borderRadius: 18}}>
    <rect width={420} height={236} fill="#E7EDF3" />
    <rect x={40} y={60} width={340} height={110} rx={28} fill={C.white} stroke="#C9D4DF" strokeWidth={4} />
    <rect x={70} y={136} width={280} height={14} rx={7} fill={C.navy} />
    <circle cx={350} cy={86} r={7} fill={C.orange} />
  </svg>
);

const Process: React.FC = () => (
  <AbsoluteFill>
    <Bg tone="navy" />
    <Safe>
      <Words text="صوّره وأرسل *نوعه وعدده*" start={-4} size={84} />
      <div style={{height: 24}} />
      <div style={{display: 'flex', justifyContent: 'center'}}>
        <Phone width={660} height={780} label="محادثة توضيحية">
          <Bubble side="me" start={10} maxWidth={520}>
            <ACPhoto w={430} />
            <div style={{marginTop: 8, fontSize: 40}}>٣ مكيفات سبليت جدارية، وحيّنا النرجس</div>
          </Bubble>
          <Bubble side="them" start={32} maxWidth={520}>
            <div style={{fontSize: 40}}>وصلت الصور. نتفق معك على الشغل وسعره قبل نبدأ.</div>
          </Bubble>
        </Phone>
      </div>
      <div style={{height: 28}} />
      <Words text="وأي قطعة… *بموافقتك المكتوبة*" start={50} size={58} weight={600} accent={C.orangeSoft} />
    </Safe>
  </AbsoluteFill>
);

export const Day11: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <OptionalBed day="day-11" />
      <Timeline
        fps={fps}
        total={DAY11_FRAMES}
        scenes={[
          {name: 'Hook', at: 0, el: <Hook />},
          {name: 'Why', at: 4, el: <Why />, enter: 'fade'},
          {name: 'What we do', at: 8.5, el: <Do />},
          {name: 'Process', at: 13, el: <Process />},
          {name: 'End card', at: 16.5, el: <EndCard kicker="صوّر المكيف وقل لنا نوعه وعدده" sub="مع اسم حيّك" />, enter: 'rise'},
        ]}
      />
    </AbsoluteFill>
  );
};
