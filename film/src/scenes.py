from props import *
from cues import K,WD
from config import *
SKY='#BFDDEE'; SKYD='#8FBCD8'; SKYL='#DDEEF6'; CARPET='#2B4F78'
def spk(c,line,x,y,words,t,col=NAVY,dcol=ORANGE,align='r',fn=None,dfn=None,lag=.05):
    """Words are stamped on the beat they are spoken; their dots land a few frames later."""
    def f(i,w):
        d=fn(i,w) if fn else (0,0,0)
        return d if t>=words[min(i,len(words)-1)] else (0,99999,0)
    def g(i,j,cx,cy):
        t0=words[min(i,len(words)-1)]+lag+j*.028
        if t<t0: return None
        r=dfn(i,j,cx,cy) if dfn else (0,0,1)
        return r
    line.draw(c,x,y,fill(col),align,fill(dcol),f,g)
def settle(t,a,d,over=.06):
    """Fast, decisive move with one small overshoot (used for objects with weight only)."""
    p=ph(t,a,a+d)
    return eo(p,4)+over*math.sin(math.pi*clamp((t-a-d*.45)/(d*1.1)))*(t<a+d*1.55) if t>a else 0
def host(c,t,x,y,s,R=None,Lh=None,turn=0,mouth=0,L1=168,L2=156,face={},breath=0,prop=None,feet=False,over=(),grip_only=False):
    """R = viewer's-right arm (wrist x,y, kind, angle, elbow side); Lh = viewer's-left arm."""
    with at(c,x,y,0,s):
        if feet: feet_front(c)
        b=breath+.18*math.sin(t*1.9); torso_front(c,breath=b); T0=TORSO[0]
        args=[]
        if R: args.append(((122,64-b*7),R,1))
        if Lh: args.append(((-122,64-b*7),Lh,-1))
        def draw(a,fore=False):
            sh,(wx,wy,k,an,sd),fl=a; TORSO[0]=T0; arm(c,sh,(wx,wy),k,an,side=sd,l1=L1,l2=L2,flip=fl*(-1 if k=='up' else 1),hs=1.12,fore=fore)
        for a in args: draw(a)
        with at(c,0,-b*7,turn*2.2): head_front(c,turn=turn,mouth=mouth,sway=turn*8,**face)
        if prop: prop(c)
        for a in args:
            sh,(wx,wy,k,an,sd),fl=a
            if fl in over:
                draw(a,True)
from actors import _outline
# =============================================================== 1. HOOK
def majlis_wall(c,cam,z=900,light=True,door=True,dz=0):
    box(c,cam,-260,1380,-120,1700,z,MINT,MINTD,MINTL,CARPET,'#D9EFE4')
    with plane(c,cam,(-260,-120,z)):
        cornice(c,1640); c.drawRect(skia.Rect.MakeXYWH(0,1250,1640,570),fill(MINTD)); c.drawRect(skia.Rect.MakeXYWH(0,1240,1640,14),fill('#EAF5EF'))
        if light: c.drawPath(Pc('M 40 420 L 470 330 L 600 1700 L 160 1700 Z'),fill(MINTL,.75))
def s1(c,t):
    rip=getattr(K,'rip',.07); out=eo(ph(t,rip,rip+.46),4); zz=lerp(1.75,1,out)
    c.translate(540,960); c.scale(zz,zz); c.rotate(-4*(1-out)); c.translate(-lerp(716,470,out),-lerp(1120,960,out)); c.translate(0,0)
    cam=Cam(x=560,y=980,f=1500); majlis_wall(c,cam,z=300)
    with plane(c,cam,(-260,-120,300)):
        with at(c,1000,640): frame(c,0,0,470,1180); door_scaled(c,470/430,1180/1010)
        with at(c,880,1010,0,1.6): host_shadow(c)
    with plane(c,cam,(-520,1700,160)): cushion_row(c,0,0,640,n=2)
    # frame one: the handle is already losing. then it gives.
    st=(1 if t<rip else 0)*2.5*math.sin(t*160); pull=eo(ph(t,rip,rip+.40),4); sh=settle(t,K.hook_lose-.05,.42); one=settle(t,K.hook_one-.10,.34)
    arc=math.sin(pull*math.pi)
    hx=lerp(262,26,pull)-sh*62+one*56+st; hy=lerp(156,236,pull)-sh*22+one*26-40*arc; hs=lerp(.86,1.5,pull)+.25*arc; hr=lerp(0,10,pull)-sh*22+one*11; fx=lerp(-1,1,io(ph(t,rip+.02,rip+.2)))
    fx=fx if abs(fx)>.12 else .12
    wx=lerp(hx+66,hx+76,pull); wy=lerp(hy-34,hy+62,pull)
    def prop(c):
        with at(c,hx,hy,hr,hs*fx,hs): handle(c,lerp(30,66,pull))
    L_=(lerp(-160,-222,one),lerp(366,20,one),'up' if one>.45 else 'rest',lerp(95,-90,one),1 if one<.12 else -1)
    host(c,t,400,905,1.36,R=(wx,wy,'grip',lerp(92,198,pull)+hr*.3,-1),Lh=L_,turn=lerp(.9,-.1,pull)-sh*.45+one*.45,prop=prop,over=(1,),grip_only=True)
    ft=t-rip
    if ft<0:
        with at(c,706,1190,-20): ol(c,Pc('M -9 -20 L 9 -20 L 6 26 L 0 34 L -6 26 Z'),STEEL,5); ol(c,rr(-18,-30,36,14,5),STEEL,5)
    elif ft<.7:
        with at(c,706+230*ft,1190-560*ft+2600*ft*ft,-20+ft*820,1.15): ol(c,Pc('M -9 -20 L 9 -20 L 6 26 L 0 34 L -6 26 Z'),STEEL,5); ol(c,rr(-18,-30,36,14,5),STEEL,5)
    c.translate(-70,0); w=K.hook_a
    spk(c,L('يد الباب',228),935,342,WD('hook1',[0,w+.25,w+.45])[1:],t)
    if t>K.hook_one: spk(c,L('العدد: ١ فقط',104),935,474,[K.hook_one,K.hook_one+.12,K.hook_one+.12,K.hook_one+.34],t)
def door_scaled(c,sx,sy,**k):
    c.save(); c.scale(sx,sy); door_leaf(c,**k); c.restore()
def host_shadow(c):
    c.save(); q=skia.Path(); q.addOval(skia.Rect.MakeXYWH(-130,-290,260,330)); q.addPath(Pc('M -180 0 C -260 120 -240 500 -260 900 L 260 900 C 240 500 260 120 180 0 Z')); c.drawPath(skia.Simplify(q),halftone(NAVY,.5,9,.42)); c.restore()
# =============================================================== 2 / 7. THE WHOLE HOUSE
ROOMS=dict(bath=(70,560,560,965),kitch=(590,560,1010,965),wash=(70,1005,560,1475),maj=(590,1005,1010,1475))
def room(c,cam,r,wall,side,floor,ceil,z=230,sl=None):
    x0,y0,x1,y1=r; box(c,cam,x0,x1,y0,y1,z,wall,side,sl or side,floor,ceil,near=0)
def house(c,t,k=0.0,cam=None,path=0.0,flood=0.0,seat=True):
    """k = how far the house has stopped obeying. Everything mechanical shakes with k; nobody's coffee does."""
    cam=cam or Cam(f=1500); n=lambda i,f=17:noise(t*f,i)*k
    c.save(); c.drawRect(skia.Rect.MakeXYWH(-800,-800,2700,3600),fill(SKY)); c.translate(0,44)
    for x,y,s_ in((-20,430,1.0),(250,470,.7)): 
        with at(c,x+4*t,y,0,s_): c.drawPath(Pc('M 0 40 C -10 0 50 -20 80 0 C 100 -50 190 -40 190 10 C 240 0 250 40 230 40 Z'),fill(WHITE,.75))
    # roof
    with plane(c,cam,(0,0,60)):
        for i,x in enumerate((640,)): 
            with at(c,x+6*n(1),528,3*n(2),1.0): tank(c)
        c.drawPath(Pc('M 850 528 L 850 470'),stroke(NAVY,10)); 
        with at(c,850,468,-28+4*n(3)): ol(c,Pc('M -52 0 C -40 44 40 44 52 0 Z'),WHITE,6); c.drawLine(0,0,0,-34,stroke(NAVY,6)); c.drawCircle(0,-36,7,fill(NAVY))
    room(c,cam,ROOMS['bath'],PINK,PINKD,'#D98B80',PINKL); room(c,cam,ROOMS['kitch'],'#F6D27A','#E3B752','#C9973A','#FBE6B0'); room(c,cam,ROOMS['wash'],SKY,SKYD,'#6D9DBD',SKYL); room(c,cam,ROOMS['maj'],MINT,MINTD,CARPET,MINTL)
    x0,y0,x1,y1=ROOMS['bath']
    with plane(c,cam,(x0,y0,229)):
        c.save(); c.clipRect(skia.Rect.MakeWH(x1-x0,y1-y0)); tiles(c,x1-x0,y1-y0,58); c.restore()
    x0,y0,x1,y1=ROOMS['kitch']
    with plane(c,cam,(x0,y0,229)):
        ol(c,rr(30,40,170,96,8),WHITE,5); ol(c,rr(214,40,170,96,8),WHITE,5); c.drawCircle(184,88,6,fill(NAVY)); c.drawCircle(230,88,6,fill(NAVY))
    x0,y0,x1,y1=ROOMS['wash']
    with plane(c,cam,(x0,y0,229)):
        c.drawRect(skia.Rect.MakeXYWH(0,250,490,240),fill(SKYD)); c.save(); c.translate(20,70); c.clipRect(skia.Rect.MakeWH(190,330)); tiles(c,190,330,48); c.restore()
        ol(c,rr(58,86,118,130,14),SKYL,6); c.drawPath(Pc('M 80 180 L 130 110'),stroke(WHITE,10))
    x0,y0,x1,y1=ROOMS['maj']
    with plane(c,cam,(x0,y0,229)):
        c.drawRect(skia.Rect.MakeXYWH(0,0,420,20),fill('#EAF5EF')); c.drawRect(skia.Rect.MakeXYWH(0,300,420,170),fill(MINTD)); ol(c,rr(120,70,170,110,6),WHITE,5); c.drawPath(Pc('M 140 160 L 190 110 L 220 140 L 250 100 L 276 160 Z'),fill(MINTD))
    with plane(c,cam,(0,0,150)):
        # bathroom: shower, heater, toilet
        with at(c,455+5*n(4),700+7*n(5),4*n(6),.38): heater(c,needle=.3+.8*min(k*1.3,1)+.04*n(7))
        with at(c,300+3*n(8),958,2.5*n(9),.62): toilet(c,lid=k*(.6+.6*abs(n(10))))
        hose(c,130,690,t,k)
        # kitchen: she catches the drip without looking up
        ol(c,rr(620,830,190,128,8),WHITE,6); ol(c,rr(640,850,150,60,6),'#7C90A4',5)
        with at(c,712+4*n(11),760+3*n(12),2*n(13),.32): pot(c,sticker=False,level=.3)
        # wash hall
        with at(c,170,1245,0,.36): spout(c); basin(c)
        with at(c,300,1050+3*n(14),1.5*n(15),.36): ac(c)
        with at(c,372+14*math.sin(t*2.6)*flood,1388+4*n(16)+(-flood*70),3*n(17)+7*math.sin(t*2.2)*flood,.30): pot(c,level=.9)
    tl=t
    with plane(c,cam,(0,0,120)):
        by=0
        if k>.02: stream(c,268,830-290*min(1,k*2)*(.75+.25*noise(t*9,3)),832,42*min(1,k*2),t)          # geyser
        with at(c,868,792,0,.40): woman(c)
        bowl=(872+0,640)
        if k>.05: stream(c,924,596,664,14*min(1,k*2),t)
        with at(c,868,792,0,.40): TORSO[0]=None; arm(c,(84,66),(140,-282) if k>.05 else (-190,80),'grip',-90 if k>.05 else 170,side=1 if k>.05 else 1,l1=180,l2=180,w=(76,70),sh_col='#532047',col='#6B2D5C',skin=SKIN2,dark=SKIN2D)
        if k>.05:
            with at(c,924,672): ol(c,Pc('M -40 -14 L 40 -14 C 36 22 -36 22 -40 -14 Z'),WHITE,5)
    # door between majlis and hall is the middle wall: seen edge-on it slams with the pressure
    with plane(c,cam,(0,0,90)):
        # grandfather and the kid
        with at(c,900,1466,0,.62): grandpa(c,cup=(0,-26*max(0,math.sin(t*2.1))**6),nod=0)
        with at(c,760,1468,0,.52): kabsa(c)
        if k<=.02 and path<=0 and False: pass
        with at(c,486,1326,0,.46): kid(c)
        if k>.05: umbrella(c,486,1236,min(1,(k-.05)*6),t)
    # slabs and walls: the cut face of the house
    f=skia.Path(); f.addRect(skia.Rect.MakeLTRB(40,528,1040,1510)); 
    for r in ROOMS.values(): f.addRect(skia.Rect.MakeLTRB(*r))
    f.setFillType(skia.PathFillType.kEvenOdd)
    with plane(c,cam,(0,0,0)):
        c.drawPath(f,stroke(NAVY,9)); c.drawPath(f,fill(WHITE)); c.drawPath(f,halftone(NAVY,.16,11,.3))
        c.drawRect(skia.Rect.MakeXYWH(-300,1510,1700,900),fill('#1D456B')); c.drawRect(skia.Rect.MakeXYWH(-300,1506,1700,10),fill(NAVY))
        for i in range(26): c.drawCircle(hsh(i)*1080,1560+hsh(i+70)*330,5+9*hsh(i+30),fill('#2B5A86'))
        # doorway through the middle wall
        c.drawRect(skia.Rect.MakeXYWH(556,1150,38,325),fill(MINTL)); c.drawLine(556,1150,594,1150,stroke(NAVY,8)); 
        a=(abs(math.sin(t*13))*.9 if k>.3 else 0)*min(1,k); dw=skia.Path(); dw.addRect(skia.Rect.MakeXYWH(566-a*70,1154,18+a*70,318)); ol(c,dw,DOOR,5)
        pipes(c,t,k)
    if flood>0:
        with plane(c,cam,(0,0,10)):
            y=1475-flood*92; p=skia.Path(); p.moveTo(74,1475); p.lineTo(74,y)
            for i in range(25): p.lineTo(74+i*482/24,y+8*math.sin(i*.9+t*9)+6*noise(i*.5+t*4,5))
            p.lineTo(556,1475); p.close(); c.drawPath(p,fill(WATER,.86)); c.drawPath(p,stroke(NAVY,5))
    c.restore()
def jet(c,x,y,an,ln,w,t,g=.9):
    """Pressurised leak: a solid ribbon that breaks into drops."""
    if ln<12: return
    r=math.radians(an+4*noise(t*13,int(x))); n=10; q=[]
    for i in range(n+1):
        k=i/n; d=ln*k; q.append((x+math.cos(r)*d,y+math.sin(r)*d+g*ln*.45*k*k))
    l=[];rr_=[]
    for i in range(n+1):
        a=q[max(0,i-1)];b=q[min(n,i+1)]; h=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; nx,ny=-(b[1]-a[1])/h,(b[0]-a[0])/h; ww=w*(.5+.75*i/n)*(1+.22*noise(i*.9-t*16,int(y)))/2; l.append((q[i][0]+nx*ww,q[i][1]+ny*ww)); rr_.append((q[i][0]-nx*ww,q[i][1]-ny*ww))
    p=skia.Path(); p.moveTo(*l[0]); [p.lineTo(*v) for v in l[1:]]; [p.lineTo(*v) for v in reversed(rr_)]; p.close(); c.drawPath(p,stroke(NAVY,9)); c.drawPath(p,fill(WATER))
    m=skia.Path(); m.moveTo(*q[0]); [m.lineTo(*v) for v in q[1:-1]]; c.drawPath(m,stroke(WATERL,w*.24))
    ex,ey=q[-1]
    for i in range(5):
        u=(i/5+t*2.6)%1; a=r+(hsh(i+int(x))-.5)*1.5+.5; drop(c,ex+math.cos(a)*u*62,ey+math.sin(a)*u*40+90*u*u,(8+5*hsh(i))*(1-.6*u),vy=300)
def umbrella(c,x,y,o,t):
    with at(c,x+16,y+70,6): c.drawLine(0,-150,0,40,stroke(NAVY,8)); w=92*eo(o); ol(c,Pc(f'M {-w} -118 C {-w*.9} -196 {w*.9} -196 {w} -118 C {w*.66} -134 {w*.33} -134 {w*.33} -118 C {w*.2} -134 {-w*.2} -134 {-w*.33} -118 C {-w*.5} -134 {-w*.8} -134 {-w} -118 Z'),RED,6)
def hose(c,x,y,t,k):
    """Shower hose: hangs, then becomes a snake."""
    ol(c,rr(x-20,y-24,40,48,8),STEEL,5); a=min(1,k*1.6)
    e=(x+80+90*noise(t*3.1,1),y+130-90*a+60*noise(t*3.7,2)) if a>0 else (x+34,y+150)
    q=(x+34,y+60); hx=lerp(q[0],e[0],a); hy=lerp(y+60,e[1],a)
    p=skia.Path(); p.moveTo(x,y); p.cubicTo(x-60-70*a*noise(t*4,3),y+170,x+110+80*a*noise(t*4.3,4),y+260,hx,hy); c.drawPath(p,stroke(NAVY,17)); c.drawPath(p,stroke(STEEL,9))
    an=lerp(90,30+75*noise(t*3.3,5),a)
    if a>.05: jet(c,hx+math.cos(math.radians(an))*32,hy+math.sin(math.radians(an))*32,an,170*a,26,t)
    with at(c,hx,hy,an): ol(c,rr(-14,-13,40,26,8),STEEL,5); ol(c,rr(24,-19,14,38,5),WHITE,5)
def pipes(c,t,k):
    """Plumbing runs inside the cut walls, so trouble can travel."""
    P1=[Pc('M 640 528 L 640 545 L 575 545 L 575 984'),Pc('M 575 984 L 100 984 L 100 1010'),Pc('M 575 640 L 562 640')]
    for p in P1: c.drawPath(p,stroke(NAVY,24)); c.drawPath(p,stroke('#D08C57',14))
    if k>.02:
        for i,(x,y,a,l_) in enumerate(((575,650,-12,120),(575,880,190,150),(330,984,74,110),(236,984,110,90),(575,800,8,90))):
            u=clamp((k-.12*i)*3)
            if u>0: jet(c,x,y,a,l_*u*(.8+.3*noise(t*6,i)),17,t)
        jet(c,706,440,-28,120*k,30,t); 
def s2(c,t):
    p=ph(t,K.wash+.15,K.s3-.35); house(c,t,0)
    # the errand, as planned: ten seconds, one arrow
    c.translate(0,44); a=Pc('M 690 1330 C 690 1230 640 1270 560 1290 C 420 1330 330 1300 236 1262'); arrow(c,a,20,head=40,prog=io(p)) if p>.03 else None
    with at(c,700,1296,0,.33): torso_front(c,h=520); head_front(c,'white',skin=SKIN2,dark=SKIN2D)
    c.translate(0,-44); w=K.wash; w1=WD('wash',[w]*4)[-1]+.14; spk(c,L('لغسل اليد قبل العشا',122),945,248,WD('wash',[w,w+.28,w+.58,w+.82]),t)
    if t>w1: spk(c,L('المدة: ١٠ ثواني',78),945,356,[w1,w1+.12,w1+.2],t)
# =============================================================== 3 / 10. DOOR + HALL (one continuous 3D set)
DX0,DX1,DY0,FY,DZ=190,650,520,1600,250
def hall_set(c,cam,t,after=False,ang=0.0,sag=1.0,lift=0.0,behind=None,inside=None,wall_text=None,tap=0.0,arrow_fn=None,handle_on=False,hrot=0,far=None):
    HX0,HX1,HY0,FZ=60,900,250,1650
    c.drawRect(skia.Rect.MakeWH(W,H),fill(CARPET))
    # hall
    box(c,cam,HX0,HX1,HY0,FY,FZ,SKY,SKYD,'#A9CFE4','#7FA9C4',SKYL,near=DZ)
    for i in range(7):
        z=DZ+i*220
        with plane(c,cam,(HX0,FY,z),(1,0,0),(0,0,1)): c.drawRect(skia.Rect.MakeXYWH(0,0,HX1-HX0,5),fill(NAVY,.16))
    for i in range(6):
        with plane(c,cam,(HX0+i*168,FY,DZ),(1,0,0),(0,0,1)): c.drawRect(skia.Rect.MakeXYWH(0,0,5,FZ-DZ),fill(NAVY,.16))
    with plane(c,cam,(HX0,HY0,FZ)):
        tiles(c,840,1350,105); c.drawRect(skia.Rect.MakeXYWH(0,0,840,170),fill(SKY)); c.drawRect(skia.Rect.MakeXYWH(0,164,840,12),fill(WHITE))
        ol(c,rr(200,270,440,470,40),SKYL,9); c.drawPath(Pc('M 260 660 L 470 320 M 380 690 L 560 400'),stroke(WHITE,26))
        if arrow_fn: pass
    with plane(c,cam,(480,FY-650,FZ-160)): spout(c,own=after,on=-90*min(tap,1)) ; basin(c)
    if tap>0:
        with plane(c,cam,(480,FY-650,FZ-165)): stream(c,-170,-168,18,40*min(1,tap*1.4),t,wob=.35 if after else 1); basin_lip(c)
    # AC on the left wall, in true perspective
    with plane(c,cam,(HX0+2,520,720),(0,0,1),(0,1,0)): ac(c,520,clean=after)
    if not after:
        with plane(c,cam,(210,FY-150,980)): c.scale(.62,.62); pot(c,level=.8)
        u=(t*1.15)%1
        if u<.62: 
            with plane(c,cam,(210,0,980)): drop(c,0,700+ (u/.62)**2*750,18,vy=800*u)
    if far: far(c,cam)
    if behind: behind(c,cam)
    # majlis side of the wall
    with plane(c,cam,(-500,-500,DZ)):
        w=skia.Path(); w.addRect(skia.Rect.MakeWH(2100,FY+500)); w.addRect(skia.Rect.MakeLTRB(DX0+500,DY0+500,DX1+500,FY+500)); w.setFillType(skia.PathFillType.kEvenOdd)
        c.drawPath(w,fill(MINT)); c.save(); c.clipPath(w,True); c.drawRect(skia.Rect.MakeXYWH(0,1640,2100,470),fill(MINTD)); c.drawRect(skia.Rect.MakeXYWH(0,1630,2100,12),fill('#EAF5EF')); c.drawRect(skia.Rect.MakeXYWH(0,2040,2100,60),fill('#EAF5EF')); c.drawPath(Pc('M 1330 700 L 1600 660 L 1680 2100 L 1390 2100 Z'),fill(MINTL,.6)); c.restore()
        c.translate(500,500); frame(c,DX0,DY0,DX1-DX0,FY-DY0,t=46)
    if wall_text:
        with plane(c,cam,(0,0,DZ)): wall_text(c)
    # leaf
    w=DX1-DX0; a=math.radians(ang); s=0 if after else sag
    O=(DX1-w*math.cos(a),DY0,DZ+w*math.sin(a))
    with plane(c,cam,O,(math.cos(a),0,-math.sin(a))):
        c.translate(w,0); c.rotate(-1.5*s*(1-lift)); c.translate(-w,-0+ (6*s if lift<1 else 0)-5*lift)
        door_scaled(c,w/430,(FY-DY0)/1010,hand_on=1.0 if handle_on else 0,rot=hrot)
        if ang>3: c.drawRect(skia.Rect.MakeWH(w,FY-DY0),fill(INKB,.10+.25*min(1,ang/80)))
    if inside: inside(c,cam)
    with plane(c,cam,(-300,FY,DZ),(1,0,0),(0,0,-1)): c.drawRect(skia.Rect.MakeXYWH(0,0,1800,1200),fill(CARPET)); c.drawRect(skia.Rect.MakeXYWH(0,150,1800,16),fill('#7E1D29')); c.drawRect(skia.Rect.MakeXYWH(0,184,1800,8),fill('#E9C9A0'))
    sandals(c,cam,after)
def sandal(c,flip=False,col='#5B3A2A',s=1.0):
    c.save(); c.scale(s,s); b=Pc('M -74 4 C -80 -16 -52 -26 -20 -20 C 6 -16 24 -24 50 -22 C 78 -20 84 4 60 10 C 20 16 -50 18 -74 4 Z'); 
    c.drawPath(b,stroke(NAVY,13)); c.drawPath(b,fill('#C99A6B' if flip else '#3E271C'))
    if flip:
        for i in range(5): c.drawPath(Pc(f'M {-48+i*22} -12 l 10 16'),stroke('#8E6238',5))
    else: c.drawPath(b,fill('#8B5E3C')); c.drawPath(Pc('M -44 -8 C -30 -44 10 -44 18 -10'),stroke(NAVY,30,cap='butt')); c.drawPath(Pc('M -44 -8 C -30 -44 10 -44 18 -10'),stroke(col,17,cap='butt'))
    c.restore()
def sandals(c,cam,after=False):
    with plane(c,cam,(0,0,130)):
        for x,y,r,f,cl in(((60,1622,0,0,'#5B3A2A'),(196,1622,0,0,'#5B3A2A'),(110,1672,0,0,INKB),(246,1672,0,0,INKB)) if after else ((52,1618,-8,0,'#5B3A2A'),(200,1632,14,1,'#5B3A2A'),(112,1676,5,0,INKB),(262,1672,-24,0,INKB))):
            with at(c,x,y,r): sandal(c,bool(f),cl,.92)
def basin_lip(c):
    ol(c,rr(-306,-14,612,44,20),WHITE,7); c.drawRRect(rrect(-290,12,580,14,7),fill(PINKD,.6))
def guest_back(c,cam,x,z,lean=0,walk=None,reach=None,kind='grip',ang=-60,hold=False,s=1.0,fade=0,rs=1,rl=(170,160)):
    with plane(c,cam,(x,FY-800*s,z)):
        c.scale(s,s); c.translate(0,800); c.rotate(lean); c.translate(0,-800)
        feet_front(c,phase=walk); sw=0 if walk is None else 10*math.sin(walk*2*math.pi); torso_back(c,sway=sw); T0=TORSO[0]
        if reach:
            def h():
                if hold:
                    with at(c,reach[0]-34,reach[1]-4,hold,-.86,.86): handle(c,0)
            arm(c,(-122,66),reach,kind,ang,side=rs,l1=rl[0],l2=rl[1],hold=h,skin=SKIN2,dark=SKIN2D)
        else: arm(c,(-122,66),(-158,372),'rest',95,side=1,skin=SKIN2,dark=SKIN2D)
        TORSO[0]=T0; arm(c,(122,66),(158,372),'rest',85,side=-1,flip=-1,skin=SKIN2,dark=SKIN2D)
        head_back(c)
def s3(c,t):
    jolt=0 if t<K.shoulder else 1
    p1=ph(t,K.shoulder,K.shoulder+.10)*(1-ph(t,K.shoulder+.12,K.shoulder+.34)); p2=eo(ph(t,K.push,K.push+.12),3)
    lift=max(p1*.7,p2); op=io(ph(t,K.open,K.open+.62)); 
    back=ph(t,K.close-.1,K.close+.75); ang=74*op
    if t>K.close-.1: ang=74*(1-eo(back,2.2))+8.5*eo(back,2.2)
    if t>K.click-.34: ang=8.5*(1-ei(ph(t,K.click-.34,K.click),2.4))
    if t>K.click: ang=0
    go=io(ph(t,K.open+.12,K.close+.55))
    cam=Cam(f=1500,y=985,x=540+30*ei(p2,2)*(1-op)); shake=5*math.exp(-14*max(0,t-K.shoulder))*(t>K.shoulder)+7*math.exp(-14*max(0,t-K.push))*(t>K.push)+4*math.exp(-20*max(0,t-K.click))*(t>K.click)
    c.save(); c.translate(shake*noise(t*40,1),shake*noise(t*40,2))
    gx=lerp(505,440,go)-26*p1-34*p2*(1-op); gz=lerp(110,1250,go); walk=(t-K.open)*1.9 if go>0 and go<1 else None
    def guest(c,cam):
        if go<.985: guest_back(c,cam,gx,gz,lean=-3*p1-5*p2*(1-op),walk=walk,reach=(-258+22*p1+20*p2,326-10*lift) if go<.10 else (-196,356),ang=8 if go<.10 else 100,hold=(12+26*ph(t,K.shoulder-.35,K.shoulder-.1)) if go<.10 else 60)
    def txt(c):
        up=-26*lift*(1-op)-26*op
        # the word door hangs from its hinge
        hang=lambda i,w:(0,up if i==0 else 0,0)
        q=L('الباب يُفتح بالكتف'.replace('ُ',''),134)
        if t<K.close-.12: spk(c,q,955,335,WD('door',[K.door,K.door+.38,K.shoulder]),t,fn=lambda i,w:(0,(up*1.6 if i==1 else 0),(-7*(1-lift)*(1-op) if i==0 else 0)))
        else:
            g=(1-ph(t,K.click-.05,K.click))*1.0
            spk(c,L('ويغلق بالنيّة'.replace('ّ',''),158),955,335,[K.close,K.faith],t,fn=lambda i,w:(0,0,-5.5*g) if i==0 else (0,0,0))
    look=io(ph(t,K.faith+.35,K.faith+.6))-io(ph(t,K.click+.22,K.click+.42))
    def fg(c,cam):
        with plane(c,cam,(945,FY-800,20)): 
            pt=settle(t,K.shoulder-.32,.34,.04)*(1-io(ph(t,K.open,K.open+.35))); host(c,t,0,0,1.0,over=(-1,) if pt>.05 else (),Lh=(lerp(-158,44,pt),lerp(372,140,pt)+16*math.sin(math.pi*ph(t,K.shoulder,K.shoulder+.2)),'flat' if pt>.3 else 'rest',lerp(96,-34,pt),1),R=(156,372,'rest',85,-1),turn=-.95*look-.25,feet=True)
    inh=(gz<DZ)
    hall_set(c,cam,t,ang=ang,lift=lift if op<.01 else (1-ph(t,K.click-.02,K.click+.02)*1.0 if t<K.click else 0),behind=None if inh else guest,wall_text=txt,inside=lambda c,cam:((guest(c,cam) if inh else None)))
    fg(c,cam); c.restore()
# =============================================================== 4. AC + POT
def dot_falls():
    """When each dot of «المكيف ينقط» lets go. Shared by picture and sound."""
    ln=L('المكيف ينقط',158); order=[(1,3),(1,4),(1,0),(1,1),(1,2),(0,0),(0,1),(0,2)]; ox=478+ln.width/2; f={}; n_=0
    for i,j in order:
        if j<len(ln.words[i].dots):
            b=ln.words[i].dots[j].computeTightBounds(); f[(i,j)]=(K.drip+.42+n_*.115,ox+b.centerX(),700+b.centerY(),b.width()/2); n_+=1
    return f,3000
def s4(c,t):
    cam=Cam(f=1500,y=960); box(c,cam,-100,1180,60,1560,300,SKY,SKYD,'#A9CFE4','#7FA9C4',SKYL,near=-1000)
    with plane(c,cam,(-100,60,300)): c.drawRect(skia.Rect.MakeXYWH(0,1010,1280,490),fill(SKYD)); c.drawRect(skia.Rect.MakeXYWH(0,1000,1280,14),fill(WHITE)); c.drawPath(Pc('M 330 250 L 1010 250 L 1090 430 L 1090 470 L 330 470 Z'),halftone(NAVY,.4,12,.34))
    for i in range(9):
        with plane(c,cam,(-100+i*160,1560,-1000),(1,0,0),(0,0,1)): c.drawRect(skia.Rect.MakeXYWH(0,0,5,1300),fill(NAVY,.16))
    with plane(c,cam,(180,170,180)): c.scale(1.25,1.25); ac(c,560)
    rim=1235; by=700; ln=L('المكيف ينقط',158)
    # dots of the sentence let go, one after another, and land in the pot
    falls,G=dot_falls(); ox=478+ln.width/2; hits=[]
    for (i,j),(t0,x,y,r) in falls.items(): hits.append((t0+math.sqrt(2*(rim-y)/G),x))
    nh=sum(t>h for h,_ in hits); 
    with plane(c,cam,(0,0,0)):
        kick=sum(5*math.exp(-26*(t-h))*(t>h) for h,_ in hits)
        q=skia.Path(); q.addOval(skia.Rect.MakeXYWH(248,rim+208,520,70)); c.drawPath(q,halftone(NAVY,.55,11,.42))
        def dfn(i,j,cx,cy):
            f=falls.get((i,j))
            if f and t>f[0]: return None
            if f and t>f[0]-.16: return (1.5*math.sin(t*90),3*ph(t,f[0]-.16,f[0]),1)
            return (0,0,1)
        spk(c,ln,478,by,[K.ac,K.drip],t,align='c',dfn=dfn)
        with at(c,478,rim+kick,.4*kick*math.sin(t*60),1.02): pot(c,level=.45+.05*nh,dots=nh)
        # the unit's own drip keeps time
        for d0 in (K.s4+.05,K.s4+.62,K.drip+.3,K.drip+1.0,K.pot+.35,K.pot+1.1):
            u=t-d0; y=395+.5*G*u*u*.8
            if 0<=u and y<rim: drop(c,600,y,17,vy=G*u) if y>395 else None
        for h,x in hits:
            if 0<=t-h<.45: splash(c,lerp(478,x,.36),rim-4,t-h,.62,5,col=ORANGE if False else WATER,seed=int(x))
        if t>K.pot-.05: spk(c,L('القدر مو للعشا',136),478,945,WD('pot',[K.pot,K.notdinner,K.notdinner+.2]),t,align='c')
    # guest: considers it. Reconsiders.
    g=eo(ph(t,K.drip+.25,K.drip+.7),3)-io(ph(t,K.notdinner+.35,K.notdinner+.8)); dip=io(ph(t,K.drip+.8,K.drip+1.2))-io(ph(t,K.notdinner+.05,K.notdinner+.35))
    if g>0:
        with plane(c,cam,(1350-g*300,760+dip*70,-60)):
            c.rotate(-13*dip); torso_side(c); arm(c,(6,84),(-128,300),'grip',165,side=-1,l1=150,l2=146,skin=SKIN2,dark=SKIN2D,hold=lambda:handle_at(c,-160,296,14,.85))
            with at(c,-4,0): head_side(c,tilt=-9*dip,gaze=.3)
def handle_at(c,x,y,r,s): 
    with at(c,x,y,r,s): handle(c,46)
# =============================================================== 5-6. TAP, THEN STRAIGHT UP THE WALL TO THE HEATER
HY=-2010
def s5(c,t):
    up=io(ph(t,K.up,K.up+.70)); cy=lerp(960,HY+960,up); sk=9*math.exp(-9*(t-K.clunk))*(t>K.clunk)
    rum=ph(t,K.up+.6,K.s7)*(t>K.up); sk+=2.5*rum
    cam=Cam(f=1500,y=cy+sk*noise(t*38,2),x=540+sk*noise(t*38,1))
    c.drawRect(skia.Rect.MakeWH(W,H),fill(PINKL))
    seam=[(i,j) for i in range(5,7) for j in range(0,40)]
    with plane(c,cam,(-200,-2480,120)):
        tiles(c,1500,2360,118,PINK,PINKL); c.save(); c.translate(0,2520); tiles(c,1500,1900,118,PINK,PINKL); c.restore()
    with plane(c,cam,(0,0,120)):
        c.drawRect(skia.Rect.MakeXYWH(-300,-120,1700,160),fill(WHITE)); c.drawRect(skia.Rect.MakeXYWH(-300,-120,1700,160),halftone(NAVY,.2,12,.3)); c.drawLine(-300,-120,1400,-120,stroke(NAVY,8)); c.drawLine(-300,40,1400,40,stroke(NAVY,8))
        # the trouble inside the wall: a lump that climbs, popping tiles
        if t>K.clunk:
            pth=Pc('M 560 1010 L 560 -10 C 560 -40 550 -40 530 -40 L 262 -40 C 236 -40 229 -50 229 -74 L 229 -740'); pm=skia.PathMeasure(pth,False); LN=pm.getLength(); uu=clamp((t-K.clunk)/(K.up+.70-K.clunk))**1.5; d_=LN*uu
            m=skia.Path(); pm.getSegment(0,d_,m,True); c.drawPath(m,stroke(NAVY,58,cap='butt')); c.drawPath(m,stroke('#D08C57',42,cap='butt')); c.save(); c.translate(-10,0); c.drawPath(m,stroke('#EDB98C',9,cap='butt')); c.restore()
            if uu<1:
                ps,tn=pm.getPosTan(d_); 
                with at(c,ps.x(),ps.y(),math.degrees(math.atan2(tn.y(),tn.x()))+90): c.drawOval(skia.Rect.MakeXYWH(-62,-70,124,156),fill(NAVY)); c.drawOval(skia.Rect.MakeXYWH(-53,-61,106,138),fill('#D08C57')); c.drawOval(skia.Rect.MakeXYWH(-32,-44,26,60),fill('#F5D0AE'))
            for j in range(5):
                yy=900-j*205; tt=t-(K.clunk+ ((1010-yy)/2180)**(1/1.12)*(K.up+.70-K.clunk)*.72)
                if tt>0:
                    for sd in(-1,1): c.drawRRect(rrect(560+sd*76-48,yy-48,96,96,5),fill('#BF6F66')); c.drawPath(Pc(f'M {560+sd*76-30} {yy-20} l 26 14 M {560+sd*76} {yy+10} l 22 18'),stroke('#A65A52',6))
                if 0<tt<.9:
                    for sd in((-1,) if j in(2,3) else (-1,1)):
                        with at(c,560+sd*(86+260*tt),yy-260*tt+1500*tt*tt,sd*240*tt): c.drawRRect(rrect(-48,-48,96,96,6),stroke(NAVY,13)); c.drawRRect(rrect(-48,-48,96,96,6),fill('#FBD3CC'))
        if up<1:
            tw=2.2*math.sin(t*40)*math.exp(-5*(t-K.clunk)) if t>K.clunk else 0
            with at(c,120,640,tw): ol(c,rr(-86,-16,172,18,9),STEEL,7); c.save(); c.translate(12,16); c.drawPath(Pc('M -70 0 L 70 0 L 76 360 L -64 372 Z'),halftone(NAVY,.4,11,.35)); c.restore(); ol(c,Pc('M -70 -6 L 70 -6 L 74 350 C 30 362 -30 352 -68 362 Z'),WHITE,8); c.drawPath(Pc('M -69 270 L 73 260 M -69 292 L 73 282'),stroke('#2F6A97',9,cap='butt')); c.drawPath(Pc('M 20 0 C 26 120 18 240 26 346'),stroke(SHADE,9))
        # mirror
        if up<1:
            mr=rr(250,500,580,460,46); 
            if t<K.clunk+.02 or True: 
                rt=(1.6*math.sin(t*50)*math.exp(-5*(t-K.clunk)) if t>K.clunk else 0)
                with at(c,0,0,rt): c.drawPath(rr(262,520,580,460,46),halftone(NAVY,.4,11,.35)); ol(c,mr,SKYL,10); c.save(); c.clipPath(mr,True); c.drawPath(Pc('M 300 900 L 560 480 L 640 480 L 380 960 Z'),fill(WHITE,.8)); mirror_guest(c,t); c.restore()
    # basin, tap, handle
    d=1185; fit=settle(t,K.same+.42,.26,.05); 
    q1=io(ph(t,K.turn,K.turn+.62)); q2=eo(ph(t,K.over,K.over+.12),3); rot=90+90*q1+17*q2
    flow=q1*.55+q2*.8; 
    if t>K.clunk: flow=.3+.7*abs(noise(t*14,4))
    with plane(c,cam,(0,0,-20)):
        if up<1:
            with at(c,560,d,0,1.28): spout(c)
            stream(c,560-170*1.28,d-226,d+22,46*flow,t,wob=1+3*(t>K.clunk)); 
            with at(c,560,d,0,1.28): basin(c)
            with at(c,800,d-16,0,1.1): ol(c,rr(-38,-112,76,112,16),MINT,7); ol(c,rr(-13,-142,26,32,5),WHITE,6); ol(c,Pc('M -13 -142 L -46 -142 L -46 -126 L 20 -126 L 20 -156 L -13 -156 Z'),WHITE,6); c.drawRRect(rrect(-24,-78,48,44,6),fill(WHITE)); c.drawCircle(0,-56,10,fill(MINTD))
            px,py=560,d-150*1.28; ix=lerp(1000,px,fit); iy=lerp(1330,py,fit)
            # the dial: official, exact, a quarter turn
            if t>K.quarter-.1:
                R=318; o=eo(ph(t,K.quarter-.1,K.quarter+.12),3)
                rec=skia.Rect.MakeXYWH(px-R,py-R,2*R,2*R); a=skia.Path(); a.addArc(rec,270,90*o); c.drawPath(a,stroke(NAVY,34,cap='butt')); c.drawPath(a,stroke(WHITE,20,cap='butt'))
                if q1>.02: a=skia.Path(); a.addArc(rec,270,min(90,90*q1)); c.drawPath(a,stroke(ORANGE,20,cap='butt'))
                for k_ in range(0,7):
                    r=math.radians(270+15*k_*o); c.drawLine(px+math.cos(r)*(R+22),py+math.sin(r)*(R+22),px+math.cos(r)*(R+44),py+math.sin(r)*(R+44),stroke(NAVY,8))
                if q2>.3:
                    r=math.radians(180+rot); c.drawLine(px+math.cos(r)*(R-20),py+math.sin(r)*(R-20),px+math.cos(r)*(R+60),py+math.sin(r)*(R+60),stroke(RED,12))
            with at(c,ix,iy,rot,1.3,-1.3): handle(c,46*(1-fit))
            # the guest's hand keeps hold of the lever
            r=math.radians(180+rot); hx=ix+math.cos(r)*205; hy=iy+math.sin(r)*205
            TORSO[0]=None; arm(c,(1240,1640),(hx+92,hy+66),'grip',204+(rot-90)*.10,side=1,l1=520,l2=430,w=(140,128),hs=1.55,skin=SKIN2,dark=SKIN2D,flip=-1)
    with plane(c,cam,(0,0,40)):
        if t<K.up+.6:
            if t<K.said-.03: spk(c,L('المغسلة بنفس اليد',126),935,330,WD('same',[K.same,K.same+.55,K.same+.8]),t); 
            if K.quarter<t<K.said-.03: spk(c,L('ربع لفة فقط',96),935,452,WD('quarter',[K.quarter,K.quarter+.2,K.quarter+.5]),t,fn=lambda i,w:(0,0,-14*q2) if i==1 else (0,0,0))
            if t>=K.said-.03: spk(c,L('قلنا ربع.',250),935,400,WD('said',[K.said,K.said+.24]),t)
    if up>0: heater_room(c,cam,t,rum)
def mirror_guest(c,t):
    with at(c,420,850,0,1.12): torso_front(c,pen=False); head_front(c,'white',skin=SKIN2,dark=SKIN2D,turn=.45)
def heater_room(c,cam,t,rum):
    j=lambda i:noise(t*31,i)*rum
    with plane(c,cam,(0,HY,60)):
        cp=Pc(f'M 431 {1010+440} L 431 {-118-HY}'); c.drawPath(cp,stroke(NAVY,45,cap='butt')); c.drawPath(cp,stroke(STEEL,30,cap='butt'))
        c.save(); c.translate(18,24); c.drawRRect(rrect(120,700,420,640,170),halftone(NAVY,.45,12,.38)); c.restore()
        with at(c,330+9*j(1),1010+10*j(2),2.6*j(3),1.12): heater(c,needle=.35+.65*rum+.05*j(4))
        w0=[K.heater,K.heater+.5,K.heater+.72,K.heater+.98]
        q=L('صوت السخان',148); 
        spk(c,L('إذا سمعت',104),935,300,WD('heater',[K.heater,K.heater+.2,0,0])[:2],t)
        spk(c,q,935,440,WD('heater',[0,0,K.heater+.5,K.heater+.85])[2:],t,fn=lambda i,w:(8*j(20+i),9*j(30+i),2.4*j(40+i)),dfn=lambda i,k,x,y:(7*j(50+k+i*9),9*j(60+k+i*9),1))
        if t>K.natural-.02: spk(c,L('تصرّف طبيعي'.replace('ّ',''),132),935,600,WD('natural',[K.natural,K.natural+.42]),t)
    sip=io(ph(t,K.natural+.35,K.natural+.75))-io(ph(t,K.natural+1.0,K.natural+1.2))
    with plane(c,cam,(800,HY+1010,-10)):
        def pr(c):
            with at(c,-70+34*sip,250-150*sip,0,2.0): finjan(c)
        host(c,t*.5,0,0,1.10,feet=True,Lh=(-128+34*sip,262-150*sip,'grip',-8-20*sip,1),R=(156,372,'rest',85,-1),turn=-.1,prop=pr,over=(-1,))
def s7_cam(u):
    """Wide. Then the camera forgets its manners: the mother, the grandfather, and back out."""
    n=K.s8-K.burst; a,b,d=.18*n,.38*n,.76*n
    if u<a: return (540,440,1.0+.05*u)
    if u<b: q=eo(ph(u,a,a+.10),3); return (lerp(540,806,q),lerp(440,775,q),lerp(1.0,2.35,q)+.10*(u-a))
    if u<d: q=eo(ph(u,b,b+.10),3); return (lerp(800,812,q),lerp(775,1330,q),lerp(2.42,2.15,q)+.10*(u-b))
    q=eo(ph(u,d,d+.16),3); return (lerp(812,540,q),lerp(1330,1000,q),lerp(2.2,1.04,q)+.05*(u-d))
def s7(c,t):
    u=t-K.burst; k=clamp(u*3.2+.1); fl=clamp((u-.3)/1.9); x,y,z=s7_cam(u); wide=clamp(1-(z-1.1)*1.2)
    r=(2.6*noise(t*2.1,1)+1.5*noise(t*8,2))*k; cy=lerp(900,440,wide) if u<.3*(K.s8-K.burst) else 960
    c.save(); c.translate(540+(14*noise(t*11,3))*k,cy+16*noise(t*12,4)*k); c.rotate(r); c.scale(z,z); c.translate(-x,-y)
    house(c,t,k,flood=fl)
    c.save(); c.translate(0,44); cm=Cam(f=1500); pl=plane(c,cm,(0,0,128)); pl.__enter__()
    with at(c,250,1296,0,.33): torso_side(c,h=520); arm(c,(0,84),(-150,110),'grip',175,side=-1,l1=120,l2=110,skin=SKIN2,dark=SKIN2D); head_side(c)
    with at(c,170,1245-54,190+6*noise(t*20,3),.30,-.30): handle(c)
    stream(c,170-61,1182,1240,18+10*abs(noise(t*12,2)),t); pl.__exit__(); c.restore(); c.restore()
    # the sentence about the heater comes off the wall; the instruction does not move at all
    ln=L('صوت السخان',122)
    if u<.50*(K.s8-K.burst): ln.draw(c,945,232,fill(NAVY),'r',fill(ORANGE),lambda i,w:(24*noise(t*6,i+20)*k,18*noise(t*7,i+30)*k+max(0,u-.22-.1*i)**2*4200,9*noise(t*5,i+40)*k+max(0,u-.22)*50*(1 if i else -1)),lambda i,j,x,y:(30*noise(t*8,j+i*7)*k,900*max(0,u-.15-.05*j)**2,1))
    q=rrect(262,262,716,166,26); c.drawRRect(q,stroke(NAVY,16)); c.drawRRect(q,fill(WHITE)); L('تصرف طبيعي',122).draw(c,945,372,fill(NAVY),dot=fill(ORANGE))
# =============================================================== 8. DEADLOCK
def s8(c,t):
    cam=Cam(f=1500,y=960); box(c,cam,-100,1180,60,1560,340,SKY,SKYD,'#A9CFE4','#7FA9C4',SKYL)
    with plane(c,cam,(-100,60,340)):
        c.save(); c.clipRect(skia.Rect.MakeXYWH(0,560,660,960)); tiles(c,660,1520,110); c.restore(); c.drawRect(skia.Rect.MakeXYWH(654,560,12,960),fill(WHITE)); c.drawRect(skia.Rect.MakeXYWH(0,552,666,12),fill(WHITE)); c.drawRect(skia.Rect.MakeXYWH(666,1010,700,490),fill(SKYD)); c.drawRect(skia.Rect.MakeXYWH(666,1000,700,14),fill(WHITE))
        with at(c,790,600): frame(c,0,0,390,900,t=36); door_scaled(c,390/430,900/1010)
    with plane(c,cam,(225,1010,140)): spout(c); basin(c)
    f=.42+.1*noise(t*5,2)
    with plane(c,cam,(225,1010,138)): stream(c,-170,-170,20,52*f,t); basin_lip(c)
    lk=io(ph(t,K.need+.22,K.need+.72)); lk2=io(ph(t,K.need+1.12,K.need+1.42)); look=lk-lk2
    with plane(c,cam,(540,860,0)):
        feet_side(c,h=560); torso_side(c,h=580); T0=TORSO[0]
        def hh():
            with at(c,-283,4,196+3*noise(t*8,1),1.0,-1.0): handle(c)
        arm(c,(-2,88),(-118,58),'grip',188,side=1,l1=112,l2=104,hold=hh,skin=SKIN2,dark=SKIN2D)
        if .26<look<.74: head_front(c,'white',skin=SKIN2,dark=SKIN2D,turn=lerp(-1.5,1.5,(look-.26)/.48),blink=.6*math.sin(math.pi*(look-.26)/.48))
        else: c.save(); c.scale(-1 if look>.5 else 1,1); head_side(c,gaze=.4 if look>.9 else 0); c.restore()
    # standing water; the pot is now travelling
    with plane(c,cam,(0,0,-40)):
        y=1452; bx=lerp(1180,700,ph(t,K.s8,K.s9+.6))
        with at(c,bx,1330+8*math.sin(t*2.2),3*math.sin(t*1.7),.62): pot(c,level=.8,dots=8)
        p=skia.Path(); p.moveTo(-100,2100); p.lineTo(-100,y)
        for i in range(40): p.lineTo(-100+i*33,y+7*math.sin(i*.8+t*3)+5*math.sin(i*.37-t*2.1))
        p.lineTo(1250,2100); p.close(); c.drawPath(p,fill(WATER,.93)); c.drawPath(p,stroke(NAVY,8))
        for i in range(7): xx=hsh(i)*1100-30+20*math.sin(t+i); yy=1500+hsh(i+9)*330; c.drawRRect(rrect(xx,yy,90+90*hsh(i+4),10,5),fill(WATERL,.9))
    with plane(c,cam,(0,0,340)):
        spk(c,L('للرجوع للمجلس',122),985,300,WD('back',[K.back,K.back+.35]),t)
        if t>K.need: spk(c,L('تحتاج يد الباب',150),985,452,WD('need',[K.need,K.need+.32,K.need+.5]),t)
    # the arrow has read the instructions. It cannot leave either.
    u=t-K.need-.5
    if u>0: arrow(c,Pc('M 400 1000 C 470 890 640 880 735 985'),26,head=54,prog=io(ph(u,0,.38)))
    if u>.5: arrow(c,Pc('M 730 1110 C 640 1220 480 1220 392 1120'),26,head=54,prog=io(ph(u,.5,.88)))
# =============================================================== 9. THREE PHOTOS, A DOORBELL
def photo(c,n,w=760,h=760):
    c.save(); c.clipRRect(rrect(0,0,w,h,34),True)
    if n==0:
        c.drawRect(skia.Rect.MakeWH(w,h),fill(MINT)); 
        with at(c,250,-560,-1.5,1.9): door_leaf(c)
    elif n==1:
        tiles(c,w,h,120); 
        with at(c,450,640,0,1.5): spout(c); basin(c)
        with at(c,450,640-225,62,1.35): handle(c)
        stream(c,195,380,660,40,.2)
    else:
        c.drawRect(skia.Rect.MakeWH(w,h),fill(SKY)); c.drawRect(skia.Rect.MakeXYWH(0,470,w,300),fill(SKYD))
        with at(c,60,50,0,1.15): ac(c)
        with at(c,380,480,0,1.0): pot(c,dots=8,level=.8)
        drop(c,560,360,18,vy=900)
    c.restore()
def s9(c,t):
    c.clear(C(NIGHT)); ts=[K.ph1,K.ph2,K.ph3]
    if t<K.bell-.12:
        n=sum(t>=x for x in ts)
        if t<K.sent:
            k=max(0,n-1) if t>=ts[0] else 0; nxt=min(n,2) 
            # viewfinder: hard cut from subject to subject, shutter freezes it
            cur=k if (n and t-ts[n-1]<.24) else nxt
            dt=t-ts[n-1] if n else 9; hand=0 if (n and dt<.24) else 1
            with at(c,540+hand*7*noise(t*4,1),860+hand*7*noise(t*4,2),hand*.8*noise(t*3,3),1.0): c.translate(-430,-430); c.scale(860/760,860/760); photo(c,cur); c.scale(760/860,760/860); 
            for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)):
                x,y=540+sx*400,860+sy*400; c.drawPath(Pc(f'M {x-sx*90} {y} L {x} {y} L {x} {y-sy*90}'),stroke(WHITE,12))
            if dt<.10: c.drawRRect(rrect(110,430,860,860,38),fill(WHITE,.85*(1-dt/.10)))
            pr=1-.14*(dt<.09); c.drawCircle(540,1450,70,stroke(WHITE,11)); c.drawCircle(540,1450,52*pr,fill(WHITE))
            for i in range(3): c.drawCircle(480+i*60,1345,11,fill(ORANGE if i<n else '#3F6488'))
        else:
            # the message: three pictures, no words
            u=t-K.sent; y=lerp(1500,560,eo(ph(u,0,.22),4))
            with at(c,120,y): 
                ol(c,Pc('M 40 0 L 800 0 C 822 0 840 18 840 40 L 840 900 C 840 922 822 940 800 940 L 40 940 C 18 940 0 922 0 900 L 0 40 C 0 18 18 0 40 0 Z M 780 0 L 880 0 L 830 70 Z'),'#BFE8C2',0.01)
                with at(c,24,24,0,792/760,1): c.save(); c.scale(1,480/760); c.restore()
                for i,(x,yy,w,h) in enumerate(((24,24,792,470),(424,512,392,350),(24,512,382,350))):
                    c.save(); c.clipRRect(rrect(x,yy,w,h,26),True); s=w/760; c.translate(x,yy+(h-760*s)/2); c.scale(s,s); photo(c,i); c.restore()
                tk='#8AA39A' if u<.42 else '#2A93C6'
                for dx in(0,22) if u>.24 else (0,): c.drawPath(Pc(f'M {40+dx} 900 l 14 14 l 28 -32'),stroke(tk,8))
    else:
        u=t-K.bell; press=(1-ph(u,.12,.3))*ph(u,-.12,0)
        c.drawRect(skia.Rect.MakeWH(W,H),fill(MINTD)); c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),halftone(NAVY,.12,16,.3))
        with at(c,520,860): 
            c.drawRRect(rrect(-190,-270,440,640,50),halftone(NAVY,.5,12,.4)); ol(c,rr(-220,-300,440,640,50),WHITE,10)
            for i in range(6): c.drawRRect(rrect(-110,-220+i*30,220,12,6),fill(NAVY,.8))
            if u>0:
                for i in range(3):
                    v=u-.02-i*.07
                    if v>0: a=.9*(1-ph(v,.25,.5)); [c.drawArc(skia.Rect.MakeXYWH(-250-i*60-v*60,-60-i*60-v*60,500+i*120+v*120,320+i*120+v*120),st,64,False,stroke(WHITE,13,a)) for st in(148,-32)] if a>0 else None
            c.drawCircle(0,110,104,fill(NAVY)); c.drawCircle(0,110,92-6*press,fill(WATERL if u>=0 else STEEL)); c.drawCircle(0,110,58-5*press,fill(WHITE))
            TORSO[0]=None; q=lerp(60,0,ph(t,K.bell-.12,K.bell))
            arm(c,(640,1290),(60+q+14*(1-press)*(u>.1),232+q+20*(1-press)*(u>.1)),'up',-118,side=1,l1=640,l2=560,w=(168,150),hs=1.75,col='#1F4A73',sh_col='#15385A',skin=SKIN,dark=SKIND)
# =============================================================== 10. THE SAME PATH
def s10(c,t):
    op=io(ph(t,K.aopen,K.aopen+.7)); dolly=io(ph(t,K.aopen+.15,K.awater+.55)); go=io(ph(t,K.aopen+.05,K.awater))
    cam=Cam(f=1500,z=lerp(0,330,dolly),x=lerp(540,490,dolly),y=lerp(985,1000,dolly))
    tap=eo(ph(t,K.awater,K.awater+.2),2); gz=lerp(110,1130,go); gx=lerp(505,600,go)
    walk=(t-K.aopen)*1.7 if 0<go<1 else None; press=ph(t,K.aopen-.25,K.aopen)*(1-ph(t,K.aopen+.05,K.aopen+.3))
    def guest(c,cam):
        r=(-240,322) if go<.12 else None; tapr=ph(t,K.awater-.25,K.awater)
        if tapr>0: r=(lerp(-160,-262,tapr),lerp(340,112,tapr))
        guest_back(c,cam,gx,gz,walk=walk,reach=r,kind='grip',ang=8 if go<.5 else 200,s=1.0,rs=1 if tapr<=0 else -1,rl=(170,160) if tapr<=0 else (lerp(150,112,tapr),lerp(150,104,tapr)))
    inh=gz<DZ
    def txt(c): t<K.please-.02 and spk(c,L('للوصول إلى المغسلة',124),930,330,WD('reach',[K.reach,K.reach+.38,K.reach+.62]),t)
    hall_set(c,cam,t,after=True,ang=103*op,behind=None if inh else guest,inside=guest if inh else None,wall_text=txt,tap=tap,handle_on=True,hrot=38*press)
    s10_arrow(c,t); s10_host(c,t)
def s10_arrow(c,t):
    """The instruction arrow reports for duty, finds nothing to instruct, and leaves."""
    a=K.aopen+.62; e=K.please-.36; u=t-a
    if u<0 or t>e+.4: return
    i=eo(ph(u,0,.3),4); q=io(ph(u,.48,.72)); q2=io(ph(u,.98,1.22)); o=ei(ph(t,e-.32,e+.2),2)
    x=lerp(1240,640,i)-60*q+190*q2+700*o; y=456-6*math.sin(u*3); r=lerp(180,118,q)+lerp(0,-118,q2)*1.0+ (0 if o==0 else 0)
    with at(c,x,y,r): arrow(c,Pc('M -95 0 L 95 0'),34,head=72)
def s10_host(c,t):
    """The host has a finger up, a chest full of air, and nothing left to say."""
    e=eo(ph(t,K.s10,K.s10+.3),3); inh=io(ph(t,K.inhale,K.inhale+.55)); ex=io(ph(t,K.please-.42,K.please-.02)); pl=settle(t,K.please-.06,.36,.05)
    m=inh*(1-ex)*.8; up=1-ex
    wx=lerp(-214 if pl<=0 else -190,-292,pl); wy=lerp(lerp(120,16,inh),250,ex) if pl<=0 else lerp(300,190,pl); an=lerp(lerp(-120,-92,inh),110,ex) if pl<=0 else lerp(110,172,pl)
    look=io(ph(t,K.awater+.35,K.awater+.6))-io(ph(t,K.awater+1.0,K.awater+1.2)); bl=max(math.sin(math.pi*ph(t,K.please-.62,K.please-.40)),math.sin(math.pi*ph(t,K.awater+.72,K.awater+.84)))
    if up<.4 and pl<=0: wx,wy=lerp(-222,-162,ex),lerp(20,366,ex)
    host(c,t,925,985,1.10,Lh=(wx,wy,'up' if ex<.55 else ('flat' if pl>.2 else 'rest'),an,-1 if ex<.88 and pl<=0 else 1),R=(156,372,'rest',85,-1),turn=-.12-.62*look,mouth=m,breath=1.6*inh*(1-ex),face=dict(gaze=-.95*look,blink=bl,brow=.9*inh*(1-ex)-.2*look,lid=.34-.20*inh*(1-ex)))
    if t>K.please-.02: spk(c,L('تفضل',236),905,352,[K.please],t)
SC=[('s1',0,'s2',s1),('s2','s2','s3',s2),('s3','s3','s4',s3),('s4','s4','s5',s4),('s5','s5','s7',s5),('s7','s7','s8',s7),('s8','s8','s9',s8),('s9','s9','s10',s9),('s10','s10','s11',s10)]
