import React, {useState} from 'react';
import {continueRender, delayRender, staticFile} from 'remotion';

/*
 * The drawn AC filter (procedural art from tools/make_assets.py, no AI): coil fins behind a nylon mesh,
 * plastic ribs, and a separate RGBA layer of summer dust. `wash` (0 -> ~1.15) eats the dust away along a
 * precomputed wash-order map, so the edge is ragged and spreads from where the real spray is.
 * The threshold is an SVG mask: luminance = 1 + slope * (v - wash), so wash 0 keeps every grain.
 */

const D = 'v2/day-03/';
export const FW = 1350;
export const FH = 2400;

const cache = new Set<string>();

/** Keeps the frame from being captured until every image is decoded (SVG <image> is not tracked by Remotion). */
export const usePreload = (files: string[]) => {
  useState(() => {
    const todo = files.filter((f) => !cache.has(f));
    if (todo.length === 0) return 0;
    const h = delayRender(`preload ${todo.join(', ')}`);
    Promise.all(
      todo.map(
        (f) =>
          new Promise<void>((res, rej) => {
            const i = new Image();
            i.onload = () => i.decode().then(() => res(), () => res());
            i.onerror = () => rej(new Error(`could not load ${f}`));
            i.src = staticFile(f);
          }),
      ),
    ).then(() => {
      todo.forEach((f) => cache.add(f));
      continueRender(h);
    });
    return 0;
  });
};

const WashMask: React.FC<{id: string; map: string; w: number; h: number; wash: number; slope?: number; inverse?: boolean}> = ({id, map, w, h, wash, slope = 7, inverse}) => (
  <defs>
    {inverse ? (
      <>
        <filter id={`thri-${id}`} colorInterpolationFilters="sRGB" x="0" y="0" width="100%" height="100%">
          <feComponentTransfer>
            <feFuncR type="linear" slope={-slope} intercept={slope * wash} />
            <feFuncG type="linear" slope={-slope} intercept={slope * wash} />
            <feFuncB type="linear" slope={-slope} intercept={slope * wash} />
          </feComponentTransfer>
        </filter>
        <mask id={`mi-${id}`} maskUnits="userSpaceOnUse" x={0} y={0} width={w} height={h}>
          <image href={staticFile(map)} width={w} height={h} preserveAspectRatio="none" filter={`url(#thri-${id})`} />
        </mask>
      </>
    ) : null}
    <filter id={`thr-${id}`} colorInterpolationFilters="sRGB" x="0" y="0" width="100%" height="100%">
      <feComponentTransfer>
        <feFuncR type="linear" slope={slope} intercept={1 - slope * wash} />
        <feFuncG type="linear" slope={slope} intercept={1 - slope * wash} />
        <feFuncB type="linear" slope={slope} intercept={1 - slope * wash} />
      </feComponentTransfer>
    </filter>
    <mask id={`m-${id}`} maskUnits="userSpaceOnUse" x={0} y={0} width={w} height={h}>
      <image href={staticFile(map)} width={w} height={h} preserveAspectRatio="none" filter={`url(#thr-${id})`} />
    </mask>
  </defs>
);

/** The whole filter in its own 1350x2400 units; place and transform it with the parent. */
export const FilterArt: React.FC<{id: string; wash?: number; dust?: number; style?: React.CSSProperties}> = ({id, wash = 0, dust = 1, style}) => {
  usePreload([D + 'filter-clean.png', D + 'filter-wet.png', D + 'filter-dust.png', D + 'filter-wash.png']);
  return (
    <svg width={FW} height={FH} viewBox={`0 0 ${FW} ${FH}`} style={{position: 'absolute', left: 0, top: 0, ...style}}>
      <WashMask id={id} map={D + 'filter-wash.png'} w={FW} h={FH} wash={wash} inverse />
      <image href={staticFile(D + 'filter-clean.png')} width={FW} height={FH} />
      {wash > 0 ? <image href={staticFile(D + 'filter-wet.png')} width={FW} height={FH} mask={wash < 1.3 ? `url(#mi-${id})` : undefined} /> : null}
      {dust > 0 && wash < 1.3 ? <image href={staticFile(D + 'filter-dust.png')} width={FW} height={FH} opacity={dust} mask={wash > 0 ? `url(#m-${id})` : undefined} /> : null}
    </svg>
  );
};

/** Dust film laid over the real A02 inset, washed off from the gun's nozzle outward. */
export const InsetDust: React.FC<{id: string; w: number; h: number; wash: number}> = ({id, w, h, wash}) => {
  usePreload([D + 'inset-dust.png', D + 'inset-wash.png']);
  if (wash > 1.2) return null;
  return (
    <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{position: 'absolute', left: 0, top: 0}}>
      <WashMask id={id} map={D + 'inset-wash.png'} w={w} h={h} wash={wash} slope={6} />
      <image href={staticFile(D + 'inset-dust.png')} width={w} height={h} preserveAspectRatio="none" mask={wash > 0 ? `url(#m-${id})` : undefined} />
    </svg>
  );
};
