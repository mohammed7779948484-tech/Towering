"""blender -b --python hero_shots.py -- SHOT [from to] ; resumable, one PNG per film frame in renders/hero/SHOT/"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from hero_scene import *
import json,time
T=json.load(open(ROOT+'/blender/timeline.json'));FPS=T['fps'];F={k:round(v*FPS) for k,v in T.items() if k not in('fps','dur')}
a=args();SHOT=a[0];SPP={'photo':36,'push':14,'neck':22,'fall':14,'rings':18,'glassplate':32,'back':14,'now':32,'nowdrip':20,'photodrip':20}.get(SHOT,16)
DBG=bool(os.environ.get('OUT'))
OUT=os.environ.get('OUT') or f'{RENDERS}/{SHOT}';os.makedirs(OUT,exist_ok=True)
reset();s=setup(1080,1920,SPP)
c=s.cycles;c.max_bounces=10;c.glossy_bounces=4;c.transmission_bounces=9;c.diffuse_bounces=2
build();build_glass();lights();cards();dress();beads()
PO=[];GL=[o for o in bpy.data.objects if o.name in('bayala','handle','goldrim','surface','wbeads')]
cam=camera((0,-.5,.2),(0,0,.1),40)
def vis(objs,v): [setattr(o,'hide_render',not v) for o in objs]
def lerp(a,b,t): return a+(b-a)*t
def mixcam(A,B,w,wl=None,roll=0,fst=None):
    """dolly in log-distance, aim and lens blended; w 0..1"""
    wl=w if wl is None else wl
    la,lb=Vector(A['loc']),Vector(B['loc']);ta,tb=Vector(A['target']),Vector(B['target']);tg=ta.lerp(tb,w);da,db=la-ta,lb-tb
    d=math.exp(lerp(math.log(da.length),math.log(db.length),w));dr=da.normalized().slerp(db.normalized(),w) if hasattr(da,'slerp') else da.lerp(db,w).normalized()
    return dict(loc=tg+dr*d,target=tg,lens=math.exp(lerp(math.log(A['lens']),math.log(B['lens']),wl)),roll=roll)
def keycam(f,fn,fstop=None,focus=None):
    """key previous/current/next so Cycles gets a true 180 degree shutter"""
    cam.animation_data_clear()
    for df in(-1,0,1):
        k=fn(f+df);aim(cam,k['loc'],k['target'],k['lens'],fstop,focus(f+df) if focus else None,k.get('roll',0))
        cam.keyframe_insert('location',frame=f+df);cam.keyframe_insert('rotation_euler',frame=f+df)
    for fc in _curves(cam): 
        for kp in fc.keyframe_points: kp.interpolation='LINEAR'
    s.frame_set(f);k=fn(f);cam.data.lens=k['lens']
def _curves(o):
    act=o.animation_data.action
    try: return list(act.fcurves)
    except Exception:
        out=[]
        for ly in act.layers:
            for st in ly.strips:
                for cb in st.channelbags: out+=list(cb.fcurves)
        return out
def mblur(on,sh=.5): s.render.use_motion_blur=on;s.render.motion_blur_shutter=sh
def ss(x): x=min(max(x,0),1);return x*x*x*(x*(6*x-15)+10)
def eio(x,p=2.2): x=min(max(x,0),1);return x**p/(x**p+(1-x)**p)
SD=Vector((.80,.62,-.52)).normalized();GR=S['gobo'].rotation_euler.copy();GL0=S['gobo'].location.copy()
def day(ph):
    """sun position within one day, ph 0..1; .5 = the hero morning angle"""
    az=(ph-.5)*1.15;el=-.25*abs(ph-.5);d=SD.copy();d.rotate(Euler((0,0,-az)));d.z+=el*-.6;d.normalize();S['sun'].rotation_euler=d.to_track_quat('-Z','Y').to_euler();p=Vector((0,.18,.26));S['gobo'].location=p-d*1.3;S['gobo'].rotation_euler=S['sun'].rotation_euler
def go(f,crop=None,tag=None):
    p=f'{OUT}/{tag or "%05d"%f}.png'
    if crop: dump(list(crop),f'{OUT}/crop.json')
    if os.path.exists(p) and not DBG: return
    t=time.time();render(p,crop);print('FRAME',SHOT,f,round(time.time()-t,1),flush=True)
def rng(a0,b0): 
    if len(a)>2 and a[1]!='-': return range(int(a[1]),int(a[2])+1)
    return range(a0,b0)
S['lime'].outputs[0].default_value=1
if SHOT in('glassplate','rings','fall','back','now','nowdrip','push','neck'):
    import glasslight;glasslight.rig(glasslight.LOOK);glasslight.clear_view()
WATER=RIM-.0003
def impact_time():
    v0=.045;d=(TIP.z+ZC*1e-3)-WATER-.0012-R0*1e-3;return (-v0+math.sqrt(v0*v0+2*G_*d))/G_
TI=impact_time()
RG=Rings(amp=.0062,w=.0040)
JT=(.046,.0116,.10)      # the bead that leaves the tip of the jet: when, how high, how fast
def splash(t):
    """crater, then a slender jet with a round tip that flares into the surface, then rings; the bead that left the jet comes back as a second, smaller set"""
    if t<=0: return None
    base=RG(t);t2=t-(JT[0]+(JT[2]+math.sqrt(JT[2]**2+2*G_*JT[1]))/G_);sec=RG(t2) if t2>0 else None
    H=0
    if .010<t<.082: x=(t-.010)/.072;H=.0112*math.sin(math.pi*min(x**.70,1))**1.10
    def jet(r):
        if H<1e-4: return 0*r
        z=np.linspace(0,H,400);q=z/H;k=min(1,H/.0045);rt=.00142*(.55+.45*k);rad=rt*np.sqrt(np.maximum(0,1-q**7))*(1-.26*q)+.0034*np.exp(-(z/.00115)**.8)*(1-q)**.5
        rad=np.minimum.accumulate(rad);return np.interp(r,rad[::-1],z[::-1],right=0)
    return lambda r:np.clip(base(r)+(.22*sec(r) if sec else 0),-.0052,.0052)*(1-.6*np.exp(-(r/.0022)**2)*(H>.002))+jet(r)
def jetbead(t,lvl):
    """lvl = water level above the basin floor"""
    q=t-JT[0]
    if q<=0: hide(1);return
    z=JT[1]+JT[2]*q-.5*G_*q*q
    if z<.0004: hide(1);return
    th=np.linspace(0,np.pi,90);R=1.12;d=R*(1+.16*math.exp(-q/.030)*math.cos(2*math.pi*q/.0062)*(1.5*np.cos(th)**2-.5));r,zz=d*np.sin(th),d*np.cos(th)
    o=put(1,r,zz,dz=(BASIN_FLOOR+lvl+z-TIP.z)*1e3);o.location=TIP
if SHOT=='photo':     # last year's picture: no glass, clean outlet, ceiling light
    vis(PO+GL,False);light_state(0);S['lime'].outputs[0].default_value=.12;aim(cam,**CAM_PHOTO,roll=math.radians(1.6));drop_state('grow',.93);go(0,tag='photo')
    go(0,tag='photo')
if SHOT=='photodrip':
    vis(PO+GL,False);light_state(0);S['lime'].outputs[0].default_value=.12;aim(cam,**CAM_PHOTO,roll=math.radians(1.6))
    x,y,_=project(TIP);W,H=s.render.resolution_x,s.render.resolution_y;cr=(x/W-.05,x/W+.05,.28,1-y/H+.02)
    n=0
    for u in np.linspace(.50,1,14): drop_state('grow',float(u));go(n,cr);n+=1
    for k in(8,15): drop_state('neck',k);go(n,cr);n+=1
    for t in(.012,.045,.078,.110,.139): drop_state('fall',t);go(n,cr);n+=1
if SHOT=='push':
    vis(PO,False);A,B=dict(CAM_PHOTO),dict(CAM_MACRO);f0,f1=F['push'],F['neck'];N=f1-f0
    fn=lambda f:mixcam(A,B,eio((f-f0)/N,2.0),eio((f-f0)/N,2.0),roll=math.radians(1.6*(1-ss((f-f0)/N*1.4))))
    random.seed(3)
    for f in rng(f0,f1):
        x=(f-f0)/(N-1);d=x*3.62            # 3.6 day cycles, ends on this morning
        ph=(d+.5-.62)%1 if d<3.62 else .5;n=0
        if x<.045: n=0
        else: n=min(1,max(0,.5-.5*math.cos(2*math.pi*min(d,3.5))) ) if d<3.5 else 1
        light_state(n**.8);day(.5+.42*math.sin(2*math.pi*(d-.0))*(1-ss((x-.78)/.22)) if x>.03 else .5)
        S['lime'].outputs[0].default_value=lerp(.12,1,ss(x));g=x>.235;vis(GL,g)
        if g: set_surface(None,min(1,max(.04,(x-.235)/.60)))
        L=2.9
        if x>.62: drop_state('grow',lerp(.50,1.0,((x-.62)/.38)**.9))
        else: drop_state('grow',[.93,.6,.75,.95,.45,.8,.98][int(d*L)%7])
        keycam(f,fn,fstop=lerp(22,20,ss(x)),focus=lambda q:(lambda d,w:d*(1+.16*w))((Vector(fn(q)['loc'])-Vector((0,0,TIP.z-.003))).length,math.sin(math.pi*min(max((q-f0)/N/.86,0),1))**2*.55));mblur(True,.5);go(f)
if SHOT=='neck':
    light_state(1);day(.5);aim(cam,**CAM_MACRO,fstop=20,focus=(Vector(CAM_MACRO['loc'])-Vector((0,0,TIP.z-.004))).length);f0,f1=F['neck'],F['pinch'];N=f1-f0;x,y,_=project(TIP);W,H=s.render.resolution_x,s.render.resolution_y
    cr=(x/W-.21,x/W+.21,1-y/H-.290,1-y/H+.02)
    drop_state('grow',1.0);go(f0,tag='plate')
    for f in rng(f0,f1): q=(f-f0)/N;drop_state('neck',17.65*(1-(1-q)**1.35)); go(f,cr)
def fallcam(f):
    f0,f1=F['pinch'],F['impact'];t=min(max((f-f0)/(f1-f0),0),1)*TI;w=(.045*t+.5*G_*t*t)/(.045*TI+.5*G_*TI*TI);w2=w**.86;k=mixcam(dict(CAM_MACRO),dict(CAM_GLASS),w2,w**1.9);return k
if SHOT=='fall':
    light_state(1);day(.5);f0,f1=F['pinch'],F['impact']
    for f in rng(f0,f1):
        cz=lambda q:(TIP.z+ZC*1e-3-.045*max(0,(q-f0)/(f1-f0)*TI)-.5*G_*max(0,(q-f0)/(f1-f0)*TI)**2)
        t=(f-f0)/(f1-f0)*TI;r,z=residual(t);put(0,r,z,cap_top=True);r,z=free_drop(t);o=put(1,r,z);o.animation_data_clear()
        for q in(f-1,f,f+1): o.location=(0,0,cz(q));o.keyframe_insert('location',frame=q)
        for fc in _curves(o):
            for kp in fc.keyframe_points: kp.interpolation='LINEAR'
        keycam(f,fallcam,fstop=lerp(20,7.5,ss((f-f0)/(f1-f0))),focus=lambda q:(Vector(fallcam(q)['loc'])-Vector((0,0,cz(q)))).length);mblur(True,.5);go(f)
GCR=(.10,.90,.40,.93)
CROWN=[(np.random.default_rng(k).uniform(.004,.0075),np.random.default_rng(k+50).uniform(0,2*math.pi),np.random.default_rng(k+90).uniform(.55,1.05),np.random.default_rng(k+130).uniform(.10,.30),np.random.default_rng(k+170).uniform(.00022,.00062)) for k in range(11)]
def crown(t,lvl):
    """the pearls a drop throws off its rim: ballistic, tiny, a few of them"""
    for k,(t0,a_,vz,vr,r_) in enumerate(CROWN):
        n_=f'pearl{k}';o=S.get(n_)
        if o is None: me=bpy.data.meshes.new(n_);revolve_mesh(me,[(r_*math.sin(q),-r_*math.cos(q)) for q in np.linspace(0,math.pi,24)],32);o=S[n_]=obj(n_,me,S['watermat'])
        q=t-t0;z=.0016+vz*q-.5*9.81*q*q;o.hide_render=not(q>0 and z>0);rr=.0042+vr*max(q,0);o.location=(rr*math.cos(a_),rr*math.sin(a_),BASIN_FLOOR+lvl+max(z,0));o.scale=(1,1,1+.35*min(1,abs(vz-9.81*q)))
def ringtime(i): # film frames after impact -> real seconds: slow motion easing back to life
    return .0052*i if i<16 else .0832+(i-16)*.0052+((i-16)**2)*.00042
if SHOT=='glassplate': light_state(1);day(.5);aim(cam,**CAM_GLASS,fstop=7.5,focus=.236);drop_state('fall',.6);hide(1);go(0,tag='plate')
if SHOT=='rings':
    light_state(1);day(.5);aim(cam,**CAM_GLASS,fstop=7.5,focus=.236)
    for i in rng(0,44): t=ringtime(i);r,z=residual(TI+t);put(0,r,z,cap_top=True);lv=set_surface(splash(t+.0015),dense=True);jetbead(t+.0015,lv);crown(t+.0015,lv);go(i,GCR)

# the way back: from the glass to exactly where last year's photo was taken from
NB=42
def backfn(f): w=eio(f/NB,2.1);return mixcam(dict(CAM_GLASS),dict(CAM_PHOTO),w,w,roll=math.radians(1.6)*ss(f/NB))
if SHOT=='back':
    light_state(1);day(.5)
    for f in rng(0,NB): drop_state('grow',.62+.13*f/NB);keycam(f,backfn,fstop=lerp(7.5,18,ss(f/NB)),focus=lambda q:lerp((Vector(backfn(q)['loc'])-Vector((0,0,.0925))).length,(Vector(backfn(q)['loc'])-Vector((.03,0,.14))).length,ss(q/NB*1.2)));mblur(True,.5);go(f)
if SHOT in('now','nowdrip'):
    light_state(1);day(.5);k=backfn(NB);aim(cam,k['loc'],k['target'],k['lens'],18,(Vector(k['loc'])-Vector((.03,0,.14))).length,k['roll']);drop_state('grow',.75)
    if SHOT=='now': go(0,tag='plate')
    else:
        x,y,_=project(TIP);x2,y2,_=project(Vector((0,0,WATER)));W,H=s.render.resolution_x,s.render.resolution_y;cr=(x/W-.12,x/W+.12,1-y2/H-.05,1-y/H+.015);n=0
        for u in np.linspace(.78,1,5): drop_state('grow',float(u));go(n,cr);n+=1
        for k2 in(6,13,17): drop_state('neck',k2);go(n,cr);n+=1
        for t in(.03,.062,.092): drop_state('fall',t);go(n,cr);n+=1
        for i in range(12): t=.008+i*.018;put(0,*residual(TI+t),cap_top=True);lv=set_surface(splash(t),dense=True);jetbead(t,lv);go(n,cr);n+=1
