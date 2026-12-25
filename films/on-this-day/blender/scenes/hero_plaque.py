from common import *
def rounded(w,h,r,n=16):
    P=[]
    for cx,cy,a in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1): t=math.radians(a+90*i/n);P.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return P
def plate(name,w,h,r,tex,nv,dome,parent):
    """pressed-steel enamel plate: domed grid face with a rolled edge, artwork fired in as a second enamel coat"""
    m=nv.copy();m.name='en_'+name;nt=m.node_tree;n=nt.nodes;l=nt.links;b=bsdf(m);t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{AS}/tex/{tex}.png');t.image.colorspace_settings.name='Non-Color';t.extension='CLIP';uv=n.new('ShaderNodeTexCoord');l.new(uv.outputs['UV'],t.inputs[0])
    mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=b.inputs['Base Color'].default_value;mx.inputs[7].default_value=(.86,.85,.80,1);l.new(t.outputs[0],mx.inputs[0]);l.new(mx.outputs[2],b.inputs['Base Color'])
    old=b.inputs['Normal'].links[0].from_node;bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.6;bu.inputs['Distance'].default_value=.0009;l.new(t.outputs[0],bu.inputs['Height']);l.new(old.outputs[0],bu.inputs['Normal']);l.new(bu.outputs[0],b.inputs['Normal'])
    N,M=96,72;pts=[];
    import mathutils
    ring=rounded(w,h,r);vs=[];uvs=[];fs=[];K=[1,.992,.978,.955,.92,.85,.72,.55,.35,.15];Z=[0,.0036,.0058,.0070,.0074,.0074,.0074,.0074,.0074,.0074]
    for k,z in zip(K,Z):
        for x,y in ring:
            # keep the edge offset constant instead of scaling, so the rim is even
            sx=(abs(x)-(1-k)*min(w,h)/2)/abs(x) if abs(x)>1e-6 else 1;sy=(abs(y)-(1-k)*min(w,h)/2)/abs(y) if abs(y)>1e-6 else 1
            X,Y=(x*max(sx,.0),y*max(sy,.0));vs.append((X,Y,z+dome*(1-(X/(w/2))**2)*(1-(Y/(h/2))**2)));uvs.append((X/w+.5,Y/h+.5))
    n_=len(ring)
    for k in range(len(K)-1):
        for i in range(n_): j=(i+1)%n_;fs.append((k*n_+i,k*n_+j,(k+1)*n_+j,(k+1)*n_+i))
    fs.append(tuple((len(K)-1)*n_+i for i in range(n_)));me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);ul=me.uv_layers.new(name='UVMap')
    for lp in me.loops: ul.data[lp.index].uv=uvs[lp.vertex_index]
    o=obj(name,me,m,parent=parent);return o
def plaque(nv,wt,br,F):
    E=bpy.data.objects.new('P',None);bpy.context.scene.collection.objects.link(E);E.location=(0,-.004,.055);E.rotation_euler=(math.radians(90),0,0)
    W,H=.375,.27;plate('main',W,H,.020,'plaque_p',nv,.0045,E)
    for sx in(-1,1):
        for sy in(-1,1):
            revolve('sc',[(0,.004),(.0052,.004),(.0056,.0048),(.0050,.0072),(.0030,.0082),(0,.0085)],br,40,loc=(sx*(W/2-.0135),sy*(H/2-.0135),0),parent=E);box('sl',(.0085,.0009,.0006),(sx*(W/2-.0135),sy*(H/2-.0135),.0084),setp(mat('slot'),base=(.03,.02,.01),rough=.8),bevel=0,rot=(0,0,.5*sx+sy),parent=E)
    # the second plate hangs from two brass hooks and swings into place
    Q=bpy.data.objects.new('Q',None);bpy.context.scene.collection.objects.link(Q);Q.parent=E;Q.location=(0,-H/2-.004,.004);w2,h2=.27,.065;q=plate('small',w2,h2,.0075,'plaque_q',nv,.0015,Q);q.location=(0,-.022-h2/2,0)
    for sx in(-1,1):
        X=sx*(w2/2-.030);tube('hook',[(X,.006,-.002),(X,.004,.004),(X,-.004,.0055),(X,-.013,.004),(X,-.020,.0028),(X,-.0265,.0030),(X,-.0285,.0075)],.0015,br,seg=16,parent=Q)
    def pose(ang): Q.rotation_euler=(ang,0,0)
    return Q
