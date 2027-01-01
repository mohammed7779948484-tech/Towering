"""Builds damak_jay.blend: every scene, light and keyed frame, from timeline.json + anim.py.
Run: python build.py [out.blend]   (needs bpy 5.3 + uharfbuzz + fonttools only when text or timing changes)"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, random
from lib import *; import props as P, hall as HL, anim as A
from mathutils import Quaternion
from anim import H,FPS,ss,ss5,eout,ein,back,ring,lerp,kf,clamp,R,ZT
ONLY=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None
bpy.ops.wm.read_factory_settings(use_empty=True)
END=A.TL['duration']; VO={v['id']:v['at'] for v in A.TL['vo']}; F=lambda t:t*FPS
def baker(o,fn,a,b,step=.5): bake_matrix(o,fn,math.floor(F(a)),math.ceil(F(b)),step)
def T(*v): return Matrix.Translation(v)
def E(x,y,z): return Euler((R(x),R(y),R(z)),'XYZ').to_matrix().to_4x4()
def lightkeys(o,keys,a=0,b=None,ease=ss): bake_val(o.data,'energy',lambda t:kf(keys,t,ease),F(a),F(b or END))
# ---------------------------------------------------------------- particles: ballistic specks driven by story time, geometry nodes
def specks(name,col,mat_,pts,seg=1,smooth=True):
    """pts: (pos, vel, t0, size, life). x = p + v*(1-exp(-k a))/k + g-term, a = story - t0"""
    me=bpy.data.meshes.new(name); me.from_pydata([p[0] for p in pts],[],[])
    for an,ty,ix in(('vel','FLOAT_VECTOR',1),('t0','FLOAT',2),('siz','FLOAT',3),('life','FLOAT',4)):
        a=me.attributes.new(an,ty,'POINT')
        if ty=='FLOAT': a.data.foreach_set('value',[p[ix] for p in pts])
        else: a.data.foreach_set('vector',[c for p in pts for c in p[ix]])
    o=link(bpy.data.objects.new(name,me),col); ng=bpy.data.node_groups.new(name,'GeometryNodeTree'); I=ng.interface
    I.new_socket('G','INPUT','NodeSocketGeometry') if False else I.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry'); st=I.new_socket('Story',in_out='INPUT',socket_type='NodeSocketFloat'); dr=I.new_socket('Drag',in_out='INPUT',socket_type='NodeSocketFloat'); gr=I.new_socket('Grav',in_out='INPUT',socket_type='NodeSocketFloat'); I.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    n=ng.nodes; l=ng.links; gi=n.new('NodeGroupInput'); go=n.new('NodeGroupOutput')
    def at(nm,ty='FLOAT'): x=n.new('GeometryNodeInputNamedAttribute'); x.data_type=ty; x.inputs['Name'].default_value=nm; return x.outputs['Attribute']
    def m(op,a,b=None,cl=False):
        x=n.new('ShaderNodeMath'); x.operation=op; x.use_clamp=cl
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: l.new(v,x.inputs[i])
        return x.outputs[0]
    def vm(op,a,b=None,s=None):
        x=n.new('ShaderNodeVectorMath'); x.operation=op; l.new(a,x.inputs[0])
        if b is not None: l.new(b,x.inputs[1])
        if s is not None: l.new(s,x.inputs['Scale'])
        return x.outputs[0]
    age=m('SUBTRACT',gi.outputs['Story'],at('t0')); ag=m('MAXIMUM',age,0.); k=gi.outputs['Drag']
    q=m('DIVIDE',m('SUBTRACT',1.,m('EXPONENT',m('MULTIPLY',m('MULTIPLY',ag,k),-1.))),k); disp=vm('SCALE',at('vel','FLOAT_VECTOR'),s=q)
    gz=m('MULTIPLY',m('MULTIPLY',m('MULTIPLY',ag,ag),gi.outputs['Grav']),-.5); cx=n.new('ShaderNodeCombineXYZ'); l.new(gz,cx.inputs[2]); off=vm('ADD',disp,cx.outputs[0])
    sp=n.new('GeometryNodeSetPosition'); l.new(gi.outputs['G'],sp.inputs[0]); l.new(off,sp.inputs['Offset'])
    alive=m('MULTIPLY',m('GREATER_THAN',age,0.),m('SUBTRACT',1.,m('DIVIDE',ag,at('life')),True)); fade=m('POWER',alive,.35); size=m('MULTIPLY',at('siz'),fade)
    ic=n.new('GeometryNodeMeshIcoSphere'); ic.inputs['Radius'].default_value=1; ic.inputs['Subdivisions'].default_value=seg
    sm=n.new('GeometryNodeSetShadeSmooth'); l.new(ic.outputs[0],sm.inputs[0]); mt=n.new('GeometryNodeSetMaterial'); mt.inputs['Material'].default_value=mat_; l.new(sm.outputs[0],mt.inputs[0])
    mp=n.new('GeometryNodeMeshToPoints'); l.new(sp.outputs[0],mp.inputs[0]); mp.inputs['Radius'].default_value=.001
    ii=n.new('GeometryNodeInstanceOnPoints'); l.new(mp.outputs[0],ii.inputs['Points']); l.new(mt.outputs[0],ii.inputs['Instance']); l.new(size,ii.inputs['Scale']); l.new(ii.outputs[0],go.inputs[0])
    mo=o.modifiers.new('gn','NODES'); mo.node_group=ng; o['ids']=(st.identifier,dr.identifier,gr.identifier); return o,mo,(st.identifier,dr.identifier,gr.identifier)
def drive(o,mo,ids,drag,grav,clock,a,b):
    I=mo.properties.inputs; getattr(I,ids[1]).value=float(drag); getattr(I,ids[2]).value=float(grav); bake_val(o,f'modifiers["gn"].properties.inputs.{ids[0]}.value',clock,F(a),F(b))
# ================================================================= HALL
def hall():
    sc=bpy.context.scene; sc.name='HALL'; S,d,col=HL.build(sc); rnd=random.Random(7); hero=bpy.data.collections.new('HERO'); col.children.link(hero); fin=bpy.data.collections.new('FINALE'); col.children.link(fin); cast=bpy.data.collections.new('CASTER'); col.children.link(cast)
    T1=A.TL['cuts'][0]['to']; span=[(0,T1)]
    # ---- tower
    fa=P.faucet(hero,d); f0=T(0,0,ZT)@E(0,0,-35)
    def fbase(t): return f0@T(0,0,ring(t,H['ac1'],-.0025,60,16)) if t<H['fall'] else f0
    baker(fa,lambda t:A.wreck(t,'faucet',fbase),0,T1); visible(fa,span)
    lv=bpy.data.objects['faucet_lever']; bake_val(lv,'rotation_euler',lambda t:R(-14*eout((t-H['ac1'])/.06)-ring(t,H['ac1'],5,38,9)),0,F(T1))
    items={}
    for i,(n,land,*_) in enumerate(A.ST):
        o=P.heater(hero,d) if n=='heater' else P.ac(hero,d,n,dust=[.95,.8,1.05,.9][i]); items[n]=o
        baker(o,lambda t,n=n:A.wreck(t,n,lambda q:A.tower(q)[n]),land-.5,T1); visible(o,[(land-.5,T1)])
        if n!='heater':
            fl=bpy.data.objects[n+'_flap']; rest=fl['rest']
            bake_val(fl,'rotation_euler',lambda t,land=land:rest-R(34)+R(sum(ring(t,l2,a*7,15,3.6) for _,l2,*_,a in A.ST if l2>=land)+ring(t,H['fall']+.1,16,9,.4)*(1 if t<A.FZ else math.exp(-(t-A.FZ)*8))),F(land-.5),F(T1))
    hd=P.handle(hero,d); baker(hd,lambda t:A.wreck(t,'handle',lambda q:A.on_ac1(q,'handle')),H['handle']-.5,T1); visible(hd,[(H['handle']-.5,T1)])
    bake_val(bpy.data.objects['handle_lv'],'rotation_euler',lambda t:R(-38*eout((t-H['handle'])/.10)+ring(t,H['handle'],26,13,2.2)+sum(ring(t,H[x],7,13,2.6) for x in('ac2','ac3','ac4','heater'))),F(H['handle']-.5),F(T1),index=2)
    hs=P.hose(hero,d); baker(hs,lambda t:A.wreck(t,'hose',lambda q:A.on_ac1(q,'hose')),H['hose']-.5,T1); visible(hs,[(H['hose']-.5,T1)])
    pv=bpy.data.objects[hs['piv']]; sw=lambda t,k:sum(ring(t,H[x],a,5.6,.85) for x,a in(('hose',30),('ac2',5),('ac3',5),('ac4',5),('heater',9)))*k if t<A.FZ else sw(A.FZ-.001,k)+18*k*(1-math.exp(-(t-A.FZ)/A.TAU))
    bake_val(pv,'rotation_euler',lambda t:R(sw(t,1)),F(H['hose']-.5),F(T1),index=1); bake_val(pv,'rotation_euler',lambda t:R(-sw(t+.12,.45)),F(H['hose']-.5),F(T1),index=0)
    ca=P.toycar(hero,d,'car',A.CS); baker(ca,lambda t:A.wreck(t,'car',A.car),H['car']-.5,T1); visible(ca,[(H['car']-.5,T1)])
    for w in ca['wheels']: bake_val(bpy.data.objects[w],'rotation_euler',lambda t:A.car_wheel(min(t,A.FZ))+(t-A.FZ)*1.2*(t>A.FZ),F(H['car']-.7),F(T1),index=1)
    # ---- table dressing
    da=P.dallah(hero,d); D0=T(-.262,.232,ZT)@E(0,0,18); hits=[(H['ac1'],1.),(H['ac2'],.6),(H['ac3'],.6),(H['ac4'],.7),(H['heater'],1.3)]
    jig=lambda t,k,ph:T(0,0,sum(A.hop(t,h,.010*a*k) for h,a in hits))@E(sum(ring(t,h,2.6*a*k,23+ph,6) for h,a in hits),sum(ring(t,h,2.2*a*k,19+ph,6) for h,a in hits),0)
    baker(da,lambda t:D0@jig(min(t,A.FZ),.7,0),0,END)
    for i,(x,y) in enumerate([(.205,-.085),(.150,.235)]):
        q=P.finjan(hero,d,f'finjan{i}'); B0=T(x,y,ZT); 
        baker(q,lambda t,i=i,B0=B0:(A.wreck(t,f'finjan{i}',lambda u:B0@jig(u,1.25,4+i)) if t<T1 else B0),0,END)
        co_=next((c['from'],c['to']) for c in A.TL['cuts'] if c['id']=='COIN')
        if i==1: visible(q,[(0,co_[0]),(co_[1],END)])
    ph=P.phone(hero,d,'phone',P.screen_mat('scr_rec',os.path.join(A_DIR,'screens/rec/rec_0001.jpg'),(150,0),1.35)); ph0=T(-.188,.040,ZT+.0745)@E(0,0,13)@E(73,0,0)
    baker(ph,lambda t:A.wreck(t,'phone',lambda u:ph0@jig(u,.45,2)),0,A.FZ-.02); visible(ph,[(0,A.FZ-.017)])
    pm=P.phone(hero,d,'phonemsg',P.screen_mat('scr_msg',os.path.join(A_DIR,'screens/msg.jpg'),None,2.4)); baker(pm,lambda t:A.wreck(t,'phone',lambda u:ph0),A.FZ-.1,T1); visible(pm,[(A.FZ-.017,T1)])
    # ---- water: hanging drop, drips, puddle
    a=R(-35); tip=Vector((.1375*math.sin(a),-.1375*math.cos(a),ZT+.0795)); drp=lathe('drop',[(0,-.0040),(.0018,-.0036),(.0033,-.0018),(.0037,.0002),(.0032,.0022),(.0018,.0048),(.0007,.0072),(0,.0086)],hero,d['water'],32); drp.modifiers.clear()
    prev=[-2.2]+A.DRIPS; ft=math.sqrt(2*.076/9.81)
    def drop(t):
        for p,h in zip(prev,prev[1:]):
            if t<h:
                rel=h-ft
                if t<rel: g=clamp((t-p-.1)/(rel-p-.1)); s=.25+.75*g**.6; wob=1+.05*math.sin(t*19)*g; return T(*(tip+Vector((0,0,-.0052*s-.0012*g))))@Matrix.Diagonal((s*(1.02-.10*g)/wob,s*(1.02-.10*g)/wob,s*(1+.22*g)*wob,1))
                q=t-rel; return T(*(tip+Vector((0,0,-.0064-4.905*q*q))))@Matrix.Diagonal((.96,.96,1.02,1))
        return T(*(tip+Vector((0,0,-.03))))@Matrix.Diagonal((1,1,1,1))
    baker(drp,drop,0,A.FZ,1/4 if False else .5); visible(drp,[(0,A.H['fall'])])
    pud=lathe('puddle',[(0,.0011),(.010,.00095),(.0145,.0006),(.0165,0),(0,0)],hero,P.film_mat(),48); pud.modifiers.clear(); pd=lambda t:.35+sum(.16*eout((t-h)/.25)+ring(t,h,.10,30,7) for h in A.DRIPS); baker(pud,lambda t:T(tip.x+.002,tip.y,ZT+.0002)@Matrix.Diagonal((pd(t),pd(t)*.86,1,1)),0,END,1); visible(pud,[(H['drip1'],T1)])
    sp=[]
    for h in A.DRIPS:
        for i in range(11): an=rnd.uniform(0,6.28); v=rnd.uniform(.10,.34); sp.append(((tip.x,tip.y,ZT+.002),(v*math.cos(an),v*math.sin(an),rnd.uniform(.35,.85)),h,rnd.uniform(.0005,.0013),.16))
    for h in (H['hose']+.35,H['hose']+.95,H['ac3']+.3,H['heater']+.4,17.1,18.4): sp.append(((.262,-.135,ZT+HF_()+.02),(.05,-.02,-.2),h,.0024,.5))
    o,mo,ids=specks('drips',hero,d['water'],sp,2); drive(o,mo,ids,.4,9.81,A.story,0,A.FZ); visible(o,[(0,A.FZ)])
    # ---- impact dust + the frozen cloud
    dm=mat('dustspeck',(.42,.35,.27,1),.95); wd=[]
    for i,(n,land,hh,yaw,dx,*_) in enumerate(A.ST):
        z=ZT+A.HF+i*A.HA
        for _ in range(95 if n!='heater' else 60): 
            x=rnd.uniform(-.42,.42); sy=rnd.choice((-1,1)); wd.append(((x,sy*.10,z+rnd.uniform(0,.02)+(A.HA if rnd.random()<.55 else 0)),(x*rnd.uniform(.6,2.6),sy*rnd.uniform(.15,1.1),rnd.uniform(.1,1.1)),land,rnd.uniform(.0006,.0019)*(1.35 if rnd.random()<.12 else 1),rnd.uniform(.8,2.0)))
    for h in(H['handle'],H['hose']):
        for _ in range(18): x=rnd.uniform(-.1,.1)+(-.24 if h==H['handle'] else .12); wd.append(((x,0,ZT+A.HF+A.HA),(rnd.uniform(-.5,.5),rnd.uniform(-.5,.3),rnd.uniform(.2,.8)),h,rnd.uniform(.0005,.0013),1.1))
    o,mo,ids=specks('dust',hero,dm,wd); drive(o,mo,ids,3.2,.55,A.story,0,A.FZ+1); visible(o,[(H['ac1'],A.FZ+.1)])
    fz=[];wt=[]
    for _ in range(620):
        z=rnd.uniform(ZT+.1,2.7); an=rnd.uniform(0,6.28); v=rnd.uniform(.4,3.4); fz.append(((rnd.uniform(-.4,.4),rnd.uniform(-.12,.12),z),(v*math.cos(an)*1.1,v*math.sin(an)*1.3,rnd.uniform(-.3,1.7)),H['fall']-.02+rnd.uniform(0,.12),rnd.uniform(.0011,.0036)*(1.7 if rnd.random()<.1 else 1),40))
    for _ in range(210):
        an=rnd.uniform(0,6.28); v=rnd.uniform(.5,2.6); wt.append(((rnd.uniform(-.1,.1),rnd.uniform(-.1,.1),ZT+rnd.uniform(.02,.25)),(v*math.cos(an),v*math.sin(an)-.35,rnd.uniform(1.0,4.4)),H['fall']+rnd.uniform(0,.16),rnd.choice((.003,.0042,.0058,.0075,.010))*rnd.uniform(.8,1.15),40))
    o,mo,ids=specks('frozendust',hero,dm,fz); drive(o,mo,ids,2.4,1.2,lambda t:A.story(t)+(3.2*max(0,t-A.TH)**1.5),H['fall']-.1,T1); visible(o,[(H['fall']-.02,T1)])
    o,mo,ids=specks('frozenwater',hero,d['water'],wt,3); drive(o,mo,ids,1.1,9.81*.55,lambda t:A.story(t)+(1.2*max(0,t-A.TH)**1.5),H['fall']-.1,T1); visible(o,[(H['fall']-.02,T1)])
    # ---- the price: shadow, then matter
    PL=Vector((-.45,-4.3,3.15)); yw=3.2; f=H['focus']
    dg=to_mesh(text3d('digits','٢٤٩','BalooBhaijaan2.ttf',1.0,fin,HL.price_mat(),800,.085,.014)); k=HL.DIG_W/dg['ink'][0]; dg.data.transform(Matrix.Diagonal((k,k,1,1))); dg.visible_glossy=False; dg.data.transform(Matrix.Rotation(R(90),4,'X'))
    pop=lambda t:kf([(H['pop']-.02,0),(H['pop']+.32,1)],t,lambda x:back(x,2.0)); DC=Vector((0,yw,HL.DIG_Z)); IT=A.TL['cuts'][-1]['from']+.004
    baker(dg,lambda t:T(DC.x,DC.y+.110-.225*pop(t),DC.z),H['pop']-.2,END); visible(dg,[(H['pop']-.05,T1),(IT,END)])
    cs=dg.copy(); cs.data=dg.data.copy(); cs.animation_data_clear(); cs.name='shadow_caster'; cs.rotation_mode='XYZ'; cs.location=(0,0,0); cs.rotation_quaternion=(1,0,0,0); cast.objects.link(cs); cs.data.materials.clear(); cs.data.materials.append(mat('caster',(0,0,0,1),1))
    CSF=.30; me=cs.data
    for v in me.vertices: w=Vector((v.co.x,0,v.co.z))+DC; v.co=PL+(w-PL)*(CSF+.0004*(v.co.y>0))
    me.update(); HID=('visible_camera','visible_diffuse','visible_glossy','visible_transmission','visible_volume_scatter')
    for a_ in HID: setattr(cs,a_,False)
    curve_keys(cs,'hide_render',0,[-10,F(f-1.0),F(H['pop']+.4)],[1,0,1],'CONSTANT')
    # the wreck's own silhouettes slide together, melt, and come back as the number
    sil=[]
    for i,(w0,r0,s0,w1,s1) in enumerate((((-.44,2.04),-33,(.98,.55),(-.64,HL.DIG_Z),(.50,.80)),((1.00,1.72),52,(1.05,.36),(.63,HL.DIG_Z),(.52,.80)),((.16,.92),14,(1.10,.40),(.0,HL.DIG_Z),(.52,.78)))):
        o=box(f'sil{i}',(1,.002,1),(0,0,0),cast,mat('caster',(0,0,0,1),1),0)
        for a_ in HID: setattr(o,a_,False)
        def m(t,w0=w0,r0=r0,s0=s0,w1=w1,s1=s1,i=i):
            q=ss5((t-(f-1.14)-.05*i)/.66); c=Vector((lerp(w0[0],w1[0],q),yw,lerp(w0[1],w1[1],q)+.10*math.sin(math.pi*q)*(1 if i==2 else -1))); C=PL+(c-PL)*CSF; rr=lerp(r0,0 if i!=1 else 90,q); sz=(lerp(s0[0],s1[0] if i!=1 else s1[1],q),lerp(s0[1],s1[1] if i!=1 else s1[0],q))
            return T(*C)@E(0,-rr,0)@Matrix.Diagonal((sz[0]*CSF,1,sz[1]*CSF,1))
        baker(o,m,f-2.3,f+.2); curve_keys(o,'hide_render',0,[-10,F(f-2.2),F(f-.1)],[1,0,1],'CONSTANT'); sil.append(o)
    ink_flat=mat('ink_flat',(.0065,.022,.060,1),.9)  # signwriting: flush with the wall, no gloss, no doubled shadow
    for nm,tx,sz,x,z,t0 in(('riyal','ريال',.300,.660,1.262,VO['b1c']+1.40),('vat','شامل الضريبة',.224,-.330,1.262,VO['b1d']+.02)):
        o=to_mesh(text3d(nm,tx,'Rubik.ttf',sz,fin,ink_flat,800,.0024,.0006)); o.data.transform(Matrix.Rotation(R(90),4,'X')); baker(o,lambda t,x=x,z=z,t0=t0:T(x,yw+.010-.0132*kf([(t0,0),(t0+.24,1)],t,lambda q:back(q,1.9)),z),t0-.1,END); visible(o,[(t0-.03,T1),(IT,END)]); print(nm,'ink',list(o['ink']),'x',x-o['ink'][0]/2,x+o['ink'][0]/2)
    # light rigs for the reveal, light-linked
    wallrx=bpy.data.collections.new('RX_WALL'); 
    for n in ('wall_back','reveal'):
        if bpy.data.objects.get(n): wallrx.objects.link(bpy.data.objects[n])
    for o in [x for x in bpy.data.objects if x.name.startswith(('seat','back','pil','sofa','flute'))]: wallrx.objects.link(o)
    BS=bpy.data.collections.new('BLK_SIL'); [BS.objects.link(o) for o in sil]
    BC=bpy.data.collections.new('BLK_CAST'); BC.objects.link(cs); BN=bpy.data.collections.new('BLK_NONE'); BN.objects.link(bpy.data.objects['skirt'])
    def rl(nm,bl,size):
        o=light(nm,'SPOT',col,PL,0,(1,.80,.58),(0,yw,1.95),spot_size=R(43),spot_blend=.95,shadow_soft_size=size); o.light_linking.receiver_collection=wallrx; o.light_linking.blocker_collection=bl; return o
    LA=rl('rev_silhouettes',BS,.06); LB=rl('rev_digits',BC,.155); LC=rl('rev_open',BN,.06); P0=4200; BD=bpy.data.collections.new('BLK_DIGITS'); [BD.objects.link(o) for o in fin.objects if o.name.startswith('digits')]; LC.location=(-2.7,-2.6,4.3); aim(LC,(0,yw,1.95)); LC.data.spot_size=R(52); LC.light_linking.blocker_collection=BD  # raking light: the number throws its own shadow
    lightkeys(LA,[(f-1.80,0),(f-1.25,P0),(f-.62,P0),(f-.40,0)],A.FZ,T1); lightkeys(LB,[(f-.62,0),(f-.40,P0*.86),(H['pop']-.03,P0*.86),(H['pop']+.17,0)],A.FZ,T1); lightkeys(LC,[(f-.62,0),(f-.40,P0*.13),(H['pop']-.03,P0*.13),(H['pop']+.17,P0*.92),(T1,P0*.92),(T1+.01,0)],A.FZ,END)
    soft=lambda t:math.exp(kf([(f-1.50,math.log(.085)),(f-.62,math.log(.125))],t)) if t<f-.62 else math.exp(kf([(f-.48,math.log(.125)),(f+.02,math.log(.004))],t,lambda x:ss(x)**.9))
    bake_val(LB.data,'shadow_soft_size',soft,F(A.FZ),F(T1)); bake_val(LA.data,'shadow_soft_size',soft,F(A.FZ),F(T1))
    ND=bpy.data.collections.new('RX_NOT_DIGITS'); ND.objects.link(dg); ND.collection_objects[0].light_linking.link_state='EXCLUDE'; S['sun'].light_linking.receiver_collection=ND
    DL=light('digit_key','AREA',col,(.15,-1.7,3.2),0,(1,.95,.88),(0,yw,1.93),shape='RECTANGLE',size=1.8,size_y=1.8); dr=bpy.data.collections.new('RX_DIG'); dr.objects.link(dg); DL.light_linking.receiver_collection=dr; lightkeys(DL,[(H['pop']-.02,0),(H['pop']+.12,105),(T1,105),(T1+.01,85),(END,85)],H['pop']-.2,END)
    hx_=bpy.data.collections.new('RX_HERO')
    for o in hero.objects:
        if o.type=='MESH': hx_.objects.link(o)
    S['rim'].light_linking.receiver_collection=hx_; S['rimL'].light_linking.receiver_collection=hx_
    HD=light('hero_dusk','AREA',col,(-2.6,-2.4,2.4),0,(1,.74,.46),(0,.2,1.3),shape='RECTANGLE',size=.9,size_y=1.8); HD.light_linking.receiver_collection=hx_; lightkeys(HD,[(A.FZ+.5,0),(f-.6,95),(T1,95),(T1+.01,0)],A.FZ,END)
    # ---- day light story
    f1=A.FZ; sun=S['sun']; sun.rotation_mode='QUATERNION'
    az=lambda t:kf([(f1+.40,58),(f-1.45,4)],t,ss) if t<T1 else 50.; el=lambda t:kf([(f1+.40,30),(f-1.45,5)],t,ss) if t<T1 else 33.
    N=[i for i in range(0,int(F(END))+1)]; Q=[HL.sun_dir(sun,az(i/FPS),el(i/FPS)) for i in N]
    for i in range(4): curve_keys(sun,'rotation_quaternion',i,N,[q[i] for q in Q])
    J=T1+.001; ca_,cb_=next((c['from'],c['to']) for c in A.TL['cuts'] if c['id']=='CTA'); pp=H['pop']
    def en(o,day,dusk,lift,end,cta):  # day -> dusk in frozen time -> the room breathes again with the price -> bright morning, dim only behind the phone
        lightkeys(o,[(0,day),(f1+.25,day),(f-.8,dusk),(pp-.02,dusk),(pp+.35,lift),(T1,lift),(J,end),(ca_-.001,end),(ca_,cta),(cb_-.001,cta),(cb_,end),(END,end)],0,END)
    en(S['key'],185,13,95,200,58); en(S['fill'],14,8,14,26,9); en(S['rim'],170,230,200,90,130); en(S['rimL'],150,210,170,85,45); en(S['cove'],60,4,34,66,16)
    lightkeys(S['sun'],[(0,7.5),(f1+.3,7.5),(f-1.5,4.2),(f-1.0,0),(T1,0),(J,6.5),(ca_-.001,6.5),(ca_,.9),(cb_-.001,.9),(cb_,6.5),(END,6.5)],0,END)
    EW=light('end_wash','SPOT',col,(.0,-.6,1.2),0,(1,.93,.82),(0,yw,3.05),spot_size=R(40),spot_blend=1.,shadow_soft_size=.4); EW.light_linking.receiver_collection=wallrx; lightkeys(EW,[(cb_-.01,0),(cb_,150),(END,150)],cb_-.1,END)
    w=S['world'].node_tree; bake_val(w,'nodes["Background"].inputs[1].default_value',lambda t:kf([(f1+.25,.34),(f-.8,.06),(pp-.02,.06),(pp+.35,.17),(T1,.17),(J,.36),(ca_-.001,.36),(ca_,.15),(cb_-.001,.15),(cb_,.36)],t),0,F(END))
    # ---- something looms over the faucet
    bl=box('loom',(1.3,.75,.05),(0,0,0),cast,mat('caster',(0,0,0,1),1),0); 
    for a_ in('visible_camera','visible_glossy','visible_transmission'): setattr(bl,a_,False)
    baker(bl,lambda t:T(-.66,-.41,.98)@T(-1.25*(1-ss(clamp((t-H['shadow'])/.85))),.5*(1-ss(clamp((t-H['shadow'])/.85))),.25*(1-clamp((t-H['shadow'])/.85)))@E(0,0,12),H['shadow']-.1,H['ac1']+.1); visible(bl,[(H['shadow']-.05,H['ac1']+.05)])
    # ---- rooms answer: warm light spills when each voice calls out
    def spill(nm,loc,tg,c,wins,e,sz=R(38)):
        o=light(nm,'SPOT',col,loc,0,c,tg,spot_size=sz,spot_blend=.35,shadow_soft_size=.12); bake_val(o.data,'energy',lambda t:e*max(ss((t-a)/.10)*(1-ss((t-b)/.5)) for a,b in wins),0,F(22.5)); return o
    spill('v_mother',(3.3,-.2,1.9),(1.5,3.2,1.75),(1,.74,.42),[(VO['m1']-.05,6.5),(VO['m3']-.05,15.5)],620); spill('v_girl',(-2.7,.6,4.7),(-1.15,3.2,3.35),(1,.80,.62),[(6.45,8.0)],560,R(30)); spill('v_teen',(3.0,.8,4.6),(1.35,3.2,3.2),(.72,.86,1),[(7.9,9.25)],520,R(30)); spill('v_grandma',(-3.0,.2,1.5),(-1.35,3.2,1.6),(1,.66,.34),[(9.3,13.6)],520)
    # ---- hero camera
    cm=HL.cam(sc,'CAM_HALL',(0,-3,1.2),(0,0,1.2)); cm.rotation_mode='QUATERNION'; n=int(F(T1)); st=[i/2 for i in range(0,2*n+1)]; L=[];Qs=[];le=[];fo=[];fs=[];pq=None
    for x in st:
        e,g,l,ff,fst,roll=A.hero_cam(x/FPS); q=(g-e).to_track_quat('-Z','Y')@Quaternion((0,0,1),R(roll)); 
        if pq and pq.dot(q)<0: q=-q
        pq=q; L.append(e);Qs.append(q);le.append(l);fo.append(ff);fs.append(fst)
    for i in range(3): curve_keys(cm,'location',i,st,[v[i] for v in L])
    for i in range(4): curve_keys(cm,'rotation_quaternion',i,st,[v[i] for v in Qs])
    curve_keys(cm.data,'lens',0,st,le); curve_keys(cm.data,'dof.focus_distance',0,st,fo); curve_keys(cm.data,'dof.aperture_fstop',0,st,fs)
    finale(sc,col,fin,d,S); HL.quality(sc); return sc
def HF_(): return A.HF
def simplecam(sc,name,keys,a,b,f=2.8,shake=()):
    """keys (t,eye,target,lens,focus or None)"""
    c=HL.cam(sc,name,keys[0][1],keys[0][2],keys[0][3],f); c.rotation_mode='QUATERNION'; st=[F(a)+i/2 for i in range(int(2*(F(b)-F(a)))+1)]; L=[];Q=[];le=[];fo=[];pq=None
    for x in st:
        t=x/FPS; e=A.path([(k[0],k[1]) for k in keys],t); g=A.path([(k[0],k[2]) for k in keys],t); l=A.path([(k[0],(k[3],k[4] or (Vector(k[2])-Vector(k[1])).length)) for k in keys],t)
        for h,am in shake: e=e+Vector((ring(t,h,am*.6,49,9),0,ring(t,h,am,61,9)))
        q=(g-e).to_track_quat('-Z','Y')
        if pq and pq.dot(q)<0: q=-q
        pq=q; L.append(e);Q.append(q);le.append(l[0]);fo.append(l[1])
    for i in range(3): curve_keys(c,'location',i,st,[v[i] for v in L])
    for i in range(4): curve_keys(c,'rotation_quaternion',i,st,[v[i] for v in Q])
    curve_keys(c.data,'lens',0,st,le); curve_keys(c.data,'dof.focus_distance',0,st,fo); return c
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'finale.py'),encoding='utf8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fixes.py'),encoding='utf8').read())
if __name__=='__main__':
    AV=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [a for a in sys.argv[1:] if a.endswith('.blend')]; out=AV[0] if AV else os.path.join(ROOT,'blender','damak_jay.blend'); hall()
    for n,fn in FIXES.items():
        if not ONLY or n in ONLY: fn()
    for s in bpy.data.scenes: s.frame_start=0; s.frame_end=int(F(END))-1; s.render.fps=30
    for i in bpy.data.images:
        if i.filepath and i.source in('FILE','SEQUENCE'): i.filepath=bpy.path.relpath(bpy.path.abspath(i.filepath),start=os.path.dirname(out)) if os.path.isabs(bpy.path.abspath(i.filepath)) else i.filepath
    bpy.ops.wm.save_as_mainfile(filepath=out,compress=True,relative_remap=False); print('SAVED',out,round(os.path.getsize(out)/1e6,1),'MB',len(bpy.data.objects),'objects')
