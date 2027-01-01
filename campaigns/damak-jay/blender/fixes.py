# executed inside build.py: the "everything goes home" shots
def newscene(n,world='brown_photostudio_02',ws=.5):
    s=bpy.data.scenes.new(n); w=bpy.data.worlds.new('W_'+n); s.world=w; w.use_nodes=True; t=w.node_tree; e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=img(f'hdri/{world}_1k.hdr','Linear Rec.709'); t.links.new(e.outputs[0],t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value=ws; return s,s.collection,P.M()
def tiles(name,tint,tex='long_white_tiles',scale=1.6): return pbr(name,tex,scale,tint=tint,tintfac=.85,rough=(.06,.28),bump=.35,sat=.35,coat=.4)
def arrive(t,t0,G,off,rot=(0,0,0),T_=.30):
    """fly in decelerating only at contact, then a short damped seat"""
    u=clamp((t0-t)/T_); q=u*u*.75+u*.25; s=ring(t,t0,1,46,15); return T(*(Vector(off)*q-Vector(off).normalized()*.004*s))@G@E(*(a*q for a in rot))
def spk(nm,col,m_,o,n,t0,v,sz,life,drag,grav,a,b,seed=3,spread=(.03,.03,.03)):
    r=random.Random(seed); pts=[]
    for _ in range(n): an=r.uniform(0,6.28); vv=r.uniform(.15,1)*v; pts.append(((o[0]+r.uniform(-1,1)*spread[0],o[1]+r.uniform(-1,1)*spread[1],o[2]+r.uniform(-1,1)*spread[2]),(vv*math.cos(an),-abs(vv)*r.uniform(.2,1),vv*math.sin(an)+.2*v),t0+r.uniform(0,.05),r.uniform(.5,1.2)*sz,life*r.uniform(.6,1.2)))
    ob,mo,ids=specks(nm,col,m_,pts,2); drive(ob,mo,ids,drag,grav,lambda t:t,a,b); return ob
def cut(n): c=next(c for c in A.TL['cuts'] if c['id']==n); return c['from'],c['to']
def fix_faucet():
    s,c,d=newscene('FIXF',ws=.28); a,b=cut('FIXF'); t0=H['dock_faucet']; HL.marble()
    box('v_top',(1.6,.55,.04),(0,.1,-.02),c,bpy.data.materials['tabletop'],.004); box('v_front',(1.6,.5,.4),(0,.12,-.24),c,pbr('walnut','european_walnut_veneer_04',.9,rough=(.28,.55),bump=.15,val=.8),.004); box('v_wall',(2.6,.05,2),(0,.40,.6),c,tiles('tile_sage','#B9C4B4'),0)
    bowl=lathe('bowl',[(.06,.0),(.12,.012),(.170,.060),(.186,.112),(.182,.116),(.176,.112),(.160,.062),(.110,.022),(.03,.012),(0,.012)],c,d['porcelain'],96); bowl.location=(-.045,-.075,0); lathe('waste',[(0,.0135),(.022,.0145),(.024,.0125)],c,d['chrome'],40).location=(-.045,-.075,0)
    f=P.faucet(c,d,'faucet_h'); G=T(.045,.185,0)@E(0,0,-22); baker(f,lambda t:arrive(t,t0,G,(-.075,-.24,.115),(-62,34,105),.32),a-.1,b+.1); f.scale=(1.0,)*3
    vz,_=append_model('ceramic_vase_01',c); vz.location=(.36,.24,0); vz.scale=(.62,)*3
    spk('spl',c,d['water'],(-.02,.05,.10),26,t0,1.3,.0022,.6,1.2,9.8,a,b)
    light('k','AREA',c,(-.9,-.6,1.1),11,(1,.90,.78),(0,.1,.08),size=.6); r_=light('r','AREA',c,(.8,.1,.9),9,(.82,.90,1),(0,.1,.1),shape='RECTANGLE',size=.15,size_y=.9)
    baker(r_,lambda t:T(.8-1.1*ss((t-t0)/.42),.1,.9)@(Vector((0,.1,.1))-Vector((.8-1.1*ss((t-t0)/.42),.1,.9))).to_track_quat('-Z','Y').to_matrix().to_4x4(),a,b,1)
    simplecam(s,'CAM_FIXF',[(a,(-.255,-.330,.250),(.022,.125,.112),50,.54),(b,(-.205,-.275,.225),(.026,.125,.110),50,.47)],a,b,2.6,[(t0,.006)]); HL.quality(s); return s
def fix_door():
    s,c,d=newscene('FIXD'); a,b=cut('FIXD'); t0=H['dock_handle']; w=pbr('door_oak','european_walnut_veneer_04',.8,rough=(.24,.5),bump=.12,val=.95,coat=.3,rot=0)
    box('leaf',(.95,.044,2.1),(-.22,0,0),c,w,.004); box('groove1',(.95,.004,.006),(-.22,-.0205,.30),c,d['black'],0); box('groove2',(.95,.004,.006),(-.22,-.0205,-.30),c,d['black'],0); box('jamb',(.09,.12,2.2),(.315,.0,0),c,mat('jambw',(.72,.68,.61,1),.45),.004); box('wall',(1.2,.10,2.2),(.97,.02,0),c,pbr('plaster','painted_plaster_wall',.45,tint='#EAD8BC',tintfac=.8,rough=(.74,.95),bump=.14,sat=.35,val=1.12),0)
    h=P.handle(c,d,'handle_h'); G=T(.170,-.0222,0)@E(90,0,0); M_=lambda t:arrive(t,t0,G,(-.045,-.27,.02),(58,-40,115),.25); baker(h,M_,a-.1,b+.1); h2=bpy.data.objects['handle_h_lv']; h2.scale=(-1,1,1); bake_val(h2,'rotation_euler',lambda t:R(ring(t,t0,-24,24,6)),F(a),F(b),index=2)
    sd=P.screwdriver(c,d); sp=lambda t:-1500*clamp((t-t0-.02)/.55)*.55; baker(sd,lambda t:T(.170,-.0325-.40*(1-eout((t-t0+.12)/.16,2)) ,.103)@E(90,0,0)@E(0,0,sp(t)),a,b,.5); 
    spk('wd',c,mat('dustspeck',(.42,.35,.27,1),.95),(.17,-.03,0),30,t0,.7,.0012,.7,3,1.,a,b,spread=(.03,.0,.12))
    light('k','AREA',c,(-1.1,-1.0,.9),34,(1,.88,.74),(.1,0,0),size=.7); light('r','AREA',c,(.75,-.45,.6),9,(.80,.90,1),(.15,0,0),shape='RECTANGLE',size=.12,size_y=.8)
    simplecam(s,'CAM_FIXD',[(a,(-.02,-.62,.13),(.150,-.02,.040),50,.63),(b,(.005,-.54,.11),(.152,-.02,.038),50,.55)],a,b,2.8,[(t0,.006)]); HL.quality(s); return s
def fix_hose():
    s,c,d=newscene('FIXH'); a,b=cut('FIXH'); t0=H['dock_hose']; box('w',(2.4,.05,2.4),(0,.05,0),c,tiles('tile_sand','#D8CDBB','long_white_tiles',1.6),0)
    # valve + bracket
    v=empty('valve',c,(-.10,.025,-.16)); lathe('esc',[(0,0),(.032,0),(.030,.006),(.015,.009),(.013,.045),(0,.045)],c,d['chrome'],48,v).rotation_euler=(R(90),0,0); lathe('valve_b',[(0,-.02),(.012,-.02),(.012,.03),(.016,.034),(.016,.052),(0,.054)],c,d['chrome'],40,v,(0,-.048,0)); box('brk',(.044,.012,.05),(.10,.019,.085),c,d['chrome'],.004); lathe('ringb',[(.0150,-.006),(.0195,-.006),(.0195,.006),(.0150,.006),(.0150,-.006)],c,d['chrome'],48).location=(.10,-.012,.085); box('brk2',(.014,.03,.012),(.10,.006,.085),c,d['chrome'],.003)
    hd=empty('hose_h',c); rib=lambda n:(lambda u:.0068+.0011*(1 if int(u*n)%2 else -1)); base=[(-.10,-.0,-.185),(-.098,-.014,-.25),(-.06,-.034,-.335),(.005,-.046,-.365),(.066,-.042,-.31),(.094,-.028,-.20),(.100,-.016,-.06),(.100,-.012,.045)]
    Pp=catmull(base,60); tb=tube('hose_ht',Pp,rib(430),c,d['chrome'],14,hd,0); tb.modifiers.clear(); tb.modifiers.new('es','EDGE_SPLIT').split_angle=R(40)
    # sway of the loop: shape key along the belly
    sb=tb.shape_key_add(name='Basis'); sk=tb.shape_key_add(name='sway'); 
    for i,vv in enumerate(tb.data.vertices): u=(i//14)/(len(Pp)-1); amp=math.sin(math.pi*u)**1.4; sk.data[i].co=vv.co+Vector((.055*amp,-.03*amp,.018*amp))
    sk.slider_min=-2; sk.slider_max=2; bake_val(tb.data.shape_keys,'key_blocks["sway"].value',lambda t:-1.2*(1-ss((t-t0+.25)/.25))+ring(t,t0,1.0,17,3.2),F(a),F(b),step=.5)
    hh=P.sprayhead(c,d,'spray_h',None,(0,0,0),(0,0,1)); G=T(.100,-.012,.040)@E(0,0,0); baker(hh,lambda t:arrive(t,t0,G,(-.045,-.25,.02),(-48,36,-70),.28),a-.1,b+.1)
    spk('spl',c,d['water'],(.10,-.03,.16),34,t0,1.5,.0021,.6,1.2,9.8,a,b)
    light('k','AREA',c,(-.8,-1.0,.8),26,(1,.92,.82),(.05,0,0),size=.6); light('r','AREA',c,(.7,-.35,.5),10,(.78,.90,1),(.1,0,0),shape='RECTANGLE',size=.12,size_y=.8)
    simplecam(s,'CAM_FIXH',[(a,(-.13,-.60,.14),(.060,0,.075),50,.62),(b,(-.09,-.53,.13),(.066,0,.078),50,.55)],a,b,2.8,[(t0,.006)]); HL.quality(s); return s
def courtyard(c,a,b):
    """what the lit house looks out on: a stone path, two planters, garden lamps"""
    G=-.12; pv=pbr('paving','large_floor_tiles_02',.55,tint='#8E7D68',tintfac=.55,rough=(.35,.75),bump=.25,sat=.4,val=.75); edge=mat('kerb',(.42,.37,.31,1),.8); gravel=mat('gravel',(.10,.085,.065,1),1); t=NT(gravel); n=t.add('ShaderNodeTexNoise',inp={'Scale':38,'Detail':6}); bp=t.add('ShaderNodeBump',inp={'Strength':.9,'Distance':.02,'Height':n.outputs[0]}); t.l.new(bp.outputs[0],t.n['Principled BSDF'].inputs['Normal'])
    box('gravel',(9,9,.02),(0,-5.0,G+.005),c,gravel,0); box('path',(1.9,8.6,.04),(0,-4.85,G+.025),c,pv,.004); box('terrace',(2*2.23+.1,1.1,.06),(0,-1.05,G+.03),c,pv,.006)
    for x in(-1,1): box('kerb',(.07,8.6,.075),(x*.985,-4.85,G+.04),c,edge,.01)
    lm=emis('lampglow',(1,.66,.34,1),9); blk=mat('lampbody',(.03,.03,.035,1),.45)
    for i,y in enumerate((-1.95,-3.45,-4.95)):
        for x in(-1,1):
            lathe(f'boll{i}{x}',[(0,0),(.035,0),(.035,.30),(0,.30)],c,blk,24).location=(x*1.22,y,G); lathe(f'bollg{i}{x}',[(0,.30),(.031,.30),(.031,.345),(0,.345)],c,lm,24).location=(x*1.22,y,G); lathe(f'bollc{i}{x}',[(0,.345),(.045,.345),(.040,.365),(0,.367)],c,blk,24).location=(x*1.22,y,G)
            light(f'bl{i}{x}','POINT',c,(x*1.10,y-.08,G+.33),4.5,(1,.66,.36),shadow_soft_size=.05)
    p,obs=HL.append_model('pachira_aquatica_01',c)
    ks=[o for o in obs if o.name.split('.')[0].endswith('_a')]
    for o in obs:
        if o not in ks: bpy.data.objects.remove(o)
    xs=[(o.matrix_parent_inverse@o.matrix_basis@Vector(q)) for o in ks for q in o.bound_box]; cx=(min(v.x for v in xs)+max(v.x for v in xs))/2; cy=(min(v.y for v in xs)+max(v.y for v in xs))/2; pot=mat('yardpot',(.46,.40,.33,1),.7)
    for sx,yy,sc_ in((-1,-1.75,.92),(1,-1.95,.84)):
        q=p if sx<0 else p.copy()
        if sx>0:
            c.objects.link(q)
            for o in ks: r_=o.copy(); c.objects.link(r_); r_.parent=q; r_.matrix_parent_inverse=o.matrix_parent_inverse.copy()
        q.scale=(sc_,)*3; q.location=(sx*1.78-cx*sc_,yy-cy*sc_,G+.30); box(f'yp{sx}',(.40,.40,.34),(sx*1.78,yy,G+.17),c,pot,.02,4); box(f'ys{sx}',(.35,.35,.02),(sx*1.78,yy,G+.335),c,mat('yardsoil',(.04,.03,.02,1),1),0)
        light(f'up{sx}','SPOT',c,(sx*1.62,yy-.55,G+.05),16,(1,.74,.46),(sx*1.78,yy,G+.95),spot_size=R(70),spot_blend=.8,shadow_soft_size=.05)
    light('spill','AREA',c,(0,-.62,1.5),26,(1,.80,.55),(0,-2.6,G),shape='RECTANGLE',size=3.6,size_y=1.6)
def villa():
    """cutaway villa at dusk: four dark rooms, four units dock on the beat, each room lights up"""
    s,c,d=newscene('VILLA','lythwood_room',.10); a,b=cut('VILLA'); W,Hh,GX,GZ=2.06,1.72,1.10,1.83; ext=pbr('ext','painted_plaster_wall',.5,tint='#D8C8AE',tintfac=.8,rough=(.8,.95),bump=.12,sat=.3,val=1.0); slab=mat('slab',(.62,.57,.50,1),.75); wal=pbr('walnut','european_walnut_veneer_04',.9,rough=(.28,.55),bump=.15,val=.8)
    bou=HL.boucle_mat(); nav=pbr('linen_navy','rough_linen',2.6,tint='#27456B',tintfac=1,rough=(.8,1),bump=.6,sat=.2,val=1.2,sheen=.3); snd=pbr('linen_sand','rough_linen',2.6,tint='#B79E7C',tintfac=.9,rough=(.8,1),bump=.6,sat=.4,sheen=.3); cot=mat('cotton',(.78,.76,.72,1),.9)
    X0=GX+W/2+.10; Z1=GZ+Hh
    # shell: section cut face, roof parapet, plinth
    for z,h in((-.06,.12),(Hh+.055,.11),(Z1+.07,.14)): box('sl',(2*X0+.18,1.54,h),(0,.30,z),c,slab,.006)
    for x in(-X0,0,X0): box('wl',(.14,1.5,Z1),(x,.30,Z1/2),c,slab,.006)
    box('par_b',(2*X0+.16,.12,.42),(0,1.0,Z1+.32),c,ext,.01); 
    for x in(-X0,X0): box('par_s',(.14,1.5,.42),(x,.30,Z1+.32),c,ext,.01)
    box('tank_room',(1.1,.7,.62),(1.45,.55,Z1+.45),c,ext,.015); box('ground',(60,30,.10),(0,-1.2,-.17),c,mat('ground',(.16,.13,.10,1),.95),0); courtyard(c,a,b)
    # dusk sky
    m=bpy.data.materials.new('sky'); m.use_nodes=True; t=NT(m); t.n.clear(); co=t.add('ShaderNodeTexCoord'); sx=t.add('ShaderNodeSeparateXYZ',inp={'Vector':co.outputs['Generated']}); r=t.add('ShaderNodeValToRGB',inp={'Fac':sx.outputs[2]}); e=t.add('ShaderNodeEmission',inp={'Color':r.outputs[0],'Strength':.9}); o_=t.add('ShaderNodeOutputMaterial'); t.l.new(e.outputs[0],o_.inputs[0])
    el=r.color_ramp.elements; el[0].position=.38; el[0].color=hexc('#C98B5A'); el[1].position=.86; el[1].color=hexc('#0B1B33'); q=el.new(.50); q.color=hexc('#8A6A6C'); q=el.new(.64); q.color=hexc('#2C4468'); box('skyp',(40,.1,22),(0,14,2),c,m,0)
    spec=[(GX,GZ,'#D9C6A6'),(-GX,GZ,'#7F98A8'),(GX,0,'#A9B48F'),(-GX,0,'#9C6F5C')]  # right to left, top to bottom: the way the eye reads here
    dm=mat('dustpuff',(.36,.29,.21,1),.95)
    for i,((x,z,cc),t0) in enumerate(zip(spec,H['dock_ac'])):
        box(f'bk{i}',(W+.16,.06,Hh+.08),(x,1.0,z+Hh/2),c,pbr(f'room{i}','painted_plaster_wall',.6,tint=cc,tintfac=1,rough=(.75,.95),bump=.12,sat=.2,val=1.3),0); box(f'fl{i}',(W,1.34,.012),(x,.32,z+.006),c,wal if i in(1,3) else pbr('floor_marble','large_floor_tiles_02',.42,tint='#E8DCC8',tintfac=.5,rough=(.05,.30),bump=.10,sat=.45,val=1.15,coat=.25),0)
        on=lambda t,t0=t0:.05+.95*ss((t-t0)/.10)+.25*ring(t,t0,1,34,12)
        for nm,loc,e_,cl,sz in(('L',(x,.35,z+Hh-.05),34,(1,.80,.56),1.3),('M',(x-.6,-.25,z+.8),7,(1,.88,.72),.5)):
            l=light(f'{nm}{i}','AREA',c,loc,0,cl,(x,.6 if nm=='L' else .9,z+.25),shape='RECTANGLE',size=sz,size_y=.35); bake_val(l.data,'energy',lambda t,e_=e_,on=on:e_*on(t),F(a),F(b))
        if i==0: box('sofa',(1.45,.5,.24),(x,.66,z+.15),c,bou,.07,5); box('sofab',(1.45,.16,.28),(x,.86,z+.38),c,bou,.07,5); HL.cushion('pp',(.28,.11,.26),(x-.45,.64,z+.40),c,nav,.35,(R(-18),0,R(8))); HL.cushion('pp2',(.28,.11,.26),(x+.46,.64,z+.40),c,snd,.35,(R(-18),0,R(-8)))
        if i==1: box('bedh',(1.40,.09,.58),(x,.90,z+.32),c,nav,.03,5); box('bed',(1.30,.72,.20),(x,.52,z+.20),c,bou,.06,5); HL.cushion('pl1',(.44,.16,.24),(x-.31,.74,z+.40),c,cot,.3,(R(-24),0,0)); HL.cushion('pl2',(.44,.16,.24),(x+.31,.74,z+.40),c,cot,.3,(R(-24),0,0))
        if i==2:
            box('shelf',(1.15,.28,.30),(x,.80,z+.16),c,mat('kid',(.78,.75,.68,1),.4),.02,4)
            for j,(q,cl) in enumerate(((-.42,'#C9A227'),(-.25,'#3C7D8C'),(-.10,'#8C4A5A'))): box(f'bo{j}',(.10,.12,.20-.03*j),(x+q,.78,z+.41),c,mat('bk'+str(j),cl,.5),.01,3)
            tc=P.toycar(c,d,'car_v',2.0); tc.location=(x+.30,.74,z+.31); tc.rotation_euler=(0,0,R(-155))
        if i==3: mj=pbr('majlis','quatrefoil_jacquard_fabric',1.8,tint='#7E3B34',tintfac=.8,rough=(.7,1),bump=.4,sat=.5); box('maj',(1.9,.42,.20),(x,.74,z+.12),c,mj,.06,5); box('majb',(1.9,.12,.32),(x,.92,z+.36),c,mj,.05,5); box('armr',(.20,.34,.18),(x,.74,z+.30),c,snd,.05,5); da=P.dallah(c,d,'dallah_v'); da.location=(x+.55,.36,z+.012); da.scale=(1.1,)*3
        sd=1 if x>0 else -1; zz=z+1.18; u=P.ac(c,d,f'acc{i}',.84,1.0); G=T(x,.97-.1025,zz); baker(u,lambda t,t0=t0,G=G,sd=sd:arrive(t,t0,G,(sd*.9,-2.6,.55),(26,sd*30,sd*46),.36),a-.4,b+.1)
        fl=bpy.data.objects[f'acc{i}_flap']; rest=fl['rest']; bake_val(fl,'rotation_euler',lambda t,t0=t0,rest=rest:rest-R(6)-R(38)*ss((t-t0-.05)/.22)+R(ring(t,t0,8,30,8)),F(a),F(b))
        for o in u.children_recursive:
            if o.type=='MESH': bake_val(o,'["dust"]',lambda t,t0=t0:1.05*(1-ss((t-t0-.01)/.20)),F(a),F(b))
        led=bpy.data.objects[f'acc{i}_led']; led.data=led.data.copy(); led.data.materials.clear(); led.data.materials.append(emis('led_on',(.55,.95,1,1),5))
        r=random.Random(i); pts=[((x+r.uniform(-.40,.40),.78+r.uniform(-.02,.02),zz+r.uniform(0,.27)),(r.uniform(-.6,.6),-r.uniform(.4,2.4),r.uniform(-1.4,.4)),t0+r.uniform(0,.06),r.uniform(.0025,.0065),r.uniform(.35,.8)) for _ in range(150)]
        o,mo,ids=specks(f'puff{i}',c,dm,pts); drive(o,mo,ids,4.2,.7,lambda t:t,a,b)
    light('dusk_key','AREA',c,(-7,-6,5),260,(1,.62,.36),(0,0,1.2),size=3.5); light('dusk_fill','AREA',c,(6,-8,7),190,(.45,.62,1),(0,0,1.4),size=5)
    zc=.98; simplecam(s,'CAM_VILLA',[(a,(.40,-14.9,2.45),(0,.2,zc),60,14.5),(b,(-.18,-13.3,2.10),(0,.2,zc),60,13.1)],a,b,11,[(t0,.016) for t0 in H['dock_ac']]); HL.quality(s); return s
def fix_heater():
    s,c,d=newscene('HEATER','brown_photostudio_02',.22); a,b=cut('HEATER'); t0=H['dock_heater']; box('w',(3,.05,3),(0,.30,0),c,tiles('tile_grey','#AEB6B8','square_tiles' if False else 'interior_tiles',1.1),0)
    RR=A.RH; h=P.heater(c,d,'heater_h',.70); zc=.185; G=T(0,0,zc)@E(62,0,0)@T(0,0,-RR); baker(h,lambda t:arrive(t,t0,G,(-.22,-.72,.34),(16,24,-48),.36),a-.35,b+.1)
    for sx in(-1,1): box(f'bk{sx}',(.03,.13,.05),(sx*.22,.235,.24),c,d['steel_dark'],.004)
    # pipes: cold (left) with valve, hot (right)
    for sx,k in((-1,'c'),(1,'h')):
        x=sx*.126; tube(f'pp{k}',[(x,0,zc-RR-.040),(x,0,zc-RR-.075),(x,.008,zc-RR-.115),(x,.07,zc-RR-.165),(x,.165,zc-RR-.195),(x,.215,zc-RR-.235),(x,.215,-.47),(x,.222,-.515),(x,.245,-.545),(x,.30,-.552)],.0095,c,d['brass'],24); lathe(f'fl{k}',[(.0095,0),(.027,0),(.027,.004),(.018,.010),(.0125,.012)],c,d['chrome'],40).matrix_world=T(x,.2745,-.552)@E(90,0,0); lathe(f'nut{k}',[(.013,0),(.0165,.002),(.0165,.018),(.013,.020)],c,d['chrome'],6).location=(x,0,zc-RR-.062)
    vb=empty('valve_h',c,(-.126,.215,-.315)); lathe('vb',[(.012,-.03),(.017,-.026),(.017,.026),(.012,.03)],c,d['chrome'],40,vb); lathe('vs',[(0,0),(.007,0),(.007,.034),(0,.034)],c,d['chrome'],24,vb).rotation_euler=(R(90),0,0); box('vh',(.055,.009,.013),(0,-.036,0),c,d['blue_ring'],.004,3,vb)
    # inspection torch: enters lower right, beam walks along the visible pipework and valve
    tr=P.flashlight(c,d); aimk=[(t0+.12,(.33,.10,.05)),(t0+.42,(.126,.02,-.12)),(t0+.72,(-.05,.20,-.24)),(b-.15,(-.126,.20,-.315)),(b,(-.126,.20,-.315))]
    def tm(t):
        g=A.path(aimk,t); e=Vector((.245,-.62,-.42))+Vector((.12,-.16,-.18))*(1-eout((t-t0-.02)/.34)); q=(g-e).to_track_quat('Z','Y'); return T(*e)@q.to_matrix().to_4x4()
    baker(tr,tm,a,b); sp=light('beam','SPOT',c,(0,0,0),0,(1,.93,.80),None,spot_size=R(26),spot_blend=.35,shadow_soft_size=.012); baker(sp,lambda t:tm(t)@T(0,0,.125)@E(180,0,0),a,b); lightkeys(sp,[(t0+.10,0),(t0+.20,150)],a,b)
    light('k','AREA',c,(-1.2,-1.4,1.3),26,(1,.88,.74),(0,0,0),size=.8); light('r','AREA',c,(1.2,-.1,1.0),15,(.72,.86,1),(0,0,.1),shape='RECTANGLE',size=.2,size_y=1.2)
    simplecam(s,'CAM_HEATER',[(a,(-.18,-2.05,.02),(0,.0,.00),40,None),(t0+.1,(-.12,-1.98,.00),(0,.0,-.02),40,None),(b,(-.03,-1.62,-.06),(-.02,.08,-.115),40,None)],a,b,2.8,[(t0,.016)]); HL.quality(s); return s
FIXES={'FIXF':fix_faucet,'FIXD':fix_door,'FIXH':fix_hose,'VILLA':villa,'HEATER':fix_heater}
