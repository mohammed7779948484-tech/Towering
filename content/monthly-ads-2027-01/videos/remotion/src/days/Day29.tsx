import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../lib/brand';
import {lerp, rise} from '../lib/anim';
import {Bg, EndCard, IllustrativeNote, Pill, Safe, Words} from '../lib/ui';
import {OptionalBed, Timeline} from '../lib/xfade';
import {ArtTag} from '../lib/b2ui';
import {ColorChips, CrackPair, WallSofa} from '../art/B2';

// Day 29 - 2027-01-28 - «خدش الجدار اللي جنب الكنب… له حل بدون ما تصبغ الغرفة كلها.»
// Touch-up paint and hairline cracks (MNT-05). Colour matched as closely as possible (C-08);
// structural cracks need assessment first. No offer, no price. 21.5 s.
export const DAY29_FRAMES = 645;

const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe style={{paddingBottom: 60}}>
        <Words text="خدش الجدار" start={-40} size={84} />
        <Words text="*اللي جنب الكنب…*" start={-34} size={84} />
        <Words text="له حل… *بدون ما تصبغ الغرفة كلها*" start={-24} stagger={3} size={64} />
        <div style={{flex: 1}} />
        <div style={{display: 'flex', justifyContent: 'center', translate: `0px ${lerp(frame, [0, 120], [10, -6])}px`}}>
          <WallSofa uid="d29h" ring={rise(frame, 24, 24)} width={720} />
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const Touch: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe style={{paddingBottom: 60}}>
        <Pill text="ترميم ودهان موضعي" start={-4} />
        <div style={{height: 18}} />
        <Words text="ندهن *مكان الخدش بس*" start={0} size={86} />
        <div style={{flex: 1}} />
        <div style={{position: 'relative', display: 'flex', justifyContent: 'center'}}>
          <WallSofa uid="d29t" patch={lerp(frame, [14, 100], [0, 1])} ring={1 - rise(frame, 100, 14)} t={frame} width={760} />
          <ArtTag />
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const Match: React.FC = () => {
  const frame = useCurrentFrame();
  const p = rise(frame, 24, 16);
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Words text="نطابق لونك" start={-4} size={96} />
        <Words text="*قدر الإمكان*" start={2} size={96} />
        <div style={{height: 50}} />
        <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 16}}>
          <ColorChips size={340} p={p} />
          <div style={{display: 'flex', gap: 40}}>
            <div style={{width: 340, textAlign: 'center', fontFamily: FONT, fontSize: 44, fontWeight: 600, color: C.white}}>لون جدارك</div>
            <div style={{width: 340, textAlign: 'center', fontFamily: FONT, fontSize: 44, fontWeight: 600, color: C.white, opacity: p, whiteSpace: 'nowrap'}}>
              الدهان الموضعي
            </div>
          </div>
        </div>
        <div style={{height: 50}} />
        <Words text="عمر الدهان والإضاءة… *ممكن يبيّن فرق بسيط*" start={50} size={60} weight={600} accent={C.orangeSoft} />
        <div style={{height: 8}} />
        <Words text="ونقول لك قبل نبدأ" start={80} size={60} weight={600} />
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const Cracks: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Words text="والشقوق الشعرية *نعالجها*" start={-4} size={88} />
        <div style={{height: 30}} />
        <div style={{position: 'relative', display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14}}>
          <CrackPair size={380} fill={lerp(frame, [12, 40], [0, 1])} warn={rise(frame, 40, 10)} />
          <div style={{display: 'flex', gap: 30}}>
            <div style={{width: 380, textAlign: 'center', fontFamily: FONT, fontSize: 46, fontWeight: 600, color: C.white}}>شق شعري</div>
            <div style={{width: 380, textAlign: 'center', fontFamily: FONT, fontSize: 46, fontWeight: 600, color: C.orangeSoft, opacity: rise(frame, 40, 10)}}>
              شق كبير؟
            </div>
          </div>
        </div>
        <div style={{height: 30}} />
        <Words text="الشق الإنشائي *يحتاج تقييم أول*" start={50} size={68} />
        <div style={{height: 8}} />
        <Words text="ونتفق على الشغل وسعره قبل نبدأ" start={72} size={56} weight={600} color={C.orangeSoft} />
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

export const Day29: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <OptionalBed day="day-29" />
      <Timeline
        fps={fps}
        total={DAY29_FRAMES}
        scenes={[
          {name: 'Hook', at: 0, el: <Hook />},
          {name: 'Touch-up', at: 4.2, el: <Touch />},
          {name: 'Colour match', at: 8.7, el: <Match />, enter: 'fade'},
          {name: 'Cracks', at: 13, el: <Cracks />},
          {name: 'End card', at: 17, el: <EndCard kicker="صوّر الجدار وأرسله" sub="مع اسم حيّك" />, enter: 'rise'},
        ]}
      />
    </AbsoluteFill>
  );
};
