"""Everything the visit is made of: stone, tiles, door, hand spray, valves, trap, heater, split units, rooms. Each builder leaves its objects under one empty so it can be put anywhere."""
from common import *
import contextlib
def ease(x): x=min(max(x,0),1);return x*x*(3-2*x)
def ss5(x): x=min(max(x,0),1);return x*x*x*(x*(6*x-15)+10)
def lerp(a,b,t): return a+(b-a)*t
def spring(t,f=5.0,z=.32):
    if t<=0: return 0
    w=2*math.pi*f;wd=w*math.sqrt(1-z*z);return 1-math.exp(-z*w*t)*(math.cos(wd*t)+z*w/wd*math.sin(wd*t))
def empty(name,loc=(0,0,0),rot=(0,0,0),parent=None):
    e=bpy.data.objects.new(name,None);bpy.context.scene.collection.objects.link(e);e.location=loc;e.rotation_euler=rot
    if parent: e.parent=parent
    return e
@contextlib.contextmanager
def group(name,loc=(0,0,0),rot=(0,0,0),scale=1,parent=None):
    old=set(bpy.data.objects);e=empty(name,loc,rot,parent);e.scale=(scale,)*3;yield e
    for o in bpy.data.objects:
        if o not in old and o is not e and o.parent is None: o.parent=e
def chrome(name='chrome',lo=.03,hi=.12,base=(.80,.81,.825),bump=.03):
    m=mat(name);setp(m,base=base,metal=1);return noise_rough(m,lo,hi,scale=22,bump=bump,bscale=900,bdist=.00004)
def curves(o):
    act=o.animation_data.action
    try: return list(act.fcurves)
    except Exception: return [c for ly in act.layers for st in ly.strips for cb in st.channelbags for c in cb.fcurves]
def linear(o):
    for c in curves(o):
        for k in c.keyframe_points: k.interpolation='LINEAR'
# ------------------------------------------------------------------ camera: keys in, one steady take out
class Take:
    """keys: (frame, loc, target, lens, focus point or None, fstop). Linear between keys, then the whole path is smoothed over time, so speed never breaks"""
    def __init__(s,keys,sigma=5.,hand=1.,roll=None):
        from scipy.ndimage import gaussian_filter1d as g
        a,b=keys[0][0],keys[-1][0];P=int(6*sigma)+2;s.a=a-P;fr=np.arange(a-P,b+P+1);kf=[k[0] for k in keys];col=lambda i:np.array([np.atleast_1d(np.array(k[i],float)) for k in keys])
        sm=sigma if np.ndim(sigma) else sigma
        def tr(v): return np.stack([g(np.interp(fr,kf,v[:,j]),sm,mode='nearest') for j in range(v.shape[1])],1)
        s.loc=tr(col(1));s.tg=tr(col(2));s.lens=np.exp(tr(np.log(col(3))))[:,0]
        foc=np.array([np.array(k[4] if k[4] is not None else k[2],float) for k in keys]);s.foc=tr(foc);s.fst=np.exp(tr(np.log(np.array([[k[5]] for k in keys],float))))[:,0]
        s.roll=tr(np.array([[r] for r in(roll or [0]*len(keys))],float))[:,0];s.hand=hand
    def at(s,f):
        x=min(max(f-s.a,0),len(s.loc)-1.001);i=int(x);u=x-i;L=lambda v:v[i]*(1-u)+v[i+1]*u;h=s.hand*.0011;d=np.linalg.norm(L(s.tg)-L(s.loc));t=f/30
        w=np.array([math.sin(t*2.1)+.5*math.sin(t*4.3+1),0,math.sin(t*1.7+2)+.5*math.sin(t*3.7)])*h*min(d,2.)
        return dict(loc=L(s.loc)+w,target=L(s.tg)+w*.4,lens=float(L(s.lens)),focus=L(s.foc),fstop=float(L(s.fst)),roll=float(L(s.roll)))
    def put(s,cam,f,sh=.5):
        """camera on frame f with its true shutter"""
        cam.animation_data_clear();sc=bpy.context.scene
        for df in(-1,0,1):
            k=s.at(f+df);aim(cam,k['loc'],k['target'],k['lens'],k['fstop'],float(np.linalg.norm(k['focus']-k['loc'])),k['roll']);cam.keyframe_insert('location',frame=f+df);cam.keyframe_insert('rotation_euler',frame=f+df)
        linear(cam);sc.frame_set(f);k=s.at(f);cam.data.lens=k['lens'];cam.data.dof.focus_distance=float(np.linalg.norm(k['focus']-k['loc']));sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=sh
# ------------------------------------------------------------------ walls
def glaze_mat(cols,name='glaze',bump=.55,rough=.11):
    gl=mat(name);nt=gl.node_tree;n=nt.nodes;l=nt.links;b=bsdf(gl);oi=n.new('ShaderNodeObjectInfo');cr=n.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].color=(*srgb(cols[0]),1);e[1].color=(*srgb(cols[2]),1);x=e.new(.5);x.color=(*srgb(cols[1]),1);l.new(oi.outputs['Random'],cr.inputs[0]);tc=n.new('ShaderNodeTexCoord')
    nz1=n.new('ShaderNodeTexNoise');nz1.inputs['Scale'].default_value=38;nz1.inputs['Detail'].default_value=5;l.new(tc.outputs['Object'],nz1.inputs['Vector']);hv=n.new('ShaderNodeHueSaturation');l.new(cr.outputs[0],hv.inputs['Color']);m=n.new('ShaderNodeMapRange');m.inputs['To Min'].default_value=.82;m.inputs['To Max'].default_value=1.1;l.new(nz1.outputs[0],m.inputs[0]);l.new(m.outputs[0],hv.inputs['Value']);l.new(hv.outputs[0],b.inputs['Base Color'])
    nz2=n.new('ShaderNodeTexNoise');nz2.inputs['Scale'].default_value=26;l.new(tc.outputs['Object'],nz2.inputs['Vector']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.0022;l.new(nz2.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal']);setp(gl,rough=rough,coat=.35,coat_rough=.04);return gl
def tiles(cols,x0,x1,z0,z1,y=0.,tw=.0605,th=.0605,gap=.0026,grout='#C9BCA6',seed=4,stagger=False,name='tl'):
    """glazed wall on the plane y, facing -y, every tile its own tilt and tone"""
    random.seed(seed);gl=glaze_mat(cols,'glaze_'+name);bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(tw,.008,th),verts=bm.verts);bmesh.ops.bevel(bm,geom=[q for q in bm.edges],offset=.0014,segments=2,affect='EDGES');tm=bpy.data.meshes.new('tile_'+name);bm.to_mesh(tm);bm.free();tm.materials.append(gl);tm.polygons.foreach_set('use_smooth',[p.area<2e-4 for p in tm.polygons])
    j=0;z=z0+th/2
    while z<z1:
        x=x0+tw/2-(.5*(tw+gap) if stagger and j%2 else 0)
        while x<x1:
            o=bpy.data.objects.new('t_'+name,tm);bpy.context.scene.collection.objects.link(o);o.location=(x,y+random.uniform(-.0006,.0006),z);o.rotation_euler=(random.gauss(0,.008),random.gauss(0,.003),random.gauss(0,.008));x+=tw+gap
        z+=th+gap;j+=1
    box('grout_'+name,(x1-x0+.02,.01,z1-z0+.02),((x0+x1)/2,y+.0065,(z0+z1)/2),setp(mat('gr_'+name),base=srgb(grout),rough=.9),bevel=0)
def stone_block(name,a,b_,c_):
    m=mat(name);nt=m.node_tree;n=nt.nodes;l=nt.links;b=bsdf(m);tc=n.new('ShaderNodeTexCoord');oi=n.new('ShaderNodeObjectInfo');mp=n.new('ShaderNodeVectorMath');mp.operation='ADD';l.new(tc.outputs['Object'],mp.inputs[0]);l.new(oi.outputs['Location'],mp.inputs[1])
    st=n.new('ShaderNodeMapping');st.inputs['Scale'].default_value=(1,1,1.7);l.new(mp.outputs[0],st.inputs[0])
    x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=5.5;x.inputs['Detail'].default_value=8;x.inputs['Roughness'].default_value=.6;l.new(st.outputs[0],x.inputs['Vector']);r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.28;e[0].color=(*srgb(a),1);e[1].position=.74;e[1].color=(*srgb(c_),1);q=e.new(.5);q.color=(*srgb(b_),1);l.new(x.outputs[0],r.inputs[0])
    hs=n.new('ShaderNodeHueSaturation');mr=n.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.90;mr.inputs['To Max'].default_value=1.08;l.new(oi.outputs['Random'],mr.inputs[0]);l.new(mr.outputs[0],hs.inputs['Value']);l.new(r.outputs[0],hs.inputs['Color']);l.new(hs.outputs[0],b.inputs['Base Color'])
    f=n.new('ShaderNodeTexNoise');f.inputs['Scale'].default_value=95;f.inputs['Detail'].default_value=7;f.inputs['Roughness'].default_value=.7;l.new(mp.outputs[0],f.inputs['Vector']);vo=n.new('ShaderNodeTexNoise');vo.inputs['Scale'].default_value=42;vo.inputs['Detail'].default_value=2;l.new(mp.outputs[0],vo.inputs['Vector']);pr=n.new('ShaderNodeValToRGB');pr.color_ramp.elements[0].position=.30;pr.color_ramp.elements[1].position=.38;l.new(vo.outputs[0],pr.inputs[0]);ad=n.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.35;l.new(f.outputs[0],ad.inputs[0]);l.new(pr.outputs[0],ad.inputs[2]);bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.55;bu.inputs['Distance'].default_value=.0016;l.new(ad.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=.78;return m
def sun_gobo(target,d,W=.4,H=.4,leaves=26,strength=9,color=(1,.88,.70),mull=True,seed=9,scale=1,side=-1,angle=1.0):
    d=Vector(d).normalized();su=sun('sun',d,strength,color,angle);gm=setp(mat('gobo'),base=(.02,.02,.02),rough=1);root=empty('gobo',Vector(target)-d*1.6);root.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    def sh(vs,z=0):
        me=bpy.data.meshes.new('g');me.from_pydata([(x,y,z) for x,y in vs],[],[tuple(range(len(vs)))]);o=obj('g',me,gm,parent=root,smooth=False)
        for k in('camera','glossy','diffuse','transmission'): setattr(o,'visible_'+k,False)
        return o
    r=lambda x,y,w,h:sh([(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)])
    if W: r(0,H/2+3,12,6);r(0,-H/2-3,12,6);r(W/2+3,0,6,H);r(-W/2-3,0,6,H)
    if mull and W: r(0,0,.014*scale,H);r(0,.07*scale,W,.014*scale)
    random.seed(seed);W=W or .8*scale;H=H or .8*scale;br=empty('branch',parent=root)
    for i in range(leaves):
        an=random.uniform(-1.1,.5);x=side*(W/2-random.random()*W*.62);y=-H/2+random.random()**1.5*H*.85;w,h=random.uniform(.012,.02)*scale,random.uniform(.045,.08)*scale
        vs=[(math.cos(t)*w*(1-.55*abs(math.sin(t))),math.sin(t)*h) for t in np.linspace(0,2*math.pi,18,endpoint=False)];vs=[(x+c*math.cos(an)-s_*math.sin(an),y+c*math.sin(an)+s_*math.cos(an)) for c,s_ in vs];o=sh(vs,.01);o.parent=br
    return su,root,br
def drop_mesh(name,m,r=.0026):
    me=bpy.data.meshes.new(name);th=np.linspace(0,math.pi,40);revolve_mesh(me,[(r*math.sin(t)*(1-.32*max(0,math.cos(t))**1.2),r*(1.0*math.cos(t)+.55*max(0,math.cos(t))**3)) for t in th],48);return obj(name,me,m)
def water_mat(name='water'): return bpy.data.materials.get(name) or setp(mat(name),base=(1,1,1),rough=0,trans=1,ior=1.333)
def model(mid,loc=(0,0,0),rot=0,scale=1,parent=None,name=None):
    """a CC0 model from blender/assets/models as linked-data copies under one empty"""
    e=empty(name or mid,loc,(0,0,rot),parent);e.scale=(scale,)*3 if np.ndim(scale)==0 else scale;key='lib_'+mid
    if key not in bpy.data.collections:
        with bpy.data.libraries.load(f'{AS}/models/{mid}/{mid}.blend') as (a,b): b.objects=a.objects
        c=bpy.data.collections.new(key)
        for o in b.objects:
            if o is not None and o.type=='MESH': c.objects.link(o)
        for im in bpy.data.images:
            if im.filepath.startswith('//') and im.library is None:
                q=f'{AS}/models/{mid}/'+im.filepath[2:].replace('\\','/')
                if os.path.exists(q): im.filepath=q
    for o in bpy.data.collections[key].objects:
        n=o.copy();bpy.context.scene.collection.objects.link(n);M=o.matrix_world.copy();n.parent=e;n.matrix_parent_inverse=Matrix.Identity(4);n.matrix_basis=M
    return e
def prism(name,prof,w,m,x=0,bevel=.003,parent=None):
    """profile in (depth toward camera, height), extruded along x"""
    n=len(prof);vs=[(x-w/2,-d,z) for d,z in prof]+[(x+w/2,-d,z) for d,z in prof];fs=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)];me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();o=obj(name,me,m,smooth=False,parent=parent)
    if bevel: b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=3;b.limit_method='ANGLE'
    return o
# ------------------------------------------------------------------ repair 1: the lever on the front door
def lever(parent,at,br):
    """rosette, escutcheon and lever on a door face looking to -y. returns the empty that turns"""
    x,y,z=at;R=math.radians(90);revolve('ros',[(0,0),(.0255,0),(.027,.001),(.027,.0065),(.0255,.008),(.012,.008),(.0115,.010),(0,.010)],br,96,loc=(x,y,z),rot=(R,0,0),bevel=.0005,parent=parent)
    revolve('esc',[(0,0),(.0255,0),(.027,.001),(.027,.0065),(.0255,.008),(0,.008)],br,96,loc=(x,y,z-.115),rot=(R,0,0),bevel=.0005,parent=parent);k=setp(mat('keyhole'),base=(.01,.01,.01),rough=.8)
    box('key1',(.003,.004,.016),(x,y-.0082,z-.119),k,bevel=.001,parent=parent);revolve('key2',[(0,0),(.0042,0),(.0042,.003),(0,.003)],k,32,loc=(x,y-.0062,z-.111),rot=(R,0,0),parent=parent)
    E=empty('lev',at,parent=parent);revolve('neck',[(0,.004),(.0098,.004),(.0098,.040),(.0090,.050),(0,.052)],br,64,rot=(R,0,0),parent=E,bevel=.0005)
    tube('bar',[(0.002,-.045,0),(-.012,-.0475,0),(-.05,-.048,0),(-.095,-.046,0),(-.130,-.042,0)],.0088,br,seg=40,parent=E,radii=[1.02,1.0,.92,.88,.86])
    for i,q in enumerate((-.0195,.0195)): revolve('scr%d'%i,[(0,0),(.0026,0),(.0024,.0016),(0,.0018)],br,24,loc=(x+q,y-.0078,z),rot=(R,0,0),parent=parent)
    return E
# ------------------------------------------------------------------ repair 2: the hand spray
class Shattaf:
    def __init__(s,ch,parent):
        s.p=parent;dk=setp(mat('dk'),base=(.03,.03,.033),rough=.4);R=math.radians(90)
        revolve('ros',[(0,0),(.019,0),(.0205,.0015),(.0205,.005),(.0185,.0065),(0,.0065)],ch,64,loc=(-.02,.016,.045),rot=(R,0,0),bevel=.0004);box('arm',(.020,.040,.018),(-.02,-.006,.045),ch,bevel=.004)
        revolve('ring',[(.0125,-.011),(.0165,-.011),(.0172,-.009),(.0172,.009),(.0165,.011),(.0125,.011),(.0120,.009),(.0120,-.009),(.0125,-.011)],ch,96,loc=(-.02,-.036,.045))
        revolve('vros',[(0,0),(.024,0),(.0255,.0015),(.0255,.004),(.023,.006),(0,.006)],ch,64,loc=(.135,.016,-.055),rot=(R,0,0),bevel=.0004);revolve('vbody',[(0,0),(.0105,0),(.0105,.036),(.013,.037),(.013,.052),(0,.053)],ch,64,loc=(.135,.012,-.055),rot=(R,0,0),bevel=.0004)
        s.kn=revolve('knob',[(0,0),(.0145,0),(.0155,.001),(.0155,.012),(.0145,.0135),(0,.0142)],ch,12,loc=(.135,-.040,-.055),rot=(R,0,0),bevel=.0012);revolve('vout',[(0,0),(.0088,0),(.0088,.022),(.0102,.023),(.0102,.034),(0,.034)],ch,48,loc=(.135,-.016,-.066),rot=(2*R,0,0),bevel=.0003)
        E=s.E=empty('hand',(-.02,-.036,.045));revolve('grip',[(0,-.062),(.0072,-.062),(.0078,-.060),(.0092,-.030),(.0108,.008),(.0128,.012),(.0128,.017),(.0118,.020),(.0112,.044),(0,.046)],ch,96,parent=E,bevel=.0004)
        hd=s.hd=empty('head',(0,0,.050),(0,math.radians(-62),0),E);revolve('headb',[(0,-.012),(.0095,-.012),(.0112,-.009),(.0118,.012),(.0150,.026),(.0152,.031),(.0142,.0325),(.0130,.0325),(.0128,.0318),(0,.0318)],ch,96,parent=hd,bevel=.0004);revolve('face',[(0,.0319),(.0127,.0319),(.0127,.0326),(0,.0328)],dk,64,parent=hd)
        tube('trig',[(.011,0,.004),(.020,0,.002),(.026,0,-.014),(.024,0,-.036)],.0036,ch,seg=24,parent=E)
        hm=s.hm=chrome('hose',.16,.28,(.72,.73,.75));nt=hm.node_tree;n=nt.nodes;l=nt.links;tc=n.new('ShaderNodeTexCoord');wv=n.new('ShaderNodeTexWave');wv.wave_type='BANDS';wv.bands_direction='X';wv.inputs['Scale'].default_value=1;mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(46,1,1);l.new(tc.outputs['UV'],mp.inputs[0]);l.new(mp.outputs[0],wv.inputs['Vector']);bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=1;bu.inputs['Distance'].default_value=.0012;l.new(wv.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],bsdf(hm).inputs['Normal'])
        s.h=None;s.dr=drop_mesh('sdrop',water_mat(),.0030)
    def pose(s,k,c=99):
        """k 0 slumped .. 1 seated; c = frames into a drip cycle"""
        s.E.rotation_euler=(math.radians(-6)*(1-k),math.radians(34)*(1-k),0);s.E.location=(-.02+.010*(1-k),-.036-.004*(1-k),.045-.012*(1-k));s.kn.rotation_euler=(math.radians(90),math.radians(-100)*(1-k),0)
        M=Matrix.Translation(s.E.location)@s.E.rotation_euler.to_matrix().to_4x4();p0=M@Vector((0,0,-.060));d0=(M.to_3x3()@Vector((0,0,-1))).normalized();p3=Vector((.135,-.016,-.100));pts=[p0,p0+d0*.05,p0+d0*.12+Vector((.02,0,-.06)),Vector((.075,-.02,-.23)),Vector((.128,-.017,-.20)),p3+Vector((0,0,-.03)),p3]
        if s.h: bpy.data.objects.remove(s.h)
        s.h=tube('hoseo',[tuple(p) for p in pts],.0066,s.hm,seg=24,res=40,parent=s.p);H=M@Matrix.Translation((0,0,.050))@Euler((0,math.radians(-62),0)).to_matrix().to_4x4();p=H@Vector((.012,0,.0325));d=s.dr;d.hide_render=False
        if c<5: d.location=p+Vector((0,0,-.0022-.0006*c));d.scale=(.45+.11*c,)*2+(.40+.14*c,)
        elif c<13: t=(c-4)*.016;d.location=p+Vector((0,0,-.005-4.9*t*t*1.6));d.scale=(.9,.9,1.12)
        else: d.hide_render=True
# ------------------------------------------------------------------ inspection: valves, trap, heater
def braid():
    brd=chrome('braid',.22,.36,(.66,.67,.69));nt=brd.node_tree;n=nt.nodes;l=nt.links;tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(170,18,1);l.new(tc.outputs['UV'],mp.inputs[0]);ck=n.new('ShaderNodeTexBrick');ck.inputs['Scale'].default_value=1;l.new(mp.outputs[0],ck.inputs['Vector']);bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.8;bu.inputs['Distance'].default_value=.0008;l.new(ck.outputs['Fac'],bu.inputs['Height']);l.new(bu.outputs[0],bsdf(brd).inputs['Normal']);return brd
def pipe_mats():
    br=setp(mat('brass'),base=(.80,.56,.25),metal=1);noise_rough(br,.16,.34,40)
    return dict(ch=chrome('pchrome',.05,.16),br=br,wp=setp(mat('ppr'),base=(.83,.84,.83),rough=.35),bl=setp(mat('bk'),base=(.02,.02,.022),rough=.5),red=setp(mat('red'),base=(.62,.035,.025),rough=.32,coat=.4),blu=setp(mat('blu'),base=(.03,.13,.40),rough=.32,coat=.4),brd=braid(),cop=setp(mat('cop'),base=(.86,.47,.30),metal=1,rough=.22))
def valve(M,x,z,hm,wy=0,s_=1):
    ch=M['ch'];R=math.radians(90)
    revolve('vr',[(0,0),(.026*s_,0),(.0275*s_,.0015),(.0275*s_,.004),(.025*s_,.006),(0,.006)],ch,64,loc=(x,wy,z),rot=(R,0,0),bevel=.0004);revolve('vb',[(0,0),(.0115*s_,0),(.0115*s_,.034),(.0145*s_,.035),(.0145*s_,.056),(.010*s_,.058),(.010*s_,.064),(0,.064)],ch,64,loc=(x,wy,z),rot=(R,0,0),bevel=.0005)
    revolve('vk',[(0,0),(.0165*s_,0),(.0175*s_,.001),(.0175*s_,.013),(.016*s_,.015),(0,.0155)],ch,10,loc=(x,wy-.066,z),rot=(R,0,.2),bevel=.0015);revolve('vc',[(0,0),(.007*s_,0),(.007*s_,.001),(0,.001)],hm,32,loc=(x,wy-.0818,z),rot=(R,0,0));revolve('vo',[(0,0),(.0095*s_,0),(.0095*s_,.020),(.0125*s_,.021),(.0125*s_,.036),(.011*s_,.037),(0,.037)],ch,6,loc=(x,wy-.044,z+.010),bevel=.0012)
def trap(M):
    """bottle trap and its two valves, origin on the wall between the valves"""
    ch=M['ch'];R=math.radians(90)
    revolve('tail',[(0,.0),(.016,.0),(.016,.20),(0,.20)],ch,64,loc=(0,-.075,.085));revolve('nut1',[(.0162,0),(.0235,0),(.0245,.002),(.0245,.018),(.022,.021),(.0162,.021)],ch,64,loc=(0,-.075,.100),bevel=.0006)
    revolve('trap',[(0,-.080),(.022,-.080),(.0285,-.074),(.0295,-.060),(.0295,-.056),(.0312,-.055),(.0312,-.043),(.0295,-.042),(.0290,.050),(.0265,.060),(.0225,.064),(.0235,.066),(.0235,.084),(.0165,.087),(0,.087)],ch,96,loc=(0,-.075,.015),bevel=.0006)
    revolve('out',[(0,0),(.016,0),(.016,.095),(0,.095)],ch,64,loc=(0,.02,.050),rot=(R,0,0));revolve('outr',[(0,0),(.034,0),(.036,.002),(.034,.010),(.017,.014),(0,.014)],ch,96,loc=(0,.0,.050),rot=(R,0,0),bevel=.0006);revolve('outn',[(.0162,0),(.0225,0),(.0235,.002),(.0235,.015),(.0162,.017)],ch,64,loc=(0,-.028,.050),rot=(R,0,0),bevel=.0006)
    valve(M,-.115,-.035,M['red'],0);valve(M,.115,-.035,M['blu'],0)
    for sx in(-1,1): tube('fx',[(sx*.115,-.044,.012),(sx*.115,-.044,.06),(sx*.120,-.06,.13),(sx*.075,-.085,.20),(sx*.045,-.080,.30),(sx*.04,-.08,.42)],.0068,M['brd'],seg=24,res=40);revolve('fn',[(0,0),(.0088,0),(.0092,.001),(.0092,.022),(.0082,.026),(0,.026)],ch,48,loc=(sx*.115,-.044,.015),bevel=.0005)
def heater(M):
    """electric water heater, water side only. origin on the wall, z = underside of the tank + .045"""
    ch,br=M['ch'],M['br'];R=math.radians(90);en=setp(mat('enam'),base=(.83,.835,.83),rough=.16,coat=.5,coat_rough=.05);noise_rough(en,.14,.24,9)
    revolve('tank',[(0,-.215),(.10,-.213),(.165,-.200),(.188,-.178),(.192,-.150),(.192,.62),(.186,.65),(.15,.67),(0,.68)],en,160,loc=(0,-.21,.26));revolve('ring',[(.1925,0),(.1945,.001),(.1945,.011),(.1925,.012)],ch,160,loc=(0,-.21,.14));revolve('cap',[(0,-.004),(.046,-.004),(.050,-.001),(.050,.016),(0,.016)],M['bl'],96,loc=(0,-.21,.043),bevel=.001);box('plate',(.085,.004,.028),(0,-.4035,.24),setp(mat('pl2'),base=(.72,.72,.70),metal=1,rough=.35),bevel=.0015)
    for sx,hm in((-1,M['blu']),(1,M['red'])):
        X=sx*.098;revolve('stub',[(0,0),(.0125,0),(.0125,.055),(0,.055)],br,48,loc=(X,-.21,.0));revolve('hex',[(0,0),(.019,0),(.0195,.001),(.0195,.017),(.0185,.0185),(0,.0185)],br,6,loc=(X,-.21,.004),bevel=.0010);revolve('uni',[(0,0),(.0165,0),(.0175,.002),(.0175,.022),(.0155,.025),(0,.025)],ch,8,loc=(X,-.21,-.028),bevel=.0010)
        tube('pp',[(X,-.21,-.02),(X,-.21,-.11),(X,-.21,-.19),(X,-.205,-.255),(X,-.16,-.27),(X,-.08,-.272),(X,.02,-.272)],.0115,M['wp'] if sx<0 else M['cop'],seg=32,res=40);revolve('ro',[(0,0),(.030,0),(.032,.002),(.030,.008),(.012,.011),(0,.011)],ch,64,loc=(X,-.002,-.272),rot=(R,0,0),bevel=.0005)
    revolve('sv',[(0,0),(.0165,0),(.0175,.001),(.0175,.046),(.0165,.047),(0,.047)],br,48,loc=(-.098,-.21,-.098),bevel=.0006);revolve('svh',[(0,0),(.0105,0),(.0105,.030),(.014,.031),(.014,.044),(0,.045)],br,48,loc=(-.098,-.21,-.075),rot=(R,0,0),bevel=.0006);box('svl',(.012,.004,.050),(-.098,-.258,-.060),M['red'],bevel=.0018,rot=(math.radians(14),0,0));revolve('svo',[(0,0),(.0085,0),(.0085,.034),(.0100,.035),(.0100,.040),(0,.040)],br,48,loc=(-.115,-.21,-.075),rot=(0,math.radians(-90),0),bevel=.0005)
