import React from 'react';
import {Composition, registerRoot} from 'remotion';
import '../../lib/brand';
import {Day01v6, DAY01V6_FRAMES} from './Day01v6';

/* Own entry point for Day01v6, so it renders without touching src/Root.tsx (other editors work there). */
const Root: React.FC = () =>
  React.createElement(Composition, {id: 'Day01v6', component: Day01v6, durationInFrames: DAY01V6_FRAMES, fps: 30, width: 1080, height: 1920});

registerRoot(Root);
