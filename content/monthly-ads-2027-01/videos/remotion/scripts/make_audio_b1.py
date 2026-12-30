"""Audio beds for days 11, 15, 17, 20 (same original pad as make_audio.py, plus a few synthesized hits).

Run: python3 -I scripts/make_audio_b1.py   (from videos/remotion/)
Writes public/audio/day-11.wav, day-15.wav, day-17.wav, day-20.wav. No licensed music, no samples.
The films play silent if a file is missing (src/lib/xfade.tsx, OptionalBed).
Hit frames mirror the constants in src/days/Day15.tsx (DAY15_HIT, DAY15_SOFT_CLICK) and Day20.tsx (DAY20_SHUTTERS).
"""
import pathlib, sys
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from make_audio import SR, FPS, pad, write  # noqa: E402

rng = np.random.default_rng(7)


def thud():  # a door slammed by a push
    d = int(0.45 * SR); t = np.arange(d) / SR
    body = 0.55 * np.sin(2 * np.pi * (95 - 40 * np.minimum(t / 0.08, 1)) * t) * np.exp(-11 * t)
    knock = 0.25 * rng.standard_normal(d) * np.exp(-60 * t)
    return body + knock


def click(level=0.22):  # a latch clicking home / a camera shutter half
    d = int(0.06 * SR); t = np.arange(d) / SR
    n = rng.standard_normal(d)
    n = np.diff(n, prepend=0)  # crude high-pass
    return level * n * np.exp(-90 * t)


def shutter():
    a, b = click(0.25), click(0.18)
    gap = int(0.07 * SR)
    y = np.zeros(gap + len(b)); y[: len(a)] += a; y[gap:] += b
    return y


DAYS = {  # day: (seconds, bed level, [(frame, sound)])
    "day-11": (21.0, 1.0, []),
    "day-15": (21.5, 0.85, [(62, thud), (372, click)]),
    "day-17": (21.0, 1.0, []),
    "day-20": (21.0, 0.85, [(48, shutter), (125, shutter), (225, shutter), (325, shutter)]),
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
