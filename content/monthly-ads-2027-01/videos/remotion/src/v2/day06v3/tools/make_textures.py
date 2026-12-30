# Day 06 v3: seamless grayscale textures for the drawn house (plaster, linen, brushed metal grain).
# Run: python3 -I make_textures.py <out_dir>   (writes plaster.png, linen.png, grain.png)
import sys, zlib, struct, numpy as np
out = sys.argv[1]
rng = np.random.default_rng(6)

def png(path, a):  # 8-bit gray + alpha
    h, w = a.shape[:2]
    raw = b''.join(b'\x00' + a[y].tobytes() for y in range(h))
    def chunk(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 4, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b''))

def noise(n, cells):  # seamless value noise
    g = rng.random((cells, cells))
    x = np.arange(n) * cells / n; i = x.astype(int); f = x - i; f = f * f * (3 - 2 * f)
    i1 = (i + 1) % cells
    a = g[i][:, i] * (1 - f)[None, :] + g[i][:, i1] * f[None, :]
    b = g[i1][:, i] * (1 - f)[None, :] + g[i1][:, i1] * f[None, :]
    return a * (1 - f)[:, None] + b * f[:, None]

N = 1024
pl = sum(noise(N, c) * w for c, w in [(4, 0.5), (9, 0.25), (24, 0.15), (64, 0.07), (160, 0.05)])
pl = (pl - pl.min()) / (pl.max() - pl.min())
fine = rng.random((N, N)) * 0.25
v = np.clip(pl * 0.8 + fine, 0, 1)
gray = (v * 255).astype(np.uint8)
png(f'{out}/plaster.png', np.stack([gray, gray, gray, np.full_like(gray, 255)], -1))
# linen: crossed threads with slub noise
y, x = np.mgrid[0:512, 0:512]
th = 0.5 + 0.25 * np.sin(x * 2 * np.pi / 6) + 0.25 * np.sin(y * 2 * np.pi / 6)
sl = noise(512, 32) * 0.5 + noise(512, 96) * 0.5
lv = np.clip(th * 0.55 + sl * 0.45 + rng.random((512, 512)) * 0.15, 0, 1)
g2 = (lv * 255).astype(np.uint8)
png(f'{out}/linen.png', np.stack([g2, g2, g2, np.full_like(g2, 255)], -1))
# grain: fine speckle for metal and glove knit
g3 = (np.clip(noise(512, 128) * 0.5 + rng.random((512, 512)) * 0.5, 0, 1) * 255).astype(np.uint8)
png(f'{out}/grain.png', np.stack([g3, g3, g3, np.full_like(g3, 255)], -1))
print('ok')
