"""python pipeline/ui_render.py film|page OUTDIR 0-100,120   one PNG per film frame from comp/ui.html (film = alpha layer, page = opaque). Also writes comp rectangles to OUTDIR/rects.json"""
import sys,os,json
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\','/')
def launch(p):
    a=dict(args=['--allow-file-access-from-files','--force-color-profile=srgb','--disable-lcd-text'])
    for exe in(os.environ.get('CHROMIUM'),None,'/opt/pw-browsers/chromium'):
        try: return p.chromium.launch(executable_path=exe,**a) if exe else p.chromium.launch(**a)
        except Exception as e: err=e
    raise err
def params(profile):
    """measured from the 3D renders: joints for the focus squares, the numerals of the real plate"""
    cfg=json.load(open(f'{R}/config/{profile}.json'));T=json.load(open(R+'/comp/timeline.json'));fr=lambda k:int(T[k]*30+.5);o={'FOCUS':[],'FIX':json.load(open(R+'/comp/data/fix.json'))};q=f"{R}/{cfg['renders']}/house/points.json"
    if os.path.exists(q):
        P=json.load(open(q));SH=json.load(open(R+'/comp/data/shots.json'));ac=fr('ac')
        for n,t in SH.items(): o['FOCUS'].append(dict(f=ac+t,p={str(ac+int(k)):[v[n][0]*1080,v[n][1]*1920] for k,v in P.items()}))
    q=f"{R}/{cfg['renders']}/arrive/plate.json"
    if os.path.exists(q):
        c=json.load(open(q)).get('0')
        if c: x0,y0=c[0][0]*1080,c[0][1]*1920;x1,y1=c[2][0]*1080,c[2][1]*1920;w=x1-x0;h=y1-y0;o['PLATE']=[x0,y0,w,h,.040*w];o['NUM']=dict(x=x0+w*.5045,y=y0+h*.4727,w=w*.684)
    q=f"{R}/{cfg['renders']}/house/units.json"
    if os.path.exists(q): ac=fr('ac');o['UNITS']={str(ac+int(k)):[[x*1080,y*1920] for x,y in v] for k,v in json.load(open(q)).items()}
    return o
def render(mode,out,frames,profile='preview'):
    os.makedirs(out,exist_ok=True);last=None;rects={}
    with sync_playwright() as p:
        b=launch(p);pg=b.new_page(viewport=dict(width=1080,height=1920));pg.on('pageerror',lambda e:print('PAGE ERROR',e,flush=True));pg.on('requestfailed',lambda r:print('MISSING',r.url,flush=True))
        pg.goto(__import__('pathlib').Path(R+'/comp/ui.html').as_uri()+'?mode='+mode);pg.evaluate('t=>window.init(t)',json.load(open(R+'/comp/timeline.json')));pg.evaluate('o=>Object.assign(window,o)',params(profile))
        for f in frames:
            n=f'{out}/{f:05d}.png';ch=pg.evaluate('f=>window.seek(f)',f);rects[f]=pg.evaluate('f=>window.rects(f)',f)
            if os.path.exists(n): os.unlink(n)
            if not ch and last:
                try: os.link(last,n)
                except OSError: import shutil;shutil.copyfile(last,n)
            else: pg.screenshot(path=n,omit_background=mode=='film');last=n
        b.close()
    j=f'{out}/rects.json';old=json.load(open(j)) if os.path.exists(j) else {};old.update({str(k):v for k,v in rects.items()});json.dump(old,open(j,'w'));print('ok',mode,len(frames),flush=True)
def frames(s):
    r=[]
    for q in s.split(','): m=[int(x) for x in q.split('-')];r+=range(m[0],m[-1]+1)
    return r
if __name__=='__main__': render(sys.argv[1],sys.argv[2],frames(sys.argv[3]),os.environ.get('TOWERING_PROFILE','preview'))
