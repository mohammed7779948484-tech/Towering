import React from 'react';
import {AbsoluteFill, Freeze, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {HOUSE_GRADE, Slot} from './shots';
import {lerp} from '../lib/motion';

const FPS = 30;

/** Frames to trim off the clip file so the slot opens on `inSrc`. */
export const trimOf = (s: Slot) => Math.max(0, Math.round((s.inSrc - s.fileStartSrc) * FPS));

/** The bare graded video of a slot, full frame (1080x1920, cover). Use inside a Sequence. */
export const SlotVideo: React.FC<{slot: Slot; dur: number; blur?: number; dim?: number; style?: React.CSSProperties}> = ({slot, dur, blur = 0, dim = 0, style}) => {
  const f = useCurrentFrame();
  const g = slot.grade ?? {};
  const [s0, s1] = g.push ?? [1, 1];
  const s = lerp(f, [0, Math.max(1, dur)], [s0, s1]);
  const filter = [HOUSE_GRADE, g.extra ?? '', blur > 0 ? `blur(${blur}px)` : '', dim > 0 ? `brightness(${1 - dim})` : ''].join(' ').trim();
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000', ...style}}>
      <AbsoluteFill style={{transform: `translate(${g.dx ?? 0}px, ${g.dy ?? 0}px) scale(${s * (blur > 0 ? 1.08 : 1)})`, transformOrigin: g.origin ?? '50% 50%'}}>
        <OffthreadVideo
          src={staticFile(slot.file)}
          muted
          trimBefore={trimOf(slot)}
          playbackRate={slot.playbackRate ?? 1}
          style={{width: 1080, height: 1920, objectFit: 'cover', filter}}
        />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/**
 * A real shot placed on the film timeline [from, to). `holdTo` keeps showing the slot's last
 * frame (a freeze) until that frame, for a wipe that needs a few frames more than the clip has.
 */
export const RealShot: React.FC<{slot: Slot; from: number; to: number; holdTo?: number; name?: string; children?: React.ReactNode; blur?: number; dim?: number}> = ({slot, from, to, holdTo, name, children, blur, dim}) => {
  const dur = to - from;
  const total = (holdTo ?? to) - from;
  return (
    <Sequence name={name ?? `real: ${slot.id} (${slot.source} ${slot.inSrc.toFixed(2)}s)`} from={from} durationInFrames={total}>
      <Freeze frame={dur - 1} active={(fr) => fr >= dur}>
        <SlotVideo slot={slot} dur={dur} blur={blur} dim={dim} />
      </Freeze>
      {children}
    </Sequence>
  );
};
