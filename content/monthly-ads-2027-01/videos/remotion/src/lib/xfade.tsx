import React from 'react';
import {AbsoluteFill, getStaticFiles, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {Audio} from '@remotion/media';
import {rise} from './anim';

/**
 * Transitions without the dip to an empty navy frame (days 11, 15, 17, 20).
 * Each scene after the first starts OVERLAP frames before its slot and enters over the scene below it,
 * which stays fully visible underneath, so every frame shows a scene. No scene fades out.
 */
export const OVERLAP = 9;

type Enter = 'fade' | 'push' | 'rise' | 'none';

/** One scene's enter animation (local frames). `push` slides in from the left, the RTL "next page" direction. */
export const XScene: React.FC<{children: React.ReactNode; enter?: Enter; dur?: number}> = ({children, enter = 'push', dur = OVERLAP}) => {
  const frame = useCurrentFrame();
  if (enter === 'none') return <AbsoluteFill>{children}</AbsoluteFill>;
  const p = rise(frame, 0, dur);
  const style: React.CSSProperties = {opacity: p};
  if (enter === 'push') style.translate = `${(1 - p) * -120}px 0px`;
  if (enter === 'rise') {
    style.translate = `0px ${(1 - p) * 80}px`;
    style.scale = `${1.03 - 0.03 * p}`;
  }
  return <AbsoluteFill style={style}>{children}</AbsoluteFill>;
};

/**
 * Lays scenes on a timeline given in seconds: [{at, el, enter}]. Scene i runs from its `at` (minus OVERLAP
 * for every scene but the first) until the film ends; later scenes paint on top.
 */
export const Timeline: React.FC<{fps: number; total: number; scenes: {name: string; at: number; el: React.ReactNode; enter?: Enter}[]}> = ({
  fps,
  total,
  scenes,
}) => (
  <>
    {scenes.map((s, i) => {
      const start = Math.round(s.at * fps);
      const from = i === 0 ? 0 : start - OVERLAP;
      const next = scenes[i + 1];
      // Keep each scene mounted until the next one has fully covered it.
      const end = next ? Math.round(next.at * fps) : total;
      return (
        <Sequence key={s.name} name={s.name} from={from} durationInFrames={end - from}>
          <XScene enter={i === 0 ? 'none' : s.enter ?? 'push'}>{s.el}</XScene>
        </Sequence>
      );
    })}
  </>
);

/** Plays public/audio/<day>.wav when scripts/make_audio_b1.py has made it; silent otherwise. */
export const OptionalBed: React.FC<{day: string}> = ({day}) => {
  const has = getStaticFiles().some((f) => f.name === `audio/${day}.wav`);
  return has ? <Audio src={staticFile(`audio/${day}.wav`)} volume={1} /> : null;
};
