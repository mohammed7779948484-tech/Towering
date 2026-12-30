import React from 'react';
import {AbsoluteFill, Img, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../lib/brand';
import {lerp, rise} from '../lib/anim';
import {Bg, EndCard, Safe, Scene, Words, XF} from '../lib/ui';
import {Door} from '../art/Props';
import {Bubble, Phone, Thumb} from '../art/Phone';
import {SoundBed} from '../lib/sound';

// Day 09 - 2027-01-08 - the photo report reveal (mock, labelled «مثال توضيحي»). No offer. 21 s.
export const DAY09_FRAMES = 630;

const Note: React.FC<{text: string}> = ({text}) => (
  <div
    dir="rtl"
    style={{position: 'absolute', bottom: 426, right: 150, fontFamily: FONT, fontSize: 30, fontWeight: 600, color: C.white, opacity: 0.75}}
  >
    {text}
  </div>
);

const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const n = rise(frame, 34, 12);
  const buzz = frame > 46 && frame < 76 ? Math.sin(frame * 1.9) * 4 : 0;
  return (
    <Scene fadeIn={false}>
      <Bg tone="navy" />
      <Safe>
        <Words text="طلع الفني…" start={-40} size={110} />
        <Words text="وش بقى *بجوالك؟*" start={-16} stagger={4} size={110} />
        <div style={{height: 50}} />
        <div style={{display: 'flex', alignItems: 'flex-start', justifyContent: 'space-between'}}>
          <div
            style={{
              width: 470,
              marginTop: 120,
              background: C.white,
              borderRadius: 34,
              padding: '24px 26px',
              display: 'flex',
              gap: 18,
              alignItems: 'center',
              boxShadow: '0 20px 50px rgba(0,0,0,0.3)',
              opacity: n,
              translate: `${buzz}px ${(1 - n) * -40}px`,
            }}
          >
            <div style={{width: 76, height: 76, borderRadius: 38, background: C.mist, display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none'}}>
              <Img src={staticFile('brand/towering-monogram-color.png')} style={{height: 54}} />
            </div>
            <div style={{display: 'flex', flexDirection: 'column'}}>
              <div style={{fontFamily: FONT, fontSize: 34, fontWeight: 700, color: C.ink, lineHeight: 1.3}}>تاورينج ستراكشر</div>
              <div style={{fontFamily: FONT, fontSize: 32, fontWeight: 500, color: C.muted, lineHeight: 1.35}}>وصلك تقرير الزيارة بالصور</div>
            </div>
          </div>
          <Door close={lerp(frame, [0, 30], [0.15, 1])} width={330} />
        </div>
      </Safe>
      <Note text="مثال توضيحي" />
    </Scene>
  );
};

const beats = ['وش انسوّى… *بالصور*', 'وش *لاحظ* الفني', 'يبي قطعة؟ *القرار لك*'];

const Report: React.FC = () => {
  const frame = useCurrentFrame();
  const beat = frame < 120 ? 0 : frame < 230 ? 1 : 2;
  const starts = [0, 120, 230];
  return (
    <Scene>
      <Bg tone="navy" />
      <Safe>
        <div style={{position: 'relative', height: 150}}>
          {beats.map((b, i) => (
            <div key={b} style={{position: 'absolute', inset: 0, opacity: beat === i ? 1 : 0}}>
              <Words text={b} start={starts[i]} size={88} />
            </div>
          ))}
        </div>
        <div style={{height: 20}} />
        <div style={{display: 'flex', justifyContent: 'center'}}>
          <Phone width={640} height={1080} label="مثال توضيحي" bottom>
            <Bubble side="them" start={8}>
              <div style={{fontWeight: 700}}>تقرير الزيارة</div>
              <div>هذا اللي انسوّى اليوم، بالصور:</div>
            </Bubble>
            <Bubble side="them" start={26} maxWidth={500}>
              <Thumb kind="tap" w={450} />
              <div style={{marginTop: 8}}>خلاط المطبخ: انصلح التنقيط</div>
            </Bubble>
            <Bubble side="them" start={70} maxWidth={500}>
              <Thumb kind="filter" w={450} />
              <div style={{marginTop: 8}}>فلاتر المكيفات: انغسلت</div>
            </Bubble>
            <Bubble side="them" start={128} maxWidth={500}>
              <Thumb kind="valve" w={450} />
              <div style={{marginTop: 8}}>ملاحظة: صمام السخان من جهة الموية عليه ترسّبات، صوّرناه لك.</div>
            </Bubble>
            <Bubble side="them" start={236}>
              تبديله يبي قطعة. نرسل لك صورتها وفاتورة المحل، وما نركّب شي إلا بموافقتك المكتوبة.
            </Bubble>
            <Bubble side="me" start={290}>
              تمام، بشوف وأرد عليكم
            </Bubble>
          </Phone>
        </div>
      </Safe>
    </Scene>
  );
};

export const Day09: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <SoundBed day="day-09" />
      <Sequence name="Hook" durationInFrames={4 * fps + XF}>
        <Hook />
      </Sequence>
      <Sequence name="Report" from={4 * fps} durationInFrames={12 * fps + XF}>
        <Report />
      </Sequence>
      <Sequence name="End card" from={16 * fps}>
        <EndCard kicker="تبي نشوف بيتك؟" sub="صوّر الشي اللي محيّرك، ونرد عليك" />
      </Sequence>
    </AbsoluteFill>
  );
};
