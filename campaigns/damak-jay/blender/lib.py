"""Shared helpers: PBR materials, mesh builders, HarfBuzz-shaped Arabic 3D type, baked animation."""
import bpy, math, os, functools
from mathutils import Vector, Matrix, Euler
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A=A_DIR=os.path.join(ROOT,'assets')
def hexc(h,a=1):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(a,)
NAVY='#14385C'; ORANGE='#DB5224'
# ---------- node helpers
class NT:
    def __init__(s,mat): s.t=mat.node_tree; s.n=s.t.nodes; s.l=s.t.links
    def add(s,ty,**kw):
        x=s.n.new(ty); inp=kw.pop('inp',{})
        for k,v in kw.items(): setattr(x,k,v)
        for k,v in inp.items(): s.set(x,k,v)
        return x
    def set(s,x,k,v):
        i=x.inputs[k]
        if hasattr(v,'node') or hasattr(v,'is_output'): s.l.new(v,i)
        else: i.default_value=v
def img(name,colorspace='sRGB'):
    p=os.path.join(A,name); i=bpy.data.images.load(p,check_existing=True); i.colorspace_settings.name=colorspace; return i
def mat(name,color=(.8,.8,.8,1),rough=.5,metal=0,**k):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=hexc(color) if isinstance(color,str) else color
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    for kk,v in k.items(): b.inputs[kk].default_value=v
    return m
def smudge(m,amt=.12,scale=14,bump=0,bscale=60):
    """break up perfect roughness so reflections feel touched and real"""
    t=NT(m); b=t.n['Principled BSDF']; r=b.inputs['Roughness'].default_value
    co=t.add('ShaderNodeTexCoord'); n=t.add('ShaderNodeTexNoise',inp={'Vector':co.outputs['Object'],'Scale':scale,'Detail':6,'Roughness':.65})
    mr=t.add('ShaderNodeMapRange',inp={'Value':n.outputs[0],'From Min':.35,'From Max':.7,'To Min':r,'To Max':r+amt}); t.set(b,'Roughness',mr.outputs[0])
    if bump:
        n2=t.add('ShaderNodeTexNoise',inp={'Vector':co.outputs['Object'],'Scale':bscale,'Detail':3})
        bp=t.add('ShaderNodeBump',inp={'Strength':bump,'Distance':.002,'Height':n2.outputs[0]}); t.set(b,'Normal',bp.outputs[0])
    return m
def pbr(name,tex,scale=1.0,tint=None,tintfac=0,rough=None,bump=.5,sat=1,val=1,coat=0,rot=0,metal=0,sheen=0):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; t=NT(m); b=t.n['Principled BSDF']
    co=t.add('ShaderNodeTexCoord'); mp=t.add('ShaderNodeMapping',inp={'Vector':co.outputs['Object']})
    mp.inputs['Scale'].default_value=(scale,)*3; mp.inputs['Rotation'].default_value=(0,0,rot)
    def tx(suf,cs):
        x=t.add('ShaderNodeTexImage',image=img(f'textures/{tex}_{suf}.jpg',cs),projection='BOX',projection_blend=.15); t.set(x,'Vector',mp.outputs[0]); return x.outputs[0]
    c=tx('Diffuse','sRGB'); hs=t.add('ShaderNodeHueSaturation',inp={'Color':c,'Saturation':sat,'Value':val}); c=hs.outputs[0]
    if tint:
        mx=t.add('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=tintfac; t.l.new(c,mx.inputs[6]); mx.inputs[7].default_value=hexc(tint); c=mx.outputs[2]
    t.set(b,'Base Color',c); ro=tx('Rough','Non-Color')
    if rough:
        mr=t.add('ShaderNodeMapRange',inp={'Value':ro,'To Min':rough[0],'To Max':rough[1]}); ro=mr.outputs[0]
    t.set(b,'Roughness',ro)
    h=tx('Displacement','Non-Color'); bp=t.add('ShaderNodeBump',inp={'Strength':bump,'Distance':.004,'Height':h}); t.set(b,'Normal',bp.outputs[0])
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Metallic'].default_value=metal
    if sheen: b.inputs['Sheen Weight'].default_value=sheen; b.inputs['Sheen Roughness'].default_value=.4
    return m
def emis(name,color,strength):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; t=NT(m); t.n.clear(); e=t.add('ShaderNodeEmission',inp={'Color':hexc(color) if isinstance(color,str) else color,'Strength':strength}); o=t.add('ShaderNodeOutputMaterial'); t.l.new(e.outputs[0],o.inputs[0]); return m
# ---------- objects
def link(o,col): col.objects.link(o); return o
def mesh(name,v,f,col,m=None,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(x) for x in v],[],f); me.validate(); me.update()
    o=link(bpy.data.objects.new(name,me),col)
    if m: me.materials.append(m)
    if smooth: me.shade_smooth()
    return o
def bevel(o,w,seg=3,ang=30,hn=True):
    b=o.modifiers.new('bev','BEVEL'); b.width=w; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=math.radians(ang); b.harden_normals=hn; return o
def box(name,size,loc,col,m,bev=.004,seg=3,parent=None):
    x,y,z=[s/2 for s in size]; v=[(sx*x,sy*y,sz*z) for sz in(-1,1) for sy in(-1,1) for sx in(-1,1)]
    f=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]
    o=mesh(name,v,f,col,m,bev>0); o.location=loc
    if bev: bevel(o,bev,seg)
    if parent: o.parent=parent
    return o
def lathe(name,prof,col,m,seg=64,parent=None,loc=(0,0,0),bev=0):
    """prof = [(r,z)...]"""
    v=[];f=[];n=len(prof)
    for i in range(seg):
        a=2*math.pi*i/seg; v+=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof]
    for i in range(seg):
        j=(i+1)%seg
        for k in range(n-1): f.append((i*n+k,j*n+k,j*n+k+1,i*n+k+1))
    if prof[0][0]>1e-6: f.append(tuple(i*n for i in range(seg))[::-1])
    if prof[-1][0]>1e-6: f.append(tuple(i*n+n-1 for i in range(seg)))
    o=mesh(name,v,f,col,m); o.location=loc
    w=o.modifiers.new('w','WELD'); w.merge_threshold=1e-6
    if bev: bevel(o,bev,3,35)
    else: o.modifiers.new('es','EDGE_SPLIT').split_angle=math.radians(38)
    if parent: o.parent=parent
    return o
def catmull(pts,n=12):
    P=[Vector(p) for p in pts]; out=[]
    for i in range(len(P)-1):
        a=P[max(i-1,0)];b=P[i];c=P[i+1];d=P[min(i+2,len(P)-1)]
        for k in range(n):
            t=k/n; out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return out+[P[-1]]
def tube(name,pts,rad,col,m,seg=20,parent=None,smoothn=12,caps=True):
    """rad: number or f(u). parallel-transport frames, no twisting"""
    P=catmull(pts,smoothn) if smoothn else [Vector(p) for p in pts]; n=len(P); rf=rad if callable(rad) else (lambda u:rad)
    T=[(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized() for i in range(n)]
    N=T[0].orthogonal().normalized(); v=[];f=[]
    for i in range(n):
        N=(N-T[i]*N.dot(T[i])).normalized(); B=T[i].cross(N); r=rf(i/(n-1))
        v+=[P[i]+(N*math.cos(2*math.pi*k/seg)+B*math.sin(2*math.pi*k/seg))*r for k in range(seg)]
    for i in range(n-1):
        for k in range(seg): f.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
    if caps: f+=[tuple(range(seg))[::-1],tuple(range((n-1)*seg,n*seg))]
    o=mesh(name,v,f,col,m)
    if caps: o.modifiers.new('es','EDGE_SPLIT').split_angle=math.radians(50)
    if parent: o.parent=parent
    return o
def extrude_x(name,prof,length,col,m,bev=.006,seg=4,parent=None,ang=25):
    """closed profile [(y,z)] CCW extruded along x, centred"""
    n=len(prof); h=length/2; v=[(-h,y,z) for y,z in prof]+[(h,y,z) for y,z in prof]
    f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    o=mesh(name,v,f,col,m); me=o.data
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    if bev: bevel(o,bev,seg,ang)
    if parent: o.parent=parent
    return o
def empty(name,col,loc=(0,0,0),parent=None):
    o=link(bpy.data.objects.new(name,None),col); o.location=loc; o.empty_display_size=.05
    if parent: o.parent=parent
    return o
def append_model(key,col,file=None,scale=1):
    p=os.path.join(A,'models',key,key+'.blend')
    with bpy.data.libraries.load(p) as (s,d): d.objects=list(s.objects)
    root=empty(key,col); obs=[o for o in d.objects if o and o.type=='MESH']
    lod=[o for o in obs if not any(x in o.name.lower() for x in('lod1','lod2','lod3'))]
    for o in lod:
        link(o,col)
        if o.parent is None or o.parent not in lod: o.parent=root
    root.scale=(scale,)*3; return root,lod
def aim(o,target,roll=0):
    d=Vector(target)-o.location; q=d.to_track_quat('-Z','Y'); o.rotation_euler=q.to_euler(); return o
def light(name,kind,col,loc,energy,color=(1,1,1),target=None,**k):
    l=bpy.data.lights.new(name,kind); l.energy=energy; l.color=color[:3]
    for a,v in k.items(): setattr(l,a,v)
    o=link(bpy.data.objects.new(name,l),col); o.location=loc
    if target is not None: aim(o,target)
    return o
# ---------- Arabic text to curves (HarfBuzz shaping, correct joins and RTL)
@functools.lru_cache(None)
def _font(path,wght):
    import uharfbuzz as hb
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
    f=TTFont(path)
    if 'fvar' in f and wght: 
        ax={a.axisTag:a.defaultValue for a in f['fvar'].axes}; ax['wght']=wght; f=instancer.instantiateVariableFont(f,ax)
    from fontTools.ttLib.removeOverlaps import removeOverlaps
    if 'glyf' in f: removeOverlaps(f,ignoreErrors=True)
    p=f'/tmp/_inst_{os.path.basename(path)}_{wght}.ttf' if os.name!='nt' else os.path.join(os.environ.get('TEMP','.'),f'_inst_{os.path.basename(path)}_{wght}.ttf')
    f.save(p); face=hb.Face(hb.Blob.from_file_path(p)); return TTFont(p),hb.Font(face)
def shape(text,path,wght=None):
    import uharfbuzz as hb
    ft,hf=_font(path,wght); b=hb.Buffer(); b.add_str(text); b.guess_segment_properties()
    digits=all(c in '٠١٢٣٤٥٦٧٨٩0123456789' for c in text)
    if digits: b.direction='ltr'   # numbers always read left to right, even inside Arabic
    hb.shape(hf,b)
    gs=ft.getGlyphSet(); order=ft.getGlyphOrder(); up=ft['head'].unitsPerEm; x=0; out=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions): out.append((order[i.codepoint],x+p.x_offset,p.y_offset)); x+=p.x_advance
    if digits:
        cm=ft.getBestCmap(); assert [o[0].split('.')[0] for o in out]==[cm[ord(c)].split('.')[0] for c in text],('digit order',text,out)
    return ft,gs,out,x,up
def text3d(name,text,font,size,col,m,wght=None,extrude=.02,bev=.004,res=12):
    """returns curve object lying in XY facing +Z, centred on its ink box, cap height scaled so em=size"""
    ft,gs,gl,adv,up=shape(text,os.path.join(A,'fonts',font),wght); k=size/up
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.resolution_u=res; xs=[];ys=[]; conts=[]
    # joined Arabic letters overlap at their connections: weld the whole word into one outline, or the joins fill hollow
    import pathops; from fontTools.pens.transformPen import TransformPen; from fontTools.pens.recordingPen import RecordingPen
    word=pathops.Path(); wp=word.getPen(glyphSet=gs)
    for g,ox,oy in gl: gs[g].draw(TransformPen(wp,(1,0,0,1,ox,oy)))
    word.simplify(fix_winding=True); rec=RecordingPen(); word.draw(rec); ox=oy=0
    for pen in (rec,):
        cur=None; pts=[]
        for op,a in pen.value:
            if op=='moveTo': pts=[[a[0],None,None]]
            elif op=='lineTo': pts.append([a[0],'L',None])
            elif op=='qCurveTo':
                a=list(a); p0=pts[-1][0]
                offs=a[:-1]; end=a[-1]
                for i,q in enumerate(offs):
                    e=end if i==len(offs)-1 else ((q[0]+offs[i+1][0])/2,(q[1]+offs[i+1][1])/2)
                    c1=(p0[0]+2/3*(q[0]-p0[0]),p0[1]+2/3*(q[1]-p0[1])); c2=(e[0]+2/3*(q[0]-e[0]),e[1]+2/3*(q[1]-e[1]))
                    pts[-1][2]=c1; pts.append([e,c2,None]); p0=e
            elif op=='curveTo': pts[-1][2]=a[0]; pts.append([a[2],a[1],None])
            elif op in('closePath','endPath'):
                if len(pts)>1 and abs(pts[0][0][0]-pts[-1][0][0])+abs(pts[0][0][1]-pts[-1][0][1])<1e-6: pts[0][1]=pts[-1][1]; pts.pop()
                conts.append([[((p[0]+ox)*k,(p[1]+oy)*k) if p and p!='L' else None for p in q] for q in pts]); pts=[]
    def clean(c):  # drop zero-length segments: they make curve offset/bevel emit NaN
        o=[]
        for q in c:
            if o and math.dist(o[-1][0],q[0])<size*2e-4: o[-1][2]=q[2] or o[-1][2]; continue
            o.append(q)
        if len(o)>1 and math.dist(o[0][0],o[-1][0])<size*2e-4: o[0][1]=o[-1][1] or o[0][1]; o.pop()
        return o
    conts=[clean(c) for c in conts]
    for c in conts:
        for q in c: xs.append(q[0][0]); ys.append(q[0][1])
    cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2
    for c in conts:
        s=cu.splines.new('BEZIER'); s.bezier_points.add(len(c)-1); s.use_cyclic_u=True; n=len(c)
        for i,q in enumerate(c):
            b=s.bezier_points[i]; b.handle_left_type=b.handle_right_type='FREE'; p=q[0]
            pv=c[i-1][0]; nx=c[(i+1)%n][0]
            hl=q[1] or (p[0]+(pv[0]-p[0])/3,p[1]+(pv[1]-p[1])/3); hr=q[2] or (p[0]+(nx[0]-p[0])/3,p[1]+(nx[1]-p[1])/3)
            b.co=(p[0]-cx,p[1]-cy,0); b.handle_left=(hl[0]-cx,hl[1]-cy,0); b.handle_right=(hr[0]-cx,hr[1]-cy,0)
    cu.extrude=extrude; cu.bevel_depth=bev; cu.bevel_resolution=3; cu.offset=-bev*.6
    o=link(bpy.data.objects.new(name,cu),col); cu.materials.append(m); o['ink']=(max(xs)-min(xs),max(ys)-min(ys)); return o
def to_mesh(o):
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); assert all(v.co.x==v.co.x for v in me.vertices),o.name+' has NaN vertices'; n=bpy.data.objects.new(o.name+'_m',me); 
    for c in o.users_collection: c.objects.link(n)
    n.matrix_world=o.matrix_world.copy(); ink=list(o['ink']) if 'ink' in o else None; cu=o.data; bpy.data.objects.remove(o); 
    if ink: n['ink']=ink
    return n
# ---------- animation baking (dense linear keys; motion blur reads them exactly)
def _bag(idb):
    from bpy_extras import anim_utils
    ad=idb.animation_data_create()
    if not ad.action:
        ad.action=bpy.data.actions.new(idb.name+'_act'); s=ad.action.slots.new(idb.id_type,idb.name); ad.action_slot=s
    return anim_utils.action_ensure_channelbag_for_slot(ad.action,ad.action_slot)
def curve_keys(idb,path,index,frames,vals,interp='LINEAR'):
    import numpy as np
    bag=_bag(idb); fc=bag.fcurves.find(path,index=index) 
    if fc: bag.fcurves.remove(fc)
    fc=bag.fcurves.new(path,index=index); n=len(frames); fc.keyframe_points.add(n)
    co=np.empty(2*n,np.float32); co[0::2]=frames; co[1::2]=vals; fc.keyframe_points.foreach_set('co',co)
    en={'LINEAR':1,'CONSTANT':0}[interp]; fc.keyframe_points.foreach_set('interpolation',np.full(n,en,np.int32)); fc.update()
def bake_matrix(o,fn,f0,f1,step=.5,fps=30):
    """fn(t seconds)->Matrix (local). keys every `step` frame, quaternion continuity kept"""
    fr=[];L=[];Q=[];S=[];pq=None; f=f0
    while f<=f1+1e-6:
        l,q,s=fn(f/fps).decompose()
        if pq and q.dot(pq)<0: q=-q
        pq=q; fr.append(f);L.append(l);Q.append(q);S.append(s); f+=step
    o.rotation_mode='QUATERNION'
    for i in range(3): curve_keys(o,'location',i,fr,[l[i] for l in L])
    for i in range(4): curve_keys(o,'rotation_quaternion',i,fr,[q[i] for q in Q])
    if max(abs(s[i]-S[0][i]) for s in S for i in range(3))>1e-5 or abs(S[0][0]-1)>1e-5:
        for i in range(3): curve_keys(o,'scale',i,fr,[s[i] for s in S])
def bake_val(idb,path,fn,f0,f1,index=0,step=1,fps=30):
    n=int(round((f1-f0)/step)); fr=[f0+i*step for i in range(n+1)]; curve_keys(idb,path,index,fr,[fn(f/fps) for f in fr])
def visible(o,spans,recursive=True,fps=30):
    """spans [(t0,t1)] seconds when the object renders"""
    obs=[o]+(list(o.children_recursive) if recursive else [])
    for x in obs:
        if x.type=='EMPTY': continue
        ks=[(-10,1)]
        for a,b in spans: ks+=[(round(a*fps),0),(round(b*fps),1)]
        curve_keys(x,'hide_render',0,[k[0] for k in ks],[k[1] for k in ks],'CONSTANT')
