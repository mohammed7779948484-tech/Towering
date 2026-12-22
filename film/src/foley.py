"""The house as an instrument. Every sound is modelled here: struck metal (modal), falling water (bubbles),
dry hinges (stick-slip), pipes (hammer + tube), heater (boil + loose lid). 48 kHz mono, peak-normalised."""
import numpy as np, os
from scipy.signal import butter,sosfilt,lfilter,fftconvolve
SR=48000
rng=np.random.default_rng(11)
def T(d): return np.arange(int(d*SR))/SR
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo/(SR/2),min(hi,SR*.49)/(SR/2)],'band',output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f/(SR/2),'low',output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f/(SR/2),'high',output='sos'),x)
def nz(d): return rng.normal(0,1,int(d*SR))
def norm(x,p=.9): return x/(np.abs(x).max()+1e-9)*p
def fade(x,a=.001,b=.01):
    n,m=int(a*SR),int(b*SR); x=x.copy(); 
    if n: x[:n]*=np.linspace(0,1,n)
    if m: x[-m:]*=np.linspace(1,0,m)
    return x
def modes(d,f,amp,dec,det=.0015,hit=.0012,seed=0):
    """Struck body. Each partial is a detuned pair so it beats like real metal."""
    r=np.random.default_rng(seed); t=T(d); y=np.zeros_like(t)
    for fi,a,k in zip(f,amp,dec):
        for s in(-1,1): y+=.5*a*np.exp(-t*k*(1+.1*s))*np.sin(2*np.pi*fi*(1+s*det*r.random())*t+r.random()*.6)
    c=r.normal(0,1,int(.012*SR))*np.exp(-T(.012)/hit); y[:len(c)]+=.35*c*max(amp); return y
def add(y,x,at,g=1.0):
    i=int(at*SR); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(y)-i)
    if n>0: y[i:i+n]+=x[:n]*g
def room(x,d=.22,mix=.12,lo=250,hi=5200,seed=5):
    r=np.random.default_rng(seed); n=int(d*SR); ir=r.normal(0,1,n)*np.exp(-np.arange(n)/SR*(6.9/d)); ir=bp(ir,lo,hi); ir/=np.sqrt((ir**2).sum()); y=np.concatenate([x,np.zeros(n)]); return y+mix*fftconvolve(y,ir)[:len(y)]
def bubble(f,d=.05,rise=.25): 
    t=T(d); return np.sin(2*np.pi*(f*t+f*rise*t*t/(2*d)))*np.exp(-t*(90+f*.02))*np.minimum(1,t/.0008)
def plink(f=880,seed=0,wet=.5):
    """A drop in the aluminium pot: click, bubble, long bright ring."""
    d=1.3; y=modes(d,[f,f*1.503,f*2.41,f*3.62,f*5.1,f*.52],[1,.42,.33,.2,.1,.18],[5.2,8,11,17,26,9],seed=seed,hit=.0006); add(y,bubble(f*1.32,.07,.5),.012,.9*wet); add(y,bubble(f*1.9,.04,.6),.05,.35*wet); return norm(fade(room(y,.25,.10),.0005,.05))
def handle_rip():
    y=np.zeros(int(.95*SR)); t=T(.075); add(y,bp(nz(.075),900,5200)*(.4+.6*(np.sin(2*np.pi*95*t)>0))*np.linspace(.4,1,len(t)),0,.8)
    add(y,modes(.6,[412,655,1130,1760,2590,3900],[1,.8,.7,.5,.4,.2],[16,18,20,26,32,44],seed=2,hit=.002),.07,1.1); add(y,modes(.35,[168,240],[1,.6],[22,28],seed=3,hit=.003),.07,1.2); add(y,modes(.5,[980,1510,2240],[.5,.4,.3],[20,24,30],seed=4),.15,.5); return norm(room(y,.2,.10))
def screw():
    y=np.zeros(int(1.0*SR)); 
    for i,(a,g) in enumerate(((0,1),(.15,.6),(.255,.38),(.325,.24),(.37,.16),(.40,.1))): add(y,modes(.35,[3150+90*i,4720,6890,8300],[1,.7,.5,.3],[22,26,34,44],seed=i,hit=.0005),a,g)
    return norm(room(y,.2,.08))
def thud(f=78,d=.45,click=.4,seed=0):
    t=T(d); y=np.sin(2*np.pi*(f*t+f*.9*(1-np.exp(-t*38))/38))*np.exp(-t*13); y+=click*bp(nz(d),180,1400)*np.exp(-t*48); y+=.35*modes(d,[f*2.6,f*4.3,f*6.9],[1,.6,.4],[20,28,36],seed=seed); return norm(room(y,.18,.12))
def creak(d=.7,f0=210,f1=420,rough=.35,seed=1):
    """Stick-slip: a pulse train whose rate wanders, ringing through a wooden leaf and a dry pin."""
    r=np.random.default_rng(seed); n=int(d*SR); w=np.interp(np.linspace(0,1,n),np.linspace(0,1,9),r.uniform(-1,1,9)); rate=np.interp(np.linspace(0,1,n),[0,.35,1],[f0,f1,f0*.8])*(1+rough*w*.5)/3.1
    ph=np.cumsum(rate)/SR; pul=np.diff(np.floor(ph),prepend=0)*(1+.5*r.normal(0,1,n)); y=np.zeros(n)
    for f,q,g in((460,26,1),(790,30,.9),(1240,34,.8),(1890,30,.55),(2750,26,.35),(3900,20,.15)):
        bw=f/q; R=np.exp(-np.pi*bw/SR); y+=g*lfilter([1-R],[1,-2*R*np.cos(2*np.pi*f/SR),R*R],pul)
    e=np.sin(np.pi*np.linspace(0,1,n))**.6; return norm(fade(room(np.tanh(3*norm(y*e)),.2,.10),.01,.05))
def latch(soft=False):
    y=np.zeros(int(.4*SR)); add(y,modes(.2,[1240,2130,3480],[1,.7,.5],[60,70,90],seed=8,hit=.001),0,.6); add(y,modes(.25,[620,1010,1840],[1,.8,.5],[46,52,64],seed=9,hit=.0015),.045,1); add(y,thud(110,.2,.2),.045,.45 if not soft else .7); return norm(room(y,.16,.10))
def knock(f=96,seed=0):
    """Water hammer: the whole pipe answers."""
    y=modes(1.0,[f,f*2.02,f*3.9,f*6.1,f*9.4,f*14.2],[1,.9,.7,.55,.4,.22],[9,11,13,17,22,30],seed=seed,hit=.003); add(y,thud(f*.7,.4,.5,seed),0,.9); return norm(room(y,.5,.22,120,2600))
def fit():
    y=np.zeros(int(.3*SR)); add(y,bp(nz(.05),1500,6000)*np.linspace(.2,1,int(.05*SR)),0,.25); add(y,modes(.25,[860,1490,2320,3500],[1,.7,.5,.3],[38,44,55,70],seed=21,hit=.001),.05,1); return norm(room(y,.15,.10))
def ratchet(n=7,d=.58):
    y=np.zeros(int((d+.2)*SR))
    for i in range(n): add(y,modes(.1,[1900+60*i,3100],[1,.6],[80,110],seed=30+i,hit=.0006),d*(i/(n-1))**1.05,.5+.07*i)
    return norm(y)
def water(d=3.0,flow=.6,seed=0,tone=0):
    """Tap water into a basin: thousands of tiny bubbles over filtered turbulence."""
    r=np.random.default_rng(seed); n=int(d*SR); y=.16*bp(r.normal(0,1,n),700,6500,1)+.10*bp(r.normal(0,1,n),250,900,1)
    for _ in range(int(d*(240+520*flow))):
        f=np.exp(r.uniform(np.log(420+tone),np.log(3600))); b=bubble(f,.012+18/f,.3); add(y,b,r.uniform(0,d-.06),(r.random()**2)*(700/f)**.35*.55)
    return norm(room(y,.18,.12))
def spray(d=2.5,seed=0):
    r=np.random.default_rng(seed); n=int(d*SR); m=1+.35*np.interp(np.arange(n)/SR,np.linspace(0,d,int(d*9)),r.uniform(-1,1,int(d*9))); y=bp(r.normal(0,1,n),1800,9500,1)*m; return norm(y)
def heater(d=2.8,seed=3):
    """Grows from a hum to a boil, lid rattling on top."""
    r=np.random.default_rng(seed); n=int(d*SR); t=np.arange(n)/SR; g=(t/d)**1.4; y=(.35+.65*g)*(np.sin(2*np.pi*(58+5*g)*t)+.5*np.sin(2*np.pi*118*t)+.28*np.sin(2*np.pi*177*t))*(.7+.3*np.sin(2*np.pi*(5+7*g)*t)); y+=lp(r.normal(0,1,n),260)*(.6+2.6*g)
    k=0.05
    while k<d-.1: u=(k/d); add(y,bubble(r.uniform(90,260),.13,.35),k,.5+1.1*u); k+=r.uniform(.05,.16)*(1.25-u*.85)
    k=d*.18
    while k<d-.1: u=(k/d); add(y,modes(.14,[1480,2260,3390],[1,.7,.5],[40,50,66],seed=int(k*1000),hit=.0008),k,(.10+.42*u)*r.uniform(.6,1)); k+=.105-.052*u+r.uniform(-.006,.006)
    return norm(room(np.tanh(1.2*norm(y)),.4,.15,80,3000))
def rattle(d=2.8,rate=13,f=900,seed=0,lvl=(1,1)):
    r=np.random.default_rng(seed); y=np.zeros(int(d*SR)); k=0
    while k<d-.1: add(y,modes(.1,[f,f*1.62,f*2.55],[1,.7,.4],[50,60,80],seed=int(k*999),hit=.001),k,r.uniform(.5,1)*np.interp(k/d,[0,1],lvl)); k+=1/rate*r.uniform(.8,1.2)
    return norm(room(y,.2,.1))
def doorslam(seed=0): return norm(np.pad(thud(86,.5,.7,seed),(0,2000))+.5*np.pad(modes(.5,[230,410,690],[1,.6,.4],[18,24,30],seed=seed),(0,2000+int(.18*SR)))[:len(np.pad(thud(86,.5,.7,seed),(0,2000)))])
def shutter():
    y=np.zeros(int(.22*SR)); add(y,bp(nz(.02),1800,8000)*np.exp(-T(.02)*180),0,1); add(y,modes(.06,[2200,3600],[.6,.4],[120,150],seed=41),.002,.5); add(y,bp(nz(.025),1200,6500)*np.exp(-T(.025)*150),.062,.85); return norm(room(y,.1,.08))
def sent():
    y=np.zeros(int(.35*SR)); add(y,bubble(620,.07,.9),0,1); add(y,bubble(930,.06,.7),.075,.7); return norm(y)
def bell():
    y=np.zeros(int(2.0*SR)); 
    for a,f in((0,659.3),(.42,523.3)): add(y,modes(1.6,[f,f*2.0,f*2.76,f*5.4],[1,.26,.18,.06],[3.0,5,7,14],seed=int(f),hit=.0008),a,1)
    return norm(room(y,.5,.16))
def splash(seed=0):
    r=np.random.default_rng(seed); y=bp(r.normal(0,1,int(.3*SR)),500,5000)*np.exp(-T(.3)*14)*.5
    for _ in range(26): add(y,bubble(r.uniform(400,1900),.05,.4),r.uniform(0,.2),r.random()*.7)
    return norm(room(y,.2,.1))
def step(seed=0):
    t=T(.14); r=np.random.default_rng(seed); return norm(.7*bp(r.normal(0,1,len(t)),160,900)*np.exp(-t*60)+.35*bp(r.normal(0,1,len(t)),1500,4200)*np.exp(-(t-.02)**2/.00012))
def steel_open():
    """The repaired hinge: almost nothing, on purpose."""
    n=int(.6*SR); return norm(bp(rng.normal(0,1,n),220,900,1)*np.sin(np.pi*np.linspace(0,1,n))**2)
def inhale(d=.55):
    n=int(d*SR); r=np.random.default_rng(77); t=np.linspace(0,1,n); x=r.normal(0,1,n); y=bp(x,900,3200,1)*.8+bp(x,3800,7000,1)*.35; return norm(y*np.minimum(1,t*3)**1.5*np.minimum(1,(1-t)*9))
if __name__=='__main__':
    import soundfile as sf
    from kit import ROOT
    o=os.path.join(ROOT,'audio','sfx'); os.makedirs(o,exist_ok=True)
    for k,f in dict(plink=plink,handle_rip=handle_rip,screw=screw,thud=thud,creak=creak,latch=latch,knock=knock,fit=fit,ratchet=ratchet,water=water,spray=spray,heater=heater,rattle=rattle,doorslam=doorslam,shutter=shutter,sent=sent,bell=bell,splash=splash,step=step,inhale=inhale).items(): sf.write(f'{o}/{k}.wav',f().astype(np.float32),SR); 
