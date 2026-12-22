"""The house: a real box set with printed walls. Light is hard-edged, shadow is a dot screen."""
from actors import *
DOOR='#2F6A97'; DOORD='#235274'; DOORL='#4C88B4'
def box(c,cam,x0,x1,y0,y1,z,wall,side_l,side_r,floor,ceil=None,near=-520):
    """Back wall, sides, floor, ceiling as flat ink fields."""
    with plane(c,cam,(x0,y0,near),(0,0,1),(0,1,0)): c.drawRect(skia.Rect.MakeWH(z-near,y1-y0),fill(side_l))
    with plane(c,cam,(x1,y0,near),(0,0,1),(0,1,0)): c.drawRect(skia.Rect.MakeWH(z-near,y1-y0),fill(side_r))
    if ceil:
        with plane(c,cam,(x0,y0,near),(1,0,0),(0,0,1)): c.drawRect(skia.Rect.MakeWH(x1-x0,z-near),fill(ceil))
    with plane(c,cam,(x0,y1,near),(1,0,0),(0,0,1)): c.drawRect(skia.Rect.MakeWH(x1-x0,z-near),fill(floor))
    with plane(c,cam,(x0,y0,z)): c.drawRect(skia.Rect.MakeWH(x1-x0,y1-y0),fill(wall))
def cornice(c,w,y=0,col='#EAF5EF',sh=MINTD):
    """Gypsum cornice: every Riyadh living room has one."""
    c.drawRect(skia.Rect.MakeXYWH(0,y,w,34),fill(col)); c.drawRect(skia.Rect.MakeXYWH(0,y+34,w,10),fill(sh)); c.drawRect(skia.Rect.MakeXYWH(0,y+44,w,26),fill(col))
    for i in range(int(w/38)+1): c.drawRect(skia.Rect.MakeXYWH(i*38,y+70,24,20),fill(col))
    c.drawRect(skia.Rect.MakeXYWH(0,y+90,w,5),fill(sh))
def door_leaf(c,w=430,h=1010,hole=False,hand_on=0.0,rot=0,lw=LW):
    """Origin at the top-left of the leaf. Hinges on the right, handle on the left."""
    r=rrect(0,0,w,h,6); c.drawRRect(r,stroke(NAVY,lw*2)); c.drawRRect(r,fill(DOOR))
    for y,hh in((60,360),(490,140),(690,260)):
        q=rrect(66,y,w-132,hh,8); c.drawRRect(q,fill(DOORD)); c.drawRRect(rrect(66,y+12,w-132,hh-12,8),fill(DOORL)); c.drawRRect(rrect(78,y+24,w-156,hh-36,6),fill(DOOR))
    x,y=36,560
    c.drawRRect(rrect(x-22,y-70,44,190,20),stroke(NAVY,10)); c.drawRRect(rrect(x-22,y-70,44,190,20),fill('#C9D3DC')); c.drawCircle(x,y+84,9,fill(NAVY)); c.drawRect(skia.Rect.MakeXYWH(x-4,y+84,8,22),fill(NAVY))
    for yy in(-56,108): c.drawCircle(x,y+yy,4,fill('#7C8FA0'))
    if hand_on:
        with at(c,x,y,rot,-.72,.72): handle(c)
    else: c.drawRect(skia.Rect.MakeXYWH(x-10,y-10,20,20),fill(INKB))
def frame(c,x,y,w,h,col='#EAF5EF',t=44):
    p=skia.Path(); p.addRect(skia.Rect.MakeXYWH(x-t,y-t,w+2*t,h+t)); p.addRect(skia.Rect.MakeXYWH(x,y,w,h)); p.setFillType(skia.PathFillType.kEvenOdd)
    c.drawPath(p,stroke(NAVY,7)); c.drawPath(p,fill(col)); 
def cushion_row(c,x,y,w,col='#7E1D29',n=3):
    """Arabic floor seating: backrests, seats, one bolster."""
    k=w/n
    for i in range(n):
        q=rrect(x+i*k+3,y-190,k-6,150,30); c.drawRRect(q,stroke(NAVY,12)); c.drawRRect(q,fill(col)); c.drawRRect(rrect(x+i*k+22,y-172,k-44,14,7),fill('#A33343'))
        for j in range(4): c.drawRect(skia.Rect.MakeXYWH(x+i*k+k*(.2+.2*j)-6,y-140,12,80),fill('#E9C9A0' if j%2 else NAVY,.8))
    q=rrect(x,y-62,w,74,22); c.drawRRect(q,stroke(NAVY,12)); c.drawRRect(q,fill('#98283A')); c.drawRect(skia.Rect.MakeXYWH(x+20,y-24,w-40,8),fill('#E9C9A0',.8))
