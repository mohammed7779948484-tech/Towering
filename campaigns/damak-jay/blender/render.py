"""Resumable frame renderer.  python|blender -b -P render.py -- --blend damak_jay.blend --out ../frames/preview --preset preview [--from 0 --to 1523] [--step 1] [--only HALL]"""
import bpy, sys, os, json, time, argparse
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRE={'blocking':(270,480,4,.3),'preview':(540,960,8,.10),'still':(1080,1920,160,.012),'final':(1080,1920,192,.012),'uhd':(2160,3840,160,.012)}
ap=argparse.ArgumentParser(); ap.add_argument('--blend',default=os.path.join(ROOT,'blender','damak_jay.blend')); ap.add_argument('--out',required=True); ap.add_argument('--preset',default='preview'); ap.add_argument('--from',dest='a',type=int,default=0); ap.add_argument('--to',type=int,default=None); ap.add_argument('--step',type=int,default=1); ap.add_argument('--frames',default=''); ap.add_argument('--spp',type=int,default=0); ap.add_argument('--gpu',action='store_true'); ap.add_argument('--slot',default='0/1',help='i/n: render every n-th missing frame starting at i')
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]; o=ap.parse_args(argv)
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(o.blend)); TL=json.load(open(os.path.join(ROOT,'timeline.json'),encoding='utf8')); fps=TL['fps']; N=round(TL['duration']*fps)
w,h,spp,thr=PRE[o.preset]; spp=o.spp or spp; os.makedirs(o.out,exist_ok=True); o.out=os.path.abspath(o.out)
dev='CPU'
if o.gpu:
    pr=bpy.context.preferences.addons['cycles'].preferences
    for ty in('OPTIX','CUDA','HIP','ONEAPI'):
        try: pr.compute_device_type=ty; pr.get_devices()
        except Exception: continue
        g=[d for d in pr.devices if d.type==ty]
        if g:
            for d in pr.devices: d.use=d.type==ty
            dev='GPU'; print('GPU',ty,[d.name for d in g],flush=True); break
if o.gpu and dev=='CPU': print('[!] No usable GPU was found. Update the NVIDIA driver and try again. (To render on the processor anyway, run without --gpu.)',flush=True); sys.exit(3)
def cutat(f): return next((c for c in TL['cuts'] if round(c['from']*fps)<=f<round(c['to']*fps)),TL['cuts'][-1])
fr=[int(x) for x in o.frames.split(',')] if o.frames else list(range(o.a,(o.to if o.to is not None else N-1)+1,o.step))
P=lambda f:os.path.join(o.out,f'f{f:05d}.png'); ok=lambda f:os.path.exists(P(f)) and os.path.getsize(P(f))>2000
i,n=map(int,o.slot.split('/')); todo=[f for f in fr if not ok(f)][i::n]; print('frames to render',len(todo),'device',dev,flush=True); t0=time.time(); cur=None; fresh=True
for k,f in enumerate(todo):
    if ok(f): continue
    c=cutat(f); s=bpy.data.scenes[c['scene']]
    if cur!=c['id']:
        bpy.context.window.scene=s; s.camera=bpy.data.objects['CAM_'+c['id']]; r=s.render; r.resolution_x,r.resolution_y,r.resolution_percentage=w,h,100; cy=s.cycles; cy.samples=spp; cy.adaptive_threshold=thr; cy.adaptive_min_samples=0 if o.preset in('still','final','uhd') else min(8,spp); cy.device=dev; cy.seed=0; cy.use_animated_seed=True if hasattr(cy,'use_animated_seed') else False
        if o.preset in('blocking','preview'): cy.use_light_tree=False; cy.denoising_prefilter='FAST'
        if o.preset=='blocking': cy.max_bounces=3; cy.diffuse_bounces=1; cy.denoising_prefilter='FAST'
        if dev=='GPU': cy.denoising_use_gpu=True
        r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGB'; r.image_settings.color_depth='16' if o.preset in('final','uhd') else '8'; cur=c['id']; fresh=True
    s.render.use_persistent_data=not fresh; fresh=False  # a full sync after every cut: objects that appear there must load their image sequences
    s.frame_set(f); tmp=P(f)[:-4]+'.part.png'; s.render.filepath=tmp; bpy.ops.render.render(write_still=True,scene=s.name); os.replace(tmp,P(f)); el=time.time()-t0; print(f'FRAME {f} {k+1}/{len(todo)} avg {el/(k+1):.2f}s eta {el/(k+1)*(len(todo)-k-1)/60:.1f}min',flush=True)
print('DONE',flush=True)
