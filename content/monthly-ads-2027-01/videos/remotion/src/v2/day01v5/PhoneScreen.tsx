import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {C, FONT} from '../../lib/brand';
import {lerp, pop, springIn} from '../lib/motion';

/*
 * L3 + L4 in one phone screen (screen only, no drawn hand; labelled «محادثة توضيحية» in the header):
 *   chat:   opens already a few bubbles in (illustrative: the customer's district and «أرسلت لكم الصور»), then
 *           the list goes out, the reply confirms it, the technician sends a real photo of a part with a
 *           question, the customer answers «موافق» (the written approval);
 *   camera: the screen turns into the phone camera on a real wall-split AC in its wash bag (home47 H09), the
 *           shutter fires;
 *   send:   back in the chat, the photo flies in as the customer's message, its ticks turn orange.
 * All frames are absolute film frames (pass `f` = film frame).
 */

export const PH = {x: 130, y: 400, w: 800, h: 1080, r: 64, bezel: 14};
const SW = PH.w - PH.bezel * 2; // screen width 772
const SH = PH.h - PH.bezel * 2; // screen height 1052
const HEADER_H = 150;

export type Bubble = {
  at: number;
  side: 'out' | 'in'; // out = the customer (phone owner): left in an Arabic chat UI
  text?: string;
  photo?: {src: string; w: number; h: number};
  est: number;
  ticksAt?: number;
  /** photo arrives from the camera thumbnail instead of popping */
  flyIn?: boolean;
  /** a centred date chip in the thread instead of a bubble */
  chip?: string;
};

const Ticks: React.FC<{on: boolean; f: number; at?: number}> = ({on, f, at}) => {
  const s = at !== undefined && f >= at ? 1 + 0.35 * Math.max(0, Math.sin(Math.min(1, (f - at) / 8) * Math.PI)) : 1;
  return (
    <svg width={44} height={24} viewBox="0 0 46 26" style={{flex: 'none', scale: `${s}`}}>
      {[0, 13].map((dx) => (
        <path key={dx} d={`M${4 + dx} 14 L ${11 + dx} 21 L ${26 + dx} 5`} fill="none" stroke={on ? C.orange : '#8D96A0'} strokeWidth={3.6} strokeLinecap="round" strokeLinejoin="round" />
      ))}
    </svg>
  );
};

const ChatHeader: React.FC = () => (
  <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: HEADER_H, background: C.navy}}>
    <div dir="rtl" lang="ar" style={{position: 'absolute', top: 40, right: 28, left: 28, display: 'flex', alignItems: 'center', gap: 20}}>
      <div style={{width: 84, height: 84, borderRadius: 42, background: '#FFFFFF', display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none'}}>
        <Img src={staticFile('brand/towering-monogram-color.png')} style={{height: 62}} />
      </div>
      <div style={{fontFamily: FONT, color: '#FFFFFF', lineHeight: 1.2}}>
        <div style={{fontSize: 40, fontWeight: 700}}>تاورينج ستراكشر</div>
        <div style={{fontSize: 28, fontWeight: 500, opacity: 0.82}}>محادثة توضيحية</div>
      </div>
    </div>
  </div>
);

const ChatStack: React.FC<{msgs: Bubble[]; f: number; bottom: number}> = ({msgs, f, bottom}) => (
  <div dir="rtl" lang="ar" style={{position: 'absolute', left: 0, right: 0, bottom, display: 'flex', flexDirection: 'column', justifyContent: 'flex-end'}}>
    {msgs.map((m, i) => {
      const p = springIn(f, m.at, 30, 200, 0.7);
      if (p <= 0) return null;
      const b = m.flyIn ? 1 : pop(f, m.at);
      if (m.chip)
        return (
          <div key={i} style={{display: 'flex', justifyContent: 'center', paddingTop: 8}}>
            <div style={{padding: '6px 22px', borderRadius: 14, background: 'rgba(255,255,255,0.85)', fontFamily: FONT, fontWeight: 600, fontSize: 28, color: C.muted}}>{m.chip}</div>
          </div>
        );
      return (
        <div key={i} style={{maxHeight: m.est * 1.15 * p + 1, overflow: p < 0.999 ? 'hidden' : 'visible', display: 'flex', justifyContent: m.side === 'out' ? 'flex-end' : 'flex-start', padding: '0 24px'}}>
          <div
            style={{
              marginTop: 18,
              maxWidth: 520,
              background: m.side === 'out' ? '#FCE3D6' : '#FFFFFF',
              borderRadius: 28,
              borderTopLeftRadius: m.side === 'out' ? 8 : 28,
              borderTopRightRadius: m.side === 'in' ? 8 : 28,
              padding: m.photo ? '10px 10px 12px' : '14px 24px 10px',
              fontFamily: FONT,
              fontSize: 44,
              fontWeight: 600,
              lineHeight: 1.32,
              color: C.ink,
              boxShadow: '0 4px 10px rgba(60,40,20,0.12)',
              scale: `${0.86 + 0.14 * Math.min(1, b)}`,
              transformOrigin: m.side === 'out' ? 'left bottom' : 'right bottom',
            }}
          >
            {m.photo ? (
              <div style={{borderRadius: 20, overflow: 'hidden', marginBottom: m.text ? 8 : 0, width: m.photo.w, height: m.photo.h, opacity: m.flyIn ? lerp(f, [m.at + 6, m.at + 8], [0, 1]) : 1}}>
                <Img src={staticFile(m.photo.src)} style={{width: m.photo.w, height: m.photo.h, objectFit: 'cover', filter: 'contrast(1.04) saturate(1.03) sepia(0.05)'}} />
              </div>
            ) : null}
            {m.text ? <div style={{padding: m.photo ? '0 12px' : 0, whiteSpace: 'pre-line'}}>{m.text}</div> : null}
            <div style={{display: 'flex', justifyContent: 'flex-start', alignItems: 'center', gap: 10, marginTop: 2, direction: 'ltr', paddingLeft: m.photo ? 8 : 0, height: 28}}>
              {m.side === 'out' ? <Ticks on={m.ticksAt !== undefined && f >= m.ticksAt} f={f} at={m.ticksAt} /> : null}
            </div>
          </div>
        </div>
      );
    })}
  </div>
);

const ComposeBar: React.FC = () => (
  <div style={{position: 'absolute', left: 18, right: 18, bottom: 18, height: 92, display: 'flex', alignItems: 'center', gap: 14, direction: 'ltr'}}>
    <div style={{width: 86, height: 86, borderRadius: 43, background: C.orange, flex: 'none', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
      <svg width={40} height={40} viewBox="0 0 46 46">
        <path d="M6 22 L 40 8 L 28 40 L 22 26 Z" fill="#FFFFFF" />
      </svg>
    </div>
    <div style={{flex: 1, height: 80, borderRadius: 40, background: '#FFFFFF', boxShadow: '0 2px 6px rgba(60,40,20,0.1)', display: 'flex', alignItems: 'center', justifyContent: 'flex-end', paddingRight: 22}}>
      {/* camera glyph in the compose bar: where the camera opens from */}
      <svg width={44} height={36} viewBox="0 0 44 36">
        <path d="M4 10 h9 l4 -5 h10 l4 5 h9 v22 h-36 z" fill="none" stroke="#8D96A0" strokeWidth={3.2} strokeLinejoin="round" />
        <circle cx={22} cy={20} r={7} fill="none" stroke="#8D96A0" strokeWidth={3.2} />
      </svg>
    </div>
  </div>
);

/** Phone camera viewfinder framing a real still (`photo`); shutter fires at `shutter`. */
const Camera: React.FC<{f: number; open: number; shutter: number; photo: string}> = ({f, open, shutter, photo}) => {
  const t = f - open;
  const drift = {x: Math.sin(t / 11) * 5, y: Math.cos(t / 14) * 4};
  const zoom = lerp(f, [open, shutter], [1.12, 1.04]);
  const press = shutter <= f && f < shutter + 6 ? 1 - 0.14 * Math.sin(((f - shutter) / 6) * Math.PI) : 1;
  const flash = lerp(f, [shutter, shutter + 1, shutter + 5], [0, 0.85, 0]);
  const frozen = f >= shutter;
  const vfH = SH - 250; // viewfinder area
  const thumbIn = springIn(f, shutter + 3, 30, 200, 0.6);
  const focusRing = lerp(f, [open + 3, open + 9], [1.3, 1]);
  const focusOp = lerp(f, [open + 3, open + 6, shutter - 2, shutter], [0, 1, 1, 0]);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: 96, height: vfH, overflow: 'hidden'}}>
        <Img
          src={staticFile(photo)}
          style={{
            position: 'absolute',
            left: -20,
            top: -20,
            width: SW + 40,
            height: vfH + 40,
            objectFit: 'cover',
            transform: frozen ? `scale(${lerp(shutter, [open, shutter], [1.12, 1.04])})` : `translate(${drift.x}px, ${drift.y}px) scale(${zoom})`,
            filter: 'contrast(1.04) saturate(1.03) sepia(0.05)',
          }}
        />
        {/* grid lines */}
        {[1, 2].map((k) => (
          <React.Fragment key={k}>
            <div style={{position: 'absolute', left: (SW * k) / 3, top: 0, bottom: 0, width: 1.5, background: 'rgba(255,255,255,0.35)'}} />
            <div style={{position: 'absolute', top: (vfH * k) / 3, left: 0, right: 0, height: 1.5, background: 'rgba(255,255,255,0.35)'}} />
          </React.Fragment>
        ))}
        {/* focus square on the AC coil */}
        <div style={{position: 'absolute', left: 236, top: 236, width: 170, height: 170, border: '3px solid #FFD24A', borderRadius: 6, opacity: focusOp, scale: `${focusRing}`}} />
        <AbsoluteFill style={{background: '#FFFFFF', opacity: flash}} />
      </div>
      {/* top bar */}
      <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 96, display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '20px 40px 0'}}>
        <svg width={30} height={40} viewBox="0 0 30 40">
          <path d="M18 2 L4 22 h10 l-3 16 l15 -22 h-10 z" fill="none" stroke="#FFFFFF" strokeWidth={2.6} strokeLinejoin="round" />
        </svg>
        <div style={{fontFamily: FONT, fontWeight: 600, fontSize: 26, color: '#FFD24A'}}>صورة</div>
      </div>
      {/* bottom bar: thumbnail, shutter */}
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: SH - 96 - vfH, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <div style={{width: 118, height: 118, borderRadius: 59, border: '6px solid #FFFFFF', display: 'flex', alignItems: 'center', justifyContent: 'center', scale: `${press}`}}>
          <div style={{width: 92, height: 92, borderRadius: 46, background: '#FFFFFF'}} />
        </div>
        <div style={{position: 'absolute', left: 52, width: 84, height: 84, borderRadius: 12, overflow: 'hidden', border: '2px solid rgba(255,255,255,0.8)', opacity: thumbIn, scale: `${0.6 + 0.4 * thumbIn}`}}>
          <Img src={staticFile(photo)} style={{width: 84, height: 84, objectFit: 'cover'}} />
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const PhoneScreen: React.FC<{
  msgs: Bubble[];
  cameraOpen: number;
  shutter: number;
  backToChat: number;
}> = ({msgs, cameraOpen, shutter, backToChat}) => {
  const f = useCurrentFrame();
  const camIn = lerp(f, [cameraOpen, cameraOpen + 5], [0, 1]);
  const camOut = lerp(f, [backToChat, backToChat + 5], [0, 1]);
  const showCam = f >= cameraOpen && f < backToChat + 5;
  // the photo leaving the camera: from the thumbnail (bottom-left) up into its bubble (bottom-left of chat)
  const fly = springIn(f, backToChat, 30, 200, 0.55);
  const flyOn = f >= backToChat && f < backToChat + 9;
  // the sent photo: the camera frames it, and its bubble is where the flying photo lands
  const sent = msgs.find((m) => m.flyIn && m.photo)?.photo ?? {src: '', w: 300, h: 360};
  return (
    <div
      style={{
        position: 'absolute',
        left: PH.x,
        top: PH.y,
        width: PH.w,
        height: PH.h,
        borderRadius: PH.r,
        background: 'linear-gradient(135deg, #2A2F36 0%, #12161B 60%, #2B3138 100%)',
        boxShadow: '0 40px 90px rgba(0,0,0,0.5), inset 0 0 0 2px #444C55',
      }}
    >
      <div style={{position: 'absolute', left: PH.bezel, top: PH.bezel, width: SW, height: SH, borderRadius: PH.r - PH.bezel, overflow: 'hidden', background: '#EFE6D8'}}>
        <ChatStack msgs={msgs} f={f} bottom={124} />
        <ComposeBar />
        <ChatHeader />
        {showCam ? (
          <AbsoluteFill style={{opacity: camIn * (1 - camOut), scale: `${1 + 0.04 * (1 - camIn)}`}}>
            <Camera f={f} open={cameraOpen} shutter={shutter} photo={sent.src} />
          </AbsoluteFill>
        ) : null}
        {flyOn ? (
          <div
            style={{
              position: 'absolute',
              left: lerp(fly, [0, 1], [66, 34]),
              top: lerp(fly, [0, 1], [SH - 132, SH - 124 - 42 - sent.h]),
              width: lerp(fly, [0, 1], [84, sent.w]),
              height: lerp(fly, [0, 1], [84, sent.h]),
              borderRadius: 18,
              overflow: 'hidden',
              boxShadow: '0 12px 30px rgba(0,0,0,0.35)',
            }}
          >
            <Img src={staticFile(sent.src)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
          </div>
        ) : null}
        <div style={{position: 'absolute', left: SW / 2 - 64, top: 14, width: 128, height: 34, borderRadius: 18, background: '#0B0D10'}} />
        <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(115deg, rgba(255,255,255,0.08) 0%, rgba(255,255,255,0) 30%)', pointerEvents: 'none'}} />
      </div>
    </div>
  );
};
