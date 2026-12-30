"""Audio beds for days 22, 24, 27, 29 (same original pad as make_audio.py, plus a few synthesized sounds).

Run: python3 -I scripts/make_audio_b2.py   (from videos/remotion/)
Writes public/audio/day-22.wav, day-24.wav, day-27.wav, day-29.wav. No licensed music, no samples.
The films play silent if a file is missing (src/lib/xfade.tsx, OptionalBed).
Hit frames mirror the scene starts in src/days/Day22.tsx, Day24.tsx, Day27.tsx and Day29.tsx.
"""
import pathlib, sys
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from make_audio import SR, FPS, pad, write, plink  # noqa: E402

rng = np.random.default_rng(22)


def tick(level=0.16):  # soft "next item" tick for the montage
    d = int(0.05 * SR); t = np.arange(d) / SR
    return level * np.sin(2 * np.pi * 1800 * t) * np.exp(-70 * t)


def swish(secs=0.6, level=0.06):  # squeegee / polisher / roller pass: filtered noise swell
    d = int(secs * SR); t = np.arange(d) / SR
    n = rng.standard_normal(d)
    n = np.convolve(n, np.ones(24) / 24, mode="same")
    env = np.sin(np.pi * t / secs) ** 2
    return level * 6 * n * env


def chime(level=0.12):  # small bright two-note chime for the check / approval
    d = int(0.5 * SR); t = np.arange(d) / SR
    a = np.sin(2 * np.pi * 880 * t) * np.exp(-6 * t)
    b = np.sin(2 * np.pi * 1318.5 * t) * np.exp(-6 * np.maximum(t - 0.08, 0)) * (t > 0.08)
    return level * (a + b) * np.minimum(1, t / 0.004)


def at(sec):
    return int(round(sec * FPS))


DAYS = {  # day: (seconds, bed level, [(frame, sound)])
    # Day 22: montage beats at 3.8, 5.8, 7.8, 9.8 s; list checks from 12 s (+8 frames, then every 8).
    "day-22": (21.0, 0.9, [(at(3.8), tick), (at(5.8), tick), (at(7.8), tick), (at(9.8), tick)]
               + [(at(12) + 14 + 8 * i, lambda: tick(0.12)) for i in range(4)]),
    # Day 24: Clean scene starts 8.5 s (glass frames 8-58, floor 58-125 local).
    "day-24": (21.0, 0.9, [(at(8.5) - 9 + 8, lambda: swish(1.6)), (at(8.5) - 9 + 58, lambda: swish(2.2, 0.05))]),
    # Day 27: drip plinks in the hook, spanner chime in Fix (8.5 s), approval check (local 70+).
    "day-27": (21.0, 0.85, [(f, plink) for f in (23, 49, 75, 101)] + [(at(8.5) - 9 + 44, chime), (at(8.5) - 9 + 78, lambda: chime(0.08))]),
    # Day 29: roller pass in Touch-up (4.2 s, local 14-100).
    "day-29": (21.5, 0.9, [(at(4.2) - 9 + 14, lambda: swish(2.8, 0.045)), (at(13) - 9 + 40, lambda: chime(0.08))]),
}


def main():
    for name, (secs, level, hits) in DAYS.items():
        n = int(secs * SR)
        y = pad(n, level)
        for fr, fn in hits:
            s = fn(); i = int(fr / FPS * SR); j = min(n, i + len(s))
            y[i:j] += s[: j - i]
        write(name, y)
        print(name, f"{secs}s", f"{len(hits)} hits")


if __name__ == "__main__":
    main()
