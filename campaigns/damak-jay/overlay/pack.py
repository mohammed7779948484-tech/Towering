"""Keep only the unique type frames + a run list (the full RGBA sequence is mostly held titles). python pack.py [out_dir]"""
import hashlib, json, os, shutil, sys
H=os.path.dirname(os.path.abspath(__file__)); src=sys.argv[1] if len(sys.argv)>1 else os.path.join(H,'out'); dst=os.path.join(H,'type'); shutil.rmtree(dst,ignore_errors=True); os.makedirs(dst); seen={}; runs=[]
for f in sorted(x for x in os.listdir(src) if x.endswith('.png')):
    b=open(os.path.join(src,f),'rb').read(); h=hashlib.md5(b).hexdigest()
    if h not in seen: seen[h]=f'u{len(seen):04d}.png'; open(os.path.join(dst,seen[h]),'wb').write(b)
    n=seen[h]
    if runs and runs[-1][0]==n: runs[-1][1]+=1
    else: runs.append([n,1])
json.dump(runs,open(os.path.join(dst,'runs.json'),'w')); print(len(seen),'unique of',sum(r[1] for r in runs),'MB',round(sum(os.path.getsize(os.path.join(dst,x)) for x in os.listdir(dst))/1e6,1))
