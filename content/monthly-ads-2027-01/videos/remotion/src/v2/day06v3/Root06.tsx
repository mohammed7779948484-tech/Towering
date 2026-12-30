import React from 'react';
import {Composition} from 'remotion';
import {DAY06_FRAMES, Day06v3} from './Day06';

/** Day 06 v3 has its own root so it renders without touching src/Root.tsx (other editors work there). */
export const Root06v3: React.FC = () => (
  <Composition id="Day06v3" component={Day06v3} durationInFrames={DAY06_FRAMES} fps={30} width={1080} height={1920} />
);
