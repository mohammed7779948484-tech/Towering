"""What the full glass looks through at. Only rays that pass through glass or water see these cards (still-life lighting):
a lit piece of the same tile wall behind the glass, so its joints bend in the water, inside a dark surround that draws the edges."""
from hero_scene import *
def only_transmission(o):
    o.visible_camera=False;o.visible_diffuse=False;o.visible_glossy=False;o.visible_shadow=False;o.visible_volume_scatter=False;o.visible_transmission=True
def emit(name,c,e):
    m=mat(name);nt=m.node_tree;n=nt.nodes;n.clear();q=n.new('ShaderNodeEmission');q.inputs[0].default_value=(*c,1);q.inputs[1].default_value=e;u=n.new('ShaderNodeOutputMaterial');nt.links.new(q.outputs[0],u.inputs[0]);return m,q
def rig(P={}):
    y=P.get('y',.085);w=P.get('w',.13);z0,z1=P.get('z',(-.01,.13));p=P.get('pitch',.040);g=P.get('g',.0016);e=P.get('e',1.);xo=P.get('xo',.012);zo=P.get('zo',.010);d=P.get('dark',.035)
    dk,_=emit('surround',(.55,.50,.46),d);o=box('surround',(P.get('sw',.9),.001,.6),(0,y+.004,.10),dk,bevel=0);only_transmission(o)
    for sx in(-1,1): o=box('side',(.001,.30,.6),(sx*P.get('sx',.16),y-.13,.10),dk,bevel=0);only_transmission(o)
    if P.get('floor'): fl,_=emit('floorcard',P.get('fc',(.92,.83,.70)),P['floor']);o=box('floorcard',(.5,y+.10,.001),(0,(y-.10)/2,P.get('fz',.003)),fl,bevel=0);only_transmission(o)
    gr,_=emit('joint',(.30,.24,.18),e*P.get('ge',.55));o=box('joints',(w,.001,z1-z0),(0,y+.001,(z0+z1)/2),gr,bevel=0);only_transmission(o)
    random.seed(P.get('seed',5));nx=int(w/p)+2;nz=int((z1-z0)/p)+2
    for i in range(-nx,nx+1):
        for j in range(-nz,nz+1):
            x0,x1=max(-w/2,xo+i*p+g/2),min(w/2,xo+(i+1)*p-g/2);a,b=max(z0,zo+j*p+g/2),min(z1,zo+(j+1)*p-g/2)
            if x1-x0<.002 or b-a<.002: continue
            v=random.uniform(.90,1.06)*(1+P.get('grad',.25)*((a+b)/2-(z0+z1)/2)/(z1-z0)*2);m,_=emit('t%d_%d'%(i,j),tuple(v*q for q in P.get('tc',(.95,.85,.71))),e);o=box('t',(x1-x0,.0008,b-a),((x0+x1)/2,y,(a+b)/2),m,bevel=0);only_transmission(o)
LOOK=dict(y=.075,w=.092,pitch=.034,e=1.1,dark=.02,z=(0.,.21),g=.0030,ge=.26,xo=.011,floor=.36,tc=(.95,.78,.57),fc=(.92,.76,.55))      # the lit wall behind is as warm as the real one: clear water, not milk
def clear_view():
    """the basin would fill the water with plain white: rays in the glass look past it at the cards"""
    for q in('basin','drain','bottle','liquid','cap','noz','lab'):
        if q in bpy.data.objects: bpy.data.objects[q].visible_transmission=False
