import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {FONT} from '../../lib/brand';
import {lerp} from '../lib/motion';
import {Grain} from '../lib/fx';

/*
 * S1 in Day 01 v4: the REAL kitchen mixer (site32 S03, src 12.43 s; crop 450x800 at (540, 0) of the
 * 1080x1920 original, upscaled to 1080x1920 with lanczos; no person in frame) with the «بعدين» note stuck
 * on its neck. Slow push-in on the spout, a gentle depth of field (sharp band on the mixer, the cabinets
 * and counter soft) whose soft layer moves a touch less than the sharp one, a subtle warm grade.
 * Nothing is drawn onto the fixture: no water drop. The drip is heard only (sound cues in Day01v4).
 * Frame 0 = the shot's first frame. `flapAt` = the frame the note's corner lifts («بعدين»).
 */

const SRC = 'v2/day-01/v4/macro-mixer.jpg';
// push-in centre: the spout (screen px of the prepared 1080x1920 still)
const ORIGIN = {x: 400, y: 1090};
// the note on the descending neck of the gooseneck
const NOTE = {x: 682, y: 1062, s: 160};
const WARM = 'brightness(0.97) contrast(1.06) saturate(1.06) sepia(0.12)';
// sharp band around the mixer; outside it the soft layer shows
const SHARP_MASK = 'radial-gradient(62% 40% at 46% 66%, #000 0%, #000 70%, transparent 100%)';

/** «بعدين» paper note on the mixer neck: its lower corner curls up once on «بعدين». Same look as v4's drawn note. */
const NeckNote: React.FC<{f: number; flapAt: number}> = ({f, flapAt}) => {
  const t = f - flapAt;
  const flap = t < 0 ? 0 : Math.sin(Math.min(1, t / 10) * Math.PI) * Math.exp(-t / 14);
  const s = NOTE.s;
  const curl = 26 + 62 * flap;
  const pad = 40;
  return (
    <svg
      width={s + pad * 2}
      height={s + pad * 2}
      viewBox={`${-pad} ${-pad} ${s + pad * 2} ${s + pad * 2}`}
      style={{position: 'absolute', left: NOTE.x - s / 2 - pad, top: NOTE.y - pad, overflow: 'visible', rotate: `${6 - 6 * flap}deg`, transformOrigin: `${pad + s / 2}px ${pad}px`}}
    >
      <defs>
        <linearGradient id="neckNoteShade" x1="0" y1="0" x2="1" y2="0">
          {/* wrapped over a round neck: the paper turns away at both sides */}
          <stop offset="0" stopColor="#B9471A" />
          <stop offset="0.22" stopColor="#E2622C" />
          <stop offset="0.5" stopColor="#F07D45" />
          <stop offset="0.78" stopColor="#E2622C" />
          <stop offset="1" stopColor="#B04318" />
        </linearGradient>
        <filter id="neckNoteSoft" x="-30%" y="-30%" width="160%" height="160%">
          <feGaussianBlur stdDeviation="11" />
        </filter>
      </defs>
      {/* the note stands off the wall on the neck: a soft, offset shadow on the marble */}
      <path d={`M -14 22 H ${s - 10} V ${s + 26} H ${curl - 14} L -14 ${s - curl + 26} Z`} fill="#3A2A1C" opacity={0.3} filter="url(#neckNoteSoft)" />
      <path d={`M 0 0 H ${s} V ${s} H ${curl} L 0 ${s - curl} Z`} fill="url(#neckNoteShade)" />
      {/* adhesive band */}
      <rect x={0} y={0} width={s} height={24} fill="#000" opacity={0.08} />
      {/* curled corner underside */}
      <path d={`M 0 ${s - curl} L ${curl} ${s} Q ${curl * 0.2} ${s - curl * 0.15} 0 ${s - curl} Z`} fill="#F6B38C" />
      <text x={s / 2 + 4} y={s / 2 + 18} textAnchor="middle" direction="rtl" fontFamily={FONT} fontWeight={700} fontSize={48} fill="#2A140A" opacity={0.92} transform={`rotate(-4 ${s / 2} ${s / 2})`}>
        بعدين
      </text>
      {/* the room light across the paper */}
      <rect x={0} y={28} width={s} height={20} fill="#FFFFFF" opacity={0.1} />
    </svg>
  );
};

export const MixerMacro: React.FC<{flapAt: number; dur: number}> = ({flapAt, dur}) => {
  const f = useCurrentFrame();
  const k = lerp(f, [0, dur], [0, 1]);
  const ease = k * (1.3 - 0.3 * k); // slow push, easing out a little
  const sharpScale = 1.02 + 0.085 * ease;
  const softScale = 1.03 + 0.06 * ease; // the soft background moves less: a little parallax
  const driftX = lerp(f, [0, dur], [6, -8]);
  const driftY = lerp(f, [0, dur], [-4, 10]) + Math.sin(f / 13) * 0.8;
  const focusIn = lerp(f, [0, 9], [3, 0]); // a quick focus settle on the cut
  const layer = (scale: number, extra: string, mask?: string): React.CSSProperties => ({
    position: 'absolute',
    inset: 0,
    transform: `translate(${driftX}px, ${driftY}px) scale(${scale})`,
    transformOrigin: `${ORIGIN.x}px ${ORIGIN.y}px`,
    filter: extra,
    WebkitMaskImage: mask,
    maskImage: mask,
  });
  return (
    <AbsoluteFill style={{background: '#0B0C0E', overflow: 'hidden'}}>
      {/* soft layer: the whole frame out of focus */}
      <AbsoluteFill style={layer(softScale, `${WARM} blur(${3.5 + focusIn}px)`)}>
        <Img src={staticFile(SRC)} style={{width: 1080, height: 1920}} />
      </AbsoluteFill>
      {/* sharp layer: the mixer and the note on it */}
      <AbsoluteFill style={layer(sharpScale, `${WARM} blur(${focusIn}px)`, SHARP_MASK)}>
        <Img src={staticFile(SRC)} style={{width: 1080, height: 1920}} />
        <NeckNote f={f} flapAt={flapAt} />
      </AbsoluteFill>
      {/* warm room light from the upper right, and a vignette */}
      <AbsoluteFill style={{pointerEvents: 'none', background: 'radial-gradient(70% 45% at 88% 8%, rgba(242,166,90,0.16) 0%, rgba(242,166,90,0) 100%)', mixBlendMode: 'soft-light'}} />
      <AbsoluteFill style={{pointerEvents: 'none', background: 'radial-gradient(120% 85% at 45% 55%, rgba(0,0,0,0) 52%, rgba(0,0,0,0.42) 100%)'}} />
      <Grain opacity={0.06} />
    </AbsoluteFill>
  );
};
