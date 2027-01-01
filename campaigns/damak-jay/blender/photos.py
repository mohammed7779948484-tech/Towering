"""Square 'phone photos' of the faults and of the finished work, rendered from the film's own sets."""
import bpy, os, sys, math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; import hall as HL
bpy.ops.wm.open_mainfile(filepath=os.path.join(ROOT,'blender','damak_jay.blend')); O=bpy.data.objects
def free(o,M): o.animation_data_clear(); o.rotation_mode='QUATERNION'; o.matrix_world=M
def shot(name,scene,f,cam,mod=None,lens=None):
    s=bpy.data.scenes[scene]; bpy.context.window.scene=s; s.frame_set(f)
    if mod: mod(s)
    c=HL.cam(s,'PH_'+name,cam[0],cam[1],cam[2],5.6); s.camera=c; r=s.render; r.resolution_x=r.resolution_y=512; r.use_motion_blur=False; s.cycles.samples=40; r.image_settings.file_format='JPEG'; r.image_settings.quality=93; r.filepath=os.path.join(A,'photos',name+'.jpg'); bpy.ops.render.render(write_still=True,scene=scene); print('PHOTO',name,flush=True)
def drops(s,pts):
    for i,(p,r) in enumerate(pts): o=lathe(f'phd{i}_{s.name}',[(0,-r),(r*.7,-r*.7),(r,0),(r*.75,r*.8),(r*.3,r*1.7),(0,r*2.2)],s.collection,bpy.data.materials['water'],24); o.location=p; o.modifiers.clear()
W=(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [a for a in sys.argv[1:] if a in 'abcdef']) or ['a','b','c','d','e','f']
if 'a' in W: shot('fix_faucet','FIXF',940,((-.30,-.36,.30),(.0,.09,.075),44))
if 'b' in W: shot('fix_ac','VILLA',1030,((.62,-.62,2.92),(1.10,.93,3.08),34))
if 'c' in W: shot('fix_heater','HEATER',1076,((-.35,-1.5,-.05),(0,.05,.02),40))
if 'd' in W:
    def m(s): drops(s,[((.0,.052,.055),.0045),((-.001,.051,.030),.0036)])
    shot('bad_faucet','FIXF',940,((-.17,-.22,.12),(.012,.10,.085),44),m)
if 'e' in W:
    def m(s):
        h=O['handle_h']; free(h,Matrix.Translation((.172,-.030,-.006))@Matrix.Rotation(R_(13),4,'Y')@Matrix.Rotation(R_(90),4,'X')); l=O['handle_h_lv']; l.animation_data_clear(); l.rotation_euler=(0,0,R_(34))
        for x in O['driver'].children_recursive: x.hide_render=True
    R_=math.radians; shot('bad_handle','FIXD',958,((-.10,-.62,.12),(.12,-.02,.01),50),m)
if 'f' in W:
    def m(s): drops(s,[((.098,-.052,.150),.0042),((.090,-.060,.118),.0034),((.104,-.048,.085),.0050),((.092,-.055,.045),.0032),((.101,-.050,.01),.0042)])
    shot('bad_hose','FIXH',974,((-.10,-.46,.12),(.075,0,.075),50),m)
