import React from 'react';
import {C} from '../lib/brand';
import {ACUnit} from './AC';

/**
 * The split AC from AC.tsx with a dusty "smell" drawn over it: wavy grey-brown wisps rising out of the
 * air outlet and a few floating specks. `smell` 0..1 fades the wisps, `t` drives the drift.
 * Same props as ACUnit plus `smell` and `fresh` (0..1, light blue clean-air lines once cleaned).
 */
export const ACSmell: React.FC<{
  t: number;
  width?: number;
  heat?: number;
  lift?: number;
  dust?: number;
  wash?: number;
  smell?: number;
  fresh?: number;
}> = ({t, width = 800, smell = 1, fresh = 0, ...ac}) => {
  const h = (width * 700) / 720;
  return (
    <div style={{position: 'relative', width, height: h}}>
      <ACUnit t={t} width={width} {...ac} />
      <svg width={width} height={h} viewBox="0 -260 720 700" style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
        {[0, 1, 2, 3].map((k) => {
          const x = 170 + k * 125;
          const drift = ((t * 1.4 + k * 23) % 60) / 60;
          return (
            <path
              key={k}
              d={`M${x} ${300 + 90 * (1 - drift)} c 26 -30 -26 -60 0 -90 c 26 -30 -26 -60 0 -90`}
              transform={`translate(0 ${-drift * 40})`}
              fill="none"
              stroke="#B9A88E"
              strokeWidth={14}
              strokeLinecap="round"
              opacity={smell * (0.85 - Math.abs(drift - 0.5)) }
            />
          );
        })}
        {Array.from({length: 14}, (_, i) => {
          const ph = ((t * 0.9 + i * 17) % 90) / 90;
          const x = 140 + ((i * 47) % 440) + Math.sin((t + i * 9) / 12) * 14;
          const y = 360 - ph * 200;
          return <circle key={i} cx={x} cy={y} r={5 + (i % 4) * 2} fill="#8E8170" opacity={smell * (1 - ph) * 0.8} />;
        })}
        {[0, 1, 2].map((k) => (
          <path
            key={`f${k}`}
            d={`M${200 + k * 160} 300 q 26 36 0 72 q -26 36 0 72`}
            fill="none"
            stroke="#9CC3E6"
            strokeWidth={12}
            strokeLinecap="round"
            strokeDasharray="36 28"
            strokeDashoffset={-(t * 3 + k * 20)}
            opacity={fresh * (0.85 - k * 0.1)}
          />
        ))}
      </svg>
    </div>
  );
};

/** A plain "nose wrinkle" free stand-in for smell: three wavy lines in a round badge. */
export const SmellBadge: React.FC<{size?: number; p?: number}> = ({size = 150, p = 1}) => (
  <svg width={size} height={size} viewBox="0 0 100 100" style={{opacity: p, scale: `${0.6 + 0.4 * p}`, flex: 'none'}}>
    <circle cx={50} cy={50} r={46} fill={C.white} />
    {[30, 50, 70].map((x) => (
      <path key={x} d={`M${x} 76 c 8 -9 -8 -18 0 -27 c 8 -9 -8 -18 0 -27`} fill="none" stroke="#9A8A72" strokeWidth={6} strokeLinecap="round" />
    ))}
  </svg>
);
