"""project the ding phone to screen space for the type layer"""
import bpy, json, os, sys
from bpy_extras.object_utils import world_to_camera_view as W
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); bpy.ops.wm.open_mainfile(filepath=os.path.join(R,'blender','damak_jay.blend')); T=json.load(open(os.path.join(R,'timeline.json'),encoding='utf8')); s=bpy.data.scenes['HALL']; bpy.context.window.scene=s; s.render.resolution_x,s.render.resolution_y=1080,1920
s.frame_set(round((T['hit']['freeze']+.12)*30)); p=bpy.data.objects['phonemsg'].matrix_world.translation; v=W(s,bpy.data.objects['CAM_HALL'],p); json.dump({'ding':{'x':round(v.x*1080),'y':round((1-v.y)*1920)}},open(os.path.join(R,'overlay','anchors.json'),'w')); print('ding',round(v.x*1080),round((1-v.y)*1920))
