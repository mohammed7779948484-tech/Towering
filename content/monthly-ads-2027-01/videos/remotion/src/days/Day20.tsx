import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../lib/brand';
import {fall, lerp, rise} from '../lib/anim';
import {Bg, EndCard, IllustrativeNote, Safe, Words} from '../lib/ui';
import {OptionalBed, OVERLAP, Timeline} from '../lib/xfade';
import {Bubble, Phone} from '../art/Phone';
import {CameraHand, PhotoCard, Step, StepScene} from '../art/PhotoSteps';

// Day 20 - 2027-01-19 - behind the visit: the technician photographs before, during, after. Drawn only
// (no faces, no house numbers). Says «نصوّر لك الشغل», not a formal report. No offer, no price. 21 s.
export const DAY20_FRAMES = 630;

// Shutter frames (global), mirrored in scripts/make_audio_b1.py: hook flash, then one per step card.
export const DAY20_HOOK_FLASH = 48;
const STEPS_AT = 4 * 30 - OVERLAP; // Steps scene mounts here
const BEATS = [0, 100, 200]; // local starts of the three step beats
export const DAY20_SHUTTERS = [DAY20_HOOK_FLASH, ...BEATS.map((b) => STEPS_AT + b + 14)];

const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const flash = frame >= DAY20_HOOK_FLASH ? fall(frame, DAY20_HOOK_FLASH, 10) : 0;
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <Words text="قبل يفك أي شي…" start={-40} size={104} />
        <Words text="*يصوّر.*" start={-20} size={140} lineHeight={1.25} />
        <div style={{flex: 1}} />
        <div style={{display: 'flex', justifyContent: 'center', marginBottom: -60, translate: `0px ${lerp(frame, [0, 120], [20, 0])}px`}}>
          <CameraHand width={660} flash={flash} t={frame} />
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const beats: {step: Step; head: string; sub: string}[] = [
  {step: 'before', head: 'صورة *قبل*', sub: 'وش كان الوضع'},
  {step: 'during', head: 'صورة *أثناء*', sub: 'وش انفك… ووش لقى'},
  {step: 'after', head: 'صورة *بعد*', sub: 'وش انسوّى'},
];

const Steps: React.FC = () => {
  const frame = useCurrentFrame();
  const cur = frame < BEATS[1] ? 0 : frame < BEATS[2] ? 1 : 2;
  return (
    <AbsoluteFill>
      <Bg tone="navy" />
      <Safe>
        <div style={{position: 'relative', height: 280}}>
          {beats.map((b, i) => {
            const a = rise(frame, BEATS[i], 8) * (i < 2 ? 1 - rise(frame, BEATS[i + 1], 6) : 1);
            return (
              <div key={b.step} style={{position: 'absolute', inset: 0, opacity: a}}>
                <Words text={b.head} start={BEATS[i] + 2} size={110} />
                <Words text={b.sub} start={BEATS[i] + 10} size={66} weight={600} color={C.white} />
              </div>
            );
          })}
        </div>
        <div style={{height: 20}} />
        <div style={{position: 'relative', height: 610}}>
          {beats.map((b, i) => {
            const inn = rise(frame, BEATS[i], 14);
            const out = i < 2 ? rise(frame, BEATS[i + 1], 12) : 0;
            if (frame < BEATS[i] || out >= 1) return null;
            return (
              <div
                key={b.step}
                style={{
                  position: 'absolute',
                  left: 40,
                  top: 0,
                  opacity: inn * (1 - out),
                  translate: `${(1 - inn) * -160 + out * 260}px ${out * 300}px`,
                  rotate: `${(1 - inn) * -6 + (i - 1) * 1.5}deg`,
                  scale: `${1 - out * 0.6}`,
                }}
              >
                <PhotoCard step={b.step} w={790} t={frame} chip={rise(frame, BEATS[i] + 14, 8)} />
              </div>
            );
          })}
        </div>
        {/* strip of the photos taken so far */}
        <div style={{display: 'flex', gap: 24, justifyContent: 'flex-start'}}>
          {beats.map((b, i) => {
            const p = i < 2 ? rise(frame, BEATS[i + 1] + 6, 10) : rise(frame, 280, 10);
            return (
              <div key={b.step} style={{width: 260, height: 190, borderRadius: 20, border: `3px dashed ${C.soft}`, position: 'relative'}}>
                <div style={{position: 'absolute', inset: 0, opacity: p, scale: `${0.8 + 0.2 * p}`}}>
                  <PhotoCard step={b.step} w={260} />
                </div>
              </div>
            );
          })}
        </div>
      </Safe>
      <IllustrativeNote />
    </AbsoluteFill>
  );
};

const Mini: React.FC<{step: Step}> = ({step}) => (
  <div style={{position: 'relative', borderRadius: 14, overflow: 'hidden', flex: 'none'}}>
    <StepScene step={step} w={146} />
    <div style={{position: 'absolute', bottom: 6, right: 6, background: step === 'after' ? C.orange : C.navy, color: C.white, fontFamily: FONT, fontWeight: 700, fontSize: 24, borderRadius: 999, padding: '0 12px 3px'}}>
      {step === 'before' ? 'قبل' : step === 'during' ? 'أثناء' : 'بعد'}
    </div>
  </div>
);

const Share: React.FC = () => (
  <AbsoluteFill>
    <Bg tone="navy" />
    <Safe>
      <Words text="*نصوّر لك الشغل…*" start={-4} size={96} />
      <Words text="عشان تشوف بعينك وش انسوّى" start={6} size={66} weight={600} />
      <div style={{height: 34}} />
      <div style={{display: 'flex', justifyContent: 'center'}}>
        <Phone width={660} height={640} label="مثال توضيحي">
          <Bubble side="them" start={20} maxWidth={540}>
            <div style={{fontSize: 40, fontWeight: 700}}>صور الشغل اليوم</div>
            <div style={{display: 'flex', gap: 10, marginTop: 10}}>
              <Mini step="before" />
              <Mini step="during" />
              <Mini step="after" />
            </div>
          </Bubble>
          <Bubble side="me" start={46}>
            <div style={{fontSize: 40}}>واضحة، مشكورين</div>
          </Bubble>
        </Phone>
      </div>
    </Safe>
  </AbsoluteFill>
);

export const Day20: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <OptionalBed day="day-20" />
      <Timeline
        fps={fps}
        total={DAY20_FRAMES}
        scenes={[
          {name: 'Hook', at: 0, el: <Hook />},
          {name: 'Before during after', at: 4, el: <Steps />},
          {name: 'Share', at: 14, el: <Share />},
          {name: 'End card', at: 17, el: <EndCard kicker="تبي تشوف شغل بيتك بالصور؟" sub="مع اسم حيّك" />, enter: 'rise'},
        ]}
      />
    </AbsoluteFill>
  );
};
