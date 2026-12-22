"""«الفالس»: an original little airline waltz in E-flat, because the family pot rings at 313 Hz (E-flat).
Written against the picture clock: it waits when the door waits, stops when the pipe knocks, bends when the house does,
and in the second half it simply gets to finish. Instruments: VSCO 2 Community Edition (CC0)."""
import numpy as np, soundfile as sf, glob, os, sys, json
from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
from kit import ROOT
from cues import K
SR=48000; VS=os.environ.get('VSCO',os.path.join(ROOT,'audio','instruments'))
def pitch(x,lo=30,hi=2200):
    s=x[int(.06*SR):int(.06*SR)+16384]; s=s*np.hanning(len(s)); S=np.abs(np.fft.rfft(s,65536)); f=np.fft.rfftfreq(65536,1/SR); a=np.log1p(S/S.max()*200); g=np.arange(20,100,.1); hz=440*2**((g-69)/12); sc=np.zeros(len(g))
    for n in range(1,9): sc+=np.interp(hz*n,f,a)*(.86**n)
    for n in (.5,1.5,2.5): sc-=.35*np.interp(hz*n,f,a)*.7
    return g[sc.argmax()]
NAMES=dict(harp=('Harp/KSHarp_*',),glock=('Glock/glock_medium_*',),vpizz=('Violin Section/Pizz/*v2_rr1*',),lpizz=('Viola Section/pizz/*v2_rr1*',),cpizz=('Cello Section/pizzT/*v2_RR1*',),bpizz=('Solo Contrabass/Pizz/*v1_rr1*',),vsus=('Violin Section/susVib/*v1*',),lsus=('Viola Section/susvib/*v1_1*',),csus=('Cello Section/susvib/*v1*',),clar=('Clarinet/susLong/*v2*',),flute=('Flute/susvib/*_1.wav',),trem=('Violin Section/Trem/*v2*',))
NOTE={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def nominal(p):
    import re; m=re.search(r'_([A-G])(#?)(\d)(?:_|\.)',os.path.basename(p)); return NOTE[m[1]]+(1 if m[2] else 0)+12*(int(m[3])+1)
BANK={}
def bank(k):
    if k in BANK: return BANK[k]
    L=[]
    for pat in NAMES[k]:
        for p in sorted(glob.glob(os.path.join(VS,'**',pat),recursive=True)):
            x,sr=sf.read(p,always_2d=True); x=x.mean(1); x=resample_poly(x,SR,sr) if sr!=SR else x; a=np.abs(x); i=int(np.argmax(a>a.max()*.04)); x=x[max(0,i-60):i+int(7*SR)]
            L.append([nominal(p),x/np.abs(x).max(),pitch(x)])
    o=12*round(float(np.median([(l[2]-l[0]) for l in L]))/12); L=[(l[0]+o,l[1]) for l in L]   # libraries disagree about octave names; the measured pitch decides
    L.sort(key=lambda q:q[0]); BANK[k]=L; return L
def hall(d=1.5,seed=1):
    r=np.random.default_rng(seed); n=int(d*SR); t=np.arange(n)/SR; o=[]
    for s in(0,1):
        q=r.normal(0,1,n)*np.exp(-t*6.9/d); q=sosfilt(butter(2,[180/(SR/2),5200/(SR/2)],'band',output='sos'),q); q[:int(.012*SR)]=0; o.append(q/np.sqrt((q**2).sum()))
    return np.stack(o,1)
class Bus:
    def __init__(s,d): s.y=np.zeros((int(d*SR)+SR*3,2)); s.w=np.zeros_like(s.y); s.r=np.random.default_rng(5)
    def note(s,k,m,t,dur,v=.5,pan=0.,send=.25,rel=.12,att=0.,cents=0):
        B=bank(k); q=min(B,key=lambda b:abs(b[0]-m)+(.3 if b[0]>m else 0)); r=2**((m-q[0]+cents/100)/12); n=min(int(len(q[1])/r)-2,int((dur+rel)*SR))
        if n<64: return
        ix=np.arange(n)*r; i=ix.astype(int); f=ix-i; x=q[1]; y=x[i]*(1-f)+x[i+1]*f; e=np.ones(n); rn=min(int(rel*SR),n); e[-rn:]*=np.cos(np.linspace(0,np.pi/2,rn))**2
        if dur>.6 and k in('csus','lsus','vsus','clar','flute'): e*=.80+.20*np.sin(np.pi*np.clip(np.arange(n)/(dur*SR),0,1))   # every long note breathes
        h=s.r.normal(0,1,2); v*=1+.09*np.clip(h[0],-2,2); t+=.0055*np.clip(h[1],-2,2)*(k not in('bpizz','glock'))
        if att: an=min(int(att*SR),n); e[:an]*=np.sin(np.linspace(0,np.pi/2,an))**2
        y=y*e*v; a=int(t*SR); 
        if a<0: return
        p=(pan+1)*np.pi/4; g=np.array([np.cos(p),np.sin(p)])*1.2; n=min(n,len(s.y)-a); s.y[a:a+n]+=y[:n,None]*g; s.w[a:a+n]+=y[:n,None]*g*send
    def stop(s,t,fade=.012):
        """The orchestra stops. So does its echo."""
        a=int(t*SR); n=int(fade*SR); s.y[a:a+n]*=np.linspace(1,0,n)[:,None]; s.y[a+n:]=0; s.w[a:a+n]*=np.linspace(1,0,n)[:,None]; s.w[a+n:]=0
# E-flat major. midi: Eb3=51 Bb3=58 Eb4=63
CH=dict(Eb=(39,[55,58,63]),Cm=(36,[55,60,63]),Fm=(41,[56,60,65]),Bb=(34,[56,58,62]),Ab=(44,[56,60,63]),Gm=(43,[55,58,62]),EbG=(43,[58,63,67]),Bbs=(34,[58,63,65]),Cb=(35,[59,63,66]))
def bar(b,t,bt,ch,mel=(),lead='clar',lv=.42,comp=1.,arp=True,pad=.16,bass=True,cut=9e9,glock=False,det=lambda t:0):
    """One bar of waltz: bass, two answers, an arpeggio, a held breath of strings, a tune."""
    rt,v=CH[ch]; ok=lambda x:x<cut-.02
    if bass and ok(t): b.note('bpizz',rt,t,bt*1.6,.50*comp,.12,.18,cents=det(t)); b.note('cpizz',rt+12,t,bt,.26*comp,.2,.2,cents=det(t))
    for j in(1,2):
        x=t+bt*j
        if ok(x):
            for i,m in enumerate(v): b.note('lpizz' if i<2 else 'vpizz',m,x+.004*i,bt*.6,.20*comp,-.35+.3*i,.25,cents=det(x))
    if arp:
        for j,m in enumerate([v[0],v[1],v[2],v[0]+12,v[2],v[1]]):
            x=t+bt*j/2
            if ok(x): b.note('harp',m+12 if j==3 else m,x,bt*1.8,.20*comp*(1.15 if j==0 else 1),-.5,.35,cents=det(x))
    if pad and ok(t):
        L=min(3*bt,cut-t)
        for i,m in enumerate(v): b.note(('csus','lsus','vsus')[i],m,t,L,pad*(.8,.8,.7)[i],(-.1,.35,-.45)[i],.45,.25,.14,det(t))
    x=t
    for m,d in mel:
        if m and ok(x): 
            b.note(lead,m,x,min(d*bt*.97,cut-x),lv,.18,.35,.09,.02,det(x))
            if glock: b.note('glock',m+12,x,1.2,.10,-.2,.4)
        x+=d*bt
A=[('Eb',[(67,2),(70,1)]),('Cm',[(75,2),(74,1)]),('Fm',[(72,2),(68,1)]),('Bb',[(65,1.5),(67,.5),(68,1)]),('EbG',[(67,2),(70,1)]),('Ab',[(72,1),(75,1),(79,1)]),('Fm',[(77,2),(74,1)]),('Bb',[(70,2),(68,1)])]
def cycle(b,t0,t1,bt,seq,off=0,**k):
    i=0;t=t0
    while t<t1-.05: ch,mel=seq[(i+off)%len(seq)]; bar(b,t,bt,ch,k.get('m',True) and mel or (),cut=t1,**{q:v for q,v in k.items() if q!='m'}); t+=3*bt; i+=1
    return t
def make():
    D=K.end; f=Bus(D); parts=[]
    def seg(fn,stop=None,bend=None):
        b=Bus(D); fn(b)
        if stop: b.stop(stop)
        parts.append((b,bend))
    bt=.50
    # 1 hook: enters only after the handle is out. strictly elegant.
    halt=K.faith+.42
    def m1(b):
        b.note('harp',58,K.hook_a+.30,1,.22,-.5,.4); b.note('harp',63,K.hook_a+.38,1,.22,-.5,.4)
        t=K.hook_a+.46; n=(K.s2-t)/3/bt; k=max(1,round(n)); b1=(K.s2-t)/(3*k); cycle(b,t,K.s2,b1,A)
        b.note('glock',79,K.s2+.02,1.6,.42,-.1,.5); b.note('glock',75,K.s2+.34,1.8,.42,.1,.5)     # the cabin chime
        t=K.s2+.0; k=max(1,round((K.s3-t)/3/bt)); b2=(K.s3-t)/(3*k); cycle(b,t,K.s3,b2,A,k and 2,lead='flute',lv=.30)
        k=max(1,round((halt-K.s3)/3/bt)); b3=(halt-K.s3)/(3*k); cycle(b,K.s3,halt,b3,A,4,lv=.34)
    seg(m1,halt+.02)
    # 2 the click of the latch is the downbeat; the drops take the tune, so the orchestra leaves room
    def m2(b):
        k=max(1,round((K.s5-K.click)/3/bt)); bb=(K.s5-K.click)/(3*k); cycle(b,K.click,K.s5,bb,[('Eb',()),('Ab',()),('Bbs',()),('Eb',())],comp=.72,pad=.10,arp=False)
        k=max(1,round((K.clunk-K.s5)/3/bt)); bb=(K.clunk-K.s5)/(3*k); cycle(b,K.s5,K.clunk,bb,A,0,lv=.36)
    seg(m2,K.clunk)
    # 3 silence. then something climbs the pipe
    def m3(b):
        for i in range(8): b.note('cpizz',39+i*2,K.up+.70*(i/8)**.9,.2,.34+.02*i,-.2+.05*i,.2)
    seg(m3)
    # 4 heater: the waltz pretends nothing is happening
    def m4(b): 
        t=K.up+.72; k=max(1,round((K.s7-t)/3/bt)); bb=(K.s7-t)/(3*k); cycle(b,t,K.s7,bb,A,2,lead='flute',lv=.30,comp=.8)
    seg(m4,K.s7+.01,(8,2.2))
    # 5 the house lets go: same tune, everybody, too fast, slightly under water
    def m5(b):
        k=max(1,round((K.s8-K.burst)/3/.335)); bb=(K.s8-K.burst)/(3*k); seq=[A[0],A[5],('Cb',[(78,1),(75,1),(71,1)]),A[7]]
        cycle(b,K.burst,K.s8,bb,seq,lead='flute',lv=.42,comp=1.35,pad=.24,glock=True); cycle(b,K.burst,K.s8,bb,[(c,[(m-12,d) for m,d in q]) for c,q in seq],lead='clar',lv=.40,comp=0.0001,pad=0,arp=False,bass=False)
        for i in range(k): b.note('trem',63+(i%4)*3,K.burst+i*3*bb,3*bb,.22,-.5,.4,.1)
    seg(m5,K.s8+.0,(46,3.1))
    # 6 stuck: two chords, back and forth, like the arrows
    def m6(b):
        t=K.s8+.1; i=0; bb=.46
        while t<K.s9-.35:
            rt,v=CH[('Eb','Bb')[i%2]]; b.note('bpizz',rt,t,.6,.42,.1,.2); b.note('vpizz',v[2]+(0,0)[i%2],t+bb,.4,.24,-.3,.25); b.note('lpizz',v[1],t+bb,.4,.24,.3,.25); t+=2*bb; i+=1
    seg(m6,K.s9-.02)
    # 7 the same introduction, note for note. then nothing left to accompany.
    def m7(b):
        t=K.s10; e=K.aopen+.55; b.note('harp',58,t-.0,1,.22,-.5,.4); b.note('harp',63,t+.08,1,.22,-.5,.4); k=max(1,round((e-t-.16)/3/bt)); bb=(e-t-.16)/(3*k); cycle(b,t+.16,e,bb,A,0,comp=.85)
        b.note('harp',63,e,.7,.16,-.5,.3,.5)
    seg(m7,K.awater+.25)
    # 8 the door is shut properly: the tune is finally allowed to end
    def m8(b):
        t=K.s11; e=K.end-1.55; k=max(2,round((e-t)/3/.52)); bb=(e-t)/(3*k); E=[A[0],('Ab',[(72,1),(75,1),(72,1)]),('Fm',[(68,2),(72,1)]),('Bbs',[(70,1.5),(68,.5),(65,1)])]
        seq=(E*3)[:k]; seq[-1]=('Bb',[(65,1),(68,1),(74,1)]); 
        if k>=4: seq[-2]=('Fm',[(72,2),(68,1)])
        cycle(b,t,e,bb,seq,lv=.34,comp=.9)
        for i,(kk,m) in enumerate((('bpizz',39),('harp',51),('harp',58),('harp',63),('harp',67),('harp',70),('harp',75))): b.note(kk,m,e+.028*i,1.7,.34,-.3,.4,.9)
        for kk,m,p in(('csus',51,.1),('lsus',58,.3),('vsus',67,-.4),('clar',63,.2)): b.note(kk,m,e,1.15,.17,p,.5,.55,.05)
        b.note('glock',87,e+.22,1.5,.13,.1,.5)
    seg(m8)
    y=np.zeros_like(f.y); w=np.zeros_like(f.y); IR=hall()
    for b,bend in parts:
        if bend:
            n=len(b.y); t=np.arange(n)/SR; d=(bend[0]/1200*np.log(2))/(2*np.pi*bend[1])*np.sin(2*np.pi*bend[1]*t)+.4*(bend[0]/1200*np.log(2))/(2*np.pi*7.3)*np.sin(2*np.pi*7.3*t); ix=np.clip((t-d)*SR,0,n-2); i=ix.astype(int); g=(ix-i)[:,None]; b.y=b.y[i]*(1-g)+b.y[i+1]*g; b.w=b.w[i]*(1-g)+b.w[i+1]*g
        y+=b.y; w+=b.w
    wet=np.stack([fftconvolve(w[:,c],IR[:,c])[:len(w)] for c in(0,1)],1)
    # the reverb is not allowed to talk over the silences
    for a in (halt+.10,K.clunk+.10,K.s8+.02,K.s9+.02,K.awater+.25):
        i=int(a*SR); j=int({halt+.10:K.click,K.clunk+.10:K.up,K.awater+.25:K.s11}.get(a,a+.3)*SR)-200; n=int(.10*SR); 
        if j>i+n: wet[i:i+n]*=np.linspace(1,.12,n)[:,None]; wet[i+n:j]*=.12
    y=y+.9*wet; y=y[:int(K.end*SR)]; y/=np.abs(y).max(); return y*.8
if __name__=='__main__':
    y=make(); os.makedirs(os.path.join(ROOT,'audio','music'),exist_ok=True); sf.write(os.path.join(ROOT,'audio','music','waltz.wav'),y.astype(np.float32),SR); print(len(y)/SR); print({k:[b[0] for b in v] for k,v in BANK.items()})
