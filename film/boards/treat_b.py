import sys; sys.path.insert(0,'src')
from sets import *
s=surface();c=s.getCanvas()
cam=Cam(x=560,y=980,z=0,f=1500)
box(c,cam,-260,1380,-120,1700,900,MINT,MINTD,MINTL,'#2B4F78','#D9EFE4')
with plane(c,cam,(-260,-120,900)):
    cornice(c,1640)
    c.drawRect(skia.Rect.MakeXYWH(0,1250,1640,570),fill(MINTD)); c.drawRect(skia.Rect.MakeXYWH(0,1240,1640,14),fill('#EAF5EF'))
    c.drawPath(Pc('M 80 300 L 520 210 L 640 1700 L 200 1700 Z'),fill(MINTL,.75))
    with at(c,960,560): 
        frame(c,0,0,520,1260); 
        with at(c,0,0,0,520/430,1260/1010): door_leaf(c)
    # cast shadow of the host: printed dots
    with at(c,900,900,0,1.95):
        c.clipRect(skia.Rect.MakeXYWH(-900,-900,1500,1700)); q=skia.Path(); q.addOval(skia.Rect.MakeXYWH(-130,-290,260,330)); q.addPath(Pc('M -180 0 C -260 120 -240 500 -260 900 L 260 900 C 240 500 260 120 180 0 Z')); c.drawPath(skia.Simplify(q),halftone(NAVY,.5,9,.42))
with plane(c,cam,(-260,1700,500)): cushion_row(c,0,0,700,n=3)
with plane(c,cam,(500,880,0)):
    c.scale(1.42,1.42); torso_front(c)
    arm(c,(140,74),(236,330),'flat',-52,side=-1,l1=175,l2=150)
    head_front(c)
with plane(c,cam,(500,880,0)):
    c.scale(1.42,1.42)
    TORSO[0]=None
    def hold():
        with at(c,24,196,0,1.55): handle(c,64)
    arm(c,(-140,74),(-60,292),'grip',-22,side=1,l1=165,l2=170,hs=1.18)
    with at(c,30,240,8,1.45): handle(c,66)
    with at(c,-60,292,-22,1.18):  # fingers close over the lever
        hand(c,'grip')
L('يد الباب',210).draw(c,930,330,fill(NAVY),dot=fill(ORANGE))
L('العدد في البيت: ١',74,wght=600).draw(c,930,452,fill(NAVY),dot=fill(ORANGE))
grain(c); save(s,'boards/treatment_B.png')
