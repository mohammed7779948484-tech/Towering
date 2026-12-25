import bpy,sys
p=bpy.context.preferences.addons['cycles'].preferences;ok=False
for k in('OPTIX','CUDA'):
    try: p.compute_device_type=k
    except TypeError: continue
    g=[d.name for d in p.get_devices_for_type(k) if d.type==k]
    if g: print(f'\n  GPU rendering: {k}  {g[0]}\n');ok=True;break
if not ok: print('\n  No NVIDIA GPU was found. Update the driver (OptiX in Blender 5.1 needs 575 or newer). \n');sys.exit(3)
