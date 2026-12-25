"""One wall-mounted split unit and its wash: a real finned coil under a blanket of dust, foam, a fan of water, a drain bag. Origin = centre of the unit on the wall, room side is -y."""
from kit import *
W,H,D=.80,.285,.205
def shared():
    M={};M['wh']=setp(mat('abs'),base=(.80,.80,.785),rough=.22,coat=.3,coat_rough=.10);M['dk']=setp(mat('in'),base=(.05,.052,.055),rough=.5);M['tr']=setp(mat('tr'),base=(.55,.56,.57),metal=1,rough=.3)
    M['steel']=chrome('lsteel',.16,.30,(.62,.63,.65));M['brass']=setp(mat('lbrass'),base=(.80,.55,.24),metal=1,rough=.24);M['or']=setp(mat('lorange'),base=srgb('#DB5224'),rough=.42,coat=.3);M['blk']=setp(mat('lblack'),base=(.018,.018,.02),rough=.55)
    j=mat('jet');nt=j.node_tree;n=nt.nodes;l=nt.links;b=bsdf(j);setp(j,base=(.95,.97,1),rough=.25,trans=.35,ior=1.33);tp=n.new('ShaderNodeBsdfTransparent');mx=n.new('ShaderNodeMixShader');mx.inputs[0].default_value=.62;l.new(tp.outputs[0],mx.inputs[1]);l.new(b.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],n['Material Output'].inputs[0]);M['jet']=j
    M['foam']=setp(mat('foam'),base=(.93,.945,.95),rough=.45,sss=.5,sss_scale=.01);M['clear']=water_mat()
    M['muck']=setp(mat('muck'),base=(.36,.235,.12),rough=.10,trans=.72,ior=1.33,coat=.6,coat_rough=.03)
    g=mat('bag');nt=g.node_tree;n=nt.nodes;l=nt.links;b=bsdf(g);setp(g,base=(.86,.93,1),rough=.16,coat=.6,coat_rough=.05);tp=n.new('ShaderNodeBsdfTransparent');tp.inputs[0].default_value=(.93,.965,1,1);mx=n.new('ShaderNodeMixShader');fr=n.new('ShaderNodeLayerWeight');fr.inputs[0].default_value=.35;mr=n.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.16;mr.inputs['To Max'].default_value=.80;l.new(fr.outputs['Facing'],mr.inputs[0]);l.new(mr.outputs[0],mx.inputs[0]);l.new(tp.outputs[0],mx.inputs[1]);l.new(b.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],n['Material Output'].inputs[0]);M['bag']=g;return M
def capsules(name,p0,p1,r,m,parent):
    """many thin drops drawn out by the open shutter: elongated octahedra from p0 to p1"""
    n=len(p0);d=p1-p0;L=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;d=d/L;a=np.cross(d,np.array([[.3,.2,.93]]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(d,a);mid=(p0*.45+p1*.55);R=np.asarray(r).reshape(-1,1)
    V=np.stack([p0-d*R,mid+a*R,mid+b*R,mid-a*R,mid-b*R,p1+d*R],1).reshape(-1,3);f=np.array([[0,2,1],[0,3,2],[0,4,3],[0,1,4],[5,1,2],[5,2,3],[5,3,4],[5,4,1]]);F=(f[None]+np.arange(n)[:,None,None]*6).reshape(-1,3)
    me=bpy.data.meshes.new(name);me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,3));me.update();me.validate();return obj(name,me,m,parent=parent)
_ico=None
def blobs(name,c,r,m,parent):
    """balls as one mesh"""
    global _ico
    if _ico is None:
        bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1);_ico=(np.array([v.co for v in bm.verts]),np.array([[v.index for v in f.verts] for f in bm.faces]));bm.free()
    v,f=_ico;n=len(c);V=(v[None]*np.asarray(r).reshape(-1,1,1)+c[:,None]).reshape(-1,3);F=(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,3);me=bpy.data.meshes.new(name);me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,3));me.update();return obj(name,me,m,parent=parent)
def coil_mat(i,fins=True):
    """fins: dull and loaded with dust ahead of the FRONT, wet bright metal behind it"""
    fin=mat(f'fin{i}{int(fins)}');nt=fin.node_tree;n=nt.nodes;l=nt.links;b=bsdf(fin);tc=n.new('ShaderNodeTexCoord');co=n.new('ShaderNodeVectorTransform');sx=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Object'],sx.inputs[0])
    fr=n.new('ShaderNodeValue');fr.name='FRONT';fr.outputs[0].default_value=9;wt=n.new('ShaderNodeValue');wt.name='TIME'
    no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=13;no.inputs['Detail'].default_value=8;no.inputs['Roughness'].default_value=.62;l.new(tc.outputs['Object'],no.inputs['Vector'])
    ad=n.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.13;l.new(no.outputs[0],ad.inputs[0]);l.new(sx.outputs[0],ad.inputs[2]);gt=n.new('ShaderNodeMapRange');gt.interpolation_type='SMOOTHSTEP';l.new(ad.outputs[0],gt.inputs[0]);su=n.new('ShaderNodeMath');su.operation='ADD';su.inputs[1].default_value=.045;l.new(fr.outputs[0],su.inputs[0]);l.new(fr.outputs[0],gt.inputs['From Min']);l.new(su.outputs[0],gt.inputs['From Max'])
    du=n.new('ShaderNodeValToRGB');de=du.color_ramp.elements;de[0].position=.30;de[0].color=(.055,.044,.034,1);de[1].position=.78;de[1].color=(.27,.225,.165,1);l.new(no.outputs[0],du.inputs[0]);mx=n.new('ShaderNodeMix');mx.data_type='RGBA';l.new(gt.outputs[0],mx.inputs[0]);mx.inputs[7].default_value=(.90,.93,.95,1);l.new(du.outputs[0],mx.inputs[6]);l.new(mx.outputs[2],b.inputs['Base Color'])
    iv=n.new('ShaderNodeMapRange');iv.inputs['To Max'].default_value=.42;l.new(gt.outputs[0],iv.inputs[0]);l.new(iv.outputs[0],b.inputs['Metallic']);rr=n.new('ShaderNodeMapRange');rr.inputs['To Min'].default_value=.95;rr.inputs['To Max'].default_value=.24;l.new(gt.outputs[0],rr.inputs[0]);l.new(rr.outputs[0],b.inputs['Roughness'])
    # water running down behind the front
    cx=n.new('ShaderNodeCombineXYZ');a1=n.new('ShaderNodeMath');a1.operation='MULTIPLY';a1.inputs[1].default_value=70;l.new(sx.outputs[0],a1.inputs[0]);a2=n.new('ShaderNodeMath');a2.operation='MULTIPLY_ADD';a2.inputs[1].default_value=9;l.new(sx.outputs[2],a2.inputs[0]);l.new(wt.outputs[0],a2.inputs[2]);l.new(a1.outputs[0],cx.inputs[0]);l.new(a2.outputs[0],cx.inputs[2]);n2=n.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1;n2.inputs['Detail'].default_value=3;l.new(cx.outputs[0],n2.inputs['Vector']);bu=n.new('ShaderNodeBump');bu.inputs['Distance'].default_value=.003;l.new(n2.outputs[0],bu.inputs['Height']);wet=n.new('ShaderNodeMath');wet.operation='MULTIPLY';wet.name='WET';wet.inputs[1].default_value=.55;l.new(gt.outputs[0],wet.inputs[0]);l.new(wet.outputs[0],bu.inputs['Strength']);l.new(bu.outputs[0],b.inputs['Normal'])
    return fin,fr,wt,wet
def lint_mat(i):
    """the felt of dust across the fins, gone where the water has been"""
    m=mat(f'lint{i}');nt=m.node_tree;n=nt.nodes;l=nt.links;b=bsdf(m);setp(m,base=(.21,.175,.13),rough=1,sheen=.6);tc=n.new('ShaderNodeTexCoord');sx=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Object'],sx.inputs[0]);fr=n.new('ShaderNodeValue');fr.name='FRONT';fr.outputs[0].default_value=9
    no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=13;no.inputs['Detail'].default_value=8;no.inputs['Roughness'].default_value=.62;l.new(tc.outputs['Object'],no.inputs['Vector']);ad=n.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.13;l.new(no.outputs[0],ad.inputs[0]);l.new(sx.outputs[0],ad.inputs[2]);lt=n.new('ShaderNodeMath');lt.operation='LESS_THAN';l.new(ad.outputs[0],lt.inputs[0]);l.new(fr.outputs[0],lt.inputs[1])
    f=n.new('ShaderNodeTexNoise');f.inputs['Scale'].default_value=60;f.inputs['Detail'].default_value=9;f.inputs['Roughness'].default_value=.75;l.new(tc.outputs['Object'],f.inputs['Vector']);r=n.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.40;r.inputs['From Max'].default_value=.62;l.new(f.outputs[0],r.inputs[0]);c2=n.new('ShaderNodeMapRange');c2.inputs['From Min'].default_value=.36;c2.inputs['From Max'].default_value=.60;l.new(no.outputs[0],c2.inputs[0]);mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';l.new(r.outputs[0],mu.inputs[0]);l.new(c2.outputs[0],mu.inputs[1]);m2=n.new('ShaderNodeMath');m2.operation='MULTIPLY';l.new(mu.outputs[0],m2.inputs[0]);l.new(lt.outputs[0],m2.inputs[1]);l.new(m2.outputs[0],b.inputs['Alpha']);bu=n.new('ShaderNodeBump');bu.inputs['Distance'].default_value=.002;l.new(f.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal']);return m,fr
def foam_mat(i):
    """cleaning foam: a creamy skin that forms just behind the water, slides down, thins into lace and is gone"""
    m=mat(f'foamskin{i}');nt=m.node_tree;n=nt.nodes;l=nt.links;b=bsdf(m);setp(m,base=(.93,.945,.95),rough=.42,sss=.35,sss_scale=.006);tc=n.new('ShaderNodeTexCoord');sx=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Object'],sx.inputs[0]);V=lambda nm,v:(lambda q:(setattr(q,'name',nm),setattr(q.outputs[0],'default_value',v),q)[2])(n.new('ShaderNodeValue'));fr=V('FRONT',9);tm=V('TIME',0);gn=V('GAIN',1)
    def M(op,a,b_=None,c=None):
        q=n.new('ShaderNodeMath');q.operation=op
        for k,v in enumerate((a,b_,c)):
            if v is None: continue
            if hasattr(v,'default_value') or hasattr(v,'links'): l.new(v,q.inputs[k])
            else: q.inputs[k].default_value=v
        return q.outputs[0]
    cx=n.new('ShaderNodeCombineXYZ');l.new(sx.outputs[0],cx.inputs[0]);l.new(M('ADD',sx.outputs[2],tm.outputs[0]),cx.inputs[2])
    a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=24;a.inputs['Detail'].default_value=5;l.new(cx.outputs[0],a.inputs['Vector']);v=n.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=260;l.new(cx.outputs[0],v.inputs['Vector']);v2=n.new('ShaderNodeTexVoronoi');v2.inputs['Scale'].default_value=95;l.new(cx.outputs[0],v2.inputs['Vector'])
    d=M('SUBTRACT',sx.outputs[0],fr.outputs[0]);edge=M('ADD',d,M('MULTIPLY',M('SUBTRACT',a.outputs[0],.5),.10));rise=n.new('ShaderNodeMapRange');rise.interpolation_type='SMOOTHSTEP';rise.inputs['From Min'].default_value=-.012;rise.inputs['From Max'].default_value=.018;l.new(edge,rise.inputs[0]);fall=n.new('ShaderNodeMapRange');fall.inputs['From Min'].default_value=.05;fall.inputs['From Max'].default_value=.30;fall.inputs['To Min'].default_value=1;fall.inputs['To Max'].default_value=0;l.new(edge,fall.inputs[0])
    dens=M('MULTIPLY',M('MULTIPLY',rise.outputs[0],fall.outputs[0]),gn.outputs[0]);k=n.new('ShaderNodeMapRange');k.interpolation_type='SMOOTHSTEP';k.inputs['From Min'].default_value=0;k.inputs['From Max'].default_value=.16;l.new(M('SUBTRACT',dens,M('MULTIPLY',M('ADD',M('MULTIPLY',v2.outputs['Distance'],.9),M('MULTIPLY',a.outputs[0],.75)),.80)),k.inputs[0]);l.new(M('MULTIPLY',k.outputs[0],.96),b.inputs['Alpha'])
    bu=n.new('ShaderNodeBump');bu.inputs['Distance'].default_value=.0022;bu.inputs['Strength'].default_value=.8;l.new(M('ADD',M('MULTIPLY',v.outputs['Distance'],-.6),M('MULTIPLY',v2.outputs['Distance'],-1.)),bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal']);return m,fr,tm,gn
def mist_mat():
    m=bpy.data.materials.get('mistcard')
    if m: return m
    m=mat('mistcard');nt=m.node_tree;n=nt.nodes;l=nt.links;b=bsdf(m);setp(m,base=(.96,.975,1),rough=1);tc=n.new('ShaderNodeTexCoord');g=n.new('ShaderNodeTexGradient');g.gradient_type='SPHERICAL';mp=n.new('ShaderNodeMapping');mp.inputs['Location'].default_value=(-1,-1,0);mp.inputs['Scale'].default_value=(2,2,1);l.new(tc.outputs['UV'],mp.inputs[0]);l.new(mp.outputs[0],g.inputs[0]);no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=30;no.inputs['Detail'].default_value=6;l.new(tc.outputs['Object'],no.inputs['Vector']);r=n.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.30;r.inputs['From Max'].default_value=.72;l.new(no.outputs[0],r.inputs[0]);p=n.new('ShaderNodeMath');p.operation='POWER';p.inputs[1].default_value=1.7;l.new(g.outputs[1],p.inputs[0]);k=n.new('ShaderNodeMath');k.operation='MULTIPLY';l.new(p.outputs[0],k.inputs[0]);l.new(r.outputs[0],k.inputs[1]);k2=n.new('ShaderNodeMath');k2.operation='MULTIPLY';k2.inputs[1].default_value=.62;l.new(k.outputs[0],k2.inputs[0]);l.new(k2.outputs[0],b.inputs['Alpha']);return m
def film_mat(i):
    """the dirty water as a running film on the inside of the bag. u = across (-1..1), v = down"""
    m=mat(f'film{i}');nt=m.node_tree;n=nt.nodes;l=nt.links;b=bsdf(m);uv=n.new('ShaderNodeTexCoord');sx=n.new('ShaderNodeSeparateXYZ');l.new(uv.outputs['UV'],sx.inputs[0])
    def V(nm,v): q=n.new('ShaderNodeValue');q.name=nm;q.outputs[0].default_value=v;return q
    def M(op,a,b_=None,c=None):
        q=n.new('ShaderNodeMath');q.operation=op
        for k,v in enumerate((a,b_,c)):
            if v is None: continue
            if isinstance(v,(int,float)): q.inputs[k].default_value=v
            else: l.new(v,q.inputs[k])
        return q.outputs[0]
    uf,tm,gn,cl=V('UF',0),V('TIME',0),V('GAIN',1),V('CLEAR',0);u,v=sx.outputs[0],sx.outputs[1]
    cx=n.new('ShaderNodeCombineXYZ');l.new(M('MULTIPLY',u,13.),cx.inputs[0]);l.new(M('SUBTRACT',M('MULTIPLY',v,3.4),tm.outputs[0]),cx.inputs[1]);a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=1;a.inputs['Detail'].default_value=6;a.inputs['Roughness'].default_value=.6;l.new(cx.outputs[0],a.inputs['Vector'])
    w=M('ADD',.10,M('MULTIPLY',v,1.05));d=M('DIVIDE',M('SUBTRACT',u,uf.outputs[0]),w);g=M('POWER',2.718,M('MULTIPLY',M('MULTIPLY',d,d),-1.));k=M('MULTIPLY',M('SUBTRACT',M('MULTIPLY',g,M('ADD',.30,M('MULTIPLY',a.outputs[0],1.25))),.46),2.6);k=M('MINIMUM',M('MAXIMUM',k,0.),.74);l.new(M('MULTIPLY',k,gn.outputs[0]),b.inputs['Alpha'])
    mx=n.new('ShaderNodeMix');mx.data_type='RGBA';l.new(cl.outputs[0],mx.inputs[0]);mx.inputs[6].default_value=(.080,.055,.032,1);mx.inputs[7].default_value=(.72,.76,.78,1);l.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.09;b.inputs['Coat Weight'].default_value=.7;bu=n.new('ShaderNodeBump');bu.inputs['Distance'].default_value=.004;l.new(a.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal']);return m,uf,tm,gn,cl
class Split:
    """phases in frames from the unit's own zero: panel opens OP..+7, water runs W0..W1, panel closes CL..+8, louvre and air after"""
    def __init__(s,M,i,loc,OP,W0,W1,CL,hero=False,side=1,drain=1.9):
        s.M,s.i,s.hero,s.side=M,i,hero,side;s.OP,s.W0,s.W1,s.CL=OP,W0,W1,CL;s.tmp=[];wh=M['wh']
        with group(f'split{i}',loc) as s.root:
            prism('shell',[(0,-.1425),(.075,-.1425),(.150,-.128),(.176,-.108),(.178,-.100),(.055,-.095),(.055,.118),(.178,.122),(.176,.130),(.165,.1425),(0,.1425)],W-.03,wh)
            for x in(-W/2+.0085,W/2-.0085): prism('side',[(0,-.1425),(.075,-.1425),(.150,-.128),(.184,-.104),(.192,-.070),(.192,.092),(.184,.126),(.165,.1425),(0,.1425)],.017,wh,x,.005)
            fin,fr,s.wt,s.wet=coil_mat(i);s.fr=[fr];pitch=.0042 if hero else .0068;cnt=int((W-.052)/pitch)
            me=bpy.data.meshes.new('fins');V=[];F=[]
            for k in range(cnt):
                x=-W/2+.028+k*pitch;t=.0007 if hero else .0012;q=len(V);V+=[(x+a*t,-.058-b*.022,-.090+c*.200) for a in(-1,1) for b in(0,1) for c in(0,1)];F+=[tuple(q+w for w in f) for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
            me.from_pydata(V,[],F);obj('fins',me,fin,smooth=False);bk,f2,s.wt2,_=coil_mat(i+10);s.fr.append(f2);box('coilback',(W-.05,.004,.20),(0,-.057,.010),bk,bevel=0)
            lm,f3=lint_mat(i);s.fr.append(f3);lp=bpy.data.meshes.new('lint');n_=60;lp.from_pydata([(-W/2+.027+(W-.054)*a/n_,-.0815-.0014*math.sin(a*2.1+b*1.7),-.089+.198*b/16) for b in range(17) for a in range(n_+1)],[],[(b*(n_+1)+a,b*(n_+1)+a+1,(b+1)*(n_+1)+a+1,(b+1)*(n_+1)+a) for b in range(16) for a in range(n_)]);obj('lint',lp,lm)
            for z in(-.096,.112): box('rail',(W-.04,.034,.012),(0,-.082,z),wh,bevel=.002)
            for k in range(1,4): box('rib',(.006,.012,.200),(-W/2+.025+k*(W-.05)/4,-.088,.008),wh,bevel=.002)
            s.piv=empty('piv',(0,-.176,.128));box('panel',(W-.036,.012,.212),(0,-.012,-.108),wh,bevel=.0055,seg=5,parent=s.piv);box('trim',(W-.12,.0015,.0022),(0,-.0185,-.196),M['tr'],bevel=.0004,parent=s.piv);s.led=setp(mat(f'led{i}'),base=(.02,.02,.02),emit=(.70,.95,1),emit_s=0);box('ledb',(.020,.001,.0045),(W/2-.085,-.0186,-.175),s.led,bevel=.0004,parent=s.piv)
            s.lp=empty('lp',(0,-.150,-.120));box('louver',(W-.05,.006,.066),(0,-.004,.0),wh,bevel=.0028,parent=s.lp);box('duct',(W-.06,.09,.05),(0,-.085,-.112),M['dk'],bevel=0)
            # lance: somebody just out of frame holds it
            s.lan=empty('lance');ax=s.AX=Vector((.50*side,-.56,-.60)).normalized();rq=ax.to_track_quat('Z','Y').to_euler();s.lan.scale=(1.5,)*3
            for nm,pr,m in(('ltip',[(0,-.004),(.0052,-.004),(.0060,.000),(.0092,.006),(.0092,.026),(0,.026)],M['brass']),('lnut',[(0,.026),(.0125,.026),(.0125,.046),(0,.046)],M['or']),('ltube',[(0,.046),(.0078,.046),(.0078,.60),(0,.60)],M['steel']),('lgrip',[(0,.60),(.015,.60),(.018,.615),(.018,.80),(.014,.82),(0,.82)],M['blk'])): revolve(nm,pr,m,32,rot=rq,parent=s.lan,bevel=.0007)
            # drain bag: clear film hung under the unit, everything dirty goes into it
            s.bag=empty('bagE');me=bpy.data.meshes.new('bag');nu,nv=96,40;V=[];rnd=np.random.default_rng(7+i)
            ph=rnd.uniform(0,6.28,6)
            for v in range(nv):
                t=v/(nv-1);hw=lerp(.455,.030,ss5(min(1,t*1.08))**.8);hd=lerp(.150,.028,ss5(min(1,t*1.1))**.8);z=lerp(-.060,-.70,t**.92)
                for u in range(nu):
                    a=2*math.pi*u/nu;e=lerp(.28,1.0,min(1,t*1.6));cx=abs(math.cos(a))**e*(1 if math.cos(a)>0 else -1);cy=abs(math.sin(a))**e*(1 if math.sin(a)>0 else -1);w=1+.05*math.sin(t*9)*(math.sin(a*7+ph[0])+.6*math.sin(a*11+ph[1]+t*5))+.02*math.sin(a*23+ph[2]);zz=z+(.030*math.sin(a*3+ph[3])*(1-t) if v==0 else 0)
                    V.append((cx*hw*w,-.125+cy*hd*w,zz))
            me.from_pydata(V,[],[(v*nu+u,v*nu+(u+1)%nu,(v+1)*nu+(u+1)%nu,(v+1)*nu+u) for v in range(nv-1) for u in range(nu)]);obj('bagm',me,M['bag'],parent=s.bag);fm,s.fu,s.ftm,s.fgn,s.fcl=film_mat(i);nu2,nv2=60,40;V=[];UV=[]
            for v in range(nv2):
                t=v/(nv2-1);hw=lerp(.455,.030,ss5(min(1,t*1.08))**.8)*.975;hd=lerp(.150,.028,ss5(min(1,t*1.1))**.8)*.975;z=lerp(-.085,-.70,t**.92)
                for u in range(nu2):
                    a_=math.pi+math.pi*u/(nu2-1);e=lerp(.28,1.,min(1,t*1.6));cx=abs(math.cos(a_))**e*(1 if math.cos(a_)>0 else -1);cy=-abs(math.sin(a_))**e;V.append((cx*hw,-.125+cy*hd,z));UV.append((cx,t))
            me=bpy.data.meshes.new('film');me.from_pydata(V,[],[(v*nu2+u,v*nu2+u+1,(v+1)*nu2+u+1,(v+1)*nu2+u) for v in range(nv2-1) for u in range(nu2-1)]);uvl=me.uv_layers.new(name='UVMap')
            for lp_ in me.loops: uvl.data[lp_.index].uv=UV[lp_.vertex_index]
            s.filmo=obj('film',me,fm,parent=s.bag)
            tube('drain',[(0,-.125,-.69),(0,-.125,-.80),(.02,-.13,-.95),(.08,-.12,-1.2),(.12,-.10,-1.5 if drain>1.6 else -drain+.02),(.14 if drain>1.6 else .30,-.10 if drain>1.6 else -.16,-drain)],.021,M['bag'],seg=16,parent=s.bag)
            fm,s.ff,s.ft,s.fg=foam_mat(i);me=bpy.data.meshes.new('foamS');n_=150;m_=40;V=[]
            from mathutils import noise as mn
            for b in range(m_+1):
                for a in range(n_+1): x=-W/2+.028+(W-.056)*a/n_;z=-.090+.200*b/m_;k=mn.noise(Vector((x*38,i*7.,z*38)))*.55+mn.noise(Vector((x*90,i*3.,z*90)))*.30;V.append((x,-.0850-.0065*max(0,k+.35),z))
            me.from_pydata(V,[],[(b*(n_+1)+a,b*(n_+1)+a+1,(b+1)*(n_+1)+a+1,(b+1)*(n_+1)+a) for b in range(m_) for a in range(n_)]);s.foamo=obj('foamS',me,fm)
    def x_front(s,f): return lerp(.44,-.46,(f-s.W0)/(s.W1-s.W0))*s.side if f>=s.W0 else .6*s.side
    def tip(s,f):
        q=min(max(f,s.W0-1),s.W1+1);x=lerp(.44,-.46,(q-s.W0)/(s.W1-s.W0))*s.side;inn=1-ease((f-s.W0+6)/6);out=ease((f-s.W1)/(9 if s.hero else 6));st=1-max(inn,out);v=.050*math.sin(.62*f+s.i*1.3)*st
        return Vector((x+.10*s.side,-.31,-.055+v))+s.AX*(.75*inn+(2.6 if s.hero else .85)*out),v
    def update(s,f,rate=1.):
        M=s.M
        for o in s.tmp:
            me=o.data;bpy.data.objects.remove(o);(bpy.data.curves if isinstance(me,bpy.types.Curve) else bpy.data.meshes).remove(me)
        s.tmp=[];op=ease((f-s.OP)/7)*(1-ease((f-s.CL)/8));s.piv.rotation_euler=(math.radians(-106)*op,0,0)
        xf=s.x_front(f);
        for n in s.fr: n.outputs[0].default_value=(xf-.075) if s.side>0 else -9
        s.wt.outputs[0].default_value=f*1.7;s.wt2.outputs[0].default_value=f*1.7;dry=1-ease((f-s.W1-2)/10);s.wet.inputs[1].default_value=.55*dry
        l2=ease((f-s.CL-7)/6);s.lp.rotation_euler=(math.radians(34)*(1-l2)-math.radians(38)*l2,0,0);bsdf(s.led).inputs['Emission Strength'].default_value=9 if f>=s.CL+6 else 0
        tp,v=s.tip(f)
        for d in(-1,0,1): s.lan.location=s.tip(f+d)[0];s.lan.keyframe_insert('location',frame=s.kf+d)
        linear(s.lan);s.lan.hide_render=False;vis=s.W0-7<f<s.W1+(9 if s.hero else 7)
        for o in s.lan.children: o.hide_render=not vis
        bz=ease((f-s.OP-1)/6);bo=ease((f-s.W1-1)/7);iz=0 if s.hero else 1-bz;s.bag.location=(0,-.10*bo,-.9*(1-bz)*(1 if s.hero else .4)-.42*bo);s.bag.scale=(1-.90*max(bo,iz),1-.90*max(bo,iz),1-max(.55*bo,.80*iz));[setattr(o,'hide_render',bz<.02 or bo>.98) for o in s.bag.children]
        if s.hero:      # the big one hangs there before we arrive, and is let go behind the seats when the water is clear
            t=max(0,f-s.W1-1)/30;d=.5*22*t*t;s.bag.location=(0,.02*min(1,t*4),-d);w_=1-.42*ease(t/.30);s.bag.scale=(w_,1-.55*ease(t/.25),1)
            for o in s.bag.children:
                o.hide_render=d>1.45
                if o.name.startswith('drain'): k=max(.02,(1.21-d)/1.21);o.scale=(1,1,k);o.location=(0,0,-.69*(1-k));o.hide_render=d>1.0
        on=s.W0<=f<=s.W1
        s.ff.outputs[0].default_value=(xf-.02) if f>=s.W0 else 9;s.ft.outputs[0].default_value=.0052*f+.0001*max(0,f-s.W0)**1.6;s.fg.outputs[0].default_value=1.25*(1-ease((f-s.W1)/11));s.foamo.hide_render=not(s.W0<=f<=s.W1+11)
        s.fu.outputs[0].default_value=min(max(xf/.445,-.96),.96) if f>=s.W0 else .96*s.side;s.ftm.outputs[0].default_value=.23*f;s.fgn.outputs[0].default_value=ease((f-s.W0)/4)*(1-ease((f-s.W1)/9));s.fcl.outputs[0].default_value=ease((f-lerp(s.W0,s.W1,.62))/(.3*(s.W1-s.W0)))
        if s.W0<=f<=s.W1+12:
            r=np.random.default_rng(1000*s.i+f);K=1. if s.hero else .30;hit=np.array([xf-.012*s.side,-.088,.010+v*.9-.02])
            if on:
                t0=np.array(tp);dv=hit-t0;L=np.linalg.norm(dv);e=dv/L;side_=np.array([1,0,0.]);up=np.cross(side_,e);n=int(1500*K);a=r.normal(0,.120,n);b=r.normal(0,.022,n);q=r.uniform(0,.95,n);ln=r.uniform(.08,.36,n);dirs=e+up*a[:,None]+side_*b[:,None];p0=t0+dirs*(q*L)[:,None];p1=t0+dirs*(np.minimum(q+ln,1.)*L)[:,None];s.tmp.append(capsules('jet',p0,p1,r.uniform(.00025,.0007,n)*(1 if s.hero else 2.2),M['jet'],s.root))
                # it breaks on the fins: back-spray, fine and fast, and a soft cloud
                n=int(2600*K);th=r.uniform(0,2*np.pi,n);el=r.beta(1.3,2.6,n)*1.45;c=hit+np.stack([r.normal(0,.014,n),0*th,r.normal(0,.060,n)],1);dd=np.stack([np.cos(th)*np.cos(el),-np.sin(el)-.05,np.sin(th)*np.cos(el)],1);u=r.uniform(0,1,n)**1.4;R_=u*r.uniform(.04,.24,n);p0=c+dd*R_[:,None];p0[:,2]-=1.6*R_**2;ln=r.uniform(.002,.016,n)*(1.1-u*.6);s.tmp.append(capsules('spl',p0,p0+dd*ln[:,None],r.uniform(.00022,.0007,n)*(1.5-u)*(1 if s.hero else 2.),M['jet'],s.root))
                for q_,(sz,dy) in enumerate(((.30,-.10),(.21,-.135),(.42,-.17))):
                    me=bpy.data.meshes.new('mc');h=sz/2;ca,sa=math.cos(f*1.3+q_),math.sin(f*1.3+q_);cx_=[(-h,-h),(h,-h),(h,h),(-h,h)];me.from_pydata([(hit[0]+x*ca-z*sa,dy,hit[2]+x*sa+z*ca) for x,z in cx_],[],[(0,1,2,3)]);uv=me.uv_layers.new(name='UVMap')
                    for li,w_ in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[li].uv=w_
                    o=obj('mistc',me,mist_mat(),parent=s.root,smooth=False);o.visible_shadow=False;s.tmp.append(o)
            # loose suds gather on the lower rail behind the water
            N=int(1500*K);rf=np.random.default_rng(50+s.i);u0=rf.uniform(0,1,N);born=s.W0+u0*(s.W1-s.W0);g=f-born;xs=lerp(.44,-.46,u0)*s.side+rf.normal(0,.02,N);pile=rf.uniform(0,1,N)**2.2;zs=-.090+pile*.030-.0004*np.maximum(g-6,0)**1.6;rr=rf.gamma(2.6,.0011,N)*np.clip((g+1)/3,0,1)*(1-np.clip(g/17,0,1)**3);ok=(g>=0)&(rr>.0005)&(np.abs(xs)<W/2-.03)
            if ok.any(): s.tmp.append(blobs('foam',np.stack([xs,-.088-rf.uniform(0,.012,N)-rr*.3,zs],1)[ok],rr[ok]*(1 if s.hero else 1.4),M['foam'],s.root))
            # brown water leaves over the lower rail, runs down the film to the spout
            wm=M['muck'] if f<lerp(s.W0,s.W1,.80) else M['clear'];g_=1-ease((f-s.W1-3)/9)
            if f>s.W1+1: return      # the last of it has gone into the bag
            n=int(130*K);bx=r.uniform(0,1,n)*.22;x=np.clip(xf+bx*s.side,-W/2+.03,W/2-.03);z=-.100-r.uniform(0,1,n)**1.3*.26;y=-.20-r.uniform(0,.05,n);p0=np.stack([x*(1+.6*(z+.1)),y,z],1);s.tmp.append(capsules('muckd',p0,p0-np.stack([0*x,0*x,.012+.07*np.abs(z+.1)],1),r.uniform(.0006,.0017,n),wm,s.root))
