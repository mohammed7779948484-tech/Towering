"""
Day 03 v2: procedural (not AI) art for the drawn filter beats, plus the viewfinder still.
Run with: python3 -I make_assets.py <out_dir> <H05 frame png>
Everything is numpy noise + geometry, seeded, so a rerun gives the same pixels.

Outputs (into public/v2/day-03/):
  filter-clean.png   1350x2400  the AC filter seen close: coil fins behind a nylon mesh, plastic ribs
  filter-dust.png    1350x2400  RGBA summer dust on the mesh (clumps, felted fluff, lint threads)
  filter-wash.png    1350x2400  L: wash order (0 = washed first), radiates from the inset's nozzle side
  inset-dust.png     520x892    RGBA dust film laid over the A02 wash inset
  inset-wash.png     520x892    L: wash order for the inset, from the spray gun's nozzle outward
  camera-ac.jpg      800x834    H05 (src 2.17 s) cropped to the opened wall split, no person, no socket
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = sys.argv[1]
H05 = sys.argv[2]
rng = np.random.default_rng(303)


def up(a, w, h):
    return np.asarray(Image.fromarray(a.astype(np.float32), 'F').resize((w, h), Image.BICUBIC))


def fbm(w, h, cell, octaves=5, seed=0, gain=0.5):
    r = np.random.default_rng(seed)
    out = np.zeros((h, w), np.float32)
    amp, tot, c = 1.0, 0.0, cell
    for _ in range(octaves):
        gw, gh = max(2, int(w / c) + 2), max(2, int(h / c) + 2)
        g = r.random((gh, gw)).astype(np.float32)
        out += amp * up(g, w, h)
        tot += amp
        amp *= gain
        c /= 2.0
    return out / tot


def smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def save_rgb(a, name):
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB').save(f'{OUT}/{name}')


def save_rgba(rgb, alpha, name):
    a = np.dstack([np.clip(rgb, 0, 255), np.clip(alpha * 255, 0, 255)]).astype(np.uint8)
    Image.fromarray(a, 'RGBA').save(f'{OUT}/{name}')


# ---------------------------------------------------------------- filter macro
W, H = 1350, 2400
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

# coil fins behind the mesh: thin vertical aluminium fins, dark, with a soft vertical falloff
fin = 0.5 + 0.5 * np.cos(2 * np.pi * xx / 6.0)
fall = 0.75 + 0.25 * np.cos((yy / H) * np.pi * 3.0)
fins = (34 + 26 * fin * fall)[..., None] * np.array([1.0, 1.06, 1.13])
fins += (fbm(W, H, 300, 3, seed=1)[..., None] - 0.5) * 18

# nylon mesh: 9 px pitch, strands ~2.4 px, slight weave wobble, alternating crossing brightness
pitch = 9.0
wob = (fbm(W, H, 120, 3, seed=2) - 0.5) * 2.2
dx = np.abs(((xx + wob) % pitch) - pitch / 2)
dy = np.abs(((yy - wob) % pitch) - pitch / 2)
sv = smooth(pitch / 2 - 1.6, pitch / 2 - 0.4, dx)  # vertical strands
sh = smooth(pitch / 2 - 1.6, pitch / 2 - 0.4, dy)  # horizontal strands
mesh_a = np.clip(sv + sh, 0, 1)
cross = ((np.floor((xx + wob) / pitch) + np.floor((yy - wob) / pitch)) % 2)
mesh_l = 196 + 18 * cross * sv * sh + (fbm(W, H, 60, 2, seed=3) - 0.5) * 16
mesh_rgb = mesh_l[..., None] * np.array([1.0, 0.985, 0.95])
img = fins * (1 - mesh_a[..., None] * 0.9) + mesh_rgb * (mesh_a[..., None] * 0.9)

# plastic ribs: outer frame on both sides, one centre rib, cross ribs
ribs_v = [(-40, 70), (W / 2 - 15, W / 2 + 15), (W - 70, W + 40)]
ribs_h = [(330, 358), (960, 988), (1590, 1618), (2220, 2248)]
rib = np.zeros((H, W), np.float32)
shade = np.zeros((H, W), np.float32)
for a, b in ribs_v:
    rib = np.maximum(rib, smooth(a - 1, a + 1, xx) * (1 - smooth(b - 1, b + 1, xx)))
    shade += np.exp(-np.clip(xx - b, 0, None) / 14) * (xx > b) * 0.55  # cast shadow right of rib
for a, b in ribs_h:
    rib = np.maximum(rib, smooth(a - 1, a + 1, yy) * (1 - smooth(b - 1, b + 1, yy)))
    shade += np.exp(-np.clip(yy - b, 0, None) / 16) * (yy > b) * 0.6  # cast shadow below rib
shade = np.clip(shade, 0, 0.7)
img = img * (1 - shade[..., None])
# rib bevel: light from top-left
bevel = np.zeros((H, W), np.float32)
for a, b in ribs_v:
    bevel += np.exp(-np.abs(xx - a) / 5) * 30 - np.exp(-np.abs(xx - b) / 6) * 38
for a, b in ribs_h:
    bevel += np.exp(-np.abs(yy - a) / 5) * 34 - np.exp(-np.abs(yy - b) / 6) * 42
plastic = (212 + (fbm(W, H, 40, 2, seed=4) - 0.5) * 8 + bevel)[..., None] * np.array([1.0, 0.985, 0.955])
img = img * (1 - rib[..., None]) + plastic * rib[..., None]

# warm key light from top-left, soft
key = 0.86 + 0.24 * np.clip(1 - (xx / W * 0.6 + yy / H * 0.7), 0, 1)
img = img * key[..., None] * np.array([1.03, 1.0, 0.95])
save_rgb(img, 'filter-clean.png')

# washed: light comes through the clean wet mesh (cool), strands glisten, water beads sit in the cells
back = (150 + 40 * fin * fall)[..., None] * np.array([0.80, 0.93, 1.0]) + (fbm(W, H, 260, 3, seed=41)[..., None] - 0.5) * 30
mesh_w = (232 + 20 * cross * sv * sh)[..., None] * np.array([0.97, 1.0, 1.02])
wet = back * (1 - mesh_a[..., None] * 0.85) + mesh_w * (mesh_a[..., None] * 0.85)
wet = wet * (1 - shade[..., None] * 0.6)
wet = wet * (1 - rib[..., None]) + plastic * 1.05 * rib[..., None]
beads = Image.new('RGBA', (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(beads)
for i in range(1400):
    x0, y0 = rng.uniform(0, W), rng.uniform(0, H)
    r = rng.choice([2, 3, 3, 4, 5, 7, 10], p=[.25, .25, .2, .12, .1, .05, .03])
    bd.ellipse((x0 - r, y0 - r * 1.1, x0 + r, y0 + r * 1.1), fill=(70, 96, 112, 120))
    bd.ellipse((x0 - r * 0.75, y0 - r * 0.85, x0 + r * 0.6, y0 + r * 0.6), fill=(214, 236, 244, 150))
    bd.ellipse((x0 - r * 0.45, y0 - r * 0.7, x0 - r * 0.05, y0 - r * 0.3), fill=(255, 255, 255, 235))
beads = beads.filter(ImageFilter.GaussianBlur(0.5))
wet_im = Image.fromarray(np.clip(wet * key[..., None] * np.array([0.98, 1.0, 1.03]), 0, 255).astype(np.uint8), 'RGB').convert('RGBA')
wet_im.alpha_composite(beads)
wet_im.convert('RGB').save(f'{OUT}/filter-wet.png')

# ---------------------------------------------------------------- summer dust on the mesh
big = fbm(W, H, 220, 5, seed=11)
mid = fbm(W, H, 46, 4, seed=12)
fine = fbm(W, H, 9, 2, seed=13)
cells = 1 - rib
# dust banks up against the ribs (the airflow piles it at the cell edges)
edge = np.zeros((H, W), np.float32)
for a, b in ribs_h:
    edge += np.exp(-np.clip(yy - b, 0, None) / 90) * (yy > b) + np.exp(-np.clip(a - yy, 0, None) / 60) * (yy < a)
for a, b in ribs_v:
    edge += np.exp(-np.abs(xx - (a + b) / 2) / 110) * 0.6
edge = np.clip(edge, 0, 1.2)
h = 0.55 * big + 0.33 * mid + 0.12 * fine + 0.22 * edge
dust_a = smooth(0.34, 0.72, h) * cells
dust_a = np.clip(dust_a * 0.85 + 0.55 * smooth(0.12, 0.8, mid) * cells + 0.2 * cells, 0, 0.96)  # a thin felt everywhere
# relief shading from the height field
gy, gx = np.gradient(h * 60)
nz = 1.0 / np.sqrt(gx * gx + gy * gy + 1)
lam = np.clip((-gx * -0.6 + -gy * -0.7 + 1) * nz, 0, 1.4)
dl = 128 + 18 * (lam - 0.7) + (fine - 0.5) * 24 + 40 * (h - 0.5) + (mid - 0.5) * 22
dust_rgb = dl[..., None] * np.array([1.0, 0.95, 0.87])
# a lighter film of dust on the ribs themselves
rib_film = 0.38 * smooth(0.35, 0.75, mid) * rib
alpha = np.clip(dust_a + rib_film, 0, 0.97)
rgb = dust_rgb * (1 - rib[..., None]) + (np.array([200, 194, 184]) * (0.92 + 0.16 * fine[..., None])) * rib[..., None]

# felt: thousands of micro fibres where the dust is, plus a few long lint threads and hairs (drawn at 2x, downsampled)
lint = Image.new('L', (W * 2, H * 2), 0)
d = ImageDraw.Draw(lint)
dens = dust_a
n_f = 16000
fx, fy = rng.uniform(0, W, n_f), rng.uniform(0, H, n_f)
keep = rng.random(n_f) < dens[fy.astype(int), fx.astype(int)]
for x0, y0 in zip(fx[keep], fy[keep]):
    ang = rng.uniform(0, np.pi * 2)
    L = rng.uniform(5, 18)
    pts = []
    for k in range(5):
        ang += rng.normal(0, 0.5)
        pts.append(((x0 + np.cos(ang) * L * k / 4) * 2, (y0 + np.sin(ang) * L * k / 4) * 2))
    d.line(pts, fill=int(rng.uniform(120, 230)), width=1)
for i in range(46):
    x0, y0 = rng.uniform(0, W), rng.uniform(0, H)
    ang = rng.uniform(0, np.pi * 2)
    L = rng.uniform(140, 420)
    pts = []
    for k in range(16):
        ang += rng.normal(0, 0.22)
        pts.append(((x0 + np.cos(ang) * L * k / 15) * 2, (y0 + np.sin(ang) * L * k / 15) * 2))
    d.line(pts, fill=int(rng.uniform(150, 230)), width=3 if i % 5 else 2)
lint = np.asarray(lint.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.4)), np.float32) / 255
alpha = np.clip(alpha + lint * 0.75, 0, 0.98)
fib = np.where(rng.random((H, W)) < 0.5, 1.0, 1.0)
rgb = rgb * (1 - lint[..., None] * 0.6) + np.array([206, 200, 190]) * lint[..., None] * 0.6
save_rgba(rgb * key[..., None], alpha, 'filter-dust.png')

# wash order: radiates from the frame centre-left (where the inset's nozzle sits) outward
px, py = 0.42 * W, 0.42 * H
dist = np.sqrt(((xx - px) / W) ** 2 + ((yy - py) / H * 1.2) ** 2)
v = dist / dist.max() * 0.82 + (fbm(W, H, 140, 4, seed=21) - 0.5) * 0.34
v = (v - v.min()) / (v.max() - v.min())
Image.fromarray((v * 255).astype(np.uint8), 'L').save(f'{OUT}/filter-wash.png')

# ---------------------------------------------------------------- dust film over the real A02 inset
w2, h2 = 520, 892
y2, x2 = np.mgrid[0:h2, 0:w2].astype(np.float32)
haze = fbm(w2, h2, 90, 4, seed=31)
spk = fbm(w2, h2, 7, 2, seed=32)
clump = fbm(w2, h2, 26, 3, seed=33)
a2 = 0.56 + 0.18 * (haze - 0.5) + 0.35 * smooth(0.58, 0.8, clump) + 0.25 * smooth(0.72, 0.9, spk)
a2 = np.clip(a2, 0, 0.9)
l2 = 132 + 40 * (haze - 0.5) + 30 * (clump - 0.5)
rgb2 = l2[..., None] * np.array([1.0, 0.97, 0.92])
save_rgba(rgb2, a2, 'inset-dust.png')
# the gun sits upper-left in the crop and sprays to the right: wash spreads from there
nx, ny = 0.18 * w2, 0.30 * h2
d2 = np.sqrt(((x2 - nx) / w2) ** 2 + ((y2 - ny) / h2 * 0.9) ** 2)
v2 = d2 / d2.max() * 0.8 + (fbm(w2, h2, 60, 4, seed=34) - 0.5) * 0.3
v2 = (v2 - v2.min()) / (v2.max() - v2.min())
Image.fromarray((v2 * 255).astype(np.uint8), 'L').save(f'{OUT}/inset-wash.png')

# ---------------------------------------------------------------- viewfinder still (real H05 frame)
src = Image.open(H05).convert('RGB')
src.crop((60, 250, 1020, 1250)).resize((800, 834), Image.LANCZOS).save(f'{OUT}/camera-ac.jpg', quality=93)
print('ok')
