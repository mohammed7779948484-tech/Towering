import React from 'react';
import {staticFile} from 'remotion';
import {Audio} from '@remotion/media';

/**
 * Original synthesized bed (and, on day 06, drip plinks) made by scripts/make_audio.py.
 * No licensed music. Quiet on purpose: most people watch with sound off and the text carries the ad.
 */
export const SoundBed: React.FC<{day: string}> = ({day}) => <Audio src={staticFile(`audio/${day}.wav`)} volume={1} />;
