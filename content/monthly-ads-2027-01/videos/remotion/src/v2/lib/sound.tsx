import React from 'react';
import {interpolate, staticFile, useCurrentFrame} from 'remotion';
import {Audio} from '@remotion/media';
import {clamp, dbToGain} from './motion';

export type Cue = {
  /** file under public/<dir>/sfx/ without extension */
  sfx: string;
  /** picture frame the sound's onset lands on */
  at: number;
  gainDb: number;
  /** frames between file start and the audible onset (measured), so the onset lands on `at` */
  lead?: number;
  rate?: number;
  why: string;
};

/**
 * Places every effect from a cue list on the timeline. Each cue is one real object's sound
 * on one picture frame; nothing here is a decorative whoosh unless the cue says why.
 */
export const CueTrack: React.FC<{dir: string; cues: Cue[]}> = ({dir, cues}) => (
  <>
    {cues.map((c, i) => (
      <Audio
        key={i}
        name={`${c.sfx} @${c.at} (${c.why})`}
        src={staticFile(`${dir}/sfx/${c.sfx}.wav`)}
        from={Math.max(0, c.at - (c.lead ?? 0))}
        volume={dbToGain(c.gainDb)}
        playbackRate={c.rate ?? 1}
      />
    ))}
  </>
);

/** Music bed with a keyframed gain curve (dB), e.g. near-silence in the hook so the drip lands. */
export const MusicBed: React.FC<{src: string; frames: number[]; db: number[]}> = ({src, frames, db}) => {
  const frame = useCurrentFrame();
  const g = interpolate(frame, frames, db, clamp);
  return <Audio name="music bed" src={staticFile(src)} volume={dbToGain(g)} />;
};
