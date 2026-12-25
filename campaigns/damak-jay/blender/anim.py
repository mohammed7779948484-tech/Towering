"""Pure functions of story time (seconds). No Blender state: easy to test, retime and reuse."""
import json, math, os
import bpy
from mathutils import Matrix, Vector, Euler, Quaternion
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TL=json.load(open(os.path.join(ROOT,'timeline.json'),encoding='utf8')); H=TL['hit']; FPS=TL['fps']
R=math.radians; ZT=.420
def clamp(x,a=0,b=1): return max(a,min(b,x))
def ss(x): x=clamp(x); return x*x*(3-2*x)
def ss5(x): x=clamp(x); return x*x*x*(x*(6*x-15)+10)
def eout(x,p=3): return 1-(1-clamp(x))**p
def ein(x,p=3): return clamp(x)**p
def back(x,s=1.7): x=clamp(x)-1; return x*x*((s+1)*x+s)+1
def ring(t,t0,A,w,d): dt=t-t0; return A*math.exp(-d*dt)*math.sin(w*dt) if dt>0 else 0.
def lerp(a,b,x): return a+(b-a)*x
def kf(keys,t,ease=ss):
    """scalar keys [(t,v)...]"""
    if t<=keys[0][0]: return keys[0][1]
    for (a,x),(b,y) in zip(keys,keys[1:]):
        if t<=b: return lerp(x,y,ease((t-a)/(b-a)))
    return keys[-1][1]
# --- Astra motion.mjs samplePath, ported: monotone cubic Hermite, no overshoot, rests only at the ends
def path(keys,t):
    if t<=keys[0][0]: return Vector(keys[0][1])
    if t>=keys[-1][0]: return Vector(keys[-1][1])
    j=next(i for i,k in enumerate(keys) if k[0]>=t); s,e=keys[j-1],keys[j]; dt=e[0]-s[0]; x=(t-s[0])/dt; q=x*x*(3-2*x)
    def vel(i,ax):
        if i==0 or i==len(keys)-1: return 0.
        a=keys[i][0]-keys[i-1][0]; b=keys[i+1][0]-keys[i][0]; u=(keys[i][1][ax]-keys[i-1][1][ax])/a; v=(keys[i+1][1][ax]-keys[i][1][ax])/b
        return 0. if u*v<=0 else 3*(a+b)/((a+2*b)/u+(2*a+b)/v)
    return Vector([s[1][a]+(e[1][a]-s[1][a])*q+dt*x*(1-x)*((1-x)*vel(j-1,a)-x*vel(j,a)) for a in range(len(s[1]))])
# ------------------------------------------------------------------ story clock: time brakes at the ding, drifts, releases
FZ,TH=H['freeze'],H['thaw']; TAU=.075; DRIFT=.018
def story(t):
    if t<FZ: return t
    a=min(t,TH)-FZ; s=FZ+TAU*(1-math.exp(-a/TAU))+DRIFT*a
    return s if t<TH else s+(t-TH)
# ------------------------------------------------------------------ the tower
HF=.1805; HA=.285; RH=.205
ST=[ # id, land, height, yaw, dx, tilt, gap below, impact amplitude (deg)
 ('ac1',H['ac1'],HA,3.5,.012,1.0,0,2.6),('ac2',H['ac2'],HA,-9.5,-.020,3.1,.010,2.2),('ac3',H['ac3'],HA,7.5,.024,-2.3,0,1.9),('ac4',H['ac4'],HA,-5.5,-.006,-1.5,0,1.7),('heater',H['heater'],2*RH,5.0,.0,1.3,0,3.0)]
SMALL=[(H['handle'],.25),(H['hose'],.5),(H['car'],.35)]
def lean(t): return 3.2*eout((t-H['tip'])/.30)*(t>H['tip'])+23*clamp((t-H['tip']-.22)/(FZ-H['tip']-.22))**2.2
def sway(t): s0=H['sway']; return kf([(s0,0),(s0+1.4,1.15),(s0+3.0,1.5),(H['tip'],1.9)],t)*math.sin(2*math.pi*.40*(t-s0)) if t>s0 else 0.
def fall_z(t,land,V=7.2,T=.46):
    assert V>9.8*T,'the item would rise before it falls'
    dt=clamp(land-t,0,T); return V*dt-4.9*dt*dt
def hop(t,land,A=.022): dt=t-land; return A*math.exp(-8*dt)*abs(math.sin(13*dt)) if dt>0 else 0.
def tower(t):
    """world matrices of every stacked item at time t (before the wreck)"""
    M=Matrix.Translation((0,0,ZT+HF)); out={}; t=min(t,FZ)
    for k,(n,land,h,yaw,dx,tilt,gap,amp) in enumerate(ST):
        th=tilt*eout((t-land)/.13); ph=0.
        for j,(n2,l2,_,_,_,_,_,a2) in enumerate(ST):
            if j>=k: sg=1 if (j+k)%2 else -1; th+=ring(t,l2,a2*sg*(.55 if k==0 else .85),12.5-1.1*j,4.6); ph+=ring(t,l2,a2*.35,10.2-.8*j,4.2)
        for l2,a in SMALL: th+=ring(t,l2,a*(1 if k%2 else -1),11,4.5)
        if t>H['sway']: th+=(1 if k==0 else .34)*sway(t-.055*k)
        th+=lean(t)*(1 if k==0 else .10+.05*k)
        lift=hop(t,land); M=M@Matrix.Translation((0,0,gap))@Matrix.Rotation(R(th),4,'Y')@Matrix.Rotation(R(ph),4,'X')
        P=M@Matrix.Translation((dx,0,lift))@Matrix.Rotation(R(yaw),4,'Z')
        if t<land: P=Matrix.Translation((0,0,fall_z(t,land)))@P@Matrix.Rotation(R(5*(land-t)/.46*(-1)**k),4,'Y')
        out[n]=P; M=M@Matrix.Translation((0,0,h))
    return out
def on_ac1(t,which):
    A=tower(t)['ac1']; t=min(t,FZ)
    if which=='handle':
        l=H['handle']; dt=t-l; L=Matrix.Translation((-.245,-.025,HA+.001+hop(t,l,.075)))@Matrix.Rotation(R(74+ring(t,l,14,9,5)),4,'Z')@Matrix.Rotation(R(ring(t,l,13,19,7)),4,'X')
        if dt<0: L=Matrix.Translation((0,0,fall_z(t,l,6)))@L@Matrix.Rotation(R(-560*dt),4,'X')@Matrix.Rotation(R(120*dt),4,'Z')
    else:
        l=H['hose']; dt=t-l; L=Matrix.Translation((.10,0,HA+.0005+hop(t,l,.03)))
        if dt<0: L=Matrix.Translation((0,0,fall_z(t,l,6)))@L@Matrix.Rotation(R(-50*dt),4,'Y')
    return A@L
CS=1.6; PHD=.47
def car_roll(t): u=max(0,t-H['tip']-.02); return .75*u*u+.035*ss((t-H['car']-.10)/.30)
def car(t):
    P=tower(t)['heater']; t=min(t,FZ); l=H['car']; x=-.10+car_roll(t)
    M=P@Matrix.Translation((x,0,2*RH+hop(t,l,.018)))
    if t<l: M=Matrix.Translation((0,0,fall_z(t,l,5.2,.50)))@M@Matrix.Rotation(R(-8*(l-t)/.6),4,'Y')
    return M
def car_wheel(t): return car_roll(t)/(.0135*CS)
# ------------------------------------------------------------------ the wreck: composed for the reveal camera, reached by a ballistic arc
def pose(x,y,z,rx,ry,rz): return Matrix.Translation((x,y,z))@Euler((R(rx),R(ry),R(rz)),'XYZ').to_matrix().to_4x4()
WRECK={ # frozen pose, drift (m/s), spin deg/s, exit direction. Everything trends down and to one side: a fall, caught
 'heater':(pose(-.67,.38,2.33,12,-33,22),(-.020,0,.002),(2.0,-1.2,.8),(-2.2,-.6,2.0)),
 'ac4':(pose(.80,.15,1.90,-22,52,-20),(.012,0,-.007),(-1.6,2.0,1.0),(2.6,-.4,1.4)),
 'ac3':(pose(.93,.60,.88,18,33,18),(.010,0,-.006),(1.6,1.6,-1.2),(2.8,.2,-.6)),
 'ac2':(pose(-.86,.45,.93,-20,-37,-24),(-.010,0,-.005),(-1.4,-1.8,1.4),(-2.8,.1,-.3)),
 'ac1':(pose(-.02,.85,.62,26,-10,-10),(0,-.004,-.005),(1.6,.8,-1.0),(.3,.4,-2.6)),
 'handle':(pose(-.50,-.50,1.24,64,24,38),(-.006,.004,-.003),(5,3,-4),(-.8,-2.6,.2)),
 'hose':(pose(.34,-.35,1.10,16,-14,58),(.006,0,-.004),(-2,3,2),(2.4,-1.2,.6)),
 'faucet':(pose(.26,-.30,.84,-20,18,-52),(0,-.003,-.004),(2.6,-2.2,3),(.30,-2.9,1.1)),
 'car':(pose(-.02,.10,1.03,10,-13,-34),(.002,0,-.004),(2.5,-3.5,4),(.9,-1.8,-2.0)),
 'phone':(pose(-.592,-2.440,1.520,88,-4,-6),(-.004,0,-.002),(-.8,1.0,.7),(-1.8,-1.0,-.8)),
 'finjan0':(pose(.30,-.95,.86,48,28,10),(.004,0,-.004),(6,-5,3),(2.2,-.8,-1)),
 'finjan1':(pose(-.70,-.20,1.18,-60,30,0),(-.004,0,-.004),(-5,4,4),(-2.2,-.4,.6))}
def wreck(t,name,base):
    """base(t)->matrix on the tower. Blends into the frozen layout, brakes with the world clock, then leaves for home"""
    t0=H['fall']
    if t<=t0: return base(t)
    W1=1/(1+1.9*TAU/(FZ-t0)); s=clamp((t-t0)/(FZ-t0)); w=W1*s**1.9
    if t>FZ: w=1-(1-W1)*math.exp(-(t-FZ)/TAU)
    A=base(min(t,FZ)); F,dr,sp,ex=WRECK[name]; a=max(0,min(t,TH)-FZ)
    if name=='phone' and t>FZ: F=Matrix.Translation((-.62*ss5((t-FZ-1.18)/.80),0,-.05*ss5((t-FZ-1.18)/.80)))@F  # says its line, then clears the wall before the shadows meet
    B=Matrix.Translation(Vector(dr)*a*1.0)@F@Euler([R(q*a) for q in sp],'XYZ').to_matrix().to_4x4()
    la,qa,_=A.decompose(); lb,qb,_=B.decompose()
    if qa.dot(qb)<0: qb=-qb
    p=la.lerp(lb,w)+Vector((0,-.06,.07))*4*w*(1-w); q=qa.slerp(qb,clamp(w))
    M=Matrix.Translation(p)@q.to_matrix().to_4x4()
    if name=='phone' and t>FZ:  # the one thing that still speaks: it hangs in front of the lens, says its line, slides off
        e,g,ln,fo,fs,ro=hero_cam(t); fw=(g-e).normalized(); rt=fw.cross(Vector((0,0,1))).normalized(); up=rt.cross(fw); u=t-FZ; X=-.42*ss5((u-1.22)/.62); ps=e+fw*PHD+rt*(X+.006*math.sin(u*1.3))+up*(.012-.010*u)
        Rm=Matrix((rt,up,-fw)).transposed().to_4x4(); Q=Matrix.Translation(ps)@Rm@Euler((R(-7+3*u),R(-9+7*u),R(-5+2.5*u)),'XYZ').to_matrix().to_4x4(); k=ss((u+.02)/.34); l1,q1,_=M.decompose(); l2,q2,_=Q.decompose()
        if q1.dot(q2)<0: q2=-q2
        M=Matrix.Translation(l1.lerp(l2,k))@q1.slerp(q2,k).to_matrix().to_4x4()
    if t>TH:
        k=t-TH; e=Vector(ex); M=Matrix.Translation(e*(.5*k+13*k*k*(1+3*k)))@M@Euler([R(z*60*k*k) for z in sp],'XYZ').to_matrix().to_4x4()
    return M
# ------------------------------------------------------------------ hero camera (one take, 0 -> 31.93 s)
_f=H['focus']; _p=H['pop']; _E=TL['cuts'][0]['to']
C=[ # t, eye, target, lens, focus distance (None = to target), fstop
 (0.00,(-.020,-.385,.520),(-.081,-.113,.517),60,.272,3.2),
 (H['drip1']-.13,(-.022,-.384,.518),(-.081,-.113,.515),60,.271,3.2),
 (H['drip1']+.09,(-.020,-.408,.514),(-.080,-.113,.500),59,.293,3.2),
 (H['drip1']+.34,(-.002,-.462,.508),(-.077,-.100,.508),56,.350,2.8),
 (1.30,(.050,-.670,.500),(-.076,-.020,.553),46,.650,2.6),
 (2.05,(.018,-.622,.492),(-.074,-.020,.556),46,.600,2.6),
 (H['ac1']-.14,(.010,-.622,.486),(-.050,-.035,.585),47,.600,2.4),
 (H['ac1']+.07,(.060,-.720,.500),(-.014,-.030,.625),46,.72,2.4),
 (H['ac1']+.80,(.260,-2.10,.900),(.000,.000,.700),37,None,2.8),
 (H['handle']-1.35,(.080,-1.85,1.180),(-.060,.000,.780),37,None,2.8),
 (H['handle']-.12,(-.285,-1.00,1.400),(-.215,-.02,.900),41,None,2.6),
 (H['hose']-.10,(.130,-1.24,1.260),(.045,-.05,.800),38,None,2.6),
 (H['hose']+1.15,(.060,-2.40,1.080),(.000,.000,.900),37,None,2.8),
 (H['ac2']-1.10,(.000,-3.10,1.060),(.000,.000,1.020),37,None,2.8),
 (H['heater']+.42,(.000,-3.08,1.060),(.000,.000,1.020),37,None,2.8),
 (H['sway']+2.35,(.520,-1.62,.560),(-.010,.000,1.310),29,None,3.2),
 (H['sway']+3.15,(.560,-1.52,.900),(.000,.000,1.480),31,None,3.0),
 (H['car']-1.10,(.360,-1.06,2.400),(-.040,.000,2.190),38,None,2.6),
 (H['tip']+.06,(.300,-1.02,2.380),(-.010,.000,2.195),38,None,2.6),
 (FZ-.10,(-.300,-3.00,1.800),(.050,.200,1.480),34,None,3.6),
 (FZ+.55,(-.700,-2.95,1.550),(.030,.600,1.600),35,.54,4.0),
 (FZ+1.25,(-.800,-2.92,1.330),(.020,1.20,1.650),36,1.60,4.5),
 (_f-1.10,(-.740,-2.86,1.230),(.010,2.40,1.720),36.5,4.2,4.0),
 (_f+.15,(-.340,-2.76,1.240),(.000,3.20,1.760),37,4.6,4.0),
 (_p-1.30,(.300,-2.58,1.330),(.000,3.20,1.770),37,4.4,4.0),
 (_p+.45,(.520,-2.42,1.390),(.000,3.20,1.780),37,4.4,4.0),
 (_E,(.460,-2.16,1.400),(.000,3.20,1.780),37,4.2,4.0)]
SHAKE=[(H['ac1'],.011,1.5),(H['handle'],.0015,.2),(H['ac2'],.012,.9),(H['ac3'],.013,.9),(H['ac4'],.015,1.0),(H['heater'],.030,1.7),(H['pop'],.006,.35)]
def hero_cam(t):
    e=path([(k[0],k[1]) for k in C],t); g=path([(k[0],k[2]) for k in C],t); l=path([(k[0],(k[3],k[5])) for k in C],t)
    fk=[(k[0],k[4] if k[4] else (Vector(k[2])-Vector(k[1])).length) for k in C]; f=path([(a,(b,0.)) for a,b in fk],t)[0]
    roll=0.
    for i,(h,a,r) in enumerate(SHAKE):
        near=clamp((e-Vector((0,0,1.2))).length/2.6,.22,1); e=e+Vector((ring(t,h,a*.5*near,47,8.5),0,ring(t,h,a*near,58,8))); g=g+Vector((0,0,ring(t,h,a*.6*near,41,8))); roll+=ring(t,h,r*.4*near,39,8.5)*(1 if i%2 else -1)
    hh=Vector((math.sin(t*1.31)*.0022+math.sin(t*2.17+1)*.0011,0,math.sin(t*1.07+2)*.0018))*clamp((e-g).length/2.5,.15,1) # breathing
    q=ss((t-FZ)/.28)*(1-ss((t-FZ-1.20)/.50)); f=f*(1-q)+PHD*q
    roll+=kf([(H['tip']-.4,0),(H['tip']+.25,-1.2),(FZ+.1,-4.2),(FZ+2.0,-2.6),(H['focus']-.05,0)],t)
    return e+hh,g,l[0],f,l[1],roll
DRIPS=TL['drips']
