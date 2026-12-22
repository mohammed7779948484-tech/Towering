"""Cast and props. Faceless, calm, heavy; every figure is drawn from the same few shapes and one line weight."""
from kit import *
LW=7
def outlined(c,p,col,lw=LW,ink=NAVY):
    c.drawPath(p,stroke(ink,lw*2)); c.drawPath(p,fill(col) if isinstance(col,str) else col)
# ---- the handle: the only orange object in the house ----
def handle(c,spindle=0,lw=LW,ink=NAVY,flip=1):
    """Front view, pivot at (0,0), lever pointing to -x."""
    if spindle>0:
        c.save(); c.rotate(-58); q=skia.Path(); q.addRect(skia.Rect.MakeXYWH(18,-11,spindle,22)); outlined(c,q,'#C9D3DC',lw,ink)
        c.drawRect(skia.Rect.MakeXYWH(18,1,spindle,10),fill('#8FA0B0')); c.restore()
    lev=Pc('M 8 -19 C -20 -23 -50 -20 -88 -17 L -160 -17 C -186 -17 -196 -2 -190 18 C -186 30 -170 30 -166 18 L -164 17 L -80 17 C -48 20 -20 23 8 19 Z')
    ros=skia.Path(); ros.addCircle(0,0,37)
    c.drawPath(ros,stroke(ink,lw*2)); outlined(c,lev,ORANGE,lw,ink); c.drawPath(ros,fill(ORANGE))
    c.save(); c.clipPath(lev,True); c.drawPath(Pc('M 8 6 L -90 5 L -170 5 L -200 20 L -200 40 L 8 40 Z'),fill(ODARK)); c.restore()
    c.drawPath(Pc('M -150 -8 L -70 -9'),stroke('#F7B79F',6))
    c.drawCircle(0,0,37,stroke(ODARK,6)); c.drawCircle(0,0,15,fill('#F07C4F')); c.drawCircle(0,0,15,stroke(ODARK,4)); c.drawLine(-7,-7,7,7,stroke(ODARK,5))
# ---- hands: wrist at origin, fingers toward +x ----
def hand(c,kind,skin=SKIN,dark=SKIND,lw=LW):
    if kind=='grip':
        p=Pc('M -14 -30 L 22 -36 C 52 -40 66 -30 66 -8 L 66 14 C 66 34 52 40 28 38 L -14 32 Z'); outlined(c,p,skin,lw)
        for y in(-14,2,18): c.drawPath(Pc(f'M 38 {y} L 63 {y-1}'),stroke(dark,4))
        t=Pc('M 0 -30 C 10 -52 40 -50 46 -34 C 48 -22 34 -18 22 -20 Z'); c.drawPath(t,stroke(NAVY,lw*2)); c.drawPath(t,fill(skin)); c.drawPath(Pc('M -14 -26 L 10 -28 L 24 -20 L 10 -10 Z'),fill(skin))
    elif kind=='point':
        p=Pc('M -14 -28 L 24 -32 L 104 -30 C 118 -29 118 -10 104 -9 L 62 -7 L 100 -5 C 112 -3 112 14 98 14 L 58 14 C 60 32 46 38 28 36 L -14 30 Z'); outlined(c,p,skin,lw)
        c.drawPath(Pc('M 40 -8 L 92 -8'),stroke(dark,4)); c.drawPath(Pc('M 30 14 L 56 14'),stroke(dark,4))
        t=Pc('M 0 26 C 6 44 34 46 44 30 L 30 16 L 6 18 Z'); outlined(c,t,skin,lw*.6)
    elif kind=='flat':
        p=Pc('M -14 -26 L 30 -30 L 96 -26 C 112 -24 112 -6 100 -4 L 104 0 C 112 6 106 18 94 18 L 34 30 L -14 28 Z'); outlined(c,p,skin,lw)
        t=Pc('M 2 -26 C 14 -50 44 -58 52 -46 C 58 -36 40 -28 30 -22 Z'); outlined(c,t,skin,lw); c.drawPath(Pc('M -4 -24 L 28 -28 L 30 -14 L 0 -12 Z'),fill(skin))
        for a,b in(((44,-12),(94,-14)),((44,4),(96,4))): c.drawLine(*a,*b,stroke(dark,4))
    elif kind=='up':   # index finger raised, the other three folded under the thumb
        f=Pc('M 40 -36 L 132 -33 C 148 -32 148 -9 132 -8 L 40 -6 Z'); outlined(c,f,skin,lw)
        p=Pc('M -14 -30 L 30 -37 C 48 -38 56 -30 58 -18 C 72 -16 74 2 64 6 C 74 10 73 26 62 28 C 66 40 52 46 40 42 L -14 34 Z'); outlined(c,p,skin,lw); c.drawPath(Pc('M 30 -31 L 70 -29 L 70 -12 L 30 -12 Z'),fill(skin))
        for y in(-10,6,26): c.drawPath(Pc(f'M 40 {y} L 62 {y-1}'),stroke(dark,4))
        c.drawPath(Pc('M 126 -27 L 134 -26'),stroke('#E3B79B',7))
        t=Pc('M 0 34 C 2 14 18 2 40 0 C 56 0 58 18 44 22 C 34 24 26 30 22 42 Z'); outlined(c,t,skin,lw*.7)
def ik(a,b,l1,l2,side):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=min(max(math.hypot(dx,dy),1),l1+l2-1); ang=math.atan2(dy,dx)
    k=clamp((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1); t=ang+side*math.acos(k); return (a[0]+l1*math.cos(t),a[1]+l1*math.sin(t))
TORSO=[None]
def _outline(path,w,cap=skia.Paint.kButt_Cap):
    q=skia.Paint(Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=cap,StrokeJoin=skia.Paint.kRound_Join); d=skia.Path(); q.getFillPath(path,d); return skia.Simplify(d) or d
def sleeve(c,sh,el,wr,w1=96,w2=88,col=WHITE,sh_col=SHADE,lw=LW,cuff=True):
    """A sleeve is one heavy brush stroke with a soft elbow, seamless where it joins the thobe."""
    m=skia.Path(); m.moveTo(*sh); k=.62
    a=(lerp(sh[0],el[0],k),lerp(sh[1],el[1],k)); b=(lerp(wr[0],el[0],k),lerp(wr[1],el[1],k)); m.lineTo(*a); m.quadTo(*el,*b); m.lineTo(*wr)
    q=_outline(m,w2); ball=skia.Path(); ball.addCircle(sh[0],sh[1],w1/2); q=skia.Op(q,ball,skia.PathOp.kUnion_PathOp) or q
    c.drawPath(q,stroke(NAVY,lw*2)); c.drawPath(q,fill(col))
    if TORSO[0] is not None:
        c.save(); c.clipPath(TORSO[0],True); c.drawCircle(sh[0],sh[1],w1/2+lw+2,fill(col)); c.restore()
    c.save(); c.clipPath(q,True)
    an=math.atan2(wr[1]-el[1],wr[0]-el[0]); u=(math.cos(an),math.sin(an)); nx=(-u[1],u[0]); sg=1 if nx[1]>0 else -1
    lo=skia.Path(); lo.moveTo(*a); lo.quadTo(*el,*b); lo.lineTo(*wr); c.save(); c.translate(nx[0]*sg*w2*.42,nx[1]*sg*w2*.42+4); c.drawPath(lo,stroke(sh_col,w2*.42,cap='round')); c.restore()
    if cuff: c.drawLine(wr[0]-u[0]*20+nx[0]*w2,wr[1]-u[1]*20+nx[1]*w2,wr[0]-u[0]*20-nx[0]*w2,wr[1]-u[1]*20-nx[1]*w2,stroke(NAVY,4,.55))
    c.restore()
def arm(c,sh,wr,kind,ang,side=1,l1=170,l2=160,flip=1,skin=SKIN,dark=SKIND,col=WHITE,hold=None,w=(96,88),hs=1.0,front=False):
    el=ik(sh,wr,l1,l2,side)
    def h():
        with at(c,wr[0],wr[1],ang,hs,hs*flip): hand(c,kind,skin,dark)
    if hold and not front: hold()
    h(); sleeve(c,sh,el,wr,w[0],w[1],col)
    if hold and front: hold()
_pat={}
def check(red=RED,ground=WHITE,sc=1.0):
    """Shemagh weave, drawn as an actual hooked lattice."""
    k=(red,ground,sc)
    if k not in _pat:
        n=4; s=skia.Surface(26*n,26*n); c=s.getCanvas(); c.scale(n,n); c.clear(C(ground)); p=fill(red)
        for ox,oy in((0,0),(13,13)):
            for dx in(0,26,-26):
                for dy in(0,26,-26):
                    c.save(); c.translate(ox+dx,oy+dy); c.drawRect(skia.Rect.MakeXYWH(-5,-5,10,10),p); c.drawRect(skia.Rect.MakeXYWH(5,-2,8,2.6),p); c.drawRect(skia.Rect.MakeXYWH(-2,5,2.6,8),p); c.restore()
        m=skia.Matrix(); m.setScale(sc/n,sc/n); m.postRotate(38); q=skia.Paint(AntiAlias=True); q.setShader(s.makeImageSnapshot().makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),m)); _pat[k]=q
    return _pat[k]
def head_front(c,cloth='red',beard=True,skin=SKIN,dark=SKIND,turn=0.0,sway=0.0,lw=LW,mouth=0.0,bcol=INKB):
    """Neck base at origin. turn in -1..1 slides the face inside the shemagh."""
    cl=check() if cloth=='red' else fill(WHITE); shc='#8E1F2C' if cloth=='red' else '#9DB2C6'
    s=sway
    back=Pc(f'M -104 -150 C -120 -60 -150 0 -168 60 L 168 60 C 150 0 120 -60 104 -150 Z'); outlined(c,back,'#7E1D29' if cloth=='red' else '#B9C9D8',lw)
    neck=Pc('M -46 -40 L 46 -40 L 52 34 L -52 34 Z'); c.drawPath(neck,fill(dark))
    t=turn*20
    f=Pc(f'M {-80+t} -196 C {-86+t} -120 {-82+t} -62 {-54+t} -22 C {-30+t} 8 {30+t} 8 {54+t} -22 C {82+t} -62 {86+t} -120 {80+t} -196 Z'); outlined(c,f,skin,lw)
    c.save(); c.clipPath(f,True)
    c.drawRect(skia.Rect.MakeXYWH(-100+t,-230,210,62),fill(dark))                       # shade under the cloth
    c.drawPath(Pc(f'M {34+t} -240 L 110 -240 L 110 20 L {20+t} 20 C {60+t} -60 {54+t} -120 {34+t} -240 Z'),fill(dark,.55))
    if beard:
        c.drawPath(Pc(f'M {-92+t} -118 C {-70+t} -96 {-62+t} -78 {-40+t*1.3} -76 C {-24+t*1.4} -90 {24+t*1.4} -90 {40+t*1.3} -76 C {62+t} -78 {70+t} -96 {92+t} -118 L {92+t} 30 L {-92+t} 30 Z M {-24+t*1.4} -58 C {-10+t*1.4} -50 {10+t*1.4} -50 {24+t*1.4} -58 C {12+t*1.4} -66 {-12+t*1.4} -66 {-24+t*1.4} -58 Z'),_eo(bcol))
    if mouth>0: c.drawPath(Pc(f'M {-20+t*1.4} {-58} C {-10+t*1.4} {-50+mouth*22} {10+t*1.4} {-50+mouth*22} {20+t*1.4} -58 C {10+t*1.4} -64 {-10+t*1.4} -64 {-20+t*1.4} -58 Z'),fill('#5A1E1C'))
    c.drawPath(Pc(f'M {-10+t*1.9} -150 L {-16+t*2.2} -98 C {-8+t*2.2} -90 {10+t*2} -90 {15+t*2} -98'),stroke(dark,6))
    c.restore()
    # cloth: crown and two falls
    crown=Pc(f'M -108 -108 C -118 -200 -84 -274 0 -276 C 84 -274 118 -200 108 -108 C 104 -140 98 -166 84 -186 C 60 -206 26 -212 4 -200 C -26 -212 -60 -206 -84 -186 C -98 -166 -104 -140 -108 -108 Z')
    fl=Pc(f'M -108 -190 C -92 -196 -82 -190 -80 -176 C -78 -120 -84 -70 -76 -20 C -70 30 {-66+s} 90 {-60+s} 168 C {-90+s} 196 {-128+s} 206 {-152+s} 196 C {-176+s*.6} 130 -178 60 -150 0 C -124 -50 -116 -120 -108 -190 Z')
    fr=Pc(f'M 108 -190 C 92 -196 82 -190 80 -176 C 78 -120 86 -74 80 -30 C 74 -2 40 20 -20 34 C -70 46 -120 40 -160 22 C -150 66 -110 92 -40 92 C 60 92 140 70 166 24 C 150 -30 122 -100 108 -190 Z')
    allc=skia.Op(skia.Op(fl,crown,skia.PathOp.kUnion_PathOp),fr,skia.PathOp.kUnion_PathOp)
    c.drawPath(allc,stroke(NAVY,lw*2)); c.drawPath(allc,cl)
    c.save(); c.clipPath(allc,True); c.drawPath(fr,stroke(NAVY,lw)); c.drawPath(skia.Op(fr,crown,skia.PathOp.kUnion_PathOp),cl); c.restore()
    c.save(); c.clipPath(fl,True); c.drawPath(Pc(f'M -118 -170 C -112 -80 -138 10 {-134+s} 230'),stroke(shc,16,.34)); c.drawPath(Pc(f'M -90 -150 C -90 -40 {-96+s} 60 {-84+s} 220'),stroke(shc,9,.34)); c.restore()
    c.save(); c.clipPath(fr,True); c.drawPath(Pc('M 104 -150 C 116 -60 110 0 40 40 C -20 66 -90 66 -170 50'),stroke(shc,17,.34)); c.drawPath(Pc('M 128 -50 C 132 10 90 60 0 78'),stroke(shc,9,.34)); c.restore()
    c.save(); c.clipPath(crown,True); c.drawPath(Pc('M 4 -206 C 2 -226 2 -240 0 -262'),stroke(shc,10,.4)); c.drawPath(Pc('M 60 -270 C 112 -230 116 -170 112 -100'),stroke(shc,34,.24)); c.restore()
    for y,w in((-226,17),(-246,15)):
        a=Pc(f'M -99 {y+18} C -60 {y-10} 60 {y-10} 99 {y+18}'); c.drawPath(a,stroke(NAVY,w+6)); c.drawPath(a,stroke('#0B1622',w)); c.drawPath(Pc(f'M -62 {y} C -30 {y-8} 0 {y-9} 20 {y-8}'),stroke('#46617A',3))
def _eo(col):
    p=fill(col); return p
def torso_front(c,h=760,w=1.0,breath=0.0,pen=True,lw=LW):
    """Thobe. Neck base at origin. breath 0..1 lifts chest and shoulders."""
    b=breath*9; x=150*w+breath*6; hem=196*w
    p=Pc(f'M -56 {-6-b} C -110 {4-b} {-x} {18-b} {-x-16} {80-b} C {-x-10} 260 {-hem+12} 480 {-hem} {h} L {hem} {h} C {hem-12} 480 {x+10} 260 {x+16} {80-b} C {x} {18-b} 110 {4-b} 56 {-6-b} Z')
    TORSO[0]=p; outlined(c,p,WHITE,lw); c.save(); c.clipPath(p,True)
    c.drawPath(Pc(f'M {x-34} 60 C {x-44} 280 {hem-86} 520 {hem-70} {h+10} L {hem+40} {h+10} L {x+60} 40 Z'),fill(SHADE))
    c.drawPath(Pc(f'M {-hem+66} {h} C {-hem+74} {h-180} {-hem+96} {h-300} {-hem+90} {h-420}'),stroke(SHADE,9)); c.drawPath(Pc(f'M 34 {h} C 40 {h-160} 56 {h-240} 52 {h-330}'),stroke(SHADE,9))
    c.drawPath(Pc(f'M -22 20 L -22 300 L 22 300 L 22 20'),stroke(NAVY,4,.55))
    for y in(70,140,210): c.drawCircle(0,y,6.5,fill(NAVY))
    c.drawPath(Pc('M 58 128 L 124 128 L 124 200 L 91 214 L 58 200 Z'),stroke(NAVY,4,.55))
    if pen: c.drawPath(Pc('M 76 108 L 76 150'),stroke('#2B5D87',11)); c.drawLine(76,104,76,112,stroke(NAVY,11))
    c.restore()
    col=Pc(f'M -56 {-26-b} C -30 {-6-b} 30 {-6-b} 56 {-26-b} L 60 {8-b} C 30 {28-b} -30 {28-b} -60 {8-b} Z'); outlined(c,col,WHITE,lw); c.drawCircle(0,4-b,5.5,fill(NAVY))
# ---- profile figure (walks to the left when flip=1) ----
def head_side(c,cloth='white',skin=SKIN2,dark=SKIN2D,beard=True,tilt=0,lw=LW):
    c.save(); c.rotate(tilt)
    cl=check() if cloth=='red' else fill(WHITE); shc='#8E1F2C' if cloth=='red' else '#8EA6BC'
    c.drawPath(Pc('M -30 -50 L 44 -50 L 56 36 L -36 30 Z'),fill(dark))
    f=Pc('M -66 -196 C -78 -160 -78 -148 -80 -138 L -100 -104 C -102 -96 -96 -92 -84 -92 L -84 -76 C -92 -72 -90 -64 -84 -60 L -82 -30 C -78 -4 -40 0 0 -8 L 60 -40 L 70 -200 Z'); outlined(c,f,skin,lw)
    c.save(); c.clipPath(f,True); c.drawRect(skia.Rect.MakeXYWH(-120,-230,220,56),fill(dark))
    if beard: c.drawPath(Pc('M -100 -84 L -66 -88 C -52 -70 -40 -84 -22 -104 L 30 -130 L 60 20 L -100 20 Z'),fill(INKB)); c.drawPath(Pc('M -92 -68 L -70 -68'),stroke(skin,6))
    c.restore()
    p=Pc('M -72 -190 C -70 -252 -20 -280 34 -270 C 96 -256 122 -190 112 -120 C 106 -70 126 -10 150 60 C 168 120 160 170 138 190 C 90 200 30 180 -10 120 C -20 80 -16 30 -18 -20 C -16 -80 -30 -140 -48 -186 C -56 -196 -66 -196 -72 -190 Z'); c.drawPath(p,stroke(NAVY,lw*2)); c.drawPath(p,cl)
    c.save(); c.clipPath(p,True); c.drawPath(Pc('M 20 -180 C 30 -80 20 20 66 180'),stroke(shc,16,.32)); c.drawPath(Pc('M 70 -220 C 96 -90 80 40 120 190'),stroke(shc,20,.32)); c.restore()
    for y,w in((-224,17),(-243,15)):
        a=Pc(f'M -72 {y+14} C -30 {y-6} 60 {y-2} 114 {y+34}'); c.drawPath(a,stroke(NAVY,w+6)); c.drawPath(a,stroke('#0B1622',w))
    c.restore()
def torso_side(c,h=760,lw=LW,lean=0,step=0.0):
    k=step*30
    p=Pc(f'M -44 -8 C -84 10 -112 70 -114 150 C -118 260 {-120-k} 500 {-132-k} {h} L {134+k} {h} C {120+k} 480 122 260 112 110 C 108 40 80 0 44 -8 Z'); TORSO[0]=p; outlined(c,p,WHITE,lw)
    c.save(); c.clipPath(p,True); c.drawPath(Pc(f'M 60 0 C 60 260 40 520 {52+k} {h+4} L 200 {h+4} L 200 0 Z'),fill(SHADE)); c.drawPath(Pc(f'M {-40-k*.5} {h} C -34 {h-160} -20 {h-260} -30 {h-360}'),stroke(SHADE,9)); c.restore()
    col=Pc('M -46 -28 C -20 -10 20 -10 46 -28 L 50 6 C 20 22 -26 22 -52 6 Z'); outlined(c,col,WHITE,lw)
def feet_side(c,h=760,phase=0.0,amp=1.0):
    for s,off in((1,0),(-1,.5)):
        a=(phase+off)*2*math.pi; x=-20+math.cos(a)*62*amp; y=h+34-max(0,math.sin(a))*26*amp
        q=Pc('M -58 14 C -60 -14 -20 -22 16 -20 L 30 -40 L 58 -40 L 58 14 Z'); c.save(); c.translate(x,y); outlined(c,q,SKIN2D if s==1 else SKIN2,LW); c.drawPath(Pc('M -64 16 L 62 16'),stroke('#5B3A2A',12)); c.drawPath(Pc('M -26 -18 L -10 12'),stroke('#5B3A2A',12)); c.restore()
# ---- back view (the guest walking away from us) ----
def head_back(c,cloth='white',tilt=0,lw=LW):
    c.save(); c.rotate(tilt); cl=check() if cloth=='red' else fill(WHITE); sh='#8E1F2C' if cloth=='red' else '#9DB4C8'
    p=Pc('M -106 -130 C -114 -220 -80 -276 0 -278 C 80 -276 114 -220 106 -130 C 112 -60 140 0 160 70 C 172 130 150 190 110 214 C 60 236 -60 236 -110 214 C -150 190 -172 130 -160 70 C -140 0 -112 -60 -106 -130 Z')
    c.drawPath(p,stroke(NAVY,lw*2)); c.drawPath(p,cl); c.save(); c.clipPath(p,True)
    for d in('M -70 -190 C -80 -60 -110 60 -100 240','M -20 -200 C -20 -60 -40 80 -30 240','M 40 -200 C 50 -40 40 100 60 240','M 96 -180 C 100 -40 130 60 134 220'): c.drawPath(Pc(d),stroke(sh,15,.36))
    c.restore()
    for y,w in((-206,17),(-226,15)):
        a=Pc(f'M -105 {y-10} C -60 {y+16} 60 {y+16} 105 {y-10}'); c.drawPath(a,stroke(NAVY,w+6)); c.drawPath(a,stroke('#0B1622',w))
    c.drawPath(Pc('M -8 -214 C -10 -120 -12 -60 -6 30 M 10 -214 C 12 -120 14 -60 12 24'),stroke('#0B1622',6)); 
    for x in(-6,12): c.drawCircle(x,32,8,fill('#0B1622'))
    c.restore()
def torso_back(c,h=760,lw=LW,sway=0):
    p=Pc(f'M -56 -10 C -110 0 -150 14 -166 78 C -160 260 {-184+sway} 480 {-190+sway} {h} L {190+sway} {h} C {184+sway} 480 160 260 166 78 C 150 14 110 0 56 -10 Z'); TORSO[0]=p; outlined(c,p,WHITE,lw)
    c.save(); c.clipPath(p,True); c.drawPath(Pc(f'M 110 60 C 104 280 {100+sway} 520 {120+sway} {h+10} L 240 {h+10} L 230 40 Z'),fill(SHADE)); c.drawPath(Pc(f'M {-60+sway} {h} C {-60+sway} {h-200} -40 {h-300} -50 {h-430}'),stroke(SHADE,9)); c.drawPath(Pc(f'M {30+sway} {h} C {40+sway} {h-160} 46 {h-220} 40 {h-300}'),stroke(SHADE,9)); c.restore()
def feet_front(c,h=760,phase=None):
    for s in(-1,1):
        up=0 if phase is None else max(0,math.sin((phase+(s>0)*.5)*2*math.pi))*22
        c.save(); c.translate(s*70,h+22-up); q=Pc('M -44 16 C -48 -20 44 -20 40 16 Z'); outlined(c,q,SKIN,LW); c.drawPath(Pc('M -48 18 L 44 18'),stroke('#5B3A2A',12)); c.drawPath(Pc('M -36 -2 L 32 -2'),stroke('#5B3A2A',12)); c.restore()
# ---- the family (small, seated or busy; none of them ever reacts) ----
def finjan(c,s=1.0,steam=0):
    c.save(); c.scale(s,s); p=Pc('M -20 -16 L 20 -16 C 20 6 12 20 8 22 L -8 22 C -12 20 -20 6 -20 -16 Z'); outlined(c,p,WHITE,5); c.drawPath(Pc('M -17 -4 L 17 -4'),stroke(MINTD,6)); c.drawOval(skia.Rect.MakeXYWH(-16,-20,32,9),fill('#8A5A2B')); c.restore()
def grandpa(c,cup=(0,0),nod=0):
    """Seated on the floor, one knee up, cup level no matter what."""
    TORSO[0]=None
    q=Pc('M -120 0 C -150 -40 -110 -90 -60 -100 L 70 -100 C 150 -100 180 -40 170 0 Z'); outlined(c,q,WHITE,LW); c.drawPath(Pc('M 40 -4 C 30 -50 60 -80 90 -84'),stroke(SHADE,9))
    p=Pc('M -44 -300 C -92 -280 -108 -220 -106 -80 L 100 -80 C 104 -220 90 -280 44 -300 Z'); TORSO[0]=p; outlined(c,p,WHITE,LW)
    c.drawPath(Pc('M 0 -290 L 0 -160'),stroke(NAVY,4,.5))
    with at(c,0,-292,nod,.82): head_front(c,'red',skin='#A86E4B',dark='#8A5638',bcol='#DCE4EA')
    x,y=-40+cup[0],-150+cup[1]
    TORSO[0]=p; arm(c,(-78,-232),(x,y),'grip',-12,side=1,l1=100,l2=86,w=(64,58),hs=.66,skin='#A86E4B',dark='#8A5638')
    with at(c,x+38,y-30): finjan(c,1.15)
def woman(c,cloth='#6B2D5C',lean=0,ladle=0.0,arms=True):
    """At the stove; headscarf, apron. Neck base at origin, stands ~430 tall."""
    c.save(); c.rotate(lean)
    p=Pc('M -40 -8 C -90 4 -112 60 -112 140 L -132 430 L 132 430 L 112 140 C 112 60 90 4 40 -8 Z'); TORSO[0]=p; outlined(c,p,cloth,LW); c.save(); c.clipPath(p,True); c.drawPath(Pc('M 60 0 L 60 440 L 200 440 L 200 0 Z'),fill('#532047')); c.drawPath(Pc('M -70 110 L 70 110 L 88 400 L -88 400 Z'),fill('#F3D7E2')); c.restore()
    h=Pc('M 0 -196 C 74 -196 96 -140 88 -84 C 84 -30 108 14 74 40 C 30 62 -30 62 -74 40 C -108 14 -84 -30 -88 -84 C -96 -140 -74 -196 0 -196 Z'); outlined(c,h,'#F3D7E2',LW)
    f=Pc('M 0 -160 C 44 -160 56 -124 54 -92 C 50 -44 26 -26 0 -26 C -26 -26 -50 -44 -54 -92 C -56 -124 -44 -160 0 -160 Z'); c.drawPath(f,fill(SKIN2)); c.save(); c.clipPath(f,True); c.drawRect(skia.Rect.MakeXYWH(-70,-170,140,34),fill(SKIN2D)); c.drawPath(Pc('M 22 -170 L 80 -170 L 80 0 L 18 0 C 40 -60 36 -120 22 -170 Z'),fill(SKIN2D,.5)); c.drawPath(Pc('M -4 -112 L -8 -84 C -2 -79 6 -79 9 -84'),stroke(SKIN2D,5)); c.restore()
    c.restore()
def kid(c,phase=None,lean=0,h=300):
    """Small thobe, no shemagh."""
    c.save(); c.rotate(lean)
    p=Pc(f'M -30 -4 C -66 4 -78 40 -78 90 L -96 {h} L 96 {h} L 78 90 C 78 40 66 4 30 -4 Z'); TORSO[0]=p; outlined(c,p,WHITE,LW); c.save(); c.clipPath(p,True); c.drawPath(Pc(f'M 40 0 L 40 {h+10} L 140 {h+10} L 140 0 Z'),fill(SHADE)); c.drawPath(Pc('M 0 10 L 0 110'),stroke(NAVY,4,.5)); c.restore()
    f=Pc('M 0 -150 C 60 -150 76 -108 72 -70 C 68 -22 34 0 0 0 C -34 0 -68 -22 -72 -70 C -76 -108 -60 -150 0 -150 Z'); outlined(c,f,SKIN2,LW)
    c.save(); c.clipPath(f,True); c.drawPath(Pc('M -90 -160 L 90 -160 L 90 -92 C 60 -112 20 -98 -8 -112 C -40 -100 -60 -108 -90 -88 Z'),fill(INKB)); c.drawPath(Pc('M -2 -66 L -6 -44 C 0 -39 6 -39 9 -43'),stroke(SKIN2D,5)); c.restore(); c.restore()
