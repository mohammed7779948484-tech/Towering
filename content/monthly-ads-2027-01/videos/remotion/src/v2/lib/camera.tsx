import React from 'react';
import {HOUSE} from './motion';

/**
 * One camera on a world drawn in its own units. (x, y) is the world point at the screen centre,
 * s the zoom (1 = world units are screen pixels). Keys are frames; segments ease on the
 * arriving key's curve; zoom interpolates in log space so a big pull-out feels even.
 */
export type CamKey = {f: number; x: number; y: number; s: number; ease?: (t: number) => number};
export type Cam = {x: number; y: number; s: number};

export const W = 1080;
export const H = 1920;

export const camAt = (keys: CamKey[], f: number, drift = true): Cam => {
  let c: Cam;
  if (f <= keys[0].f) c = {...keys[0]};
  else if (f >= keys[keys.length - 1].f) c = {...keys[keys.length - 1]};
  else {
    let i = 0;
    while (keys[i + 1].f <= f) i++;
    const a = keys[i];
    const b = keys[i + 1];
    const t = (b.ease ?? HOUSE)((f - a.f) / (b.f - a.f));
    c = {
      x: a.x + (b.x - a.x) * t,
      y: a.y + (b.y - a.y) * t,
      s: Math.exp(Math.log(a.s) + (Math.log(b.s) - Math.log(a.s)) * t),
    };
  }
  if (drift) {
    // ±6 px screen drift on a 4 s sine so no frame is ever locked (bible §4).
    c.x += (6 * Math.sin((f / 120) * Math.PI * 2)) / c.s;
    c.y += (5 * Math.cos((f / 120) * Math.PI * 2 + 0.7)) / c.s;
  }
  return c;
};

/** Camera speed in screen px per frame (for motion blur on fast moves). */
export const camSpeed = (keys: CamKey[], f: number) => {
  const a = camAt(keys, f - 0.5, false);
  const b = camAt(keys, f + 0.5, false);
  const dx = (b.x - a.x) * b.s;
  const dy = (b.y - a.y) * b.s;
  const ds = Math.abs(Math.log(b.s) - Math.log(a.s)) * 900; // zoom contributes as edge speed
  return {dx, dy, ds};
};

/** World point -> screen point. */
export const project = (c: Cam, wx: number, wy: number) => ({
  x: W / 2 + (wx - c.x) * c.s,
  y: H / 2 + (wy - c.y) * c.s,
});

/** SVG transform for a layer with parallax factor p (1 = locked to the world). */
export const layerTransform = (c: Cam, p = 1) => {
  const s = Math.pow(c.s, p);
  const x = W / 2 + (c.x - W / 2) * p;
  const y = H / 2 + (c.y - H / 2) * p;
  return `translate(${W / 2} ${H / 2}) scale(${s}) translate(${-x} ${-y})`;
};

/** Full-frame SVG with a camera-bound group. Children draw in world units. */
export const WorldSvg: React.FC<{cam: Cam; p?: number; children: React.ReactNode; style?: React.CSSProperties}> = ({
  cam,
  p = 1,
  children,
  style,
}) => (
  <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', inset: 0, ...style}}>
    <g transform={layerTransform(cam, p)}>{children}</g>
  </svg>
);
