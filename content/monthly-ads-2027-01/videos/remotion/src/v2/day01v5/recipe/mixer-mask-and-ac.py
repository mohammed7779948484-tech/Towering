# Day01v5 asset recipe (run with python3 -I; needs opencv-python-headless + numpy).
# 1) mixer-focus-mask.png: the mixer silhouette of macro-mixer-clean.jpg (luma < 80 inside x 320-770, y 800-1700,
#    largest component, close 15, dilate 13, gaussian 5), as the alpha of a black RGBA png.
# 2) camera-ac-h02.jpg: home47-orig at 3.4 s (H02, the closed wall split above the sofa, no person); the maker's
#    badge on the front panel is inpainted out (dark pixels in x 232-296, y 164-204, TELEA r5); crop 400x416 at
#    (70, 0), lanczos to 480x500.
import cv2, numpy as np
p = 'public/v2/day-01/v5/'
im = cv2.imread(p + 'macro-mixer-clean.jpg')
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
m = (g < 80).astype(np.uint8) * 255
roi = np.zeros_like(m); roi[800:1700, 320:770] = 255
m = cv2.bitwise_and(m, roi)
n, lab, st, _ = cv2.connectedComponentsWithStats(m)
k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
m = ((lab == k) * 255).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
m = cv2.dilate(m, np.ones((13, 13), np.uint8))
m = cv2.GaussianBlur(m, (0, 0), 5)
rgba = np.zeros((1920, 1080, 4), np.uint8); rgba[..., 3] = m
cv2.imwrite(p + 'mixer-focus-mask.png', rgba)
# AC frame: ffmpeg -ss 3.4 -i home47-orig.mp4 -frames:v 1 h02.png
im = cv2.imread('h02.png')
bx0, by0, bx1, by1 = 232, 164, 296, 204
gg = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(int)
r = gg[by0:by1, bx0:bx1]
mm = np.zeros(gg.shape, np.uint8)
mm[by0:by1, bx0:bx1] = ((np.median(r) - r) > 18).astype(np.uint8) * 255
im = cv2.inpaint(im, cv2.dilate(mm, np.ones((5, 5), np.uint8)), 5, cv2.INPAINT_TELEA)
cv2.imwrite(p + 'camera-ac-h02.jpg', cv2.resize(im[0:416, 70:470], (480, 500), interpolation=cv2.INTER_LANCZOS4), [cv2.IMWRITE_JPEG_QUALITY, 94])
