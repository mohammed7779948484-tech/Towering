"""Astra gate 3: sample the real camera and hero positions (no rendering) for astra-animation/scripts/motion_check.py"""
import sys, os, json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, math, anim as A
from mathutils import Vector
N=int(A.TL['cuts'][0]['to']*30); fr=[]
for f in range(N):
    t=f/30; e,g,l,*_,roll=A.hero_cam(t); up=Vector((0,0,1)); car=A.wreck(t,'car',A.car).translation if t>A.H['car']-.6 else A.tower(t)['heater'].translation if t>A.H['heater']-.45 else Vector((0,0,.6))
    fr.append({'f':f,'eye':list(e),'target':list(g),'up':[0,0,1],'fov':math.degrees(2*math.atan(18/l)),'hero':list(car)})
c=lambda *k:[round(A.H[x]*30) for x in k]
json.dump({'fps':30,'size':[1080,1920],'frames':fr,'world':{'sofa':[0,2.5,.5],'lamp':[1.58,1.97,1.1],'plant':[-1.62,2.25,1.2],'table edge':[.44,0,.42]},'cuts':[],'contacts':[round((A.H['heater']-.45)*30),round((A.H['car']-.6)*30)]+c('ac1','ac2','ac3','ac4','heater','car','fall','freeze','thaw'),'spans':{'journey':[c('fall')[0],c('focus')[0]],'result':[c('focus')[0],c('pop')[0]]}},open(sys.argv[1],'w'))
