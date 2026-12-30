import React from 'react';
import {Composition} from 'remotion';
import {Day03v3, DAY03V3_FRAMES} from './Day03v3';

/** Day 03 v3 has its own root so it renders without touching src/Root.tsx (other editors work there). */
export const Day03Root: React.FC = () => (
  <Composition id="Day03v3" component={Day03v3} durationInFrames={DAY03V3_FRAMES} fps={30} width={1080} height={1920} />
);
