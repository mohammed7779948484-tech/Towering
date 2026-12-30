import React from 'react';
import {Composition} from 'remotion';
import {Day09v2, DAY09V2_FRAMES} from './Day09v2';

/** Day 09 v2 has its own root so it can render without touching src/Root.tsx. */
export const Day09v2Root: React.FC = () => (
  <Composition id="Day09v2" component={Day09v2} durationInFrames={DAY09V2_FRAMES} fps={30} width={1080} height={1920} />
);
