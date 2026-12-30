import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../lib/brand';
import {ease, lerp, rise} from '../lib/anim';
import {Bg, EndCard, IllustrativeNote, Safe, Words} from '../lib/ui';
import {OptionalBed, Timeline} from '../lib/xfade';
import {HingeClose, LatchClose, PushedDoor} from '../art/DoorParts';
import {Bubble, Phone, Thumb} from '../art/Phone';

// Day 15 - 2027-01-14 - a door that only shuts with a push (MNT-05: hinge, handle, latch). No offer, no price. 21.5 s.
export const DAY15_FRAMES = 645;

// Hook door timing (local frames). The thud in scripts/make_audio_b1.py sits on HIT; keep them in step.
export const DAY15_HIT = 62;
// The Fix scene is mounted from 9.5 s minus the 9-frame overlap; its door clicks shut at its local 96 -> global 372.
export const DAY15_SOFT_CLICK = 285 - 9 + 96;

const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  // swings nearly shut, bounces back ajar, then the push slams it home
  const close = interpolate(frame, [0, 26, 38, DAY15_HIT - 4, DAY15_HIT], [0.35, 0.94, 0.84, 0.84, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: ease,
  });
  const hit = frame >= DAY15_HIT ? 1 - rise(frame, DAY15_HIT + 8, 14) : 0;
  const shake = frame >= DAY15_HIT && frame < DAY15_HIT + 16 ? Math.sin((frame - DAY15_HIT) * 2.2) * (16 - (frame - DAY15_HIT)) * 0.7 : 0;
  const tag = rise(frame, DAY15_HIT, 6);
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Words text="باب الغرفة…" start={-40} size={104} />
        <Words text="ما يتسكّر *إلا بدفّة؟*" start={-22} stagger={4} size={104} />
        <div style={{flex: 1}} />
        <div style={{position: 'relative', display: 'flex', justifyContent: 'center'}}>
          <PushedDoor close={close} hit={hit} shake={shake} width={420} />
          <div
            dir="rtl"
            style={{
              position: 'absolute',
              left: 40,
              top: 250,
              fontFamily: FONT,
              fontWeight: 700,
              fontSize: 80,
              color: C.orange,
              opacity: tag * (1 - rise(frame, DAY15_HIT + 40, 10)),
              scale: `${0.6 + 0.4 * tag}`,
              rotate: '-8deg',
            }}
          >
            طَق!
          </div>
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const Card: React.FC<{p: number; children: React.ReactNode; art: React.ReactNode}> = ({p, children, art}) => (
  <div
    style={{
      display: 'flex',
      alignItems: 'center',
      gap: 30,
      background: C.white,
      borderRadius: 40,
      padding: 26,
      opacity: p,
      translate: `${(1 - p) * -50}px 0px`,
    }}
  >
    <div style={{flex: 1, fontFamily: FONT, fontSize: 56, fontWeight: 700, color: C.ink, lineHeight: 1.35}}>{children}</div>
    {art}
  </div>
);

const Why: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Words text="وش *السبب؟*" start={-4} size={96} />
        <Words text="غالبًا واحد من اثنين:" start={4} size={56} weight={500} color={C.orangeSoft} />
        <div style={{height: 34}} />
        <div style={{display: 'flex', flexDirection: 'column', gap: 26}}>
          <Card p={rise(frame, 10, 12)} art={<HingeClose loose={1} t={frame} width={300} />}>
            <span style={{color: C.orange}}>مفصلة</span> مرتخية
          </Card>
          <Card p={rise(frame, 70, 12)} art={<LatchClose misalign={1} width={300} />}>
            أو <span style={{color: C.orange}}>اللسان</span> ما يركب بمكانه
          </Card>
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const Fix: React.FC = () => {
  const frame = useCurrentFrame();
  const close = interpolate(frame, [70, 96], [0.4, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
  const doorIn = rise(frame, 62, 12);
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Words text="نشد المفصلة… ونضبط *المقبض واللسان*" start={-4} size={80} />
        <div style={{height: 30}} />
        <div style={{display: 'flex', justifyContent: 'center', gap: 36}}>
          <HingeClose loose={1} tighten={lerp(frame, [8, 50], [0, 1])} t={frame} width={360} />
          <LatchClose misalign={lerp(frame, [30, 62], [1, 0])} width={360} />
        </div>
        <div style={{height: 34}} />
        <div style={{display: 'flex', alignItems: 'center', justifyContent: 'space-between', opacity: doorIn, translate: `0px ${(1 - doorIn) * 40}px`}}>
          <Words text="لين يتسكّر *بدون دفّة*" start={80} size={72} />
          <PushedDoor close={close} width={250} />
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const Process: React.FC = () => (
  <AbsoluteFill>
    <Bg tone="navy" />
    <Safe>
      <Words text="صوّر الباب *وأرسله*" start={-4} size={90} />
      <div style={{height: 24}} />
      <div style={{display: 'flex', justifyContent: 'center'}}>
        <Phone width={660} height={800} label="محادثة توضيحية">
          <Bubble side="me" start={10} maxWidth={520}>
            <Thumb kind="door" w={460} />
            <div style={{marginTop: 8, fontSize: 40}}>باب غرفة العيال ما يتسكّر، وحيّنا الملقا</div>
          </Bubble>
          <Bubble side="them" start={32} maxWidth={520}>
            <div style={{fontSize: 40}}>وصلت الصورة. نتفق معك على الشغل وسعره قبل نبدأ.</div>
          </Bubble>
        </Phone>
      </div>
      <div style={{height: 28}} />
      <Words text="وأي قطعة… *بموافقتك المكتوبة*" start={50} size={58} weight={600} accent={C.orangeSoft} />
    </Safe>
  </AbsoluteFill>
);

export const Day15: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <OptionalBed day="day-15" />
      <Timeline
        fps={fps}
        total={DAY15_FRAMES}
        scenes={[
          {name: 'Hook', at: 0, el: <Hook />},
          {name: 'Why', at: 4.5, el: <Why />},
          {name: 'Fix', at: 9.5, el: <Fix />},
          {name: 'Process', at: 14, el: <Process />},
          {name: 'End card', at: 17.5, el: <EndCard kicker="صوّر الباب اللي يعاندك" sub="مع اسم حيّك" />, enter: 'rise'},
        ]}
      />
    </AbsoluteFill>
  );
};
