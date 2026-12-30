/**
 * Reader for the sound team's timeline.json (bible §8). Animators never hard-code a word time:
 * they ask for a word's frame here. Cuts land 2 frames before the anchor word (CUT_LEAD).
 */
export type TLWord = {text: string; start: number; end: number; line: number};
export type Timeline = {
  film_length_s: number;
  end_card_from_s: number;
  lines: {line: number; speech_start: number; speech_end: number}[];
  words: TLWord[];
};

export const CUT_LEAD = 2;

export const makeTimeline = (tl: Timeline, fps = 30) => {
  const strip = (s: string) => s.replace(/[\u064B-\u0652\u0640…؟?،,.:!]/g, '');
  /** frame of a word: by line and its text (diacritics and punctuation ignored); nth = occurrence */
  const word = (line: number, text: string, edge: 'start' | 'end' = 'start', nth = 0) => {
    const hits = tl.words.filter((w) => w.line === line && strip(w.text) === strip(text));
    const w = hits[nth];
    if (!w) throw new Error(`timeline: no word «${text}» on line ${line}`);
    return Math.round(w[edge] * fps);
  };
  const line = (n: number, edge: 'start' | 'end' = 'start') => {
    const l = tl.lines.find((x) => x.line === n)!;
    return Math.round((edge === 'start' ? l.speech_start : l.speech_end) * fps);
  };
  return {
    word,
    line,
    /** the cut / camera arrival for a word: 2 frames before it */
    cut: (lineN: number, text: string) => word(lineN, text) - CUT_LEAD,
    frames: Math.round(tl.film_length_s * fps),
    endCard: Math.round(tl.end_card_from_s * fps),
  };
};
