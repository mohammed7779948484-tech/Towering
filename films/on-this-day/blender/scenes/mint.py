from hero_scene import *
def leafmesh(L,W,curl,fold,seed):
    rnd=random.Random(seed);nu,nv=22,11;vs=[];fs=[]
    for i in range(nu+1):
        u=i/nu;w=W*(math.sin(math.pi*u**.78)**.85)*(1-.25*u);w*=1+.06*(1 if i%2 else -1)*(u>.08)
        for j in range(nv):
            v=(j/(nv-1))*2-1;q=.0011*math.sin(u*34+abs(v)*5)*(1-abs(v))*(.3+abs(v)*1.6)
            x=v*w;y=u*L;z=-curl*L*u*u+fold*abs(v)*w+q+rnd.uniform(-1,1)*.0001;vs.append((x,y,z))
    for i in range(nu):
        for j in range(nv-1): a=i*nv+j;fs.append((a,a+1,a+nv+1,a+nv))
    me=bpy.data.meshes.new('mint');me.from_pydata(vs,[],fs);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return me
def mint():
    set_surface(None,.70);random.seed(11)
    m=mat('mintleaf');nt=m.node_tree;n=nt.nodes;l=nt.links;b=bsdf(m);tc=n.new('ShaderNodeTexCoord');no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=120;l.new(tc.outputs['Object'],no.inputs['Vector']);cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(*srgb('#3F7A2C'),1);cr.color_ramp.elements[1].color=(*srgb('#7DB648'),1);l.new(no.outputs[0],cr.inputs[0]);l.new(cr.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42
    tr=n.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(*srgb('#A9D94F'),1);ms=n.new('ShaderNodeMixShader');ms.inputs[0].default_value=.34;l.new(b.outputs[0],ms.inputs[1]);l.new(tr.outputs[0],ms.inputs[2]);l.new(ms.outputs[0],n['Material Output'].inputs[0]);bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.5;bu.inputs['Distance'].default_value=.0006;l.new(no.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal'])
    st=setp(mat('stem'),base=srgb('#6C8A3C'),rough=.5)
    stems=[((.004,.003),(.030,-.010),.124),((-.006,-.002),(-.026,.004),.112),((.001,-.006),(.004,-.026),.134),((-.002,.006),(-.004,.022),.106)]
    for si,((x0,y0),(x1,y1),H) in enumerate(stems):
        z0=BASIN_FLOOR+.012;P=[(x0,y0,z0),(x0+.1*x1,y0+.1*y1,z0+H*.35),(x0+.45*x1,y0+.45*y1,z0+H*.7),(x0+x1,y0+y1,z0+H)];tube('stem',P,.0013,st,seg=12)
        B=lambda t:Vector([(1-t)**3*P[0][k]+3*(1-t)**2*t*P[1][k]+3*(1-t)*t*t*P[2][k]+t**3*P[3][k] for k in range(3)])
        lv=[.58,.70,.81,.90,.97]
        for i,t in enumerate(lv):
            p=B(t);d=(B(min(1,t+.01))-B(t-.01)).normalized();base=i*math.pi/2+si*.7;L=(.034,.032,.027,.020,.012)[i]*random.uniform(.9,1.12)
            for k in range(2 if i<4 else 4):
                az=base+k*(math.pi if i<4 else math.pi/2)+random.uniform(-.2,.2);el=math.radians((18,24,34,48,64)[i])+random.uniform(-.12,.12)
                out=Vector((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)));out=(out+d*.25).normalized();side=out.cross(Vector((0,0,1))).normalized();up=side.cross(out).normalized();M=Matrix((side,out,up)).transposed().to_4x4();M.translation=p
                o=obj('ml',leafmesh(L,L*.30,random.uniform(.18,.45),random.uniform(.15,.4),si*50+i*5+k),m);o.matrix_world=M
