"""Hero props, all original geometry. Each returns a root empty whose origin is the item's resting contact point."""
from lib import *
import random
def M():
    """material library"""
    d={}
    d['chrome']=smudge(mat('chrome',(.86,.87,.88,1),.05,1),.10,9)
    d['nickel']=smudge(mat('nickel',(.62,.57,.50,1),.24,1,Anisotropic=.5),.14,22)
    d['steel_dark']=smudge(mat('steel_dark',(.18,.18,.19,1),.35,1),.15,20)
    d['brass']=smudge(mat('brass',(.86,.60,.27,1),.14,1),.16,12)
    d['black']=mat('black',(.012,.012,.014,1),.35)
    d['rubber']=mat('rubber',(.02,.02,.022,1),.7)
    d['cavity']=mat('cavity',(.03,.032,.035,1),.8)
    d['enamel']=smudge(mat('enamel',(.80,.80,.785,1),.16,0,**{'Coat Weight':.6,'Coat Roughness':.05}),.10,7)
    d['porcelain']=mat('porcelain',(.86,.84,.80,1),.10,0,**{'Coat Weight':.5})
    d['orange']=smudge(mat('orange',ORANGE,.28,0,**{'Coat Weight':1,'Coat Roughness':.06}),.08,10)
    d['navy']=smudge(mat('navy',NAVY,.38,0,**{'Coat Weight':.4}),.1,10)
    d['red_ring']=mat('red_ring','#A8322B',.4); d['blue_ring']=mat('blue_ring','#2B5C9A',.4)
    d['teal']=mat('teal','#1FA5A0',.18,0,**{'Coat Weight':1,'Coat Roughness':.04}); d['white_gloss']=mat('white_gloss',(.85,.85,.84,1),.15,0,**{'Coat Weight':1})
    d['glassdark']=mat('glassdark',(.01,.012,.015,1),.03,0,**{'Coat Weight':1})
    g=bpy.data.materials.get('water')
    if not g:
        g=bpy.data.materials.new('water'); g.use_nodes=True; b=g.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=1; b.inputs['Roughness'].default_value=0; b.inputs['IOR'].default_value=1.33; b.inputs['Base Color'].default_value=(1,1,1,1)
    d['water']=g
    d['acplastic']=ac_plastic(); return d
def ac_plastic():
    """ABS shell; object property 'dust' 0..1 drives a grey-brown film on up-facing faces + streaks"""
    m=bpy.data.materials.get('acplastic')
    if m: return m
    m=mat('acplastic',(.83,.825,.80,1),.34,0,**{'Coat Weight':.15}); t=NT(m); b=t.n['Principled BSDF']
    at=t.add('ShaderNodeAttribute',attribute_type='OBJECT',attribute_name='dust'); co=t.add('ShaderNodeTexCoord')
    n=t.add('ShaderNodeTexNoise',inp={'Vector':co.outputs['Object'],'Scale':5.5,'Detail':10,'Roughness':.72}); fine=t.add('ShaderNodeTexNoise',inp={'Vector':co.outputs['Object'],'Scale':160,'Detail':3})
    ge=t.add('ShaderNodeNewGeometry'); sx=t.add('ShaderNodeSeparateXYZ',inp={'Vector':ge.outputs['Normal']}); so=t.add('ShaderNodeSeparateXYZ',inp={'Vector':co.outputs['Object']})
    up=t.add('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP',inp={'Value':sx.outputs[2],'From Min':.05,'From Max':.75,'To Min':.0,'To Max':.62})
    hi=t.add('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP',inp={'Value':so.outputs[2],'From Min':.13,'From Max':.285,'To Min':.0,'To Max':.24}); lo=t.add('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP',inp={'Value':so.outputs[2],'From Min':.10,'From Max':.0,'To Min':.0,'To Max':.30})
    a1=t.add('ShaderNodeMath',operation='ADD',inp={0:up.outputs[0],1:hi.outputs[0]}); a2=t.add('ShaderNodeMath',operation='ADD',inp={0:a1.outputs[0],1:lo.outputs[0]})
    r=t.add('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP',inp={'Value':n.outputs[0],'From Min':.38,'From Max':.66,'To Min':.25,'To Max':1.25}); g=t.add('ShaderNodeMapRange',inp={'Value':fine.outputs[0],'From Min':.3,'From Max':.7,'To Min':.75,'To Max':1.2})
    p0=t.add('ShaderNodeMath',operation='MULTIPLY',inp={0:r.outputs[0],1:a2.outputs[0]}); p=t.add('ShaderNodeMath',operation='MULTIPLY',inp={0:p0.outputs[0],1:g.outputs[0]}); q=t.add('ShaderNodeMath',operation='MULTIPLY',use_clamp=True,inp={0:p.outputs[0],1:at.outputs['Fac']})
    mx=t.add('ShaderNodeMix',data_type='RGBA'); t.l.new(q.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=(.80,.80,.785,1); mx.inputs[7].default_value=(.23,.175,.115,1); t.l.new(mx.outputs[2],b.inputs['Base Color'])
    ro=t.add('ShaderNodeMapRange',inp={'Value':q.outputs[0],'To Min':.26,'To Max':.92}); t.l.new(ro.outputs[0],b.inputs['Roughness'])
    fn=t.add('ShaderNodeTexNoise',inp={'Vector':co.outputs['Object'],'Scale':900,'Detail':2}); bp=t.add('ShaderNodeBump',inp={'Strength':.05,'Distance':.0004,'Height':fn.outputs[0]}); t.l.new(bp.outputs[0],b.inputs['Normal']); return m
def faucet(col,d,name='faucet'):
    r=empty(name,col); c=d['chrome']
    lathe(name+'_body',[(.034,0),(.034,.004),(.031,.0075),(.0265,.009),(.0245,.012),(.0245,.118),(.0255,.121),(.0255,.124),(.0245,.127),(.0245,.150),(.0238,.153)],col,c,72,r)
    lathe(name+'_cap',[(.0243,.1545),(.0252,.156),(.0252,.176),(.0245,.179),(.022,.1805),(0,.1805)],col,c,72,r)
    P=[(0,-.018,.098),(0,-.05,.112),(0,-.088,.1155),(0,-.118,.106),(0,-.131,.090)]
    tube(name+'_spout',P,lambda u:.0145-.0018*u,col,c,32,r,14)
    a=lathe(name+'_aer',[(.0132,0),(.0142,.002),(.0142,.012),(.0125,.014)],col,c,48,r); a.matrix_local=Matrix.Translation((0,-.1355,.0815))@Matrix.Rotation(math.radians(-22),4,'X')
    k=lathe(name+'_mesh',[(0,.001),(.0115,.001)],col,d['cavity'],32,r); k.matrix_local=a.matrix_local
    # flat paddle lever
    pr=[(-.0055,0),(.0055,0),(.0055,.0032),(-.0055,.0032)]
    lv=empty(name+'_lever',col,(0,0,.166),r); L=box(name+'_paddle',(.016,.075,.0055),(0,.052,.007),col,c,.0024,4,lv); L.rotation_euler=(math.radians(10),0,0)
    r['h']=.1805; r['tip']=(0,-.1375,.080); return r
def ac(col,d,name='ac',W=.82,dust=.9,open_=34):
    """split indoor unit. origin = bottom centre"""
    r=empty(name,col); m=d['acplastic']; H=.285; D=.205
    y0,y1=-D/2,D/2
    # body: back flat, top flat, curved front, lower front chamfer holding the outlet
    pr=[(y1,0),(y1,H),(y0+.035,H)]
    for i in range(9): a=math.radians(90+i*10); pr.append((y0+.035+.035*math.cos(a),H-.035+.035*math.sin(a)))
    pr+=[(y0-.004,H*.62),(y0-.002,H*.44),(y0+.006,.092),(y0+.018,.070)]
    body=extrude_x(name+'_shell',pr+[(y0+.085,.014),(y0+.10,0)],W,col,m,.007,4,r,22)
    # end caps slightly proud, give the seam line
    for s in(-1,1):
        e=extrude_x(f'{name}_end{s}',[(y+(.0016 if y<0 else 0),z) for y,z in pr]+[(y0+.083,.012),(y0+.10,-.0008)],.052,col,m,.007,4,r,22); e.location.x=s*(W/2-.0245); e.scale=(1,1.008,1.004)
    # outlet: dark recess, vanes, flap
    n=Vector((0,-(.070-.014),-(.085-.018))).normalized(); mid=Vector((0,y0+.0515,.042)); ang=math.atan2(.056,.067)
    rec=box(name+'_outlet',(W-.13,.074,.006),mid+Vector((0,-.0012,-.0012)),col,d['cavity'],0,0,r); rec.rotation_euler=(-ang,0,0)
    for i in range(13): 
        v=box(f'{name}_v{i}',(.0022,.058,.012),mid+Vector((-(W-.19)/2+i*(W-.19)/12,-.002,-.002)),col,d['black'],0,0,r); v.rotation_euler=(-ang,0,math.radians(8))
    h=empty(name+'_flap',col,(0,y0+.0165,.0715),r); fl=extrude_x(name+'_flapm',[(0,0),(.001,-.0045),(.030,-.0105),(.062,-.0085),(.0665,-.0035),(.062,-.0025),(.030,-.004)],W-.125,col,m,.0018,2,h,30); h.rotation_euler=(-ang-math.radians(open_),0,0); h['rest']=-ang
    # front panel seam + top intake grille
    box(name+'_seam',(W-.11,.004,.0016),(0,y0-.0012,H*.44),col,d['cavity'],0,0,r)
    for i in range(17): box(f'{name}_g{i}',(W-.15,.0042,.004),(0,y0+.055+i*.0082,H-.0008),col,d['cavity'],0,0,r)
    box(name+'_led',(.034,.0015,.013),(W/2-.125,y0-.0037,H*.315),col,d['glassdark'],.001,2,r)
    # copper stub + drain on the right rear
    for o in r.children_recursive: o['dust']=float(dust)
    r['h']=H; return r
def set_dust(root,v):
    for o in root.children_recursive: o['dust']=float(v)
def handle(col,d,name='handle'):
    """lever on long plate, lying on its back; origin under plate centre. plate long axis = Y"""
    r=empty(name,col); m=d['nickel']
    pl=box(name+'_plate',(.043,.232,.0075),(0,0,.0038),col,m,.0035,4,r)
    lathe(name+'_rose',[(.0195,0),(.0195,.004),(.0135,.0075),(.0115,.030),(.0115,.034)],col,m,48,r,(0,.052,.0075))
    lv=empty(name+'_lv',col,(0,.052,.0075),r)
    tube(name+'_lever',[(0,0,.036),(.018,0,.041),(.045,-.001,.042),(.085,.002,.040),(.118,.006,.0375)],lambda u:.0098-.0022*math.sin(u*1.6),col,m,28,lv,12)
    kh=lathe(name+'_key',[(0,.0002),(.0085,.0002),(.0085,-.001)],col,d['black'],32,r,(0,-.032,.0078)); box(name+'_slot',(.0035,.020,.0004),(0,-.044,.0077),col,d['black'],0,0,r)
    for s in(-1,1): 
        sc=lathe(f'{name}_sc{s}',[(.0052,0),(.0052,.0012),(.0038,.0024),(0,.0026)],col,m,24,r,(0,s*.103,.0074)); box(f'{name}_sl{s}',(.0075,.0012,.0006),(0,s*.103,.0100),col,d['black'],0,0,r)
    r['h']=.0075; return r
def hose(col,d,name='hose',head=True,hang=.29):
    """bidet hose (shattaf): ribbed chrome conduit. Origin on the shelf it rests on; the hanging half swings from r['piv']"""
    r=empty(name,col); rib=lambda n:(lambda u:.0068+.0011*(1 if int(u*n)%2 else -1))
    A=[(-.24,.03,.008),(-.12,.055,.008),(0,.02,.008),(.09,-.045,.008),(.132,-.092,.008),(.148,-.114,.001)]
    B=[(0,0,0),(.0035,-.0065,-.028),(.002,-.007,-hang*.35),(-.004,-.005,-hang*.7),(0,-.006,-hang)]
    pv=empty(name+'_piv',col,A[-1],r); r['piv']=pv.name
    def ribbed(nm,pts,par,n):
        P=catmull(pts,44); t=tube(nm,P,rib(n),col,d['chrome'],14,par,0); t.modifiers.clear(); t.modifiers.new('es','EDGE_SPLIT').split_angle=math.radians(40); return P
    P=ribbed(name+'_a',A,r,250); Q=ribbed(name+'_b',B,pv,190)
    lathe(name+'_nut',[(.0085,0),(.0115,.001),(.0115,.016),(.0085,.020)],col,d['chrome'],6,r).matrix_local=Matrix.Translation(P[0])@(P[1]-P[0]).to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Translation((0,0,-.012))
    if head: sprayhead(col,d,name+'_head',pv,Q[-1],(Q[-1]-Q[-6]).normalized())
    r['h']=.016; return r
def sprayhead(col,d,name,parent,loc,axis):
    h=empty(name,col,loc,parent); h.rotation_mode='QUATERNION'; h.rotation_quaternion=Vector(axis).to_track_quat('Z','Y')
    w=d['white_gloss']; lathe(name+'_grip',[(.0075,-.004),(.0095,.004),(.0125,.018),(.0135,.055),(.0125,.082),(.0115,.090)],col,w,40,h)
    tube(name+'_neck',[(0,0,.086),(0,-.004,.102),(0,-.018,.114),(0,-.034,.118)],lambda u:.0118+.0035*u,col,w,32,h,8)
    k=lathe(name+'_rose',[(.0155,0),(.0175,.002),(.0175,.006),(.0145,.008),(0,.008)],col,d['chrome'],40,h); k.matrix_local=Matrix.Translation((0,-.034,.118))@Matrix.Rotation(math.radians(82),4,'X')
    tg=box(name+'_trig',(.010,.006,.050),(0,.0165,.060),col,d['chrome'],.0024,3,h); tg.rotation_euler=(math.radians(-9),0,0); return h
def heater(col,d,name='heater',L=.74,R=.205):
    """horizontal storage heater; origin = lowest line, axis = X"""
    r=empty(name,col); b=empty(name+'_b',col,(0,0,R),r); e=d['enamel']
    pr=[(0,-L/2),(R*.62,-L/2),(R*.80,-L/2+.006),(R*.93,-L/2+.022),(R*.985,-L/2+.048),(R,-L/2+.075),(R,L/2-.075),(R*.985,L/2-.048),(R*.93,L/2-.022),(R*.80,L/2-.006),(R*.62,L/2),(0,L/2)]
    o=lathe(name+'_tank',pr,col,e,96,b); o.rotation_euler=(0,math.radians(90),0); o.modifiers['es'].split_angle=math.radians(60)
    for s in(-1,1):
        g=lathe(f'{name}_band{s}',[(R+.0004,-.002),(R+.0018,-.0015),(R+.0018,.0015),(R+.0004,.002)],col,d['steel_dark'],96,b); g.rotation_euler=(0,math.radians(90),0); g.location.x=s*(L/2-.085); g.data.polygons
    c=lathe(name+'_ctrl',[(0,0),(.075,0),(.082,.004),(.082,.014),(.072,.022),(.03,.024),(.028,.040),(.024,.044),(0,.045)],col,d['white_gloss'],64,b,(0,0,0)); c.matrix_local=Matrix.Translation((L/2-.002,0,0))@Matrix.Rotation(math.radians(90),4,'Y')
    k=box(name+'_mark',(.002,.004,.020),(L/2+.0435,0,.012),col,d['red_ring'],0,0,b)
    for s,m in((-1,'blue_ring'),(1,'red_ring')):
        p=empty(f'{name}_p{s}',col,(L*.18*s,-.03,-R+.003),b)
        lathe(f'{name}_pipe{s}',[(.0135,.01),(.0135,-.045),(.0115,-.047),(.0115,-.048),(0,-.048)],col,d['brass'],32,p); lathe(f'{name}_col{s}',[(.0205,.006),(.0205,-.008),(.0175,-.010),(0,-.010)],col,d[m],40,p)
        p.matrix_local=Matrix.Rotation(math.radians(-62),4,'X')@Matrix.Translation((L*.18*s,0,-R+.004))
    r['h']=2*R; r['R']=R; return r
def toycar(col,d,name='car',s=1.0):
    """chunky die-cast toy, 12 cm. origin = wheels contact, faces +X"""
    r=empty(name,col); t=d['teal']; w=d['white_gloss']
    pr=[(-.058,.013),(.058,.013),(.0605,.020),(.0595,.030),(.052,.0335),(.030,.0355),(.019,.0365),(-.050,.0365),(-.0585,.033),(-.0605,.022)]
    b=extrude_x(name+'_body',pr,.050,col,t,.0045,4,r,18); b.rotation_euler=(0,0,math.radians(90)); b.scale=(1,-1,1)
    pc=[(-.040,.034),(.026,.034),(.010,.0565),(-.030,.0565)]
    c=extrude_x(name+'_cab',pc,.042,col,w,.0055,4,r,18); c.rotation_euler=(0,0,math.radians(90)); c.scale=(1,-1,1)
    for sy in(-1,1):
        g=[(-.031,.0375),(-.006,.0375),(-.006,.052),(-.0265,.052)]; g2=[(-.002,.0375),(.0165,.0375),(.0065,.052),(-.002,.052)]
        for i,q in enumerate((g,g2)): mesh(f'{name}_win{sy}{i}',[(x,sy*.0214,z) for x,z in q],[(0,1,2,3)],col,d['glassdark'],False).parent=r
    mesh(name+'_ws',[(.0225,-.017,.0385),(.0225,.017,.0385),(.0112,.0155,.0545),(.0112,-.0155,.0545)],[(0,1,2,3)],col,d['glassdark'],False).parent=r
    W=[]
    for i,(x,y) in enumerate([(.036,.0245),(.036,-.0245),(-.036,.0245),(-.036,-.0245)]):
        e=empty(f'{name}_wh{i}',col,(x,y,.0135),r); o=lathe(f'{name}_ty{i}',[(.004,-.0062),(.0118,-.0062),(.0135,-.0045),(.0135,.0045),(.0118,.0062),(.004,.0062)],col,d['rubber'],40,e); o.rotation_euler=(math.radians(90),0,0)
        h=lathe(f'{name}_hub{i}',[(0,-.0068),(.0072,-.0068),(.0072,.0068),(0,.0068)],col,d['chrome'],24,e); h.rotation_euler=(math.radians(90),0,0); W.append(e)
    for s2 in(-1,1): 
        h=lathe(f'{name}_hl{s2}',[(0,.003),(.0048,.0022),(.0055,0)],col,w,24,r); h.matrix_local=Matrix.Translation((.0598,s2*.0155,.0255))@Matrix.Rotation(math.radians(90),4,'Y')
    r.scale=(s,)*3; r['h']=.0565*s; r['wheels']=[w.name for w in W]; return r
def phone(col,d,name='phone',screen=None):
    """origin = centre of back; screen faces +Z, top = +Y"""
    r=empty(name,col); w,h,t=.0735,.156,.0082; import bmesh
    def rr(w,h,rad,z,n=10):
        o=[]
        for cx,cy,a0 in((w/2-rad,h/2-rad,0),(-w/2+rad,h/2-rad,90),(-w/2+rad,-h/2+rad,180),(w/2-rad,-h/2+rad,270)):
            for i in range(n+1): a=math.radians(a0+90*i/n); o.append((cx+rad*math.cos(a),cy+rad*math.sin(a),z))
        return o
    a=rr(w,h,.0125,0); b=rr(w,h,.0125,t); n=len(a)
    o=mesh(name+'_body',a+b,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],col,d['steel_dark']); bevel(o,.0018,4,40); o.parent=r
    g=rr(w-.0022,h-.0022,.0114,t+.0002); q=mesh(name+'_glass',g,[tuple(range(n))],col,d['glassdark'],False); q.parent=r
    sw,sh=w-.0052,h-.0052; s=rr(sw,sh,.0100,t+.00035); sc=mesh(name+'_screen',s,[tuple(range(n))],col,screen or d['glassdark'],False); sc.parent=r
    uv=sc.data.uv_layers.new(name='UVMap'); 
    for l in sc.data.loops: v=sc.data.vertices[l.vertex_index].co; uv.data[l.index].uv=(v.x/sw+.5,v.y/sh+.5)
    r['h']=t; r['aspect']=sh/sw; return r
def screen_mat(name,path,seq=None,strength=1.6):
    """emissive screen under glass. seq=(frames,start_frame) for an image sequence"""
    m=bpy.data.materials.new(name); m.use_nodes=True; t=NT(m); b=t.n['Principled BSDF']; i=bpy.data.images.load(path); tx=t.add('ShaderNodeTexImage',image=i,extension='EXTEND')
    if seq: i.source='SEQUENCE'; u=tx.image_user; u.frame_duration,u.frame_start=seq; u.frame_offset=0; u.use_auto_refresh=True; u.use_cyclic=False
    b.inputs['Base Color'].default_value=(.005,.005,.006,1); b.inputs['Roughness'].default_value=.04; b.inputs['Coat Weight'].default_value=1; b.inputs['Coat Roughness'].default_value=.02
    t.l.new(tx.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=strength; return m
def coin(col,d,name='coin',R=.0165):
    """stylised 'one riyal' token (not a currency reproduction). origin=centre, axis=Z"""
    r=empty(name,col); m=d['brass']; s=d['nickel']; h=.0026
    lathe(name+'_rim',[(R*.70,-h*.36),(R*.93,-h*.36),(R*.93,-h/2),(R*.985,-h/2),(R,-h*.36),(R,h*.36),(R*.985,h/2),(R*.93,h/2),(R*.93,h*.36),(R*.70,h*.36)],col,m,96,r)
    lathe(name+'_core',[(0,-h*.34),(R*.70,-h*.34),(R*.70,h*.34),(0,h*.34)],col,s,96,r)
    for sg in(1,-1):
        for tx,sz,y in(('١',R*1.05,R*.17),('ريال',R*.50,-R*.36)):
            o=to_mesh(text3d(name+tx+str(sg),tx,'Rubik.ttf',sz,col,s,700,.00022,.00006,6)); o.parent=r
            o.matrix_local=(Matrix.Rotation(math.pi,4,'Y') if sg<0 else Matrix())@Matrix.Translation((0,y,h*.36+.0001))
    r['R']=R; r['h']=h; return r
def dallah(col,d,name='dallah'):
    """Saudi coffee pot"""
    r=empty(name,col); m=d['brass']
    lathe(name+'_body',[(.046,0),(.050,.003),(.049,.008),(.058,.030),(.063,.052),(.060,.076),(.047,.104),(.036,.128),(.0335,.146),(.038,.160),(.044,.172),(.0455,.176),(.0435,.178)],col,m,72,r)
    lathe(name+'_lid',[(.0445,.1785),(.0455,.181),(.040,.190),(.026,.206),(.015,.222),(.0085,.234),(.0065,.246),(.0095,.252),(.0095,.257),(.005,.266),(.0022,.286),(0,.290)],col,m,72,r)
    tube(name+'_spout',[(-.036,0,.150),(-.062,0,.163),(-.092,0,.166),(-.118,0,.150),(-.127,0,.135)],lambda u:.0155*(1-u)**.8+.0022,col,m,24,r,12)
    tube(name+'_handle',[(.043,0,.166),(.075,0,.176),(.102,0,.160),(.108,0,.120),(.094,0,.078),(.072,0,.052),(.060,0,.050)],lambda u:.0062+.0022*math.sin(math.pi*u),col,m,20,r,12)
    for z in(.062,.140): lathe(f'{name}_ring{z}',[({.062:.0628,.140:.0345}[z],z-.0035),({.062:.0655,.140:.0375}[z],z),({.062:.0615,.140:.0345}[z],z+.0035)],col,m,72,r)
    return r
def finjan(col,d,name='finjan',coffee=True):
    r=empty(name,col); m=d['porcelain']
    lathe(name+'_cup',[(.013,0),(.0145,.0008),(.0145,.003),(.0175,.010),(.0235,.026),(.0275,.046),(.0268,.0464),(.0225,.027),(.0165,.011),(.0,.0075)],col,m,64,r)
    lathe(name+'_gold',[(.0274,.0438),(.0279,.0456),(.0275,.0469),(.0268,.0468)],col,d['brass'],64,r)
    lathe(name+'_band',[(.0226,.0228),(.0240,.0262),(.0238,.0266)],col,d['brass'],64,r)
    if coffee: lathe(name+'_coffee',[(0,.031),(.0238,.031)],col,mat('coffee',(.30,.155,.035,1),.04,0,**{'Coat Weight':.6}),48,r)
    return r

def screwdriver(col,d,name='driver'):
    """brand-coloured tool: navy grip, orange collar. origin = tip, axis +Z"""
    r=empty(name,col); lathe(name+'_shaft',[(0,0),(.0016,.0),(.0030,.006),(.0030,.105)],col,d['chrome'],24,r)
    lathe(name+'_collar',[(.0085,.100),(.0105,.103),(.0105,.114),(.0085,.117)],col,d['orange'],40,r)
    g=lathe(name+'_grip',[(.0085,.116),(.0125,.124),(.0135,.150),(.0115,.172),(.0140,.196),(.0125,.212),(.004,.218),(0,.218)],col,d['navy'],40,r)
    for i in range(6): a=i*math.pi/3; box(f'{name}_rib{i}',(.0028,.0028,.062),(.0128*math.cos(a),.0128*math.sin(a),.165),col,d['orange'],.0012,2,r)
    return r
def flashlight(col,d,name='torch'):
    r=empty(name,col); lathe(name+'_b',[(0,0),(.012,.001),(.0125,.080),(.0195,.098),(.0195,.118),(.0175,.118),(.0165,.112),(0,.112)],col,d['navy'],48,r); lathe(name+'_ring',[(.0197,.108),(.0206,.110),(.0206,.115),(.0197,.117)],col,d['orange'],48,r)
    lathe(name+'_lens',[(0,.1125),(.0165,.1125)],col,emis('torch_e',(1,.93,.80,1),14),32,r); return r
def card(col,d,name,path,w=.056,h=.056,b=.0035):
    """printed photo with a white border and real thickness; faces +Z"""
    r=empty(name,col); box(name+'_p',(w+2*b,h+2*b+.006,.0009),(0,-.003,.00045),col,mat('photopaper',(.86,.855,.84,1),.35,0,**{'Coat Weight':.4}),.0003,2,r)
    m=bpy.data.materials.new(name+'_m'); m.use_nodes=True; t=NT(m); bb=t.n['Principled BSDF']; i=t.add('ShaderNodeTexImage',image=bpy.data.images.load(path,check_existing=True)); t.l.new(i.outputs[0],bb.inputs['Base Color']); bb.inputs['Roughness'].default_value=.25; bb.inputs['Coat Weight'].default_value=.6
    q=mesh(name+'_i',[(-w/2,-h/2,.001),(w/2,-h/2,.001),(w/2,h/2,.001),(-w/2,h/2,.001)],[(0,1,2,3)],col,m,False); q.parent=r; uv=q.data.uv_layers.new(name='UVMap')
    for l,c in zip(q.data.loops,((0,0),(1,0),(1,1),(0,1))): uv.data[l.index].uv=c
    return r

def film_mat():
    """a film of water on stone: clear, only the sky and the tap show in it (a refracting solid went black in shade)"""
    m=bpy.data.materials.get('waterfilm')
    if m: return m
    m=bpy.data.materials.new('waterfilm'); m.use_nodes=True; t=NT(m); t.n.clear(); a=t.add('ShaderNodeBsdfTransparent',inp={'Color':(.93,.92,.90,1)}); g=t.add('ShaderNodeBsdfGlossy',inp={'Roughness':.03}); fr=t.add('ShaderNodeFresnel',inp={'IOR':1.42}); x=t.add('ShaderNodeMixShader'); o=t.add('ShaderNodeOutputMaterial')
    t.l.new(fr.outputs[0],x.inputs[0]); t.l.new(a.outputs[0],x.inputs[1]); t.l.new(g.outputs[0],x.inputs[2]); t.l.new(x.outputs[0],o.inputs[0]); return m
