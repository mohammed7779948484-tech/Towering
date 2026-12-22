from sets import *
STEEL='#C9D3DC'; STEELD='#8FA0B0'
def ol(c,p,col,lw=7): outlined(c,p,col,lw)
def rr(x,y,w,h,r): p=skia.Path(); p.addRRect(rrect(x,y,w,h,r)); return p
def circ(x,y,r): p=skia.Path(); p.addCircle(x,y,r); return p
def ac(c,w=560,clean=False,flap=0.0,lw=7):
    """Split unit, origin top-left."""
    ol(c,rr(0,0,w,176,30),WHITE,lw); c.save(); c.clipRRect(rrect(0,0,w,176,30),True)
    c.drawRect(skia.Rect.MakeXYWH(0,120,w,60),fill(SHADE)); 
    for i in range(3): c.drawRect(skia.Rect.MakeXYWH(30,16+i*14,w-60,6),fill('#E4ECF3' if clean else '#A9B9C8'))
    if not clean:
        for i in range(26): c.drawCircle(30+hsh(i)*(w-60),12+hsh(i+40)*44,3+4*hsh(i+9),fill('#7F92A5',.55))
    c.restore(); c.drawLine(0,96,w,96,stroke(NAVY,4,.35))
    v=Pc(f'M 40 132 L {w-40} 132 L {w-60} {158+flap*16} L 60 {158+flap*16} Z'); c.drawPath(v,fill('#7C90A4')); c.drawPath(v,stroke(NAVY,4)); 
    for i in range(1,8): c.drawLine(60+i*(w-120)/8,136,60+i*(w-120)/8,154,stroke(NAVY,3,.4))
    c.drawCircle(w-46,110,6,fill(MINTD))
def pot(c,level=0.35,sticker=True,lw=7,dots=0):
    """The aluminium pot. Origin centre of the rim, ~380 wide."""
    ol(c,Pc('M -236 70 C -262 66 -262 24 -236 22 L -180 22 L -180 70 Z'),STEELD,lw); ol(c,Pc('M 236 70 C 262 66 262 24 236 22 L 180 22 L 180 70 Z'),STEELD,lw)
    ol(c,Pc('M -190 0 L -178 214 C -176 236 -160 244 -140 244 L 140 244 C 160 244 176 236 178 214 L 190 0 Z'),STEEL,lw)
    c.save(); c.clipPath(Pc('M -190 0 L -178 214 C -176 236 -160 244 -140 244 L 140 244 C 160 244 176 236 178 214 L 190 0 Z'),True); c.drawRect(skia.Rect.MakeXYWH(90,0,120,260),fill(STEELD)); c.drawRect(skia.Rect.MakeXYWH(-150,0,22,260),fill(WHITE,.8)); c.restore()
    e=skia.Path(); e.addOval(skia.Rect.MakeXYWH(-196,-40,392,80)); ol(c,e,'#6F8294',lw)
    c.save(); c.clipPath(e,True); y=22-level*44; c.drawOval(skia.Rect.MakeXYWH(-186,y-34,372,72),fill(WATER)); c.drawOval(skia.Rect.MakeXYWH(-120,y-16,150,22),fill(WATERL,.7))
    for i in range(dots): a=hsh(i+3)*6.28; r=.75*math.sqrt(hsh(i+21)); c.drawOval(skia.Rect.MakeXYWH(math.cos(a)*r*170-13,y+math.sin(a)*r*28-7,26,14),fill(ORANGE))
    c.restore()
    if sticker:
        c.drawCircle(-14,134,72,fill(WHITE)); c.drawCircle(-14,134,72,stroke(NAVY,6)); 
        c.save(); c.translate(-14,134); c.rotate(38); c.drawOval(skia.Rect.MakeXYWH(-17,-50,34,44),fill(NAVY)); c.drawLine(0,-10,0,48,stroke(NAVY,11)); c.restore(); c.drawCircle(-14,134,60,stroke(ORANGE,12)); c.drawLine(-56,92,28,176,stroke(ORANGE,12,cap='butt'))
def tiles(c,w,h,s=110,base=PINK,line=PINKL,alt=None,seed=0):
    c.drawRect(skia.Rect.MakeWH(w,h),fill(line))
    for j in range(int(h/s)+1):
        for i in range(int(w/s)+1):
            k=hsh(i*7.3+j*13.1+seed); col=mix(base,line,.0+.28*k); c.drawRRect(rrect(i*s+3,j*s+3,s-6,s-6,5),fill(col))
            if k>.8: c.drawPath(Pc(f'M {i*s+14} {j*s+26} L {i*s+26} {j*s+14}'),stroke(WHITE,5,.55))
def basin(c,lw=7,col='#FBD3CC',colsh=PINKD):
    """Pedestal washbasin. Origin = centre of the back edge at the deck."""
    ol(c,Pc('M -80 150 L -62 640 L 62 640 L 80 150 Z'),col,lw); c.drawPath(Pc('M 20 160 L 24 636 L 60 636 L 76 160 Z'),fill(colsh))
    ol(c,Pc('M -290 0 C -300 0 -304 14 -300 30 C -280 150 -170 206 0 206 C 170 206 280 150 300 30 C 304 14 300 0 290 0 Z'),col,lw)
    c.save(); c.clipPath(Pc('M -290 0 C -300 0 -304 14 -300 30 C -280 150 -170 206 0 206 C 170 206 280 150 300 30 C 304 14 300 0 290 0 Z'),True); c.drawPath(Pc('M 120 0 C 150 90 100 170 20 220 L 330 220 L 330 0 Z'),fill(colsh)); c.restore()
    ol(c,rr(-306,-14,612,44,20),WHITE,lw); c.drawRRect(rrect(-290,12,580,14,7),fill(colsh,.6))
def spout(c,lw=7,own=False,on=0.0):
    """Swan-neck tap, origin at the deck. Valve stem at (0,-150)."""
    p=Pc('M 0 -10 L 0 -210 C 0 -330 -170 -330 -170 -214 L -170 -176'); c.drawPath(p,stroke(NAVY,66,cap='butt')); c.drawPath(p,stroke(STEEL,52,cap='butt')); c.drawPath(Pc('M 14 -10 L 14 -206 C 14 -346 -186 -346 -186 -214'),stroke(STEELD,12,cap='butt'))
    ol(c,rr(-206,-196,72,30,8),STEEL,lw); ol(c,rr(-52,-34,104,34,10),STEEL,lw)
    if own: 
        ol(c,circ(0,-150,34),STEEL,lw)
        with at(c,0,-150,on): ol(c,rr(-14,-124,28,120,14),WHITE,lw); c.drawCircle(0,0,16,fill(STEELD))
    else: ol(c,circ(0,-150,40),STEELD,lw); c.drawRect(skia.Rect.MakeXYWH(-13,-163,26,26),fill(INKB))
def stream(c,x,y0,y1,w,t,lw=0,col=WATER,wob=1.0):
    """Falling water with body: navy edge, light core, travelling facets."""
    if w<=0 or y1<=y0: return
    n=14; L_=[];R_=[]
    for i in range(n+1):
        k=i/n; y=lerp(y0,y1,k); a=w*(1-.22*k)+wob*w*.10*noise(k*5-t*9,3); o=wob*w*.05*noise(k*3-t*7,8); L_.append((x+o-a/2,y)); R_.append((x+o+a/2,y))
    p=skia.Path(); p.moveTo(*L_[0]); [p.lineTo(*q) for q in L_[1:]]; [p.lineTo(*q) for q in reversed(R_)]; p.close()
    c.drawPath(p,stroke(NAVY,(lw or min(12,w*.3)))); c.drawPath(p,fill(col)); c.save(); c.clipPath(p,True)
    c.drawRect(skia.Rect.MakeXYWH(x-w*.28,y0,w*.2,y1-y0),fill(WATERL))
    for i in range(5):
        y=y0+((i/5+t*1.7)%1)*(y1-y0); c.drawRRect(rrect(x+w*.08,y,w*.16,46,w*.08),fill(WHITE,.7))
    c.restore()
def drop(c,x,y,r=16,vy=0.0,col=WATER,ink=True):
    s=1+min(vy/2600,.9); p=Pc('M 0 -2.0 C .35 -1.1 1 -.55 1 .1 C 1 .7 .55 1 0 1 C -.55 1 -1 .7 -1 .1 C -1 -.55 -.35 -1.1 0 -2.0 Z') if vy>150 else circ(0,0,1)
    c.save(); c.translate(x,y); c.scale(r/s**.4,r*(s if vy>150 else 1)); q=skia.Path(p); 
    if ink: c.drawPath(q,skia.Paint(AntiAlias=True,Color=C(NAVY),Style=skia.Paint.kStroke_Style,StrokeWidth=.5,StrokeJoin=skia.Paint.kRound_Join))
    c.drawPath(q,fill(col)); c.restore(); c.drawCircle(x-r*.3,y-r*.1,r*.2,fill(WHITE,.8))
def splash(c,x,y,t,s=1.0,n=7,col=WATER,seed=0):
    if t<0 or t>.5: return
    for i in range(n):
        a=-math.pi*(.12+.76*(i+.5)/n)+.2*(hsh(i+seed)-.5); v=(360+260*hsh(i*3+seed))*s; px=x+math.cos(a)*v*t; py=y+math.sin(a)*v*t+1500*s*t*t
        if py<y+20: drop(c,px,py,(9+7*hsh(i+5+seed))*s*(1-t*1.4) if t<.65 else 0,col=col)
def heater(c,shake=0.0,t=0,needle=0.3,lw=7):
    """Wall heater: origin centre. ~360x560."""
    for x in(-90,90): 
        c.drawPath(Pc(f'M {x} 250 L {x} 420'),stroke(NAVY,40,cap='butt')); c.drawPath(Pc(f'M {x} 250 L {x} 420'),stroke('#C98A5A' if x<0 else STEEL,27,cap='butt'))
    ol(c,rr(-190,-290,380,580,150),WHITE,lw); c.save(); c.clipRRect(rrect(-190,-290,380,580,150),True); c.drawRect(skia.Rect.MakeXYWH(80,-300,140,600),fill(SHADE)); c.drawRect(skia.Rect.MakeXYWH(-150,-230,24,400),fill('#EDF3F8')); c.restore()
    for y in(-170,190): c.drawLine(-190,y,190,y,stroke(NAVY,5,.35))
    ol(c,circ(0,30,84),WHITE,lw*.8)
    for i in range(9): a=math.radians(150+i*30); c.drawLine(math.cos(a)*58,30+math.sin(a)*58,math.cos(a)*70,30+math.sin(a)*70,stroke(NAVY if i<6 else RED,7))
    a=math.radians(150+240*clamp(needle,0,1.08)); c.drawLine(0,30,math.cos(a)*56,30+math.sin(a)*56,stroke(NAVY,10)); c.drawCircle(0,30,13,fill(NAVY))
    ol(c,rr(-26,-330,52,44,10),STEEL,lw)
def toilet(c,lid=0.0,lw=7,col='#FBD3CC',sh=PINKD):
    """Side-on, origin at the floor centre. ~300 tall with cistern."""
    ol(c,rr(60,-300,96,170,16),col,lw); c.save(); c.translate(108,-300-lid*70); c.rotate(-lid*9); ol(c,rr(-58,-24,116,28,8),WHITE,lw); c.restore(); c.drawRect(skia.Rect.MakeXYWH(116,-280,36,146),fill(sh))
    ol(c,Pc('M -130 -150 C -130 -60 -60 -50 -50 0 L 90 0 L 100 -150 Z'),col,lw); c.drawPath(Pc('M 40 -148 C 40 -60 50 -40 50 -4 L 86 -4 L 96 -148 Z'),fill(sh)); ol(c,rr(-146,-170,250,28,14),WHITE,lw)
def tank(c,lw=7):
    """Rooftop water tank."""
    ol(c,rr(-120,-150,240,150,26),WHITE,lw); 
    for y in(-108,-72,-36): c.drawLine(-120,y,120,y,stroke(NAVY,5,.3))
    c.drawRect(skia.Rect.MakeXYWH(66,-146,50,142),fill(SHADE)); ol(c,rr(-44,-172,88,26,10),'#2F6A97',lw)
def arrow(c,p,w=26,col=ORANGE,head=46,ink=True,prog=1.0,lw=6):
    """The instruction arrow: a path that ends in a point. It is a character, so it always has weight."""
    m=skia.PathMeasure(p,False); Ln=m.getLength(); d=Ln*prog
    if d<2: return
    s=skia.Path(); m.getSegment(0,max(d-head*.7,0),s,True); pos,tan=m.getPosTan(d)
    h=skia.Path(); 
    with_=math.degrees(math.atan2(tan.y(),tan.x())); q=Pc(f'M 0 0 L {-head} {-head*.72} L {-head} {head*.72} Z')
    if ink: c.drawPath(s,stroke(NAVY,w+lw*2,cap='butt')); 
    c.save(); c.translate(pos.x(),pos.y()); c.rotate(with_); 
    if ink: c.drawPath(q,stroke(NAVY,lw*2))
    c.restore(); c.drawPath(s,stroke(col,w,cap='butt')); c.save(); c.translate(pos.x(),pos.y()); c.rotate(with_); c.drawPath(q,fill(col)); c.drawPath(Pc(f'M {-head} {-w/2} L {-head-10} {-w/2} L {-head-10} {w/2} L {-head} {w/2} Z'),fill(col)); c.restore()
def kabsa(c,lw=7,s=1.0,steam=0):
    c.save(); c.scale(s,s); ol(c,Pc('M -190 0 C -170 46 170 46 190 0 Z'),WHITE,lw); ol(c,Pc('M -160 0 C -140 -74 -60 -112 0 -112 C 60 -112 140 -74 160 0 Z'),YEL,lw)
    for i in range(22): a=hsh(i+1)*260-130; b=-hsh(i+33)*80*(1-abs(a)/170)-10; c.drawPath(Pc(f'M {a} {b} l 9 -4'),stroke('#B9701F' if i%3 else WHITE,5))
    ol(c,Pc('M -56 -84 C -70 -140 0 -170 50 -140 C 84 -116 66 -76 20 -74 Z'),'#A9582C',lw*.8); ol(c,Pc('M 50 -140 L 96 -168'),WHITE,lw*.8); c.restore()
def badge(c,x,y,n,r=52,col=ORANGE,tc=WHITE):
    c.drawCircle(x,y,r+7,fill(NAVY)); c.drawCircle(x,y,r,fill(col)); l=L(n,r*1.35); l.draw(c,x,y+r*.42,fill(tc),align='c')
