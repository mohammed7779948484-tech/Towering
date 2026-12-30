import React from 'react';
import {Composition} from 'remotion';
import {DAY06_FRAMES, Day06v2} from './Day06';

/** Day 06 v2 has its own root so it renders without touching src/Root.tsx (other editors work there). */
export const Root06: React.FC = () => (
  <Composition id="Day06v2" component={Day06v2} durationInFrames={DAY06_FRAMES} fps={30} width={1080} height={1920} />
);
