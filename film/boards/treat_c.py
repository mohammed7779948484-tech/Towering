import sys; sys.path.insert(0,'src')
from sets import *
# C: one unbroken pipe draws the lettering, the door, the guest and the tap.
s=surface();c=s.getCanvas();c.clear(C(NIGHT))
l=L('ينقّط',430)
def pipe(p,w=30):
    c.drawPath(p,stroke('#2C5F8F',w)); c.drawPath(p,stroke('#8CC4E8',w*.32))
l.draw(c,960,560,stroke('#8CC4E8',9)); 
pipe(Pc('M 1080 700 L 860 700 L 860 1500 L 560 1500 L 560 1120 C 560 1000 400 1000 400 1120 L 400 1180'))
pipe(Pc('M 560 1500 L 200 1500 L 200 860 L 460 860 L 460 780 L 0 780'))
g='M 700 1500 L 700 1180 C 700 1100 780 1100 780 1180 L 780 1500 M 740 1110 C 690 1110 690 1020 740 1020 C 790 1020 790 1110 740 1110'
c.drawPath(Pc(g),stroke(WHITE,14))
for i in range(6): c.drawCircle(400,1240+i*46+i*i*3,13,fill(ORANGE))
c.drawPath(Pc('M 300 1560 L 320 1700 L 480 1700 L 500 1560'),stroke(WHITE,14))
grain(c); save(s,'boards/treatment_C.png')
