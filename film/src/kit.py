"""Drawing kit: Arabic shaping (HarfBuzz), a small projective camera, inks and helpers.
Everything on screen is drawn here in code with Skia."""
import math, functools, os
import numpy as np, skia, uharfbuzz as hb
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
W,H=1080,1920
def C(h,a=1.0):
    h=h.lstrip('#'); return skia.Color(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),int(round(255*a)))
NAVY='#14385C'; ORANGE='#DB5224'; ODARK='#AE3A14'; WHITE='#FFFFFF'; SHADE='#D3DFEA'
MINT='#93CDB4'; MINTD='#72B498'; MINTL='#B9E2CF'; PINK='#F4A79D'; PINKD='#E48A80'; PINKL='#FBC7BE'
WATER='#4CB9E6'; WATERL='#BFEBFA'; WATERD='#2A93C6'; RED='#C5303A'; SKIN='#C98F66'; SKIND='#A66F4A'; SKIN2='#DBA67E'; SKIN2D='#BA8259'
INKB='#0C2238'; YEL='#F3B63C'; NIGHT='#0E2A47'
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def lerp(a,b,t): return a+(b-a)*t
def ph(t,a,b): return clamp((t-a)/(b-a)) if b>a else float(t>=a)
def io(t): t=clamp(t); return t*t*t*(t*(6*t-15)+10)
def eo(t,p=3): return 1-(1-clamp(t))**p
def ei(t,p=3): return clamp(t)**p
def mix(c1,c2,t):
    a=[int(c1[i:i+2],16) for i in (1,3,5)];b=[int(c2[i:i+2],16) for i in (1,3,5)]
    return '#%02x%02x%02x'%tuple(int(round(lerp(x,y,clamp(t)))) for x,y in zip(a,b))
def hsh(n): return (math.sin(n*127.1+311.7)*43758.5453)%1.0
def noise(t,s=0):
    i=math.floor(t);f=t-i;f=f*f*(3-2*f);return lerp(hsh(i+s*57.3),hsh(i+1+s*57.3),f)*2-1
def fill(c,a=1.0): return skia.Paint(AntiAlias=True,Color=C(c,a))
def stroke(c,w,a=1.0,cap='round'):
    return skia.Paint(AntiAlias=True,Color=C(c,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,
        StrokeCap={'round':skia.Paint.kRound_Cap,'butt':skia.Paint.kButt_Cap,'sq':skia.Paint.kSquare_Cap}[cap],StrokeJoin=skia.Paint.kRound_Join)
def grad(p0,p1,cols,pos=None):
    return skia.Paint(AntiAlias=True,Dither=True,Shader=skia.GradientShader.MakeLinear([skia.Point(*p0),skia.Point(*p1)],[c if isinstance(c,int) else C(c) for c in cols],pos))
def rad(c,r,cols,pos=None):
    return skia.Paint(AntiAlias=True,Dither=True,Shader=skia.GradientShader.MakeRadial(skia.Point(*c),r,[x if isinstance(x,int) else C(x) for x in cols],pos))
def rrect(x,y,w,h,r): return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r)
import re
_tok=re.compile(r'[MLCQZHVmlcqzhv]|-?\d*\.?\d+(?:e-?\d+)?')
def P(svg):
    p=skia.Path(); t=_tok.findall(svg); i=0; x=y=0.0; sx=sy=0.0; k='M'
    while i<len(t):
        if t[i].isalpha(): k=t[i]; i+=1
        if k in 'Zz': p.close(); x,y=sx,sy; continue
        r=k.islower(); K=k.upper(); n={'M':2,'L':2,'C':6,'Q':4,'H':1,'V':1}[K]; v=[float(a) for a in t[i:i+n]]; i+=n
        if K=='H': x=v[0]+(x if r else 0); p.lineTo(x,y); continue
        if K=='V': y=v[0]+(y if r else 0); p.lineTo(x,y); continue
        if r: v=[a+(x if j%2==0 else y) for j,a in enumerate(v)]
        if K=='M': p.moveTo(*v); sx,sy=v; k='l' if r else 'L'
        elif K=='L': p.lineTo(*v)
        elif K=='C': p.cubicTo(*v)
        else: p.quadTo(*v)
        x,y=v[-2:]
    return p
@functools.lru_cache(4096)
def Pc(svg): return P(svg)
class at:
    """with at(c,x,y,rot,sx,sy):"""
    def __init__(s,c,x=0,y=0,rot=0,sx=1,sy=None,alpha=None): s.a=(c,x,y,rot,sx,sx if sy is None else sy,alpha)
    def __enter__(s):
        c,x,y,r,sx,sy,al=s.a
        if al is not None and al<1: c.saveLayerAlpha(None,int(255*clamp(al)))
        else: c.save()
        c.translate(x,y); 
        if r: c.rotate(r)
        if sx!=1 or sy!=1: c.scale(sx,sy)
        return c
    def __exit__(s,*k): s.a[0].restore()
# ---------- camera ----------
class Cam:
    """World: x right, y down, z into the picture. z=0 plane is 1:1 with pixels at the default pose."""
    def __init__(s,x=540,y=960,z=0,f=1500,yaw=0,pitch=0,roll=0,zoom=1,cx=540,cy=960):
        s.f=f; s.eye=np.array([x,y,z-f],float); s.zoom=zoom; s.c=(cx,cy)
        a,b,g=[math.radians(v) for v in (yaw,pitch,roll)]
        Ry=np.array([[math.cos(a),0,-math.sin(a)],[0,1,0],[math.sin(a),0,math.cos(a)]])
        Rx=np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]])
        Rz=np.array([[math.cos(g),-math.sin(g),0],[math.sin(g),math.cos(g),0],[0,0,1]])
        s.R=Rz@Rx@Ry
    def H(s,o,u,v):
        k=np.array([[s.f*s.zoom,0,s.c[0]],[0,s.f*s.zoom,s.c[1]],[0,0,1]])
        M=k@np.column_stack([s.R@np.array(u,float),s.R@np.array(v,float),s.R@(np.array(o,float)-s.eye)])
        return M/ (M[2,2] if abs(M[2,2])>1e-9 else 1)
    def pt(s,p):
        q=s.R@(np.array(p,float)-s.eye); return (s.f*s.zoom*q[0]/q[2]+s.c[0], s.f*s.zoom*q[1]/q[2]+s.c[1])
class plane:
    """Draw in local 2D on any plane of the set."""
    def __init__(s,c,cam,o,u=(1,0,0),v=(0,1,0)): s.c=c; s.M=cam.H(o,u,v)
    def __enter__(s):
        s.c.save(); m=skia.Matrix(); m.setAll(*[float(x) for x in s.M.flatten()]); s.c.concat(m); return s.c
    def __exit__(s,*k): s.c.restore()
# ---------- type ----------
class Face:
    def __init__(s,file,wght=700):
        s.face=hb.Face(hb.Blob.from_file_path(os.path.join(ROOT,'fonts',file))); s.font=hb.Font(s.face)
        try: s.font.set_variations({'wght':wght})
        except Exception: pass
        s.upem=s.face.upem; s.cache={}
        d=hb.DrawFuncs()
        d.set_move_to_func(lambda x,y,p:p.moveTo(x,-y)); d.set_line_to_func(lambda x,y,p:p.lineTo(x,-y))
        d.set_quadratic_to_func(lambda a,b,x,y,p:p.quadTo(a,-b,x,-y)); d.set_cubic_to_func(lambda a,b,e,g,x,y,p:p.cubicTo(a,-b,e,-g,x,-y)); d.set_close_path_func(lambda p:p.close()); s.df=d
    def glyph(s,g):
        if g not in s.cache:
            p=skia.Path(); s.font.draw_glyph(g,s.df,p); p.setFillType(skia.PathFillType.kWinding); s.cache[g]=p
        return s.cache[g]
_F={}
def face(name,w):
    k=(name,w)
    if k not in _F: _F[k]=Face({'reem':'ReemKufi.ttf','mada':'Mada.ttf'}[name],w)
    return _F[k]
def _isnum(ch): return ch.isdigit() or '\u0660'<=ch<='\u0669' or ('A'<=ch<='z')
def _runs(t):
    """Logical text -> visual runs for one RTL line; digits/latin keep their left-to-right order."""
    out=[];cur='';k=None
    for q_,ch in enumerate(t):
        n=_isnum(ch) or (ch in '.,/' and 0<q_<len(t)-1 and _isnum(t[q_-1]) and _isnum(t[q_+1]))
        if k is None or n==k: cur+=ch
        else: out.append((cur,k)); cur=ch
        k=n
    if cur: out.append((cur,k))
    return out
class Line:
    """A shaped line. .words -> list of Word(path body, dots[], x0,x1); origin = right edge on the baseline (x goes negative)."""
    def __init__(s,text,size,font='reem',wght=700,space=0.0):
        F=face(font,wght); k=size/F.upem; s.size=size; s.words=[]; x=0.0; s.text=text
        F.font.set_variations({'wght':wght}) if wght else None
        toks=[]
        for run,num in _runs(text):
            cur=''
            for ch in run:
                if ch==' ':
                    if cur: toks.append((cur,num)); cur=''
                    toks.append((' ',num))
                else: cur+=ch
            if cur: toks.append((cur,num))
        prev_space=True
        for tok,num in toks:
            buf=hb.Buffer(); buf.add_str(tok); buf.direction='ltr' if num else 'rtl'; buf.script='Latn' if num else 'Arab'; buf.language='ar'
            hb.shape(F.font,buf,{'kern':True,'liga':False,'dlig':False,'calt':False,'rclt':False})
            adv=sum(p.x_advance for p in buf.glyph_positions)*k
            if tok==' ': x-=adv*(1+space); prev_space=True; continue
            gx=x-adv; body=skia.Path(); dots=[]
            for gi,gp in zip(buf.glyph_infos,buf.glyph_positions):
                g=skia.Path(F.glyph(gi.codepoint)); m=skia.Matrix(); m.setScale(k,k); m.postTranslate(gx+gp.x_offset*k,-gp.y_offset*k); g.transform(m)
                for c in _contours(g):
                    b=c.computeTightBounds()
                    if not num and _isdot(c,b,size): dots.append(c)
                    else: body.addPath(c)
                gx+=gp.x_advance*k
            body.setFillType(skia.PathFillType.kWinding); body=skia.Simplify(body) or body
            w=Word(); w.body=body; w.dots=dots; w.x1=x; w.x0=x-adv; w.tok=tok; w.glue=not prev_space
            s.words.append(w); x-=adv; prev_space=False
        s.width=-x
    def draw(s,c,x,y,paint,align='r',dot=None,fn=None,dfn=None):
        """fn(i,word)->(dx,dy,rot) ; dfn(i,j,cx,cy)->(dx,dy,scale) or None to hide a dot."""
        ox=x if align=='r' else x+s.width/2 if align=='c' else x+s.width
        for i,w in enumerate(s.words):
            dx,dy,r=fn(i,w) if fn else (0,0,0)
            c.save(); c.translate(ox+dx,y+dy)
            if r: c.translate(w.x1,0); c.rotate(r); c.translate(-w.x1,0)
            c.drawPath(w.body,paint)
            for j,d in enumerate(w.dots):
                if dfn:
                    b=d.computeTightBounds(); q=dfn(i,j,b.centerX(),b.centerY())
                    if q is None: continue
                    c.save(); c.translate(q[0],q[1]); c.drawPath(d,dot or paint); c.restore()
                else: c.drawPath(d,dot or paint)
            c.restore()
class Word: pass
def _isdot(c,b,size):
    if b.height()>size*0.2 or b.width()>size*0.2 or abs(b.width()-b.height())>b.width()*0.12: return False
    r=b.width()/2; n=0
    for i in range(8):   # a round dot is empty at its bounding-box corners and full at 0.9 radius
        a=i*math.pi/4; n+=c.contains(b.centerX()+.88*r*math.cos(a),b.centerY()+.88*r*math.sin(a))
    corner=sum(c.contains(b.centerX()+sx*r*.86,b.centerY()+sy*r*.86) for sx in(-1,1) for sy in(-1,1))
    return n>=7 and corner==0
def _contours(p):
    out=[];cur=None
    it=skia.Path.Iter(p,False)
    while True:
        v,pts=it.next()
        if v==skia.Path.kDone_Verb: break
        if v==skia.Path.kMove_Verb: cur=skia.Path(); cur.moveTo(pts[0]); out.append(cur)
        elif v==skia.Path.kLine_Verb: cur.lineTo(pts[1])
        elif v==skia.Path.kQuad_Verb: cur.quadTo(pts[1],pts[2])
        elif v==skia.Path.kCubic_Verb: cur.cubicTo(pts[1],pts[2],pts[3])
        elif v==skia.Path.kClose_Verb: cur.close()
    out=[o for o in out if o.countPoints()>2]
    # counters must stay with the shape that contains them
    solids=[];
    bs=[o.computeTightBounds() for o in out]; used=set(); res=[]
    order=sorted(range(len(out)),key=lambda i:-bs[i].width()*bs[i].height())
    for i in order:
        if i in used: continue
        q=skia.Path(out[i])
        for j in order:
            if j!=i and j not in used and bs[i].contains(bs[j]) and bs[j].width()*bs[j].height()<bs[i].width()*bs[i].height(): q.addPath(out[j]); used.add(j)
        used.add(i); res.append(q)
    return res
@functools.lru_cache(512)
def L(text,size,font='reem',wght=700): return Line(text,size,font,wght)
def surface(w=W,h=H): return skia.Surface(w,h)
def save(s,path): s.makeImageSnapshot().save(path,skia.kPNG)

# ---------- print texture ----------
_ht={}
def halftone(color,a=1.0,pitch=14,cover=0.35,ang=45):
    """Dot-screen paint: the shadows of this world are printed dots."""
    k=(color,round(a,2),pitch,round(cover,2),ang)
    if k not in _ht:
        n=4; px=pitch*n; s=skia.Surface(px,px); c=s.getCanvas(); r=n*pitch*math.sqrt(cover/math.pi)*0.7071
        for x,y in((0,0),(px,0),(0,px),(px,px),(px/2,px/2)): c.drawCircle(x,y,r,fill(color,a))
        m=skia.Matrix(); m.setScale(1/n,1/n); m.postRotate(ang-45)
        p=skia.Paint(AntiAlias=True); p.setShader(s.makeImageSnapshot().makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),m)); _ht[k]=p
    return _ht[k]
_gr=[]
def grain(c,frame=0,a=0.055):
    if not _gr:
        rng=np.random.default_rng(4)
        for i in range(3):
            n=rng.normal(0,1,(480,480)); n=(n+np.roll(n,1,0)+np.roll(n,1,1))/1.7
            v=np.clip(128+n*46,0,255).astype(np.uint8); im=np.dstack([v,v,v,np.full_like(v,255)])
            _gr.append(skia.Image.fromarray(im.copy(),skia.kRGBA_8888_ColorType))
    p=skia.Paint(BlendMode=skia.BlendMode.kSoftLight,Alphaf=a*4)
    m=skia.Matrix(); m.setTranslate((frame//6*37)%480,(frame//6*91)%480)
    p.setShader(_gr[(frame//6)%3].makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,skia.SamplingOptions(),m)); c.drawRect(skia.Rect.MakeWH(W,H),p)
