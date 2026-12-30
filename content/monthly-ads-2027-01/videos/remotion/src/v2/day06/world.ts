/*
 * Day 06 world: one continuous night house, drawn in world units (1 cm = 20 u, floor at y = 0, ceiling at
 * y = -6000). Left to right: master bathroom (vanity, basin, single-lever chrome basin mixer, mirror, high
 * mashrabiya window), the bathroom wall cut in section, the corridor (console, dallah, framed sadu weave),
 * the bedroom wall cut, the bedroom (nightstand with the phone and a glass of water, bed seen from its foot,
 * mashrabiya window over the headboard). Every drawing component reads these constants.
 */

export const N = {
  ink: '#050C18',
  deep: '#0A1628',
  wallTop: '#0E1E36',
  wallLow: '#1B3358',
  moon: '#9FB6D9',
  glow: '#CFE3FF',
  warm: '#FFD9B0',
  stone: '#5D7193',
};

/** where the drop leaves the aerator and where it lands in the basin */
export const LIP = {x: 52, y: -2096};
export const HIT = {x: 52, y: -1780};

/** the mixer (base plate centre x, body edges) */
export const MIX = {cx: 260, x0: 210, x1: 310, base: -1868, bodyTop: -2190, nutTop: -2224, capTop: -2250, stemTop: -2282};
/** the nightstand phone and the glass */
export const NIGHT = {phone: {x: 5930, y: -1236}, glass: {x: 6270, y: -1262}};

// ---------------------------------------------------------------------------------------------------
// The drip clock. Impacts are the hook drips and the two whispered «تِك» (timeline.json), then the
// drips the bedroom hears (3.73 / 4.46 / 5.19 s: far, off screen). After the lever goes back on
// (6.98 s, f 209) there is no drop at all: the fix is the silence.
// ---------------------------------------------------------------------------------------------------
export const IMPACTS = [2, 23, 45, 65, 90, 112, 134, 156];
export const FALL = 7; // frames from release to impact
const G = (2 * (HIT.y - LIP.y)) / (FALL * FALL);
export const LEVER_ON = 209; // mixer-handle click (6.98 s)

export type DropState = {mode: 'none' | 'form' | 'fall'; y: number; size: number; stretch: number};

export const dropAt = (f: number): DropState => {
  for (let i = 0; i < IMPACTS.length; i++) {
    const I = IMPACTS[i];
    const r = I - FALL;
    const prev = i === 0 ? -40 : IMPACTS[i - 1];
    if (f >= r && f < I) {
      const t = f - r;
      return {mode: 'fall', y: LIP.y + 0.5 * G * t * t, size: 1, stretch: 1 + 0.05 * t};
    }
    if (f >= prev + 2 && f < r) {
      const k = (f - (prev + 2)) / (r - prev - 2);
      const s = Math.pow(k, 0.7);
      return {mode: 'form', y: LIP.y, size: 0.25 + 0.75 * s, stretch: 1 + 0.35 * k * k};
    }
  }
  // the fix shot: a drop swells at the lip and hangs, then is drawn back up when the lever seats
  if (f >= 157 && f < LEVER_ON + 10) {
    const grow = Math.min(1, (f - 157) / 18);
    const back = f < LEVER_ON ? 0 : (f - LEVER_ON) / 10;
    const tremble = 1 + 0.03 * Math.sin(f * 0.9);
    const size = (0.3 + 0.55 * Math.pow(grow, 0.7)) * (1 - back * back) * tremble;
    return {mode: size > 0.02 ? 'form' : 'none', y: LIP.y, size, stretch: 1 + 0.25 * grow * (1 - back)};
  }
  return {mode: 'none', y: 0, size: 0, stretch: 1};
};

/**
 * Sound rings. The hook rings are slow and close (the frame is a macro). From the first whispered «تِك»
 * the rings are fast: each one rolls out of the bathroom, down the corridor and reaches the nightstand
 * on a far-drip frame (3.73 / 4.46 / 5.19 s), where the glass trembles.
 */
export type Ring = {t0: number; v: number; life: number; a: number};
export const RINGS: Ring[] = [
  {t0: 2, v: 26, life: 36, a: 0.95},
  {t0: 23, v: 26, life: 36, a: 0.9},
  {t0: 45, v: 26, life: 36, a: 0.9},
  {t0: 65, v: 130, life: 62, a: 0.9},
  {t0: 90, v: 139, life: 60, a: 0.85},
  {t0: 112, v: 139, life: 60, a: 0.8},
];
/** frames a ring reaches the glass on the nightstand */
export const GLASS_HITS = [112, 134, 156];
