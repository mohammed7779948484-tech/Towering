import React from 'react';
import {Img, staticFile} from 'remotion';
import {C, FONT} from '../../lib/brand';
import {lerp, pop, springIn} from '../lib/motion';
import {PartPhoto} from './PartPhoto';

/*
 * L3-L5 on one phone screen (screen only, labelled «محادثة توضيحية» in its header), in the phone's night
 * theme so it belongs to the film's dark blue world:
 *   L3: the technician's photo of the new cartridge arrives with a question;
 *   L4: the customer types, then «موافق» goes out (the written approval);
 *   L5: the compose bar turns into the voice-note recorder; its live waveform spikes on each faint drip;
 *       the voice note is sent, its ticks turn orange on «واتساب»; the reply arrives.
 * All frames passed in are absolute film frames.
 */

export const PH = {x: 150, y: 540, w: 780, h: 940, r: 66, bezel: 14};
const SW = PH.w - PH.bezel * 2;
const SH = PH.h - PH.bezel * 2;
const HEADER_H = 140;

const D = {
  bg: '#0F1D31',
  inB: '#1E3454',
  outB: '#5E2B17',
  text: '#F3F6FA',
  sub: 'rgba(243,246,250,0.6)',
  bar: '#1A2B44',
};

export type Msg = {
  at: number;
  side: 'in' | 'out';
  est: number;
  text?: string;
  photo?: boolean;
  voice?: {spikes: number[]; dur: string};
  ticksAt?: number;
  typing?: [number, number];
  chip?: string;
};

const Ticks: React.FC<{on: boolean; f: number; at?: number}> = ({on, f, at}) => {
  const s = at !== undefined && f >= at ? 1 + 0.35 * Math.max(0, Math.sin(Math.min(1, (f - at) / 8) * Math.PI)) : 1;
  return (
    <svg width={44} height={24} viewBox="0 0 46 26" style={{flex: 'none', scale: `${s}`}}>
      {[0, 13].map((dx) => (
        <path key={dx} d={`M${4 + dx} 14 L ${11 + dx} 21 L ${26 + dx} 5`} fill="none" stroke={on ? '#FF8A5C' : '#8D96A0'} strokeWidth={3.6} strokeLinecap="round" strokeLinejoin="round" />
      ))}
    </svg>
  );
};

/** waveform of the recorded note: a bed of room noise and a spike for each drip */
const waveH = (i: number, spikes: number[]) => {
  const noise = 7 + 6 * Math.abs(Math.sin(i * 1.7) * Math.cos(i * 0.63));
  const spike = spikes.reduce((a, s) => a + (i >= s ? 58 * Math.exp(-(i - s) / 1.6) : 0), 0);
  return Math.min(70, noise + spike);
};

const VoiceBody: React.FC<{spikes: number[]; dur: string; progress?: number}> = ({spikes, dur}) => (
  <div style={{display: 'flex', alignItems: 'center', gap: 16, direction: 'ltr', padding: '6px 4px'}}>
    <svg width={46} height={46} viewBox="0 0 46 46" style={{flex: 'none'}}>
      <path d="M14 9 L37 23 L14 37 Z" fill="#F3F6FA" />
    </svg>
    <div style={{display: 'flex', alignItems: 'center', gap: 4, height: 72}}>
      {Array.from({length: 34}).map((_, i) => (
        <div key={i} style={{width: 6, height: waveH(i, spikes), borderRadius: 3, background: 'rgba(243,246,250,0.85)'}} />
      ))}
    </div>
    <div style={{fontFamily: FONT, fontSize: 30, fontWeight: 600, color: D.sub}}>{dur}</div>
  </div>
);

const Typing: React.FC<{f: number}> = ({f}) => (
  <div style={{display: 'flex', gap: 10, padding: '10px 6px'}}>
    {[0, 1, 2].map((i) => (
      <div key={i} style={{width: 16, height: 16, borderRadius: 8, background: '#F3F6FA', opacity: 0.35 + 0.6 * Math.max(0, Math.sin((f / 4 - i * 0.8) % (Math.PI * 2)))}} />
    ))}
  </div>
);

const ChatStack: React.FC<{msgs: Msg[]; f: number; bottom: number}> = ({msgs, f, bottom}) => (
  <div dir="rtl" lang="ar" style={{position: 'absolute', left: 0, right: 0, bottom, display: 'flex', flexDirection: 'column', justifyContent: 'flex-end'}}>
    {msgs.map((m, i) => {
      const start = m.typing ? m.typing[0] : m.at;
      const p = springIn(f, start, 30, 200, 0.7);
      if (p <= 0) return null;
      const typingNow = m.typing && f < m.typing[1];
      const b = pop(f, typingNow ? start : m.at);
      if (m.chip)
        return (
          <div key={i} style={{display: 'flex', justifyContent: 'center', paddingTop: 10}}>
            <div style={{padding: '6px 22px', borderRadius: 14, background: 'rgba(255,255,255,0.12)', fontFamily: FONT, fontWeight: 600, fontSize: 28, color: D.sub}}>{m.chip}</div>
          </div>
        );
      const est = typingNow ? 90 : m.est;
      return (
        <div key={i} style={{maxHeight: est * 1.15 * p + 1, overflow: p < 0.999 ? 'hidden' : 'visible', display: 'flex', justifyContent: m.side === 'out' ? 'flex-end' : 'flex-start', padding: '0 22px'}}>
          <div
            style={{
              marginTop: 16,
              maxWidth: 560,
              background: m.side === 'out' ? D.outB : D.inB,
              borderRadius: 28,
              borderTopLeftRadius: m.side === 'out' ? 8 : 28,
              borderTopRightRadius: m.side === 'in' ? 8 : 28,
              padding: m.photo ? '10px 10px 10px' : '14px 24px 8px',
              fontFamily: FONT,
              fontSize: 42,
              fontWeight: 600,
              lineHeight: 1.32,
              color: D.text,
              boxShadow: '0 6px 14px rgba(0,0,0,0.3)',
              scale: `${0.86 + 0.14 * Math.min(1, b)}`,
              transformOrigin: m.side === 'out' ? 'left bottom' : 'right bottom',
            }}
          >
            {typingNow ? (
              <Typing f={f} />
            ) : (
              <>
                {m.photo ? (
                  <div style={{borderRadius: 20, overflow: 'hidden', marginBottom: 6, width: 440, height: 330}}>
                    <PartPhoto w={440} h={330} />
                  </div>
                ) : null}
                {m.voice ? <VoiceBody spikes={m.voice.spikes} dur={m.voice.dur} /> : null}
                {m.text ? <div style={{padding: m.photo ? '0 14px' : 0, whiteSpace: 'pre-line'}}>{m.text}</div> : null}
                {m.side === 'out' ? (
                  <div style={{display: 'flex', justifyContent: 'flex-start', direction: 'ltr', height: 26, marginTop: 2}}>
                    <Ticks on={m.ticksAt !== undefined && f >= m.ticksAt} f={f} at={m.ticksAt} />
                  </div>
                ) : (
                  <div style={{height: 10}} />
                )}
              </>
            )}
          </div>
        </div>
      );
    })}
  </div>
);

const Header: React.FC = () => (
  <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: HEADER_H, background: C.navy, boxShadow: '0 4px 14px rgba(0,0,0,0.35)'}}>
    <div dir="rtl" lang="ar" style={{position: 'absolute', top: 38, right: 28, left: 28, display: 'flex', alignItems: 'center', gap: 20}}>
      <div style={{width: 80, height: 80, borderRadius: 40, background: '#FFFFFF', display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none'}}>
        <Img src={staticFile('brand/towering-monogram-color.png')} style={{height: 58}} />
      </div>
      <div style={{fontFamily: FONT, color: '#FFFFFF', lineHeight: 1.2}}>
        <div style={{fontSize: 38, fontWeight: 700}}>تاورينج ستراكشر</div>
        <div style={{fontSize: 28, fontWeight: 500, opacity: 0.82}}>محادثة توضيحية</div>
      </div>
    </div>
  </div>
);

/** the compose bar; from `recAt` to `sendAt` it is the voice recorder with a live waveform */
const Compose: React.FC<{f: number; recAt: number; sendAt: number; spikes: number[]}> = ({f, recAt, sendAt, spikes}) => {
  const rec = f >= recAt && f < sendAt + 4;
  const recIn = springIn(f, recAt, 30, 200, 0.6) * (1 - lerp(f, [sendAt, sendAt + 4], [0, 1]));
  const held = rec ? 1.28 + 0.05 * Math.sin((f - recAt) / 3) : 1;
  const bars = rec ? Math.max(0, Math.floor((f - recAt) * 0.9)) : 0;
  const spikeIdx = spikes.map((s) => Math.round((s - recAt) * 0.9));
  const t = Math.max(0, f - recAt) / 30;
  const pulses = spikes.filter((s) => f >= s && f < s + 18);
  return (
    <div style={{position: 'absolute', left: 18, right: 18, bottom: 18, height: 96, display: 'flex', alignItems: 'center', gap: 16, direction: 'ltr'}}>
      <div style={{position: 'relative', width: 90, height: 90, flex: 'none'}}>
        {pulses.map((s) => {
          const a = (f - s) / 18;
          return <div key={s} style={{position: 'absolute', left: 45 - 45 * (1 + a * 1.6), top: 45 - 45 * (1 + a * 1.6), width: 90 * (1 + a * 1.6), height: 90 * (1 + a * 1.6), borderRadius: '50%', border: `4px solid rgba(255,190,160,${0.8 * (1 - a)})`}} />;
        })}
        <div style={{position: 'absolute', inset: 0, borderRadius: 45, background: C.orange, display: 'flex', alignItems: 'center', justifyContent: 'center', scale: `${held}`, boxShadow: rec ? '0 0 0 10px rgba(219,82,36,0.25)' : 'none'}}>
          {rec || f < recAt ? (
            <svg width={40} height={46} viewBox="0 0 40 46">
              <rect x={12} y={2} width={16} height={28} rx={8} fill="#FFFFFF" />
              <path d="M5 22 C5 32 12 37 20 37 C28 37 35 32 35 22" fill="none" stroke="#FFFFFF" strokeWidth={4} strokeLinecap="round" />
              <path d="M20 37 V44" stroke="#FFFFFF" strokeWidth={4} strokeLinecap="round" />
            </svg>
          ) : (
            <svg width={40} height={40} viewBox="0 0 46 46">
              <path d="M6 22 L 40 8 L 28 40 L 22 26 Z" fill="#FFFFFF" />
            </svg>
          )}
        </div>
      </div>
      <div style={{position: 'relative', flex: 1, height: 84, borderRadius: 42, background: D.bar, overflow: 'hidden'}}>
        <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'flex-end', paddingRight: 24, opacity: 1 - recIn}}>
          <svg width={44} height={36} viewBox="0 0 44 36">
            <path d="M4 10 h9 l4 -5 h10 l4 5 h9 v22 h-36 z" fill="none" stroke="#8D96A0" strokeWidth={3.2} strokeLinejoin="round" />
            <circle cx={22} cy={20} r={7} fill="none" stroke="#8D96A0" strokeWidth={3.2} />
          </svg>
        </div>
        {rec ? (
          <div style={{position: 'absolute', inset: 0, opacity: recIn, display: 'flex', alignItems: 'center', padding: '0 22px', gap: 14}}>
            <div style={{display: 'flex', alignItems: 'center', gap: 3, flex: 1, height: 70, overflow: 'hidden'}}>
              {Array.from({length: Math.min(bars, 56)}).map((_, i) => {
                const idx = Math.max(0, bars - 56) + i;
                const h = waveH(idx, spikeIdx);
                const isSpike = spikeIdx.some((s) => idx >= s && idx < s + 3);
                return <div key={idx} style={{width: 5, height: h, borderRadius: 3, flex: 'none', background: isSpike ? '#FF8A5C' : 'rgba(243,246,250,0.8)'}} />;
              })}
            </div>
            <div style={{width: 16, height: 16, borderRadius: 8, background: '#FF4D3A', opacity: 0.5 + 0.5 * Math.sin(f / 4)}} />
            <div style={{fontFamily: FONT, fontSize: 32, fontWeight: 600, color: '#F3F6FA'}}>{`0:0${Math.floor(t)}`}</div>
          </div>
        ) : null}
      </div>
    </div>
  );
};

/** tapping the photo: it opens full width under the header, with a slow push-in, then closes */
const Viewer: React.FC<{f: number; open: number; close: number}> = ({f, open, close}) => {
  if (f < open || f >= close + 6) return null;
  const o = lerp(f, [open, open + 6], [0, 1]) * lerp(f, [close, close + 6], [1, 0]);
  const sc = lerp(f, [open, open + 7], [0.62, 1], (t) => 1 - (1 - t) * (1 - t)) * (1 + 0.07 * lerp(f, [open + 7, close], [0, 1]));
  const pw = SW;
  const ph = Math.round((pw * 315) / 420);
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: HEADER_H, bottom: 0, background: `rgba(3,7,14,${0.94 * o})`}}>
      <div style={{position: 'absolute', left: 0, top: (SH - HEADER_H - ph) / 2 - 20, width: pw, height: ph, overflow: 'hidden', opacity: Math.min(1, o * 1.3)}}>
        <div style={{width: pw, height: ph, scale: `${sc}`}}>
          <PartPhoto w={pw} h={ph} />
        </div>
      </div>
    </div>
  );
};

export const Phone06: React.FC<{f: number; msgs: Msg[]; recAt: number; sendAt: number; spikes: number[]; viewer: [number, number]}> = ({f, msgs, recAt, sendAt, spikes, viewer}) => (
  <div
    style={{
      position: 'absolute',
      left: PH.x,
      top: PH.y,
      width: PH.w,
      height: PH.h,
      borderRadius: PH.r,
      background: 'linear-gradient(135deg, #2A2F36 0%, #12161B 60%, #2B3138 100%)',
      boxShadow: '0 40px 90px rgba(0,0,0,0.6), inset 0 0 0 2px #444C55',
    }}
  >
    <div style={{position: 'absolute', left: PH.bezel, top: PH.bezel, width: SW, height: SH, borderRadius: PH.r - PH.bezel, overflow: 'hidden', background: D.bg}}>
      {/* faint chat wallpaper */}
      <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(120% 80% at 70% 10%, rgba(159,182,217,0.10), rgba(0,0,0,0) 60%)'}} />
      <ChatStack msgs={msgs} f={f} bottom={128} />
      <Compose f={f} recAt={recAt} sendAt={sendAt} spikes={spikes} />
      <Viewer f={f} open={viewer[0]} close={viewer[1]} />
      <Header />
      <div style={{position: 'absolute', left: SW / 2 - 64, top: 12, width: 128, height: 34, borderRadius: 18, background: '#0B0D10'}} />
      <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(115deg, rgba(255,255,255,0.07) 0%, rgba(255,255,255,0) 30%)', pointerEvents: 'none'}} />
    </div>
  </div>
);
