import React from 'react';
import {Img, staticFile} from 'remotion';
import {C, FONT} from '../../lib/brand';
import {lerp, pop, springIn} from '../lib/motion';
import {PartPhoto} from './PartPhoto';

/*
 * Two phones, both in the phone's night theme and both with real phone proportions (about 1 : 2.1):
 *   ChatPhone (L3-L4, screen only): the technician's photo of the worn cartridge arrives, opens full
 *     width for a look, the customer types and «موافق» goes out. Header says «محادثة توضيحية».
 *   CtaPhone (L5): held in a hand, seen close: the thumb holds the mic, the live waveform spikes on the
 *     drips, the voice note goes out and the reply asks for the time that suits the customer.
 * All frames passed in are absolute film frames. `k` scales type and chrome with the phone's width.
 */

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

const Ticks: React.FC<{on: boolean; f: number; at?: number; k: number}> = ({on, f, at, k}) => {
  const s = at !== undefined && f >= at ? 1 + 0.35 * Math.max(0, Math.sin(Math.min(1, (f - at) / 8) * Math.PI)) : 1;
  return (
    <svg width={40 * k} height={22 * k} viewBox="0 0 46 26" style={{flex: 'none', scale: `${s}`}}>
      {[0, 13].map((dx) => (
        <path key={dx} d={`M${4 + dx} 14 L ${11 + dx} 21 L ${26 + dx} 5`} fill="none" stroke={on ? '#FF8A5C' : '#8D96A0'} strokeWidth={3.6} strokeLinecap="round" strokeLinejoin="round" />
      ))}
    </svg>
  );
};

/** waveform of the recorded note: a bed of room noise and a spike for each drip */
export const waveH = (i: number, spikes: number[], k = 1) => {
  const noise = 6 + 5 * Math.abs(Math.sin(i * 1.7) * Math.cos(i * 0.63));
  const spike = spikes.reduce((a, s) => a + (i >= s ? 50 * Math.exp(-(i - s) / 1.6) : 0), 0);
  return Math.min(60, noise + spike) * k;
};

export const VoiceBody: React.FC<{spikes: number[]; dur: string; k: number; bars?: number; hot?: boolean}> = ({spikes, dur, k, bars = 30, hot}) => (
  <div style={{display: 'flex', alignItems: 'center', gap: 14 * k, direction: 'ltr', padding: `${6 * k}px ${4 * k}px`}}>
    <svg width={40 * k} height={40 * k} viewBox="0 0 46 46" style={{flex: 'none'}}>
      <path d="M14 9 L37 23 L14 37 Z" fill="#F3F6FA" />
    </svg>
    <div style={{display: 'flex', alignItems: 'center', gap: 4 * k, height: 64 * k}}>
      {Array.from({length: bars}).map((_, i) => {
        const sp = spikes.some((s) => i >= s && i < s + 3);
        return <div key={i} style={{width: 5 * k, height: waveH(i, spikes, k), borderRadius: 3 * k, background: hot && sp ? '#FF9A70' : 'rgba(243,246,250,0.85)'}} />;
      })}
    </div>
    <div style={{fontFamily: FONT, fontSize: 28 * k, fontWeight: 600, color: D.sub}}>{dur}</div>
  </div>
);

const Typing: React.FC<{f: number; k: number}> = ({f, k}) => (
  <div style={{display: 'flex', gap: 9 * k, padding: `${10 * k}px ${6 * k}px`}}>
    {[0, 1, 2].map((i) => (
      <div key={i} style={{width: 14 * k, height: 14 * k, borderRadius: 7 * k, background: '#F3F6FA', opacity: 0.35 + 0.6 * Math.max(0, Math.sin((f / 4 - i * 0.8) % (Math.PI * 2)))}} />
    ))}
  </div>
);

const ChatStack: React.FC<{msgs: Msg[]; f: number; bottom: number; k: number; photoW: number}> = ({msgs, f, bottom, k, photoW}) => (
  <div dir="rtl" lang="ar" style={{position: 'absolute', left: 0, right: 0, bottom, display: 'flex', flexDirection: 'column', justifyContent: 'flex-end'}}>
    {msgs.map((m, i) => {
      const start = m.typing ? m.typing[0] : m.at;
      const p = springIn(f, start, 30, 200, 0.7);
      if (p <= 0) return null;
      const typingNow = m.typing && f < m.typing[1];
      const b = pop(f, typingNow ? start : m.at);
      if (m.chip)
        return (
          <div key={i} style={{display: 'flex', justifyContent: 'center', paddingTop: 10 * k}}>
            <div style={{padding: `${5 * k}px ${20 * k}px`, borderRadius: 14 * k, background: 'rgba(255,255,255,0.12)', fontFamily: FONT, fontWeight: 600, fontSize: 26 * k, color: D.sub}}>{m.chip}</div>
          </div>
        );
      const est = (typingNow ? 80 : m.est) * k;
      return (
        <div key={i} style={{maxHeight: est * 1.15 * p + 1, overflow: p < 0.999 ? 'hidden' : 'visible', display: 'flex', justifyContent: m.side === 'out' ? 'flex-end' : 'flex-start', padding: `0 ${18 * k}px`}}>
          <div
            style={{
              marginTop: 14 * k,
              maxWidth: photoW + 24 * k,
              background: m.side === 'out' ? D.outB : D.inB,
              borderRadius: 26 * k,
              borderTopLeftRadius: m.side === 'out' ? 8 * k : 26 * k,
              borderTopRightRadius: m.side === 'in' ? 8 * k : 26 * k,
              padding: m.photo ? `${9 * k}px` : `${12 * k}px ${22 * k}px ${7 * k}px`,
              fontFamily: FONT,
              fontSize: 38 * k,
              fontWeight: 600,
              lineHeight: 1.32,
              color: D.text,
              boxShadow: '0 6px 14px rgba(0,0,0,0.3)',
              scale: `${0.86 + 0.14 * Math.min(1, b)}`,
              transformOrigin: m.side === 'out' ? 'left bottom' : 'right bottom',
            }}
          >
            {typingNow ? (
              <Typing f={f} k={k} />
            ) : (
              <>
                {m.photo ? (
                  <div style={{borderRadius: 18 * k, overflow: 'hidden', marginBottom: 6 * k, width: photoW, height: (photoW * 315) / 420}}>
                    <PartPhoto w={photoW} h={(photoW * 315) / 420} />
                  </div>
                ) : null}
                {m.voice ? <VoiceBody spikes={m.voice.spikes} dur={m.voice.dur} k={k} hot /> : null}
                {m.text ? <div style={{padding: m.photo ? `0 ${12 * k}px` : 0, whiteSpace: 'pre-line'}}>{m.text}</div> : null}
                {m.side === 'out' ? (
                  <div style={{display: 'flex', justifyContent: 'flex-start', direction: 'ltr', height: 24 * k, marginTop: 2}}>
                    <Ticks on={m.ticksAt !== undefined && f >= m.ticksAt} f={f} at={m.ticksAt} k={k} />
                  </div>
                ) : (
                  <div style={{height: 8 * k}} />
                )}
              </>
            )}
          </div>
        </div>
      );
    })}
  </div>
);

const Header: React.FC<{k: number}> = ({k}) => (
  <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 150 * k, background: C.navy, boxShadow: '0 4px 14px rgba(0,0,0,0.35)'}}>
    <div dir="rtl" lang="ar" style={{position: 'absolute', top: 58 * k, right: 24 * k, left: 24 * k, display: 'flex', alignItems: 'center', gap: 18 * k}}>
      <div style={{width: 72 * k, height: 72 * k, borderRadius: 36 * k, background: '#FFFFFF', display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none'}}>
        <Img src={staticFile('brand/towering-monogram-color.png')} style={{height: 52 * k}} />
      </div>
      <div style={{fontFamily: FONT, color: '#FFFFFF', lineHeight: 1.2}}>
        <div style={{fontSize: 34 * k, fontWeight: 700}}>تاورينج ستراكشر</div>
        <div style={{fontSize: 26 * k, fontWeight: 500, opacity: 0.82}}>محادثة توضيحية</div>
      </div>
    </div>
  </div>
);

const StatusBar: React.FC<{k: number; time: string}> = ({k, time}) => (
  <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 50 * k, display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: `0 ${36 * k}px`, zIndex: 3, direction: 'ltr', fontFamily: FONT, fontWeight: 600, fontSize: 24 * k, color: '#FFFFFF'}}>
    <span>{time}</span>
    <svg width={64 * k} height={22 * k} viewBox="0 0 64 22">
      {[0, 1, 2, 3].map((i) => (
        <rect key={i} x={i * 7} y={14 - i * 4} width={5} height={6 + i * 4} rx={1} fill="#FFFFFF" />
      ))}
      <rect x={34} y={4} width={26} height={14} rx={3} fill="none" stroke="#FFFFFF" strokeWidth={2} />
      <rect x={37} y={7} width={15} height={8} rx={1.5} fill="#FFFFFF" />
    </svg>
  </div>
);

/** the compose bar; from `recAt` to `sendAt` it is the voice recorder with a live waveform */
const Compose: React.FC<{f: number; k: number; recAt?: number; sendAt?: number; spikes?: number[]}> = ({f, k, recAt = 1e9, sendAt = 1e9, spikes = []}) => {
  const rec = f >= recAt && f < sendAt + 4;
  const recIn = springIn(f, recAt, 30, 200, 0.6) * (1 - lerp(f, [sendAt, sendAt + 4], [0, 1]));
  const held = rec ? 1.25 + 0.04 * Math.sin((f - recAt) / 3) : 1;
  const bars = rec ? Math.max(0, Math.floor((f - recAt) * 0.9)) : 0;
  const spikeIdx = spikes.map((s) => Math.round((s - recAt) * 0.9));
  const t = Math.max(0, f - recAt) / 30;
  const mic = 84 * k;
  return (
    <div style={{position: 'absolute', left: 16 * k, right: 16 * k, bottom: 40 * k, height: 90 * k, display: 'flex', alignItems: 'center', gap: 14 * k, direction: 'ltr'}}>
      <div style={{position: 'relative', width: mic, height: mic, flex: 'none'}}>
        <div style={{position: 'absolute', inset: 0, borderRadius: mic / 2, background: C.orange, display: 'flex', alignItems: 'center', justifyContent: 'center', scale: `${held}`, boxShadow: rec ? `0 0 0 ${10 * k}px rgba(219,82,36,0.25)` : 'none'}}>
          {rec || f < recAt ? (
            <svg width={36 * k} height={42 * k} viewBox="0 0 40 46">
              <rect x={12} y={2} width={16} height={28} rx={8} fill="#FFFFFF" />
              <path d="M5 22 C5 32 12 37 20 37 C28 37 35 32 35 22" fill="none" stroke="#FFFFFF" strokeWidth={4} strokeLinecap="round" />
              <path d="M20 37 V44" stroke="#FFFFFF" strokeWidth={4} strokeLinecap="round" />
            </svg>
          ) : (
            <svg width={36 * k} height={36 * k} viewBox="0 0 46 46">
              <path d="M6 22 L 40 8 L 28 40 L 22 26 Z" fill="#FFFFFF" />
            </svg>
          )}
        </div>
      </div>
      <div style={{position: 'relative', flex: 1, height: 78 * k, borderRadius: 39 * k, background: D.bar, overflow: 'hidden'}}>
        <div dir="rtl" lang="ar" style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: `0 ${26 * k}px`, opacity: 1 - recIn, fontFamily: FONT, fontSize: 30 * k, color: '#7F8C9A'}}>
          <span>رسالة</span>
          <svg width={40 * k} height={32 * k} viewBox="0 0 44 36">
            <path d="M4 10 h9 l4 -5 h10 l4 5 h9 v22 h-36 z" fill="none" stroke="#8D96A0" strokeWidth={3.2} strokeLinejoin="round" />
            <circle cx={22} cy={20} r={7} fill="none" stroke="#8D96A0" strokeWidth={3.2} />
          </svg>
        </div>
        {rec ? (
          <div style={{position: 'absolute', inset: 0, opacity: recIn, display: 'flex', alignItems: 'center', padding: `0 ${20 * k}px`, gap: 12 * k}}>
            <div style={{display: 'flex', alignItems: 'center', gap: 3 * k, flex: 1, height: 64 * k, overflow: 'hidden'}}>
              {Array.from({length: Math.min(bars, 44)}).map((_, i) => {
                const idx = Math.max(0, bars - 44) + i;
                const h = waveH(idx, spikeIdx, k);
                const isSpike = spikeIdx.some((s) => idx >= s && idx < s + 3);
                return <div key={idx} style={{width: 5 * k, height: h, borderRadius: 3 * k, flex: 'none', background: isSpike ? '#FF8A5C' : 'rgba(243,246,250,0.8)'}} />;
              })}
            </div>
            <div style={{width: 14 * k, height: 14 * k, borderRadius: 7 * k, background: '#FF4D3A', opacity: 0.5 + 0.5 * Math.sin(f / 4)}} />
            <div style={{fontFamily: FONT, fontSize: 30 * k, fontWeight: 600, color: '#F3F6FA'}}>{`0:0${Math.floor(t)}`}</div>
          </div>
        ) : null}
      </div>
    </div>
  );
};

/** tapping the photo: it opens full width under the header, with a slow push-in, then closes */
const Viewer: React.FC<{f: number; open: number; close: number; sw: number; sh: number; k: number}> = ({f, open, close, sw, sh, k}) => {
  if (f < open || f >= close + 6) return null;
  const o = lerp(f, [open, open + 6], [0, 1]) * lerp(f, [close, close + 6], [1, 0]);
  const sc = lerp(f, [open, open + 7], [0.62, 1], (t) => 1 - (1 - t) * (1 - t)) * (1 + 0.08 * lerp(f, [open + 7, close], [0, 1]));
  const pw = sw;
  const ph = Math.round((pw * 315) / 420);
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: 0, bottom: 0, background: `rgba(3,7,14,${0.96 * o})`, zIndex: 2}}>
      <div style={{position: 'absolute', left: 0, top: (sh - ph) / 2, width: pw, height: ph, overflow: 'hidden', opacity: Math.min(1, o * 1.3)}}>
        <div style={{width: pw, height: ph, scale: `${sc}`}}>
          <PartPhoto w={pw} h={ph} />
        </div>
      </div>
      <div style={{position: 'absolute', left: 30 * k, top: 64 * k, fontFamily: FONT, fontSize: 34 * k, color: '#FFFFFF', opacity: o}}>✕</div>
    </div>
  );
};

/** phone shell: titanium edge, thin bezel, island; `children` are the screen */
const Shell: React.FC<{w: number; h: number; k: number; children: React.ReactNode}> = ({w, h, k, children}) => {
  const bez = 12 * k;
  const r = 78 * k;
  return (
    <div style={{position: 'absolute', inset: 0, width: w, height: h, borderRadius: r, background: 'linear-gradient(135deg, #4A515B 0%, #1B1F25 40%, #2A3038 70%, #59616B 100%)', boxShadow: `0 ${40 * k}px ${90 * k}px rgba(0,0,0,0.6), inset 0 0 0 ${2 * k}px #5A636E`}}>
      <div style={{position: 'absolute', left: bez, top: bez, width: w - 2 * bez, height: h - 2 * bez, borderRadius: r - bez, overflow: 'hidden', background: D.bg}}>
        <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(120% 80% at 70% 10%, rgba(159,182,217,0.10), rgba(0,0,0,0) 60%)'}} />
        {children}
        <div style={{position: 'absolute', left: (w - 2 * bez) / 2 - 62 * k, top: 14 * k, width: 124 * k, height: 34 * k, borderRadius: 18 * k, background: '#050608', zIndex: 4}} />
        <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(115deg, rgba(255,255,255,0.08) 0%, rgba(255,255,255,0) 28%)', pointerEvents: 'none', zIndex: 5}} />
      </div>
      {/* side buttons */}
      <div style={{position: 'absolute', right: -4 * k, top: 300 * k, width: 5 * k, height: 130 * k, borderRadius: 3 * k, background: '#3A414A'}} />
      <div style={{position: 'absolute', left: -4 * k, top: 260 * k, width: 5 * k, height: 80 * k, borderRadius: 3 * k, background: '#3A414A'}} />
    </div>
  );
};

/** L3-L4: screen only. Width w, height = 2.1 w. */
export const ChatPhone: React.FC<{f: number; msgs: Msg[]; viewer: [number, number]; w: number}> = ({f, msgs, viewer, w}) => {
  const k = w / 600;
  const h = Math.round(w * 2.1);
  const sw = w - 24 * k;
  const sh = h - 24 * k;
  return (
    <div style={{position: 'relative', width: w, height: h}}>
      <Shell w={w} h={h} k={k}>
        <ChatStack msgs={msgs} f={f} bottom={150 * k} k={k} photoW={sw - 90 * k} />
        <Compose f={f} k={k} />
        <Header k={k} />
        <StatusBar k={k} time="١١:٤٢" />
        <Viewer f={f} open={viewer[0]} close={viewer[1]} sw={sw} sh={sh} k={k} />
      </Shell>
    </div>
  );
};

/** L5: the same chat later, recorder in the compose bar (the hand is drawn by the caller over it) */
export const CtaPhone: React.FC<{f: number; msgs: Msg[]; w: number; recAt: number; sendAt: number; spikes: number[]}> = ({f, msgs, w, recAt, sendAt, spikes}) => {
  const k = w / 600;
  const h = Math.round(w * 2.1);
  return (
    <div style={{position: 'relative', width: w, height: h}}>
      <Shell w={w} h={h} k={k}>
        <ChatStack msgs={msgs} f={f} bottom={150 * k} k={k} photoW={w - 114 * k} />
        <Compose f={f} k={k} recAt={recAt} sendAt={sendAt} spikes={spikes} />
        <Header k={k} />
        <StatusBar k={k} time="٢:١٦" />
      </Shell>
    </div>
  );
};
