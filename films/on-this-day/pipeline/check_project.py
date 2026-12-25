"""Everything the render needs is here and opens. No network, no render."""
import os,sys,json,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));bad=[]
def need(p):
    if not os.path.exists(f'{R}/{p}') or os.path.getsize(f'{R}/{p}')==0: bad.append(p)
for p in json.load(open(R+'/config/manifest.json')): need(p)
try:
    import cv2,numpy,scipy,soundfile,pyloudnorm,imageio_ffmpeg;imageio_ffmpeg.get_ffmpeg_exe()
    from playwright.sync_api import sync_playwright
    sys.path.insert(0,R+'/pipeline');import ui_render
    with sync_playwright() as p:
        b=ui_render.launch(p);g=b.new_page();g.goto(__import__('pathlib').Path(R,'comp','ui.html').as_uri()+'?mode=film');g.evaluate('t=>window.init(t)',json.load(open(R+'/comp/timeline.json')));ok=g.evaluate("()=>['Ruqaa','Plex'].every(f=>[...document.fonts].some(x=>x.family.replace(/\"/g,'')===f&&x.status==='loaded'))");b.close()
        if not ok: bad.append('fonts did not load')
except Exception as e: bad.append(repr(e))
free=__import__('shutil').disk_usage(R).free/1e9
if free<40: print(f'  Note: {free:.0f} GB free on this drive. The final render needs about 40 GB.')
print('  Project check: '+('OK' if not bad else 'PROBLEM\n   '+'\n   '.join(bad)));sys.exit(bool(bad))
