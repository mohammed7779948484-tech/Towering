import sys; from draw import *; from PIL import Image
ts=[float(x) for x in sys.argv[2:]]; sc=.5; o=Image.new('RGB',(len(ts)*546,960),'white')
for i,t in enumerate(ts): o.paste(Image.fromarray(frame_at(t,int(t*60),sc).makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB'),(i*546,0))
o.save(sys.argv[1])
