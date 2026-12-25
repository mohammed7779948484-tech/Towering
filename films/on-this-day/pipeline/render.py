"""The whole film from one command. Resumable: whatever already exists is not made again.
python pipeline/render.py --profile final|preview [--stage cgi,media,ui,audio,comp,encode] [--shots arrive,house] [--frames 578-740] [--workers N] [--list]"""
import sys,os,json,argparse,subprocess,shutil,time,glob
from concurrent.futures import ThreadPoolExecutor
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\','/');PY=sys.executable
P=argparse.ArgumentParser();P.add_argument('--profile',default='preview');P.add_argument('--stage',default='cgi,media,ui,audio,comp,encode');P.add_argument('--shots');P.add_argument('--frames');P.add_argument('--workers',type=int);P.add_argument('--device');P.add_argument('--list',action='store_true');A=P.parse_args()
C=json.load(open(f'{R}/config/{A.profile}.json'));REN=f"{R}/{C['renders']}";BLD=f"{R}/{C['build']}";ENV=dict(os.environ,TOWERING_PROFILE=A.profile,PYTHONUTF8='1',PYTHONIOENCODING='utf-8')
if A.device: ENV['TOWERING_DEVICE']=A.device
T=json.load(open(R+'/comp/timeline.json'));N=int(round(T['dur']*30));LOG=f'{BLD}/logs';os.makedirs(LOG,exist_ok=True)
FX=json.load(open(R+'/comp/data/fix.json'));HT=json.load(open(R+'/blender/timeline.json'));h=lambda k:int(HT[k]*30+.5);five=lambda a,b:['%05d'%i for i in range(a,b)]
# shot -> (script, args, the files it must leave behind)
SH={'photo':('hero_shots',['photo'],['photo']),'photodrip':('hero_shots',['photodrip'],five(0,21)),'push':('hero_shots',['push'],five(h('push'),h('neck'))),'neck':('hero_shots',['neck'],['plate']+five(h('neck'),h('pinch'))),'fall':('hero_shots',['fall'],five(h('pinch'),h('impact'))),'glassplate':('hero_shots',['glassplate'],['plate']),'rings':('hero_shots',['rings'],five(0,44)),'back':('hero_shots',['back'],five(0,42)),'now':('hero_shots',['now'],['plate']),'nowdrip':('hero_shots',['nowdrip'],five(0,23)),
 'arrive':('arrive',['0',str(FX['last'])],five(0,FX['last']+1)),'house':('house',['0','221'],five(0,222)),
 'end:a':('end',['a'],['a%03d'%i for i in range(0,128,16)]),'end:crane':('end',['crane'],['c%03d'%i for i in range(30)]),'end:b':('end',['b'],['%s%03d'%(t,i) for t in 'bn' for i in range(0,128,16)]),'end:hang':('end',['hang'],['d%03d'%i for i in range(30)])}
def missing(s): d=s.split(':')[0];return [n for n in SH[s][2] if not os.path.exists(f'{REN}/{d}/{n}.png')]
def blender():
    c=[os.environ.get('BLENDER'),R+'/tools_win/blender/blender.exe',R+'/tools_linux/blender/blender',shutil.which('blender'),'/opt/blender/blender']+sorted(glob.glob('C:/Program Files/Blender Foundation/Blender 5*/blender.exe'),reverse=True)
    for x in c:
        if x and os.path.exists(x): return x
    sys.exit('Blender not found. Run setup.bat first, or set the BLENDER variable to blender.exe')
def ffmpeg():      # the locked one first, so every machine writes the same file
    try: import imageio_ffmpeg;return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception: return shutil.which('ffmpeg') or sys.exit('ffmpeg not found. Run setup.bat first')
if sys.platform=='win32':      # an overnight render: keep Windows awake, and do not let a stray click in the window freeze it
    import ctypes;k_=ctypes.windll.kernel32;k_.SetThreadExecutionState(0x80000001);h_=k_.GetStdHandle(-10);m_=ctypes.c_uint32()
    if k_.GetConsoleMode(h_,ctypes.byref(m_)): k_.SetConsoleMode(h_,(m_.value&~0x40)|0x80)
def run(cmd,log,label=''):
    with open(log,'ab') as f: return subprocess.run(cmd,env=ENV,stdout=f,stderr=subprocess.STDOUT,cwd=R).returncode
DARK={'house':(108,221)}      # frames where black is the picture
def suspect(s):
    """frames in which part of the picture went pure black compared with the frames before them"""
    if s not in('arrive','house','push','back'): return []
    import cv2,numpy as np;d=s.split(':')[0];lo,hi=DARK.get(s,(10**6,0));ok=[];bad=[]
    for n in SH[s][2]:
        if not n.isdigit() or lo<=int(n)<=hi: continue
        im=cv2.imdecode(np.fromfile(f'{REN}/{d}/{n}.png',np.uint8),-1)
        if im is None: bad.append(n);continue
        im=im[::4,::4].astype(np.float32)/(65535. if im.dtype==np.uint16 else 255.);b=(im[...,:3].max(2)<.022)&((im[...,3]>.9) if im.shape[2]==4 else True);v=float(b.mean())
        if len(ok)>3 and v>max(ok[-6:])+.022: bad.append(n)
        else: ok.append(v)
    return bad
def plate_text():
    """the words on the small plate are part of the 3D pictures: when they change, the old pictures of it go, and so do the composites"""
    import hashlib;d=f'{REN}/end';v=hashlib.md5(open(R+'/blender/assets/tex/plaque_q.png','rb').read()).hexdigest();t=d+'/plate.txt';old=[p for k in('b','d') for p in glob.glob(f'{d}/{k}[0-9]*.png')]
    if old and (open(t).read() if os.path.exists(t) else '')!=v:
        print('[3D] the small plate has new words: making its pictures again',flush=True);[os.remove(p) for p in old];shutil.rmtree(BLD+'/frames',ignore_errors=True)
    os.makedirs(d,exist_ok=True);open(t,'w').write(v)
def cgi():
    plate_text()
    B=blender();want=A.shots.split(',') if A.shots else list(SH);tot=sum(len(SH[s][2]) for s in want);t0=time.time();d0=tot-sum(len(missing(s)) for s in want)
    if tot>d0 and A.profile=='final': shutil.rmtree(BLD+'/frames',ignore_errors=True)      # new 3D means new composites
    for s in want:
        for k in range(4):
            m=missing(s)
            if not m: break
            print(f'[3D] {s}: {len(m)} of {len(SH[s][2])} frames to go',flush=True);lg=f"{LOG}/cgi_{s.replace(':','_')}.log";p=subprocess.Popen([B,'-b','--python-exit-code','3','--python',f'{R}/blender/scenes/{SH[s][0]}.py','--',*SH[s][1]],env=ENV,cwd=R,stdout=open(lg,'ab'),stderr=subprocess.STDOUT)
            while p.poll() is None:
                time.sleep(5);dn=tot-sum(len(missing(q)) for q in want);el=time.time()-t0;r=(dn-d0)/el if dn>d0 else 0;print(f"\r     {dn}/{tot} frames  {('about %d min left'%((tot-dn)/r/60+1)) if r else 'loading the scene...'}      ",end='',flush=True)
            print()
            if p.returncode==4: sys.exit('No usable NVIDIA GPU. Update the driver (575 or newer) and run again. To use the processor anyway (very slow): render-final.bat --device CPU')
        if missing(s): sys.exit(f'Shot {s} did not finish. See {lg}')
        bad=suspect(s)
        if bad and not os.path.exists(f'{LOG}/recheck_{s.replace(":","_")}'):      # a surface that turned black for no reason: make those frames once more
            print(f'[3D] {s}: {len(bad)} frames look damaged, rendering them again',flush=True);open(f'{LOG}/recheck_{s.replace(":","_")}','w').write('\n'.join(bad))
            for n in bad: os.remove(f'{REN}/{s.split(":")[0]}/{n}.png')
            return cgi()
def media():
    """the photos inside the interface are frames of the film itself: last year's tap, the lever and the hand spray as they will be found"""
    import cv2,numpy as np;os.environ['TOWERING_PROFILE']=A.profile;sys.path.insert(0,R+'/comp');import film as F
    M=R+'/comp/media/';w=lambda n,im:F.imwrite(M+n,(np.clip(im[:,:,::-1],0,1)*255+.5).astype(np.uint8),[1,95]);w('tap_photo.jpg',F.lastyear(F.F['pick']))
    def crop(k,cx,cy,wd): im=F.cg('arrive','%05d'%k);hh=wd*284/312;x,y=int(cx*1080-wd/2),int(cy*1920-hh/2);x,y=max(0,min(1080-wd,x)),max(0,int(min(1920-hh,y)));return F.phonelook(im[y:y+int(hh),x:x+wd],0)
    w('p2.jpg',crop(*J['p2']));w('p3.jpg',crop(*J['p3']));print('[media] ok')
J=json.load(open(R+'/comp/data/media.json'))
def ui():
    k=max(1,min(4,(os.cpu_count() or 4)//2));fr=[(m,a) for m in('film','page') for a in range(k)]
    def one(q): m,a=q;b=[N*a//k,N*(a+1)//k-1];o=f'{BLD}/ui_{m}/.p{a}';return subprocess.run([PY,R+'/pipeline/ui_render.py',m,o,f'{b[0]}-{b[1]}'],env=ENV,cwd=R).returncode
    with ThreadPoolExecutor(k) as ex:
        if any(ex.map(one,fr)): sys.exit('The type layer did not render')
    for m in('film','page'):
        rec={}
        for a in range(k):
            o=f'{BLD}/ui_{m}/.p{a}'
            for x in os.listdir(o):
                if x=='rects.json': rec.update(json.load(open(f'{o}/{x}')))
                else: os.replace(f'{o}/{x}',f'{BLD}/ui_{m}/{x}')
            shutil.rmtree(o)
        json.dump(rec,open(f'{BLD}/ui_{m}/rects.json','w'))
    print('[type] ok')
def audio():
    if run([PY,R+'/audio/mix.py'],LOG+'/audio.log'): sys.exit('Sound mix failed, see audio.log')
    print('[sound] ok')
def comp():
    a,b=(int(x) for x in A.frames.split('-')) if A.frames else (0,N-1);out=BLD+'/frames';os.makedirs(out,exist_ok=True);ex_='.png' if C['out_scale']==1 else '.jpg';n=A.workers or min(C['workers'],max(1,(os.cpu_count() or 4)-1));todo=[f for f in range(a,b+1) if A.frames or not os.path.exists(f'{out}/{f:05d}{ex_}')]
    if not todo: print('[comp] nothing to do');return
    runs=[];s=p=todo[0]
    for f in todo[1:]+[None]:
        if f!=p+1 if f is not None else True: runs.append((s,p));s=f
        p=f
    jobs=[]
    for s,e in runs:
        for x in range(s,e+1,16): jobs.append((x,min(e,x+15)))
    t0=time.time();done=[0]
    def one(j):
        r=run([PY,R+'/comp/film.py',out,str(j[0]),str(j[1]),'1',str(C['out_scale'])],LOG+'/comp.log');done[0]+=j[1]-j[0]+1;print(f'\r[comp] {done[0]}/{len(todo)}  {(time.time()-t0)/done[0]*(len(todo)-done[0])/60:.0f} min left   ',end='',flush=True);return r
    with ThreadPoolExecutor(n) as ex:
        if any(ex.map(one,jobs)): sys.exit('\nCompositing failed, see comp.log')
    print()
def encode():
    f=ffmpeg();ex_='png' if C['out_scale']==1 else 'jpg';O=f'{R}/output';os.makedirs(O,exist_ok=True);V='scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int'+(':in_color_matrix=bt601' if ex_=='jpg' else '');tag=['-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv'];V+=',setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709';src=['-y','-v','error','-xerror','-framerate','30','-i',f'{BLD}/frames/%05d.{ex_}','-i',R+'/audio/mix.wav','-frames:v',str(N)]
    m=C['mp4'];n='towering_onthisday_v2_preview_540x960.mp4' if A.profile=='preview' else 'towering_onthisday_v2_1080x1920_30fps.mp4'
    lim=[] if A.profile=='preview' else ['-maxrate','20M','-bufsize','24M']
    if run([f,*src,'-vf',V+',format=yuv420p','-c:v','libx264','-preset',m['preset'],'-crf',str(m['crf']),*lim,'-profile:v','high','-g','60','-bf','2','-x264-params','aq-mode=3:deblock=-1,-1',*tag,'-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',f'{O}/{n}'],LOG+'/encode.log'): sys.exit('Encoding failed, see encode.log')
    print('[film]',f'{O}/{n}')
    if C.get('master'):
        q=f'{O}/towering_onthisday_v2_master_prores422hq.mov'
        if run([f,*src,'-vf',V+',format=yuv422p10le','-c:v','prores_ks','-profile:v','3','-vendor','apl0',*tag,'-c:a','pcm_s24le','-ar','48000',q],LOG+'/encode.log'): sys.exit('Master failed, see encode.log')
        print('[master]',q)
if A.list:
    for s in SH: print(f'{s:12s} {len(SH[s][2])-len(missing(s)):4d}/{len(SH[s][2])}')
    sys.exit()
for s in A.stage.split(','): globals()[s]()
