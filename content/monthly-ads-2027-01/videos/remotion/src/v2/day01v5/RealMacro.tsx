import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {C, FONT} from '../../lib/brand';
import {lerp} from '../lib/motion';
import {Grain} from '../lib/fx';

/*
 * S1 in Day 01 v5: the opening, frame 0 to the cut on «زيارة». The REAL kitchen mixer still (site32 S03,
 * src 12.43 s; crop 450x800 at (540, 0) of the 1080x1920 original, lanczos to 1080x1920; no person) with the
 * spray bottle that stood under the spout removed (`macro-mixer-clean.jpg`: the bottle area is filled with
 * the same backsplash marble and ledge from beside it, seamless-cloned, see README) and then kept under the
 * shallow-focus blur layer: only the mixer itself (`mixer-focus-mask.png`, its silhouette from the still) is
 * in the sharp layer.
 *
 * Moves from frame 0: a faster push-in on the spout (fast at the start, easing out), a rack-focus settle in
 * the first half second (wall sharp -> spout sharp, one small hunt), and a DRAWN water drop on the graphic
 * layer (flat, navy outline, white highlight: the same illustrated style as the «بعدين» note) that forms at
 * the spout tip and falls on each drip sound, with a small drawn splash ring on the ledge at the bottom of the
 * frame. The drop is an illustration on a real photo, so the shot carries «المشاهد توضيحية».
 *
 * Frame 0 = the film's frame 0. `flapAt` = the frame the note's corner lifts («بعدين»). `impacts` = the frames
 * the drops land (the drip sounds); a drop leaves the spout DROP_FALL frames before its impact. An impact at or
 * after `dur` is the cut: that drop is seen falling and the cut takes its landing.
 */

const SRC = 'v2/day-01/v5/macro-mixer-clean.jpg';
const MASK = 'v2/day-01/v5/mixer-focus-mask.png';
// push-in centre: the spout (px of the prepared 1080x1920 still)
const ORIGIN = {x: 400, y: 1090};
// where a drop hangs: the low edge of the spout opening, and where it lands: the ledge where the bottle stood
const TIP = {x: 404, y: 1094};
const LAND_Y = 1668;
// the note on the descending neck of the gooseneck
const NOTE = {x: 682, y: 1062, s: 160};
const WARM = 'brightness(0.97) contrast(1.06) saturate(1.06) sepia(0.12)';
export const DROP_FALL = 7; // frames from the spout to the ledge

/** «بعدين» paper note on the mixer neck: its lower corner curls up once on «بعدين». Same as v4. */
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
        <linearGradient id="neckNoteShade5" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#B9471A" />
          <stop offset="0.22" stopColor="#E2622C" />
          <stop offset="0.5" stopColor="#F07D45" />
          <stop offset="0.78" stopColor="#E2622C" />
          <stop offset="1" stopColor="#B04318" />
        </linearGradient>
        <filter id="neckNoteSoft5" x="-30%" y="-30%" width="160%" height="160%">
          <feGaussianBlur stdDeviation="11" />
        </filter>
      </defs>
      <path d={`M -14 22 H ${s - 10} V ${s + 26} H ${curl - 14} L -14 ${s - curl + 26} Z`} fill="#3A2A1C" opacity={0.3} filter="url(#neckNoteSoft5)" />
      <path d={`M 0 0 H ${s} V ${s} H ${curl} L 0 ${s - curl} Z`} fill="url(#neckNoteShade5)" />
      <rect x={0} y={0} width={s} height={24} fill="#000" opacity={0.08} />
      <path d={`M 0 ${s - curl} L ${curl} ${s} Q ${curl * 0.2} ${s - curl * 0.15} 0 ${s - curl} Z`} fill="#F6B38C" />
      <text x={s / 2 + 4} y={s / 2 + 18} textAnchor="middle" direction="rtl" fontFamily={FONT} fontWeight={700} fontSize={48} fill="#2A140A" opacity={0.92} transform={`rotate(-4 ${s / 2} ${s / 2})`}>
        بعدين
      </text>
      <rect x={0} y={28} width={s} height={20} fill="#FFFFFF" opacity={0.1} />
    </svg>
  );
};

// ---- the drawn drop -------------------------------------------------------------------------------
const DROP_FILL = '#8FD3F4';
const DROP_DEEP = '#4FA8DE';
const LINE = C.navy;

/** A flat drawn drop centred at (0,0) of its own group: round belly, pointed top. r = belly radius. */
const DropShape: React.FC<{r: number; sx: number; sy: number; id: string}> = ({r, sx, sy, id}) => {
  if (r <= 0.5) return null;
  // teardrop: point at (0,-2.1r), belly circle centre (0,0)
  const d = `M 0 ${-2.1 * r} C ${0.35 * r} ${-1.35 * r}, ${r} ${-0.75 * r}, ${r} 0 A ${r} ${r} 0 0 1 ${-r} 0 C ${-r} ${-0.75 * r}, ${-0.35 * r} ${-1.35 * r}, 0 ${-2.1 * r} Z`;
  return (
    <g transform={`scale(${sx} ${sy})`}>
      <defs>
        <linearGradient id={id} x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor={DROP_FILL} />
          <stop offset="1" stopColor={DROP_DEEP} />
        </linearGradient>
      </defs>
      <path d={d} fill={`url(#${id})`} stroke={LINE} strokeWidth={Math.max(2.5, r * 0.22) / Math.min(sx, sy)} strokeLinejoin="round" />
      {/* highlight: a white crescent on the upper left of the belly, and a dot */}
      <path d={`M ${-0.62 * r} ${-0.1 * r} A ${0.62 * r} ${0.62 * r} 0 0 1 ${-0.18 * r} ${-0.62 * r}`} fill="none" stroke="#FFFFFF" strokeWidth={r * 0.2} strokeLinecap="round" />
      <circle cx={-0.12 * r} cy={-1.05 * r} r={r * 0.1} fill="#FFFFFF" />
    </g>
  );
};

/** One splash on the ledge: two flat rings and three flicked droplets. t = frames since impact. */
const Splash: React.FC<{t: number; x: number; y: number; k: number}> = ({t, x, y, k}) => {
  if (t < 0 || t > 16) return null;
  const ring = (delay: number, max: number) => {
    const u = lerp(t, [delay, delay + 13], [0, 1], (v) => 1 - (1 - v) * (1 - v));
    const o = lerp(t, [delay, delay + 2, delay + 13], [0.7, 1, 0]);
    return {rx: (10 + max * u) * k, ry: (3.5 + max * 0.26 * u) * k, o};
  };
  const r1 = ring(0, 92);
  const r2 = ring(3, 54);
  const flick = [-1, 0.15, 1].map((dir, i) => {
    const u = t / 10;
    const vx = dir * (46 + i * 8);
    const vy = -(84 - Math.abs(dir) * 20);
    return {cx: vx * u * k, cy: (vy * u + 80 * u * u) * k, o: lerp(t, [0, 1, 8, 10], [0, 1, 1, 0])};
  });
  return (
    <g transform={`translate(${x} ${y})`}>
      <ellipse rx={r1.rx} ry={r1.ry} fill="none" stroke={LINE} strokeWidth={4.5 * k} opacity={r1.o} />
      <ellipse rx={r1.rx - 3 * k} ry={Math.max(1, r1.ry - 1.5 * k)} fill="none" stroke={DROP_FILL} strokeWidth={2.5 * k} opacity={r1.o} />
      <ellipse rx={r2.rx} ry={r2.ry} fill="none" stroke={LINE} strokeWidth={3.5 * k} opacity={r2.o * 0.9} />
      {flick.map((d, i) => (
        <circle key={i} cx={d.cx} cy={d.cy} r={8 * k} fill={DROP_FILL} stroke={LINE} strokeWidth={3 * k} opacity={d.o} />
      ))}
    </g>
  );
};

/** The drawn drip layer, in screen space: tracks the push so the drop stays on the spout. */
const DripLayer: React.FC<{f: number; impacts: number[]; dur: number; toScreen: (x: number, y: number) => [number, number]; scale: number}> = ({f, impacts, dur, toScreen, scale}) => {
  const R = 20; // belly radius in still px
  const starts = impacts.map((i) => i - DROP_FALL);
  // the drop hanging at the tip: grows after the previous drop has left, swells and stretches before it lets go
  const next = starts.findIndex((s) => f < s);
  const prevStart = next <= 0 ? -999 : starts[next - 1];
  let hang: {r: number; sx: number; sy: number} | null = null;
  if (next >= 0) {
    const s = starts[next];
    const growFrom = next === 0 ? -30 : prevStart + 3;
    const g = lerp(f, [growFrom, Math.min(s - 4, growFrom + 26)], [0.15, 1], (v) => 1 - (1 - v) * (1 - v));
    const stretch = lerp(f, [s - 5, s], [0, 1]);
    const wob = Math.sin(f / 4.2) * 0.03 * (1 - stretch);
    hang = {r: R * g, sx: 1 - 0.1 * stretch + wob, sy: 1 + 0.28 * stretch - wob};
  }
  const [tx, ty] = toScreen(TIP.x, TIP.y);
  const [, ly] = toScreen(TIP.x, LAND_Y);
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
      {hang ? (
        <g transform={`translate(${tx} ${ty + 2.0 * hang.r * scale * hang.sy})`}>
          <g transform={`scale(${scale})`}>
            <DropShape r={hang.r} sx={hang.sx} sy={hang.sy} id="dropHang" />
          </g>
        </g>
      ) : null}
      {starts.map((s, i) => {
        const t = f - s;
        if (t < 0 || t > DROP_FALL + 16) return null;
        const falling = t < DROP_FALL;
        const u = Math.min(1, t / DROP_FALL);
        const y0 = ty + 2.1 * R * scale;
        const y = y0 + (ly - y0) * u * u; // gravity: y grows with t squared
        const stretch = 0.12 + 0.3 * u;
        const land = impacts[i];
        return (
          <React.Fragment key={i}>
            {falling ? (
              <g transform={`translate(${tx} ${y})`}>
                {/* a short speed trail above the falling drop */}
                {u > 0.25 ? <line x1={0} y1={-R * scale * 2.6} x2={0} y2={-R * scale * (2.6 + 3.2 * u)} stroke="#FFFFFF" strokeWidth={4 * scale} strokeLinecap="round" opacity={0.55 * u} /> : null}
                <g transform={`scale(${scale})`}>
                  <DropShape r={R * 0.92} sx={1 - stretch * 0.35} sy={1 + stretch} id={`dropFall${i}`} />
                </g>
              </g>
            ) : null}
            {land < dur ? <Splash t={f - land} x={tx} y={ly} k={scale} /> : null}
          </React.Fragment>
        );
      })}
    </svg>
  );
};

/** «المشاهد توضيحية»: the drop is drawn on a real photo. */
const IllustrativeTag: React.FC = () => (
  <div
    dir="rtl"
    lang="ar"
    style={{position: 'absolute', left: 60, top: 1440, height: 50, padding: '0 22px', borderRadius: 25, background: 'rgba(20,56,92,0.72)', color: '#FFFFFF', fontFamily: FONT, fontWeight: 500, fontSize: 28, lineHeight: '50px', opacity: 0.95}}
  >
    المشاهد توضيحية
  </div>
);

export const MixerMacro: React.FC<{flapAt: number; dur: number; impacts: number[]}> = ({flapAt, dur, impacts}) => {
  const f = useCurrentFrame();
  const k = lerp(f, [0, dur], [0, 1]);
  const ease = 1 - Math.pow(1 - k, 2.4); // fast push from frame 0, easing out
  const scale = 1.04 + 0.22 * ease;
  const driftX = lerp(f, [0, dur], [6, -4]);
  const driftY = lerp(f, [0, dur], [-4, 6]) + Math.sin(f / 13) * 0.8;
  // rack focus: the wall is sharp on frame 0 and the spout soft; focus pulls onto the spout, hunts once, settles
  const sharpBlur = lerp(f, [0, 9, 12, 15], [6, 0, 0.9, 0]);
  const softBlur = lerp(f, [0, 10], [1.2, 4.6]);
  const tf = `translate(${driftX}px, ${driftY}px) scale(${scale})`;
  const toScreen = (x: number, y: number): [number, number] => [ORIGIN.x + driftX + scale * (x - ORIGIN.x), ORIGIN.y + driftY + scale * (y - ORIGIN.y)];
  const layer = (blur: number, mask?: string): React.CSSProperties => ({
    position: 'absolute',
    inset: 0,
    transform: tf,
    transformOrigin: `${ORIGIN.x}px ${ORIGIN.y}px`,
    filter: `${WARM} blur(${blur}px)`,
    WebkitMaskImage: mask,
    maskImage: mask,
    WebkitMaskSize: '1080px 1920px',
    maskSize: '1080px 1920px',
  });
  return (
    <AbsoluteFill style={{background: '#0B0C0E', overflow: 'hidden'}}>
      {/* soft layer: the wall, cabinets and ledge out of focus (the cleaned bottle area sits under it) */}
      <AbsoluteFill style={layer(softBlur)}>
        <Img src={staticFile(SRC)} style={{width: 1080, height: 1920}} />
      </AbsoluteFill>
      {/* sharp layer: the mixer only */}
      <AbsoluteFill style={layer(sharpBlur, `url(${staticFile(MASK)})`)}>
        <Img src={staticFile(SRC)} style={{width: 1080, height: 1920}} />
      </AbsoluteFill>
      {/* the note rides the mixer, in the same focus */}
      <AbsoluteFill style={{...layer(sharpBlur), filter: `blur(${sharpBlur}px)`}}>
        <NeckNote f={f} flapAt={flapAt} />
      </AbsoluteFill>
      {/* warm room light from the upper right, and a vignette */}
      <AbsoluteFill style={{pointerEvents: 'none', background: 'radial-gradient(70% 45% at 88% 8%, rgba(242,166,90,0.16) 0%, rgba(242,166,90,0) 100%)', mixBlendMode: 'soft-light'}} />
      <AbsoluteFill style={{pointerEvents: 'none', background: 'radial-gradient(120% 85% at 45% 55%, rgba(0,0,0,0) 52%, rgba(0,0,0,0.42) 100%)'}} />
      <Grain opacity={0.06} />
      {/* the drawn layer: drop and splash (crisp, never blurred or graded) */}
      <DripLayer f={f} impacts={impacts} dur={dur} toScreen={toScreen} scale={scale} />
      <IllustrativeTag />
    </AbsoluteFill>
  );
};
