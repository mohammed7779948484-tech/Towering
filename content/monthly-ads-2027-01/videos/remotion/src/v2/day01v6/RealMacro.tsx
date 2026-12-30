import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {FONT} from '../../lib/brand';
import {lerp, rand, wobble} from '../lib/motion';
import {Grain} from '../lib/fx';

/*
 * S1 in Day 01 v6: the opening, frame 0 to the cut on «زيارة». Same real kitchen mixer still as v5
 * (site32 S03, bottle removed), now cut in two:
 *   A  0 -> cutA (on «وللحين»): an extreme close-up on the spout tip. Plate `v6/macro-tip.jpg` = a crop of the
 *      cleaned still (180,760 460x818 still px), denoised and Lanczos-upscaled (recipe/macro-tip.py), so the
 *      close-up samples a 1080x1920 plate instead of a 7x blow-up of the 1080 still. Slow creep + handheld drift.
 *   B  cutA -> dur: the wider mixer framing of v5 with a short push-in (1.10 -> 1.30, fast start, easing out),
 *      a 5-frame focus settle on the cut, and the «بعدين» note slapping onto the neck on `noteLandAt`.
 * Both shots share one camera model (still px -> screen px) so the drop layer lands exactly on the spout.
 *
 * The drop is a shaded 2D LENS, not an icon: inside its outline it shows the plate behind it, inverted and
 * minified (a real drop is a fisheye lens), a soft darker fresnel edge (no stroke), a thin bright rim, one
 * small specular highlight from the warm light at the upper right, a soft caustic at the lower left, a faint
 * contact shadow; graded with the plate (WARM) and blurred to the plate's softness. It grows on the aerator,
 * necks and stretches before release, leaves a residue that recoils, falls under gravity as a near-sphere
 * with a vertical 180-degree-shutter smear, and lands with a tiny crown, a few beads, a fading wet ring and a
 * wet spot that stays on the ledge. Still an added layer on a real photo, so the shot keeps «المشاهد توضيحية».
 *
 * Frame 0 = the film's frame 0. `impacts` = the frames the drops land (the drip sounds); a drop leaves the
 * spout DROP_FALL frames before its impact. An impact at or after `dur` is the cut.
 */

const STILL = 'v2/day-01/v5/macro-mixer-clean.jpg';
const MASK = 'v2/day-01/v5/mixer-focus-mask.png';
const MACRO = 'v2/day-01/v6/macro-tip.jpg';
const MACRO_MASK = 'v2/day-01/v6/macro-tip-mask.png';
const MACRO_RECT = {x: 180, y: 760, w: 460, h: 818};
const FULL_RECT = {x: 0, y: 0, w: 1080, h: 1920};
// v5 push-in centre (the spout), in px of the prepared 1080x1920 still
const ORIGIN = {x: 400, y: 1090};
// the aerator face the drop hangs from, and the ledge line where the mixer foot stands (where it lands)
const TIP = {x: 400, y: 1093};
const LAND_Y = 1676;
// the note on the descending neck of the gooseneck
const NOTE = {x: 682, y: 1062, s: 160};
const WARM = 'brightness(0.97) contrast(1.06) saturate(1.06) sepia(0.12)';
export const DROP_FALL = 7; // frames from the spout to the ledge
const R = 15; // full belly radius, still px
const G = (2 * (LAND_Y - TIP.y - 2.2 * R - R)) / (DROP_FALL * DROP_FALL); // still px / frame^2

// ---- camera: still px -> screen px -------------------------------------------------------------------
type Cam = {px: number; py: number; tx: number; ty: number; s: number};
const toS = (c: Cam, x: number, y: number): [number, number] => [c.tx + c.s * (x - c.px), c.ty + c.s * (y - c.py)];
const camTf = (c: Cam) => `translate(${c.tx - c.s * c.px}px, ${c.ty - c.s * c.py}px) scale(${c.s})`;

type Rect = {x: number; y: number; w: number; h: number};
/** One plate layer in still coordinates, under the camera. blur is in screen px. */
const PlateLayer: React.FC<{cam: Cam; src: string; rect: Rect; blur: number; mask?: string; filter?: string}> = ({cam, src, rect, blur, mask, filter = WARM}) => (
  <AbsoluteFill style={{overflow: 'hidden'}}>
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transformOrigin: '0 0', transform: camTf(cam)}}>
      <div
        style={{
          position: 'absolute',
          left: rect.x,
          top: rect.y,
          width: rect.w,
          height: rect.h,
          filter: `${filter} blur(${blur / cam.s}px)`,
          WebkitMaskImage: mask ? `url(${staticFile(mask)})` : undefined,
          maskImage: mask ? `url(${staticFile(mask)})` : undefined,
          WebkitMaskSize: '100% 100%',
          maskSize: '100% 100%',
        }}
      >
        <Img src={staticFile(src)} style={{width: rect.w, height: rect.h, display: 'block'}} />
      </div>
    </div>
  </AbsoluteFill>
);

// ---- the «بعدين» note: slaps onto the neck on landAt, small bounce, the lower corner curls once -----------
const NeckNote: React.FC<{f: number; landAt: number}> = ({f, landAt}) => {
  const IN = 5; // frames of the throw
  const t = f - landAt;
  if (t < -IN) return null;
  const throwP = t >= 0 ? 1 : (t + IN) / IN;
  const e = throwP * throwP; // accelerates into the wall
  const bounce = t >= 0 ? Math.sin(Math.min(1, t / 9) * Math.PI * 1.5) * Math.exp(-t / 5) : 0; // squash then settle
  const scale = t < 0 ? 1.5 - 0.5 * e : 1 - 0.07 * bounce;
  const lift = t < 0 ? 1 - e : 0; // 1 = off the wall: bigger, softer, further shadow
  const flap = t < 2 ? 0 : Math.sin(Math.min(1, (t - 2) / 9) * Math.PI) * Math.exp(-(t - 2) / 12) * 0.7;
  const s = NOTE.s;
  const curl = 26 + 62 * flap;
  const pad = 60;
  return (
    <svg
      width={s + pad * 2}
      height={s + pad * 2}
      viewBox={`${-pad} ${-pad} ${s + pad * 2} ${s + pad * 2}`}
      style={{
        position: 'absolute',
        left: NOTE.x - s / 2 - pad,
        top: NOTE.y - pad,
        overflow: 'visible',
        rotate: `${6 + 12 * lift - 3 * bounce - 6 * flap}deg`,
        scale: `${scale}`,
        transformOrigin: `${pad + s / 2}px ${pad + s / 2}px`,
        opacity: Math.min(1, throwP * 3.5),
        filter: lift > 0 ? `blur(${2.5 * lift}px)` : undefined,
      }}
    >
      <defs>
        <linearGradient id="neckNoteShade6" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#B9471A" />
          <stop offset="0.22" stopColor="#E2622C" />
          <stop offset="0.5" stopColor="#F07D45" />
          <stop offset="0.78" stopColor="#E2622C" />
          <stop offset="1" stopColor="#B04318" />
        </linearGradient>
        <filter id="neckNoteSoft6" x="-40%" y="-40%" width="180%" height="180%">
          <feGaussianBlur stdDeviation={11 + 12 * lift} />
        </filter>
      </defs>
      <path
        d={`M -14 22 H ${s - 10} V ${s + 26} H ${curl - 14} L -14 ${s - curl + 26} Z`}
        transform={`translate(${-30 * lift} ${34 * lift})`}
        fill="#3A2A1C"
        opacity={0.3 * (1 - 0.5 * lift)}
        filter="url(#neckNoteSoft6)"
      />
      <path d={`M 0 0 H ${s} V ${s} H ${curl} L 0 ${s - curl} Z`} fill="url(#neckNoteShade6)" />
      <rect x={0} y={0} width={s} height={24} fill="#000" opacity={0.08} />
      <path d={`M 0 ${s - curl} L ${curl} ${s} Q ${curl * 0.2} ${s - curl * 0.15} 0 ${s - curl} Z`} fill="#F6B38C" />
      <text x={s / 2 + 4} y={s / 2 + 18} textAnchor="middle" direction="rtl" fontFamily={FONT} fontWeight={700} fontSize={48} fill="#2A140A" opacity={0.92} transform={`rotate(-4 ${s / 2} ${s / 2})`}>
        بعدين
      </text>
      <rect x={0} y={28} width={s} height={20} fill="#FFFFFF" opacity={0.1} />
    </svg>
  );
};

// ======================================================================================================
// The water drop: a lens
// ======================================================================================================
const f2 = (n: number) => n.toFixed(2);

/** Pendant drop outline around belly centre (ox, oy): belly radii rx, ry; aerator face h above the centre;
 * half-width wt where it wets the aerator. Screen px, local box coords. */
const pendantPath = (ox: number, oy: number, rx: number, ry: number, h: number, wt: number) => {
  const yTop = oy - h;
  const yMid = oy - h + (h - ry * 0.2) * 0.5;
  return [
    `M ${f2(ox - wt)} ${f2(yTop)}`,
    `L ${f2(ox + wt)} ${f2(yTop)}`,
    `C ${f2(ox + wt * 0.85)} ${f2(yMid)} ${f2(ox + rx)} ${f2(oy - ry * 0.95)} ${f2(ox + rx)} ${f2(oy)}`,
    `A ${f2(rx)} ${f2(ry)} 0 0 1 ${f2(ox - rx)} ${f2(oy)}`,
    `C ${f2(ox - rx)} ${f2(oy - ry * 0.95)} ${f2(ox - wt * 0.85)} ${f2(yMid)} ${f2(ox - wt)} ${f2(yTop)}`,
    'Z',
  ].join(' ');
};

/** Falling drop: a near-sphere stretched into a capsule by the shutter (len = smear in screen px). */
const capsulePath = (ox: number, oy: number, rx: number, ry: number, len: number) => {
  const yb = oy;
  const yt = oy - len;
  return [
    `M ${f2(ox - rx)} ${f2(yt)}`,
    `L ${f2(ox - rx)} ${f2(yb)}`,
    `A ${f2(rx)} ${f2(ry)} 0 0 0 ${f2(ox + rx)} ${f2(yb)}`,
    `L ${f2(ox + rx)} ${f2(yt)}`,
    `A ${f2(rx)} ${f2(ry)} 0 0 0 ${f2(ox - rx)} ${f2(yt)}`,
    'Z',
  ].join(' ');
};

type LensSpec = {
  id: string;
  cam: Cam;
  /** belly centre (bottom end centre for a capsule), screen px */
  cx: number;
  cy: number;
  rx: number;
  ry: number;
  kind: 'pendant' | 'fall';
  /** pendant: aerator face above centre and wetted half-width, screen px */
  h?: number;
  wt?: number;
  /** fall: shutter smear, screen px */
  len?: number;
  /** isotropic softness to match the plate, screen px */
  soft: number;
  opacity?: number;
};

const Lens: React.FC<LensSpec> = ({id, cam, cx, cy, rx, ry, kind, h = 0, wt = 0, len = 0, soft, opacity = 1}) => {
  if (rx < 0.8) return null;
  const pad = 26 + soft * 3 + len * 0.3;
  const up = kind === 'pendant' ? h : len + ry;
  const W = Math.ceil(2 * rx + 2 * pad);
  const H = Math.ceil(up + ry + 2 * pad);
  const bx = cx - W / 2;
  const by = cy - up - pad;
  const ox = cx - bx;
  const oy = cy - by;
  const d = kind === 'pendant' ? pendantPath(ox, oy, rx, ry, h, wt) : capsulePath(ox, oy, rx, ry, len);
  // lens centre: belly centre (pendant) or the capsule's middle
  const lc = {x: cx, y: kind === 'pendant' ? cy : cy - len / 2};
  // the drop shows the scene behind it inverted and minified (fisheye): screen offset d -> background offset m*d
  const mx = -2.7;
  const my = -2.5;
  const a = cam.s / mx;
  const dd = cam.s / my;
  const e = lc.x - bx + (cam.tx - cam.s * cam.px - lc.x) / mx;
  const fy = lc.y - by + (cam.ty - cam.s * cam.py - lc.y) / my;
  const refrBlur = 1.3 / Math.abs(a);
  const r = Math.max(rx, ry);
  const rimW = Math.max(0.9, r * 0.055);
  const spec = kind === 'pendant' ? {x: ox + 0.36 * rx, y: oy - 0.42 * ry, rx: 0.15 * rx, ry: 0.1 * ry} : {x: ox + 0.34 * rx, y: oy - len * 0.5 - 0.35 * ry, rx: 0.13 * rx, ry: 0.1 * ry + len * 0.42};
  const blurY = soft + len * 0.3;
  return (
    <>
      <svg width={0} height={0} style={{position: 'absolute'}}>
        <defs>
          <filter id={`soft-${id}`} x="-60%" y="-60%" width="220%" height="220%" colorInterpolationFilters="sRGB">
            <feGaussianBlur stdDeviation={`${f2(soft)} ${f2(blurY)}`} />
          </filter>
        </defs>
      </svg>
      <div style={{position: 'absolute', left: bx, top: by, width: W, height: H, opacity, filter: `url(#soft-${id}) ${WARM}`}}>
        {/* contact shadow on the wall behind (light from the upper right): faint, very soft */}
        {kind === 'pendant' ? (
          <div style={{position: 'absolute', left: ox - 0.95 * rx - 0.35 * rx, top: oy - 0.2 * ry, width: 1.9 * rx, height: 1.5 * ry, borderRadius: '50%', background: 'rgba(48,32,18,0.16)', filter: `blur(${0.45 * r}px)`}} />
        ) : null}
        {/* refraction: the plate behind, inverted, minified, a little blurred and contrasty */}
        <div style={{position: 'absolute', inset: 0, clipPath: `path('${d}')`, overflow: 'hidden'}}>
          <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transformOrigin: '0 0', transform: `matrix(${a}, 0, 0, ${dd}, ${e}, ${fy})`}}>
            <Img src={staticFile(STILL)} style={{width: 1080, height: 1920, display: 'block', filter: `blur(${refrBlur}px) brightness(1.05) contrast(1.18)`}} />
          </div>
        </div>
        {/* shading: fresnel edge, rim, caustic, specular */}
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
          <defs>
            <clipPath id={`clip-${id}`}>
              <path d={d} />
            </clipPath>
            <radialGradient id={`edge-${id}`} gradientUnits="userSpaceOnUse" cx={0} cy={0} r={1} gradientTransform={`translate(${f2(ox)} ${f2(oy - (kind === 'fall' ? len / 2 : 0))}) scale(${f2(rx)} ${f2(kind === 'fall' ? ry + len / 2 : ry)})`}>
              <stop offset="0" stopColor="#FFF6E8" stopOpacity={0.06} />
              <stop offset="0.62" stopColor="#FFF6E8" stopOpacity={0} />
              <stop offset="0.86" stopColor="#2A1D12" stopOpacity={0.2} />
              <stop offset="1" stopColor="#1E140C" stopOpacity={0.5} />
            </radialGradient>
            <linearGradient id={`rim-${id}`} gradientUnits="userSpaceOnUse" x1={0} y1={oy - up} x2={0} y2={oy + ry}>
              <stop offset="0" stopColor="#FFFFFF" stopOpacity={0} />
              <stop offset="0.5" stopColor="#FFFFFF" stopOpacity={0.12} />
              <stop offset="1" stopColor="#FFF8EC" stopOpacity={0.62} />
            </linearGradient>
            <filter id={`cau-${id}`} x="-80%" y="-80%" width="260%" height="260%">
              <feGaussianBlur stdDeviation={f2(Math.max(0.6, r * 0.14))} />
            </filter>
            <filter id={`spec-${id}`} x="-80%" y="-80%" width="260%" height="260%">
              <feGaussianBlur stdDeviation={f2(Math.max(0.3, r * 0.03))} />
            </filter>
          </defs>
          <g clipPath={`url(#clip-${id})`}>
            <path d={d} fill={`url(#edge-${id})`} />
            {/* the dark spout above is what the bottom of the drop sees, inverted: keep a soft dark lower band */}
            <path d={d} fill="none" stroke="#1E140C" strokeOpacity={0.18} strokeWidth={rimW * 3.2} />
            {/* thin bright rim just inside the edge, strongest at the bottom */}
            <g transform={`translate(${f2(ox)} ${f2(oy)}) scale(0.9) translate(${f2(-ox)} ${f2(-oy)})`}>
              <path d={d} fill="none" stroke={`url(#rim-${id})`} strokeWidth={rimW} />
            </g>
            {/* caustic: the light focused through the drop, lower left */}
            <ellipse cx={ox - 0.2 * rx} cy={oy + 0.5 * ry} rx={0.5 * rx} ry={0.24 * ry + len * 0.15} fill="#FFF3DC" opacity={0.5} filter={`url(#cau-${id})`} />
          </g>
          {/* one small specular highlight from the warm light upper right */}
          <ellipse cx={spec.x} cy={spec.y} rx={spec.rx} ry={spec.ry} fill="#FFFFFF" opacity={kind === 'fall' ? 0.8 : 0.95} transform={kind === 'pendant' ? `rotate(-32 ${f2(spec.x)} ${f2(spec.y)})` : undefined} filter={`url(#spec-${id})`} />
          {kind === 'pendant' ? <circle cx={ox - 0.42 * rx} cy={oy + 0.12 * ry} r={Math.max(0.5, 0.045 * r)} fill="#FFFFFF" opacity={0.45} /> : null}
        </svg>
      </div>
    </>
  );
};

// ---- drip state -----------------------------------------------------------------------------------------
type Hang = {r: number; sx: number; sy: number; h: number; wt: number};
/** The drop on the aerator at frame f (still px units), or null. starts = release frames. */
const hangAt = (f: number, starts: number[]): Hang | null => {
  const next = starts.findIndex((s) => f < s);
  if (next < 0) return null;
  const s = starts[next];
  const prev = next === 0 ? -80 : starts[next - 1];
  // volume grows ~linearly: radius ~ cube root; a residue (0.42 R) stays after each release
  const u = lerp(f, [prev + 1, s - 8], [0, 1]);
  const r0 = 0.42;
  const r = R * Math.cbrt(r0 * r0 * r0 + (1 - r0 * r0 * r0) * u);
  const st = lerp(f, [s - 6, s], [0, 1], (v) => v * v); // necking before release
  const tr = f - prev; // residue recoil after the last release
  const rec = next === 0 ? 0 : Math.sin(tr * 1.25) * Math.exp(-tr / 3.2);
  const hRel = 0.55 + 0.45 * u + 1.25 * st + 0.22 * rec; // aerator face above belly centre, in r
  const sy = 1 + 0.16 * st + 0.12 * rec;
  const sx = 1 - 0.1 * st - 0.06 * rec;
  const wt = (0.92 - 0.22 * u - 0.55 * st) * sx; // wetted half-width, in r
  return {r, sx, sy, h: hRel * sy, wt};
};

// ---- splash on the ledge ----------------------------------------------------------------------------------
const Splash: React.FC<{f: number; impacts: number[]; cam: Cam; dur: number; soft: number}> = ({f, impacts, cam, dur, soft}) => {
  const k = cam.s;
  const [x, y] = toS(cam, TIP.x, LAND_Y);
  if (y > 1990 || y < -50) return null;
  const landed = impacts.filter((i) => i < dur && f >= i);
  if (!landed.length) return null;
  const last = landed[landed.length - 1];
  const t = f - last;
  const spotR = (9 + 3.5 * (landed.length - 1) + 5 * Math.min(1, t / 6)) * k;
  const ring = lerp(t, [0, 16], [0, 1], (v) => 1 - Math.pow(1 - v, 2.2));
  const ringO = lerp(t, [0, 1, 16], [0.2, 0.5, 0]);
  const beads = Array.from({length: 6}, (_, i) => {
    const sd = last * 7 + i * 13;
    const ang = (i / 6) * Math.PI * 2 + rand(sd) * 0.8;
    const sp = (2.6 + 2.2 * rand(sd + 1)) * k;
    const vy = (9 + 9 * rand(sd + 2)) * k;
    const g = 12 * k;
    const life = (2 * vy) / g;
    const tt = t + 0.5;
    if (tt > life) return null;
    const bx = Math.cos(ang) * sp * tt * 1.4;
    const by = Math.sin(ang) * sp * tt * 0.3 - (vy * tt - 0.5 * g * tt * tt);
    const vyNow = -(vy - g * tt);
    return {bx, by, r: (1.3 + 1.2 * rand(sd + 3)) * k, sm: Math.abs(vyNow) * 0.5};
  });
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, overflow: 'visible', filter: `blur(${soft}px) ${WARM}`}}>
      <defs>
        <radialGradient id="bead6" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#FFFFFF" stopOpacity={1} />
          <stop offset="0.55" stopColor="#FFFBF2" stopOpacity={0.75} />
          <stop offset="0.8" stopColor="#B8A890" stopOpacity={0.5} />
          <stop offset="1" stopColor="#4A3A2A" stopOpacity={0.45} />
        </radialGradient>
        <radialGradient id="wetSpot6" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#5A4430" stopOpacity={0.16} />
          <stop offset="0.75" stopColor="#5A4430" stopOpacity={0.12} />
          <stop offset="1" stopColor="#5A4430" stopOpacity={0} />
        </radialGradient>
      </defs>
      <g transform={`translate(${f2(x)} ${f2(y)})`}>
        {/* the wet spot that stays (wet stone reads a touch darker), with a gloss line on its far edge */}
        <ellipse rx={spotR} ry={spotR * 0.3} fill="url(#wetSpot6)" />
        <path d={`M ${f2(-spotR * 0.7)} ${f2(-spotR * 0.17)} Q 0 ${f2(-spotR * 0.33)} ${f2(spotR * 0.7)} ${f2(-spotR * 0.17)}`} fill="none" stroke="#FFFFFF" strokeOpacity={0.32} strokeWidth={Math.max(0.8, 0.9 * k)} strokeLinecap="round" />
        {/* the spreading wet ring */}
        {t <= 16 ? (
          <>
            <ellipse rx={(6 + 30 * ring) * k} ry={(6 + 30 * ring) * k * 0.28} fill="none" stroke="#FFFCF5" strokeOpacity={ringO} strokeWidth={1.1 * k} />
            <ellipse rx={(5 + 26 * ring) * k} ry={(5 + 26 * ring) * k * 0.28} fill="none" stroke="#4A3826" strokeOpacity={ringO * 0.35} strokeWidth={0.9 * k} />
          </>
        ) : null}
        {/* the crown: a thin bright rim that rises and opens for 4 frames */}
        {t <= 4 ? (
          <path
            d={(() => {
              const cr = (4 + 4.5 * t) * k;
              const hgt = (t < 2 ? 3 + 3.5 * t : 10 - 2.2 * t) * k;
              return `M ${f2(-cr)} 0 C ${f2(-cr * 1.05)} ${f2(-hgt)} ${f2(-cr * 0.5)} ${f2(-hgt * 1.15)} 0 ${f2(-hgt * 0.75)} C ${f2(cr * 0.5)} ${f2(-hgt * 1.15)} ${f2(cr * 1.05)} ${f2(-hgt)} ${f2(cr)} 0`;
            })()}
            fill="#6A5440"
            fillOpacity={0.14 * (1 - t / 5)}
            stroke="#FFFFFF"
            strokeOpacity={0.75 * (1 - t / 5)}
            strokeWidth={1.1 * k}
          />
        ) : null}
        {/* beads thrown off the crown, smeared by the shutter */}
        {beads.map((b, i) =>
          b ? <rect key={i} x={b.bx - b.r} y={b.by - b.r} width={b.r * 2} height={b.r * 2 + b.sm} rx={b.r} fill="url(#bead6)" /> : null,
        )}
      </g>
    </svg>
  );
};

/** The drip layer in screen space for one camera. */
const DripLayer: React.FC<{f: number; impacts: number[]; dur: number; cam: Cam; soft: number; tag: string}> = ({f, impacts, dur, cam, soft, tag}) => {
  const starts = impacts.map((i) => i - DROP_FALL);
  const k = cam.s;
  const hang = hangAt(f, starts);
  const [tx, ty] = toS(cam, TIP.x, TIP.y);
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      {/* the ledge sits in the out-of-focus zone of shot B (only the mixer is sharp): the splash takes that blur */}
      <Splash f={f} impacts={impacts} cam={cam} dur={dur} soft={1.4 * k} />
      {hang ? <Lens id={`hang-${tag}`} cam={cam} kind="pendant" cx={tx} cy={ty + hang.h * hang.r * k} rx={hang.r * hang.sx * k} ry={hang.r * hang.sy * k} h={hang.h * hang.r * k} wt={hang.wt * hang.r * k} soft={soft} /> : null}
      {starts.map((s, i) => {
        const t = f - s;
        if (t < 0 || t >= DROP_FALL) return null;
        // released at the belly centre of a fully necked drop; falls under gravity, wobbles once
        const y0 = TIP.y + 2.2 * R;
        const yb = y0 + 0.5 * G * t * t;
        const v = G * t;
        const rr = R * 0.92;
        const wob = Math.cos(t * 2.1) * Math.exp(-t / 1.8);
        const [cx, cy] = toS(cam, TIP.x, yb);
        const len = v * 0.5 * k;
        if (cy - len - rr * k > 1960) return null;
        const op = Math.max(0.34, Math.pow((2 * rr * k) / (2 * rr * k + len), 0.7));
        return <Lens key={i} id={`fall-${tag}-${i}`} cam={cam} kind="fall" cx={cx} cy={cy} rx={rr * (1 - 0.08 * wob) * k} ry={rr * (1 + 0.12 * wob) * k} len={len} soft={soft} opacity={op} />;
      })}
    </AbsoluteFill>
  );
};

/** «المشاهد توضيحية»: the drop is an added layer on a real photo. */
const IllustrativeTag: React.FC = () => (
  <div
    dir="rtl"
    lang="ar"
    style={{position: 'absolute', left: 60, top: 1440, height: 50, padding: '0 22px', borderRadius: 25, background: 'rgba(20,56,92,0.72)', color: '#FFFFFF', fontFamily: FONT, fontWeight: 500, fontSize: 28, lineHeight: '50px', opacity: 0.95}}
  >
    المشاهد توضيحية
  </div>
);

const Light: React.FC = () => (
  <>
    <AbsoluteFill style={{pointerEvents: 'none', background: 'radial-gradient(70% 45% at 88% 8%, rgba(242,166,90,0.16) 0%, rgba(242,166,90,0) 100%)', mixBlendMode: 'soft-light'}} />
    <AbsoluteFill style={{pointerEvents: 'none', background: 'radial-gradient(120% 85% at 45% 55%, rgba(0,0,0,0) 52%, rgba(0,0,0,0.42) 100%)'}} />
  </>
);

/** Shot A: the spout tip, extreme close-up. */
const camA = (f: number, cutA: number): Cam => {
  const k = lerp(f, [0, cutA], [0, 1]);
  return {
    px: TIP.x,
    py: TIP.y,
    tx: 520 - 10 * k + wobble(f / 11, 3) * 2.2,
    ty: 1080 + 12 * k + wobble(f / 13, 7) * 2.0,
    s: 2.55 + 0.2 * k,
  };
};
/** Shot B: the mixer, v5's framing, a short push-in from the cut. */
const camB = (f: number, cutA: number, dur: number): Cam => {
  const k = lerp(f, [cutA, dur], [0, 1]);
  const ease = 1 - Math.pow(1 - k, 2.2);
  const s = 1.1 + 0.2 * ease;
  return {px: ORIGIN.x, py: ORIGIN.y, tx: ORIGIN.x + lerp(f, [cutA, dur], [8, -4]) + wobble(f / 14, 11) * 1.2, ty: ORIGIN.y + lerp(f, [cutA, dur], [-6, 6]) + wobble(f / 12, 5) * 1.0, s};
};

export const MixerMacro: React.FC<{cutA: number; noteLandAt: number; dur: number; impacts: number[]}> = ({cutA, noteLandAt, dur, impacts}) => {
  const f = useCurrentFrame();
  const A = f < cutA;
  if (A) {
    const cam = camA(f, cutA);
    const breath = 0.35 * (1 + Math.sin(f / 9)); // a touch of focus breathing on the macro
    return (
      <AbsoluteFill style={{background: '#0B0C0E', overflow: 'hidden'}}>
        <PlateLayer cam={cam} src={STILL} rect={FULL_RECT} blur={12} />
        <PlateLayer cam={cam} src={MACRO} rect={MACRO_RECT} blur={11} />
        <PlateLayer cam={cam} src={MACRO} rect={MACRO_RECT} blur={1.2 + breath} mask={MACRO_MASK} />
        <Light />
        <DripLayer f={f} impacts={impacts} dur={dur} cam={cam} soft={1.7 + breath * 0.5} tag="a" />
        <Grain opacity={0.07} />
        <IllustrativeTag />
      </AbsoluteFill>
    );
  }
  const cam = camB(f, cutA, dur);
  const settle = lerp(f, [cutA, cutA + 5], [2.6, 0]);
  return (
    <AbsoluteFill style={{background: '#0B0C0E', overflow: 'hidden'}}>
      <PlateLayer cam={cam} src={STILL} rect={FULL_RECT} blur={4.6 * cam.s} />
      <PlateLayer cam={cam} src={STILL} rect={FULL_RECT} blur={settle * cam.s} mask={MASK} />
      {/* the note rides the mixer, in the same focus */}
      <AbsoluteFill style={{overflow: 'hidden'}}>
        <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transformOrigin: '0 0', transform: camTf(cam), filter: settle > 0 ? `blur(${settle}px)` : undefined}}>
          <NeckNote f={f} landAt={noteLandAt} />
        </div>
      </AbsoluteFill>
      <Light />
      <DripLayer f={f} impacts={impacts} dur={dur} cam={cam} soft={0.9 + settle * 0.5} tag="b" />
      <Grain opacity={0.06} />
      <IllustrativeTag />
    </AbsoluteFill>
  );
};
