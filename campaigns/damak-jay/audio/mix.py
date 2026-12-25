"""Builds every stem and the master from timeline.json. Offline, deterministic, no API calls.
python mix.py  -> stems/*.wav (48 kHz, 24-bit, film length) + master.wav"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000
T = json.load(open(os.path.join(HERE, '..', 'timeline.json'), encoding='utf8')); H = T['hit']; D = T['duration']; N = int(round(D * SR))
FF = os.environ.get('FFMPEG', 'ffmpeg'); rng = np.random.default_rng(11)
db = lambda x: 10 ** (x / 20)
_c = {}
def load(p, speed=1.0, pitch=1.0):
    k = (p, speed, pitch)
    if k not in _c:
        af = [] if speed == 1 and pitch == 1 else ['-af', f'rubberband=tempo={speed}:pitch={pitch}:transients=crisp:formant=preserved']
        raw = subprocess.run([FF, '-v', 'error', '-i', os.path.join(HERE, p), *af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
        _c[k] = np.frombuffer(raw, np.float32).astype(np.float64)
    return _c[k].copy()
def loadst(p):
    raw = subprocess.run([FF, '-v', 'error', '-i', os.path.join(HERE, p), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64).reshape(-1, 2).copy()
def filt(x, kind, f, o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x, axis=0)
def fade(x, a=.004, b=.012):
    n, m = int(a * SR), int(b * SR); x = x.copy(); w = np.ones(len(x))
    if n: w[:n] = np.sin(np.linspace(0, np.pi / 2, n)) ** 2
    if m: w[-m:] *= np.cos(np.linspace(0, np.pi / 2, m)) ** 2
    return x * (w if x.ndim == 1 else w[:, None])
def pan(x, p):  # constant power, plus a hair of inter-aural delay for width; stays mono-safe (<0.35 ms)
    a = (p + 1) * np.pi / 4; L, R = x * np.cos(a) * 1.414, x * np.sin(a) * 1.414; d = int(abs(p) * .00032 * SR)
    if d:
        if p > 0: L = np.r_[np.zeros(d), L[:-d]]
        else: R = np.r_[np.zeros(d), R[:-d]]
    return np.stack([L, R], 1)
def ir(rt, bright, pre=.012, seed=1):
    r = np.random.default_rng(seed); n = int(rt * 1.4 * SR); t = np.arange(n) / SR; w = r.normal(size=(n, 2)) * np.exp(-6.9 * t / rt)[:, None]
    w = filt(filt(w, 'low', bright), 'high', 180); mid = w.mean(1, keepdims=True); w = .55 * mid + .45 * w; w = np.vstack([np.zeros((int(pre * SR), 2)), w]); return w / np.sqrt((w ** 2).sum() / 2)
HALL = ir(1.05, 5200, .016, 3); ROOM = ir(.55, 3600, .008, 5); BIG = ir(1.9, 3800, .022, 7); KITCHEN = ir(.62, 6800, .010, 13); BATH = ir(.95, 9000, .005, 17); STAIRS = ir(1.55, 4600, .030, 19); LIVING = ir(.7, 3000, .012, 23)
def verb(st, I, wet):
    m = st if st.ndim == 2 else np.stack([st, st], 1); return np.stack([fftconvolve(m[:, c], I[:, c]) for c in (0, 1)], 1) * wet
stems = {k: np.zeros((N, 2)) for k in ('dialogue', 'narration', 'foley', 'impacts', 'ambience', 'music')}
def put(stem, x, at, g=1.0):
    if x.ndim == 1: x = np.stack([x, x], 1)
    i = int(round(at * SR)); a = max(0, i); b = min(N, i + len(x))
    if b > a: stems[stem][a:b] += x[a - i:b - i] * g
# ------------------------------------------------------------------ voices: each person has a place in the house
PLACE = {  # gain dB, pan, low-pass, high-pass, dry, reverb, wet
 'father': (-1.0, -.06, 15000, 85, 1.0, ROOM, .09), 'mother': (1.4, .50, 7000, 230, .78, KITCHEN, .48), 'girl': (1.6, -.55, 8600, 260, .84, STAIRS, .30), 'teen': (-.2, .66, 7800, 250, .58, BATH, .78),
 'grandma': (.6, -.40, 9000, 130, .86, LIVING, .34), 'child': (1.0, .12, 15000, 170, 1.0, ROOM, .12), 'brand': (0.8, 0, 17000, 70, 1.0, ROOM, .03), 'brand_phone': (1.5, .0, 3900, 330, 1.0, ROOM, .10)}
def expand(x, th=-34, cut=9):  # tuck detached breaths under the words
    e = np.sqrt(filt(x ** 2, 'low', 22).clip(0)); r = np.sqrt((x[np.abs(x) > .05 * np.abs(x).max()] ** 2).mean()); L = 20 * np.log10(e / r + 1e-6); return x * db(np.interp(L, [th, th + 14], [-cut, 0]))
def deess(x):
    s = sosfiltfilt(butter(2, [5200, 9800], 'band', fs=SR, output='sos'), x); e = np.sqrt(filt(s ** 2, 'low', 60).clip(0)); th = db(-27); g = np.minimum(1, (th / np.maximum(e, 1e-9)) ** .5); return x - s * (1 - g)
def comp(x, th=-21, ratio=2.4, at=.006, rel=.11):
    e = np.abs(x); a, r = np.exp(-1 / (at * SR)), np.exp(-1 / (rel * SR)); y = np.empty_like(e); s = 0.0
    k = 8; ed = e[:len(e) // k * k].reshape(-1, k).max(1); a, r = a ** k, r ** k; o = np.empty_like(ed)
    for i, v in enumerate(ed): s = (a if v > s else r) * s + (1 - (a if v > s else r)) * v; o[i] = s
    env = np.interp(np.arange(len(x)), np.arange(len(o)) * k, o) if len(o) else e; L = 20 * np.log10(env + 1e-9); g = np.where(L > th, (th - L) * (1 - 1 / ratio), 0); return x * db(g)
def level(x, target):
    m = np.abs(x) > .02 * np.abs(x).max(); return x * db(target) / np.sqrt((x[m] ** 2).mean())
speech = np.zeros(N)
for v in T['vo']:
    x = load(f"takes/{v['file']}.mp3"); x = x[int(v['in'] * SR):int(v['out'] * SR)]
    if v['speed'] != 1:
        tmp = os.path.join(HERE, 'stems', '_t.wav'); os.makedirs(os.path.dirname(tmp), exist_ok=True); sf.write(tmp, x, SR, subtype='FLOAT'); x = load('stems/_t.wav', v['speed']); _c.pop(('stems/_t.wav', v['speed'], 1.0)); os.remove(tmp)
    g, p, lp, hp, dry, I, wet = PLACE[v['who']]; x = fade(x, .006, .03); x = deess(filt(filt(expand(x), 'high', hp), 'low', lp)); x = level(comp(level(x, -20)), -19.5) * db(g)
    if v['id'] in ('f2a', 'f2b'): x *= db(-1.2)
    if v['who'] in ('girl', 'teen'): x = x - .30 * sosfiltfilt(butter(1, [2300, 4300], 'band', fs=SR, output='sos'), x)
    if v['who'] == 'brand_phone': x = np.tanh(x * 2.6) / 2.2; x = filt(x, 'low', 4200)
    s = pan(x, p); st = 'narration' if v['who'].startswith('brand') else 'dialogue'; put(st, s, v['at'], dry); put(st, verb(s, I, wet), v['at']); a = int(v['at'] * SR); speech[a:a + len(x)] = np.maximum(speech[a:a + len(x)], 1)
# ------------------------------------------------------------------ foley helpers
ON = {'ac': .62, 'ac_2': .99, 'ac_3': 1.02, 'ac_4': .49, 'handle': .20, 'handle_2': .41, 'hose': .51, 'hose_2': 1.05, 'heater': .17, 'heater_2': .13, 'heater_3': .08, 'car': .49, 'car_2': .41, 'crash': .42, 'crash_2': .0, 'cups': .07, 'cups_2': .42, 'ding': .01, 'dock': .43, 'dock_2': .62, 'dock_3': .10, 'drip': .01, 'drip_2': .03, 'puff': .50, 'shutter': .06, 'horn': .58, 'horn_2': .49}
def hit(name, t, g, p=0., stem='foley', length=None, wet=.10, I=ROOM, pitch=1.0, hp=None, lp=None):
    x = load(f'sfx/{name}.mp3', 1.0, pitch); o = ON.get(name, 0.); i = max(0, int((o - .006) * SR)); x = x[i:]; x = x / (np.abs(x).max() + 1e-9)
    if length: x = x[:int(length * SR)]
    if hp: x = filt(x, 'high', hp)
    if lp: x = filt(x, 'low', lp)
    s = pan(fade(x, .001, min(.25, len(x) / SR * .3)), p) * db(g); put(stem, s, t - .006); put(stem, verb(s, I, wet), t - .006)
def thump(t, g, f0=95, f1=48, d=.34):  # body: 48-95 Hz weight plus a 150-220 Hz knock that survives a phone speaker
    n = int(d * SR); u = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-u * 22); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-u * 11); k = np.sin(2 * np.pi * np.cumsum(210 + 210 * np.exp(-u * 70)) / SR) * np.exp(-u * 24); c = filt(rng.normal(size=n), 'band', [1400, 3200]) * np.exp(-u * 95); put('impacts', fade(np.tanh(1.5 * (.75 * x + .75 * k + .20 * c)) / 1.2, .0012, .05), t, db(g))
def whoosh(t0, t1, g, p0=0., p1=0., lo=500, hi=3200, up=True, stem='foley'):
    n = int((t1 - t0) * SR); u = np.linspace(0, 1, n); w = rng.normal(size=n); a = filt(filt(w, 'low', lo), 'high', 120); b = filt(filt(w, 'low', hi), 'high', lo); q = u ** 2.2 if up else (1 - u) ** 1.6; x = (a * (1 - q) + b * q * .8) * (q if up else np.sin(np.pi * u ** .4)); x = fade(x / np.abs(x).max(), .01, .008); pp = p0 + (p1 - p0) * u; put(stem, np.stack([x * np.cos((pp + 1) * np.pi / 4), x * np.sin((pp + 1) * np.pi / 4)], 1) * 1.3, t0, db(g))
# ------------------------------------------------------------------ the picture, sound by sound
DR = T['drips']
for i, t in enumerate(DR): hit('drip_2', t, [-4, -5, -17, -15, -5, -4, -3.5][i], -.14, wet=[.25, .25, .15, .2, .55, .6, .65][i], I=HALL, pitch=[1, 1.06, .97, 1.03, 1, .94, 1.05][i])
whoosh(H['shadow'], H['ac1'] - .02, -25, .2, 0, 260, 900)
for i, (k, n, p) in enumerate((('ac1', 'ac_4', 0), ('ac2', 'ac_2', -.12), ('ac3', 'ac', .14), ('ac4', 'ac_3', -.05))):
    t = H[k]; whoosh(t - .26, t, -21, 0, p, 420, 2600); hit(n, t, [-5, -6.5, -6, -6][i], p, 'impacts', [.62, .7, .7, .45][i], [.12, .12, .12, .06][i], HALL, [1, 1.09, 1.0, .92][i], hp=140); thump(t, [-7.5, -8.5, -8, -7][i], 100 - 4 * i, 50 - 2 * i); hit(['hose', 'handle', 'dock_2', 'handle_2'][i], t + .05 + .02 * i, [-24, -17, -15, -18][i], -p, wet=.2, pitch=[1, .8, .7, .7][i], length=.7); hit('cups_2' if i % 2 else 'cups', t + .03, [-15, -18, -17, -16][i], -.3, wet=.18)
whoosh(H['handle'] - .3, H['handle'], -27, -.3, -.2, 900, 5200); hit('handle_2', H['handle'], -11.5, -.24, length=.8, wet=.12, I=HALL); hit('handle', H['handle'] + .16, -19, -.2, length=.7, pitch=1.1)
hit('hose_2', H['hose'], -9, .22, length=2.4, wet=.18, I=HALL, hp=160); hit('hose', H['hose'] + .28, -18, .28, length=1.6); hit('drip_2', H['hose'] + .22, -9, .3, pitch=.8, wet=.3); hit('drip_2', H['hose'] + .47, -12, .3, pitch=.92, wet=.3)
whoosh(H['heater'] - .34, H['heater'], -17, 0, 0, 260, 1700); hit('heater_2', H['heater'], -2.6, 0, 'impacts', 3.6, .30, BIG, .92, lp=5200); hit('ac_3', H['heater'], -12, 0, 'impacts', 1.2, .2, HALL, .8); thump(H['heater'], -3.5, 84, 40, .6); hit('cups', H['heater'] + .04, -12, -.3, wet=.25); hit('cups_2', H['heater'] + .19, -17, -.25, wet=.25)
cr = load('sfx/creak_2.mp3'); cr = cr / np.abs(cr).max(); seg = cr[int(1.0 * SR):int(5.6 * SR)]; n = len(seg); env = np.interp(np.arange(n) / SR, [0, .5, 1.6, 2.2, 3.1, 4.0, 4.6], [0, .55, .35, .8, .45, 1, .9]); s = pan(fade(seg * env, .2, .1), .06); put('foley', s, H['sway'] + .15, db(-9.5)); put('foley', verb(s, HALL, .3), H['sway'] + .15, db(-9.5)); put('foley', pan(fade(cr[int(4.4 * SR):int(5.5 * SR)], .05, .04), .1), H['tip'] - .42, db(-5))
hit('car_2', H['car'], -4, .10, wet=.5, I=HALL, length=.5); hit('dock_3', H['car'], -9, .1, wet=.3, hp=900, pitch=1.4, length=.2); hit('dock_3', H['car'] + .095, -14, .1, wet=.3, hp=1100, pitch=1.55, length=.2); hit('car', H['car'] + .05, -13, .16, length=.25, hp=500); hit('car', H['tip'] - .05, -11, .2, length=.45, hp=600)
cs = load('sfx/crash_2.mp3'); cs = cs / np.abs(cs).max(); L = H['freeze'] - H['fall'] + .02; seg = cs[:int(L * SR)] * np.linspace(.55, 1, int(L * SR)); put('impacts', pan(fade(seg, .01, .004), .08), H['fall'], db(-5)); hit('ac', H['fall'] + .12, -10, .2, 'impacts', L - .14); hit('ac_2', H['fall'] + .30, -10, -.2, 'impacts', L - .32); whoosh(H['tip'], H['freeze'], -17, .1, -.1, 300, 2600)
z = int(H['freeze'] * SR); fl = int(.004 * SR)                                           # everything physical stops with the clock
for k in ('impacts', 'foley'): stems[k][z - fl:z] *= np.linspace(1, 0, fl)[:, None]; stems[k][z:] = 0
sk = load('sfx/suck_2.mp3'); sk = sk / np.abs(sk).max(); put('impacts', fade(sk[int(.55 * SR):int(1.32 * SR)], .02, .10), H['freeze'] - .02, db(-19))
rv = load('sfx/ding.mp3'); rv = rv / np.abs(rv).max(); rv = rv[:int(.62 * SR)][::-1] * np.linspace(0, 1, int(.62 * SR)) ** 2.5; put('ambience', fade(rv, .02, .003), H['freeze'] - .62, db(-13))  # the ding is sucked backwards into the instant everything stops
hit('ding', H['freeze'] + .03, -9.5, 0, wet=.75, I=BIG)
# ---- stopped time: a thin glass air, then the shadow finds its focus
a, b = H['freeze'] + .75, H['pop'] + .05; n = int((b - a) * SR); u = np.arange(n) / SR; air = np.zeros((n, 2))
for f, g_, w in ((440, .5, .11), (659.3, .42, .17), (987.8, .30, .23), (1318.5, .16, .31), (220, .55, .07)):
    for c, ph in ((0, 0), (1, .7)): air[:, c] += g_ * np.sin(2 * np.pi * f * (1 + .0008 * (c * 2 - 1)) * u + ph) * (.7 + .3 * np.sin(2 * np.pi * w * u + ph * 3))
air *= np.interp(u, [0, 1.6, H['focus'] - a - .1, H['focus'] - a + .1, n / SR - .4, n / SR], [0, .55, 1.25, .55, .45, 0])[:, None]; put('ambience', air, a, db(-37))
f = H['focus'] - .14; whoosh(f - 1.7, f, -29, -.35, 0, 350, 2400); thump(f, -19, 170, 95, .35); hit('dock_3', f, -20, 0, wet=.6, I=BIG, lp=1800)
V_ = VO_ = {v['id']: v['at'] for v in T['vo']}
for t in (VO_['b1c'] + 1.40, VO_['b1d'] + .02): hit('dock_3', t + .1, -19, 0, wet=.3, lp=3500, length=.4)
p = H['pop']; whoosh(p - .22, p, -27, 0, 0, 400, 3000); thump(p + .05, -12, 130, 62, .36); hit('heater_3', p + .05, -20, 0, 'impacts', 1.8, .3, BIG, 1.25); hit('ding', p + .06, -19, 0, wet=.5, I=BIG, pitch=1.335)
# ---- time restarts: everything goes home, on the beat
whoosh(H['thaw'], T['cuts'][1]['from'], -14, 0, 0, 600, 5200); thump(H['thaw'], -12)
for t, nm, g_, pt in ((H['dock_faucet'], 'dock_2', -11, 1.12), (H['dock_handle'], 'dock', -10, 1.0), (H['dock_hose'], 'dock_3', -11, 1.1)): whoosh(t - .2, t, -29, .3, 0, 800, 5000); hit(nm, t, g_, .1, wet=.14, pitch=pt); thump(t, -16, 130, 80, .2)
hit('drip_2', H['dock_faucet'] + .14, -16, .1, pitch=1.2); hit('handle', H['dock_handle'] + .08, -18, .1, length=.6, pitch=1.2); hit('hose', H['dock_hose'] + .06, -21, .1, length=.6)
for i, t in enumerate(H['dock_ac']): whoosh(t - .24, t, -33, .5 * (-1) ** i, 0, 900, 4200); hit('dock_2', t, -13.5, .16 * (-1) ** i, wet=.08, hp=220, pitch=[.92, .97, 1.03, 1.09][i]); thump(t, -18, 118, 66, .2); hit('puff', t + .03, -24, .1 * (-1) ** i, length=.7, wet=.1)
t = H['dock_heater']; whoosh(t - .28, t, -24, -.3, 0, 300, 2600); hit('dock', t, -10, 0, wet=.2, pitch=.72); hit('heater_3', t, -13, 0, 'impacts', 1.0, .2, HALL, 1.1); thump(t, -8, 96, 50, .4); hit('shutter', t + .16, -20, .3, pitch=.8)
for i, t in enumerate(H['shots']): hit('shutter', t, -15.5, [-.1, .05, .15][i], wet=.12, pitch=[1, 1.04, .97][i])
# ---- one riyal
cn = load('sfx/coin_2.mp3'); cn = cn / np.abs(cn).max(); c0 = H['coin'] + .16; hit('drip', c0, -15, -.05, hp=900); seg = cn[int(.49 * SR):]; want = H['coin_rest'] - c0; rate = (2.62 - .49) / want
tmp = os.path.join(HERE, 'stems', '_t.wav'); sf.write(tmp, seg, SR, subtype='FLOAT'); seg = load('stems/_t.wav', round(rate, 4)); _c.pop(('stems/_t.wav', round(rate, 4), 1.0)); os.remove(tmp); from scipy.signal import iirpeak, lfilter
bq, aq = iirpeak(3500, 1.1, fs=SR); seg = seg - .80 * lfilter(bq, aq, seg); s = pan(fade(seg, .001, .1), -.05); g_ = np.interp(np.arange(len(s)) / SR, [0, .25, .6], [db(-13), db(-15), db(-19)])[:, None]; s = s * g_; put('foley', s, c0); put('foley', verb(s, ROOM, .2), c0); hit('dock_3', H['coin_rest'], -22, 0, hp=1200, length=.2)
# ---- photos leave the table, land in the chat
for i, t in enumerate(H['sent'][:3]): whoosh(t - .30, t, -26, [-.3, .3, -.2][i], 0, 900, 6000); hit('dock_3', t, -13, 0, hp=500, pitch=[1.25, 1.33, 1.42][i], length=.3)
hit('ding', H['sent'][3], -15, 0, wet=.2, pitch=1.12); hit('car', V_['c2'] + .12, -19, -.1, length=.9, hp=350); hit('horn_2', H['horn'], -13, -.08, wet=.15)
from scipy.signal import iirpeak as _pk, lfilter as _lf
_b, _a = _pk(390, .9, fs=SR); stems['impacts'] += .42 * _lf(_b, _a, stems['impacts'], axis=0)  # 250-600 Hz body for small speakers
# ------------------------------------------------------------------ room tone
am = loadst('sfx/amb.mp3'); am = am / np.abs(am).max(); lp = np.vstack([am, am])[:N]; g = np.interp(np.arange(N) / SR, [0, H['freeze'] - .01, H['freeze'], H['freeze'] + 1.5, H['thaw'], H['thaw'] + .4, D - .5, D], [1, 1, 0, .12, .12, .7, .7, 0]); stems['ambience'] += lp * g[:, None] * db(-31)
# ------------------------------------------------------------------ music on the 100 BPM grid
M = T['music']  # original score, played by score.py from CC0 instrument recordings; already cut to the grid
m1 = loadst('sfx/score_m1.wav'); st = M['m1']; n = min(len(m1), int((st['stop'] - st['at']) * SR)); x = m1[:n].copy(); x[-int(.006 * SR):] *= np.linspace(1, 0, int(.006 * SR))[:, None]; x *= np.interp(np.arange(n) / SR, [0, 4.2, 9, 13.2, n / SR], [.9, .85, .9, 1.05, 1.15])[:, None]; put('music', x, st['at'], db(-13.5)); put('music', verb(x[-int(.4 * SR):], BIG, .18), st['stop'] - .4, db(-13.5))
put('music', loadst('sfx/score_m2.wav'), M['m2']['at'], db(-11.0))
# ------------------------------------------------------------------ mix: words first
env = np.abs(stems['dialogue']).sum(1) + np.abs(stems['narration']).sum(1); e = sosfiltfilt(butter(1, 5, 'low', fs=SR, output='sos'), (env > db(-38)).astype(float)).clip(0, 1); e = np.maximum(e, 0)
low, rest = filt(stems['music'], 'low', 280), stems['music'] - filt(stems['music'], 'low', 280); du = lambda d: db(-d * e)[:, None]; pres = sosfiltfilt(butter(1, [1700, 4200], 'band', fs=SR, output='sos'), rest, axis=0); stems['music'] = low * du(4.5) + (rest - pres * (1 - db(-5 * e))[:, None]) * du(11.5)
dk = db(-3.5 * sosfiltfilt(butter(1, 7, 'low', fs=SR, output='sos'), (np.abs(stems['narration']).sum(1) > db(-38)).astype(float)).clip(0, 1))[:, None]; stems['foley'] *= dk; dd = db(-8 * sosfiltfilt(butter(1, 9, 'low', fs=SR, output='sos'), (np.abs(stems['dialogue']).sum(1) > db(-34)).astype(float)).clip(0, 1))[:, None]; stems['foley'] *= dd ** .3; I_ = stems['impacts']; I_ = I_ - .42 * sosfiltfilt(butter(1, [2900, 5600], 'band', fs=SR, output='sos'), I_, axis=0); stems['impacts'] = filt(I_, 'high', 66) * np.maximum(dk, db(-2)) * dd
bus = sum(stems.values()); bus = filt(bus, 'high', 32); loud = pyln.Meter(SR).integrated_loudness(bus); G = db(-14.6 - loud); bus *= G
def limit(x, ceil=-1.6, look=.004, rel=.07):  # 4x-oversampled detector, linked, look-ahead
    from scipy.signal import resample_poly
    pk = np.abs(resample_poly(x, 4, 1, axis=0)).max(1).reshape(-1, 4).max(1)[:len(x)]; need = np.minimum(1, db(ceil) / np.maximum(pk, 1e-9)); from scipy.ndimage import minimum_filter1d, uniform_filter1d
    w = int(look * SR); g = minimum_filter1d(need, 2 * w + 1); r = np.exp(-1 / (rel * SR)); o = np.empty_like(g); s = 1.0
    for i, v in enumerate(g): s = v if v < s else r * s + (1 - r) * v; o[i] = s
    return x * uniform_filter1d(o, w)[:, None]
m = limit(np.tanh(bus * .92) / .92 * .5 + bus * .5)
for _ in range(2): m = limit(m * db(-14.2 - pyln.Meter(SR).integrated_loudness(m)))
os.makedirs(os.path.join(HERE, 'stems'), exist_ok=True)
for k, x in stems.items(): sf.write(os.path.join(HERE, 'stems', k + '.wav'), np.clip(x * G, -1, 1), SR, subtype='PCM_24')
sf.write(os.path.join(HERE, 'master.wav'), m, SR, subtype='PCM_24')
from scipy.signal import resample_poly
tp = 20 * np.log10(np.abs(resample_poly(m, 4, 1, axis=0)).max()); mono = m.mean(1); print(f"master {len(m)/SR:.3f}s LUFS {pyln.Meter(SR).integrated_loudness(m):.2f} true-peak {tp:.2f} dBTP mono-fold {pyln.Meter(SR).integrated_loudness(np.stack([mono,mono],1)):.2f} LUFS")
