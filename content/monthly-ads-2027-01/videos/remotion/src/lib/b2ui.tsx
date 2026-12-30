import React from 'react';
import {useCurrentFrame} from 'remotion';
import {C, FONT} from './brand';
import {rise} from './anim';
import {Check} from './ui';

// Small shared pieces for the before-Ramadan films (days 22, 24, 27, 29).

/** «مثال توضيحي» tag pinned to the corner of a drawing. */
export const ArtTag: React.FC<{text?: string}> = ({text = 'مثال توضيحي'}) => (
  <div
    dir="rtl"
    style={{
      position: 'absolute',
      top: 18,
      right: 18,
      fontFamily: FONT,
      fontSize: 30,
      fontWeight: 600,
      color: C.white,
      background: 'rgba(12,36,64,0.78)',
      borderRadius: 999,
      padding: '6px 22px 9px',
    }}
  >
    {text}
  </div>
);

/** One white row with an orange check, sliding in at `start`. */
export const CheckRow: React.FC<{start: number; children: React.ReactNode; size?: number; icon?: React.ReactNode}> = ({start, children, size = 50, icon}) => {
  const frame = useCurrentFrame();
  const p = rise(frame, start, 12);
  return (
    <div
      dir="rtl"
      style={{
        display: 'flex',
        alignItems: 'center',
        gap: 22,
        background: C.white,
        borderRadius: 28,
        padding: '18px 26px 20px',
        opacity: p,
        translate: `${(1 - p) * -60}px 0px`,
        fontFamily: FONT,
        fontWeight: 700,
        fontSize: size,
        color: C.ink,
        lineHeight: 1.3,
      }}
    >
      {icon ?? <Check start={start + 6} size={60} />}
      <span>{children}</span>
    </div>
  );
};

/** Crops a square drawing to a photo-like thumbnail for a chat bubble. */
export const MiniFrame: React.FC<{w?: number; h?: number; children: React.ReactNode; shift?: number}> = ({w = 460, h = 260, shift = 0, children}) => (
  <div style={{width: w, height: h, overflow: 'hidden', borderRadius: 18, position: 'relative'}}>
    <div style={{position: 'absolute', left: 0, top: -shift}}>{children}</div>
  </div>
);
