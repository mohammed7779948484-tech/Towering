"""The offer is the majlis door, finally closed properly. Its three panels hold the three parts of the offer."""
from scenes import *
_logo=[]
def logo():
    if not _logo:
        im=skia.Image.open(os.path.join(ROOT,'assets','logo.png')); _logo.append(im)
    return _logo[0]
D2,D3,D4='#1B4A74','#0E2A47','#2C628F'
def pan(c,x,y,w,h,col=D2):
    c.drawRRect(rrect(x-5,y-7,w+10,h+14,20),fill(D3)); c.drawRRect(rrect(x-5,y+5,w+10,h+5,20),fill(D4)); c.drawRRect(rrect(x,y,w,h,16),fill(col))
def face_door(c): 
    c.drawRect(skia.Rect.MakeXYWH(-40,-40,W+80,H+80),fill(NAVY)); 
    pan(c,70,520,870,372); pan(c,70,928,870,226); pan(c,70,1190,870,176)
def words(c,ln,x,y,t,t0,col=WHITE,dcol=ORANGE,step=.07,align='r'): spk(c,ln,x,y,[t0+step*i for i in range(len(ln.words))],t,col,dcol,align)
def wa(c,x,y,r):
    p=skia.Path(); p.addCircle(x,y,r); q=Pc(f'M {x-r*.95} {y+r*1.08} L {x-r*.72} {y+r*.35} L {x-r*.2} {y+r*.85} Z'); p=skia.Op(p,q,skia.PathOp.kUnion_PathOp); c.drawPath(p,fill('#25C366'))
    with at(c,x,y,-45,r/50): c.drawPath(Pc('M -26 -12 C -26 -20 -12 -20 -11 -12 L -11 -4 C -4 0 4 0 11 -4 L 11 -12 C 12 -20 26 -20 26 -12 C 26 14 -26 14 -26 -12 Z'),fill(WHITE))
def s11(c,t):
    u=t-K.s11
    face_door(c)
    # plate
    if u>.10:
        c.drawRRect(rrect(330,122,350,214,18),fill(D3)); c.drawRRect(rrect(326,114,350,214,18),fill(WHITE)); 
        for x,y in((342,130),(660,130),(342,312),(660,312)): c.drawCircle(x,y,5,fill(STEELD))
        k=.312; c.save(); c.clipRect(skia.Rect.MakeXYWH(328,118,346,206)); c.drawImageRect(logo(),skia.Rect.MakeXYWH(0,230,1000,540),skia.Rect.MakeXYWH(501-162,221-87.5,324,175),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); c.restore()
    words(c,L('بيت بدون تعليمات',124),505,455,t,K.s11+.28,align='c')
    a=K.s11+.72
    for i,(n,txt) in enumerate((('١','٣ أعطال متعودين عليها، نصلّحها'),('٢','نغسل حتى ٤ مكيفات سبليت'),('٣','نفحص تسريبات السباكة والسخان'))):
        t0=a+i*.30; y=592+i*114
        if t>t0: badge(c,870,y-6,n,36)
        words(c,L(txt,51,'mada',800),808,y+16,t,t0+.06,step=.05)
    b=K.price if hasattr(K,'price') else K.s11+1.75
    if t>b:
        L(PRICE,200).draw(c,905,1108,fill(WHITE)); L('ريال',80).draw(c,905-L(PRICE,200).width-22,1108,fill(WHITE),dot=fill(ORANGE))
    words(c,L('زيارة واحدة',58,'mada',800),104,1026,t,b+.18,align='l'); words(c,L('بدون اشتراك سنوي',40,'mada',800),104,1100,t,b+.34,align='l')
    p=K.promise
    if t>p-.05:
        c.drawRRect(rrect(70,1190,870,176,16),fill(ORANGE))
        words(c,L('أي ريال زيادة بدون موافقتك المكتوبة،',51,'mada',800),908,1262,t,p,WHITE,WHITE,.16); words(c,L('الزيارة مجانية.',76,'mada',900),908,1340,t,p+1.25,WHITE,WHITE,.3)
    s=K.send
    words(c,L('أرسل لنا تعليمات بيتكم',90),905,1478,t,s,step=.16)
    if t>s+.5: wa(c,868,1562,34); L(PHONE,92).draw(c,812,1592,fill(WHITE))
    words(c,L('الإصلاحات من قائمة محددة. القطع بتكلفة إضافية وبموافقتك.',34,'mada',600),905,1662,t,p+.4,'#BFD3E4','#BFD3E4',.02)
    # the handle is back where it belongs, and it works
    pr=ph(t,s+.55,s+.67)*(1-ph(t,s+.8,s+1.05))
    with at(c,118,1562,26*pr,-1.0,1.0): handle(c,ink=D3)
def closing(c,t):
    """Door swings shut over the last shot."""
    p=ei(ph(t,K.s11-.42,K.s11),2.1)
    if p<=0: return
    a=math.radians(88*(1-p)); cam=Cam(f=1500); 
    with plane(c,cam,(1080-1080*math.cos(a),0,-1080*math.sin(a)*.55),(math.cos(a),0,math.sin(a)*.55)): c.clipRect(skia.Rect.MakeWH(1080,1920)); face_door(c); c.drawRect(skia.Rect.MakeWH(1080,1920),fill(INKB,.4*(1-p))); 
