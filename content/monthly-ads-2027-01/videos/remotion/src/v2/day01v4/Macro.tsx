import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {C, FONT} from '../../lib/brand';
import {lerp, rand} from '../lib/motion';
import {Grain} from '../lib/fx';

/*
 * The one drawn shot in Day 01 v4: a tight macro of a chrome spout with the «بعدين» note stuck on it,
 * one big refracting drop forming at the aerator. Night bathroom: a warm lamp far off upper-right
 * (rim light on the chrome, bokeh), a cool window bounce from below, the basin's water out of focus.
 * Frame 0 = the shot's first frame. `land1` is the frame the first drop hits the water (= «تنقّط»),
 * `land2` the frame the second drop would hit it (the cut to the real door lands there).
 */

const AX = 452; // aerator centre x
const AY = 728; // aerator face y (drop hangs from here)
/* The spout, note and drops are drawn in design units and framed tight: design (AX, AY) sits at screen
 * (SX, SY), scaled SC. The water and the bokeh are drawn in screen px. */
const SC = 1.9;
const SX = 470;
const SY = 985;
const FRAME = `translate(${SX} ${SY}) scale(${SC}) translate(${-AX} ${-AY})`;
const IMPACT_SCREEN_Y = 1585;
const WATER_Y = AY + (IMPACT_SCREEN_Y - SY) / SC; // impact point on the water, in design units
const FALL = 8; // frames from detach to impact
const TUBE = {x0: 318, x1: 1240, cy: 600, r: 92};

type DropState = {mode: 'hang'; r: number; pinch: number} | {mode: 'fall'; r: number; y: number} | {mode: 'none'};

const hangCy = (r: number, pinch: number) => AY + r * 1.02 + 8 + pinch * r * 0.55;

/** Pendant drop clinging to the aerator: wide at the face, a neck, then the bulb. */
const hangPath = (r: number, pinch: number) => {
  const a = lerp(pinch, [0, 1], [Math.min(34, r * 0.95), 7]);
  const cy = hangCy(r, pinch);
  const neckY = AY + 6 + pinch * r * 0.35;
  return [
    `M ${AX - a} ${AY}`,
    `C ${AX - a} ${neckY}, ${AX - r} ${cy - r * 0.75}, ${AX - r} ${cy}`,
    `A ${r} ${r * 1.04} 0 0 0 ${AX + r} ${cy}`,
    `C ${AX + r} ${cy - r * 0.75}, ${AX + a} ${neckY}, ${AX + a} ${AY}`,
    'Z',
  ].join(' ');
};

/** Drop state at frame f, for two drops: one hanging from the start, a second forming after the first falls. */
const dropAt = (f: number, land1: number, land2: number): DropState[] => {
  const out: DropState[] = [];
  const d1 = land1 - FALL;
  const d2 = land2 - FALL;
  const fallY = (t: number) => hangCy(50, 1) + 0.5 * ((2 * (WATER_Y - hangCy(50, 1))) / (FALL * FALL)) * t * t;
  if (f < d1) out.push({mode: 'hang', r: lerp(f, [0, d1 - 6], [30, 50]), pinch: lerp(f, [d1 - 7, d1], [0, 1], (t) => t * t)});
  else if (f < land1) out.push({mode: 'fall', r: 50, y: fallY(f - d1)});
  // the next drop: a bead left on the aerator after the first lets go, swelling until it falls on the cut
  if (f >= d1) {
    if (f < d2) out.push({mode: 'hang', r: lerp(f, [d1, d1 + 4, d2 - 5], [6, 12, 47]), pinch: lerp(f, [d2 - 7, d2], [0, 1], (t) => t * t)});
    else if (f < land2) out.push({mode: 'fall', r: 47, y: fallY(f - d2)});
  }
  return out;
};

/** The drop's inside: inverted room (lamp low-left, tube as a dark band on top), fresnel edge, highlights. */
const DropBody: React.FC<{d: string; cx: number; cy: number; r: number; id: string}> = ({d, cx, cy, r, id}) => (
  <g>
    <defs>
      <radialGradient id={`dropFill-${id}`} cx="0.38" cy="0.74" r="0.62">
        <stop offset="0" stopColor="#E8B47A" stopOpacity={0.55} />
        <stop offset="0.35" stopColor="#5A4330" stopOpacity={0.4} />
        <stop offset="0.7" stopColor="#141312" stopOpacity={0.55} />
        <stop offset="0.9" stopColor="#2A3038" stopOpacity={0.6} />
        <stop offset="1" stopColor="#C9D8E6" stopOpacity={0.7} />
      </radialGradient>
      <filter id={`dropSoft-${id}`} x="-50%" y="-50%" width="200%" height="200%">
        <feGaussianBlur stdDeviation={Math.max(1, r * 0.09)} />
      </filter>
      <clipPath id={`dropClip-${id}`}>
        <path d={d} />
      </clipPath>
    </defs>
    {/* the background seen through the drop is darker and bent: a soft dark fill first */}
    <path d={d} fill="#0A0A0B" opacity={0.55} />
    <path d={d} fill={`url(#dropFill-${id})`} />
    <g clipPath={`url(#dropClip-${id})`}>
      {/* the room seen through the drop, upside down and magnified: two soft lamp bokeh low in the bulb */}
      <circle cx={cx - r * 0.3} cy={cy + r * 0.38} r={r * 0.34} fill="#FFD9A6" opacity={0.55} filter={`url(#dropSoft-${id})`} />
      <circle cx={cx + r * 0.36} cy={cy + r * 0.2} r={r * 0.16} fill="#9FB8CF" opacity={0.35} filter={`url(#dropSoft-${id})`} />
      {/* light focused by the drop: a soft glow just inside the lower edge */}
      <ellipse cx={cx - r * 0.1} cy={cy + r * 0.78} rx={r * 0.45} ry={r * 0.14} fill="#FFF1DA" opacity={0.45} filter={`url(#dropSoft-${id})`} />
    </g>
    <path d={d} fill="none" stroke="#FFF6EA" strokeOpacity={0.42} strokeWidth={1.3} />
    {/* direct reflection of the lamp (upper right) */}
    <ellipse cx={cx + r * 0.33} cy={cy - r * 0.4} rx={r * 0.2} ry={r * 0.1} fill="#FFFFFF" transform={`rotate(38 ${cx + r * 0.33} ${cy - r * 0.4})`} opacity={0.96} />
    <circle cx={cx - r * 0.4} cy={cy - r * 0.12} r={Math.max(1.2, r * 0.045)} fill="#FFFFFF" opacity={0.6} />
  </g>
);

const Drop: React.FC<{s: DropState; i: number}> = ({s, i}) => {
  if (s.mode === 'none') return null;
  if (s.mode === 'hang') {
    const cy = hangCy(s.r, s.pinch);
    return <DropBody d={hangPath(s.r, s.pinch)} cx={AX} cy={cy} r={s.r} id={`h${i}`} />;
  }
  const rx = s.r * 0.9;
  const ry = s.r * 1.16;
  const d = `M ${AX} ${s.y - ry} C ${AX + rx * 0.62} ${s.y - ry * 0.7}, ${AX + rx} ${s.y - ry * 0.05}, ${AX + rx} ${s.y + ry * 0.18} A ${rx} ${ry * 0.82} 0 0 1 ${AX - rx} ${s.y + ry * 0.18} C ${AX - rx} ${s.y - ry * 0.05}, ${AX - rx * 0.62} ${s.y - ry * 0.7}, ${AX} ${s.y - ry} Z`;
  return (
    <g filter="url(#fallBlur)">
      <DropBody d={d} cx={AX} cy={s.y + ry * 0.1} r={s.r} id={`f${i}`} />
    </g>
  );
};

/** Chrome spout: high-contrast bands, warm rim from the lamp on top, cool bounce on the bottom edge. */
const Spout: React.FC<{id: string}> = ({id}) => {
  const {x0, x1, cy, r} = TUBE;
  return (
    <g>
      <defs>
        <linearGradient id={`chrome-${id}`} x1="0" y1={cy - r} x2="0" y2={cy + r} gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor="#FFF5E8" />
          <stop offset="0.03" stopColor="#FFD4A3" />
          <stop offset="0.085" stopColor="#3A322B" />
          <stop offset="0.2" stopColor="#111315" />
          <stop offset="0.31" stopColor="#868D94" />
          <stop offset="0.39" stopColor="#EEF1F4" />
          <stop offset="0.46" stopColor="#737A81" />
          <stop offset="0.58" stopColor="#181B1F" />
          <stop offset="0.76" stopColor="#09090B" />
          <stop offset="0.88" stopColor="#36424E" />
          <stop offset="0.96" stopColor="#97B1C8" />
          <stop offset="1" stopColor="#D8E7F5" />
        </linearGradient>
        <linearGradient id={`endcap-${id}`} x1={x0} y1="0" x2={x0 + 140} y2="0" gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor="#000" stopOpacity={0.75} />
          <stop offset="0.35" stopColor="#000" stopOpacity={0.2} />
          <stop offset="1" stopColor="#000" stopOpacity={0} />
        </linearGradient>
        <linearGradient id={`aer-${id}`} x1={AX - 40} y1="0" x2={AX + 40} y2="0" gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor="#24282C" />
          <stop offset="0.14" stopColor="#C4CACF" />
          <stop offset="0.3" stopColor="#FFFFFF" />
          <stop offset="0.45" stopColor="#575D63" />
          <stop offset="0.7" stopColor="#141619" />
          <stop offset="0.9" stopColor="#8A9198" />
          <stop offset="1" stopColor="#34393E" />
        </linearGradient>
      </defs>
      {/* aerator ring under the spout end */}
      <rect x={AX - 40} y={cy + r - 14} width={80} height={AY - (cy + r - 14)} fill={`url(#aer-${id})`} />
      <rect x={AX - 41} y={cy + r - 2} width={82} height={3} fill="#050506" opacity={0.8} />
      <ellipse cx={AX} cy={AY} rx={40} ry={8} fill="#0B0C0D" />
      <ellipse cx={AX} cy={AY} rx={33} ry={6} fill="none" stroke="#7C848C" strokeWidth={1.4} opacity={0.8} />
      <ellipse cx={AX} cy={AY} rx={22} ry={4} fill="none" stroke="#4A5057" strokeWidth={1.1} opacity={0.8} />
      {/* the tube */}
      <rect x={x0} y={cy - r} width={x1 - x0} height={r * 2} rx={64} ry={r} fill={`url(#chrome-${id})`} />
      <rect x={x0} y={cy - r} width={x1 - x0} height={r * 2} rx={64} ry={r} fill={`url(#endcap-${id})`} />
      {/* rim along the rounded end, catching the lamp */}
      <path d={`M ${x0 + 64} ${cy - r + 1} A 64 ${r} 0 0 0 ${x0 + 3} ${cy - 20}`} stroke="#FFE1BC" strokeWidth={3} fill="none" opacity={0.85} />
      {/* specular streak of the lamp along the top band */}
      <ellipse cx={700} cy={cy - r * 0.66} rx={260} ry={4.5} fill="#FFFFFF" opacity={0.75} filter="url(#soft2)" />
      <ellipse cx={560} cy={cy - r * 0.67} rx={70} ry={3} fill="#FFFFFF" />
      {/* condensation beads on the underside of the spout, near the outlet */}
      {[
        [368, 684, 3.2],
        [392, 690, 2.2],
        [515, 688, 3.6],
        [548, 683, 2.4],
        [590, 689, 3],
        [640, 686, 2],
        [430, 676, 1.6],
      ].map(([x, y, r], i) => (
        <g key={`b${i}`}>
          <circle cx={x} cy={y} r={r} fill="#0B0C0E" opacity={0.85} />
          <circle cx={x} cy={y} r={r} fill="none" stroke="#B8C9D8" strokeWidth={0.6} opacity={0.6} />
          <circle cx={x + r * 0.35} cy={y - r * 0.4} r={r * 0.28} fill="#FFFFFF" opacity={0.9} />
        </g>
      ))}
      {/* faint scratches/water marks so the chrome isn't a perfect vector */}
      {Array.from({length: 7}, (_, i) => (
        <ellipse key={i} cx={380 + rand(i + 3) * 700} cy={cy - r * 0.2 + rand(i + 11) * r * 0.9} rx={3 + rand(i) * 6} ry={2 + rand(i + 5) * 3} fill="#FFFFFF" opacity={0.08 + rand(i + 7) * 0.1} />
      ))}
    </g>
  );
};

/** «بعدين» note stuck on the spout, bent over the tube; its lower corner lifts once on «بعدين». */
const SpoutNote: React.FC<{f: number; flapAt: number}> = ({f, flapAt}) => {
  const t = f - flapAt;
  const flap = t < 0 ? 0 : Math.sin(Math.min(1, t / 10) * Math.PI) * Math.exp(-t / 14);
  const curl = 26 + 34 * flap;
  const cx = 612;
  const cy = TUBE.cy - 6;
  const s = 168;
  const h = s / 2;
  return (
    <g transform={`rotate(${7 - 2.5 * flap} ${cx} ${cy - h})`}>
      <defs>
        <linearGradient id="noteShade" x1="0" y1={cy - h} x2="0" y2={cy + h} gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor="#F28A52" />
          <stop offset="0.35" stopColor="#E2622C" />
          <stop offset="0.7" stopColor="#C24C1D" />
          <stop offset="1" stopColor="#8E3512" />
        </linearGradient>
      </defs>
      {/* contact shadow on the chrome */}
      <path d={`M ${cx - h + 6} ${cy - h + 10} H ${cx + h + 8} V ${cy + h + 10} H ${cx - h + curl + 6} L ${cx - h + 6} ${cy + h - curl + 10} Z`} fill="#000" opacity={0.45} filter="url(#soft6)" />
      <path d={`M ${cx - h} ${cy - h} H ${cx + h} V ${cy + h} H ${cx - h + curl} L ${cx - h} ${cy + h - curl} Z`} fill="url(#noteShade)" />
      {/* adhesive band, a touch darker */}
      <rect x={cx - h} y={cy - h} width={s} height={22} fill="#000" opacity={0.07} />
      {/* curled corner: underside + its shadow */}
      <path d={`M ${cx - h} ${cy + h - curl} L ${cx - h + curl} ${cy + h} Q ${cx - h + curl * 0.2} ${cy + h - curl * 0.15} ${cx - h} ${cy + h - curl} Z`} fill="#F6B38C" />
      <text x={cx + 4} y={cy + 14} textAnchor="middle" direction="rtl" fontFamily={FONT} fontWeight={700} fontSize={50} fill="#2A140A" opacity={0.92} transform={`rotate(-4 ${cx} ${cy})`}>
        بعدين
      </text>
      {/* the lamp's highlight across the bent paper */}
      <rect x={cx - h} y={cy - h + 26} width={s} height={20} fill="#FFFFFF" opacity={0.1} />
    </g>
  );
};

const BOKEH = [
  {x: 930, y: 190, r: 150, c: '#F2A65A', o: 0.2},
  {x: 1010, y: 520, r: 95, c: '#FFE0B8', o: 0.14},
  {x: 760, y: 120, r: 70, c: '#FFD29A', o: 0.16},
  {x: 140, y: 330, r: 120, c: '#7E9DB8', o: 0.08},
  {x: 60, y: 980, r: 160, c: '#F2A65A', o: 0.07},
  {x: 990, y: 1080, r: 110, c: '#FFE6C9', o: 0.06},
  {x: 640, y: 980, r: 60, c: '#F2A65A', o: 0.05},
];

/** Basin water: dark, out of focus, the lamp's smear on it, and rings where the drop lands. */
const Water: React.FC<{f: number; land1: number}> = ({f, land1}) => {
  const t = f - land1;
  return (
    <g filter="url(#soft3)">
      <defs>
        <linearGradient id="waterG" x1="0" y1="1430" x2="0" y2="1920" gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor="#15181B" />
          <stop offset="0.25" stopColor="#0D0F11" />
          <stop offset="1" stopColor="#060708" />
        </linearGradient>
      </defs>
      {/* basin rim, far and soft */}
      <path d="M -60 1470 Q 540 1498 1140 1470 L 1140 1920 L -60 1920 Z" fill="url(#waterG)" />
      <path d="M -60 1470 Q 540 1498 1140 1470" stroke="#E9EEF2" strokeWidth={5} fill="none" opacity={0.28} />
      <path d="M -60 1478 Q 540 1508 1140 1478" stroke="#F2A65A" strokeWidth={2} fill="none" opacity={0.18} />
      {/* lamp and spout reflected on the water */}
      <ellipse cx={760} cy={1650} rx={330} ry={26} fill="#F2A65A" opacity={0.13} />
      <ellipse cx={640} cy={1740} rx={420} ry={14} fill="#9DB4C9" opacity={0.06} />
      {t >= 0 && t < 60
        ? [0, 7, 15].map((lag, k) => {
            const tt = t - lag;
            if (tt < 0) return null;
            const rx = lerp(tt, [0, 40], [14, 330], (x) => 1 - Math.pow(1 - x, 2));
            const op = lerp(tt, [0, 4, 40], [0, 0.55 - k * 0.12, 0]);
            return <ellipse key={k} cx={SX} cy={IMPACT_SCREEN_Y} rx={rx} ry={rx * 0.17} fill="none" stroke="#FFE9CF" strokeWidth={3 - k * 0.6} opacity={op} />;
          })
        : null}
      {/* the jet that kicks back up after the impact, and two thrown beads */}
      {t >= 2 && t < 18
        ? (() => {
            const jt = (t - 2) / 16;
            const hgt = 92 * Math.sin(jt * Math.PI);
            return (
              <g opacity={lerp(t, [2, 4, 15, 18], [0, 0.9, 0.7, 0])}>
                <path d={`M ${SX - 12} ${IMPACT_SCREEN_Y} Q ${SX} ${IMPACT_SCREEN_Y - hgt * 1.4} ${SX + 12} ${IMPACT_SCREEN_Y} Z`} fill="#E6EDF3" opacity={0.75} />
                <circle cx={SX} cy={IMPACT_SCREEN_Y - hgt * 1.2 - 14} r={11} fill="#F4F7FA" opacity={0.85} />
                <circle cx={SX - 50 - jt * 80} cy={IMPACT_SCREEN_Y - 60 * Math.sin(jt * Math.PI)} r={5} fill="#F4F7FA" opacity={0.7} />
                <circle cx={SX + 56 + jt * 70} cy={IMPACT_SCREEN_Y - 50 * Math.sin(jt * Math.PI)} r={4.5} fill="#F4F7FA" opacity={0.7} />
              </g>
            );
          })()
        : null}
    </g>
  );
};

export const TapMacro: React.FC<{land1: number; land2: number; flapAt: number; dur: number}> = ({land1, land2, flapAt, dur}) => {
  const f = useCurrentFrame();
  const push = lerp(f, [0, dur], [1.0, 1.075]);
  const drift = lerp(f, [0, dur], [0, -14]);
  const drops = dropAt(f, land1, land2);
  const wobbleY = Math.sin(f / 13) * 0.8;
  return (
    <AbsoluteFill style={{background: '#0B0C0E', overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `translateY(${drift + wobbleY}px) scale(${push})`, transformOrigin: `${SX}px ${SY + 60}px`}}>
        <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0}}>
          <defs>
            <linearGradient id="room" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#1B1611" />
              <stop offset="0.45" stopColor="#0E0E0F" />
              <stop offset="1" stopColor="#0A0B0C" />
            </linearGradient>
            <radialGradient id="lamp" cx="0.86" cy="0.1" r="0.7">
              <stop offset="0" stopColor="#F2A65A" stopOpacity={0.24} />
              <stop offset="0.5" stopColor="#F2A65A" stopOpacity={0.05} />
              <stop offset="1" stopColor="#F2A65A" stopOpacity={0} />
            </radialGradient>
            {BOKEH.map((b, i) => (
              <radialGradient key={i} id={`bk${i}`}>
                <stop offset="0" stopColor={b.c} stopOpacity={b.o * 0.55} />
                <stop offset="0.86" stopColor={b.c} stopOpacity={b.o * 0.8} />
                <stop offset="0.97" stopColor={b.c} stopOpacity={b.o * 1.25} />
                <stop offset="1" stopColor={b.c} stopOpacity={0} />
              </radialGradient>
            ))}
            <filter id="soft2" x="-20%" y="-200%" width="140%" height="500%">
              <feGaussianBlur stdDeviation="2" />
            </filter>
            <filter id="soft3" x="-10%" y="-10%" width="120%" height="120%">
              <feGaussianBlur stdDeviation="3.5" />
            </filter>
            <filter id="soft6" x="-20%" y="-20%" width="140%" height="140%">
              <feGaussianBlur stdDeviation="6" />
            </filter>
            <filter id="bokehBlur" x="-30%" y="-30%" width="160%" height="160%">
              <feGaussianBlur stdDeviation="4" />
            </filter>
            <filter id="fallBlur" x="-50%" y="-80%" width="200%" height="260%">
              <feGaussianBlur stdDeviation="0.6 7" />
            </filter>
          </defs>
          <rect width={1080} height={1920} fill="url(#room)" />
          <rect width={1080} height={1920} fill="url(#lamp)" />
          <g filter="url(#bokehBlur)">
            {BOKEH.map((b, i) => (
              <circle key={i} cx={b.x + (f / dur) * 10 * (i % 2 ? 1 : -1)} cy={b.y} r={b.r} fill={`url(#bk${i})`} />
            ))}
          </g>
          <Water f={f} land1={land1} />
        </svg>
        {/* depth of field: the far end of the spout goes soft */}
        <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0, filter: 'blur(12px)', opacity: 0.95}}>
          <g transform={FRAME}>
            <Spout id="far" />
          </g>
        </svg>
        <svg
          width={1080}
          height={1920}
          viewBox="0 0 1080 1920"
          style={{position: 'absolute', inset: 0, WebkitMaskImage: 'linear-gradient(90deg, #000 0px, #000 960px, transparent 1080px)', maskImage: 'linear-gradient(90deg, #000 0px, #000 960px, transparent 1080px)'}}
        >
          <defs>
            <filter id="soft2" x="-20%" y="-200%" width="140%" height="500%">
              <feGaussianBlur stdDeviation="2" />
            </filter>
            <filter id="soft6" x="-20%" y="-20%" width="140%" height="140%">
              <feGaussianBlur stdDeviation="6" />
            </filter>
          </defs>
          <g transform={FRAME}>
            <Spout id="near" />
            <SpoutNote f={f} flapAt={flapAt} />
          </g>
        </svg>
        <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0}}>
          <defs>
            <filter id="fallBlur" x="-50%" y="-80%" width="200%" height="260%">
              <feGaussianBlur stdDeviation="0.6 7" />
            </filter>
          </defs>
          <g transform={FRAME}>
            {drops.map((s, i) => (
              <Drop key={i} s={s} i={i} />
            ))}
          </g>
        </svg>
      </AbsoluteFill>
      <AbsoluteFill style={{pointerEvents: 'none', background: 'radial-gradient(110% 80% at 45% 42%, rgba(0,0,0,0) 50%, rgba(0,0,0,0.5) 100%)'}} />
      <Grain opacity={0.09} />
      <div style={{position: 'absolute', inset: 0, pointerEvents: 'none', boxShadow: `inset 0 0 0 0 ${C.navy}`}} />
    </AbsoluteFill>
  );
};
