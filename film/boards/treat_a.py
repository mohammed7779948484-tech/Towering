import sys; sys.path.insert(0,'src')
from sets import *
# A: the literal card. Flat elevation, panels, and water that ignores the panel borders.
s=surface();c=s.getCanvas();c.clear(C('#DCECF3'))
def panel(x,y,w,h,col,n,rot=0):
    c.save(); c.translate(x+w,y); c.rotate(rot); c.translate(-w,0); q=rrect(0,0,w,h,26); c.drawRRect(q,stroke(NAVY,16)); c.drawRRect(q,fill(col)); c.clipRRect(q,True)
    return w,h,n
def badge(x,y,n): c.drawCircle(x,y,46,fill(ORANGE)); L(n,60).draw(c,x,y+20,fill(WHITE),align='c')
panel(70,330,940,480,MINTL,'١')
with at(c,600,60,0,.42): door_leaf(c)
with at(c,360,190,0,.42): torso_side(c); arm(c,(0,90),(230,250),'grip',0,side=1,skin=SKIN2,dark=SKIN2D); 
with at(c,360,190,0,-.42,.42): head_side(c)
c.restore(); badge(940,400,'١')
panel(70,850,450,560,PINKL,'٣',-3)
with at(c,225,150,0,1): 
    c.drawRRect(rrect(-90,-60,180,300,60),stroke(NAVY,14)); c.drawRRect(rrect(-90,-60,180,300,60),fill(WHITE))
c.restore(); badge(450,920,'٣')
panel(560,850,450,560,PINKL,'٢')
with at(c,220,240,0,1): c.drawRRect(rrect(-150,60,300,110,50),stroke(NAVY,14)); c.drawRRect(rrect(-150,60,300,110,50),fill(PINK)); c.drawPath(Pc('M 0 60 L 0 -40 C 0 -100 -90 -100 -90 -40 L -90 0'),stroke(NAVY,44)); c.drawPath(Pc('M 0 60 L 0 -40 C 0 -100 -90 -100 -90 -40 L -90 0'),stroke('#C9D3DC',30))
with at(c,220,140,-60,.8): handle(c)
c.restore(); badge(940,920,'٢')
w=Pc('M 690 1090 L 690 1440 C 690 1520 560 1480 520 1560 C 480 1640 300 1560 0 1600 L 0 1920 L 1080 1920 L 1080 1600 C 900 1640 760 1560 730 1500 L 712 1090 Z')
c.drawPath(w,stroke(NAVY,14)); c.drawPath(w,fill(WATER)); c.drawPath(Pc('M 0 1660 C 300 1620 500 1690 1080 1650'),stroke(WATERL,14))
L('لغسل اليد قبل العشاء',104).draw(c,1000,230,fill(NAVY),dot=fill(ORANGE))
grain(c); save(s,'boards/treatment_A.png')
