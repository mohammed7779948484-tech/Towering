"""Sound for the film, built from the same clock as the picture. python3 audio/mix.py  ->  audio/stems/*.wav + audio/mix.wav"""
import os,json,subprocess,functools,sys
try:
    import shutil,imageio_ffmpeg;FF=imageio_ffmpeg.get_ffmpeg_exe()
except ImportError: FF='ffmpeg'
import numpy as np,soundfile as sf,pyloudnorm as pyln
from scipy import signal as sg
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));SR=48000;SH=json.load(open(R+"/comp/data/shots.json"));TL=json.load(open(R+'/comp/timeline.json'));DUR=TL['dur'];N=int(round(DUR*SR));T=TL
db=lambda x:10**(x/20);fr=lambda f:f/30
F={k:int(np.floor(v*30+.5)) for k,v in TL.items() if k not in('fps','dur')}
@functools.lru_cache(maxsize=64)
def load(i,st=True):
    p=i if '/' in i else f'{R}/assets/gen/{i}.mp3'
    a=np.frombuffer(subprocess.run([FF,'-v','error','-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(np.float64);return a
def cut(i,a=0,b=None,fi=.003,fo=.02):
    x=load(i)[int(a*SR):None if b is None else int(b*SR)].copy();return fade(x,fi,fo)
def fade(x,fi,fo):
    n=min(len(x),max(1,int(fi*SR)));m=min(len(x),max(1,int(fo*SR)));x=x.copy();x[:n]*=np.sin(np.linspace(0,np.pi/2,n))[:,None]**2;x[-m:]*=np.cos(np.linspace(0,np.pi/2,m))[:,None]**2;return x
def filt(x,kind,f,o=2): return sg.sosfilt(sg.butter(o,f,kind,fs=SR,output='sos'),x,axis=0)
def shelf(x,f,g,q=.9):
    A=10**(g/40);w=2*np.pi*f/SR;al=np.sin(w)/(2*q);c=np.cos(w);b=[1+al*A,-2*c,1-al*A];a=[1+al/A,-2*c,1-al/A];return sg.lfilter(np.array(b)/a[0],np.array(a)/a[0],x,axis=0)   # peaking bell
def pk(x,d): return x*db(d)/max(1e-9,np.abs(x).max())          # set peak in dBFS
def pan(x,p): l=np.cos((p+1)*np.pi/4)*2**.5;r=np.sin((p+1)*np.pi/4)*2**.5;return x*np.array([[l,r]])
def pitch(x,k): return sg.resample_poly(x,1000,int(round(1000*k)),axis=0)
class Stem:
    def __init__(s): s.b=np.zeros((N,2))
    def add(s,x,t,g=0,p=0):
        a=int(round(t*SR));x=x*db(g)
        if p: x=pan(x,p)
        if a<0: x=x[-a:];a=0
        n=min(len(x),N-a)
        if n>0: s.b[a:a+n]+=x[:n]
        return s
S={k:Stem() for k in('vo','music','ambience','water','phone','repair','ac','transitions','brand')}
rng=np.random.default_rng(3)
def room(rt=.42,ln=.6,hp=350,lp=6500,pre=.006,seed=1):
    r=np.random.default_rng(seed);n=int(ln*SR);t=np.arange(n)/SR;h=r.standard_normal((n,2))*np.exp(-6.9*t/rt)[:,None];h[:int(pre*SR)]=0
    for d,g in((.009,.9),(.013,-.7),(.019,.6),(.027,-.45)): k=int(d*SR);h[k:k+24]+=g*3*r.standard_normal((min(24,n-k),2))
    h=filt(filt(h,'high',hp),'low',lp);return h/np.sqrt((h**2).sum(0).mean())
BATH=room();def_wet=lambda x,g,h=None:(lambda h:np.concatenate([sg.fftconvolve(np.pad(x,((0,len(h)),(0,0))),h,axes=0)[:len(x)+len(h)]*db(g)]))(BATH if h is None else h)
def wet(x,g,h=None): y=def_wet(x,g,h);y[:len(x)]+=x;return y
# ---- 1 voice ---------------------------------------------------------------------------------------------------------
def voice(n):
    x,sr=sf.read(f'{R}/audio/vo/pick/{n}.wav',always_2d=True);x=x.mean(1,keepdims=True)
    if sr!=SR: x=sg.resample_poly(x,SR,sr,axis=0)
    x=filt(x,'high',85);x=shelf(x,240,-1.5);x=shelf(x,3300,2.2,.8);x=shelf(x,9500,1.2,.7)
    e=np.sqrt(sg.lfilter([1-np.exp(-1/(.012*SR))],[1,-np.exp(-1/(.012*SR))],x[:,0]**2)+1e-10);L=20*np.log10(e);th=np.percentile(L[L>-50],70)-3;gr=-np.maximum(0,L-th)*(1-1/2.6);gr=sg.lfilter([1-np.exp(-1/(.06*SR))],[1,-np.exp(-1/(.06*SR))],gr);x=x*db(gr)[:,None]
    m=pyln.Meter(SR,block_size=.2).integrated_loudness(np.repeat(np.pad(x,((0,int(.5*SR)),(0,0))),2,1));return np.repeat(x,2,1)*db(-15.0-m)
PRE=.05      # tools/vo_cut.py leaves this much air before the first sound of every line
LEV=dict(L6=.2,L5c=-.5,L1=0,L2=.1,L7a=-2.4,L7b=-1.9)      # the first cut's own balance. His own takes, uncut: no gates, no stretch
for n in('L1','L2','L3','L5','L4a','L4b','L4c','L5c','L7a','L7b','L6'):
    x=voice(n)
    if n=='L5c': x=shelf(x,6500,2.0,.6);q=np.arange(len(x))/SR-PRE;x=x*np.interp(q,[0,.14,.30,9],[db(1.5),db(1.5),1,1])[:,None]      # recorded later: a touch more air to sit with the first session; its first «و» lands on the swish of the report
    if n=='L7a': q=np.arange(len(x))/SR-PRE;x=x*np.interp(q,[0,.05,.08,.15,.18,9],[1,1,db(-4),db(-4),1,1])[:,None]      # only the «س» itself, and only a little: it was brighter than its own vowels
    if n in('L1','L2'): x=wet(x,-19)      # he is standing in that bathroom
    elif n in('L7a','L7b'): x=wet(x,-24)
    else: x=wet(x,-30)
    S['vo'].add(x,T[n]-PRE,LEV.get(n,0))
voenv=np.abs(S['vo'].b).max(1);k=int(.05*SR);voenv=sg.fftconvolve(voenv,np.ones(k)/k,'same');act=(voenv>db(-34)).astype(float);act=sg.filtfilt(*sg.butter(1,3.2,fs=SR),act).clip(0,1)
# ---- 2 music ---------------------------------------------------------------------------------------------------------
A3,B3='MtxxGnm1rDHIICYNoTE3','BB1ilUjcMBee1AAKwKay';t=np.arange(N)/SR
m=np.zeros((N,2));a=load(A3);n=int(T['impact']*SR);q0=int(T['m1']*SR);m[q0:n]=a[:n-q0]      # letting go of the card is what starts the tune
dull=filt(m,'low',780,2);w=np.interp(t,[0,T['tap']-.03,T['tap']+.10,T['push'],T['push']+2.1,99],[0,0,1,.9,0,0])[:,None]      # at the tap photo the tune goes to the next room, then a year pulls it back
m=m*(1-w)+dull*w*1.25;m*=np.interp(t,[0,T['tap'],T['tap']+.1,T['push'],T['impact']-1.,T['impact']-.08,T['impact']],[1,1,.86,.86,1.05,1.42,1.42])[:,None]
sw=int(.008*SR);m[n-sw:n]*=np.linspace(1,0,sw)[:,None];m[n:]=0;tail=sg.fftconvolve(m[n-int(.30*SR):n],room(.5,.7,300,4200,.004,8),axes=0)[int(.30*SR):];tail=tail[:int(.6*SR)]*db(-23);_=0
b=load(B3);s0=T['plaque']-(3.24-.63);r=np.zeros((N,2));e0=T['end']        # B3 is in F, bars of 1.305 s: a downbeat (3.24) lands on the house number, eleven bars carry the visit, and the tune stops where the twelfth should fall
def lay(src,at,dur): i0=int(src*SR);n1=int(at*SR);L=min(N-n1,len(b)-i0,int(dur*SR));y=np.zeros((N,2));y[n1:n1+L]=b[i0:i0+L];return y
off=T['plaque']-3.24;r+=lay(s0-off,s0,e0-s0);r*=np.interp(t,[0,s0,s0+.02,e0-.012,e0,99],[0,0,1,1,0,0])[:,None]
C0=T['chord']-20.88;k0=T['card'];r2=lay(k0-C0,k0,9)*np.interp(t,[0,k0-.001,k0+.004,T['dur']-.9,T['dur']-.05,99],[0,0,1,1,0,0])[:,None]      # after the silence the last bars come back and resolve
tb=int(e0*SR);tl2=sg.fftconvolve(r[tb-int(.30*SR):tb],room(.5,.7,300,4200,.004,8),axes=0)[int(.30*SR):][:int(.5*SR)]*db(-15);r=r+r2;r[tb:tb+len(tl2)]+=fade(tl2,.001,.2)
def lufs(x): return pyln.Meter(SR).integrated_loudness(x)
L0=lufs(m[q0:n]);m*=db(-19.0-L0);n1=int(s0*SR);r*=db(-18.0-lufs(r[n1:int(e0*SR)]))
r=shelf(r,2400,-2.5,.6);r=shelf(r,95,-4,.7);r*=db(-8.5*act)[:,None];r*=np.interp(t,[0,T['plaque']-.25,T['plaque'],T['plaque']+.5,T['pipes'],T['pipes']+.6,T['report'],T['report']+1.35,T['card'],T['chord']-.2,T['chord'],99],[1,1,1.12,1,1,.72,.72,1,1,1,1.15,1.15])[:,None]
S['music'].b=m+r;tl=tail*db(-19.0-L0);S['music'].b[n:n+len(tl)]+=fade(tl,.001,.2)      # the tune was playing in that room: a breath of it dies on the tiles
# ---- 3 ambience ------------------------------------------------------------------------------------------------------
def bed(i,a,t0,t1,g,fi=.12,fo=.12,p=0,lp=None):
    x=load(i);n=int((t1-t0)*SR);x=x[int(a*SR):];x=np.concatenate([x]*(n//len(x)+1))[:n]
    if lp: x=filt(x,'low',lp)
    x=x*db(g-20*np.log10(np.sqrt((x**2).mean())+1e-9));S['ambience'].add(fade(x,fi,fo),t0,0,p)
bed('cMUhP9AylIbOObRKx23x',.2,0,T['m2']+.05,-29,.10);bed('jllz1JkwdleTSSSKdgjo',.3,T['m2']-.06,T['m3']+.05,-35);bed('gxHbdJ5zcw9uFp6S7Dhm',1.0,T['m3']-.06,T['tap']+.04,-39,lp=3500)
bed('TKE2mItBYgT9SKalQ0Dy',.2,T['tap']-.03,T['send']+.25,-52,.1,.4);bed('TKE2mItBYgT9SKalQ0Dy',1.4,T['plaque']+3.4,DUR,-56,.6,.05);bed('TKE2mItBYgT9SKalQ0Dy',2.2,T['end']+.12,T['card']+.25,-49,.25,.3)      # a quiet room, not a dead channel
# ---- 4 water ---------------------------------------------------------------------------------------------------------
PA,PB,PC='01iFiTGygLUw4NEG2ymr','0ZbipADKwOOZD2jrdX5i','4Xyuxn5GlEjm1idsIvIi'
def plink(i,at,peak,tail=.9,k=1.,w=-15,lp=None,p=0):
    x=load(i);j=np.abs(x).max(1).argmax();o=int(.012*SR);x=x[max(0,j-o):j+int(tail*SR)];x=fade(x,.002,.25)
    if k!=1: x=pitch(x,k)
    if lp: x=filt(x,'low',lp)
    x=wet(pk(x,peak),w,TILES if at in(T['impact'],T['plink2']) else None);S['water'].add(x,at-min(j,o)/SR/k,0,p)
def drop(i,at,peak,tail,k=1.,w=-24):
    """close and dry: tick, body, gone. The long ringing tail is what makes a recorded drop sound like an app"""
    x=load(i);x=x*.25+x.mean(1,keepdims=True)*.75;j=np.abs(x).max(1).argmax();o=int(.012*SR);x=x[max(0,j-o):j+int(tail*SR)];x=fade(x,.002,tail*.6);x=pitch(x,k) if k!=1 else x;S['water'].add(wet(pk(x,peak),w,TILES),at-min(j,o)/SR/k)
W=S['water']
plink(PB,T['tap']+20/30,-27,.5,1.05,-12,3500)                                  # inside the photo: barely there
plink(PB,T['push']-2/30,-21,.35,1.10,-14,6500,-.12)      # the photo's own drop lands on the word «تنسى»
for i,(dt,lv) in enumerate(((.12,-33),(.42,-31.5),(.67,-30),(.87,-29),(1.03,-28.5),(1.16,-28.5))): plink((PB,'9vHJ6JDjZXTRJgqPEyQT')[i%2],T['push']+dt,lv,.22,1+.04*((i*7)%5-2),-16,5200,(-.25,.2)[i%2])   # a year of drops
def bubble(at,f,peak,tau,rise,w,h,seed=0):
    """the note of a drop is the air bubble it traps: a sine at the Minnaert pitch, rising as the bubble nears the surface"""
    n=int(.55*SR);t_=np.arange(n)/SR;ph=2*np.pi*np.cumsum(f*(1+rise*(1-np.exp(-t_/.030))))/SR;x=np.sin(ph)*np.exp(-t_/tau)*(1-np.exp(-t_/.0012))+.16*np.sin(2.76*ph)*np.exp(-t_/(tau*.45))
    W.add(wet(pk(fade(np.stack([x,x],1),.0005,.05),peak),w,h),at)
TILES=room(.95,1.5,420,5200,.010,4)
def glassring(at,peak):
    n=int(.7*SR);t_=np.arange(n)/SR;x=sum(g*np.sin(2*np.pi*f*t_+q)*np.exp(-t_/d) for f,g,d,q in((2310,1,.16,0),(2316,.8,.15,1),(4470,.5,.08,2),(6890,.25,.045,.5)))*(1-np.exp(-t_/.0008));W.add(wet(pk(np.stack([x,x],1),peak),-12,TILES),at)   # thin tea glass answering the drop
PD,PE='sce5De4JWEcsbrUxy4Gh','9vHJ6JDjZXTRJgqPEyQT'      # real-sounding drops: steady pitch, a tick of splash, no upward sweep
drop(PB,T['impact'],-6.5,.35,.95)
drop(PB,T['plink2'],-14,.24,1.02)
plink(PB,fr(F['pair']+31),-20,.45,1.0,-12);plink(PE,fr(F['pair']+31.6),-25,.4,1.06,-9,4200,.35)      # last year's drop and today's, together
# ---- 5 phone ---------------------------------------------------------------------------------------------------------
def noise(d,f0,f1,g,shape=1.8,seed=0):
    n=int(d*SR);x=np.random.default_rng(seed).standard_normal((n,2));f=np.linspace(0,1,n);lo=filt(x,'low',f0,2);hi=filt(filt(x,'band',(f1*.5,f1*1.6),2),'low',9000,1);y=lo*(1-f)[:,None]+hi*f[:,None]*.9;e=np.sin(np.pi*f**.75)**shape;return pk(y*e[:,None],g)
for i,c in enumerate(('m2','m3','tap')): S['phone'].add(noise(.24,900,2600,-29,2.2,i),T[c]-.10,0,.25)     # thumb on glass
def tick(g,f=2100,d=.018,seed=0): n=int(d*SR);t_=np.arange(n)/SR;x=(np.sin(2*np.pi*f*t_)*np.exp(-t_/.0035)+.35*np.random.default_rng(seed).standard_normal(n)*np.exp(-t_/.0018));return pk(filt(fade(np.stack([x,x],1),.0008,.005),'low',3200,1),g-4)
def thump(g,f=150,d=.09): n=int(d*SR);t_=np.arange(n)/SR;x=np.sin(2*np.pi*f*t_*(1-.25*t_/d))*np.exp(-t_/.020);return pk(fade(np.stack([x,x],1),.001,.02),g)
POP,INC='PaiSl5wFuBAc3jBt0ezh','kH4VaXQoS83POsKi8CF2';pop=lambda at,g,k=1.,a=.10,b=.5,p=0:S['phone'].add(wet(pk(pitch(cut(POP,a,b),k) if k!=1 else cut(POP,a,b),g),-26),at-.05,0,p)
# the gallery: rows run past under a haptic motor, the card is pressed, let go, opens
for i,q in enumerate((2.5,4.2,5.8,7.6,9.8,12.8,17.)): S['phone'].add(tick(-23-1.1*i,1500,.012,seed=20+i),fr(q));S['phone'].add(thump(-27-1.1*i,190,.05),fr(q))
S['phone'].add(noise(.50,300,1500,-30,1.7,40),.03);S['phone'].add(thump(-16,170),fr(F['m1']-5));S['phone'].add(tick(-26,1300,seed=3),fr(F['m1']-5));S['phone'].add(thump(-23,210,.06),fr(F['m1']));S['phone'].add(noise(.46,260,1900,-26,1.5,41),fr(F['m1'])-.04)
# two photos, one is picked, the sheet comes up, one tap on the company
S['phone'].add(noise(.42,420,2100,-27,1.6,42),fr(F['pair'])-.05);pop(fr(F['pick']),-20,1.18,b=.4);S['phone'].add(thump(-24,200,.06),fr(F['pick']))
S['phone'].add(tick(-23,1700,seed=5),fr(F['sheet']-4));S['phone'].add(noise(.40,330,1500,-26,1.5,43),fr(F['sheet'])-.03);S['phone'].add(thump(-19,180),fr(F['contact']-1));S['phone'].add(noise(.42,420,2600,-25,1.5,44),fr(F['chat'])-.05)
c0=F['chat']
for i,q in enumerate((0,1.6,3.0,4,5.5,7,8,9.6,11)): S['phone'].add(tick(-31-(i%3),1700+110*(i%4),seed=i),fr(c0+14+q))
S['phone'].add(noise(.20,700,3800,-27.5,1.6,9),T['send']-.01);pop(T['send']+.005,-19.5,b=.6)
inc=lambda f,g,k:S['phone'].add(wet(pk(pitch(cut(INC,.0,.5),k),g),-24),fr(f)-.03)
inc(F['send']+12,-20,1.12)
for j,q in enumerate((20,24)): pop(fr(F['send']+q)+.005,-20,1.12+.12*j,b=.45,p=-.2)
inc(F['offer']-2,-19,1.0);S['phone'].add(noise(.50,300,2600,-24,1.9,45),fr(F['plaque']-14))
# ---- 6 repairs, in the order the camera meets them ----------------------------------------------------------------------
VA,VB,HA,HB='sqSADSldckKzbxxfMg6Q','xHq7YElIx89Q7hzTQpVf','FN1XPWlXOEBALDPdM1LM','Ux844PGmE9UQqR6ePGFj'
def hit(st,i,at,peak,pre=.02,ln=.5,k=1.,w=-20,p=0,win=None):
    x=load(i);x=x if win is None else x[int(win[0]*SR):int(win[1]*SR)];j=np.abs(x).max(1).argmax();a=max(0,j-int(pre*SR));y=fade(x[a:a+int(ln*SR)],.002,min(.12,ln*.4))
    if k!=1: y=pitch(y,k)
    S[st].add(wet(pk(filt(y,'low',7500,1) if st=='repair' else y,peak),w),at-(j-a)/SR/k,0,p)
FX=json.load(open(R+'/comp/data/fix.json'));fl,fo,fs,ft=(F['plaque']+FX[k] for k in('lever','open','spray','tap'));fx=F['plaque'];HALL=room(.7,.9,250,4200,.010,6)
hit('repair',HB,fr(fx+50),-29,.02,.2,.8,-24);hit('repair',HA,fr(fl+3),-17,.03,.45,.82,-18);hit('repair',HB,fr(fl+6),-23,.02,.25,.95,-20)      # the lever snaps level
CA_='VCZQ9Pfow83A35IebqoH';hit('repair',CA_,fr(fo+2),-22,.02,.22,.7,-18);S['repair'].add(wet(noise(.95,110,420,-31,1.3,51),-12,HALL),fr(fo+3))      # latch, the door swings, the room opens
for q in(fs-9,fs-2): plink(PB,fr(q),-27,.25,1.15,-14,5200,.35)
hit('repair',HB,fr(fs+4),-12.5,.02,.35,1.25,-18,.3);hit('repair',CA_,fr(fs+6),-20,.02,.18,1.4,-20,.3)
plink(PB,fr(ft+1),-16.5,.40,1.0,-13);hit('repair',VB,fr(ft+4),-14.5,.14,.30,1.,-20);hit('repair',VB,fr(ft+10),-13.5,.14,.30,1.12,-20);hit('repair',VA,fr(ft+12),-13.5,.03,.3,1.1,-20,-.05)      # two strokes on the outlet, then it bites
# ---- 7 split units: one close, three down the corridor, one gesture ----------------------------------------------------
CA,CB,SP,SQ,AF=CA_,'8gH427FsX8fXvXWgEM83','wiOS88wqjLmbf0H7nRQ0','jSYjvqkJJKUOTJ11ooJX','PXiZmOYxz7u0kt9Lbzck'
for i,(op,w0,w1,cl_,p,g) in enumerate(((10,17,47,56,-.15,0),(34,42,76,80,.45,-7),(37,45,79,83.5,-.45,-8),(40,48,82,87,.6,-8))):
    o=F['ac'];hit('ac',CA,fr(o+op+1),-18+g,.02,.25,1+.06*i,-24,p);hit('ac',CB,fr(o+cl_+7),-15.5+g*.45,.02,.35,.92+.06*i,-22,p)
    n=int((w1-w0+4)/30*SR);x=load(SP);x=x[int((.3+.13*i)*SR):];x=np.concatenate([x]*(n//len(x)+1))[:n];x=filt(filt(shelf(shelf(x,2600,-8,.7),3000,-3,.7),'high',300),'low',3000,2);S['ac'].add(pk(fade(x,.18,.25),-36.5 if i==0 else -47),fr(o+w0),0,p)
    if i==0: n=int(1.15*SR);y=load(SQ);y=np.concatenate([y]*(n//len(y)+1))[:n];S['ac'].add(pk(fade(filt(y,'low',2600),.15,.35),-23),fr(o+w0+4),0,-.1)      # the dirty water finds the hose
    t_=np.arange(int(.10*SR))/SR;bp=np.sin(2*np.pi*(1174.7,1174.7,1396.9,1760)[i]*t_)*np.exp(-t_/.035);S['ac'].add(pk(fade(np.stack([bp,bp],1),.002,.03),-36+g*.3),fr(o+cl_+9),0,p)          # the unit's own ready beep, in the key of the music
for i in range(4): pop(fr(F['ac']+70+4*i),-27,1.0+.08*i,b=.3,p=(-.3,.3,-.3,.3)[i])      # counted
x=load(AF);n=int(.95*SR);S['ac'].add(pk(fade(filt(x[int(.4*SR):][:n],'low',5000),.30,.10),-22),fr(F['ac']+84))
# ---- 8 transitions ---------------------------------------------------------------------------------------------------
TN=S['transitions'];TN.add(noise(.75,300,1500,-27,1.6,21),T['pull']-.02)
TN.add(noise(.62,240,1500,-23,1.7,22),fr(F['ac']-7));TN.add(noise(.95,200,1500,-24,1.5,23),fr(F['ac']+48));TN.add(noise(.80,180,1100,-25,1.5,24),fr(F['ac']+97))      # up through the slab, back out, down into the dark
hit('transitions',CA,fr(F['ac']+104),-17,.02,.2,.62,-20);hit('transitions',CA,fr(F['ac']+111),-11,.02,.2,1.1,-22)                                    # lights off, torch on
for (n_,f),i in zip(SH.items(),('D8oGlAD1Oq7u1YsBZh1e','cuq7KyTOVP9G0pRoyk8Q')*2): hit('transitions',i,fr(F['ac']+f),-27,.02,.20,.92,-22);S['phone'].add(noise(.22,500,1700,-33,1.6,60),fr(F['ac']+f+2))
rp=F['report'];TN.add(noise(.42,420,2400,-31,1.5,25),fr(rp)-.12);inc(rp-9,-31,1.0)
for i,q in enumerate((13,15,16.5,18)): pop(fr(rp+q),-25+i,1.2+.06*i,b=.35,p=(.3,-.3)[i%2])
TN.add(noise(.50,500,2300,-24,1.7,26),T['end']-.06);TN.add(noise(1.05,220,1500,-27,1.5,27),fr(F['card']-16))
# ---- 9 brand: the doorbell. They came. ----------------------------------------------------------------------------------
x=load('cS0V7vXrEu1XNhp6FViE')[:int(2.6*SR)];j=np.abs(x).max(1).argmax();x=pitch(x,1.158);x*=np.exp(-np.arange(len(x))/SR/.62)[:,None];x=fade(x,.001,.9);x=shelf(x,3500,-6,.7);S['brand'].add(wet(pk(filt(x,'low',3000,1),-22.5),-18),T['plaque']+.02)
HG=F['card']-14+36
for k,g,p in((3.6,-26,1.),(11.,-28,1.08),(18.4,-35,1.12)): hit('brand','ggeqxhksG4MFQswFw5Ol',fr(HG+k),g,.02,.5,p,-20,.0)      # hooks catch the small plate, then it taps back on the wall twice
for k_,g_ in(('ac',-14),('repair',-5.5),('brand',-7),('transitions',-4.5)): S[k_].b*=db(g_*act)[:,None]      # everything makes room for the voice
if __name__=='__main__':
    os.makedirs(R+'/audio/stems',exist_ok=True);mix=sum(s.b for s in S.values());sil=0
    L=lufs(mix);g=-14.6-L
    def limit(x,ceil=-1.6):
        for _ in range(3):
            u=np.abs(sg.resample_poly(x,4,1,axis=0)).max(1);u=u[:len(u)//4*4].reshape(-1,4).max(1);need=np.minimum(1,db(ceil)/np.maximum(u,1e-9));w=int(.004*SR)
            from scipy.ndimage import minimum_filter1d as mf
            h=mf(need,2*w+1);h=sg.fftconvolve(np.pad(h,w,mode='edge'),np.hanning(2*w+1)/np.hanning(2*w+1).sum(),'valid');x=x*np.minimum(h,1)[:len(x),None]
        return x
    out=mix*db(g);out=limit(out);g2=-14.6-lufs(out);out=limit(out*db(g2))
    for k,s in S.items(): sf.write(f'{R}/audio/stems/{k}.wav',(s.b*db(g+g2)).astype(np.float32),SR,subtype='FLOAT')
    sf.write(R+'/audio/mix.wav',out,SR,subtype='PCM_24');tp=20*np.log10(np.abs(sg.resample_poly(out,4,1,axis=0)).max())
    print('gain %.1f  loudness %.2f LUFS  true peak %.2f dBTP  len %.3f'%(g+g2,lufs(out),tp,len(out)/SR))
