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
# ---- hands: wrist at origin, fingers toward +x. Built from finger bones, not blobs ----
def _cap(x0,y0,x1,y1,w):
    m=skia.Path(); m.moveTo(x0,y0); m.lineTo(x1,y1+.01); return _outline(m,w,skia.Paint.kRound_Cap)
def _uni(ps):
    q=ps[0]
    for p in ps[1:]: q=skia.Op(q,p,skia.PathOp.kUnion_PathOp) or q
    return q
@functools.lru_cache(16)
def _hand(kind):
    palm=Pc('M -16 -20 C 0 -25 18 -29 34 -28 C 44 -27 47 -18 47 -6 L 46 14 C 45 26 38 30 28 29 C 12 28 0 23 -16 20 Z')
    if kind=='grip':  F=[(30,-19,54,-20,17),(31,-4,58,-4,17),(31,11,56,11,16.5),(29,24,50,25,14.5)]; T=[(4,-18,26,-26,17),(26,-26,45,-15,16)]
    elif kind=='up':  F=[(34,-19,102,-23,17),(32,-3,54,-3,17),(32,12,52,12,16.5),(29,24,46,24,14.5)]; T=[(4,18,24,10,17),(24,10,46,0,15.5)]
    elif kind=='point': F=[(34,-19,98,-23,17),(34,-4,102,-6,17),(32,12,52,12,16.5),(29,24,46,24,14.5)]; T=[(4,18,24,14,17),(24,14,44,10,15.5)]
    elif kind=='rest': F=[(32,-17,68,-15,16.5),(34,-4,75,-1,16.5),(34,9,71,12,16),(30,20,58,23,14)]; T=[(6,-14,28,-24,16),(28,-24,48,-20,14.5)]
    else: F=[(34,-19,88,-23,16.5),(34,-5,97,-6,16.5),(34,9,92,11,16),(30,22,76,27,14)]; T=[(6,-16,28,-38,17),(28,-38,48,-50,15)]
    f=[_cap(*a) for a in F]; t=_uni([_cap(*a) for a in T]); return _uni([palm]+f),f,t,F
def hand(c,kind,skin=SKIN,dark=SKIND,lw=LW):
    full,f,t,F=_hand(kind); front=kind not in('flat','rest')
    if not front: full=_uni([full,t])
    c.drawPath(full,stroke(NAVY,lw*2)); c.drawPath(full,fill(skin))
    c.save(); c.clipPath(full,True); c.drawPath(Pc('M -20 14 C 10 22 40 26 110 20 L 110 60 L -20 60 Z'),fill(dark,.45)); c.restore()
    for a,b in zip(F,F[1:]):
        y0=(a[1]+b[1])/2; x1=min(a[2],b[2])+4; y1=(a[3]+b[3])/2; c.drawLine(38,y0,x1,y1,stroke(dark,3.6))
    for a in F[:3]: c.drawPath(Pc(f'M {a[2]-1} {a[3]-4.5} q 5.5 0 6 3.4'),stroke('#EBC3A0',3.4,.75))          # nails catch the light
    if front: c.drawPath(t,stroke(NAVY,lw*1.1)); c.drawPath(t,fill(skin)); x,y=T_tip(kind); c.drawPath(Pc(f'M {x-3} {y-3.5} q 5 .4 6 3.6'),stroke('#EBC3A0',3.4,.75))
def T_tip(kind): return {'grip':(45,-15),'up':(46,0),'point':(44,10)}[kind]
def ik(a,b,l1,l2,side):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=min(max(math.hypot(dx,dy),1),l1+l2-1); ang=math.atan2(dy,dx)
    k=clamp((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1); t=ang+side*math.acos(k); return (a[0]+l1*math.cos(t),a[1]+l1*math.sin(t))
TORSO=[None]
def _outline(path,w,cap=skia.Paint.kButt_Cap):
    q=skia.Paint(Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=cap,StrokeJoin=skia.Paint.kRound_Join); d=skia.Path(); q.getFillPath(path,d); return skia.Simplify(d) or d
def limb(sh,el,wr,w0,w1,w2,k=.80):
    a=(lerp(sh[0],el[0],k),lerp(sh[1],el[1],k)); b=(lerp(wr[0],el[0],k),lerp(wr[1],el[1],k)); pts=[]
    for i in range(6): pts.append((lerp(sh[0],a[0],i/6),lerp(sh[1],a[1],i/6)))
    for i in range(9): u=i/8; pts.append(((1-u)**2*a[0]+2*u*(1-u)*el[0]+u*u*b[0],(1-u)**2*a[1]+2*u*(1-u)*el[1]+u*u*b[1]))
    for i in range(1,7): pts.append((lerp(b[0],wr[0],i/6),lerp(b[1],wr[1],i/6)))
    n=len(pts); L_=[];R_=[]; q=skia.Path(); 
    for i,(x,y) in enumerate(pts):
        p0=pts[max(0,i-1)]; p1=pts[min(n-1,i+1)]; d=math.hypot(p1[0]-p0[0],p1[1]-p0[1]) or 1; nx,ny=-(p1[1]-p0[1])/d,(p1[0]-p0[0])/d; u=i/(n-1); w=(lerp(w0,w1,u*2) if u<.5 else lerp(w1,w2,u*2-1))/2; L_.append((x+nx*w,y+ny*w)); R_.append((x-nx*w,y-ny*w))
    q.moveTo(*L_[0]); [q.lineTo(*p) for p in L_[1:]]; [q.lineTo(*p) for p in reversed(R_)]; q.close(); q.setFillType(skia.PathFillType.kWinding); q=skia.Simplify(q) or q
    for (x,y),w in((sh,w0),(((a[0]+b[0])/4+el[0]/2,(a[1]+b[1])/4+el[1]/2),w1)): e=skia.Path(); e.addCircle(x,y,w/2); q=skia.Op(q,e,skia.PathOp.kUnion_PathOp) or q
    return q,pts,L_,R_
def sleeve(c,sh,el,wr,w1=96,w2=88,col=WHITE,sh_col=SHADE,lw=LW,cuff=True,fore=False):
    """Sleeve tapers to a cuff and joins the thobe without a seam."""
    q,pts,L_,R_=limb(sh,el,wr,w1*.96,w1*.84,w2*.76)
    if fore:      # only the forearm, in front of whatever the arm crosses; it melts into the elbow behind it
        n=len(pts); i0=14; f=skia.Path(); f.moveTo(*L_[i0]); [f.lineTo(*p) for p in L_[i0+1:]]; [f.lineTo(*p) for p in reversed(R_[i0:])]; f.close(); f=skia.Simplify(f) or f
        cut=skia.Path(); cut.moveTo(*L_[i0]); cut.lineTo(*R_[i0]); cut=_outline(cut,lw*2+3,skia.Paint.kSquare_Cap); c.save(); c.clipPath(cut,skia.ClipOp.kDifference,True); c.drawPath(f,stroke(NAVY,lw*2)); c.restore(); q=f
        c.drawPath(q,fill(col))
    else: c.drawPath(q,stroke(NAVY,lw*2)); c.drawPath(q,fill(col))
    if TORSO[0] is not None and not fore:
        c.save(); c.clipPath(TORSO[0],True); c.drawCircle(sh[0],sh[1],w1*.48+lw+2,fill(col)); c.restore()
    c.save(); c.clipPath(q,True)
    m=skia.Path(q); mt=skia.Matrix(); mt.setTranslate(-w2*.13,-w2*.27); m.transform(mt); d_=skia.Op(q,m,skia.PathOp.kDifference_PathOp)
    if d_: c.drawPath(d_,fill(sh_col))                                  # one light, upper left
    ex,ey=pts[len(pts)//2]; dx,dy=(sh[0]+wr[0])/2-ex,(sh[1]+wr[1])/2-ey; d=math.hypot(dx,dy) or 1
    if d>26: c.drawPath(Pc(f'M {ex+dx/d*w1*.40} {ey+dy/d*w1*.40} L {ex+dx/d*w1*.06-dy/d*12} {ey+dy/d*w1*.06+dx/d*12}'),stroke(mix(sh_col,NAVY,.22),4))
    if cuff:
        i=-4; c.drawLine(*L_[i],*R_[i],stroke(NAVY,3.6,.6)); mx,my=lerp(L_[-3][0],R_[-3][0],.3),lerp(L_[-3][1],R_[-3][1],.3); c.drawCircle(mx,my,4,fill(NAVY,.7))
    c.restore()
def arm(c,sh,wr,kind,ang,side=1,l1=170,l2=160,flip=1,skin=SKIN,dark=SKIND,col=WHITE,hold=None,w=(96,88),hs=1.0,front=False,sh_col=SHADE,fore=False):
    el=ik(sh,wr,l1,l2,side); fa=math.degrees(math.atan2(wr[1]-el[1],wr[0]-el[0])); dv=(ang-fa+180)%360-180; ang=fa+clamp(dv,-34,34)
    r_=math.radians(fa); wr=(wr[0]-math.cos(r_)*2,wr[1]-math.sin(r_)*2)
    def h():
        with at(c,wr[0],wr[1],ang,hs,hs*flip): hand(c,kind,skin,dark)
    if hold and not front: hold()
    h(); sleeve(c,sh,el,wr,w[0],w[1],col,sh_col,fore=fore)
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
NOW=[0.0]
def _blink(seed):
    u=(NOW[0]+hsh(seed)*3.1)%3.4; return math.sin(math.pi*clamp(u/.16)) if u<.16 else 0.
def eyes(c,gaze=0.,blink=0.,lid=.34,brow=0.,dx=27,y=-126,s=1.,skin=SKIN,dark=SKIND,browc=INKB,bw=9,bags=True):
    """Half-lidded: he has explained this many times."""
    for k in(-1,1):
        x=k*dx; c.save(); c.translate(x,y); c.scale(s,s); e=Pc('M -17 1 C -10 -11 9 -12 17 0 C 9 9 -9 10 -17 1 Z'); c.drawPath(e,fill('#FDFBF7')); c.save(); c.clipPath(e,True); c.drawCircle(gaze*7,-.5,8,fill('#3B2417')); c.drawCircle(gaze*7,-.5,4,fill('#120B08')); c.drawCircle(gaze*7+2.6,-3.4,2,fill(WHITE)); h=-11+22*max(lid,blink); c.drawRect(skia.Rect.MakeLTRB(-20,-14,20,h),fill(dark)); c.restore()
        ly=-11+22*max(lid,blink); w=17 if ly<5 else 15; c.drawPath(Pc(f'M {-w} {min(ly+5,3)} C -9 {ly-1} 9 {ly-1.5} {w} {min(ly+4,2)}'),stroke(INKB,4.6)); bags and c.drawPath(Pc('M -11 12 C -4 15 5 15 11 12'),stroke(dark,3)); c.restore()
        c.drawPath(Pc(f'M {x-k*13*s} {y-(21+brow*8)*s} C {x+k*2*s} {y-(28+brow*9)*s} {x+k*14*s} {y-(27+brow*8)*s} {x+k*22*s} {y-(19+brow*6)*s}'),stroke(browc,bw*s))
def head_front(c,cloth='red',beard=True,skin=SKIN,dark=SKIND,turn=0.0,sway=0.0,lw=LW,mouth=0.0,bcol=INKB,gaze=None,blink=None,brow=0.,lid=.34):
    """Neck base at origin. turn -1..1 slides the features round the head; the cloth follows a little."""
    c.save(); c.scale(.94,.94)
    red=cloth=='red'; cl=check(sc=.66) if red else fill(WHITE); shc='#7E1D29' if red else '#8FA9C0'; t=turn*13; s=sway
    back=Pc('M -84 -170 C -96 -80 -108 -10 -128 40 L 128 40 C 108 -10 96 -80 84 -170 Z'); outlined(c,back,'#8A2A36' if red else '#C4D2DF',lw)
    neck=Pc('M -36 -50 L 36 -50 L 42 22 L -42 22 Z'); c.drawPath(neck,fill(dark))
    f=Pc(f'M {-66+t*.4} -196 C {-72+t*.4} -140 {-70+t*.5} -96 {-58+t*.6} -64 C {-48+t*.7} -36 {-24+t*.8} -12 {t*.8} -12 C {24+t*.8} -12 {48+t*.7} -36 {58+t*.6} -64 C {70+t*.5} -96 {72+t*.4} -140 {66+t*.4} -196 Z'); outlined(c,f,skin,lw)
    c.save(); c.clipPath(f,True)
    c.drawPath(Pc(f'M {30+t} -210 L 90 -210 L 90 0 L {8+t} 0 C {46+t} -40 {46+t} -120 {30+t} -210 Z'),fill(dark,.38)); c.drawRect(skia.Rect.MakeXYWH(-100,-210,200,48),fill(dark,.75))
    if beard:
        b=Pc(f'M {-80+t*.5} -120 C {-60+t*.5} -112 {-58+t*.6} -88 {-42+t} -78 C {-32+t} -74 {-28+t} -84 {-16+t} -86 C {-8+t} -87 {-4+t} -83 {t} -83 C {4+t} -83 {8+t} -87 {16+t} -86 C {28+t} -84 {32+t} -74 {42+t} -78 C {58+t*.6} -88 {60+t*.5} -112 {80+t*.5} -120 L 90 10 L -90 10 Z'); c.drawPath(b,fill(bcol)); c.drawPath(Pc(f'M {-30+t} -30 C {-14+t} -20 {14+t} -20 {30+t} -30'),stroke(WHITE,4,.10))
    m=mouth; lip='#B06A58' if bcol==INKB else '#A8604E'
    if m>.03: c.drawPath(Pc(f'M {-17+t} -62 C {-8+t} {-68} {8+t} {-68} {17+t} -62 C {10+t} {-54+m*17} {-10+t} {-54+m*17} {-17+t} -62 Z'),fill('#4A1514')); c.drawPath(Pc(f'M {-17+t} -62 C {-10+t} {-54+m*17} {10+t} {-54+m*17} {17+t} -62'),stroke(lip,5))
    else: c.drawPath(Pc(f'M {-17+t} -61 C {-6+t} -59 {6+t} -59 {17+t} -61'),stroke(lip,7)); c.drawPath(Pc(f'M {-17+t} -63.5 C {-6+t} -61.5 {6+t} -61.5 {17+t} -63.5'),stroke('#5A2A22',2.6))
    c.save(); c.translate(t*1.15,0); eyes(c,turn*.9 if gaze is None else gaze,_blink(1 if red else 2) if blink is None else blink,lid,brow,skin=skin,dark=dark,browc=bcol if bcol!=INKB else INKB); c.restore()
    n=t*1.5; c.drawPath(Pc(f'M {6+n} -126 C {10+n} -112 {16+n} -104 {16+n} -98 C {15+n} -92 {6+n} -90 {-1+n} -91'),stroke(dark,5)); c.drawPath(Pc(f'M {-10+n} -97 C {-13+n} -93 {-9+n} -90 {-5+n} -91'),stroke(dark,4))
    c.restore()
    # cloth: a low crown, one side resting on the chest, the other thrown back over the shoulder
    crown=Pc('M -72 -118 C -90 -128 -98 -160 -94 -196 C -90 -240 -50 -264 0 -264 C 50 -264 90 -240 94 -196 C 98 -160 90 -128 72 -118 C 70 -146 68 -162 58 -172 C 40 -184 16 -186 3 -177 C -12 -186 -40 -184 -58 -172 C -68 -162 -70 -146 -72 -118 Z')
    fl=Pc(f'M -95 -190 C -100 -140 -102 -90 -116 -44 C -124 -18 -146 6 -152 40 C -156 90 {-142+s} 150 {-128+s} 196 C {-112+s} 204 {-92+s} 196 {-78+s} 182 C {-66+s*.8} 130 -54 70 -52 18 C -52 -20 -66 -52 -70 -92 C -72 -130 -72 -150 -66 -172 Z')
    fr=Pc('M 95 -190 C 100 -140 102 -90 118 -46 C 128 -20 150 4 158 34 C 162 54 150 62 132 58 C 96 48 64 26 50 6 C 58 -24 68 -56 70 -92 C 72 -130 72 -150 66 -172 Z')
    allc=skia.Op(skia.Op(fl,crown,skia.PathOp.kUnion_PathOp),fr,skia.PathOp.kUnion_PathOp); c.drawPath(allc,stroke(NAVY,lw*2)); c.drawPath(allc,cl)
    c.save(); c.clipPath(allc,True)
    for d,w,a in((f'M -96 -150 C -98 -60 -128 0 -128 60 C -128 120 {-118+s} 170 {-112+s} 220',11,.30),(f'M -80 -110 C -82 -50 -92 10 -88 80 C -86 130 {-90+s} 170 {-94+s} 210',7,.30),('M 98 -150 C 98 -70 116 -10 150 50',12,.30),('M 80 -120 C 84 -60 92 -10 118 50',7,.30),('M 3 -178 C 2 -196 1 -206 0 -214',6,.35),('M 62 -256 C 92 -230 96 -180 92 -120',26,.18)): c.drawPath(Pc(d),stroke(shc,w,a))
    c.restore()
    for y,w in((-203,12),(-219,11)):
        a=Pc(f'M -89 {y+14} C -62 {y-5} -28 {y-11} 0 {y-11} C 28 {y-11} 62 {y-5} 89 {y+14}'); c.drawPath(a,stroke(NAVY,w+5)); c.drawPath(a,stroke('#0B1622',w)); c.drawPath(Pc(f'M -56 {y-5} C -34 {y-11} -12 {y-13} 8 {y-13}'),stroke('#4A657E',2.6))
    c.restore()
def _eo(col):
    p=fill(col); return p
def torso_front(c,h=760,w=1.0,breath=0.0,pen=True,lw=LW):
    """Thobe. Neck base at origin. breath lifts chest and shoulders."""
    b=breath*8; x=132*w+breath*5; hem=176*w
    p=Pc(f'M -40 {-8-b} C -72 {4-b} {-x+18} {12-b} {-x} {40-b} C {-x-16} {70-b} {-x-10} 150 {-x-8} 230 C {-x-10} 420 {-hem+4} 600 {-hem} {h} C -60 {h+8} 60 {h+8} {hem} {h} C {hem-4} 600 {x+10} 420 {x+8} 230 C {x+10} 150 {x+16} {70-b} {x} {40-b} C {x-18} {12-b} 72 {4-b} 40 {-8-b} Z')
    TORSO[0]=p; outlined(c,p,WHITE,lw); c.save(); c.clipPath(p,True)
    c.drawPath(Pc(f'M {x-26} 50 C {x-40} 260 {hem-70} 520 {hem-58} {h+20} L {hem+50} {h+20} L {x+60} 30 Z'),fill(SHADE))
    for d in(f'M {-hem+52} {h+4} C {-hem+58} {h-190} {-hem+72} {h-320} {-hem+70} {h-440}',f'M 26 {h+6} C 30 {h-170} 44 {h-250} 42 {h-350}',f'M {-x+20} 150 C {-x+34} 210 {-x+30} 260 {-x+44} 300'): c.drawPath(Pc(d),stroke(SHADE,8))
    c.drawPath(Pc('M -17 16 L -17 262 L 17 262 L 17 16'),stroke(NAVY,3.4,.45))
    for y in(62,122,182,238): c.drawCircle(0,y,5,fill(NAVY,.85))
    c.drawPath(Pc('M 48 118 L 104 118 L 104 176 C 104 186 60 186 48 176 Z'),stroke(NAVY,3.4,.45))
    if pen: c.drawPath(Pc('M 66 100 L 66 138'),stroke('#2B5D87',8)); c.drawLine(66,97,66,104,stroke(NAVY,8))
    c.restore()
    col=Pc(f'M -40 {-26-b} C -22 {-10-b} 22 {-10-b} 40 {-26-b} L 45 {6-b} C 22 {22-b} -22 {22-b} -45 {6-b} Z'); outlined(c,col,WHITE,lw); c.drawCircle(0,2-b,4.5,fill(NAVY))
# ---- profile figure (walks to the left when flip=1) ----
def head_side(c,cloth='white',skin=SKIN2,dark=SKIN2D,beard=True,tilt=0,lw=LW,gaze=0.,lid=.34,blink=None):
    c.save(); c.rotate(tilt); c.scale(.94,.94)
    red=cloth=='red'; cl=check(sc=.66) if red else fill(WHITE); shc='#7E1D29' if red else '#8EA6BC'
    c.drawPath(Pc('M -26 -56 L 40 -56 L 50 30 L -34 26 Z'),fill(dark))
    f=Pc('M -58 -194 C -66 -170 -68 -156 -66 -144 C -68 -136 -78 -122 -84 -110 C -86 -102 -80 -98 -72 -98 C -72 -92 -76 -88 -76 -83 C -76 -78 -70 -77 -71 -72 C -74 -62 -76 -50 -70 -36 C -60 -16 -34 -12 -10 -20 C 20 -30 44 -50 58 -76 L 64 -196 Z'); outlined(c,f,skin,lw)
    c.save(); c.clipPath(f,True); c.drawRect(skia.Rect.MakeXYWH(-120,-210,220,46),fill(dark,.7))
    if beard: c.drawPath(Pc('M -80 -94 C -66 -98 -56 -92 -48 -82 C -34 -80 -22 -92 -12 -112 L 6 -140 L 60 -140 L 60 20 L -100 20 L -90 -70 Z'),fill(INKB)); c.drawPath(Pc('M -82 -80 L -62 -80'),stroke('#B06A58',6)); c.drawPath(Pc('M -82 -82 L -60 -82'),stroke('#5A2A22',2.4))
    bl=_blink(2) if blink is None else blink; e=Pc('M -62 -128 C -56 -138 -42 -138 -34 -128 C -42 -121 -54 -120 -62 -128 Z'); c.drawPath(e,fill('#FDFBF7')); c.save(); c.clipPath(e,True); c.drawCircle(-54+gaze*5,-129,7,fill('#2A1810')); hh=-138+17*max(lid,bl); c.drawRect(skia.Rect.MakeLTRB(-70,-142,-28,hh),fill(dark)); c.restore(); c.drawPath(Pc(f'M -62 {min(hh+4,-126)} C -54 {hh-1} -42 {hh-1} -34 {min(hh+3,-127)}'),stroke(INKB,4.4))
    c.drawPath(Pc('M -64 -149 C -56 -156 -42 -157 -32 -149'),stroke(INKB,8.4)); c.drawPath(Pc('M -72 -101 C -66 -103 -64 -108 -66 -112'),stroke(dark,4)); c.restore()
    p=Pc('M -62 -178 C -66 -232 -20 -266 32 -262 C 88 -256 112 -200 106 -134 C 104 -80 120 -20 140 40 C 156 92 150 140 126 160 C 84 172 34 156 2 108 C -8 70 -4 30 -2 -14 C 0 -70 -10 -120 -34 -166 C -42 -178 -54 -182 -62 -178 Z'); c.drawPath(p,stroke(NAVY,lw*2)); c.drawPath(p,cl)
    c.save(); c.clipPath(p,True)
    for d,w in(('M 6 -170 C 26 -80 14 20 52 160',11),('M 48 -210 C 74 -90 58 30 96 170',13),('M 88 -200 C 98 -90 104 0 132 90',9)): c.drawPath(Pc(d),stroke(shc,w,.28))
    c.restore()
    for y,w in((-203,12),(-219,11)):
        a=Pc(f'M -59 {y+11} C -30 {y-6} 50 {y-6} 101 {y+24}'); c.drawPath(a,stroke(NAVY,w+5)); c.drawPath(a,stroke('#0B1622',w)); c.drawPath(Pc(f'M -34 {y-2} C -10 {y-8} 14 {y-8} 34 {y-5}'),stroke('#4A657E',2.6))
    c.restore()
def torso_side(c,h=760,lw=LW,lean=0,step=0.0):
    k=step*30
    p=Pc(f'M -34 -8 C -66 10 -92 62 -96 140 C -102 260 {-108-k} 500 {-120-k} {h} C -40 {h+6} 40 {h+6} {122+k} {h} C {110+k} 500 108 260 100 130 C 96 60 74 6 36 -8 Z'); TORSO[0]=p; outlined(c,p,WHITE,lw)
    c.save(); c.clipPath(p,True); c.drawPath(Pc(f'M 56 0 C 58 260 40 520 {50+k} {h+14} L 200 {h+14} L 200 0 Z'),fill(SHADE)); c.drawPath(Pc(f'M {-40-k*.5} {h+4} C -34 {h-160} -20 {h-260} -30 {h-360}'),stroke(SHADE,8)); c.restore()
    col=Pc('M -36 -26 C -16 -12 16 -12 38 -26 L 42 4 C 16 18 -20 18 -40 4 Z'); outlined(c,col,WHITE,lw)
def feet_side(c,h=760,phase=0.0,amp=1.0):
    for s,off in((1,0),(-1,.5)):
        a=(phase+off)*2*math.pi; x=-20+math.cos(a)*62*amp; y=h+34-max(0,math.sin(a))*26*amp
        q=Pc('M -58 14 C -60 -14 -20 -22 16 -20 L 30 -40 L 58 -40 L 58 14 Z'); c.save(); c.translate(x,y); outlined(c,q,SKIN2D if s==1 else SKIN2,LW); c.drawPath(Pc('M -64 16 L 62 16'),stroke('#5B3A2A',12)); c.drawPath(Pc('M -26 -18 L -10 12'),stroke('#5B3A2A',12)); c.restore()
# ---- back view (the guest walking away from us) ----
def head_back(c,cloth='white',tilt=0,lw=LW):
    c.save(); c.rotate(tilt); c.scale(.94,.94); red=cloth=='red'; cl=check(sc=.66) if red else fill(WHITE); sh='#7E1D29' if red else '#9DB4C8'
    p=Pc('M -93 -180 C -92 -236 -50 -264 0 -264 C 50 -264 92 -236 93 -180 C 96 -110 112 -60 138 -8 C 158 30 160 70 140 108 C 108 150 54 188 0 214 C -54 188 -108 150 -140 108 C -160 70 -158 30 -138 -8 C -112 -60 -96 -110 -93 -180 Z')
    c.drawPath(p,stroke(NAVY,lw*2)); c.drawPath(p,cl); c.save(); c.clipPath(p,True)
    for d,w in(('M -66 -188 C -74 -80 -108 20 -96 150',10),('M -26 -190 C -26 -70 -52 60 -40 190',12),('M 22 -190 C 26 -60 30 80 16 200',12),('M 62 -186 C 72 -70 96 40 74 170',11),('M 88 -160 C 98 -60 134 10 128 110',10)): c.drawPath(Pc(d),stroke(sh,w,.32))
    c.restore()
    for y,w in((-203,12),(-219,11)):
        a=Pc(f'M -90 {y-4} C -60 {y+13} 60 {y+13} 90 {y-4}'); c.drawPath(a,stroke(NAVY,w+5)); c.drawPath(a,stroke('#0B1622',w))
    c.restore()
def torso_back(c,h=760,lw=LW,sway=0):
    p=Pc(f'M -40 -8 C -72 4 -114 12 -132 40 C -150 72 -142 150 -140 230 C -142 420 {-172+sway} 600 {-176+sway} {h} C -60 {h+8} 60 {h+8} {176+sway} {h} C {172+sway} 600 142 420 140 230 C 142 150 150 72 132 40 C 114 12 72 4 40 -8 Z'); TORSO[0]=p; outlined(c,p,WHITE,lw)
    c.save(); c.clipPath(p,True); c.drawPath(Pc(f'M 100 50 C 94 280 {96+sway} 520 {112+sway} {h+20} L 240 {h+20} L 230 30 Z'),fill(SHADE)); c.drawPath(Pc(f'M {-60+sway} {h+4} C {-60+sway} {h-200} -40 {h-300} -50 {h-430}'),stroke(SHADE,8)); c.drawPath(Pc(f'M {30+sway} {h+4} C {40+sway} {h-160} 46 {h-220} 40 {h-300}'),stroke(SHADE,8)); c.restore()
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
    x,y=-34+cup[0],-146+cup[1]; o=skia.Path(p)
    arm(c,(-80,-236),(x,y),'grip',-6,side=1,l1=98,l2=88,w=(66,60),hs=.72,skin='#A86E4B',dark='#8A5638')
    with at(c,0,-292,nod,.82): head_front(c,'red',skin='#B87C55',dark='#8F5C3C',bcol='#DCE4EA',lid=.46,gaze=0)
    with at(c,x+42,y-30): finjan(c,1.15)
def woman(c,cloth='#6B2D5C',lean=0,ladle=0.0,arms=True):
    """At the stove; headscarf, apron. Neck base at origin, stands ~430 tall."""
    c.save(); c.rotate(lean)
    p=Pc('M -40 -8 C -90 4 -112 60 -112 140 L -132 430 L 132 430 L 112 140 C 112 60 90 4 40 -8 Z'); TORSO[0]=p; outlined(c,p,cloth,LW); c.save(); c.clipPath(p,True); c.drawPath(Pc('M 60 0 L 60 440 L 200 440 L 200 0 Z'),fill('#532047')); c.drawPath(Pc('M -70 110 L 70 110 L 88 400 L -88 400 Z'),fill('#F3D7E2')); c.restore()
    h=Pc('M 0 -196 C 74 -196 96 -140 88 -84 C 84 -30 108 14 74 40 C 30 62 -30 62 -74 40 C -108 14 -84 -30 -88 -84 C -96 -140 -74 -196 0 -196 Z'); outlined(c,h,'#F3D7E2',LW)
    f=Pc('M 0 -160 C 44 -160 56 -124 54 -92 C 50 -44 26 -26 0 -26 C -26 -26 -50 -44 -54 -92 C -56 -124 -44 -160 0 -160 Z'); c.drawPath(f,fill(SKIN2)); c.save(); c.clipPath(f,True); c.drawRect(skia.Rect.MakeXYWH(-70,-170,140,34),fill(SKIN2D)); c.drawPath(Pc('M 22 -170 L 80 -170 L 80 0 L 18 0 C 40 -60 36 -120 22 -170 Z'),fill(SKIN2D,.5)); eyes(c,0,_blink(5),.4,0,20,-104,.8,SKIN2,SKIN2D,bw=6,bags=False); c.drawPath(Pc('M 4 -98 C 8 -86 8 -80 -2 -79'),stroke(SKIN2D,4.4)); c.drawPath(Pc('M -12 -58 C -4 -55 4 -55 12 -58'),stroke('#A8574E',6)); c.restore()
    c.restore()
def kid(c,phase=None,lean=0,h=300):
    """Small thobe, no shemagh."""
    c.save(); c.rotate(lean)
    p=Pc(f'M -30 -4 C -66 4 -78 40 -78 90 L -96 {h} L 96 {h} L 78 90 C 78 40 66 4 30 -4 Z'); TORSO[0]=p; outlined(c,p,WHITE,LW); c.save(); c.clipPath(p,True); c.drawPath(Pc(f'M 40 0 L 40 {h+10} L 140 {h+10} L 140 0 Z'),fill(SHADE)); c.drawPath(Pc('M 0 10 L 0 110'),stroke(NAVY,4,.5)); c.restore()
    f=Pc('M 0 -150 C 60 -150 76 -108 72 -70 C 68 -22 34 0 0 0 C -34 0 -68 -22 -72 -70 C -76 -108 -60 -150 0 -150 Z'); outlined(c,f,SKIN2,LW)
    c.save(); c.clipPath(f,True); c.drawPath(Pc('M -90 -160 L 90 -160 L 90 -92 C 60 -112 20 -98 -8 -112 C -40 -100 -60 -108 -90 -88 Z'),fill(INKB)); eyes(c,0,_blink(7),.18,0,28,-64,1.0,SKIN2,SKIN2D,bw=7,bags=False); c.drawPath(Pc('M 3 -52 C 7 -42 6 -38 -3 -38'),stroke(SKIN2D,4.4)); c.drawPath(Pc('M -11 -20 C -4 -18 4 -18 11 -20'),stroke('#A8574E',6)); c.restore(); c.restore()
