"""Shared helpers for every Cycles shot. Units: metres (1 BU = 1 m)."""
import bpy, bmesh, math, os, sys, random
import numpy as np
from mathutils import Vector, Matrix, Euler
import json
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))).replace('\\','/'); AS=ROOT+'/blender/assets'
for _p in(ROOT+'/tools_win/site',):
    if os.path.isdir(_p) and _p not in sys.path: sys.path.append(_p)      # scipy lives here on Windows; Blender keeps its own numpy
PROFILE=os.environ.get('TOWERING_PROFILE','preview'); CFG=json.load(open(f'{ROOT}/config/{PROFILE}.json')); RENDERS=ROOT+'/'+CFG['renders']
def replace(a,b):
    """rename into place; a virus scanner or a sync client may hold the file for a moment"""
    import time
    for k in range(12):
        try: os.replace(a,b);return
        except PermissionError:
            if k==11: raise
            time.sleep(.5)
def dump(o,p):
    with open(p+'.part','w') as f: json.dump(o,f)
    replace(p+'.part',p)
def load(p):
    try:
        with open(p) as f: return json.load(f)
    except (OSError,ValueError): return {}
def device(s):
    """GPU when the profile asks for it and the machine has one (OptiX, then CUDA), otherwise CPU"""
    c=s.cycles
    want=os.environ.get('TOWERING_DEVICE') or CFG['device']
    if want!='CPU':
        p=bpy.context.preferences.addons['cycles'].preferences
        for kind in(want,'CUDA'):
            try: p.compute_device_type=kind
            except TypeError: continue
            ds=p.get_devices_for_type(kind);g=[d for d in ds if d.type==kind]
            if g:
                for d in ds: d.use=d.type==kind
                c.device='GPU'
                try: c.denoising_use_gpu=True
                except Exception: pass
                print('DEVICE',kind,[d.name for d in g],flush=True);return
    if want!='CPU' and PROFILE=='final': print('NO GPU: the final render needs an NVIDIA card with a current driver',flush=True);sys.stdout.flush();os._exit(4)
    c.device='CPU';print('DEVICE CPU',flush=True)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def setup(w,h,spp,denoise=True,exposure=0,look='AgX - Medium High Contrast',threads=None,noise=.02):
    k=float(os.environ.get('SCALE') or CFG['cgi_scale']);w,h=int(round(w*k)),int(round(h*k));spp=int(os.environ.get('SPP') or max(CFG['min_spp'],round(spp*CFG['spp_scale'])));noise=float(os.environ.get('NOISE') or CFG['noise'])
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; device(s); c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=noise
    c.use_denoising=denoise; c.denoiser=CFG['denoiser']; c.denoising_input_passes='RGB_ALBEDO_NORMAL'
    c.denoising_prefilter=os.environ.get('PREF') or CFG.get('prefilter','ACCURATE'); c.denoising_quality=os.environ.get('DQ') or CFG.get('denoise_quality','HIGH')
    if os.environ.get('NODN'): c.use_denoising=False
    c.max_bounces=14; c.glossy_bounces=6; c.transmission_bounces=12; c.diffuse_bounces=3; c.transparent_max_bounces=8
    c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6; c.blur_glossy=.4
    c.use_light_tree=True
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100
    
    n=CFG['threads'] if threads is None else threads
    n=int(os.environ.get("THREADS") or n)
    if n: s.render.threads_mode='FIXED'; s.render.threads=n
    s.render.use_persistent_data=True
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look=look
    except Exception as e: print(e)
    s.view_settings.exposure=exposure
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_depth='16'; s.render.image_settings.compression=15
    return s
def world(hdri,strength=1,rot=0,tint=(1,1,1),cam_visible=True):
    s=bpy.context.scene; w=bpy.data.worlds.new('W'); s.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; n.clear()
    o=n.new('ShaderNodeOutputWorld'); b=n.new('ShaderNodeBackground'); e=n.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(f'{AS}/hdri/{hdri}.hdr')
    m=n.new('ShaderNodeMapping'); t=n.new('ShaderNodeTexCoord'); m.inputs['Rotation'].default_value=(0,0,rot)
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*tint,1)
    l.new(t.outputs['Generated'],m.inputs[0]); l.new(m.outputs[0],e.inputs[0]); l.new(e.outputs[0],mx.inputs[6]); l.new(mx.outputs[2],b.inputs[0]); b.inputs[1].default_value=strength; l.new(b.outputs[0],o.inputs[0])
    return b,m,mx
def mat(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; return m
def bsdf(m): return m.node_tree.nodes['Principled BSDF']
def setp(m,**k):
    b=bsdf(m)
    for a,v in k.items():
        a={'base':'Base Color','rough':'Roughness','metal':'Metallic','trans':'Transmission Weight','ior':'IOR','coat':'Coat Weight','coat_rough':'Coat Roughness','spec':'Specular IOR Level','emit':'Emission Color','emit_s':'Emission Strength','alpha':'Alpha','sss':'Subsurface Weight','sss_scale':'Subsurface Scale','sheen':'Sheen Weight','aniso':'Anisotropic'}[a]
        if isinstance(v,tuple) and len(v)==3: v=(*v,1)
        b.inputs[a].default_value=v
    return m
def srgb(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)
def noise_rough(m,lo,hi,scale=30,bump=0,bscale=200,detail=6,bdist=.0002):
    nt=m.node_tree; n=nt.nodes; l=nt.links; b=bsdf(m); tc=n.new('ShaderNodeTexCoord')
    t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=detail; l.new(tc.outputs['Object'],t.inputs['Vector'])
    r=n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.35; r.inputs['From Max'].default_value=.68; r.inputs['To Min'].default_value=lo; r.inputs['To Max'].default_value=hi; l.new(t.outputs[0],r.inputs[0]); l.new(r.outputs[0],b.inputs['Roughness'])
    if bump:
        t2=n.new('ShaderNodeTexNoise'); t2.inputs['Scale'].default_value=bscale; t2.inputs['Detail'].default_value=3; l.new(tc.outputs['Object'],t2.inputs['Vector'])
        bu=n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump; bu.inputs['Distance'].default_value=bdist; l.new(t2.outputs[0],bu.inputs['Height']); l.new(bu.outputs[0],b.inputs['Normal'])
    return m
def tex_mat(name,tex,scale=1,rough_mul=1,rough_add=0,nor=1,tint=None,box=True,rot=0,hue=None,sat=1,val=1,coat=0):
    m=mat(name); nt=m.node_tree; n=nt.nodes; l=nt.links; b=bsdf(m); tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,)*3; mp.inputs['Rotation'].default_value=(0,0,rot); l.new(tc.outputs['Object'],mp.inputs[0])
    def im(k,nc):
        t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{AS}/tex/{tex}_{k}.jpg',check_existing=True)
        if nc: t.image.colorspace_settings.name='Non-Color'
        if box: t.projection='BOX'; t.projection_blend=.15
        l.new(mp.outputs[0],t.inputs[0]); return t
    d=im('Diffuse',False); hs=n.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=sat; hs.inputs['Value'].default_value=val; l.new(d.outputs[0],hs.inputs['Color'])
    if tint:
        mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*tint,1); l.new(hs.outputs[0],mx.inputs[6]); l.new(mx.outputs[2],b.inputs['Base Color'])
    else: l.new(hs.outputs[0],b.inputs['Base Color'])
    r=im('Rough',True); ma=n.new('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; ma.inputs[1].default_value=rough_mul; ma.inputs[2].default_value=rough_add; l.new(r.outputs[0],ma.inputs[0]); l.new(ma.outputs[0],b.inputs['Roughness'])
    if nor:
        k=im('nor_gl',True); nm=n.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=nor; l.new(k.outputs[0],nm.inputs[1]); l.new(nm.outputs[0],b.inputs['Normal'])
    if coat: b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.05
    return m
def obj(name,me,m=None,loc=(0,0,0),rot=(0,0,0),smooth=True,parent=None):
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    if m: me.materials.append(m)
    if smooth and hasattr(me,'polygons'): me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if parent: o.parent=parent
    return o
def revolve_mesh(me,prof,seg=96,close_top=False,axis_ends=True):
    """prof: list of (r,z). Poles where r==0."""
    prof=[(float(r),float(z)) for r,z in prof]; vs=[];fs=[];rings=[]
    for r,z in prof:
        if r<1e-7: rings.append([len(vs)]); vs.append((0,0,z))
        else:
            rings.append(list(range(len(vs),len(vs)+seg))); vs+= [(r*math.cos(2*math.pi*i/seg),r*math.sin(2*math.pi*i/seg),z) for i in range(seg)]
    for a,b in zip(rings[:-1],rings[1:]):
        if len(a)==1 and len(b)==1: continue
        for i in range(seg):
            j=(i+1)%seg
            if len(a)==1: fs.append((a[0],b[j],b[i]))
            elif len(b)==1: fs.append((a[i],a[j],b[0]))
            else: fs.append((a[i],a[j],b[j],b[i]))
    me.clear_geometry(); me.from_pydata(vs,[],fs); me.update()
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); return me
def revolve(name,prof,m,seg=96,loc=(0,0,0),rot=(0,0,0),bevel=0,parent=None,sharp=35):
    me=bpy.data.meshes.new(name); revolve_mesh(me,prof,seg); o=obj(name,me,m,loc,rot,parent=parent)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    if bevel:
        b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=3; b.limit_method='ANGLE'; b.angle_limit=math.radians(sharp); b.harden_normals=False
    return o
def box(name,size,loc,m,bevel=.002,seg=3,rot=(0,0,0),parent=None):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=size,verts=bm.verts); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=obj(name,me,m,loc,rot,parent=parent)
    if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg; b.limit_method='ANGLE'
    return o
def tube(name,pts,r,m,seg=24,res=12,bez=True,parent=None,loc=(0,0,0),radii=None):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=seg//4; cu.resolution_u=res; cu.use_fill_caps=True
    sp=cu.splines.new('NURBS' if bez else 'POLY'); sp.points.add(len(pts)-1)
    for i,p in enumerate(pts):
        sp.points[i].co=(*p,1); 
        if radii: sp.points[i].radius=radii[i]
    if bez: sp.use_endpoint_u=True; sp.order_u=4
    cu.materials.append(m); o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o); o.location=loc
    if parent: o.parent=parent
    return o
def area(name,loc,target,size,power,color=(1,1,1),shape='RECTANGLE',sy=None,spread=None,cam=False):
    li=bpy.data.lights.new(name,'AREA'); li.energy=power; li.color=color; li.shape=shape; li.size=size; li.size_y=sy or size
    if spread: li.spread=spread
    o=bpy.data.objects.new(name,li); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=cam; return o
def sun(name,direction,strength,color=(1,1,1),angle=.6):
    li=bpy.data.lights.new(name,'SUN'); li.energy=strength; li.color=color; li.angle=math.radians(angle); o=bpy.data.objects.new(name,li); bpy.context.scene.collection.objects.link(o); o.rotation_euler=Vector(direction).to_track_quat('-Z','Y').to_euler(); return o
def camera(loc,target,lens,fstop=None,focus=None,roll=0,sensor=36):
    c=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; c.sensor_fit='HORIZONTAL'; c.sensor_width=sensor; c.clip_start=.004; c.clip_end=60
    aim(o,loc,target,lens,fstop,focus,roll); return o
def aim(o,loc,target,lens,fstop=None,focus=None,roll=0):
    c=o.data; o.location=loc; q=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y'); e=q.to_matrix().to_4x4()@Matrix.Rotation(roll,4,'Z'); o.rotation_euler=e.to_euler(); c.lens=lens
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.aperture_blades=0; c.dof.focus_distance=focus if focus else (Vector(target)-Vector(loc)).length
    else: c.dof.use_dof=False
def text(name,s,font,size,extrude,bevel,m,loc=(0,0,0),rot=(0,0,0),align='CENTER'):
    cu=bpy.data.curves.new(name,'FONT'); cu.body=s; cu.font=bpy.data.fonts.load(font,check_existing=True); cu.size=size; cu.extrude=extrude; cu.bevel_depth=bevel; cu.bevel_resolution=4; cu.align_x=align; cu.align_y='CENTER'; cu.materials.append(m); o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
def render(path,crop=None):
    s=bpy.context.scene; r=s.render; r.filepath=path+'.part.png'
    if crop: r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=crop
    else: r.use_border=False
    bpy.ops.render.render(write_still=True); replace(path+'.part.png',path)      # a frame is either complete or absent
def project(p):
    bpy.context.view_layer.update()   # a camera moved by script is stale until this runs
   
    from bpy_extras.object_utils import world_to_camera_view as f
    s=bpy.context.scene; v=f(s,s.camera,Vector(p)); return v.x*s.render.resolution_x,(1-v.y)*s.render.resolution_y,v.z
def args():
    return sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
