"""Sound design, placed from the same clock as the picture and panned to where the thing is on screen."""
import numpy as np, soundfile as sf, os, json, sys
from scipy.signal import resample_poly, butter, sosfilt, sosfiltfilt
import pyloudnorm as pyln
import foley as F
from kit import ROOT
from cues import K,WD
SR=48000; A=lambda *p: os.path.join(ROOT,'audio',*p)
def take(n):
    x,sr=sf.read(A('takes',n+'.wav')); return x
def shelf(x,f=2000,db=-9):
    """Take the scream out of the top end; phones exaggerate it."""
    h=hp(x,f); return x+h*(10**(db/20)-1)
def el(n):
    """ElevenLabs sound effect, trimmed to its first attack and normalised."""
    x,_=sf.read(A('sfx_el',n+'.wav')); a=np.abs(x); i=int(np.argmax(a>a.max()*.10)); return F.norm(x[max(0,i-96):])
def pit(x,semi):
    r=2**(semi/12); i=np.arange(int(len(x)/r)-1)*r; k=i.astype(int); f=i-k; return x[k]*(1-f)+x[np.minimum(k+1,len(x)-1)]*f
def cut(x,a=0,d=None,fo=.02):
    x=x[int(a*SR):None if d is None else int((a+d)*SR)].copy(); n=min(int(fo*SR),len(x)); x[-n:]*=np.linspace(1,0,n); return x
def lp(x,f): return sosfilt(butter(2,f/(SR/2),'low',output='sos'),x)
def hp(x,f): return sosfilt(butter(2,f/(SR/2),'high',output='sos'),x)
class M:
    def __init__(s): s.n=int(K.end*SR); s.y=np.zeros((s.n,2)); s.log=[]
    def put(s,x,t,db=0,x_=540,x2=None,note=''):
        """x_ (and x2 at the end) = position on the 1080 px picture."""
        a=int(round(t*SR)); 
        if a<0: x=x[-a:]; a=0
        n=min(len(x),s.n-a)
        if n<=0: return
        p=np.linspace(x_,x2 if x2 is not None else x_,n)/1080*1.5-.75; p=(np.clip(p,-.8,.8)+1)*np.pi/4; g=10**(db/20); s.y[a:a+n,0]+=x[:n]*g*np.cos(p)*1.3; s.y[a:a+n,1]+=x[:n]*g*np.sin(p)*1.3; s.log.append((round(t,3),note))
def env(n,pts):
    t=[p[0]*SR for p in pts]; return np.interp(np.arange(n),t,[10**(p[1]/20) for p in pts])
def loop(x,d,xf=.15):
    n=int(d*SR); k=int(xf*SR); y=np.zeros(n+len(x)); a=0; w=x.copy(); w[:k]*=np.linspace(0,1,k); w[-k:]*=np.linspace(1,0,k)
    while a<n: y[a:a+len(w)]+=w; a+=len(w)-k
    return y[:n]
def sfx():
    m=M(); P=m.put; N=F.norm; rip=getattr(K,'rip',.07)
    ch=np.zeros(int(1.6*SR))                                   # cabin chime: the genre, before the first word
    for a_,f_ in((0,783.99),(.26,622.25)): F.add(ch,F.modes(1.3,[f_,f_*2,f_*3.01],[1,.20,.07],[4.0,6.5,11],det=.0004,seed=int(f_),hit=.0003),a_,1)
    P(F.norm(F.room(F.lp(ch,3800),.35,.12)),0.0,-10,540,note='cabin chime')
    # 1 --- the handle gives up
    P(hp(take('rip_a')[:int(.09*SR)],500),0,-9,690,note='handle grinds'); P(F.handle_rip(),rip-.07,-13,690,560,'handle rips'); P(cut(el('rip1'),0,.34,.12),rip-.03,-6,690,560,'handle rips'); P(cut(take('bar_a'),0,.5,.2),rip,-10,680,note='metal'); P(F.thud(120,.3,.3),rip,-9,640)
    P(take('screw'),rip+.47,-15,850,900,'screw on floor')
    # 3 --- shoulder, lift, open. then the wait.
    P(take('thud_a'),K.shoulder,-3,430,note='shoulder'); P(F.thud(70,.4,.3,2),K.shoulder,-5,430); P(take('lid')[:int(.25*SR)],K.shoulder+.03,-24,300)
    P(take('thud_d'),K.push,-4,430,note='second shoulder'); P(F.thud(62,.5,.3,3),K.push,-3,430)
    P(cut(el('creak1'),0,1.0,.3),K.push,-8,430,note='door'); cr=hp(pit(take('creak_a'),2),260); P(cut(cr,0,min(len(cr)/SR,.80),.2),K.push+.06,-12,330,560,'hinge')
    for i in range(3): P(F.step(i),K.open+.22+.27*i,-17-2*i,470,440)
    P(cut(hp(take('creak_d'),260),0,.75,.2),K.close+.02,-12,560,400,'door returns'); P(take('cas_b')[:int(.12*SR)],K.close+.74,-26,300)
    cb=hp(pit(take('creak_c'),5),300); P(cut(cb,.1,.36,.03)*np.linspace(.35,1,int(.36*SR)),K.click-.37,-17,380,note='door reconsiders'); P(take('latch_b'),K.click-.012,-5,340,note='click'); P(F.latch(True),K.click-.03,-9,340)
    # 4 --- the sentence drips. in tune.
    from scenes import dot_falls
    falls,G=dot_falls(); hits=sorted((t0+(2*(1235-y)/G)**.5,x) for t0,x,y,r in falls.values()); mel=[75,79,82,84,87,84,82,79]
    for i,(h,x) in enumerate(hits):
        n=mel[i%8]; d=cut(take(('drop_a','drop_b','drop_c')[i%3]),0,.35,.1); P(pit(d,n-75+12),h-.012,-6,x,note=f'dot {i+1}'); P(F.plink(440*2**((n-69)/12),i),h-.002,-15,x)
    for i,d0 in enumerate((K.s4+.05,K.s4+.62,K.drip+.3,K.drip+1.0,K.pot+.35)):
        h=d0+(2*(1235-395)/(.8*G))**.5
        if h<K.s5-.1: P(cut(take('drop_b'),0,.4,.1),h-.012,-11,600,note='drip'); P(F.plink(311.1,40+i),h,-25,600)
    # 5 --- same handle, new job
    P(F.fit(),K.same+.61,-5,560,note='handle seats'); P(take('lock_b'),K.same+.62,-7,560); P(cut(take('rip_a'),0,.18,.05),K.same+.45,-16,700); P(F.ratchet(7,.56),K.turn,-15,600,720,'quarter turn')
    d=K.clunk-K.turn; w=loop(take('tap'),d+.02); P(w*env(len(w),[(0,-50),(.12,-24),(.6,-14),(K.over-K.turn,-13),(K.over-K.turn+.1,-5),(d,-5)]),K.turn,-3,370,note='tap')
    P(pit(cut(take('lock_a'),0,.2),3),K.over,-11,720,note='one degree more')
    P(cut(el('knock1'),0,1.1,.5),K.clunk-.002,1,560,note='PIPE'); P(F.knock(82,1),K.clunk,-7,560); P(pit(take('bar_b'),-14),K.clunk,-4,560); P(take('thud_c'),K.clunk,-6,560)
    dr=loop(take('gurg_b'),K.up-K.clunk+.5); P(dr*env(len(dr),[(0,-60),(.35,-60),(.5,-24),(K.up-K.clunk+.5,-20)]),K.clunk,-2,370,note='sputter')
    for j in range(5):
        yy=900-j*205; tt=K.clunk+((1010-yy)/2180)**(1/1.12)*(K.up+.70-K.clunk)*.72
        P(pit(F.knock(90,j),j*1.5),tt,-13,560,note='tile'); os.path.exists(A('sfx_el','tiles.wav')) or P(pit(take('cas_a'),-3+2*j),tt,-19+j,560)
    if os.path.exists(A('sfx_el','tiles.wav')): P(cut(el('tiles'),0,1.5,.4),K.clunk+.12,-7,560,note='tiles crack')
    P(cut(el('knock1'),0,.6,.3),K.up+.66,-8,300,note='reaches heater')
    # 6 --- heater
    d=K.s7-K.up-.55; h=F.heater(d); en=lambda n:env(n,[(0,-14),(K.heater-K.up,-15),(K.natural-K.up-.6,-9),(K.natural-K.up-.1,-7),(d,2)]); P(h*en(len(h)),K.up+.55,-12,330,note='heater'); q=el('heat1'); q=np.concatenate([q]*2)[int(max(0,len(q)-d*SR)):][:int(d*SR)]; P(q*en(len(q)),K.up+.55,-1,330,note='heater boils'); x=loop(take('heat'),d); P(x*env(len(x),[(0,-24),(d,-9)]),K.up+.55,-5,330)
    # 7 --- everything
    d=K.s8-K.burst; T=K.burst
    P(shelf(el('chaos1')[int(.05*SR):][:int(d*SR)]),T,-1,540,note='the house lets go'); P(F.knock(58,7),T,-4,540,note='BURST'); P(take('flush')[:int(d*SR)],T,-7,300,note='toilet has opinions'); s=F.spray(d); P(s*(.75+.25*np.sin(np.arange(len(s))/SR*19)),T,-24,150,note='shower hose'); w=loop(take('tap2'),d); P(w,T,-16,150,250); P(loop(take('gurg_a'),d),T,-13,200); P(F.heater(d,9)[::-1]*1.,T,-20,420)
    k=np.pi/13; n0=int(np.ceil((T+.12)/k)); 
    for i in range(n0,int((T+d-.05)/k)): t=i*k; P(take('thud_b')if i%2 else take('thud_a'),t,-8,575,note='door flaps')
    for i in range(int(d/.17)): P(pit(take('lid')[:int(.18*SR)],(0,3,-2,5)[i%4]),T+.10+.17*i+.02*np.sin(i*3),-19,740); 
    for i in range(int(d/.335)): P(pit(take('cas_b'),(-4,-1)[i%2]),T+.335*i,-15,720); P(F.plink(622*2**((0,3,7,12)[i%4]/12),i),T+.16+.335*i,-19,860)
    m.y[int(K.s8*SR):]*=0                                              # and then: nobody makes a sound
    # 8 --- stuck
    d=K.s9-K.s8; w=loop(take('tap'),d); P(w*env(len(w),[(0,-26),(.12,-24),(.3,-22),(d,-22)]),K.s8,-3,150,note='tap, contained'); w=lp(loop(take('gurg_a'),d),900); P(w*env(len(w),[(0,-12),(.25,-19),(.8,-23),(d,-23)]),K.s8,-2,700); P(lp(take('spl_a'),1800),K.s8+.02,-13,640,note='slosh'); P(pit(take('cas_b'),-7),K.s8+1.35,-21,720,note='pot drifts by'); P(pit(cut(take('creak_a'),0,.4,.15),9),K.need+.27,-28,480)
    m.y[int(K.s9*SR):]*=0
    # 9 --- three photographs and a bell
    for i,t in enumerate((K.ph1,K.ph2,K.ph3)): P(lp(take('shut_a'),6500),t-.055,-6,540,note='shutter'); P(F.shutter(),t-.004,-9,540)
    P(F.sent(),K.sent+.2,-14,540,note='sent')
    b=np.zeros(int(1.6*SR)); 
    for a,f in((0,783.99),(.40,622.25)): F.add(b,F.modes(1.2,[f,f*2,f*2.76,f*5.4],[1,.22,.15,.05],[4.2,6,8,16],seed=int(f),hit=.0007),a,1)
    P(F.norm(F.room(b,.4,.14))[:int((K.s10-K.bell)*SR)],K.bell,-13,540); P(cut(el('bell1'),0,min(1.9,K.s10-K.bell+.5),.4),K.bell,-5,540,note='doorbell')
    # 10 --- the same path; the sounds that are missing are the joke
    P(cut(take('latch_c'),0,.4,.1),K.aopen-.16,-20,300,note='handle, working'); P(F.steel_open(),K.aopen,-27,400)
    for i in range(3): P(F.step(9+i),K.aopen+.28+.29*i,-19-2*i,430,520)
    d=K.s11-K.awater; w=loop(take('tap'),d); far=lp(w,900); q=K.please-K.awater; e1=env(len(w),[(0,-50),(.08,-15),(.30,-17),(.62,-30),(q-.05,-33),(q+.2,-26),(d-.42,-24),(d,-60)]); P(far*e1,K.awater,-1,430,note='water, simply'); P(hp(w,900)*env(len(w),[(0,-60),(.06,-20),(.28,-25),(.55,-60),(d,-60)]),K.awater,-4,430)
    # he breathes in on screen; we do not hear it. the silence belongs to the audience
    # 11 --- the door closes. like a door.
    P(take('latch_a'),K.s11-.04,-6,150,note='CLICK'); P(F.thud(66,.5,.25,8),K.s11,-4,540); P(F.latch(True),K.s11-.02,-8,150)
    P(F.fit(),WD('send',[0,K.send+.5])[1]+.02,-15,140,note='the handle works'); P(take('lock_b'),WD('send',[0,K.send+.5])[1]+.26,-20,140)
    return m
def duck(mus,vo,depth=6.5):
    e=np.abs(vo).max(1) if vo.ndim==2 else np.abs(vo); e=sosfiltfilt(butter(1,5/(SR/2),'low',output='sos'),(e>.012).astype(float)); return mus*(10**(-depth*np.clip(e*1.15,0,1)/20))[:,None]
def limit(y,ceil_db=-1.35,look=.004,rel=.09):
    up=np.abs(resample_poly(y,4,1,axis=0)).max(1); n=len(y); pk=up[:n*4].reshape(n,4).max(1); c=10**(ceil_db/20); g=np.minimum(1,c/np.maximum(pk,1e-9)); L=int(look*SR); from scipy.ndimage import minimum_filter1d,uniform_filter1d; g=minimum_filter1d(g,2*L+1); o=np.empty(n); s=1.; r=np.exp(-1/(rel*SR))
    for i,v in enumerate(g): s=v if v<s else 1-(1-s)*r if 1-(1-s)*r<v else v; o[i]=s
    return y*uniform_filter1d(o,L)[:,None]
def main():
    fx=sfx(); mus,_=sf.read(A('music','waltz.wav')); n=fx.n; mus=mus[:n]; vp=A('voice','voice_track.wav'); vo=np.zeros((n,2))
    if os.path.exists(vp): v,_=sf.read(vp,always_2d=True); v=v.mean(1)[:n]; vo[:len(v)]=v[:,None]
    met=pyln.Meter(SR); act=vo[np.abs(vo[:,0])>.004]
    if len(act)>SR: vo*=10**((-15.5-met.integrated_loudness(act))/20)
    mu=mus*10**((-23.0-met.integrated_loudness(mus))/20); fy=fx.y*.52
    ride=np.zeros(n)                                      # the house gets louder as it loses control
    for a,b,g in((K.s4,K.s5,4),(K.s5,K.clunk,4),(K.up,K.natural,5),(K.natural,K.s7,7),(K.s7,K.s8,1.0),(K.s8,K.s9,5),(K.s9,K.bell,5),(K.aopen,K.awater,4),(K.awater,K.please,9),(K.please,K.s11-.05,6)): ride[int(a*SR):int(b*SR)]=g
    from scipy.ndimage import uniform_filter1d as uf; fy=fy*(10**(uf(ride,int(.03*SR))/20))[:,None]
    mg=np.ones(n); 
    for a,b,g in((K.burst,K.s8,1.0),(K.s11,K.end,1.25)): mg[int(a*SR):int(b*SR)]*=g
    mu=mu*mg[:,None]; y=vo+duck(mu,vo)+duck(fy,vo,3.5)
    y*=10**((-14.0-met.integrated_loudness(y))/20); y=limit(y); y*=10**((-14.0-met.integrated_loudness(y))/20); y=limit(y)
    y[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
    for nme,b in(('mix',y),('stem_fx',fy),('stem_music',mu),('stem_voice',vo)): sf.write(A(nme+'.wav'),np.clip(b,-1,1).astype('f4'),SR,subtype='PCM_24')
    json.dump(sorted(fx.log),open(A('sound_cues.json'),'w'),ensure_ascii=False,indent=0)
    tp=20*np.log10(np.abs(resample_poly(y,4,1,axis=0)).max()); print(f'LUFS {met.integrated_loudness(y):.2f}  TP {tp:.2f} dBTP  voice={"yes" if vo.any() else "NO"}')
if __name__=='__main__': main()
