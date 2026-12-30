import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';

/**
 * Film grain: fractal noise re-seeded every 2 frames, 5 % (bible §3).
 * Luminance-only so it never tints the brand colours.
 */
export const Grain: React.FC<{opacity?: number}> = ({opacity = 0.05}) => {
  const frame = useCurrentFrame();
  const seed = Math.floor(frame / 2);
  return (
    <AbsoluteFill style={{pointerEvents: 'none', opacity, mixBlendMode: 'overlay'}}>
      <svg width={1080} height={1920}>
        <filter id={`grain-${seed}`} x="0" y="0" width="100%" height="100%">
          <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={seed} stitchTiles="stitch" />
          <feColorMatrix type="saturate" values="0" />
          <feComponentTransfer>
            <feFuncR type="linear" slope="1.6" intercept="-0.3" />
            <feFuncG type="linear" slope="1.6" intercept="-0.3" />
            <feFuncB type="linear" slope="1.6" intercept="-0.3" />
          </feComponentTransfer>
        </filter>
        <rect width="1080" height="1920" filter={`url(#grain-${seed})`} />
      </svg>
    </AbsoluteFill>
  );
};

/** Soft vignette that keeps the eye inside the frame. */
export const Vignette: React.FC<{strength?: number; color?: string}> = ({strength = 0.28, color = '20,18,30'}) => (
  <AbsoluteFill
    style={{
      pointerEvents: 'none',
      background: `radial-gradient(120% 85% at 50% 45%, rgba(${color},0) 55%, rgba(${color},${strength}) 100%)`,
    }}
  />
);

/**
 * Directional motion blur for a fast camera move: an SVG gaussian with separate x/y deviation,
 * applied to the wrapped layer only while the move is fast.
 */
export const MoveBlur: React.FC<{id: string; dx: number; dy: number; children: React.ReactNode}> = ({id, dx, dy, children}) => {
  const sx = Math.min(9, Math.abs(dx) * 0.16);
  const sy = Math.min(9, Math.abs(dy) * 0.16);
  if (sx < 1 && sy < 1) return <AbsoluteFill>{children}</AbsoluteFill>;
  return (
    <AbsoluteFill>
      <svg width={0} height={0} style={{position: 'absolute'}}>
        <filter id={id} x="-5%" y="-5%" width="110%" height="110%">
          <feGaussianBlur stdDeviation={`${sx.toFixed(2)} ${sy.toFixed(2)}`} />
        </filter>
      </svg>
      <AbsoluteFill style={{filter: `url(#${id})`}}>{children}</AbsoluteFill>
    </AbsoluteFill>
  );
};
