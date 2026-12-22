"""frame(t) -> surface. The one place that knows the edit."""
from scenes import *
import scenes
try:
    from ending import s11,closing
except ImportError: s11=None
def tm(x): return x if isinstance(x,(int,float)) else getattr(K,x)
def paint(c,t):
    NOW[0]=t
    for n,a,b,f in scenes.SC:
        if tm(a)<=t<tm(b)-1e-6: c.save(); f(c,t); c.restore(); (n=='s10' and s11 and closing(c,t)); return
    if s11: s11(c,t)
_s=None; _acc=None
def fast():
    """Moments that travel far in one frame get a real 180-degree shutter."""
    return ((getattr(K,'rip',.07),getattr(K,'rip',.07)+.25),(K.up,K.up+.62),(K.open,K.open+.5),(K.s11-.42,K.s11),(K.sent,K.sent+.2),(K.aopen+.1,K.aopen+.6))+tuple((K.burst+f*(K.s8-K.burst),K.burst+f*(K.s8-K.burst)+d) for f,d in((.18,.12),(.38,.12),(.76,.18)))
def light(c):
    """One lamp for the whole house: warm-white from the upper left, ink gathering in the corners."""
    c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Dither=True,BlendMode=skia.BlendMode.kSoftLight,Shader=skia.GradientShader.MakeRadial(skia.Point(330,520),1050,[C('#FFFFFF',.36),C('#FFFFFF',.08),C('#FFFFFF',0)],[0,.55,1])))
    c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Dither=True,BlendMode=skia.BlendMode.kMultiply,Shader=skia.GradientShader.MakeRadial(skia.Point(500,820),1500,[C('#FFFFFF'),C('#FFFFFF'),C('#A9BED2')],[0,.42,1])))
def frame_at(t,i=0,scale=1.0,blur=True):
    global _s
    w,h=int(W*scale),int(H*scale)
    if _s is None or _s.width()!=w: _s=skia.Surface(w,h)
    c=_s.getCanvas()
    ts=[t+(k-5.5)/12*.5/60 for k in range(12)] if blur and any(a<=t<b for a,b in fast()) else [t]
    if len(ts)>1:
        acc=None
        for q in ts:
            c.save(); c.scale(scale,scale); c.clear(C(NIGHT)); paint(c,max(0,q)); c.restore(); a=_s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32); acc=a if acc is None else acc+a
        im=skia.Image.fromarray((acc/len(ts)+.5).astype(np.uint8).copy(),skia.kRGBA_8888_ColorType); c.drawImage(im,0,0)
        c.save(); c.scale(scale,scale)
    else: c.save(); c.scale(scale,scale); c.clear(C(NIGHT)); paint(c,t)
    light(c) if t<K.s11 else None; grain(c,i); c.restore(); return _s
