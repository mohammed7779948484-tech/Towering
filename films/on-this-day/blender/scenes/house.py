"""Shot HOUSE, one take through the cut-open villa: up through the slab to the majlis unit and its wash -> back until all four units are in view -> down into the dark: trap, valves, heater by torchlight.
blender -b --python house.py -- [from to step]   local frames, output <renders>/house/00000.png"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from split import *
import hero_scene as HS,time
a=args();N=222;A,B=(int(a[0]),int(a[1])) if len(a)>1 else (0,N-1);ST=int(a[2]) if len(a)>2 else 1
OUT=os.environ.get('OUT') or RENDERS+'/house';os.makedirs(OUT,exist_ok=True)
reset();s=setup(1080,1920,14);c=s.cycles;c.max_bounces=8;c.glossy_bounces=4;c.transmission_bounces=6;c.diffuse_bounces=3;c.transparent_max_bounces=14;s.render.film_transparent=True;s.render.use_persistent_data=False;s.render.image_settings.color_mode='RGBA'      # the page behind the house is laid in by the compositor, so its cream is exact
X0,X1,T=2.70,.06,.16;RH=2.44;SL=.18;FZ=[0,RH+SL,2*(RH+SL)];DP=2.30;TOPZ=3*(RH+SL)
cut=setp(mat('cut'),base=srgb('#EFE7DA'),rough=.85);noise_rough(cut,.75,.95,30,bump=.15,bscale=160,bdist=.0006);out_=tex_mat('stucco','rough_plaster_03',scale=1.1,sat=.35,val=1.25,tint=(1,.95,.86))
def wall_mat(n,t,v=2.15): return tex_mat(n,'beige_wall_001',scale=.8,nor=.5,sat=.10,val=v,tint=t)
WM={'maj':wall_mat('wmaj',(1,.88,.72)),'liv':wall_mat('wliv',(.66,.77,.80)),'kid':wall_mat('wkid',(.97,.77,.66)),'bed':wall_mat('wbed',(.72,.79,.64)),'util':wall_mat('wutil',(.93,.90,.83))}
FL={'maj':tex_mat('fmaj','marble_01',scale=.7,rough_mul=.6,sat=.6,val=1.1),'liv':tex_mat('fliv','oak_veneer_01',scale=1.2,rough_mul=.7),'kid':tex_mat('fkid','oak_veneer_01',scale=1.2,rough_mul=.7,val=1.15),'bed':tex_mat('fbed','walnut_veneer',scale=1.1,rough_mul=.7,val=.9),'util':tex_mat('futil','marble_01',scale=.6,rough_mul=.5,sat=.4,val=1.15)}
# ---- the shell: outer walls, party wall, slabs, roof
for sx in(-1,1): box('ow',(T,DP+.12,TOPZ),(sx*(X0+T/2),-DP/2+.06,TOPZ/2),out_,bevel=.004);box('owf',(T+.004,.012,TOPZ),(sx*(X0+T/2),-DP-.002,TOPZ/2),cut,bevel=.003)
box('party',(2*X1,DP,TOPZ),(0,-DP/2,TOPZ/2),cut,bevel=.004)
for k in(1,2,3): box('slab',(2*(X0+T)+.02,DP+.02,SL),(0,-DP/2,FZ[1]*k-SL/2),cut,bevel=.004)
box('base',(2*(X0+T)+.5,DP+.7,.16),(0,-DP/2,-.085),cut,bevel=.008)
ROOMS={'maj':(-1,1),'liv':(1,1),'kid':(-1,2),'bed':(1,2),'util':(1,0),'wash':(-1,0)};RW=X0-X1;CX=(X0+X1)/2
for r,(sx,lv) in ROOMS.items():
    z=FZ[lv];wm=WM.get(r,WM['util']);box('bk_'+r,(RW,.04,RH),(sx*CX,.022,z+RH/2),wm,bevel=0)
    box('sd_'+r,(.012,DP-.02,RH),(sx*(X0-.007),-DP/2,z+RH/2),wm,bevel=0);box('si_'+r,(.012,DP-.02,RH),(sx*(X1+.007),-DP/2,z+RH/2),wm,bevel=0);box('fl_'+r,(RW,DP-.01,.02),(sx*CX,-DP/2,z+.0105),FL.get(r,FL['util']),bevel=0);box('sk_'+r,(RW,.014,.08),(sx*CX,-.004,z+.06),cut,bevel=.002)
# roof: parapet, water tank, the four outdoor units
for sx in(-1,1): box('par',(T,DP+.02,.42),(sx*(X0+T/2),-DP/2,TOPZ+.21),cut,bevel=.006)
box('parb',(2*X0,T,.42),(0,-T/2,TOPZ+.21),cut,bevel=.006);tk=setp(mat('tank'),base=(.84,.83,.80),rough=.45);revolve('wt',[(0,0),(.42,0),(.45,.03),(.45,.18),(.462,.20),(.462,.24),(.45,.26),(.45,.52),(.462,.54),(.462,.58),(.45,.60),(.43,.80),(.30,.92),(.14,.95),(.14,1.0),(0,1.0)],tk,96,loc=(-1.75,-1.75,TOPZ+.02),bevel=.004)
od=setp(mat('odu'),base=(.80,.79,.76),rough=.4);gr=setp(mat('grille'),base=(.10,.10,.11),rough=.5)
for i in range(4):
    x=.15+i*.62;box('odb',(.54,.26,.40),(x,-1.90,TOPZ+.29),od,bevel=.012);revolve('odf',[(0,0),(.150,0),(.155,.004),(.155,.012),(0,.012)],gr,48,loc=(x-.07,-2.031,TOPZ+.29),rot=(math.radians(90),0,0))
    for q in(.05,.09,.13): revolve('odr',[(q,0),(q+.006,0),(q+.006,.006),(q,.006),(q,0)],od,48,loc=(x-.07,-2.045,TOPZ+.29),rot=(math.radians(90),0,0))
# ---- furniture
def cushion(name,size,loc,m,rot=(0,0,0),puff=.045):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=9,use_grid_fill=True)
    for v in bm.verts: x,y,z=v.co*2;k=(1-abs(x)**3.2)*(1-abs(y)**3.2)*(1-abs(z)**3.2);r=max(abs(x),abs(y),abs(z));v.co=Vector((x*size[0]/2,y*size[1]/2,z*size[2]/2));q=1+puff*2*((1-x*x)*(1-z*z) if abs(y)>.99 else (1-x*x)*(1-y*y) if abs(z)>.99 else (1-y*y)*(1-z*z)*.5);v.co=Vector((v.co.x*(q if abs(x)>.99 else 1),v.co.y*(1+(q-1)*2.4 if abs(y)>.99 else 1),v.co.z*(1+(q-1)*2.4 if abs(z)>.99 else 1)))
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();o=obj(name,me,m,loc,rot);b=o.modifiers.new('s','SUBSURF');b.levels=b.render_levels=1;return o
def sadu(name,base,cols,scale=1.):
    """sadu weave: dark field, pinstripes, and a band of stepped diamonds"""
    m=mat(name);nt=m.node_tree;n=nt.nodes;l=nt.links;b=bsdf(m);tc=n.new('ShaderNodeTexCoord');sx=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Object'],sx.inputs[0])
    def M(op,a,b_=None,c=None):
        q=n.new('ShaderNodeMath');q.operation=op
        for k,v in enumerate((a,b_,c)):
            if v is None: continue
            if isinstance(v,(int,float)): q.inputs[k].default_value=v
            else: l.new(v,q.inputs[k])
        return q.outputs[0]
    fr=M('FRACT',M('ADD',M('MULTIPLY',sx.outputs[0],4.4*scale),.5));al=M('MULTIPLY',M('ADD',sx.outputs[1],sx.outputs[2]),15.*scale);pp=M('SNAP',M('PINGPONG',al,.5),.125);d=M('ABSOLUTE',M('SUBTRACT',fr,.5));r=n.new('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';e=r.color_ramp.elements;e[0].position=0;e[0].color=(*srgb(base),1);e[1].position=.235;e[1].color=(*srgb(cols[0]),1)
    for p_,c_ in((.255,cols[1]),(.30,cols[0]),(.32,base),(.415,cols[2]),(.435,base),(.47,cols[1])): q=e.new(p_);q.color=(*srgb(c_),1)
    l.new(d,r.inputs[0])
    def mix(fac,a,c): q=n.new('ShaderNodeMix');q.data_type='RGBA';l.new(fac,q.inputs[0]);l.new(a,q.inputs[6]);q.inputs[7].default_value=(*srgb(c),1);return q.outputs[2]
    w=M('MULTIPLY',pp,.36);o=mix(M('LESS_THAN',d,w),r.outputs[0],cols[0]);o=mix(M('LESS_THAN',d,M('SUBTRACT',w,.045)),o,cols[1]);o=mix(M('LESS_THAN',d,M('SUBTRACT',w,.105)),o,cols[2]);l.new(o,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.3;nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=260;l.new(tc.outputs['Object'],nz.inputs['Vector']);bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.4;bu.inputs['Distance'].default_value=.002;l.new(nz.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal']);return m
def cloth(name,col,rough=.92): m=setp(mat(name),base=srgb(col),rough=rough,sheen=.4);return noise_rough(m,.85,1,20,bump=.35,bscale=420,bdist=.0012)
CUR=[]
def curtain(x0,x1,z0,z1,col,y=-.09,n=150,sheer=0):
    m=cloth('cur%d'%len(CUR),col)
    if sheer: setp(m,trans=0,alpha=1-sheer)
    xs=np.linspace(x0,x1,n);zs=np.linspace(0,1,14);ph=random.random()*6;V=[]
    for q in zs:
        for x in xs: V.append((x,y-.030*math.sin((x-x0)*62+ph)*(1-.25*q)-.010*math.sin((x-x0)*23),z1-(z1-z0)*q))
    me=bpy.data.meshes.new('cur');me.from_pydata(V,[],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(13) for i in range(n-1)]);o=obj('cur',me,m);co=np.array(V);CUR.append((o,co,zs.repeat(n),x0));tube('rod',[(x0-.06,y,z1+.015),(x1+.06,y,z1+.015)],.010,brs,seg=12,bez=False);return o
def window(x,z,w,h,strength=5.5):
    """daylight behind the curtain"""
    e=setp(mat('day%d'%random.randrange(10**6)),base=(1,1,1),emit=(1,.96,.88),emit_s=strength);box('win',(w,.01,h),(x,-.004,z),e,bevel=0);f=bpy.data.materials['frame'];box('wf',(w+.08,.03,.04),(x,-.012,z+h/2+.02),f,bevel=.003);box('wf',(w+.08,.03,.04),(x,-.012,z-h/2-.02),f,bevel=.003);[box('wf',(.04,.03,h+.08),(x+q*(w/2+.02),-.012,z),f,bevel=.003) for q in(-1,0,1)]
brs=chrome('hbrass',.18,.30,(.74,.55,.30));setp(mat('frame'),base=(.86,.84,.80),rough=.4);lampm=setp(mat('shade'),base=(.95,.90,.80),rough=.9,emit=(1,.78,.50),emit_s=2.2);random.seed(5)
# majlis: low seats, sadu, dallah
z=FZ[1]+.02;red=sadu('sadu1','#6E1619',('#E4D5B8','#1B1618','#C07A2C'));red2=sadu('sadu2','#6E1619',('#E4D5B8','#1B1618','#C07A2C'),1.25);cr=cloth('cream','#D9C7A6')
for i in range(3): cushion('seat',(.80,.62,.20),(-2.27+i*.82,-.36,z+.11),red);cushion('back',(.76,.17,.36),(-2.27+i*.82,-.13,z+.36),red2,(math.radians(-8),0,0))
for x in(-1.86,-1.04): cushion('arm',(.20,.44,.26),(x,-.34,z+.32),cr,puff=.06)
cushion('seatL',(.60,.80,.20),(-2.37,-1.08,z+.11),red);box('rug',(1.9,1.35,.012),(-1.30,-1.35,z+.006),sadu('rug','#5E1418',('#D8C39A','#20181B','#A8602A'),.62),bevel=.003)
wood=tex_mat('wlow','walnut_veneer',scale=2,rough_mul=.8,coat=.2);box('low',(.74,.46,.05),(-1.22,-1.18,z+.25),wood,bevel=.008);[box('leg',(.05,.05,.23),(-1.22+q*.32,-1.18+w*.18,z+.12),wood,bevel=.004) for q in(-1,1) for w in(-1,1)]
revolve('dallah',[(0,0),(.055,0),(.060,.006),(.050,.05),(.036,.085),(.030,.105),(.040,.125),(.042,.135),(.030,.150),(.016,.170),(.010,.185),(.014,.195),(0,.21)],brs,64,loc=(-1.36,-1.16,z+.275));tube('spout',[(-1.40,-1.17,z+.36),(-1.45,-1.18,z+.37),(-1.47,-1.18,z+.41),(-1.50,-1.185,z+.415)],.007,brs,seg=12);tube('dh',[(-1.33,-1.15,z+.40),(-1.27,-1.14,z+.40),(-1.27,-1.14,z+.32),(-1.31,-1.15,z+.30)],.006,brs,seg=12)
fin_=setp(mat('cup'),base=(.88,.86,.82),rough=.15,coat=.5);[revolve('cup',[(0,0),(.014,0),(.024,.045),(.0225,.045),(.013,.004),(0,.004)],fin_,48,loc=(-1.14+q*.075,-1.13-.05*(q%2),z+.275)) for q in range(3)]
curtain(-2.62,-2.18,z+.42,z+2.20,'#B78F5E',sheer=0);model('brass_vase_01',(-.32,-.32,z),scale=1.05)
# living room
z=FZ[1]+.02;model('sofa_02',(1.15,-.62,z),0,1.);model('potted_plant_01',(2.30,-.48,z),.4,1.05);model('coffee_table_round_01',(1.35,-1.55,z),0,.62);model('throw_pillows_01',(.72,-.62,z+.66),.2,.75);model('hanging_picture_frame_02',(.62,-.012,z+1.42),0,1.0);model('modern_arm_chair_01',(2.22,-1.45,z),-1.0,.80);box('rug2',(1.7,1.2,.012),(1.35,-1.45,z+.006),cloth('rugl','#C9BBA2'),bevel=.003);curtain(2.02,2.62,z+.05,z+2.22,'#E4DCCB');window(2.05,z+1.35,.9,1.35,3.)
# children
z=FZ[2]+.02;bedw=setp(mat('bedw'),base=(.86,.83,.77),rough=.5);box('kb',(1.45,.80,.22),(-1.86,-.46,z+.20),bedw,bevel=.02);cushion('km',(1.40,.76,.18),(-1.86,-.47,z+.40),cloth('kblan','#3E6E8E'),puff=.05);cushion('kp',(.34,.56,.14),(-2.36,-.44,z+.53),cloth('kpil','#F3EBDC'),puff=.10);box('khb',(.05,.82,.70),(-2.60,-.46,z+.36),bedw,bevel=.02)
model('rubber_duck_toy',(-.62,-.95,z),-.5,1.15);model('wicker_basket_01',(-.42,-.36,z),0,1.);im=setp(mat('draw'),base=(1,1,1),rough=.8);t=im.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(ROOT+'/comp/media/roll/drawing.jpg');im.node_tree.links.new(t.outputs[0],bsdf(im).inputs['Base Color']);me=bpy.data.meshes.new('dr');me.from_pydata([(-.27,0,-.20),(.27,0,-.20),(.27,0,.20),(-.27,0,.20)],[],[(0,1,2,3)]);uv=me.uv_layers.new();[setattr(uv.data[k],'uv',q) for k,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];obj('drawing',me,im,loc=(-2.05,-.010,z+1.12),rot=(0,math.radians(3),0),smooth=False)
box('rug3',(1.3,1.0,.012),(-1.10,-1.35,z+.006),cloth('rugk','#D9A05B'),bevel=.003);bl=[(.72,.16,.10),(.10,.32,.50),(.85,.60,.12),(.18,.42,.26)]
for i in range(7): q=random.uniform(.07,.10);box('blk',(q,q,q),(-1.45+random.uniform(0,.75),-1.45+random.uniform(-.25,.25),z+.012+q/2),setp(mat('tb%d'%i),base=bl[i%4],rough=.45),bevel=.006,rot=(0,0,random.uniform(0,1.5)))
STA=[];tube('string',[(-2.66,-.05,z+2.12),(-2.1,-.05,z+2.02),(-1.38,-.05,z+1.99),(-.6,-.05,z+2.03),(-.10,-.05,z+2.14)],.0016,cr) if False else None
curtain(-.62,-.14,z+.05,z+2.22,'#E9C9A8');window(-.42,z+1.35,.6,1.3,3.)
# bedroom
z=FZ[2]+.02;box('bb',(1.55,.0+1.55,.24),(1.05,-.86,z+.16),wood,bevel=.02);cushion('bm',(1.50,1.50,.22),(1.05,-.86,z+.38),cloth('bsheet','#EFE8DB'),puff=.03);cushion('bd',(1.54,.92,.10),(1.05,-1.18,z+.49),cloth('bduv','#8A5A43'),puff=.05);[cushion('bp',(.60,.36,.16),(1.05+q*.36,-.32,z+.58),cloth('bpil%d'%(q>0),'#F6F0E4' if q>0 else '#D9C3A2'),(math.radians(18),0,0),puff=.09) for q in(-1,1)];cushion('hb',(1.62,.11,.72),(1.05,-.07,z+.62),cloth('bhead','#5E6B57'),puff=.03)
model('ClassicNightstand_01',(2.20,-.30,z),0,.80);revolve('lb',[(0,0),(.06,0),(.062,.01),(.018,.03),(.014,.20),(0,.20)],brs,48,loc=(2.20,-.30,z+.56));revolve('ls',[(.10,.0),(.075,.20),(.074,.20),(.099,.0)],lampm,64,loc=(2.20,-.30,z+.74));model('hanging_picture_frame_03',(2.22,-.012,z+1.55),0,.9);curtain(.12,.34,z+.05,z+2.22,'#D8D2C0')
# laundry with the heater
z=.02;with_=0;M_=pipe_mats()
box('wm',(.60,.58,.84),(.46,-.33,z+.42),setp(mat('wmw'),base=(.84,.84,.83),rough=.25,coat=.3),bevel=.02);revolve('wmd',[(0,.010),(.13,.010),(.15,.022),(.185,.024),(.195,.010),(.195,0),(0,0)],M_['ch'],96,loc=(.46,-.62,z+.40),rot=(math.radians(90),0,0));revolve('wmg',[(0,.0),(.13,.0),(0,.02)],setp(mat('wmgl'),base=(.02,.025,.03),rough=.05,coat=1),64,loc=(.46,-.632,z+.40),rot=(math.radians(90),0,0));model('wicker_basket_01',(.46,-.34,z+.845),.1,1.1)
UTZ=1.18;HX=1.95
with group('ut',(HX,0,0)): tiles(('#CFC7B6','#DAD3C4','#E6E0D3'),X1+.02-HX,X0-.02-HX,.02,RH-.02,y=-.004,tw=.150,th=.075,stagger=True,seed=5,grout='#BDB4A2',name='ut')
with group('heat',(HX,-.012,UTZ)) as HEAT: heater(M_)
# washroom, seen from the front; under the counter the trap is open to view
WX,WZ=-1.55,.86
with group('hero',(WX,-.19,WZ)): HS.build();HS.build_glass();HS.drop_state('fall',.6);HS.hide(1);HS.drop_obj(0).hide_render=True;HS.S['lime'].outputs[0].default_value=0
for o in list(bpy.data.objects):
    if o.name.startswith('counter_front'): bpy.data.objects.remove(o)
wdv=tex_mat('walnutv','walnut_veneer',scale=.9,rough_mul=.7,nor=.35,val=.62,sat=.95,coat=.3)      # the same vanity as in the arrival, its doors open for the inspection
for sx in(-1,1):
    box('vs',(.03,.46,.80),(WX+sx*.745-.05,-.255,.42),wdv,bevel=.003)
    with group('vd',(WX+sx*.755-.05,-.488,.42),(0,0,sx*math.radians(97))): box('vdl',(.71,.020,.70),(-sx*.355,0,0),wdv,bevel=.003);box('vdg',(.004,.022,.68),(-sx*.355,0,0),bpy.data.materials['grille'],bevel=0)
box('vr',(1.50,.020,.075),(WX-.05,-.478,.785),wdv,bevel=.003)
TX,TZ=-1.42,.52
with group('wt',(TX,0,0)): tiles(('#CFC7B6','#DAD3C4','#E6E0D3'),-X0+.02-TX,-X1-.02-TX,.02,.83,y=-.004,tw=.150,th=.075,stagger=True,seed=6,grout='#BDB4A2',name='wt')
with group('trapg',(TX,-.012,TZ)) as TRAP: trap(M_)
with group('shs',(-.42,-.02,.98)) as SP: tiles(('#93A79B','#A5B7AB','#BCC9BF'),-.28,.32,-.96,1.30,y=.004,tw=.066,th=.198,stagger=True,seed=7,grout='#D8D8CF',name='sage');sh=Shattaf(chrome('sch',.03,.10),SP);sh.pose(1)
model('metal_toolbox',(-.95,-1.30,.09),.35,1.25);model('pipe_wrench',(-1.38,-1.42,.045),0,.9).rotation_euler=(math.radians(90),0,.9);box('mat',(.72,.44,.014),(WX-.05,-.98,.03),cloth('bmat','#C9BFA9'),bevel=.005);revolve('bkt',[(.105,0),(.135,.26),(.142,.262),(.142,.27),(.130,.27),(.100,.008),(0,.008)],setp(mat('bkt'),base=(.10,.24,.42),rough=.4),48,loc=(1.22,-.62,.02));model('potted_plant_04',(-2.28,-.24,.875),0,1.)
# the thing the torch finds: a bead on the safety valve
BD=drop_mesh('found',water_mat(),.0042);BD.location=(HX-.098-.040,-.222,UTZ-.0895)
# ---- the units. hero in the majlis, three more a few frames apart
M=shared();AZ=1.94
U=[Split(M,0,(-1.22,-.002,FZ[1]+AZ),10,17,47,56,hero=True),Split(M,1,(1.35,-.002,FZ[1]+AZ),34,42,76,80,drain=1.56),Split(M,2,(-1.55,-.002,FZ[2]+AZ),37,45,79,83.5,drain=1.56),Split(M,3,(1.35,-.002,FZ[2]+AZ),40,48,82,87,drain=1.56)]
for u in U[1:]: u.root.scale=(1.22,)*3
BUN=[]
# ---- light
def cream():
    b,m,mx=world('small_empty_room_3',.95,rot=.9,tint=(.97,.97,1.));nt=s.world.node_tree;n=nt.nodes;l=nt.links;lp=n.new('ShaderNodeLightPath');b2=n.new('ShaderNodeBackground');b2.inputs[0].default_value=(*srgb('#F2ECE1'),1);b2.inputs[1].default_value=1.22;ms=n.new('ShaderNodeMixShader');l.new(lp.outputs['Is Camera Ray'],ms.inputs[0]);l.new(b.outputs[0],ms.inputs[1]);l.new(b2.outputs[0],ms.inputs[2]);l.new(ms.outputs[0],[q for q in n if q.type=='OUTPUT_WORLD'][0].inputs[0]);return b,b2
BG,BG2=cream();KEY=area('key',(-5.2,-7.0,9.8),(0,-.6,3.9),3.2,980,(1,.95,.87),sy=3.2);FIL=area('fil',(5.5,-7.5,4.2),(0,-.5,3.6),3.5,210,(.86,.93,1));SUN=sun('sun',(.52,.84,-.30),4.6,(1,.86,.66),1.0)
LAM=[area('hf',(-2.55,-1.25,FZ[1]+1.75),(-1.1,-.05,FZ[1]+1.8),.55,8,(1,.95,.88)),area('lm',(-1.35,-1.2,FZ[2]-SL-.5),(-1.35,-.9,FZ[1]),.3,12,(1,.84,.62)),area('lb',(2.2,-.4,FZ[2]+1.0),(1.6,-.6,FZ[2]+.3),.15,2.5,(1,.75,.48))]
E0=[(BG.inputs[1],BG.inputs[1].default_value),(BG2.inputs[1],BG2.inputs[1].default_value)]+[(o.data,o.data.energy) for o in[KEY,FIL,SUN]+LAM];EM=[(bsdf(m).inputs['Emission Strength'],bsdf(m).inputs['Emission Strength'].default_value) for m in bpy.data.materials if m.name.startswith(('day','shade'))]
def dim(k,ks):
    for o,v in E0:
        if o is SUN.data: o.energy=v*ks;continue
        if hasattr(o,'default_value'): o.default_value=v*k
        else: o.energy=v*k
    for o,v in EM: o.default_value=v*k
li=bpy.data.lights.new('torch','SPOT');li.color=(1,.93,.82);li.spot_size=math.radians(33);li.spot_blend=.95;li.shadow_soft_size=.012;TO=bpy.data.objects.new('torch',li);bpy.context.scene.collection.objects.link(TO);TO.visible_camera=False
# ---- camera
UX,UZ=-1.22,FZ[1]+AZ;hx=HX;ff=lambda q:(q[0],q[1],q[2])
K=[(0,(-1.30,-3.3,1.55),(-1.30,-.3,1.65),46,None,8),(6,(-1.28,-3.15,2.55),(-1.28,-.3,2.55),46,None,8),(15,(UX+.14,-1.95,UZ-.36),(UX,-.1,UZ-.30),45,(UX,-.1,UZ),5.6),(28,(UX+.13,-1.34,UZ-.22),(UX+.01,-.1,UZ-.150),44,(UX,-.1,UZ),6.3),(45,(UX+.0,-1.16,UZ-.18),(UX-.02,-.1,UZ-.115),44,(UX,-.1,UZ),7.1),
   (60,(-.75,-4.8,UZ-.05),(-.70,-.2,UZ+.02),46,(-.7,-.3,UZ),11),(73,(-.02,-10.6,5.25),(0,-.3,5.22),46,(0,-1,4.8),16),(97,(.03,-10.3,5.18),(.02,-.3,5.17),46,(0,-1,4.8),16),(110,(-.35,-5.4,2.2),(-.8,-.3,1.35),46,(TX,-.1,.6),11),
   (121,(TX+.10,-1.10,.70),(TX+.0,-.06,.585),48,(TX,-.08,.56),6.3),(142,(TX+.05,-.84,.63),(TX-.0,-.06,.560),48,(TX,-.09,.56),7),(153,(TX+.75,-1.62,.92),(TX+.95,-.1,.84),44,(TX+.4,-.1,.62),6.3),(166,(hx-.55,-1.62,1.06),(hx-.20,-.2,1.13),46,(hx-.10,-.22,1.12),7),(177,(hx-.10,-1.10,1.10),(hx-.03,-.2,1.17),46,(hx-.05,-.24,1.13),7),(200,(hx+.03,-1.00,1.11),(hx+.0,-.2,1.16),46,(hx+.02,-.24,1.14),7),(221,(hx+.06,-.97,1.11),(hx+.01,-.2,1.16),46,(hx+.02,-.24,1.14),7)]
TK=Take(K,sigma=4.6);cam=camera((0,-1,1),(0,0,1),45)
SP_=[(118,(TX,-.09,.55)),(125,(TX-.100,-.07,.49)),(134,(TX-.09,-.07,.50)),(138,(TX+.0,-.10,.52)),(141,(TX+.03,-.1,.53)),(147,(TX+.62,-.1,.70)),(154,(TX+1.35,-.1,.90)),(164,(hx-.12,-.2,1.07)),(171,(hx-.105,-.25,1.10)),(192,(hx-.10,-.25,1.10)),(199,(hx+.098,-.24,1.165)),(221,(hx+.07,-.24,1.15))]
for m_ in bpy.data.materials:      # wet-room tiles by torchlight: a soft pool, not a mirror for the lamp
    if m_.name in('glaze_ut','glaze_wt'):
        q_=bsdf(m_).inputs
        for l_ in list(q_['Roughness'].links): m_.node_tree.links.remove(l_)
        q_['Roughness'].default_value=.46;q_['Coat Weight'].default_value=.12
SHOTS={'valve':(126,(TX-.115,-.09,.485)),'trap':(136,(TX,-.106,.485)),'safety':(185,(hx-.105,-.25,1.095)),'hot':(205,(hx+.098,-.24,1.165))}
from scipy.ndimage import gaussian_filter1d as g1
_f=np.arange(0,N+8);TG=np.stack([g1(np.interp(_f,[q[0] for q in SP_],[q[1][k] for q in SP_]),1.7) for k in range(3)],1)+np.stack([.007*np.sin(_f*.31)+.004*np.sin(_f*.77),0*_f,.006*np.sin(_f*.27+1)+.004*np.sin(_f*.63)],1)
def state(f):
    for u in U: u.kf=f;u.update(f)
    q=max(0,f-64)/30;w=ease(q/.35) if f<88 or True else 0
    for i,(o,co,v,x0) in enumerate(CUR):
        c1=co.copy();c1[:,1]-=w*(v**1.4)*(.050*np.sin(co[:,0]*9-q*7+i)+.055+.014*np.sin(co[:,0]*31-q*13));o.data.vertices.foreach_set('co',c1.ravel());o.data.update()
    k=1-ease((f-100)/15);dim(max(.045,k**1.6),max(0,1-ease((f-101)/9)));on=ease((f-109)/4);li.energy=26*on*lerp(1,1.6,ease((f-152)/14))
    k_=TK.at(f);cl=Vector(k_['loc']);tg=Vector(TG[min(f,N)]);TO.location=cl+Vector((.10,.05,.07));TO.rotation_euler=(tg-TO.location).to_track_quat('-Z','Y').to_euler();li.spot_size=math.radians(40)
    BD.hide_render=not(120<f);gz=.72+.28*ease((f-176)/26);BD.scale=(gz,gz,gz*1.05)
SPP0=c.samples;PJ=f'{OUT}/points.json';PL=load(PJ)
def pts():
    W_,H_=s.render.resolution_x,s.render.resolution_y;bpy.context.view_layer.update();return {k:[project(Vector(p))[0]/W_,project(Vector(p))[1]/H_] for k,(t,p) in SHOTS.items()}
def units():
    """where the four units are on screen while the villa is in view: the type layer counts them"""
    d={};W_,H_=s.render.resolution_x,s.render.resolution_y
    for f in range(56,114): TK.put(cam,f);bpy.context.view_layer.update();d[str(f)]=[[project(u.root.matrix_world@Vector((0,-.19,.02)))[k]/(W_,H_)[k] for k in(0,1)] for u in U]
    dump(d,f'{OUT}/units.json')
if not load(f'{OUT}/units.json') or os.environ.get('ONLYPTS'): units()
if os.environ.get('ONLYPTS'): sys.exit()
if len(PL)<N-111:
    for f in range(111,N): TK.put(cam,f);PL[str(f)]=pts()
    dump(PL,PJ)
for f in range(A,B+1,ST):
    p=f'{OUT}/{f:05d}.png'
    if os.path.exists(p) and not os.environ.get('OUT'): continue
    t0=time.time();state(f);TK.put(cam,f)
    c.samples=int(SPP0*(1.7 if 14<=f<=58 else 1));t1=time.time();render(p);print('FRAME house',f,round(t1-t0,1),round(time.time()-t1,1),flush=True)
