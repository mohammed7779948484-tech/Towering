import {loadFont} from '@remotion/fonts';
import {staticFile} from 'remotion';

// Brand tokens: same values as ../../design/_render/templates/brand.css (toolkit/design-system.md).
export const C = {
  navy: '#14385C',
  deep: '#0C2440',
  soft: '#1E4A75',
  orange: '#DB5224',
  orangeSoft: '#F3B79F',
  white: '#FFFFFF',
  mist: '#EEF2F6',
  ink: '#0F2238',
  muted: '#5A6B7D',
  dust: '#9A8F80',
};

export const FONT = 'Plex Arabic';

// 9:16 safe zone (keep text and logo inside): top 220, bottom 420, left 60, right 150.
export const SAFE = {top: 220, bottom: 420, left: 60, right: 150};
export const SAFE_W = 1080 - SAFE.left - SAFE.right; // 870
export const SAFE_H = 1920 - SAFE.top - SAFE.bottom; // 1280

const weights: [string, string][] = [
  ['400', 'Regular'],
  ['500', 'Medium'],
  ['600', 'SemiBold'],
  ['700', 'Bold'],
];
// loadFont blocks the render until each weight has loaded.
for (const [weight, name] of weights) {
  loadFont({family: FONT, url: staticFile(`fonts/IBMPlexSansArabic-${name}.ttf`), weight});
}
