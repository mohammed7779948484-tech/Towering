"""python tools/package.py   manifest + portable zip of the V2 project (no renders, no build, no secrets)"""
import os,json,re,sys,zipfile
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));SK=('renders/','build/','output/','tools_win/','tools_linux/','docs/v1_scenes/','qa/','blender/scenes/__pycache__','tools/plaque_tex.js','blender/queue_preview.sh','blender/run_shot.sh','assets/gen/src/','assets/gen/words.json');DROP=re.compile(r'(__pycache__|\.pyc$|\.part(\.png)?$|\.blend1$|/lineup|V1_SHA256)')
files=[]
for d,_,fs in os.walk(R):
    for f in fs:
        p=os.path.relpath(os.path.join(d,f),R).replace('\\','/')
        if p.startswith(SK) or DROP.search(p) or p.endswith('.zip') and not p.startswith('archive/'): continue
        files.append(p)
key=re.compile(rb'(AIza[0-9A-Za-z_\-]{20,}|sk_[0-9a-f]{20,}|xi-api-key|BEGIN [A-Z ]*PRIVATE KEY|Signature=|ghp_[0-9A-Za-z]{20,})')
for p in files:
    if os.path.getsize(f'{R}/{p}')<4e6 and p!='tools/package.py' and key.search(open(f'{R}/{p}','rb').read()): sys.exit('possible secret in '+p)
json.dump(sorted(p for p in files if p!='config/manifest.json'),open(R+'/config/manifest.json','w'),indent=0,ensure_ascii=False)
if 'config/manifest.json' not in files: files.append('config/manifest.json')
o=sys.argv[1] if len(sys.argv)>1 else R+'/../delivery/v2/towering_v2_project.zip';os.makedirs(os.path.dirname(o),exist_ok=True)
with zipfile.ZipFile(o,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
    for p in sorted(files): z.write(f'{R}/{p}','towering_v2/'+p)
print(len(files),'files',round(os.path.getsize(o)/1e6),'MB',o)
