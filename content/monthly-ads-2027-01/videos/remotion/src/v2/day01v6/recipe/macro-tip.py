# Day 01 v6: the close-up plate for 0-1.95 s. Crop of v5's cleaned mixer still (bottle already removed),
# light denoise, Lanczos up to 1080x1920, gentle unsharp; same crop of the focus mask. No AI.
import cv2, numpy as np
R = '/home/user/towering/content/monthly-ads-2027-01/videos/remotion/public/v2/day-01/'
X, Y, W, H = 180, 760, 460, 818  # still px (9:16)
im = cv2.imread(R + 'v5/macro-mixer-clean.jpg')
c = im[Y:Y+H, X:X+W]
c = cv2.fastNlMeansDenoisingColored(c, None, 3, 3, 5, 15)
up = cv2.resize(c, (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
bl = cv2.GaussianBlur(up, (0, 0), 3.0)
up = cv2.addWeighted(up, 1.45, bl, -0.45, 0)
cv2.imwrite(R + 'v6/macro-tip.jpg', up, [cv2.IMWRITE_JPEG_QUALITY, 95])
m = cv2.imread(R + 'v5/mixer-focus-mask.png', cv2.IMREAD_UNCHANGED)
mc = m[Y:Y+H, X:X+W]
mu = cv2.resize(mc, (1080, 1920), interpolation=cv2.INTER_CUBIC)
cv2.imwrite(R + 'v6/macro-tip-mask.png', mu)
print(m.shape, mu.shape)
