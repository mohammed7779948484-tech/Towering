import React from 'react';
import {Composition} from 'remotion';
import {Day09v3, DAY09V3_FRAMES} from './Day09v3';

/** Day 09 v3 has its own root so it renders without touching src/Root.tsx. */
export const Day09v3Root: React.FC = () => (
  <Composition id="Day09v3" component={Day09v3} durationInFrames={DAY09V3_FRAMES} fps={30} width={1080} height={1920} />
);
