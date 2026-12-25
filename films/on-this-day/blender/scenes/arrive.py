"""Shot ARRIVE, one take: house number 249 -> the sagging lever straightens -> the door opens -> the hand spray sits back -> the tap stops.
blender -b --python arrive.py -- [from to]   frames are local to the shot, output <renders>/arrive/00000.png"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import hero_scene as HS,time
from hero_plaque import plaque
FX=json.load(open(ROOT+'/comp/data/fix.json'));a=args();N=FX['last']+1;A,B=(int(a[0]),int(a[1])) if len(a)>1 else (0,N-1);ST=int(a[2]) if len(a)>2 else 1
OUT=os.environ.get('OUT') or RENDERS+'/arrive';os.makedirs(OUT,exist_ok=True)
reset();s=setup(1080,1920,16);c=s.cycles;s.render.use_persistent_data=False;c.max_bounces=9;c.glossy_bounces=4;c.transmission_bounces=8;c.diffuse_bounces=3
XP,ZP=.42,1.52            # the plate
DX0,DX1,DH=-.95,-.02,2.13 # the door opening
FIX_L,OPEN,FIX_S,FIX_T=(FX[k] for k in('lever','open','spray','tap'))      # shared with the type layer and the sound
# ---- outside
random.seed(12);mats=[stone_block('sb','#B99C74','#CDB48E','#DFCBA9')];bw,bh=.40,.20
def blk(x0,x1,z): 
    if x1-x0>.03: box('b',(x1-x0-.004,.03,bh-.004),((x0+x1)/2,.015+random.uniform(-.0012,.0012),z),mats[0],bevel=.0028,seg=2)
for j in range(-1,16):
    z=j*bh+.10-.08;x=-2.8+(bw/2 if j%2 else 0)
    while x<2.6:
        if z-bh/2<DH+.12 and x+bw>DX0-.11 and x<DX1+.11: blk(x,min(x+bw,DX0-.11),z);blk(max(x,DX1+.11),x+bw,z)
        else: blk(x,x+bw,z)
        x+=bw
box('backing',(2.2,.24,3.4),(-2.15,.15,1.6),setp(mat('core'),base=(.36,.30,.23),rough=1),bevel=0);box('backing2',(2.7,.24,3.4),(DX1+.10+1.35,.15,1.6),bpy.data.materials['core'],bevel=0);box('backing3',(1.3,.24,1.2),((DX0+DX1)/2,.15,DH+.12+.6),bpy.data.materials['core'],bevel=0)
tr=stone_block('trim','#CDBA9A','#DCCBAC','#EADDC4')
for x in(DX0-.055,DX1+.055): box('jamb',(.11,.075,DH+.11),(x,.0125,(DH+.11)/2),tr,bevel=.004)
box('lintel',(DX1-DX0+.22,.085,.13),((DX0+DX1)/2,.008,DH+.065),tr,bevel=.004);box('step',(1.5,.5,.05),((DX0+DX1)/2,-.22,-.026),tr,bevel=.006);box('street',(8,5,.02),(0,-2.7,-.062),tex_mat('st','rough_plaster_03',scale=.7,sat=.3,val=.8),bevel=0)
# jamb returns inside the opening
wd=tex_mat('walnut','walnut_veneer',scale=.9,rough_mul=.7,nor=.35,val=.58,sat=.95,coat=.3)
for x,w in((DX0-.0,.03),(DX1+.0,.03)): box('ret',(w,.27,DH),(x,.165,DH/2),wd,bevel=.002)
box('rett',(DX1-DX0,.27,.03),((DX0+DX1)/2,.165,DH),wd,bevel=.002)
F=ROOT+'/assets/fonts';nv=setp(mat('enamel'),base=srgb('#12335A'),rough=.11,coat=1.,coat_rough=.03);noise_rough(nv,.08,.18,8,bump=.10,bscale=30,bdist=.0010);wt=setp(mat('wh'),base=(.88,.87,.83),rough=.16,coat=.8,coat_rough=.05);brs=chrome('brs',.16,.28,(.74,.55,.30))
Q=plaque(nv,wt,brs,F);P=Q.parent;P.location=(XP,-.004,ZP+.0)
for o in [Q]+list(Q.children_recursive): o.hide_render=True      # the small plate waits for the end: payment comes after the work
# doorbell: brass push under the plate
revolve('bell',[(0,0),(.030,0),(.032,.0015),(.032,.0045),(.029,.0065),(.0165,.0068),(.0160,.0058),(0,.0058)],brs,96,loc=(XP,0,ZP-.285),rot=(math.radians(90),0,0),bevel=.0005);bb=revolve('push',[(0,0),(.0135,0),(.0140,.001),(.0135,.0035),(0,.0048)],setp(mat('ivory'),base=(.86,.82,.72),rough=.25,coat=.5),64,loc=(XP,-.0058,ZP-.285),rot=(math.radians(90),0,0))
# ---- the door
hinge=empty('hinge',(DX0+.004,.055,0));L=DX1-DX0-.010
with group('leaf',(0,0,0),parent=hinge) as leaf:
    box('dl',(L,.045,DH-.008),(L/2,0,DH/2),wd,bevel=.002)
    for i in range(1,6): box('gr',(.004,.004,DH-.24),(L*i/6-.02,-.0222,DH/2),setp(mat('groove'),base=(.05,.03,.02),rough=.9),bevel=0)
    E=lever(leaf,(L-.065,-.0225,1.03),chrome('sat',.18,.28,(.72,.66,.56)))
# ---- inside
with group('room'):
    pl=tex_mat('plas','white_plaster_02',scale=1.2,nor=.5,sat=.5,val=1.0,tint=(.98,.95,.90)) if os.path.exists(AS+'/tex/white_plaster_02_Rough.jpg') else tex_mat('plas','beige_wall_001',scale=.8,nor=.6,sat=.25,val=1.5)
    box('wl',(.1,2.4,2.7),(-1.56,1.49,1.35),pl,bevel=0);box('wr',(.1,2.4,2.7),(.80,1.49,1.35),pl,bevel=0);box('wb',(2.6,.1,2.7),(-.38,2.665,1.35),pl,bevel=0);box('ce',(2.6,2.5,.1),(-.38,1.5,2.70),setp(mat('ceil'),base=(.86,.84,.80),rough=.9),bevel=0)
    box('fl',(2.6,2.5,.04),(-.38,1.5,-.02),tex_mat('flr','marble_01',scale=.6,rough_mul=.5,sat=.5,val=1.1),bevel=0);box('inner',(2.6,.02,2.7),(DX1+.04+1.3,.30,1.35),pl,bevel=0)
    box('vanity',(1.46,.46,.62),(-.46,2.33,.50),wd,bevel=.004);[box('vg',(.005,.004,.60),(-.46+q,2.0985,.50),bpy.data.materials['groove'],bevel=0) for q in(-.36,0,.36)]
    # the low partition that carries the hand spray
    box('part',(.68,.10,1.50),(.44,1.41,.75),pl,bevel=.003);box('cap',(.72,.14,.03),(.44,1.41,1.515),HS.limestone(),bevel=.003)
OX,OY,OZ=-.42,2.415,.86
with group('sp',(.262,1.352,1.02)) as SPR: tiles(('#93A79B','#A5B7AB','#BCC9BF'),-.16,.52,-.98,.46,y=.004,tw=.044,th=.132,stagger=True,seed=7,grout='#D8D8CF',name='sage');sh=Shattaf(chrome('sch',.03,.10),SPR);sh.pose(0)
with group('hero',(OX,OY,OZ)) as HERO: HS.build();HS.build_glass();HS.dress();HS.drop_state('grow',.5);HS.drop_state('fall',.01);HS.S['lime'].outputs[0].default_value=1
for o in bpy.data.objects:
    if o.name.split('.')[0] in('bayala','handle','goldrim','surface'): o.hide_render=True      # nobody needs the glass any more
for o in list(bpy.data.objects):      # the counter is built for a camera in front of it; here it is a real vanity
    if o.name.startswith('counter_front'): bpy.data.objects.remove(o)
# the grip ring of the outlet has notches, so the turn can be seen
_ae=bpy.data.objects['aerator'];_nt=setp(mat('notch'),base=(.012,.012,.014),rough=.5)
for _k in range(6): _q=2*math.pi*_k/6;_b=box('notch',(.0046,.0014,.0076),(0,0,0),_nt,bevel=.0004);_b.parent=_ae;_b.matrix_parent_inverse=Matrix();_b.location=(.0127*math.cos(_q),.0127*math.sin(_q),.0052);_b.rotation_euler=(0,0,_q+math.pi/2)
# chrome and water are drawn by their edges: two dark flags beside the outlet, seen only in reflections and refractions
_dk=setp(mat('rimcard'),base=(.02,.018,.016),rough=1);_fl=json.loads(os.environ.get('FLAG','{}'))
for _s in(-1,1):
    _o=box('rim',(.002,_fl.get('w',.10),.18),(OX+_s*_fl.get('x',.07),OY+_fl.get('y',.045),OZ+.14),_dk,bevel=0)
    for _v in('camera','diffuse','shadow','volume_scatter'): setattr(_o,'visible_'+_v,False)
# ---- light: street morning outside, a window on the left inside
world('small_empty_room_3',.38,rot=1.0,tint=(.84,.90,.99));area('sky',(1.7,-2.0,3.0),(.3,0,1.3),1.9,30,(.80,.90,1))
su,root,brc=sun_gobo((XP-.12,0,ZP-.05),(.62,.70,-.55),0,0,54,7.5,(1,.84,.62),mull=False,scale=2.3,seed=21)
area('win',(-1.42,1.25,1.75),(.2,1.9,.95),.75,74,(1,.95,.86),sy=1.1);area('ceilw',(-.35,1.9,2.55),(-.35,2.2,.9),.5,17,(1,.88,.72));area('corner',(.45,2.2,2.5),(.3,2.3,1),.5,7,(1,.90,.78));area('front',(-.45,.45,2.3),(-.1,2.2,.8),.6,20,(.95,.97,1))
# ---- camera
H=(DX0+.004+L-.065-.060,-.07,1.03);T0=(OX,OY,OZ);v=lambda x,y,z:(OX+x,OY+y,OZ+z)
K=[(0,(XP,-.500,ZP+.002),(XP,0,ZP+.002),45,None,9),(17,(XP-.006,-.560,ZP-.004),(XP-.004,0,ZP-.004),45,None,9),(37,(XP-.10,-.80,ZP-.08),(XP-.17,0,ZP-.13),45,None,8),
   (57,(.02,-.60,1.17),(H[0]+.03,-.03,1.06),50,H,5.6),(71,(-.09,-.50,1.10),(H[0]+.005,-.03,1.035),52,H,5),(81,(-.13,-.49,1.10),(H[0]-.01,-.03,1.03),50,H,5),
   (93,(-.33,-.22,1.15),(-.14,1.2,1.06),42,(.2,1.3,1.02),5.6),(106,(-.34,.42,1.12),(.19,1.33,1.03),56,(.24,1.30,1.03),4.5),(119,(-.36,.68,1.12),(.14,1.4,1.03),57,(.24,1.30,1.03),4.5),
   (130,v(.0,-.46,.215),v(.040,0,.146),42,v(0,0,.15),5.6),(139,v(.004,-.112,.153),v(.0085,0,.1400),42,v(0,-.010,.15),9),(165,v(.003,-.100,.152),v(.0070,0,.1405),42,v(0,-.010,.15),9),(172,v(.0,-.40,1.75),v(.03,0,1.82),40,v(0,.1,1.8),8)]
TK=Take(K,sigma=3.6);cam=camera((0,-1,1),(0,0,1),45)
def state(f):
    q=(f-FIX_L)/30;sag=math.radians(-31);w=math.radians(3.0)*math.exp(-max(f-48,0)/7)*math.sin((f-48)*1.15) if 48<f<FIX_L else 0;k=spring(q,4.2,.26)
    dip=ease((f-OPEN)/4)*(1-ease((f-OPEN-9)/8));E.rotation_euler=(0,sag*(1-k)+w-math.radians(16)*dip,0)
    hinge.rotation_euler=(0,0,math.radians(104)*ss5((f-OPEN-2)/21))
    sh.pose(spring((f-FIX_S)/30,3.2,.38),(f+5)%13 if f<FIX_S-1 else 99)
    # the tap: one last drip, the outlet turns tight in two strokes, nothing more comes
    ae=bpy.data.objects['aerator'];ae.rotation_euler=(0,0,-math.radians(84)*ease((f-FIX_T)/5)-math.radians(78)*ease((f-FIX_T-7)/4.5)+math.radians(5)*math.exp(-max(0,f-FIX_T-11)/1.6)*(f>=FIX_T+11));g=FIX_T-6
    if f<g-6: HS.drop_state('grow',.70+.2*math.sin(f*.2));HS.hide(1)
    elif f<g: HS.drop_state('grow',.85+.15*(f-g+6)/6)
    elif f<g+3: HS.drop_state('neck',[6,12,17.2][f-g])
    elif f<g+8: HS.drop_state('fall',(f-g-2)*.0215)
    else: HS.drop_state('fall',.6);HS.hide(1);u_=max(0,f-g-8);t_=f-FIX_T-11;HS.drop_state('grow',max(.03,.44+.10*math.exp(-u_/4)*math.cos(u_*1.5) if t_<0 else .44*(1-ease(t_/3)) if t_<3 else .03+.05*math.exp(-(t_-3)/2)));HS.hide(1)
    if f>FIX_T+14: HS.drop_obj(0).hide_render=True
    else: HS.drop_obj(0).hide_render=False
    t=2*math.pi*f/96;brc.rotation_euler=(0,0,.036*math.sin(t)+.018*math.sin(2*t+1));brc.location=(.022*math.sin(t+.6),.015*math.sin(2*t),0)
def pts(f):
    """what the type layer needs to know: corners of the plate on this frame"""
    bpy.context.view_layer.update();W_,H_=s.render.resolution_x,s.render.resolution_y;q=[project(P.matrix_world@Vector((sx*.1875,sy*.135,.012))) for sx,sy in((-1,1),(1,1),(1,-1),(-1,-1))];return [[x/W_,y/H_] for x,y,_ in q]
PJ=f'{OUT}/plate.json';PL=load(PJ)
if len(PL)<60:
    for f in range(60): TK.put(cam,f);PL[str(f)]=pts(f)
    dump(PL,PJ)
for f in range(A,B+1,ST):
    p=f'{OUT}/{f:05d}.png'
    if os.path.exists(p) and not os.environ.get('OUT'): continue
    t0=time.time();state(f)
    for o,fn in((E,1),(hinge,1)):       # true shutter on the things that swing
        o.animation_data_clear()
        for d in(-1,0,1): state(f+d);o.keyframe_insert('rotation_euler',frame=f+d)
        linear(o)
    state(f);TK.put(cam,f)
    render(p);print('FRAME arrive',f,round(time.time()-t0,1),flush=True)
