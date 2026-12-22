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
    pan(c,70,500,870,366); pan(c,70,900,870,220); pan(c,70,1154,870,196)
def words(c,ln,x,y,t,t0,col=WHITE,dcol=ORANGE,step=.07,align='r'): spk(c,ln,x,y,[t0+step*i for i in range(len(ln.words))],t,col,dcol,align)
def wa(c,x,y,r):
    p=skia.Path(); p.addCircle(x,y,r); q=Pc(f'M {x-r*.95} {y+r*1.08} L {x-r*.72} {y+r*.35} L {x-r*.2} {y+r*.85} Z'); p=skia.Op(p,q,skia.PathOp.kUnion_PathOp); c.drawPath(p,fill('#25C366'))
    with at(c,x,y,-45,r/50): c.drawPath(Pc('M -26 -12 C -26 -20 -12 -20 -11 -12 L -11 -4 C -4 0 4 0 11 -4 L 11 -12 C 12 -20 26 -20 26 -12 C 26 14 -26 14 -26 -12 Z'),fill(WHITE))
def s11(c,t):
    """The card is complete almost at once; after that only the voice moves through it."""
    u=t-K.s11; face_door(c); on=lambda d:u>=d
    if on(.07):
        c.drawRRect(rrect(76,142,330,196,18),fill(D3)); c.drawRRect(rrect(70,134,330,196,18),fill(WHITE)); 
        for x,y in((85,149),(385,149),(85,315),(385,315)): c.drawCircle(x,y,4.5,fill(STEELD))
        c.drawImageRect(logo(),skia.Rect.MakeXYWH(0,230,1000,540),skia.Rect.MakeXYWH(84,156,302,163),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
        L('تاورينج ستراكشر',72,'mada',900).draw(c,940,226,fill(WHITE)); L('صيانة منازل، الرياض',44,'mada',600).draw(c,940,296,fill('#BFD3E4'))
    if on(.15): L('بيت بدون تعليمات',122).draw(c,940,452,fill(WHITE),dot=fill(ORANGE))
    for i,(n,txt) in enumerate((('١','نصلّح ٣ أعطال صغيرة'),('٢','نغسل حتى ٤ مكيفات سبليت'),('٣','نفحص تسريبات السباكة والسخان'))):
        if on(.22+.06*i): y=570+i*113; badge(c,882,y,n,37); L(txt,52,'mada',800).draw(c,820,y+20,fill(WHITE))
    if on(.42):
        L(PRICE,190).draw(c,908,1078,fill(WHITE)); L('ريال',80).draw(c,908-L(PRICE,190).width-20,1078,fill(WHITE),dot=fill(ORANGE)); L('زيارة واحدة',58,'mada',800).draw(c,104,1000,fill(WHITE),align='l'); L('بدون اشتراك سنوي',40,'mada',800).draw(c,104,1070,fill(WHITE),align='l')
    if on(.50):
        c.drawRRect(rrect(70,1154,870,196,16),fill(ORANGE)); W_=WD('promise',[K.promise+.16*i for i in range(6)]+[K.promise+1.25,K.promise+1.55]); sp=t>=W_[0]-.05
        for ln,x,y,o in((L('أي ريال زيادة بدون موافقتك المكتوبة،',51,'mada',800),908,1232,0),(L('الزيارة مجانية.',80,'mada',900),908,1318,6)):
            # before he says it the promise is printed; as he says it, it is underlined word by word
            ln.draw(c,x,y,fill(WHITE))
            if sp:
                for i,w in enumerate(ln.words):
                    k=eo(ph(t,W_[min(o+i,len(W_)-1)],W_[min(o+i,len(W_)-1)]+.12),3)
                    if k>0 and o==6: c.drawRRect(rrect(x+w.x1-(w.x1-w.x0)*k,y+19,(w.x1-w.x0)*k,8,4),fill(WHITE))
    s=WD('send',[K.send+.16*i for i in range(4)])
    if on(.58): L('أرسل لنا تعليمات بيتكم',92).draw(c,908,1462,fill(WHITE),dot=fill(ORANGE)); wa(c,872,1546,35); L(PHONE,94).draw(c,814,1577,fill(WHITE)); L('الإصلاحات من قائمة محددة. القطع بتكلفة إضافية وبموافقتك.',33,'mada',600).draw(c,908,1646,fill('#BFD3E4'))
    arrow_home(c,t)
    pr=ph(t,s[1],s[1]+.12)*(1-ph(t,s[1]+.25,s[1]+.5))
    with at(c,112,1546,26*pr,-.98,.98): handle(c,ink=D3)
def arrow_home(c,t):
    """The arrow that had nothing to point at in this house has found its job."""
    a=WD('send',[K.send]*4)[2]; u=t-a
    if u<0: return
    x=lerp(1300,992,eo(ph(u,0,.32),4)); nod=-16*(math.sin(math.pi*ph(u,.55,.72))+math.sin(math.pi*ph(u,.80,.97)))-16*math.sin(math.pi*ph(t,K.end-1.25,K.end-1.02))
    with at(c,x+nod,1546,180): arrow(c,Pc('M -62 0 L 62 0'),30,head=62,ink=False)
def closing(c,t):
    """Door swings shut over the last shot."""
    p=ei(ph(t,K.s11-.42,K.s11),2.1)
    if p<=0: return
    a=math.radians(88*(1-p)); cam=Cam(f=1500); 
    with plane(c,cam,(1080-1080*math.cos(a),0,-1080*math.sin(a)*.55),(math.cos(a),0,math.sin(a)*.55)): c.clipRect(skia.Rect.MakeWH(1080,1920)); face_door(c); c.drawRect(skia.Rect.MakeWH(1080,1920),fill(INKB,.4*(1-p))); 
