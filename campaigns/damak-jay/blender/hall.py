"""HALL: contemporary Riyadh living hall. Static set + lights."""
from lib import *; import props as P, random
ZT=.420   # table top
DIG_Y=3.17; DIG_Z=1.93; DIG_W=1.92
def marble(name='tabletop'):
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,(.8,.8,.8,1),.10,0,**{'Coat Weight':.35,'Coat Roughness':.03}); t=NT(m); b=t.n['Principled BSDF']; co=t.add('ShaderNodeTexCoord')
    w=t.add('ShaderNodeTexNoise',inp={'Vector':co.outputs['Object'],'Scale':2.1,'Detail':7,'Roughness':.62}); mp=t.add('ShaderNodeVectorMath',operation='MULTIPLY_ADD'); mp.inputs[1].default_value=(.55,.55,.55); t.l.new(w.outputs['Color'],mp.inputs[0]); t.l.new(co.outputs['Object'],mp.inputs[2])
    def vein(sc,width,rot):
        mm=t.add('ShaderNodeMapping'); mm.inputs['Rotation'].default_value=(0,0,rot); t.l.new(mp.outputs[0],mm.inputs[0])
        n=t.add('ShaderNodeTexNoise',inp={'Vector':mm.outputs[0],'Scale':sc,'Detail':3,'Roughness':.5}); a=t.add('ShaderNodeMath',operation='SUBTRACT',inp={0:n.outputs[0],1:.5}); a2=t.add('ShaderNodeMath',operation='ABSOLUTE',inp={0:a.outputs[0]})
        return t.add('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP',inp={'Value':a2.outputs[0],'From Min':0,'From Max':width,'To Min':1,'To Max':0}).outputs[0]
    v1=vein(1.7,.022,.4); v2=vein(4.3,.018,1.9); s=t.add('ShaderNodeMath',operation='MULTIPLY',inp={0:v2,1:.38}); mx=t.add('ShaderNodeMath',operation='MAXIMUM',inp={0:v1,1:s.outputs[0]})
    cl=t.add('ShaderNodeTexNoise',inp={'Vector':co.outputs['Object'],'Scale':1.6,'Detail':5}); base=t.add('ShaderNodeMix',data_type='RGBA'); t.l.new(cl.outputs[0],base.inputs[0]); base.inputs[6].default_value=(.80,.775,.735,1); base.inputs[7].default_value=(.62,.585,.54,1)
    f=t.add('ShaderNodeMix',data_type='RGBA'); f2=t.add('ShaderNodeMath',operation='MULTIPLY',inp={0:mx.outputs[0],1:.72}); t.l.new(f2.outputs[0],f.inputs[0]); t.l.new(base.outputs[2],f.inputs[6]); f.inputs[7].default_value=(.20,.165,.135,1); t.l.new(f.outputs[2],b.inputs['Base Color'])
    sm=t.add('ShaderNodeTexNoise',inp={'Vector':co.outputs['Object'],'Scale':11,'Detail':4}); mr=t.add('ShaderNodeMapRange',inp={'Value':sm.outputs[0],'From Min':.35,'From Max':.7,'To Min':.06,'To Max':.20}); t.l.new(mr.outputs[0],b.inputs['Roughness']); return m
def cushion(name,size,loc,col,m,bulge=.10,rot=(0,0,0),bev=.05):
    o=box(name,size,loc,col,m,min(size)*.42 if bev is None else bev,5); o.rotation_euler=rot
    sb=o.modifiers.new('s','SUBSURF'); sb.levels=sb.render_levels=2
    c=o.modifiers.new('c','CAST'); c.factor=bulge; c.cast_type='SPHERE'; c.use_radius_as_size=False; c.size=max(size)*.62
    return o
def boucle_mat():
    m=mat('boucle',(.42,.37,.31,1),.92,0,**{'Sheen Weight':.45,'Sheen Roughness':.5}); t=NT(m); b=t.n['Principled BSDF']; co=t.add('ShaderNodeTexCoord')
    v=t.add('ShaderNodeTexVoronoi',feature='F1',inp={'Vector':co.outputs['Object'],'Scale':95,'Randomness':1}); n=t.add('ShaderNodeTexNoise',inp={'Vector':co.outputs['Object'],'Scale':46,'Detail':4}); a=t.add('ShaderNodeMath',operation='SUBTRACT',inp={0:n.outputs[0],1:v.outputs[0]})
    bp=t.add('ShaderNodeBump',inp={'Strength':.95,'Distance':.009,'Height':a.outputs[0]}); t.l.new(bp.outputs[0],b.inputs['Normal'])
    mr=t.add('ShaderNodeMix',data_type='RGBA'); f=t.add('ShaderNodeMapRange',inp={'Value':v.outputs[0],'From Max':.6}); t.l.new(f.outputs[0],mr.inputs[0]); mr.inputs[6].default_value=(.44,.385,.32,1); mr.inputs[7].default_value=(.25,.21,.168,1); t.l.new(mr.outputs[2],b.inputs['Base Color']); return m
def price_mat():
    return smudge(mat('price',(.80,.058,.003,1),.46,0,**{'Coat Weight':.22,'Coat Roughness':.22,'Specular IOR Level':.35}),.08,10)
def ink_mat(): return mat('ink',(.0065,.022,.060,1),.42)
def rug_mat():
    m=mat('rug',(.6,.5,.4,1),.95,0,**{'Sheen Weight':.5}); t=NT(m); b=t.n['Principled BSDF']; tc=t.add('ShaderNodeTexCoord'); i=t.add('ShaderNodeTexImage',image=img('textures/rug_sadu.jpg')); t.l.new(tc.outputs['Generated'],i.inputs[0]); t.l.new(i.outputs[0],b.inputs['Base Color'])
    n=t.add('ShaderNodeTexNoise',inp={'Vector':tc.outputs['Object'],'Scale':420,'Detail':2}); bp=t.add('ShaderNodeBump',inp={'Strength':.6,'Distance':.003,'Height':n.outputs[0]}); t.l.new(bp.outputs[0],b.inputs['Normal']); return m
def build(sc):
    col=sc.collection; d=P.M(); R={}
    st=bpy.data.collections.new('SET'); col.children.link(st)
    wall=pbr('plaster','painted_plaster_wall',.45,tint='#EAD8BC',tintfac=.8,rough=(.74,.95),bump=.14,sat=.42,val=.93)
    floor=pbr('floor_marble','large_floor_tiles_02',.42,tint='#E8DCC8',tintfac=.5,rough=(.05,.30),bump=.10,sat=.45,val=1.15,coat=.25)
    walnut=pbr('walnut','european_walnut_veneer_04',.9,rough=(.28,.55),bump=.15,val=.8); boucle=boucle_mat()
    linen=pbr('linen_navy','rough_linen',2.6,tint='#27456B',tintfac=1,rough=(.8,1),bump=.6,sat=.2,val=1.2,sheen=.3); linen2=pbr('linen_sand','rough_linen',2.6,tint='#B79E7C',tintfac=.9,rough=(.8,1),bump=.6,sat=.4,sheen=.3)
    fl=box('floor',(9,11,.1),(0,-1.2,-.05),st,floor,0)
    R['wall']=box('wall_back',(9,.2,5.6),(0,3.3,2.8),st,wall,0); box('wall_right',(.2,11,5.6),(3.6,-1.2,2.8),st,wall,0); box('ceiling',(9,11,.1),(0,-1.2,5.65),st,mat('ceil',(.78,.75,.70,1),.9),0)
    # left wall with tall opening (daylight side)
    for x in ((-3.7,(.2,2.0,5.6),(1.95+.35,2.8)),(-3.7,(.2,3.6,5.6),(-4.9,2.8)),(-3.7,(.2,11,.5),(-1.2,5.35))): box('wall_left',x[1],(x[0],x[2][0],x[2][1]),st,wall,0)
    box('skirt',(9,.022,.09),(0,3.19,.045),st,walnut,.003)
    box('reveal',(9,.03,.028),(0,3.195,4.62),st,mat('gap',(.05,.04,.035,1),.9),0)
    # walnut fluted panel right edge
    for i in range(15): box(f'flute{i}',(.034,.035,3.90),(1.92+i*.052,3.185,1.95),st,walnut,.008,3)
    # sofa
    box('sofa_base',(2.9,.92,.16),(0,2.52,.17),st,boucle,.05,5); box('sofa_plinth',(2.7,.8,.08),(0,2.54,.05),st,walnut,.01)
    for i in range(3): cushion(f'seat{i}',(.95,.86,.21),((i-1)*.955,2.47,.345),st,boucle,.05)
    for i in range(3): cushion(f'back{i}',(.93,.24,.50),((i-1)*.955,2.86,.63),st,boucle,.09,(math.radians(-9),0,0))
    cushion('pil1',(.46,.15,.44),(-1.02,2.55,.66),st,linen,.35,(math.radians(-20),math.radians(8),math.radians(10))); cushion('pil2',(.42,.14,.40),(-.70,2.47,.63),st,linen2,.35,(math.radians(-24),math.radians(-9),math.radians(-6))); cushion('pil3',(.46,.15,.44),(1.05,2.55,.66),st,linen,.35,(math.radians(-20),math.radians(-7),math.radians(-9)))
    # rug + table
    rg=box('rug',(3.3,2.45,.014),(0,.25,.007),st,rug_mat(),.003); 
    tb=marble(); lathe('table_top',[(0,ZT-.034),(.40,ZT-.034),(.435,ZT-.030),(.440,ZT-.022),(.440,ZT-.007),(.434,ZT),(0,ZT)],st,tb,128)
    lathe('table_col',[(.20,.012),(.20,ZT-.034)],st,walnut,64)
    for i in range(40): a=2*math.pi*i/40; box(f'tflute{i}',(.024,.024,ZT-.05),(.205*math.cos(a),.205*math.sin(a),(ZT-.034)/2+.007),st,walnut,.007,3).rotation_euler=(0,0,a)
    lathe('table_foot',[(.0,.0142),(.27,.0142),(.27,.030),(.262,.034),(.0,.034)],st,d['brass'],96)
    # side table + lamp right, plant left
    lathe('side_top',[(0,.525),(.225,.525),(.232,.530),(.232,.546),(.226,.550),(0,.550)],st,tb,72).location=(1.60,1.95,0); lathe('side_col',[(.045,.02),(.045,.525)],st,walnut,40).location=(1.60,1.95,0); lathe('side_foot',[(0,0),(.17,0),(.17,.014),(.05,.026),(0,.026)],st,d['brass'],72).location=(1.60,1.95,0)
    lb=lathe('lamp_base',[(.07,0),(.075,.01),(.05,.04),(.028,.12),(.055,.22),(.060,.29),(.03,.36),(.010,.40),(.010,.46)],st,d['porcelain'],64); lb.location=(1.58,1.97,.552)
    sh=lathe('lamp_shade',[(.155,.42),(.115,.66)],st,None,64); sh.location=lb.location; sh.modifiers.clear()
    ms=bpy.data.materials.new('shade'); ms.use_nodes=True; t=NT(ms); t.n.clear(); e=t.add('ShaderNodeEmission',inp={'Color':(1,.62,.30,1),'Strength':3.2}); o=t.add('ShaderNodeOutputMaterial'); t.l.new(e.outputs[0],o.inputs[0]); sh.data.materials.append(ms)
    light('lamp_pt','POINT',st,(1.58,1.97,1.10),14,(1,.66,.36),shadow_soft_size=.08)
    p,obs=append_model('pachira_aquatica_01',st)
    for o in obs:
        if not o.name.split('.')[0].endswith('_a'): bpy.data.objects.remove(o)
    keep=[o for o in p.children]; bpy.context.view_layer.update(); xs=[(o.matrix_world@Vector(b)) for o in keep for b in o.bound_box]; cx=(min(v.x for v in xs)+max(v.x for v in xs))/2; cy=(min(v.y for v in xs)+max(v.y for v in xs))/2
    p.scale=(1.05,)*3; p.location=(-1.62-cx*1.05,2.25-cy*1.05,.34); R['plant']=p
    lathe('planter',[(.13,0),(.165,.01),(.185,.34),(.180,.36),(.165,.355),(.160,.30),(0,.30)],st,smudge(mat('planter',(.30,.26,.22,1),.6),.2,6,.5,40),72).location=(-1.62,2.25,0)
    lathe('soil',[(0,.32),(.165,.32)],st,mat('soil',(.05,.035,.025,1),1),32).location=(-1.62,2.25,0)
    # lights ----------------------------------------------------------
    R['sun']=light('sun','SUN',col,(-4,-3,5),6.5,(1,.78,.54),angle=math.radians(.9))
    R['key']=light('key_window','AREA',col,(-3.35,-.9,2.5),190,(1,.95,.88),(.1,.4,1.3),shape='RECTANGLE',size=2.4,size_y=3.4)
    R['fill']=light('fill','AREA',col,(2.9,-3.2,2.6),20,(.74,.85,1),(0,.5,1.2),shape='RECTANGLE',size=2.6,size_y=2.6)
    R['rim']=light('rim','AREA',col,(2.3,1.7,3.6),70,(1,.90,.78),(0,0,1.3),shape='RECTANGLE',size=.35,size_y=1.8)
    R['cove']=light('cove','AREA',col,(0,2.75,5.25),70,(1,.72,.44),(0,3.25,2.6),shape='RECTANGLE',size=5.5,size_y=.10)
    R['rimL']=light('rim_left','AREA',col,(-2.0,1.75,3.1),0,(.72,.85,1),(0,0,1.2),shape='RECTANGLE',size=.35,size_y=1.8)
    w=bpy.data.worlds.new('W_hall'); sc.world=w; w.use_nodes=True; t=w.node_tree; e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=img('hdri/lythwood_room_1k.hdr','Linear Rec.709') ; t.links.new(e.outputs[0],t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value=.42; R['world']=w
    return R,d,col
def sun_dir(o,az,el):
    """az: degrees, 0 = light travels +Y (from camera to wall), positive turns toward +X; el = elevation"""
    v=Vector((math.sin(math.radians(az))*math.cos(math.radians(el)),math.cos(math.radians(az))*math.cos(math.radians(el)),-math.sin(math.radians(el)))); o.rotation_mode='QUATERNION'; o.rotation_quaternion=v.to_track_quat('-Z','Y'); return v.to_track_quat('-Z','Y')
def cam(sc,name,loc,tgt,lens=37,f=2.8,focus=None):
    c=bpy.data.cameras.new(name); c.sensor_fit='VERTICAL'; c.sensor_height=36; c.lens=lens; c.clip_start=.01; o=link(bpy.data.objects.new(name,c),sc.collection); o.location=loc; aim(o,tgt); c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=focus or (Vector(tgt)-Vector(loc)).length; c.dof.aperture_blades=9; return o
def quality(sc,w=540,h=960,spp=16):
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=w,h; r.resolution_percentage=100; r.fps=30; r.use_motion_blur=True; r.motion_blur_shutter=.45; r.use_persistent_data=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGB'
    c=sc.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.04; c.adaptive_min_samples=8; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'
    c.max_bounces=7; c.diffuse_bounces=2; c.glossy_bounces=4; c.transmission_bounces=6; c.transparent_max_bounces=8; c.sample_clamp_indirect=3; c.sample_clamp_direct=0; c.caustics_reflective=False; c.caustics_refractive=False; c.blur_glossy=.6
    c.use_fast_gi=True; c.fast_gi_method='REPLACE'; c.ao_bounces_render=2; sc.world.light_settings.distance=2.5; sc.world.light_settings.ao_factor=.55
    v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=0
