"""The bathroom: gooseneck tap, vessel basin, tea glass (bayala), glazed tile wall. One set used for the old photo, the lapse, the drop, the send shot and the end frame."""
from common import *
import pickle
DR=pickle.load(open(ROOT+'/blender/cache/drip.pkl','rb'))
TIP=Vector((0,0,.152)); GLASS_H=.084; BASIN_FLOOR=.0135; RIM=BASIN_FLOOR+GLASS_H; Rw=.0268
S={}
def beads(n=95,seed=8):
    """splash that never dried: small caps of water on the outlet and the pipe above it"""
    r=np.random.default_rng(seed);rt=.0118;V=[];F=[];nu,nv=20,7
    for k in range(n):
        up=r.uniform()<.30;R=rt if up else rt+.00138;z=TIP.z+(r.uniform(.026,.060) if up else r.uniform(.0018,.0118) if r.uniform()<.55 else r.uniform(.0150,.0225));a=math.radians(-90)+r.normal(0,.62);s_=float(np.clip(r.lognormal(-7.75,.55),.00016,.00125));nrm=np.array([math.cos(a),math.sin(a),0]);tan=np.array([-math.sin(a),math.cos(a),0]);upv=np.array([0,0,1.]);c=nrm*R+np.array([0,0,z]);b0=len(V)
        for j in range(nv):
            th=(j/(nv-1))*math.pi/2
            for i in range(nu): ph=2*math.pi*i/nu;q=math.cos(th)*s_;sag=1+.22*(math.sin(ph)<0)*abs(math.sin(ph))*min(1,s_/.0008);V.append(tuple(c+tan*q*math.cos(ph)*(1+.12*math.sin(2*ph+k))+upv*q*math.sin(ph)*sag+nrm*(math.sin(th)*s_*.50-.00003)))
        F+=[(b0+j*nu+i,b0+j*nu+(i+1)%nu,b0+(j+1)*nu+(i+1)%nu,b0+(j+1)*nu+i) for j in range(nv-1) for i in range(nu)];F.append(tuple(b0+i for i in range(nu))[::-1])
    me=bpy.data.meshes.new('wbeads');me.from_pydata(V,[],F);me.update();S['beads']=obj('wbeads',me,S['watermat']);return S['beads']
def smooth(x): x=min(max(x,0),1); return x*x*(3-2*x)
def chrome(name='chrome',lo=.018,hi=.085):
    """plated brass that has been wiped a thousand times: near-mirror, a veil of smears, hairline wipe marks running round the pipe"""
    m=mat(name); setp(m,base=(.83,.84,.855),metal=1); noise_rough(m,lo,hi,scale=16,bump=.022,bscale=900,bdist=.00004)
    nt=m.node_tree;n=nt.nodes;l=nt.links;b=bsdf(m);r=b.inputs['Roughness'].links[0].from_socket;tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(60,60,2600);l.new(tc.outputs['Object'],mp.inputs[0]);t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1;t.inputs['Detail'].default_value=4;l.new(mp.outputs[0],t.inputs['Vector']);q=n.new('ShaderNodeMapRange');q.inputs['From Min'].default_value=.60;q.inputs['From Max'].default_value=.78;q.inputs['To Max'].default_value=.10;l.new(t.outputs[0],q.inputs[0]);a=n.new('ShaderNodeMath');a.operation='ADD';l.new(r,a.inputs[0]);l.new(q.outputs[0],a.inputs[1]);l.new(a.outputs[0],b.inputs['Roughness']);return m
def limestone():
    m=mat('stone');nt=m.node_tree;n=nt.nodes;l=nt.links;b=bsdf(m);tc=n.new('ShaderNodeTexCoord')
    mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,2.6,1);mp.inputs['Rotation'].default_value=(0,0,.35);l.new(tc.outputs['Object'],mp.inputs[0])
    a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=7;a.inputs['Detail'].default_value=9;a.inputs['Roughness'].default_value=.62;a.inputs['Distortion'].default_value=1.1;l.new(mp.outputs[0],a.inputs['Vector'])
    r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.30;e[0].color=(*srgb('#B9A68A'),1);e[1].position=.72;e[1].color=(*srgb('#E6DBC6'),1);x=e.new(.5);x.color=(*srgb('#D3C4AA'),1);l.new(a.outputs[0],r.inputs[0])
    f=n.new('ShaderNodeTexNoise');f.inputs['Scale'].default_value=140;f.inputs['Detail'].default_value=6;l.new(tc.outputs['Object'],f.inputs['Vector']);mr=n.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.86;mr.inputs['To Max'].default_value=1.1;l.new(f.outputs[0],mr.inputs[0]);hs=n.new('ShaderNodeHueSaturation');l.new(r.outputs[0],hs.inputs['Color']);l.new(mr.outputs[0],hs.inputs['Value'])
    v=n.new('ShaderNodeTexNoise');v.inputs['Scale'].default_value=5;v.inputs['Detail'].default_value=5;v.inputs['Distortion'].default_value=1.7;l.new(mp.outputs[0],v.inputs['Vector']);vr=n.new('ShaderNodeValToRGB');ve=vr.color_ramp.elements;ve[0].position=.485;ve[0].color=(0,0,0,1);ve[1].position=.515;ve[1].color=(0,0,0,1);vx=ve.new(.5);vx.color=(.5,.5,.5,1);l.new(v.outputs[0],vr.inputs[0]);mx=n.new('ShaderNodeMix');mx.data_type='RGBA';l.new(vr.outputs[0],mx.inputs[0]);l.new(hs.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*srgb('#F1EADB'),1);l.new(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.26;bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.0005;l.new(f.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal']);b.inputs['Coat Weight'].default_value=.25;b.inputs['Coat Roughness'].default_value=.12
    return m
ROWS=17
def build(tiles='zellige'):
    random.seed(4); np.random.seed(4)
    ch=chrome(); S['chrome']=ch
    # aged chrome near the outlet: limescale veil
    old=chrome('chrome_scaled',.05,.16); nt=old.node_tree;n=nt.nodes;l=nt.links;b=bsdf(old)
    tc=n.new('ShaderNodeTexCoord');no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=420;no.inputs['Detail'].default_value=9;no.inputs['Roughness'].default_value=.72;l.new(tc.outputs['Object'],no.inputs['Vector'])
    ge=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Object'],ge.inputs[0]);mr=n.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.0125;mr.inputs['From Max'].default_value=.0005;mr.inputs['To Min'].default_value=-.32;mr.inputs['To Max'].default_value=.10;l.new(ge.outputs[2],mr.inputs[0])
    ad=n.new('ShaderNodeMath');ad.operation='ADD';l.new(no.outputs[0],ad.inputs[0]);l.new(mr.outputs[0],ad.inputs[1])
    ra=n.new('ShaderNodeValToRGB');ra.color_ramp.elements[0].position=.55;ra.color_ramp.elements[1].position=.68;l.new(ad.outputs[0],ra.inputs[0])
    lime=n.new('ShaderNodeValue');lime.name='LIME';lime.outputs[0].default_value=1;mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';l.new(ra.outputs[0],mu.inputs[0]);l.new(lime.outputs[0],mu.inputs[1]);S['lime']=lime
    ls=n.new('ShaderNodeBsdfPrincipled');ls.inputs['Base Color'].default_value=(.62,.60,.55,1);ls.inputs['Roughness'].default_value=.75;bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.5;bu.inputs['Distance'].default_value=.0004;l.new(mu.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],ls.inputs['Normal'])
    ms=n.new('ShaderNodeMixShader');l.new(mu.outputs[0],ms.inputs[0]);l.new(b.outputs[0],ms.inputs[1]);l.new(ls.outputs[0],ms.inputs[2]);l.new(ms.outputs[0],n['Material Output'].inputs[0])
    dark=setp(mat('rubber'),base=(.02,.02,.022),rough=.55)
    # --- tap. base at (BX,0), arch in XZ plane, outlet above origin
    BX=.158;R=.079;rt=.0118; ztop=TIP.z+.030
    pts=[(BX,0,.05)]+[(BX,0,.05+(ztop-.05)*t) for t in (.33,.66,1)]
    arc=[(BX-R+R*math.cos(a),0,ztop+R*math.sin(a)) for a in np.linspace(0,math.pi,40)]
    pl=[(BX,0,.046)]+[(BX,0,z) for z in np.linspace(.06,ztop,10)[:-1]]+arc+[(0,0,z) for z in np.linspace(ztop,TIP.z+.018,4)[1:]]
    tube('neck',pl,rt,ch,seg=48,bez=False)
    # outlet: collar, knurl groove, aerator
    pr=[(0,.024),(rt+.0002,.024),(rt+.0012,.0232),(rt+.0014,.0145),(rt+.0008,.0140),(rt+.0008,.0131),(rt+.0014,.0126),(rt+.0013,.0012),(rt+.0006,.0002),(rt-.0012,0),(rt-.0021,.0004),(rt-.0024,.0022),(rt-.0030,.0026),(0,.0024)]
    o=revolve('aerator',pr,old,128,loc=TIP,bevel=.00022,sharp=25)
    # mesh insert (dark plastic with ribs) + central wetted boss where water gathers
    revolve('insert',[(0,.0014),(.0042,.0013),(.0044,.0018),(.0086,.0019),(.0088,.0032)],setp(mat('pl'),base=(.16,.165,.17),rough=.35),96,loc=TIP)
    for k in range(3): revolve(f'rib{k}',[(.0052+k*.0013,.0022),(.0052+k*.0013,.0011),(.0057+k*.0013,.0011),(.0057+k*.0013,.0022)],bpy.data.materials['pl'],72,loc=TIP)
    # body
    body=[(0,.0),(.0265,.0),(.0268,.0008),(.0268,.0040),(.0258,.0052),(.0212,.0058),(.0205,.0070),(.0205,.0720),(.0198,.0735),(.0148,.0760),(.0136,.0775),(.0134,.0830),(.0126,.0840),(0,.0840)]
    revolve('body',body,ch,128,loc=(BX,0,0),bevel=.0006,sharp=28)
    # side lever: hub + slim lever pointing up-right/back
    hub=bpy.data.objects.new('lever',None);bpy.context.scene.collection.objects.link(hub);hub.location=(BX,0,.047);hub.rotation_euler=(0,math.radians(90),math.radians(38))
    revolve('hub',[(0,.016),(.0125,.016),(.0125,.0345),(.0118,.0352),(.0128,.0358),(.0128,.0470),(.0116,.0482),(0,.0484)],ch,96,parent=hub,bevel=.0004,sharp=28)
    lev=tube('lv',[(-.004,0,.0415),(-.02,0,.0425),(-.045,0,.0455),(-.078,0,.0515)],.0042,ch,seg=32,parent=hub,radii=[1.15,1.05,.95,1.0]);
    S['lever']=hub
    # --- counter
    stone=limestone(); 
    box('counter',(1.5,.52,.03),(-.05,-.075,-.015),stone,bevel=.004,seg=4)
    box('counter_front',(1.5,.02,.25),(-.05,-.325,-.155),stone,bevel=.002)
    # --- basin: shallow oval stoneware
    cer=setp(mat('ceramic'),base=(.86,.845,.81),rough=.09,coat=.6,coat_rough=.03,spec=.5); 
    nn=80
    prof=[(0,BASIN_FLOOR-.0008),(.10,BASIN_FLOOR-.0006),(.42,BASIN_FLOOR),(.66,.0150),(.80,.0195),(.885,.0290),(.925,.0420),(.940,.0535),(.947,.0562),(.958,.0572),(.970,.0562),(.975,.0530),(.968,.0400),(.945,.0240),(.89,.0090),(.84,.0020),(.80,.0)]
    # densify
    p=np.array(prof);t=np.r_[0,np.cumsum(np.hypot(np.diff(p[:,0])*.17,np.diff(p[:,1])))];q=np.linspace(0,t[-1],nn)
    from scipy.interpolate import PchipInterpolator as P
    p2=np.c_[P(t,p[:,0])(q),P(t,p[:,1])(q)]
    me=bpy.data.meshes.new('basin');revolve_mesh(me,p2,160)
    co=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);a=np.arctan2(co[:,1],co[:,0]);rr=np.hypot(co[:,0],co[:,1]);e=2.35
    sc=(np.abs(np.cos(a)/.182)**e+np.abs(np.sin(a)/.128)**e)**(-1/e);co[:,0]=np.cos(a)*rr*sc;co[:,1]=np.sin(a)*rr*sc;me.vertices.foreach_set('co',co.ravel())
    obj('basin',me,cer,loc=(-.052,0,0))
    # drain
    revolve('drain',[(0,.0030),(.0140,.0030),(.0150,.0022),(.0150,.0012),(.0185,.0014),(.0195,.0004),(.0195,-.002)],ch,64,loc=(-.115,.03,BASIN_FLOOR),bevel=.0003)
    # --- wall: hand glazed tiles, every tile its own tilt and tone
    gl=mat('glaze');nt=gl.node_tree;n=nt.nodes;l=nt.links;b=bsdf(gl)
    oi=n.new('ShaderNodeObjectInfo');cr=n.new('ShaderNodeValToRGB');els=cr.color_ramp.elements;els[0].color=(*srgb('#CDBCA0'),1);els[1].color=(*srgb('#EADFCB'),1);x=els.new(.5);x.color=(*srgb('#DDCFB6'),1);l.new(oi.outputs['Random'],cr.inputs[0])
    tc=n.new('ShaderNodeTexCoord');nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=38;nz.inputs['Detail'].default_value=5;l.new(tc.outputs['Object'],nz.inputs['Vector']);hv=n.new('ShaderNodeHueSaturation');l.new(cr.outputs[0],hv.inputs['Color']);mrr=n.new('ShaderNodeMapRange');mrr.inputs['To Min'].default_value=.82;mrr.inputs['To Max'].default_value=1.1;l.new(nz.outputs[0],mrr.inputs[0]);l.new(mrr.outputs[0],hv.inputs['Value']);l.new(hv.outputs[0],b.inputs['Base Color'])
    nz2=n.new('ShaderNodeTexNoise');nz2.inputs['Scale'].default_value=26;nz2.inputs['Detail'].default_value=2;l.new(tc.outputs['Object'],nz2.inputs['Vector']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.0022;l.new(nz2.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    setp(gl,rough=.11,coat=.35,coat_rough=.04)
    WY=.185;tw,th,gap=.0605,.0605,.0026;bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(tw,.008,th),verts=bm.verts);bmesh.ops.bevel(bm,geom=[e for e in bm.edges],offset=.0014,segments=3,affect='EDGES');tm=bpy.data.meshes.new('tile');bm.to_mesh(tm);bm.free();tm.materials.append(gl);tm.polygons.foreach_set('use_smooth',[p.area<2e-4 for p in tm.polygons])
    for i in range(-13,14):
        for j in range(0,ROWS):
            o=bpy.data.objects.new('t',tm);bpy.context.scene.collection.objects.link(o);o.location=(i*(tw+gap)+.02,WY+random.uniform(-.0006,.0006),.004+th/2+j*(th+gap));o.rotation_euler=(random.gauss(0,.009),random.gauss(0,.004),random.gauss(0,.009))
    box('grout',(2,.01,1.4),(0,WY+.0065,.68),setp(mat('gr'),base=srgb('#C9BCA6'),rough=.9),bevel=0)
    return S
def build_glass(water=True,full=1.0):
    g=setp(mat('glass'),base=(.985,.995,.99),rough=0,trans=1,ior=1.48);H=GLASS_H
    out=[(0,.0004),(.0200,.0),(.0222,.0008),(.0232,.0030),(.0236,.0080),(.0239,.0200),(.0245,.0400),(.0256,.0600),(.0274,.0780),(.0284,H-.0006),(.0281,H)]
    inn=[(.0273,H),(.0269,H-.0006),(.0258,.0780),(.0239,.0600),(.0228,.0400),(.0221,.0200),(.0216,.0130),(.0195,.0098),(.0100,.0086),(0,.0084)]
    revolve('bayala',out+inn,g,160,loc=(0,0,BASIN_FLOOR))
    # handle
    hp=[(.0236,0,.060),(.034,0,.062),(.0425,0,.054),(.0425,0,.040),(.037,0,.029),(.0236,0,.026)]
    ho=tube('handle',hp,.0024,g,seg=24,loc=(0,0,BASIN_FLOOR));ho.rotation_euler=(0,0,math.radians(198))
    gold=setp(mat('gold'),base=(.86,.62,.30),metal=1,rough=.22)
    revolve('goldrim',[(.02745,H-.0052),(.02765,H-.0052),(.02845,H-.0009),(.02825,H-.0009)],gold,160,loc=(0,0,BASIN_FLOOR+.0001))
    if water:
        w=setp(mat('water'),base=(1,1,1),rough=0,trans=1,ior=1.333);S['watermat']=w;me=bpy.data.meshes.new('surface');S['surf']=obj('surface',me,w,loc=(0,0,BASIN_FLOOR));set_surface(None,full)
def inner_r(z): return np.interp(z,[.0084,.0098,.0130,.0200,.0400,.0600,.0780,GLASS_H-.0006,GLASS_H],[0,.0195,.0216,.0221,.0228,.0239,.0258,.0269,.0273])
def set_surface(eta,full=1.0,nr=180,seg=160,dense=False):
    """eta(r) -> height (m). Water body: bottom + wall (slightly inside the glass wall) + polar top grid."""
    lvl=.012+(GLASS_H-.0003-.012)*full; R=float(inner_r(lvl))+.00012
    zs=np.linspace(.0085,lvl,26); prof=[(0,.00835)]+[(float(inner_r(z))+.00012,z) for z in zs[1:]]
    r=R*(1-np.linspace(0,1,nr)**1.35);r=r[1:]
    if dense: r=np.unique(np.r_[r[r>.0052],np.linspace(0,.0052,130)])[::-1]      # the jet is steep: give it points
    men=(.0011*(1-(r/R)**6) if full>.97 else -.0*r+.0009*np.exp(-(R-r)/.0011))
    e=eta(r) if eta else 0*r
    prof+=[(float(a),float(lvl+b+c)) for a,b,c in zip(r,men,e)]
    if prof[-1][0]>1e-7: prof[-1]=(0,prof[-1][1])
    revolve_mesh(S['surf'].data,prof,seg)
    return lvl
# ---- drop
def fillet(r,z,A):
    r=r.copy();d=-z;f=(A-r)*np.exp(-(np.maximum(d,0)/.34)**1.0)*(d<2.2);return np.maximum(r,r+np.where(r<A,f,0))
def clean(r,z,n=150):
    s=np.r_[0,np.cumsum(np.hypot(np.diff(r),np.diff(z)))];k=np.r_[True,np.diff(s)>1e-6];q=np.linspace(0,s[-1],n);r=np.interp(q,s[k],r[k]);z=np.interp(q,s[k],z[k])
    for _ in range(3): r[1:-1]=.25*r[:-2]+.5*r[1:-1]+.25*r[2:];z[1:-1]=.25*z[:-2]+.5*z[1:-1]+.25*z[2:]
    return r,z
def pendant(u):
    """u in 0..1 growth by hanging length"""
    G=DR['grow'];x=min(max(u,0),1)*(len(G)-1);i=int(x);f=x-i;p=G[i]*(1-f)+G[min(i+1,len(G)-1)]*f;return p[:,0],p[:,1]
NPRE=18
def necking(k):
    """k in 0..NPRE frames of 12x slow motion up to the pinch."""
    F=DR['frames']
    if k<9:   # the solver rings for 9 frames while it leaves equilibrium: replace by a monotone stretch
        w=k/9;w=w*w*(3-2*w)*.35+w*.65;p=clean(*pendant(1.0));b=clean(*F[9][1][0]);return p[0]*(1-w)+b[0]*w,p[1]*(1-w)+b[1]*w
    i=min(int(k),NPRE-2);f=min(k-i,1)
    a=clean(*F[i][1][0]);b=clean(*F[i+1][1][0]);return a[0]*(1-f)+b[0]*f,a[1]*(1-f)+b[1]*f
# post-pinch: Rayleigh modes of the free drop, initial amplitudes from the simulated pinch shape
def _modes():
    r,z=clean(*DR['frames'][NPRE-1][1][0],n=600);ih=int(np.argmin(r[60:420]))+60;rl,zl=r[ih:],z[ih:];V=np.trapezoid(np.pi*rl**2,-zl);R=(3*V/4/np.pi)**(1/3);zc=np.trapezoid(np.pi*rl**2*zl,-zl)/V
    th=np.arctan2(rl,zl-zc);d=np.hypot(rl,zl-zc);o=np.argsort(th);th,d=th[o],d[o];c=np.cos(th);tq=np.linspace(0,np.pi,800);dq=np.interp(tq,th,d);A={}
    from numpy.polynomial.legendre import Legendre
    for n in range(2,13): A[n]=(2*n+1)/2*np.trapezoid((dq-R)*Legendre.basis(n)(np.cos(tq))*np.sin(tq),tq)
    return R,zc,A
R0,ZC,AM=_modes()
def free_drop(t):
    """t seconds (real) after pinch. returns r,z(mm, relative to its centre)"""
    from numpy.polynomial.legendre import Legendre
    th=np.linspace(0,np.pi,150);d=np.full(150,R0);rho,sig,nu=1000,.072,6e-6
    for n,a in AM.items():
        w=math.sqrt(n*(n-1)*(n+2)*sig/(rho*(R0*1e-3)**3));g=(n-1)*(2*n+1)*nu/(R0*1e-3)**2;d=d+a*math.exp(-g*t)*math.cos(w*t)*Legendre.basis(n)(np.cos(th))
    return d*np.sin(th),d*np.cos(th)
def residual(t):
    """liquid left on the outlet after pinch: recoils into a shallow cap and rings"""
    A=DR['A'];L=.62+1.75*math.exp(-t/.0035)+.34*math.exp(-t/.030)*math.cos(2*math.pi*t/.0115+.6);w=math.exp(-t/.0040)
    s=np.linspace(0,1,90);cap=A*np.sqrt(np.maximum(1-s**2.2,0));neck=A*np.exp(-s*L/.42)*(1-s**8)+.28*(1-s**6)*0
    return cap*(1-w)+np.maximum(neck,.16*np.sqrt(np.maximum(1-s**6,0)))*w,-s*L
def drop_obj(i): 
    k=f'drop{i}'
    if k not in S: me=bpy.data.meshes.new(k);S[k]=obj(k,me,S['watermat'],loc=TIP)
    return S[k]
def put(i,r,z,dz=0,cap_top=False):
    o=drop_obj(i);o.hide_render=False;p=[(max(a,0)*1e-3,(b+dz)*1e-3) for a,b in zip(r,z)]
    p[-1]=(0,p[-1][1]);
    if not cap_top: p[0]=(0,p[0][1])
    else: p=[(0,p[0][1]+1.55e-3),(p[0][0]*.98,p[0][1]+1.5e-3)]+p
    revolve_mesh(o.data,p,96);return o
def hide(i): drop_obj(i).hide_render=True
G_=9.81*.72
def drop_state(phase,x):
    """phase 'grow' x=0..1 | 'neck' x=0..NPRE | 'fall' x=seconds after pinch. returns centre z of falling drop (m) or None"""
    if phase=='grow': r,z=pendant(x);put(0,r,z,cap_top=True);hide(1);return None
    if phase=='neck':
        r,z=necking(x);r=fillet(r,z,DR['A']);put(0,r,z,cap_top=True);hide(1);return None
    r,z=residual(x);put(0,r,z,cap_top=True)
    v0=.045;c=ZC*1e-3-v0*x-.5*G_*x*x;r,z=free_drop(x);put(1,r,z,dz=c*1e3);return TIP.z+c
# ---- capillary-gravity rings in the glass (Bessel modes, zero-slope wall)
from scipy.special import j0,jn_zeros
class Rings:
    def __init__(s,R=.0270,n=70,amp=.0030,w=.0030,h=.07):
        k=np.r_[jn_zeros(1,n)]/R;s.k=k;s.R=R;s.w=np.sqrt((9.81*k+.072/1000*k**3)*np.tanh(k*h));q=np.linspace(0,R,2000)
        f=-(1-(q/w)**2)*np.exp(-(q/w)**2);s.a=np.array([2/(R*R*j0(ki*R)**2)*np.trapezoid(f*j0(ki*q)*q,q) for ki in k])*amp;s.g=2*1.6e-6*k**2+3.2
    def __call__(s,t):
        if t<=0: return None
        e=np.exp(-s.g*t);A=s.a*e;ws=s.w*t
        co=A*np.cos(ws)*np.exp(-t/.02)*.5+A*np.sin(ws)
        return lambda r:(co[None]*j0(np.outer(r,s.k))).sum(1)
RINGS=Rings()
# ---- light: 0 = last year's evening, 1 = this morning
def lights():
    S['bg']=world('modern_bathroom',1,rot=math.radians(110))
    # the window is a real one, four panes and a cross: that is what the drop and the chrome carry in them
    S['key']=[];wc,tg=Vector((-.95,-.30,.62)),Vector((.05,.02,.12));q=(tg-wc).to_track_quat('-Z','Y')
    for sx in(-1,1):
        for sy in(-1,1): p=wc+q@Vector((sx*.1425,sy*.2425,0));o=area('window',p,p+(tg-wc),.255,3.5,sy=.455,color=(1,.97,.93));S['key'].append(o)
    S['ceil']=area('ceiling',(.12,-.22,.95),(.05,.03,.05),.16,5,color=(1,.77,.50))
    S['fill']=area('fill',(.55,-.75,.45),(.04,0,.1),.7,1.5,color=(.9,.95,1))
    S['sun']=sun('sun',(.80,.62,-.52),0,color=(1,.86,.66),angle=1.1)
    # gobo: window mullions + leaves for the sun only
    gm=setp(mat('gobo'),base=(.02,.02,.02),rough=1)
    gx=-1.35
    piv=Vector((gx,-1.05,1.0))
    d=Vector((.80,.62,-.52)).normalized();root=bpy.data.objects.new('gobo',None);bpy.context.scene.collection.objects.link(root);root.location=Vector((.0,.18,.26))-d*1.3;root.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    def pl(w,h,x,y):
        me=bpy.data.meshes.new('g');me.from_pydata([(x-w/2,y-h/2,0),(x+w/2,y-h/2,0),(x+w/2,y+h/2,0),(x-w/2,y+h/2,0)],[],[(0,1,2,3)]);o=obj('g',me,gm,parent=root,smooth=False);o.visible_camera=False;o.visible_glossy=False;o.visible_diffuse=False;o.visible_transmission=False
    W,H=.34,.40
    pl(3,1.5,0,H/2+.75);pl(3,1.5,0,-H/2-.75);pl(1.5,H,W/2+.75,0);pl(1.5,H,-W/2-.75,0);pl(.012,H,0,0);pl(W,.012,0,.06)
    random.seed(9)
    for i in range(26):
        a=random.uniform(-1.1,.5);x=-W/2+random.random()*W*.62;y=-H/2+random.random()**1.6*H*.75;w,h=random.uniform(.012,.02),random.uniform(.045,.08)
        vs=[(math.cos(t)*w*(1-.55*abs(math.sin(t))),math.sin(t)*h,0) for t in np.linspace(0,2*math.pi,18,endpoint=False)];vs=[(x+c*math.cos(a)-s_*math.sin(a),y+c*math.sin(a)+s_*math.cos(a),.01) for c,s_,_ in vs]
        me=bpy.data.meshes.new('leaf');me.from_pydata(vs,[],[tuple(range(18))]);o=obj('leaf',me,gm,parent=root,smooth=False);o.visible_camera=False;o.visible_glossy=False;o.visible_diffuse=False;o.visible_transmission=False
    S['gobo']=root
def cards():
    k=setp(mat('card'),base=(.012,.012,.014),rough=1)
    for nm,sz,loc in(('cl',(.002,.30,.9),(-.42,-.62,.35)),('cr',(.002,.42,.9),(.62,-.30,.35)),('cc',(.34,.002,.55),(.02,-1.0,.40))):
        o=box(nm,sz,loc,k,bevel=0);o.visible_camera=False;o.visible_diffuse=False;o.visible_shadow=False;o.visible_transmission=False
def light_state(n,sunp=None,flick=0):
    """n 0..1 evening->morning. sunp: sun sweep parameter 0..1 or None"""
    b,m,mx=S['bg'];lerp=lambda a,b:a+(b-a)*n
    b.inputs[1].default_value=lerp(.10,.40);mx.inputs[7].default_value=(lerp(1,.96),lerp(.76,.98),lerp(.52,1),1)
    for k_ in S['key']: k_.data.energy=lerp(.25,6.5)/4;k_.data.color=(lerp(.55,1),lerp(.68,.975),lerp(1,.94))
    S['ceil'].data.energy=lerp(4.6,.2);S['fill'].data.energy=lerp(.30,.45)
    S['sun'].data.energy=lerp(0,13)
def dress():
    """quiet, lived-in: amber soap bottle, folded towel"""
    am=setp(mat('amber'),base=(.62,.24,.05),rough=.06,trans=.82,ior=1.45);bl=setp(mat('pump'),base=(.03,.03,.032),rough=.35)
    L=(-.205,.112,0)
    revolve('bottle',[(0,.001),(.028,.001),(.0305,.004),(.0305,.098),(.0285,.106),(.018,.113),(.0125,.117),(.0125,.126),(0,.126)],am,96,loc=L,bevel=.0008)
    revolve('liquid',[(0,.004),(.0285,.004),(.0285,.072),(0,.072)],setp(mat('soap'),base=(.40,.13,.02),rough=.3),64,loc=L)
    revolve('cap',[(0,.118),(.0145,.118),(.0145,.133),(.006,.1345),(.0045,.136),(.0045,.156),(.0095,.157),(.0095,.165),(0,.166)],bl,64,loc=L,bevel=.0005)
    t=tube('noz',[(0,0,.161),(.018,-.006,.161),(.036,-.012,.159),(.040,-.0135,.153)],.0036,bl,loc=L)
    lab=setp(mat('label'),base=srgb('#EFE6D6'),rough=.8)
    me=bpy.data.meshes.new('lab');a=np.linspace(-1.75,-.55,24);vs=[(.03075*math.cos(x),.03075*math.sin(x),z) for z in (.030,.078) for x in a];me.from_pydata(vs,[],[(i,i+1,i+25,i+24) for i in range(23)]);obj('lab',me,lab,loc=L)

PH=dict(w=.0745,h=.1575,d=.0082,r=.0135)
def rounded(w,h,r,n=14):
    P_=[]
    for cx,cy,a in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1): t=math.radians(a+90*i/n);P_.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return P_
def slab(name,w,h,r,z0,z1,m,parent,bevel=.0006):
    p=rounded(w,h,r);n=len(p);vs=[(x,y,z0) for x,y in p]+[(x,y,z1) for x,y in p];fs=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);o=obj(name,me,m,parent=parent,smooth=False)
    if bevel: b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=4;b.limit_method='ANGLE';b.angle_limit=math.radians(50)
    return o
def phone(base=(.166,-.074,0),lean=20,yaw=7):
    e=bpy.data.objects.new('phone',None);bpy.context.scene.collection.objects.link(e)
    e.rotation_euler=(math.radians(90-lean),0,math.radians(yaw));e.location=Vector(base)+Vector((0,0,.0008))
    al=setp(mat('ti'),base=(.10,.105,.115),metal=1,rough=.32);gl=setp(mat('phglass'),base=(.004,.004,.005),rough=.03,spec=.5)
    y=PH['h']/2
    a=slab('frame',PH['w'],PH['h'],PH['r'],-PH['d'],0,al,e,.0012);a.location=(0,y,0)
    b=slab('screen',PH['w']-.0022,PH['h']-.0022,PH['r']-.0011,-.0002,.0003,gl,e,.0002);b.location=(0,y,0)
    for k,(yy,hh) in enumerate(((.108,.017),(.085,.017))): c=box('btn%d'%k,(.0008,hh,.0028),(-PH['w']/2-.0002,yy,-PH['d']/2),al,bevel=.0003,parent=e)
    S['phone']=e;return e
SW,SH=PH['w']-.0050,PH['h']-.0050
def screen_corners():
    """image-space corners (tl,tr,br,bl) of the lit display area"""
    bpy.context.view_layer.update();M=S['phone'].matrix_world;y=PH['h']/2
    return [project(M@Vector((sx*SW/2,y+sy*SH/2,.0003)))[:2] for sx,sy in((-1,1),(1,1),(1,-1),(-1,-1))]
CAM_PHOTO=dict(loc=(.004,-.345,.205),target=(.046,.0,.1420),lens=42)
CAM_MACRO=dict(loc=(-.012,-.20,.160),target=(.0,0,.1472),lens=238)
CAM_GLASS=dict(loc=(-.014,-.232,.178),target=(.0,0,.0925),lens=124)
CAM_WIDE=dict(loc=(.075,-.40,.200),target=(.092,-.03,.1150),lens=45)
