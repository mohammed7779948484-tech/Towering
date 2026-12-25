"""python tools/grid.py OUT.jpg cols cell_width files...   labelled contact sheet"""
import sys,os,cv2,numpy as np
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);r=[]
for p in sys.argv[4:]:
    im=cv2.imread(p);im=cv2.resize(im,(w,int(w*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA if im.shape[1]>w else cv2.INTER_CUBIC);t=os.path.splitext(os.path.basename(p))[0];cv2.putText(im,t,(5,18),0,.55,(0,0,0),4,cv2.LINE_AA);cv2.putText(im,t,(5,18),0,.55,(255,255,255),1,cv2.LINE_AA);r.append(im)
h=max(i.shape[0] for i in r);r=[np.pad(i,((2,2+h-i.shape[0]),(2,2),(0,0))) for i in r]
while len(r)%c: r.append(np.zeros_like(r[0]))
cv2.imwrite(o,np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]),[1,88])
