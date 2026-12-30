"""Synthesize the original audio beds for the shorts (no licensed music, no samples).

Run: python3 -I scripts/make_audio.py   (from videos/remotion/)
Writes public/audio/day-NN.wav. A soft A-major pad with slow movement, faded in and out.
Day 06 also gets a short water-drop "plink" at each drop landing (times from src/days/Day06.tsx).
"""
import pathlib, wave
import numpy as np

SR = 48000
OUT = pathlib.Path(__file__).resolve().parent.parent / "public" / "audio"
OUT.mkdir(parents=True, exist_ok=True)
FPS = 30

DAYS = {  # day: (seconds, bed level, drop landing frames)
    "day-01": (22.0, 1.0, []),
    "day-03": (21.0, 1.0, []),
    # Day 06 landing frames: hookLandings (0..132 every 22) and, in the Fix scene that starts at 150,
    # fixLandings (16, 38). Mirror src/days/Day06.tsx if its timing changes.
    "day-06": (20.0, 0.6, [0, 22, 44, 66, 88, 110, 132, 150 + 16, 150 + 38]),
    "day-09": (21.0, 1.0, []),
}


def pad(n, level):
    t = np.arange(n) / SR
    notes = [110.0, 220.0, 277.18, 329.63, 440.0]
    amps = [0.054, 0.040, 0.029, 0.029, 0.014]
    y = np.zeros(n)
    for i, (f, a) in enumerate(zip(notes, amps)):
        lfo = 0.65 + 0.35 * np.sin(2 * np.pi * (0.11 + 0.04 * i) * t + i)
        y += a * lfo * np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 0.2 * t))
    fade = np.minimum(1, np.minimum(t / 1.2, (t[-1] - t) / 1.8))
    return y * np.clip(fade, 0, 1) * level


def plink():
    d = int(0.35 * SR)
    t = np.arange(d) / SR
    f = 1500 - 700 * np.minimum(t / 0.05, 1)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return 0.32 * np.sin(ph) * np.exp(-22 * t) * np.minimum(1, t / 0.002)


def write(name, y):
    y = np.clip(y, -1, 1)
    s = (y * 32767).astype(np.int16)
    st = np.repeat(s[:, None], 2, axis=1)
    with wave.open(str(OUT / f"{name}.wav"), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())


def main():
    for name, (secs, level, lands) in DAYS.items():
        n = int(secs * SR)
        y = pad(n, level)
        p = plink()
        for fr in lands:
            i = int(fr / FPS * SR)
            j = min(n, i + len(p))
            y[i:j] += p[: j - i]
        write(name, y)
        print(name, f"{secs}s", f"{len(lands)} drops")


if __name__ == "__main__":
    main()
