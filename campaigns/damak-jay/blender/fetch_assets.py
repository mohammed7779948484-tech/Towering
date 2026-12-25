"""Fetch CC0 assets from Poly Haven. Usage: python fetch_assets.py <assets_dir>"""
import json,os,sys,urllib.request
from concurrent.futures import ThreadPoolExecutor
A=sys.argv[1]; UA={'User-Agent':'asset-fetch/1.0'}
def j(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60))
def dl(u,p):
    if os.path.exists(p): return
    os.makedirs(os.path.dirname(p),exist_ok=True)
    d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=180).read(); open(p,'wb').write(d)
MODELS={'tea_set_01':'1k','sofa_03':'2k','sofa_02':'2k','potted_plant_04':'2k','calathea_orbifolia_01':'2k','pachira_aquatica_01':'1k','throw_pillows_01':'2k','ceramic_vase_01':'2k','brass_vase_01':'1k','modern_arm_chair_01':'1k','side_table_01':'2k','covered_car':'1k','anthurium_botany_01':'1k'}
TEX={'marble_01':'2k','large_floor_tiles_02':'2k','white_plaster_02':'2k','beige_wall_001':'2k','painted_plaster_wall':'2k','oak_veneer_01':'2k','natural_walnut_veneer':'2k','wool_boucle':'2k','rough_linen':'2k','interior_tiles':'2k','long_white_tiles':'2k','marble_tiles':'2k','quatrefoil_jacquard_fabric':'2k','poly_wool_herringbone':'2k','european_walnut_veneer_04':'2k','leather_white':'1k'}
HDR=['photo_studio_01','lythwood_room','brown_photostudio_02','wooden_lounge']
jobs=[]
for k,r in MODELS.items():
    f=j('https://api.polyhaven.com/files/'+k)['blend'][r]['blend']; b=f'{A}/models/{k}/'
    jobs.append((f['url'],b+k+'.blend'))
    for p,i in f.get('include',{}).items(): jobs.append((i['url'],b+p))
for k,r in TEX.items():
    f=j('https://api.polyhaven.com/files/'+k)
    for m in ('Diffuse','Rough','nor_gl','Displacement'):
        if m in f and r in f[m] and 'jpg' in f[m][r]: jobs.append((f[m][r]['jpg']['url'],f'{A}/textures/{k}_{m}.jpg'))
for k in HDR:
    f=j('https://api.polyhaven.com/files/'+k); jobs.append((f['hdri']['1k']['hdr']['url'],f'{A}/hdri/{k}_1k.hdr'))
def run(x):
    try: dl(*x); return None
    except Exception as e: return (x[1],str(e))
with ThreadPoolExecutor(6) as ex: bad=[r for r in ex.map(run,jobs) if r]
print(len(jobs),'files; failed',bad)
