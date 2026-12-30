import React from 'react';
import {C, FONT} from '../lib/brand';

// Day 20 drawings: a mixer under repair in three "photos" (before / during / after) and a gloved hand
// holding a phone camera. Drawn only: no faces, no house numbers, no real home.

export type Step = 'before' | 'during' | 'after';
export const STEP_LABEL: Record<Step, string> = {before: 'قبل', during: 'أثناء', after: 'بعد'};

/** The scene inside a photo, 420x300 viewBox. */
export const StepScene: React.FC<{step: Step; w?: number; t?: number}> = ({step, w = 420, t = 0}) => {
  const h = Math.round((w * 300) / 420);
  const drop = ((t % 30) / 30) * 70;
  return (
    <svg width={w} height={h} viewBox="0 0 420 300" style={{display: 'block'}}>
      <rect width={420} height={300} fill={step === 'after' ? '#EEF3F8' : '#E3E9EF'} />
      {/* tiles */}
      <g stroke="#CBD5DF" strokeWidth={3}>
        <line x1={0} y1={100} x2={420} y2={100} />
        <line x1={140} y1={0} x2={140} y2={210} />
        <line x1={280} y1={0} x2={280} y2={210} />
      </g>
      {/* basin */}
      <path d="M30 210 H390 Q380 290 210 290 Q40 290 30 210 Z" fill={C.white} stroke="#C9D4DF" strokeWidth={4} />
      {/* mixer body */}
      <rect x={230} y={110} width={120} height={56} rx={22} fill={C.navy} />
      <path d="M236 134 H140 Q112 134 112 162 V178" fill="none" stroke={C.navy} strokeWidth={26} strokeLinecap="round" />
      {step !== 'during' ? (
        <rect x={276} y={66} width={22} height={54} rx={11} fill={C.orange} transform="rotate(-12 287 112)" />
      ) : (
        <g>
          {/* lever off, cartridge lifted out, spanner */}
          <rect x={268} y={84} width={38} height={30} rx={6} fill="#9FB0C2" />
          <rect x={272} y={40} width={30} height={40} rx={6} fill="#C9D4DF" stroke={C.navy} strokeWidth={3} />
          <rect x={330} y={30} width={22} height={50} rx={11} fill={C.orange} transform="rotate(30 340 55)" />
          <g transform="rotate(-35 120 70)">
            <rect x={40} y={60} width={130} height={20} rx={10} fill="#8496AA" />
            <path d="M160 52 a22 22 0 1 0 22 36 l-12 -6 l0 -18 z" fill="#8496AA" />
          </g>
        </g>
      )}
      {step === 'before' ? (
        <path transform={`translate(112 ${186 + drop})`} d="M0 -12 C5 -4 8 1 8 5 A8 8 0 0 1 -8 5 C-8 1 -5 -4 0 -12 Z" fill="#6FA3D6" opacity={1 - drop / 90} />
      ) : null}
      {step === 'after' ? (
        <path transform="translate(70 60) scale(0.9)" d="M0 -30 L7 -7 L30 0 L7 7 L0 30 L-7 7 L-30 0 L-7 -7 Z" fill={C.orange} />
      ) : null}
    </svg>
  );
};

/** A white-bordered photo print with its step chip (قبل / أثناء / بعد). */
export const PhotoCard: React.FC<{step: Step; w?: number; t?: number; chip?: number}> = ({step, w = 720, t = 0, chip = 1}) => {
  const pad = Math.round(w * 0.035);
  return (
    <div style={{position: 'relative', background: C.white, padding: pad, paddingBottom: pad * 2.2, borderRadius: Math.round(w * 0.03), boxShadow: '0 24px 60px rgba(0,0,0,0.3)', width: w, boxSizing: 'border-box'}}>
      <div style={{borderRadius: Math.round(w * 0.02), overflow: 'hidden'}}>
        <StepScene step={step} w={w - 2 * pad} t={t} />
      </div>
      <div
        dir="rtl"
        style={{
          position: 'absolute',
          top: pad * 1.6,
          right: pad * 1.6,
          background: step === 'after' ? C.orange : C.navy,
          color: C.white,
          fontFamily: FONT,
          fontWeight: 700,
          fontSize: Math.max(26, Math.round(w * 0.07)),
          lineHeight: 1.25,
          borderRadius: 999,
          padding: `${Math.round(w * 0.008)}px ${Math.round(w * 0.04)}px ${Math.round(w * 0.014)}px`,
          opacity: chip,
          scale: `${0.7 + 0.3 * chip}`,
        }}
      >
        {STEP_LABEL[step]}
      </div>
    </div>
  );
};

/**
 * A gloved hand (no face, no person) holding a phone in camera mode, framing the "before" scene.
 * `flash` 0..1 whites out the screen for the shutter.
 */
export const CameraHand: React.FC<{width?: number; flash?: number; t?: number}> = ({width = 620, flash = 0, t = 0}) => {
  const sw = width * 0.78;
  return (
    <div style={{position: 'relative', width, height: width * 1.45}}>
      {/* phone */}
      <div
        style={{
          position: 'absolute',
          left: (width - sw) / 2 - 12,
          top: 0,
          width: sw + 24,
          height: sw * 1.62,
          background: C.deep,
          borderRadius: 60,
          padding: 12,
          boxSizing: 'border-box',
          boxShadow: '0 30px 80px rgba(0,0,0,0.35)',
          rotate: '-3deg',
        }}
      >
        <div style={{position: 'relative', width: '100%', height: '100%', borderRadius: 48, overflow: 'hidden', background: '#000'}}>
          <div style={{position: 'absolute', top: '16%', left: 0, right: 0}}>
            <StepScene step="before" w={sw} t={t} />
          </div>
          {/* viewfinder corners */}
          <svg width="100%" height="100%" viewBox="0 0 100 162" preserveAspectRatio="none" style={{position: 'absolute', inset: 0}}>
            <g fill="none" stroke={C.white} strokeWidth={1.2} strokeLinecap="round">
              <path d="M12 34 V28 H18 M82 28 H88 V34 M88 96 V102 H82 M18 102 H12 V96" />
            </g>
            <circle cx={50} cy={140} r={9} fill="none" stroke={C.white} strokeWidth={1.5} />
            <circle cx={50} cy={140} r={6.5} fill={C.white} />
          </svg>
          <div style={{position: 'absolute', inset: 0, background: C.white, opacity: flash}} />
        </div>
      </div>
      {/* gloved hand: sleeve + glove wrapping the lower phone */}
      <svg width={width} height={width * 1.45} viewBox="0 0 620 900" style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
        <path d="M360 900 L420 700 Q440 650 500 660 L620 700 L620 900 Z" fill={C.navy} />
        <path d="M430 690 Q470 600 560 610 L600 640 Q610 700 560 720 L470 740 Z" fill={C.orange} />
        <rect x={450} y={560} width={150} height={56} rx={28} fill={C.orange} transform="rotate(-18 520 590)" />
        <rect x={460} y={500} width={140} height={50} rx={25} fill="#C4471E" transform="rotate(-14 520 520)" />
      </svg>
    </div>
  );
};
