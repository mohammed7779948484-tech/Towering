import React from 'react';
import {Composition, registerRoot} from 'remotion';
import '../../lib/brand';
import {Day01v5, DAY01V5_FRAMES} from './Day01v5';

/* Own entry point for Day01v5, so it renders without touching src/Root.tsx (other editors work there). */
const Root: React.FC = () =>
  React.createElement(Composition, {id: 'Day01v5', component: Day01v5, durationInFrames: DAY01V5_FRAMES, fps: 30, width: 1080, height: 1920});

registerRoot(Root);
