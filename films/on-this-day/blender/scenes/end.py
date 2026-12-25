"""END: the same corner put right. Silence on the tap (loop A) -> the camera lifts and the offer is already hanging on the wall (crane) -> hold (loop B). The small plate drops onto its hooks after the camera lands.
blender -b --python end.py -- a|crane|b|hang [from to]"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import hero_scene as HS
HS.ROWS=33
from kit import *
from hero_plaque import plaque
import glasslight,time
a=args();MODE=a[0];OUT=os.environ.get('OUT') or RENDERS+'/end';os.makedirs(OUT,exist_ok=True)
reset();s=setup(1080,1920,18);c=s.cycles;c.max_bounces=9;c.glossy_bounces=4;c.transmission_bounces=9;c.diffuse_bounces=2
HS.build();HS.build_glass();HS.lights();HS.cards();HS.dress();HS.light_state(1);S=HS.S;ww=area('wallwash',(-.75,-1.1,1.95),(.10,.18,1.25),.6,17,(1,.94,.86));ww.visible_glossy=False;S['sun'].data.energy=11;S['lime'].outputs[0].default_value=0
VX=Vector((.243,-.012,-HS.BASIN_FLOOR));GL=[o for o in bpy.data.objects if o.name in('bayala','handle','goldrim','surface')];old=set(bpy.data.objects)
from mint import mint
mint()
for o in list(bpy.data.objects):
    if (o in GL or o not in old) and o.parent is None: o.matrix_world=Matrix.Translation(VX)@o.matrix_world
glasslight.rig(dict(glasslight.LOOK,w=.13,z=(0.,.20)))
for o in bpy.data.objects:
    if o.name.split('.')[0] in('surround','side','joints','t','floorcard') and o.visible_transmission and not o.visible_camera: o.location+=Vector((VX.x,VX.y+.045,0))
# on the wall: the logo sign (blank enamel; the official file is laid on in comp, untouched), the price plate, the plate that hangs from it
WY=.1845-.0085;XC=.093;brs=chrome('brs',.16,.28,(.74,.55,.30))
PLW,PLH=.430,.229;SX,SZ=XC,1.657
en_=setp(mat('signenamel'),base=(.90,.885,.85),rough=.10,coat=.9,coat_rough=.03);noise_rough(en_,.07,.14,9,bump=.05,bscale=26,bdist=.0008);box('sign',(PLW,.0045,PLH),(SX,WY,SZ),en_,bevel=.0021,seg=5)
for q in(-1,1): revolve('screw',[(0,.0016),(.0022,.0019),(.0037,.0010),(.0040,0),(0,0)],brs,40,loc=(SX+q*(PLW/2-.0092),WY-.0022,SZ),rot=(math.radians(90),0,0),bevel=.0002)
nv=setp(mat('enamel'),base=srgb('#12335A'),rough=.11,coat=1.,coat_rough=.10);noise_rough(nv,.08,.18,8,bump=.10,bscale=30,bdist=.0010)
KP=1.9;Q=plaque(nv,None,brs,None);P=Q.parent;P.scale=(KP,)*3;P.location=(XC,WY-.004,1.262);P.rotation_euler=(math.radians(87.6),0,0);y1=Q.location[1];PQ=[Q]+list(Q.children_recursive);QT=math.radians(float(os.environ.get('QT','-7')));Q.rotation_euler[0]=QT      # hangs a touch off the wall so the window does not reflect across its words
# the street window as the enamel sees it: a soft slanted sheen on the plates only, nothing else in the room gets it
_c=bpy.data.collections.new('enamel');bpy.context.scene.collection.children.link(_c)
for o in [P]+list(P.children_recursive): _c.objects.link(o) if o.type=='MESH' and o not in PQ else None      # the small plate stays clean: its words matter more than its gloss
_e=json.loads(os.environ.get('SHEEN','{}'));shn=area('sheen',tuple(_e.get('l',(1.22,-1.5,3.25))),tuple(_e.get('t',(XC,WY,1.30))),_e.get('sx',.30),_e.get('e',1.9),(.78,.88,1),sy=_e.get('sy',1.9));shn.rotation_euler.rotate_axis('Z',math.radians(_e.get('r',-30)));shn.light_linking.receiver_collection=_c;shn.visible_diffuse=False;shn.visible_camera=False
CAM_A=((.075,-.66,.215),(.105,0,.170),39,.284);CAM_B=((XC,-1.063,.50),(XC,0,.50),35.5,.3106)
cam=camera(CAM_A[0],CAM_A[1],39,1.6,.65)
def pose(w):
    L=lambda i:Vector(CAM_A[i]).lerp(Vector(CAM_B[i]),w);aim(cam,L(0),L(1),lerp(CAM_A[2],CAM_B[2],w),lerp(1.6,5.6,w),lerp(.650,1.20,w));cam.data.shift_y=lerp(CAM_A[3],CAM_B[3],w)
HS.drop_state('fall',.6);HS.drop_obj(0).hide_render=True;HS.hide(1);SWAY=128
def sway(f):
    t=2*math.pi*f/SWAY
    for o in S['gobo'].children:
        if o.name.startswith('leaf'):
          _o=(0,0,0);o.location=(_o[0]+.030*math.sin(t+.6),_o[1]+.016*math.sin(2*t),_o[2])
def corners(tag):
    bpy.context.view_layer.update();W_,H_=s.render.resolution_x,s.render.resolution_y;q=[project(Vector((SX+i*PLW/2,WY-.0023,SZ+j*PLH/2))) for i,j in((-1,1),(1,1),(1,-1),(-1,-1))];pl=[project(P.matrix_world@Vector((i*.1875,j*.135,.012))) for i,j in((-1,1),(1,1),(1,-1),(-1,-1))];j=f'{OUT}/sign.json';d=load(j);d[tag]=dict(sign=[[x/W_,y/H_] for x,y,_ in q],plate=[[x/W_,y/H_] for x,y,_ in pl]);dump(d,j)
def go(tag,crop=None):
    p=f'{OUT}/{tag}.png'
    if tag[0] in 'act' or tag=='b000': corners(tag)
    if crop: dump(list(crop),f'{OUT}/crop.json')
    if os.path.exists(p) and not os.environ.get('OUT'): return
    t=time.time();render(p,crop);print('FRAME end',tag,round(time.time()-t,1),flush=True)
small=lambda v:[setattr(o,'hide_render',not v) for o in PQ]
rng=lambda n0,n1,st=1:range(int(a[1]),int(a[2])+1) if len(a)>2 else range(n0,n1,st)
def hang(t,g=9.81,h0=.070,w=12.7):
    """slides out from behind the big plate, the hooks catch it, it swings off the wall and taps back"""
    tc=math.sqrt(2*h0/g)
    if t<tc: return h0-.5*g*t*t,0.
    q=t-tc;v=.25*g*tc;b=2*v/g;y=0.
    for _ in range(3):
        if q<b: y=v*q-.5*g*q*q;break
        q-=b;v*=.3;b*=.3
    q=t-tc;A=math.radians(14);T=math.pi/w;n=int(q/T);return y,-A*.36**n*math.sin(w*(q-n*T))
if MODE=='a': small(False);pose(0);[(sway(f),go('a%03d'%f)) for f in range(0,SWAY,16)]
if MODE=='crane':       # 30 frames; the leaves carry on
    small(False)
    for f in rng(0,30):
        w=lambda q:ss5(min(max(q/29,0),1));sway(f+int(os.environ.get('SW0','87')));cam.animation_data_clear()
        for d in(-1,0,1): pose(w(f+d));cam.keyframe_insert('location',frame=f+d);cam.keyframe_insert('rotation_euler',frame=f+d)
        linear(cam);s.frame_set(f);pose(w(f));s.render.use_motion_blur=True;go('c%03d'%f)
def cropb(): bpy.context.view_layer.update();x0,y0,_=project(P.matrix_world@Vector((-.155,-.130,0)));x1,y1_,_=project(P.matrix_world@Vector((.222,-.285,0)));W_,H_=s.render.resolution_x,s.render.resolution_y;return (x0/W_,x1/W_,1-y1_/H_,1-y0/H_)
if MODE=='b':
    pose(1);[(small(True),sway(f),go('b%03d'%f)) for f in range(0,SWAY,16)];small(False);[(sway(f),go('n%03d'%f,cropb())) for f in range(0,SWAY,16)]
if MODE=='hang':
    pose(1);small(True)
    for k in rng(0,30): y,g_=hang(k/30) if k<29 else (0.,0.);Q.location[1]=y1+y;Q.rotation_euler=(QT+g_,0,0);sway(k);go('d%03d'%k,cropb())
if MODE=='test':
    S_=[float(x) for x in a[1].split(',')]
    for i,w in enumerate(S_): small(w>.5);pose(w);go('t%d'%i)
