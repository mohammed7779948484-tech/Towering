import React from 'react';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../../lib/brand';
import {clamp, lerp, springIn} from './motion';
import {interpolate} from 'remotion';

export type TWord = {
  /** the word as written (Arabic is never split below the word) */
  w: string;
  /** frame it enters (from timeline.json, never hard-coded seconds) */
  at: number;
  /** key word: sweeps to orange and grows on `at + hotDelay` */
  hot?: boolean;
};

/**
 * Word-timed Arabic line. Each word rises 40 px, fades and un-blurs on its own frame
 * (bible §6 rule 1); a hot word sweeps to orange right→left with a clip wipe and grows 8 %.
 * `out` makes the words leave upward, staggered, 8 frames each (exits are motivated by the
 * move that calls this).
 */
export const TimedLine: React.FC<{
  words: TWord[];
  size: number;
  weight?: number;
  color?: string;
  hotColor?: string;
  out?: number;
  outDy?: number;
  align?: 'right' | 'center' | 'left';
  lineHeight?: number;
  style?: React.CSSProperties;
  shadow?: string;
}> = ({words, size, weight = 700, color = C.navy, hotColor = C.orange, out, outDy = -40, align = 'right', lineHeight = 1.3, style, shadow}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  return (
    <div
      dir="rtl"
      lang="ar"
      style={{fontFamily: FONT, fontSize: size, fontWeight: weight, color, lineHeight, textAlign: align, textShadow: shadow, ...style}}
    >
      {words.map((wd, i) => {
        const p = springIn(frame, wd.at, fps);
        const o = out === undefined ? 0 : interpolate(frame, [out + i * 2, out + i * 2 + 8], [0, 1], clamp);
        const sweep = wd.hot ? lerp(frame, [wd.at + 2, wd.at + 10], [0, 1]) : 0;
        const grow = wd.hot ? 1 + 0.08 * lerp(frame, [wd.at + 2, wd.at + 10], [0, 1]) : 1;
        return (
          <React.Fragment key={i}>
            <span
              style={{
                display: 'inline-block',
                position: 'relative',
                opacity: Math.min(p, 1 - o),
                translate: `0px ${(1 - p) * 40 + o * outDy}px`,
                filter: `blur(${(1 - p) * 8 + o * 6}px)`,
                scale: `${grow}`,
              }}
            >
              {wd.w}
              {wd.hot ? (
                <span
                  aria-hidden
                  style={{
                    position: 'absolute',
                    inset: 0,
                    color: hotColor,
                    clipPath: `inset(0 0 0 ${(1 - sweep) * 100}%)`,
                    whiteSpace: 'nowrap',
                  }}
                >
                  {wd.w}
                </span>
              ) : null}
            </span>
            {i < words.length - 1 ? ' ' : null}
          </React.Fragment>
        );
      })}
    </div>
  );
};

/** «المشاهد توضيحية»: 30 px, bottom-left inside the safe zone, the whole film (bible §3). */
export const IllustratedLabel: React.FC<{color?: string; text?: string; top?: number}> = ({color = 'rgba(20,56,92,0.62)', text = 'المشاهد توضيحية', top = 1452}) => (
  <div
    dir="rtl"
    lang="ar"
    style={{
      position: 'absolute',
      left: 60,
      top,
      fontFamily: FONT,
      fontSize: 30,
      fontWeight: 500,
      color,
      lineHeight: 1.3,
      whiteSpace: 'nowrap',
    }}
  >
    {text}
  </div>
);
