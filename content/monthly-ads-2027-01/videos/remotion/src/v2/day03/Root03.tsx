import React from 'react';
import {Composition} from 'remotion';
import {Day03v2, DAY03_FRAMES} from './Day03v2';

/** Day 03 v2 has its own root so it renders without touching src/Root.tsx (other editors work there). */
export const Day03Root: React.FC = () => (
  <Composition id="Day03v2" component={Day03v2} durationInFrames={DAY03_FRAMES} fps={30} width={1080} height={1920} />
);
