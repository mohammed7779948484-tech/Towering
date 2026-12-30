/*
 * Day 06 v3 world: one continuous night house, drawn in world units (1 cm = 20 u, floor at y = 0, ceiling at
 * y = -6000). Left to right: master bathroom (vanity, basin, single-lever chrome basin mixer, mirror, high
 * window), the bathroom wall cut in section, the corridor (console, dallah, framed sadu weave), the bedroom
 * wall cut, the bedroom (nightstand with the phone and a glass of water, bed seen from its foot, window over
 * the headboard). Every drawing component reads these constants.
 */

export const N = {
  ink: '#08111F',
  deep: '#0E1C33',
  wallTop: '#1C3052',
  wallLow: '#34507A',
  moon: '#A9C0E2',
  glow: '#D6E6FF',
  warm: '#FFD9B0',
  stone: '#6B80A3',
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
// drips the bedroom hears (3.73 / 4.46 / 5.19 s: far, off screen). From the fix shot on (f 171) there is
// no drop at all: the technician has the water off, and after the new cartridge the spout stays dry.
// ---------------------------------------------------------------------------------------------------
export const IMPACTS = [2, 23, 45, 65, 90, 112, 134, 156];
export const FALL = 7; // frames from release to impact
const G = (2 * (HIT.y - LIP.y)) / (FALL * FALL);

export type DropState = {mode: 'none' | 'form' | 'fall'; y: number; size: number; stretch: number};

export const dropAt = (f: number): DropState => {
  if (f >= 160) return {mode: 'none', y: 0, size: 0, stretch: 1};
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
  return {mode: 'none', y: 0, size: 0, stretch: 1};
};

/** frames a far drip "reaches" the glass on the nightstand (its water trembles: the only echo of the drip) */
export const GLASS_HITS = [112, 134, 156];
