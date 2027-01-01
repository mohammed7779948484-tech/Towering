"""Download ElevenLabs flow results saved as JSON. usage: el_fetch.py result.json outdir session=name ..."""
import json,sys,urllib.request,os,subprocess
d=json.load(open(sys.argv[1])); out=sys.argv[2]; m=dict(a.split('=',1) for a in sys.argv[3:])
print({k:d.get(k) for k in('all_completed','has_failures')})
for g in d['generation_links']:
    s=next((s for s in m if f'/{s}/' in g['download_url']),None)
    if not s: continue
    n=m[s]; k=1; p=f'{out}/{n}.mp3'
    while os.path.exists(p): k+=1; p=f'{out}/{n}_{k}.mp3'
    open(p,'wb').write(urllib.request.urlopen(g['download_url'],timeout=60).read())
    dur=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip()
    print(p,dur)
