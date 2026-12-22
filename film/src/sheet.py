import sys; from draw import *; from PIL import Image, ImageDraw
ts=[float(x) for x in sys.argv[2:]]; n=min(6,len(ts)); sc=.3
w,h=int(W*sc),int(H*sc); o=Image.new('RGB',(n*(w+8),((len(ts)-1)//n+1)*(h+26)),'white'); d=ImageDraw.Draw(o)
for i,t in enumerate(ts):
    s=frame_at(t,int(t*60),sc); im=Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB'); x,y=(i%n)*(w+8),(i//n)*(h+26); o.paste(im,(x,y+20)); d.text((x+4,y+4),f'{t:.2f}',fill='black')
o.save(sys.argv[1])
