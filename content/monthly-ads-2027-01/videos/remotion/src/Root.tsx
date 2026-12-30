import React from 'react';
import {Composition, Folder} from 'remotion';
import './lib/brand';
import {Day01, DAY01_FRAMES} from './days/Day01';
import {Day03, DAY03_FRAMES} from './days/Day03';
import {Day06, DAY06_FRAMES} from './days/Day06';
import {Day09, DAY09_FRAMES} from './days/Day09';
import {Day11, DAY11_FRAMES} from './days/Day11';
import {Day15, DAY15_FRAMES} from './days/Day15';
import {Day17, DAY17_FRAMES} from './days/Day17';
import {Day20, DAY20_FRAMES} from './days/Day20';
import {Day22, DAY22_FRAMES} from './days/Day22';
import {Day24, DAY24_FRAMES} from './days/Day24';
import {Day27, DAY27_FRAMES} from './days/Day27';
import {Day29, DAY29_FRAMES} from './days/Day29';
import {Day01v2, DAY01V2_FRAMES} from './v2/day01/Day01v2';
import {Day01v3, DAY01V3_FRAMES} from './v2/day01v3/Day01v3';
import {Day01v4, DAY01V4_FRAMES} from './v2/day01v4/Day01v4';

export const RemotionRoot: React.FC = () => (
  <>
  <Folder name="Towering-2027-01">
    <Composition id="Day01-LaterList" component={Day01} durationInFrames={DAY01_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Day03-ACFilterHeat" component={Day03} durationInFrames={DAY03_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Day06-NightDrip" component={Day06} durationInFrames={DAY06_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Day09-PhotoReport" component={Day09} durationInFrames={DAY09_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Day11-HeatSmell" component={Day11} durationInFrames={DAY11_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Day15-DoorPush" component={Day15} durationInFrames={DAY15_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Day17-MarbleShine" component={Day17} durationInFrames={DAY17_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Day20-PhotoSteps" component={Day20} durationInFrames={DAY20_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Day22-RamadanReady" component={Day22} durationInFrames={DAY22_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Day24-FloorGlass" component={Day24} durationInFrames={DAY24_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Day27-KitchenMixer" component={Day27} durationInFrames={DAY27_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Day29-WallTouchUp" component={Day29} durationInFrames={DAY29_FRAMES} fps={30} width={1080} height={1920} />
  </Folder>
  <Folder name="Towering-2027-01-v2">
    <Composition id="Day01v2" component={Day01v2} durationInFrames={DAY01V2_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Day01v3" component={Day01v3} durationInFrames={DAY01V3_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Day01v4" component={Day01v4} durationInFrames={DAY01V4_FRAMES} fps={30} width={1080} height={1920} />
  </Folder>
  </>
);
