"""Scan every decoded frame of a film: blank, missing-texture pink, exact duplicates, frozen runs, jumps outside the planned cuts, exposure steps.
python qa_scan.py renders/preview.mp4 [--csv out.csv]"""
import json, os, subprocess, sys
import numpy as np
R = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(os.path.join(R, 'timeline.json'), encoding='utf8')); fps = T['fps']; FF = os.environ.get('FFMPEG', 'ffmpeg'); W, H = 270, 480
p = subprocess.Popen([FF, '-v', 'error', '-i', sys.argv[1], '-vf', f'scale={W}:{H}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); prev = None; rows = []
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    x = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.int16); y = x.mean(2); d = np.abs(x - prev).mean() if prev is not None else 0.; r, g, bl = x[..., 0], x[..., 1], x[..., 2]
    rows.append((y.mean(), y.std(), d, float(((r > 200) & (g < 60) & (bl > 200)).mean()), float((y > 250).mean()), float((y < 4).mean()))); prev = x
A = np.array(rows); n = len(A); cuts = [round(c['from'] * fps) for c in T['cuts'][1:]]; print('frames decoded', n, 'expected', round(T['duration'] * fps))
f = lambda i: f'{i} ({i / fps:.2f}s)'; near = lambda i, k=2: any(abs(i - c) <= k for c in cuts)
print('blank (std<4):', [f(i) for i in np.where(A[:, 1] < 4)[0]] or 'none'); print('missing-texture pink:', [f(i) for i in np.where(A[:, 3] > .0005)[0]] or 'none')
fr = A[1:, 2] < .02; runs = []; i = 0
while i < len(fr):
    if fr[i]:
        j = i
        while j < len(fr) and fr[j]: j += 1
        if j - i >= 3: runs.append((i, j))
        i = j
    else: i += 1
print('frozen runs (>=3 identical frames):', [f'{f(a)}-{f(b)}' for a, b in runs] or 'none')
med = np.array([np.median(A[max(1, i - 6):i + 7, 2]) for i in range(n)]); jump = [i for i in range(1, n) if A[i, 2] > 6 and A[i, 2] > 4 * med[i] + 2]; print('large steps on planned cuts:', [f(i) for i in jump if near(i)]); print('large steps elsewhere:', [f(i) + f' d={A[i, 2]:.1f}' for i in jump if not near(i)] or 'none')
osc = [i for i in range(2, n - 2) if not near(i, 3) and (A[i, 0] - A[i - 1, 0]) * (A[i + 1, 0] - A[i, 0]) < 0 and min(abs(A[i, 0] - A[i - 1, 0]), abs(A[i + 1, 0] - A[i, 0])) > 1.5]; print('one-frame exposure flicker:', [f(i) for i in osc] or 'none')
print('max clipped white %.2f%% at %s, max crushed black %.2f%% at %s' % (A[:, 4].max() * 100, f(int(A[:, 4].argmax())), A[:, 5].max() * 100, f(int(A[:, 5].argmax()))))
if '--csv' in sys.argv: np.savetxt(sys.argv[sys.argv.index('--csv') + 1], A, delimiter=',', header='luma,std,diff,pink,white,black', fmt='%.4f')
