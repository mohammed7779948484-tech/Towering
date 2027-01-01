"""Original score for «دامك جاي», written for this film and played by a small sampler from real recorded instruments.
Samples: VCSL and VSCO 2 Community Edition by Versilian Studios, both CC0 1.0 (public domain), trimmed copies in instruments/.
Motif = the spoken rhythm of «دا-مَك جاي» (long, short, long). In M1 it climbs one step per request, minor, until the
heater lands. In M2 the same motif comes home in major over a Khaleeji 3+3+2 pulse.
python score.py -> sfx/score_m1.wav, sfx/score_m2.wav (48 kHz stereo, 100 BPM grid of timeline.json)"""
import json, os
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, lfilter, iirpeak, fftconvolve, resample
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000; BEAT = .6; rng = np.random.default_rng(249); BK = os.path.join(HERE, 'instruments')
T = json.load(open(os.path.join(HERE, '..', 'timeline.json'), encoding='utf8')); IDX = json.load(open(os.path.join(BK, 'index.json'))); _r = {}; _c = {}
def filt(x, kind, f, o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x, axis=0)
def res(x, peaks):
    y = x.copy()
    for f, q, g in peaks: b, a = iirpeak(f, q, fs=SR); y = y + g * lfilter(b, a, x, axis=0)
    return y
def raw(f):
    if f not in _r: _r[f] = sf.read(os.path.join(BK, f), always_2d=True)[0]
    return _r[f]
def note(inst, m, d, vel=None, shift=0):
    """Nearest recorded pitch (round robin between takes), exact tuning, natural decay with a soft release at d seconds."""
    P = [e for e in IDX[inst] if vel is None or e['vel'] == vel]; best = min(abs(e['midi'] - shift - m) for e in P); C = [e for e in P if abs(e['midi'] - shift - m) == best]; e = C[rng.integers(len(C))]; k = (e['file'], m)
    if k not in _c: r = 2 ** ((m - e['midi'] - e['cents'] / 100) / 12); x = raw(e['file']); _c[k] = resample(x, int(len(x) / r))
    x = _c[k][:int((d + .12) * SR)].copy(); rl = min(len(x), int(.12 * SR)); x[-rl:] *= (np.cos(np.linspace(0, np.pi / 2, rl)) ** 2)[:, None]; return x
def drum(inst, *names):
    P = [e['file'] for e in IDX[inst] if any(n in e['file'] for n in names)]; return raw(P[rng.integers(len(P))]).copy()
# ---- the band
def _fit(x, d): n = int((d + .12) * SR); return np.vstack([x, np.zeros((max(0, n - len(x)), 2))])[:n]
def bass(m, d=.55): return .85 * _fit(note('bass', m, d), d) + .50 * _fit(note('cello', m + 12, d, 2), d)         # contrabass + cellos an octave up, so the pulse survives a phone
def oud(m, d=.9, v=.8):                                                                                            # finger-plucked long-neck lute; borrowed from three frets higher and slowed: bigger, darker bowl
    x = note('strum', m, d, 3 if v > .82 else 2, 3); x = res(x, ((150, 3, .7), (260, 4, .7), (430, 4, .35))); return filt(x, 'low', 2700 + 1700 * v * rng.uniform(.8, 1.15), 1)
def pizz(m, d=.4): return filt(_fit(note('viola' if m < 74 else 'violin', m, d), d), 'low', 5200, 1)
def mallet(m, d=.7): return note('marimba', m, d)
doum = lambda: .95 * _fit(drum('darb', '_1_hit_vl2'), .5) + .50 * _fit(drum('frame', 'HDrumL_Hit_v3'), .5)
tak = lambda: filt(drum('darb', '_2_hit_vl2'), 'low', 7000, 1); ka = lambda: filt(drum('darb', '_3_hit_vl2', '_4_hit_vl2'), 'low', 6500, 1); slap = lambda: filt(drum('frame', 'HDrumS_HitMuted_v3'), 'low', 6000, 1)
riq = lambda: filt(drum('tamb', 'Shake', 'Hit_v1'), 'high', 2500); shk = lambda up: filt(drum('shaker', '_Up_' if up else '_Down_'), 'high', 1800)
def claps():
    a, b = (filt(drum('clap', 'Clap_rr'), 'low', 4200, 1) for _ in 'ab'); n = int(rng.uniform(.006, .016) * SR); y = np.zeros((max(len(a), len(b) + n), 2)); y[:len(a)] += a * (.75, .45); y[n:n + len(b)] += b * (.35, .7); return y
class Track:
    def __init__(s, dur): s.n = int(dur * SR); s.dry = np.zeros((s.n, 2)); s.wet = np.zeros((s.n, 2)); s.drift = 0.
    def put(s, x, b, g=1., p=0., w=.22, late=0., human=1.):
        s.drift = .85 * s.drift + rng.normal(0, .0016); g = g * max(.4, 1 + human * rng.normal(0, .16)); a = (p + 1) * np.pi / 4; x = np.stack([x[:, 0] * np.cos(a), x[:, 1] * np.sin(a)], 1) * 1.414
        i = max(0, int((b * BEAT + human * (s.drift + rng.normal(0, .0065)) + late) * SR)); e = min(s.n, i + len(x))
        if e > i: s.dry[i:e] += x[:e - i] * g; s.wet[i:e] += x[:e - i] * g * w
    def out(s, rt=.45):  # one small tiled room for everybody: discrete early reflections, then a short tail
        n = int(rt * 1.4 * SR); r = np.random.default_rng(5).normal(size=(n, 2)) * np.exp(-6.9 * np.arange(n) / SR / rt)[:, None]; r[:int(.012 * SR)] = 0; r = filt(filt(r, 'low', 4600), 'high', 200); r /= np.sqrt((r ** 2).sum() / 2)
        for t, g, c in ((.007, .34, 0), (.011, .30, 1), (.017, .24, 0), (.023, .2, 1), (.031, .15, 0)): r[int(t * SR), c] += g; r[int(t * SR), 1 - c] += g * .4
        y = s.dry + np.stack([fftconvolve(s.wet[:, c], r[:, c])[:s.n] for c in (0, 1)], 1) * 1.6; y = filt(y, 'high', 48); y = np.tanh(y / np.abs(y).max() * 1.7) / np.tanh(1.7); return y * .75
# ------------------------------------------------------------------ M1: everybody has one more thing (D minor, climbs)
h = T['hit']; t0 = T['music']['m1']['at']; B = lambda t: (t - t0) / BEAT; end = B(T['music']['m1']['stop']); m = Track((end + .2) * BEAT); D2 = 38
ramp = lambda x: float(np.interp(x, [0, 6, 13, 18, 23.5], [.62, .72, .85, 1.05, 1.32]))
for bar, (root, third, fifth) in enumerate(((0, 3, 7), (0, 3, 7), (5, 8, 12), (0, 3, 7), (7, 11, 14), (7, 11, 14))):
    for b, n in ((0, root), (1.5, root + 7 if bar != 2 else root), (2, root + 12 if root < 5 else root), (3, fifth if root < 5 else root - 5)) + (((3.5, root),) if bar >= 3 else ()):
        x = bar * 4 + b
        if x < end - .2: m.put(bass(D2 + n), x, .62 * ramp(x), 0, .10)
    for b in (.5, 1.5, 2.5, 3.5):            # tip-toe off-beats
        x = bar * 4 + b
        if x < end - .2:
            for k, q in enumerate((root + 3 if bar < 4 else 11, fifth)): m.put(pizz(62 + (q % 12), .3), x, .24 * ramp(x), -.35 + .3 * k)
def motif(b, n, v=1., hi=None, col='pizz', g=.6):  # «دا - مَك - جاي»
    for db_, q, a in ((0, n, .9), (.75, n - 5 if hi is None else hi, .7), (1.0, n + 3 if hi is None else n + 2, 1.)):
        x = pizz(q, .5) if col == 'pizz' else oud(q, .9, v * a); m.put(x, b + db_, g * v * a, .18 if col == 'pizz' else -.2, .28)
motif(.98, 62, .8); motif(4.0, 62, .85)
for t, n in ((h['ac1'], 64), (h['ac1'] + 1.2, 65)): motif(B(t) + .5, n + 2, .9)
for t, n in ((5.45, 69), (h['handle'], 70), (h['hose'] - .2, 72)): motif(round(B(t) * 2) / 2 + .5, n, .95, col='oud', g=.62)
for i, q in enumerate((62, 65, 69, 74, 73, 69, 64, 61)): m.put(oud(q, .5, .75 + .1 * (i % 2 == 0)), 14 + i * .5, .46 * ramp(14 + i * .5), -.25)
for i, q in enumerate((62, 65, 67, 70, 74, 70, 67, 65)): m.put(pizz(q + 12, .3), 14.25 + i * .5, .26 * ramp(14 + i * .5), .4)
for i, q in enumerate((57, 61, 64, 67, 69, 70)): m.put(oud(q, .4, .85), 18 + i * .25, .50, -.2)
for i, t in enumerate((h['ac2'], h['ac3'], h['ac4'])):   # the three units land inside the music
    for q in (57 + 4 * i, 61 + 4 * i, 64 + 4 * i): m.put(pizz(q, .3), B(t), .42, -.2 + .2 * i, .25, 0, 0)
    m.put(slap(), B(t), .5, 0, .2, 0, 0)
for i, q in enumerate((69, 70, 72, 73, 74, 76, 77, 79, 80)):
    x = B(h['ac4']) + .5 + i * .25; g = .8 + .07 * i; m.put(pizz(q, .22), x, .34 * g, .25 * (-1) ** i, .2, 0, .5); m.put(oud(q - 12, .25, .8), x, .36 * g, -.15, .2, 0, .5); m.put(tak() if i % 2 else ka(), x, (.22 + .03 * i), .15, .2, 0, .5)
for x in np.arange(6, end - .1, .25):
    q = x % 2; v = ramp(x)
    if q in (0, .75): m.put(doum(), x, .62 * v, -.05, .12)
    if q == 1.5: m.put(tak(), x, .50 * v, .12)
    if x >= 14 and q in (.5, 1.0, 1.25): m.put(ka(), x, .24 * v, -.3)
    if x >= 10: m.put(shk(bool(x % .5)), x, (.17 if x % .5 else .11) * v, .35, .12)
    if x >= 10 and x % 4 in (1, 3): m.put(claps(), x, .34 * v, 0, .3, .004)
    if x >= 18 and x % 1 in (.25, .75): m.put(claps(), x, .22 * v, 0, .3)
sf.write(os.path.join(HERE, 'sfx', 'score_m1.wav'), m.out()[:int(end * BEAT * SR)], SR, subtype='PCM_24')
# ------------------------------------------------------------------ M2: one visit, home (D major, Khaleeji 3+3+2)
t0 = T['music']['m2']['at']; m = Track(T['duration'] - t0); FIN = 40.25; C1, C2 = B(h['coin']) - .1, 21.5; END_ = 37.0
MAJ = {'D': (0, 4, 7), 'G': (5, 9, 12), 'A': (7, 11, 14), 'Bm': (9, 12, 16), 'Em': (2, 5, 9)}
prog = ['D', 'D', 'G', 'A', 'D', 'Bm', 'G', 'A', 'D', 'G', 'D', 'Bm', 'Em', 'A', 'D', 'G', 'D', 'G', 'A']     # two beats each
quiet = lambda x: C1 <= x < C2
for i, c in enumerate(prog):
    r, th, fi = MAJ[c]; b = i * 2; r2 = r if r < 8 else r - 12; late = b >= 33
    if b >= END_: break
    for d, n, v in ((0, r2, 1), (.75, r2, .75), (1.5, r2 + (7 if r2 < 5 else -5), .85)):
        if (quiet(b + d) and d) or (late and d == .75) or b + d >= END_: continue
        m.put(bass(D2 + n, .7 if quiet(b) else .5), b + d, (.62 if not quiet(b) else .42) * v, 0, .10)
    for d in ((.5, 1.75) if not quiet(b) else (1.0,)):                                             # lute strum on the off-beats: harmony without a tune in the way of the voice
        for k, q in enumerate((r, th, fi)): m.put(pizz(62 + q % 12, .35), b + d + k * .015, .15 if not quiet(b) else .12, -.4 + .28 * k)
def home(b, notes, v=.85, g=.50):
    for i, (d, q) in enumerate(notes):
        gap = (notes[i + 1][0] - d) if i + 1 < len(notes) else 1.
        if i and i % 3 == 0: m.put(oud(q - 2, .12, .7), b + d - .11, g * .42, -.16, .2)                    # a finger sliding in from below
        m.put(oud(q, 1.1, v * (1 if i % 2 == 0 else .84)), b + d, g * rng.uniform(.88, 1.08), -.16, .3)
        if gap >= .75: m.put(oud(q, .5, v * .62), b + d + .5, g * .38, -.12, .3)                        # the up-stroke of the pick
        m.put(mallet(q, .5), b + d, g * .12, .24, .4)
for d, q in ((0, 62), (.25, 66), (.5, 69)): m.put(oud(q, .5, .85), d, .46, -.16)
home(1, ((0, 74), (1.5, 78), (3.0, 81)), .85, .46); home(5.75, ((0, 78), (.5, 76), (1, 74), (1.5, 73)), .75, .34)   # one note per repair, then the four units
home(9.5, ((0, 74), (1.5, 76)), .8, .36); home(12.5, ((0, 71), (.5, 73), (1, 76)), .75, .32); home(21.75, ((0, 69), (.25, 71), (.75, 73), (1.25, 74), (1.75, 76), (2, 78)), .8, .40)
for k, (b, q) in enumerate(((24, 74), (25, 78), (26, 81))): home(b, ((0, q),), .75, .34)                        # one note per photo sent
home(29.75, ((0, 74), (.75, 69), (1, 78), (1.75, 76), (2.0, 74), (2.25, 76), (2.5, 78), (3.0, 81)), .95, .62)   # the only gap in the talking: the motif, now smiling
home(34, ((1, 71), (2, 73)), .7, .26); home(36.5, ((0, 74),), .7, .30)
for x in np.arange(0, END_ + .01, .25):
    q = x % 2; late = x >= 33; v = .9 if not late else .55
    if quiet(x):
        if x % 1 == .5: m.put(shk(True), x, .10, .3)
        continue
    if q in (0, .75): m.put(doum(), x, .66 * v, -.05, .14)
    if q == 1.5: m.put(tak(), x, .48 * v, .12)
    if q in (.5, 1.0, 1.25, 1.75) and not late: m.put(ka(), x, (.24 if q != 1.75 else .15) * v, -.3)
    m.put(shk(bool(x % .5)), x, (.15 if x % .5 else .09) * v, .35, .12)
    if x % 2 == 1 and not late: m.put(claps(), x, .34 * v, 0, .32, .005)
    if x % 4 in (2.75, 3.5) and not late: m.put(claps(), x, .24 * v, 0, .32)
    if x % 4 == 3.75 and not late: m.put(riq(), x, .12, .3)
for x, g in ((FIN - .5, .22), (FIN - .25, .32)): m.put(ka(), x, g, -.2, .2, 0, 0)
for q, p in ((50, 0), (57, -.25), (62, .2), (66, -.1), (74, .1)): m.put(oud(q, 1.0, .95), FIN, .42, p, .4, 0, 0)     # the button, after a breath
m.put(bass(38, .9), FIN, .8, 0, .2, 0, 0); m.put(doum(), FIN, .7, 0, .25, 0, 0); m.put(claps(), FIN, .26, 0, .4, 0, 0)
o = m.out(); k = int(.38 * SR); o[-k:] *= (np.cos(np.linspace(0, np.pi / 2, k)) ** 1.6)[:, None]; sf.write(os.path.join(HERE, 'sfx', 'score_m2.wav'), o, SR, subtype='PCM_24')
for k in ('m1', 'm2'):
    x, _ = sf.read(os.path.join(HERE, 'sfx', f'score_{k}.wav')); print(k, round(len(x) / SR, 3), 's rms dB', round(10 * np.log10((x ** 2).mean()), 1))
