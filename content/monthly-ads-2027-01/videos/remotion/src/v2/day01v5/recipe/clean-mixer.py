import numpy as np, cv2
src = '/home/user/towering/content/monthly-ads-2027-01/videos/remotion/public/v2/day-01/v4/macro-mixer.jpg'
out = '/home/user/towering/content/monthly-ads-2027-01/videos/remotion/public/v2/day-01/v5/macro-mixer-clean.jpg'
im = cv2.imread(src)
b,g,r = [im[...,i].astype(int) for i in range(3)]
red = ((r - g) > 35)
red[:1070,:]=False; red[1220:,:]=False; red[:, :270]=False; red[:, 490:]=False
red = cv2.dilate(red.astype(np.uint8)*255, np.ones((7,7),np.uint8))
im = cv2.inpaint(im, red, 6, cv2.INPAINT_TELEA)
print('red px', int((red>0).sum()))
x0, x1, y0, y1 = 280, 505, 1098, 1628
dx = 482
w, h = x1-x0, y1-y0
patch = im[y0:y1, x0+dx:x1+dx].copy()
mask = 255*np.ones((h, w), np.uint8)
center = (x0 + w//2, y0 + h//2)
res = cv2.seamlessClone(patch, im, mask, center, cv2.NORMAL_CLONE)
# lower strip: the bottle foot on the ledge, cloned from the ledge left of the bottle
ly0, ly1, ldx = 1606, 1696, -272
lp = res[ly0:ly1, x0+ldx:x1+ldx].copy()
lm = 255*np.ones(lp.shape[:2], np.uint8)
res = cv2.seamlessClone(lp, res, lm, (x0 + w//2, ly0 + (ly1-ly0)//2), cv2.NORMAL_CLONE)
cv2.imwrite(out, res, [cv2.IMWRITE_JPEG_QUALITY, 95])
