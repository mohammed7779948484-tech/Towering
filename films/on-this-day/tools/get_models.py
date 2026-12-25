"""CC0 models from polyhaven.com (1k), into blender/assets/models/<id>/. Skips what exists. python tools/get_models.py id..."""
import sys,os,json,urllib.request,concurrent.futures as cf
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));D=R+'/blender/assets/models';H={'User-Agent':'asset-fetch/1.0'}
def get(u,p):
    if os.path.exists(p) and os.path.getsize(p)>0: return
    os.makedirs(os.path.dirname(p),exist_ok=True)
    for k in range(4):
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=60).read();open(p,'wb').write(b);return
        except Exception as e: err=e
    print('FAILED',u,err)
def one(i):
    j=json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.polyhaven.com/files/{i}',headers=H),timeout=60));b=j['blend']['1k']['blend'];get(b['url'],f'{D}/{i}/{i}.blend')
    for rel,v in b.get('include',{}).items(): get(v['url'],f'{D}/{i}/{rel}')
    return i
with cf.ThreadPoolExecutor(8) as ex:
    for r in ex.map(one,sys.argv[1:]): print(r,flush=True)
