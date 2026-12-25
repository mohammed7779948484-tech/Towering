"""python tools/compare.py V1.mp4 V2.mp4 OUT.jpg   the same story beats of both versions side by side"""
import sys,cv2,numpy as np
a,b,o=sys.argv[1:4]
B=[('opening',(0,),(0,)),('memory',(20,),(50,)),('odd photo',(110,),(140,)),('drop',(190,),(220,)),('impact',(224,),(254,)),('joke',(362,),(405,)),('share',(420,),(455,)),('chat / price',(480,),(556,)),('repairs',(545,),(728,)),('split units',(590,),(786,)),('all four',(600,),(838,)),('inspection',(666,),(938,)),('report',(708,),(990,)),('price',(767,),(590,)),('listen',(935,),(1070,)),('offer',(1096,),(1270,))]
def grab(p,fs):
    c=cv2.VideoCapture(p);I={};i=0;m=max(fs)
    while i<=m:
        ok,im=c.read()
        if not ok: break
        if i in fs: I[i]=cv2.resize(im,(216,384),interpolation=cv2.INTER_AREA)
        i+=1
    return I
A=grab(a,{x[1][0] for x in B});C=grab(b,{x[2][0] for x in B});z=np.zeros((384,216,3),np.uint8);R=[]
for r in range(0,len(B),8):
    q=B[r:r+8];lab=np.full((26,216*8+7*6,3),245,np.uint8)
    for i,x in enumerate(q): cv2.putText(lab,x[0],(i*222+4,18),0,.5,(40,40,40),1,cv2.LINE_AA)
    g=np.full((384,6,3),245,np.uint8);J=lambda l:np.hstack([y for im in l for y in(im,g)][:-1]);R+=[lab,J([A.get(x[1][0],z) for x in q]),np.full((6,lab.shape[1],3),245,np.uint8),J([C.get(x[2][0],z) for x in q])]
cv2.imwrite(o,np.vstack(R),[1,90])
