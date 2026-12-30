import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../lib/brand';
import {lerp, rise} from '../lib/anim';
import {Bg, Check, EndCard, IllustrativeNote, Safe, Words} from '../lib/ui';
import {OptionalBed, Timeline} from '../lib/xfade';
import {ArtTag, MiniFrame} from '../lib/b2ui';
import {Bubble, Phone} from '../art/Phone';
import {KitchenSink} from '../art/B2';

// Day 27 - 2027-01-26 - «مطبخ رمضان بيشتغل ضعف… الخلاط مستعد؟» Kitchen mixer + visible-leak check (MNT-03).
// A new mixer is a part: only with written approval and the shop's invoice. No hidden-leak detection promise.
// No offer, no price. 21 s.
export const DAY27_FRAMES = 630;

const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe style={{paddingBottom: 60}}>
        <Words text="مطبخ رمضان" start={-40} size={84} />
        <Words text="*بيشتغل ضعف…*" start={-34} size={84} />
        <Words text="الخلاط *مستعد؟*" start={-22} stagger={4} size={122} />
        <div style={{flex: 1}} />
        <div style={{display: 'flex', justifyContent: 'center', translate: `0px ${lerp(frame, [0, 120], [12, -8])}px`}}>
          <KitchenSink t={frame} drip={1} steam={1} width={780} />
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
      <Safe style={{paddingBottom: 60}}>
        <Words text="قبل الزحمة… *نشيّك*" start={-4} size={96} />
        <div style={{height: 8}} />
        <Words text="الخلاط: *تنقيط أو ارتخاء*" start={10} size={58} weight={600} accent={C.orangeSoft} />
        <Words text="وتحت المغسلة: *أي تسريب ظاهر*" start={40} size={58} weight={600} accent={C.orangeSoft} />
        <div style={{flex: 1}} />
        <div style={{position: 'relative', display: 'flex', justifyContent: 'center'}}>
          <KitchenSink t={frame} drip={1} open={lerp(frame, [30, 56], [0, 1])} leak={1} mark={rise(frame, 70, 20)} width={720} />
          <ArtTag />
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const Fix: React.FC = () => {
  const frame = useCurrentFrame();
  const card = rise(frame, 56, 12);
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Words text="نصلّح اللي *يتصلّح…*" start={-4} size={92} />
        <div style={{height: 14}} />
        <div style={{position: 'relative', display: 'flex', justifyContent: 'center'}}>
          <KitchenSink t={frame} drip={lerp(frame, [10, 40], [1, 0])} open={1} leak={1} mark={1} fixed={lerp(frame, [8, 44], [0, 1])} width={540} />
          <ArtTag />
        </div>
        <div style={{height: 28}} />
        <Words text="ولو يحتاج خلاط جديد:" start={50} size={60} weight={600} color={C.orangeSoft} />
        <div style={{height: 14}} />
        <div
          dir="rtl"
          style={{
            background: C.white,
            borderRadius: 30,
            padding: '24px 32px 26px',
            fontFamily: FONT,
            color: C.ink,
            opacity: card,
            translate: `0px ${(1 - card) * 40}px`,
            display: 'flex',
            flexDirection: 'column',
            gap: 10,
          }}
        >
          <div style={{fontSize: 54, fontWeight: 700, lineHeight: 1.3}}>
            قطعة… <span style={{color: C.orange}}>بفاتورة المحل</span>
          </div>
          <div style={{display: 'flex', alignItems: 'center', gap: 18, fontSize: 48, fontWeight: 600, lineHeight: 1.3}}>
            <Check start={70} size={58} />
            <span>وما تنركّب إلا بموافقتك المكتوبة</span>
          </div>
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const Process: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Words text="صوّر الخلاط والمغسلة *وأرسلها*" start={-4} size={84} />
        <div style={{height: 20}} />
        <div style={{display: 'flex', justifyContent: 'center'}}>
          <Phone width={680} height={850} label="محادثة توضيحية">
            <Bubble side="me" start={8} maxWidth={540}>
              <MiniFrame w={480} h={270} shift={60}>
                <KitchenSink t={frame} drip={1} width={480} />
              </MiniFrame>
              <div style={{marginTop: 8, fontSize: 40}}>الخلاط ينقّط، وتحت المغسلة نقط موية. حيّنا الياسمين</div>
            </Bubble>
            <Bubble side="them" start={32} maxWidth={540}>
              <div style={{fontSize: 40}}>وصلت الصور. نتفق معك على الشغل وسعره قبل نبدأ.</div>
            </Bubble>
          </Phone>
        </div>
      </Safe>
    </AbsoluteFill>
  );
};

export const Day27: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <OptionalBed day="day-27" />
      <Timeline
        fps={fps}
        total={DAY27_FRAMES}
        scenes={[
          {name: 'Hook', at: 0, el: <Hook />},
          {name: 'Look', at: 4, el: <Look />},
          {name: 'Fix', at: 8.5, el: <Fix />, enter: 'fade'},
          {name: 'Process', at: 13, el: <Process />},
          {name: 'End card', at: 16.8, el: <EndCard kicker="صوّر الخلاط والمغسلة" sub="مع اسم حيّك" />, enter: 'rise'},
        ]}
      />
    </AbsoluteFill>
  );
};
