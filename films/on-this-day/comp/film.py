"""Towering V2 compositor. Every frame is a pure function of its number.
python comp/film.py OUTDIR from to [step] [scale]   profile from TOWERING_PROFILE (preview | final)
scale 1 -> 16-bit PNG, anything else -> JPG. CGI comes from <renders>/<shot>, type and pages from <build>/ui_film and ui_page."""
import sys,os,json,math,functools
import numpy as np,cv2
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));W,H=1080,1920;FPS=30
CFG=json.load(open(f"{ROOT}/config/{os.environ.get('TOWERING_PROFILE','preview')}.json"));REN=ROOT+'/'+CFG['renders'];UIF=f"{ROOT}/{CFG['build']}/ui_film";UIP=f"{ROOT}/{CFG['build']}/ui_page"
TL=json.load(open(ROOT+'/comp/timeline.json'));F={k:int(math.floor(v*FPS+.5)) for k,v in TL.items() if k not in('fps','dur')};N=int(round(TL['dur']*FPS))
CF={k:int(math.floor(v*FPS+.5)) for k,v in json.load(open(ROOT+'/blender/timeline.json')).items() if k not in('fps','dur')}   # the 3D cameras keep their own frame numbers
C=lambda ev,f:'%05d'%(f-F[ev]+CF[ev])
cv2.setNumThreads(2)
def imread(p,flag=-1):
    """cv2 cannot open a path with Arabic letters on Windows; numpy can"""
    try: return cv2.imdecode(np.fromfile(p,np.uint8),flag)
    except (FileNotFoundError,OSError): return None
def imwrite(p,im,o=()):
    """complete or absent, never half a picture: the window may be closed at any moment"""
    import time
    e=os.path.splitext(p)[1];cv2.imencode(e,im,list(o))[1].tofile(p+'.part')
    for k in range(12):
        try: os.replace(p+'.part',p);return
        except PermissionError:
            if k==11: raise
            time.sleep(.5)
cl=lambda x,a=0.,b=1.:min(b,max(a,x));seg=lambda f,a,b:cl((f-a)/(b-a));lerp=lambda a,b,t:a+(b-a)*t
out3=lambda x:1-(1-x)**3;out5=lambda x:1-(1-x)**5
def io(x,p=3): x=cl(x);return .5*(2*x)**p if x<.5 else 1-.5*(2-2*x)**p
def ss(x): x=cl(x);return x*x*(3-2*x)
def ss_(x): return x*x*(3-2*x)
def slide(f,at): return out5(seg(f,at-2,at+11))*seg(f,at-2,at+1)
@functools.lru_cache(maxsize=48)
def rd(p):
    im=imread(p,-1)
    if im is None: raise FileNotFoundError(p)
    k=65535. if im.dtype==np.uint16 else 255.;im=im[:,:,:3][:,:,::-1].astype(np.float32)/k;return im
MISS=set()
def cg(shot,name,size=(W,H)):
    p=f'{REN}/{shot}/{name}.png'
    if os.path.exists(p):
        im=rd(p);return im if size is None or im.shape[1::-1]==tuple(size) else cv2.resize(im,size,interpolation=cv2.INTER_AREA if im.shape[1]>size[0] else cv2.INTER_CUBIC).clip(0,1)
    MISS.add(shot);d=f'{REN}/{shot}';c=sorted(x for x in os.listdir(d) if x.endswith('.png') and '.part' not in x and x[:-4].isdigit()) if os.path.isdir(d) else []
    if c and name.isdigit(): return cg(shot,min(c,key=lambda x:abs(int(x[:-4])-int(name)))[:-4],size)
    return np.full(((size or (W,H))[1],(size or (W,H))[0],3),.5,np.float32)
def have(shot,name): return os.path.exists(f'{REN}/{shot}/{name}.png')
@functools.lru_cache(maxsize=8)
def feather(h,w,e=14):
    y=np.minimum(np.arange(h),np.arange(h)[::-1]);x=np.minimum(np.arange(w),np.arange(w)[::-1]);m=np.minimum.outer(y,x).astype(np.float32)/e;m=np.clip(m,0,1);return (m*m*(3-2*m))[...,None]
def paste(plate,shot,name,crop=None,edges=(1,1,1,1)):
    """put a border-rendered crop back on its plate, feathered"""
    if not have(shot,name): MISS.add(shot);return plate
    c=cg(shot,name,None);H0,W0=plate.shape[:2];cr=crop or json.load(open(f'{REN}/{shot}/crop.json'));k=CFG['cgi_scale'];rw,rh=int(round(W0*k)),int(round(H0*k));x0=int(int(cr[0]*rw)/k);y0=int((rh-int(cr[3]*rh))/k)
    if k!=1: c=cv2.resize(c,(int(round(c.shape[1]/k)),int(round(c.shape[0]/k))),interpolation=cv2.INTER_CUBIC).clip(0,1)
    h,w=c.shape[:2]
    m=feather(h,w);out=plate.copy();y1=max(0,y0);x1=max(0,x0);h2=min(H0,y0+h)-y1;w2=min(W0,x0+w)-x1;S=np.s_[y1-y0:y1-y0+h2,x1-x0:x1-x0+w2]
    out[y1:y1+h2,x1:x1+w2]=plate[y1:y1+h2,x1:x1+w2]*(1-m[S])+c[S]*m[S];return out
def scale(im,z,cx=.5,cy=.5,dx=0,dy=0,size=(W,H)):
    if z==1 and dx==0 and dy==0 and im.shape[1::-1]==size: return im
    h,w=im.shape[:2];M=np.float32([[z,0,size[0]*cx-w*cx*z+dx],[0,z,size[1]*cy-h*cy*z+dy]]);return cv2.warpAffine(im,M,size,flags=cv2.INTER_CUBIC if z>=.7 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT)
# ---------------------------------------------------------------- living memories
MEM={1:'x95UnzsE34H93fYY939r',2:'Up0lzo63IzUXtZAU3Boz',3:'WanGE1xHw6b3taqaFRIf',4:'436RKMTqxeIphUsUkFPQ'}
SW2,SH2=1200,2133
@functools.lru_cache(maxsize=4)
def mem(i):
    im=cv2.resize(rd(f'{ROOT}/assets/gen/{MEM[i]}.jpg'),(SW2,SH2),interpolation=cv2.INTER_AREA);d=cv2.resize(imread(f'{ROOT}/assets/depth/m{i}.png',-1).astype(np.float32)/65535,(SW2,SH2),interpolation=cv2.INTER_LINEAR)
    if i==3: d=cv2.GaussianBlur(cv2.dilate(d,np.ones((9,9),np.uint8)),(0,0),9)      # the pot's edge moves as one piece
    return im,d
@functools.lru_cache(maxsize=1)
def noisebank():
    from scipy.ndimage import gaussian_filter as gf
    r=np.random.default_rng(5);return [(gf(r.standard_normal((1024,1024)),s,mode='wrap')*s*3.0).astype(np.float32) for s in(6,14)]
def tnoise(X,Y,ox,oy,k=0): return cv2.remap(noisebank()[k],((X+ox)%1023).astype(np.float32),((Y+oy)%1023).astype(np.float32),cv2.INTER_LINEAR)
@functools.lru_cache(maxsize=1)
def window4():
    """street layer behind the child's hand: what the hand hides is filled by mirroring the street next to it, row by row"""
    im,d=mem(4);k=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n));fg=cv2.dilate((d>.055).astype(np.uint8),k(11));h,w=fg.shape;ix=np.arange(w,dtype=np.float32)
    big=1e6;L=np.where(fg==0,ix[None],-big).astype(np.float32);L=np.maximum.accumulate(L,axis=1);Rr=np.where(fg==0,ix[None],big).astype(np.float32);Rr=np.minimum.accumulate(Rr[:,::-1],axis=1)[:,::-1]
    for A in(L,Rr): A[:]=np.where(np.abs(A)<big/2,cv2.blur(np.where(np.abs(A)<big/2,A,ix[None]),(1,9)),A)
    dl=ix[None]-L;dr=Rr-ix[None];yy=np.repeat(np.arange(h,dtype=np.float32)[:,None],w,1)
    gl=cv2.remap(im,np.clip(L-dl,0,w-1).astype(np.float32),yy,cv2.INTER_LINEAR);gr=cv2.remap(im,np.clip(Rr+dr,0,w-1).astype(np.float32),yy,cv2.INTER_LINEAR)
    okl=(cv2.remap(fg.astype(np.float32),np.clip(L-dl,0,w-1).astype(np.float32),yy,cv2.INTER_LINEAR)<.5)&(L>-big/2)&(L-dl>=0);okr=(cv2.remap(fg.astype(np.float32),np.clip(Rr+dr,0,w-1).astype(np.float32),yy,cv2.INTER_LINEAR)<.5)&(Rr<big/2)&(Rr+dr<=w-1)
    wl=okl/(1+np.maximum(dl,0))**3+1e-12*(dl<big/2);wr=okr/(1+np.maximum(dr,0))**3+1e-12*(dr<big/2);ww=(wl+wr+1e-20)[...,None];fill=(gl*wl[...,None]+gr*wr[...,None])/ww
    sm=cv2.resize(im,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);mm=cv2.resize(cv2.dilate(fg,k(15)),(sm.shape[1],sm.shape[0]),interpolation=cv2.INTER_NEAREST)
    sky=cv2.resize(cv2.GaussianBlur(cv2.inpaint((sm*255).astype(np.uint8),mm*255,7,cv2.INPAINT_TELEA).astype(np.float32)/255,(0,0),1.5),(w,h),interpolation=cv2.INTER_CUBIC);q=np.clip((yy-965)/45,0,1)[...,None];fill=sky*(1-q)+fill*q   # sky is smooth, the street is not
    a=cv2.GaussianBlur(1-cv2.dilate(fg,k(3)).astype(np.float32),(0,0),1.2)[...,None];bg=(im*a+fill*(1-a)).astype(np.float32);m=cv2.GaussianBlur(cv2.erode((d>.055).astype(np.uint8),k(3)).astype(np.float32),(0,0),1.3)[...,None];return bg,m
XX,YY=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def memory(i,t,tf=None):
    """t seconds since this photo landed. A live photo: hand-held parallax plus the one thing in it that moves."""
    tf=t if tf is None else tf;im,d=mem(i);z=(1.0+(.062 if i==1 else .034)*(1-math.exp(-t/1.1)))*W/SW2*1.045;amp={1:(24,10),2:(-17,6),3:(9,-4),4:(0,0)}[i];q=out3(cl(t/1.6))-.35;h=.9*math.sin(t*3.1)+.5*math.sin(t*5.3+1)
    cx,cy=amp[0]*q+h*1.0,amp[1]*q+h*.7;X=(XX-W/2)/z+SW2/2;Y=(YY-H/2)/z+SH2/2
    if i==4:
        bg,m=window4();dx=-46*(t/.97)+20;B=cv2.remap(bg,X+dx,Y+h*.6,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);A=cv2.remap(im,X+h*.8,Y-h*1.4,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);M=cv2.remap(m,X+h*.8,Y-h*1.4,cv2.INTER_LINEAR);return np.clip(B*(1-M[...,None])+A*M[...,None],0,1)
    U,V=X,Y
    for _ in range(3): D=cv2.remap(d,U,V,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)-.35;U=X-cx*D;V=Y-cy*D
    if i==1:      # the fire breathes
        t=tf
        fx,fy=.245*SW2,.585*SH2;g=np.exp(-(((U-fx)/88)**2+((V-fy)/120)**2)**1.6);k=np.clip((fy+130-V)/180,0,1.4)*g;U=U+k*2.2*tnoise(U*.6,V*.5,0,t*420);V=V+k*3.0*tnoise(U*.5,V*.4,300,t*520)
        sx,sy=.24*SW2,.33*SH2;g2=np.exp(-(((U-sx)/170)**2+((V-sy)/260)**2)**1.5);U=U+g2*7*tnoise(U*.5,V*.4,90,t*150,1)
        o=cv2.remap(im,U,V,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);fl=.55*math.sin(t*17)+.35*math.sin(t*29+1)+.3*math.sin(t*11+2);gl=np.exp(-(((U-fx)/420)**2+((V-fy-60)/420)**2))[...,None];o=o*(1+gl*fl*np.float32([.085,.06,.03]));return np.clip(o,0,1)
    if i==3:      # steam and the pour
        sx,sy=.625*SW2,.375*SH2;g=np.exp(-(((U-sx)/75)**2+((V-sy)/250)**2)**1.5);U=U+g*9*tnoise(U*.8,V*.6,40,t*300,0);V=V+g*8*tnoise(U*.8,V*.6,500,t*300,0)
        px,py=.603*SW2,.535*SH2;g=np.exp(-(((U-px)/22)**2+((V-py)/70)**2)**2);U=U+g*1.1*tnoise(U*.25,V*.55,7,-t*620,1)
    return np.clip(cv2.remap(im,U,V,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT),0,1)
DRIP=[0]*6+list(range(0,14,1))+[14,15,16,17,18,19,20]+[0]*6
@functools.lru_cache(maxsize=1)
def dripclean(): return np.median(np.stack([rd(f'{REN}/photodrip/{i:05d}.png') for i in range(21)]),0)
def dripgain(p,d):
    """a phone sharpens a drop against the flash: it has to be seen at a glance"""
    c=json.load(open(REN+'/photodrip/crop.json'));k=CFG['cgi_scale'];q=rd(f'{REN}/photodrip/{d:05d}.png')-dripclean();q=cv2.resize(q,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_CUBIC) if k!=1 else q;h,w=q.shape[:2];x0=int(int(c[0]*round(W*k))/k);y0=int((round(H*k)-int(c[3]*round(H*k)))/k);r=np.s_[y0:y0+h,x0:x0+w];p[r]=np.clip(p[r]+q*1.15*feather(h,w),0,1);return p
def tapphoto(f):
    """last year's photo, itself a live photo: it already leaks"""
    p=cg('photo','photo');k=f-F['tap']-1
    if 0<=k<len(DRIP) and have('photodrip','%05d'%DRIP[k]):
        p=paste(p,'photodrip','%05d'%DRIP[k])
        if DRIP[k]>=14: p=dripgain(p,DRIP[k])
    return p
def phonelook(im,f,a=1.):
    """what a handset does to a dim bathroom: lifted blacks, a little chroma smear, warm white balance"""
    if a<=0: return im
    b=cv2.GaussianBlur(im,(0,0),1.1);o=im+(im-b)*.35;o=o*np.float32([1.035,1.0,.955]);o=.022+o*.968;return np.clip(im*(1-a)+o*a,0,1)
@functools.lru_cache(maxsize=1)
def pushlum():
    """how bright each frame of the year is, and how bright it would be if the days changed a little more gently"""
    fs=list(range(F['push'],F['neck']));m=np.array([float(cv2.resize(cg('push',C('push',f)),(27,48),interpolation=cv2.INTER_AREA).mean()) for f in fs]);n=len(m);t=np.arange(n);w=np.exp(-.5*((t[:,None]-t[None])/2.4)**2);return dict(zip(fs,(((w*m).sum(1)/w.sum(1))/m)**.62))
def snap(im,f):
    """the evidence shot: phone held crooked, flash on, framed in a hurry. It straightens as the picture comes alive"""
    a=1-ss(seg(f,F['push']+1,F['push']+24));im=phonelook(im,f,1-ss(seg(f,F['push'],F['push']+20)))
    if a<=0: return scale(im,TAPZ(f),.346,.49)
    g=np.exp(-(((XX-690)/330)**2+((YY-560)/330)**2)**.8)[...,None];fall=np.clip((((XX-560)/760)**2+((YY-800)/1150)**2),0,1.6)[...,None]
    im=im*(1-.30*a*fall)+(1-im)*g*.46*a*np.float32([1,.985,.95]);z=TAPZ(f)*(1+.135*a);M=cv2.getRotationMatrix2D((.346*W,.49*H),4.3*a,z);M[0,2]+=26*a
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
TAPZ=lambda f:1+.034*ss(seg(f,F['tap'],F['push']+3))*(1-ss(seg(f,F['push'],F['push']+26)))
SCRIM=(ss_(np.clip((YY-1180)/170,0,1))*(1-.55*ss_(np.clip((YY-1480)/400,0,1))))[...,None]      # what a photo app lays under white words, no more
def page(j,f,cuts):
    t=(f-cuts[j-1])/FPS
    if j==4: return snap(tapphoto(f),f)
    o=memory(j,t+.05)
    return o if j==1 else o*(1-.40*SCRIM)
def memories(f):
    cuts=[F['m1'],F['m2'],F['m3'],F['tap']];i=0
    while i<3 and f>=cuts[i+1]-2: i+=1
    if i==0 or f>cuts[i]+11: return page(i+1,f,cuts)
    s=lambda q:slide(q,cuts[i]);return swipe(page(i+1,f,cuts),page(i,f,cuts),s,f)
GUT=.055*W
def swipe(B,A,s,f,gutter=(0,0,0)):
    """next page B comes in from the left (RTL), A leaves to the right. Exact shutter integral of a horizontal move: box filter as wide as the travel during the open shutter. The gutter closes as the page lands, so no dark sliver lingers at the edge"""
    pitch=W+GUT;a,b=pitch*(1-s(f-.28)),pitch*(1-s(f+.28));v=abs(a-b);x=(a+b)/2;g=int(round(GUT*ss((x-20)/260)));strip=np.empty((H,2*W+int(GUT)+2,3),np.float32);strip[:]=np.float32(gutter);strip[:,:W]=B;strip[:,W+g:2*W+g]=A;strip[:,2*W+g:]=A[:,-1:];o=strip
    if v>=2: k=int(v)|1;o=cv2.blur(cv2.copyMakeBorder(strip,0,0,k,k,cv2.BORDER_REPLICATE),(k,1))[:,k:-k]
    return cv2.warpAffine(o,np.float32([[1,0,-x],[0,1,0]]),(W,H),flags=cv2.INTER_LINEAR)
# ---------------------------------------------------------------- acts
CREAM=np.float32([0xF2,0xEC,0xE1])/255
def glass(i): 
    return paste(cg('glassplate','plate'),'rings','%05d'%int(cl(i,0,43)))
def glass2(k):
    """second, smaller drop: the same solved waves, moved to where the question mark's dot falls in"""
    c=cg('glassplate','plate').copy();i=min(43,k*1.5);q=glass(i);d=np.float32([[1,0,PLX-540],[0,1,0]]);w=np.exp(-(((XX-540)/330)**2+((YY-868)/np.where(YY<868,215,112))**2)**3)[...,None];D=cv2.warpAffine((q-c)*w,d,(W,H))*(1-ss(seg(k,14,24)))
    n=F['pull']-F['plink2'];u=ss(seg(k,8,n))      # meanwhile the next drop is already gathering at the outlet, exactly as the pull-back finds it
    if u>0 and have('back','00000'): b=cg('back','00000');u=u*np.clip((230-YY)/60,0,1)[...,None];c=c*(1-u)+b*u
    return np.clip(c+D,0,1)
_l=json.load(open(ROOT+'/comp/data/lelheen.json'));_b=[x['box'] for x in _l['contours'] if x['char']=='؟' and x['box'][1]>-200][0];PLX=286+(_b[0]+_b[2])/2*.342
def qdrop(p,f):
    """the dot of the question mark lets go as ink and lands as water: same outline as the type layer draws, but from the third frame on it bends the tiles behind it"""
    g=f-(F['plink2']-11)
    if not 0<g<11: return p
    c=[x['box'] for x in _l['contours'] if x['char']=='؟' and x['box'][1]>-200][0];sc=.342;cy=628+(c[1]+c[3])/2*sc;y=cy+(868-cy)*(g/11)**2;x=PLX;R_=99*sc*lerp(1,.80,seg(g,0,9));sx=1-.10*seg(g,2,8);sy=1+.12*seg(g,2,9);ap=lerp(1.55,1.12,seg(g,3,9));sh_=lerp(.35,.62,seg(g,3,9));k=ss(seg(g,1,6))
    if k<=0: return p
    bz=lambda a,b,c_,d,n=24:[((1-t)**3*np.float32(a)+3*(1-t)**2*t*np.float32(b)+3*(1-t)*t*t*np.float32(c_)+t**3*np.float32(d)) for t in np.linspace(0,1,n)]
    P=bz((0,-ap),(sh_,-ap+.65*(1-seg(g,3,9))+.02),(1,-.45),(1,.18))+[np.float32([math.cos(a),.18+math.sin(a)]) for a in np.linspace(0,math.pi,40)]+bz((-1,.18),(-1,-.45),(-sh_,-ap+.65*(1-seg(g,3,9))+.02),(0,-ap));P=np.float32(P)*R_*np.float32([sx,sy]);q=int(R_*2.4)+6;S_=8
    m=np.zeros((2*q*S_,2*q*S_),np.uint8);cv2.fillPoly(m,[np.round((P+q+np.float32([x-round(x),y-round(y)]))*S_).astype(np.int32)],255);d=cv2.distanceTransform(m,cv2.DIST_L2,5)/S_;m=cv2.resize(m,(2*q,2*q),interpolation=cv2.INTER_AREA).astype(np.float32)/255;d=cv2.resize(d,(2*q,2*q),interpolation=cv2.INTER_AREA)
    x0,y0=int(round(x))-q,int(round(y))-q;yy,xx=np.mgrid[0:2*q,0:2*q].astype(np.float32);ux,uy=(xx-q)/R_/sx,(yy-q)/R_/sy;e=np.clip(d/(R_*.62),0,1);lens=1.9
    bg=cv2.remap(p,(x0+q-(xx-q)*lens*(1.25-.5*e)).astype(np.float32),(y0+q-(yy-q)*lens*(1.25-.5*e)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);rim=(1-e)**2.6*np.clip(.55-.75*uy-.25*ux,.12,1);o=(bg*.80+.24)*(1.05-.50*rim[...,None])
    hi=np.exp(-(((ux+.36)/.17)**2+((uy+.05)/.30)**2))*.95+np.exp(-(((ux-.30)/.34)**2+((uy-.62)/.16)**2))*.55;o=o+(1.0-o)*np.clip(hi,0,1)[...,None];a=(m*k)[...,None];r=np.s_[y0:y0+2*q,x0:x0+2*q];v=int(max(3,.40*(868-cy)*2*g/121))|1;o=np.concatenate([o*a,a],2);o=cv2.blur(o,(1,v));a=o[...,3:];p=p.copy();p[r]=p[r]*(1-a)+np.clip(o[...,:3],0,1);return p
def settle(im,k):
    """the camera rode down with the drop: when it lands the head overshoots a hair and comes to rest"""
    if k>20: return im
    y=-30*(k/2.6)*math.exp(1-k/2.6)*(1-.0*k);return cv2.warpAffine(im,np.float32([[1,0,0],[0,1,y]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def rounded(h,w,r):
    m=np.zeros((h,w),np.uint8);r=int(r)
    if r<=0: m[:]=255
    else:
        cv2.rectangle(m,(r,0),(w-r-1,h),255,-1);cv2.rectangle(m,(0,r),(w,h-r-1),255,-1)
        for x in(r,w-r-1):
            for y in(r,h-r-1): cv2.circle(m,(x,y),r,255,-1,cv2.LINE_AA)
    return m.astype(np.float32)/255
def fit(im,w,h,ay=.5,z=1.):
    k=max(w/im.shape[1],h/im.shape[0])*z;M=np.float32([[k,0,w/2-im.shape[1]*k/2],[0,k,(h-im.shape[0]*k)*ay]]);return cv2.warpAffine(im,M,(int(round(w)),int(round(h))),flags=cv2.INTER_AREA if k<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def place(cv,im,x,y,r=0,sh=0,a=1.):
    h,w=im.shape[:2];x,y=int(round(x)),int(round(y))
    if sh>0:
        s=np.zeros(cv.shape[:2],np.float32);cv2.rectangle(s,(x+4,y+10),(x+w-4,y+h+12),1,-1);s=cv2.GaussianBlur(s,(0,0),22)[...,None];cv*=(1-s*.26*sh)
    m=rounded(h,w,r)[...,None]*a;X0,Y0=max(x,0),max(y,0);X1,Y1=min(x+w,W),min(y+h,H)
    if X1<=X0 or Y1<=Y0: return cv
    S=np.s_[Y0-y:Y1-y,X0-x:X1-x];cv[Y0:Y1,X0:X1]=cv[Y0:Y1,X0:X1]*(1-m[S])+im[S]*m[S];return cv
# ---------------------------------------------------------------- the gallery
RECT={}
def rects(f):
    if not RECT: RECT.update(json.load(open(UIF+'/rects.json')))
    return RECT[str(f)]
@functools.lru_cache(maxsize=3)
def pageimg(f): return rd(f'{UIP}/{f:05d}.png')
def warp(im,r,cv,rad=None,sh=0,a=1.):
    """photo into a rounded rectangle at sub-pixel position: object-fit cover"""
    x,y,w,h=r[:4];rad=r[4] if rad is None else rad;rad=0 if rad<1 else rad
    if x>W or y>H or x+w<0 or y+h<0: return cv
    k=max(w/im.shape[1],h/im.shape[0]);M=np.float32([[k,0,x+w/2-im.shape[1]*k/2],[0,k,y+h/2-im.shape[0]*k/2]]);src=im
    if k<.7: q=max(.05,k*1.25);src=cv2.resize(im,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);M=M@np.float32([[1/q,0,0],[0,1/q,0],[0,0,1]])
    o=cv2.warpAffine(src,M.astype(np.float32),(W,H),flags=cv2.INTER_CUBIC if k>=.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    X=np.maximum(np.abs(XX+.5-(x+w/2))-(w/2-rad),0);Y=np.maximum(np.abs(YY+.5-(y+h/2))-(h/2-rad),0);d=np.where((X>0)&(Y>0),np.hypot(X,Y),np.maximum(X,Y))-rad;m=(np.clip(.5-d,0,1)*a)[...,None]
    if rad<=0: d=np.maximum(np.abs(XX+.5-(x+w/2))-w/2,np.abs(YY+.5-(y+h/2))-h/2);m=(np.clip(.5-d,0,1)*a)[...,None]
    if sh>0: s=cv2.GaussianBlur(cv2.warpAffine(m[...,0],np.float32([[1,0,0],[0,1,16]]),(W,H)),(0,0),24)[...,None];cv=cv*(1-s*.34*sh)
    return cv*(1-m)+o*m
def vblur(im,v):
    k=int(abs(v))|1;return im if k<3 else cv2.blur(im,(1,k),borderType=cv2.BORDER_REPLICATE)
def gallery(f):
    """camera roll gliding to a stop on the memory card; the card is let go, grows into the memory itself. The photo in the card is already alive"""
    p=F['m1'];r=rects(f);pg=pageimg(f);t=(f-p)/FPS;im=memory(1,max(t,0)+.05,f/FPS+.05);v=(rects(min(f+1,p+14))['scroll']-rects(max(f-1,0))['scroll'])/2*.5 if f<p else 0
    if abs(v)>=2: top=np.clip((YY-262)/34,0,1)[...,None]*np.clip((1742-YY)/40,0,1)[...,None];pg=pg*(1-top)+vblur(pg,v)*top
    e=seg(f,p,p+14);o=warp(im,r['card'],pg.copy(),sh=1-e)
    if abs(v)>=2: o=o*(1-top)+vblur(o,v)*top
    if r['card'][1]+r['card'][3]>1740 and f<p: b=np.clip((YY-1742)/60,0,1)[...,None];o=o*(1-b)+pageimg(f)*b      # the tab bar stays in front
    return o
# ---------------------------------------------------------------- today beside last year
DK=lambda f:int(cl(f-(F['pair']+20),0,22))
def today(f):
    k=f-F['pull']
    if k<42: return cg('back','%05d'%max(k,0))
    p=cg('now','plate');return paste(p,'nowdrip','%05d'%DK(f)) if f>=F['pair']+20 else p
def lastyear(f):
    """the same photo as in the memory, held a little straighter so the two pictures answer each other; its drop falls with today's"""
    p=cg('photo','photo');k=f-(F['pair']+20)-3;q=[8,9,10,11,12,13,14,15,16,17,18,19,20]
    if 0<=k<len(q) and have('photodrip','%05d'%q[k]):
        p=paste(p,'photodrip','%05d'%q[k])
        if q[k]>=14: p=dripgain(p,q[k])
    p=phonelook(p,f);g=np.exp(-(((XX-690)/330)**2+((YY-560)/330)**2)**.8)[...,None];fall=np.clip((((XX-560)/760)**2+((YY-800)/1150)**2),0,1.6)[...,None];return np.clip(p*(1-.22*fall)+(1-p)*g*.30*np.float32([1,.985,.95]),0,1)
def closer(im,u):
    z=lerp(1,1.42,u);cx,cy=.40,.545;M=np.float32([[z,0,W*cx*(1-z)],[0,z,H*cy*(1-z)]]);return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def pair(f):
    pg=pageimg(f);r=rects(f);pk,ch=F['pick'],F['chat'];o=pg.copy()
    if f>=ch: # the chat rises over the gallery, the photo travels with it
        return warp(lastyear(f)*(1-.18*(1-ss(seg(f,ch,ch+5)))),r['old'],o,sh=.8)
    nx=ss(seg(f,pk,pk+9))
    if nx<1: q=list(r['now']);q[0]-=90*nx;o=warp(closer(today(f),ss(seg(f,F['pair'],F['pair']+18))),q,o,a=1-nx)
    if f>=F['pair']-1 and r['old'][0]<W: o=warp(closer(lastyear(f),1-ss(seg(f,pk+2,pk+14))),r['old'],o)
    sh=F['sheet']
    if f>=sh: # the share sheet is on the type layer; what is behind it steps back
        o=o*(1-.18*ss(seg(f,sh,sh+10)))
    return o
# ---------------------------------------------------------------- the visit
def scrimT(f,a,b,y=470,k=.42,col=(0.,0.,0.)):
    """quiet the top of the picture where the headline sits, like shade under an eave"""
    w=ss(seg(f,a,a+12))*(1-ss(seg(f,b,b+10)));return None if w<=0 else ((k*w*(1-ss_(np.clip((YY-y*.35)/(y*.95),0,1))))[...,None],np.float32(col))
SHADE=np.float32([.42,.365,.315])
def arrive(f):
    k=int(cl(f-F['plaque'],0,FIX['last']));p=cg('arrive','%05d'%k).copy();q=scrimT(f,F['L4a']-12,F['plaque']+FIX['tap']-13,540,.92);p0=F['plaque']
    if q: p=p*(1-q[0]*(1-SHADE))
    w=max(ss(seg(f,p0+a-2,p0+a+5))*(1-ss(seg(f,p0+b,p0+b+7))) for a,b in((FIX['lever']-9,FIX['open']+4),(FIX['spray']-10,FIX['tap']-25),(FIX['tap']-9,F['ac']-p0-10)))
    if w>0: p=p*(1-w*.62*(1-SHADE)*np.exp(-((YY-1446)/125)**2)[...,None]*np.clip((XX-90)/420,0,1)[...,None]*np.clip((W+60-XX)/200,0,1)[...,None])
    return p
@functools.lru_cache(maxsize=6)
def rgba(shot,name):
    p=f'{REN}/{shot}/{name}.png';im=imread(p,-1)
    if im is None: MISS.add(shot);return cg(shot,name),np.ones((H,W,1),np.float32)
    im=im.astype(np.float32)/(65535. if im.dtype==np.uint16 else 255.)
    if im.shape[1]!=W: im[:,:,:3]*=im[:,:,3:];im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1);im[:,:,:3]/=np.maximum(im[:,:,3:],1e-3)
    return im[:,:,:3][:,:,::-1].clip(0,1),im[:,:,3:]
SHOT=json.load(open(ROOT+'/comp/data/shots.json'));FIX=json.load(open(ROOT+'/comp/data/fix.json'));_pt=f'{REN}/house/points.json';PTS=json.load(open(_pt)) if os.path.exists(_pt) else {}
def at(n,k):
    c=[x for x in PTS if n in PTS[x]]
    if not c: return W/2,H/2
    q=PTS[str(min(c,key=lambda x:abs(int(x)-k)) if str(k) not in PTS else k)][n];return q[0]*W,q[1]*H
def houseraw(k):
    c,a=rgba('house','%05d'%int(cl(k,0,221)));d=1-ss(cl((k-100)/15))
    if a.min()<.999: g=np.exp(-((YY-1905)/60)**2)[...,None]*.10;bg=CREAM*(1-g)*max(.02,d);return c*a+bg*(1-a)
    return c
WALLK=(155,158)      # the camera slips through the party wall: the dark inside it is bridged, not shown
def house(f,pr=True):
    k=f-F['ac'];raw=houseraw(k) if not WALLK[0]<k<WALLK[1] else cv2.blur(cv2.addWeighted(houseraw(WALLK[0]).astype(np.float32),(WALLK[1]-k)/3,houseraw(WALLK[1]).astype(np.float32),(k-WALLK[0])/3,0),(261,1),borderType=cv2.BORDER_REFLECT);raw=raw if not 152<k<160 else raw/(1+np.maximum(raw-.40,0)*1.7);p=through(k,raw).copy();q=scrimT(f,F['ac']+6,F['ac']+92,560,.88)
    if q: p=p*(1-q[0])+CREAM*q[0]
    li=max(ss(seg(k,107,111))*(1-ss(seg(k,119,125))),.36*ss(seg(k,107,125)))
    if li>0: p=1-(1-np.clip(p,0,1))**(1+.95*li)      # eyes get used to the dark while the torch finds its place
    for n,t in SHOT.items():      # taking the picture: no strobe. The torch leans in a little, the frame blinks
        e={0:.55,1:1.,2:.6,3:.25}.get(k-t,0)
        if e: x,y=at(n,k);p=p*(1+e*.26*np.exp(-(((XX-x)/420)**2+((YY-y)/420)**2))[...,None])
    return prints(np.clip(p,0,1),f) if pr else np.clip(p,0,1)
def through(k,p):
    """tap to living room is one move upward: what is still below the slab stays the wall and ceiling the camera has just left"""
    if k>7: return p
    ys=(.08,.14,.21,.30,.40,.53,.70,.915)[k]*H;d=min(.085*(k+1)+.012*k*k,1.2)*H;a=cg('arrive','%05d'%FIX['last']);b=cv2.warpAffine(np.asarray(a),np.float32([[1,0,0],[0,1,d]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if d>4: n=int(d)+2;t=b[:n].copy();b[:n]=cv2.GaussianBlur(t.mean(1,keepdims=True).repeat(W,1),(0,0),9)*.6+cv2.GaussianBlur(t,(0,0),40)*.4
    m=ss_(np.clip((YY-ys-.004*H)/(.050*H),0,1))[...,None];return p*(1-m)+b*m
@functools.lru_cache(maxsize=8)
def shotcrop(n):
    k=SHOT[n];x,y=at(n,k);im=np.pad(houseraw(k),((400,400),(400,400),(0,0)),mode='edge');r=150;X,Y=int(x)+400,int(y)+400;o=im[Y-r:Y+r,X-r:X+r];return np.clip(o*1.22,0,1)
ROW=['valve','trap','safety','hot'];SLOT=lambda i:(W-150-190-i*214,1392)
@functools.lru_cache(maxsize=1)
def acshot(): return np.clip(houseraw(50)[580:1220,116:756],0,1)
@functools.lru_cache(maxsize=1)
def endshot(): return endplate(F['end'])
def sq(im):
    h,w=im.shape[:2];s=min(h,w);y=int((h-s)*.5);x=(w-s)//2;return im[y:y+s,x:x+s]
def frameprint(o,im,x,y,w,b=9.,a=1.,sh=1.,r=5): p=np.ones((int(round(w+2*b)),)*2+(3,),np.float32)*.97;q=cv2.resize(im,(int(round(w)),)*2,interpolation=cv2.INTER_AREA);B=int(round(b));p[B:B+q.shape[0],B:B+q.shape[1]]=q;return place(o,p,x-b,y-b,r,sh=sh,a=a)
def printpos(n,f):
    """where print n is on frame f: x, y, width, border, shadow"""
    i=ROW.index(n);t=f-F['ac']-SHOT[n];x,y=at(n,SHOT[n]);e=io(seg(t,1,12),2.2);w=lerp(300,190,e);sx,sy=SLOT(i);return t,lerp(x-150,sx,e),lerp(y-150,sy,e)-46*math.sin(math.pi*e),w,lerp(3,9,e),e
def prints(o,f):
    """each picture leaves a print in the tray; the tray becomes the report"""
    for n in ROW:
        t,X,Y,w,b,e=printpos(n,f)
        if t>=1: o=frameprint(o,shotcrop(n),X,Y,w,b,sh=e)
    return o
TILE=[None,None,'trap','safety']
def report(f):
    """the prints fly into the album the company sends back"""
    a=F['report'];r=rects(f);rep=r['rep'];pg=pageimg(f);e=1-(1+13*max(0,(f-a)/FPS))*math.exp(-13*max(0,(f-a)/FPS));base=house(f,False) if f<a+14 else pg;y0=int(round((1-e)*H));o=base.copy()
    if y0<H: o=slidein(base,pg,1-e)
    dy=(1-e)*0
    for i,(n,im) in enumerate((('tap',endshot),('ac',acshot))):      # the two the torch did not take
        q=ss(seg(f,a+8+i*3,a+17+i*3))
        if q>0: x,y,w,h,rr=rep[i];y+=(1-e)*H;z=lerp(.84,1,out3(q));o=warp(sq(im()),[x+w*(1-z)/2,y+h*(1-z)/2,w*z,h*z,rr],o,a=q)
    order=[('hot',5),('safety',2),('trap',4),('valve',3)]
    for n,ti in order:
        i=ROW.index(n);q=io(seg(f,a+1+i*1.6,a+15+i*1.6),2.4);_,sx,sy,w0,b0,_=printpos(n,f);x,y,w,h,rr=rep[ti];y+=(1-e)*H;X,Y=lerp(sx,x,q),lerp(sy,y,q)      # straight to a place on the card that is still rising
        if q<1: b=lerp(b0,0,q);o=frameprint(o,shotcrop(n),X,Y,lerp(w0,w,q),max(b,0),sh=1-q*.6,r=lerp(5,rr,q))
        else: o=warp(shotcrop(n),[x,y,w,h,rr],o)
    return o
def slidein(base,pg,off):
    """the page image already carries its own offset; whatever it does not cover yet is the picture behind"""
    y=off*H;m=np.clip(YY-y+.5,0,1);r=46*off
    if r>1: X=np.maximum(np.abs(XX+.5-W/2)-(W/2-r),0);Y=np.maximum(y+r-YY,0);m=m*np.where((X>0)&(Y>0),np.clip(r+.5-np.hypot(X,Y),0,1),1)
    m=m[...,None];return base*(1-.35*(1-off))*(1-m)+pg*m
# ---------------------------------------------------------------- the end
def loop(tag,k,st=16,n=128):
    q=(k%n)/st;i=int(q);u=ss(q-i);a,b=(i*st)%n,((i+1)*st)%n;A=cg('end','%s%03d'%(tag,a));B=cg('end','%s%03d'%(tag,b));return A,B,u
CR=F['card']-14
@functools.lru_cache(maxsize=1)
def signs(): return json.load(open(REN+'/end/sign.json'))
def endplate(f):
    k=f-F['end'];c=f-CR
    if c<0: A,B,u=loop('a',k);im=A*(1-u)+B*u;return calm(im,930)
    if c<30: im=cg('end','c%03d'%c);w=ss5((c)/29);g=signs()['c%03d'%c];return enamel(sign(calm(im,930,w),im,g['sign']),g['plate'])
    A,B,u=loop('b',c-30);h=c-HANG
    if h<30:
        A=paste(A,'end','n%03d'%int(((c-30)//16*16)%128),crop=endcrop());B=paste(B,'end','n%03d'%int((((c-30)//16+1)*16)%128),crop=endcrop());im=A*(1-u)+B*u
        if h>=0 and have('end','d%03d'%h): im=paste(im,'end','d%03d'%h,crop=endcrop())
    else: im=A*(1-u)+B*u
    n_=max(1,N-1-(CR+30));t=cl((f-CR-30)/n_);z=1+.018*(t-(1-math.exp(-6*t))/6)*1.2;g=signs()['b000'];o=enamel(enamel(sign(calm(im,930,1.),im,g['sign']),g['plate']),SMALL,ss(seg(h,20,34)))
    return cv2.warpAffine(o,np.float32([[z,0,W*.5*(1-z)],[0,z,H*.16*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).clip(0,1)      # the hold breathes
HANG=36;SMALL=[[.297,.468],[.705,.468],[.705,.514],[.297,.514]]
def enamel(im,q,a=1.):
    """white enamel catches more light than the blue around it: only the lettering inside the plate is lifted, so the price is the brightest thing on the wall"""
    if a<=0: return im
    q=np.float32(q)*np.float32([W,H]);q=q.mean(0)+(q-q.mean(0))*np.float32([.968,.955])
    if q[:,1].max()<4: return im
    m=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(m,np.round(q).astype(np.int32),255);m=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),1.2)[...,None]
    l=im.mean(2,keepdims=True);return np.clip(im*(1+.27*a*m*ss_(np.clip((l-.30)/.34,0,1))),0,1)
def endcrop(): return json.load(open(REN+'/end/crop.json'))
def ss5(x): x=cl(x);return x*x*x*(x*(6*x-15)+10)
def calm(im,y0=930,w=0.):
    """the wall is the page here: keep its light and colour, quieten the grout where the type sits. w 0 = the silent shot, 1 = the offer"""
    small=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA);lo=cv2.resize(cv2.GaussianBlur(small,(0,0),9),(W,H),interpolation=cv2.INTER_CUBIC);soft=cv2.GaussianBlur(im,(0,0),1.6);y=np.arange(H,dtype=np.float32)
    mA=1-ss_(np.clip((y-800)/170,0,1));q=lo+(soft-lo)*.34;A=im+((1-(1-np.clip(q,0,1))**2.05)-im)*mA[:,None,None]
    if w<=0: return A
    # offer: the grout goes quiet between the plates and the tap; the light climbs from the counter and thins out behind the price
    mB=ss_(np.clip((y-975)/130,0,1))*(1-ss_(np.clip((y-1425)/115,0,1)));li=1.20+.62*ss_(np.clip((y-780)/330,0,1))*(1-.72*ss_(np.clip((y-1470)/330,0,1)));base=im+(lo+(soft-lo)*.24-im)*mB[:,None,None];B=1-(1-np.clip(base,0,1))**li[:,None,None]
    return A*(1-w)+B*w
@functools.lru_cache(maxsize=1)
def logo():
    im=imread(ROOT+'/brand/towering-logo-official-color.png',-1).astype(np.float32)/255;return im[230:770][:,:,[2,1,0]],im[230:770][:,:,3]
def sign(page,raw,q):
    """the enamel sign on the wall is rendered blank; the official logo file is laid on it untouched, only scaled and shaded by the light that falls on the plate"""
    q=np.float32(q)*np.float32([W,H])
    if q[2][1]<4: return page
    P_=700;pad=lambda z:cv2.copyMakeBorder(z,P_,0,0,0,cv2.BORDER_REPLICATE)
    m=np.zeros(((H+P_)*2,W*2),np.uint8);cv2.fillConvexPoly(m,np.round((q+np.float32([[0,P_]])+np.float32([[-2,-2],[2,-2],[2,2],[-2,2]]))*2).astype(np.int32),255);m=(cv2.GaussianBlur(cv2.resize(m,(W,H+P_),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(0,0),.8)[P_:])[...,None];lift=1-(1-np.clip(raw,0,1))**1.95;o=page*(1-m)+lift*m
    c,a=logo();h,w=a.shape;pw=np.linalg.norm(q[1]-q[0]);ph=np.linalg.norm(q[2]-q[1]);lw=pw*.86;lh=lw*h/w
    if lh>ph*.90: lh=ph*.90;lw=lh*w/h
    fx,fy=(1-lw/pw)/2,(1-lh/ph)/2;U=lambda s_,t_:q[0]*(1-s_)*(1-t_)+q[1]*s_*(1-t_)+q[2]*s_*t_+q[3]*(1-s_)*t_;dst=np.float32([U(fx,fy),U(1-fx,fy),U(1-fx,1-fy),U(fx,1-fy)]);k=lw/w;c2=cv2.resize(c*a[...,None],None,fx=k,fy=k,interpolation=cv2.INTER_AREA);a2=cv2.resize(a,(c2.shape[1],c2.shape[0]),interpolation=cv2.INTER_AREA);M=cv2.getPerspectiveTransform(np.float32([[0,0],[c2.shape[1],0],[c2.shape[1],c2.shape[0]],[0,c2.shape[0]]]),dst);C_=cv2.warpPerspective(c2,M,(W,H),flags=cv2.INTER_CUBIC);A_=cv2.warpPerspective(a2,M,(W,H),flags=cv2.INTER_CUBIC)[...,None].clip(0,1);return np.clip(o*(1-A_)+C_,0,1)
def picture(f):
    if f<F['m1']+14: return gallery(f)
    if f<F['push']: return memories(f)
    if f<F['neck']: return snap(np.clip(cg('push',C('push',f))*pushlum()[f],0,1),f)
    if f<F['pinch']: return paste(cg('neck','plate'),'neck',C('neck',f))
    if f<F['impact']: return cg('fall',C('pinch',f))
    if f<F['plink2']: return qdrop(settle(glass(f-F['impact']),f-F['impact']),f)
    if f<F['pull']: return glass2(f-F['plink2'])
    if f<F['pair']: return today(f)
    if f<F['chat']+16: return pair(f)
    if f<F['plaque']-3: return pageimg(f)
    if f<F['plaque']+3: u=ss(seg(f,F['plaque']-4,F['plaque']+2));return pageimg(min(f,F['plaque']+3))*(1-u)+arrive(max(f,F['plaque']))*u
    if f<F['ac']: return arrive(f)
    if f<F['report']-1: return house(f)
    if f<F['end']: return report(f)
    e=f-F['end']
    if e<13: # the first photo of the report is this one: it opens, and it is quiet
        g=1-(1+15*(e+1)/FPS)*math.exp(-15*(e+1)/FPS);r=rects(f)['rep'][0];q=[lerp(r[0],0,g),lerp(r[1],0,g),lerp(r[2],W,g),lerp(r[3],H,g),r[4]*(1-g)];im=endplate(f);cropy=lerp(1.,0.,g);full=im;s_=lerp(W/H,1,g);h=int(H*s_);y=(H-h)//2;return warp(full[y:y+h],q,report(F['end']-1)*(1-.55*g))
    return endplate(f)
@functools.lru_cache(maxsize=4)
def overlay(f):
    im=imread(f'{UIF}/{f:05d}.png',-1)
    if im is None: return None
    im=im.astype(np.float32)/255;v=0
    if f<F['m1']: v=(rects(min(f+1,F['m1']))['scroll']-rects(max(f-1,0))['scroll'])/2*.5
    if abs(v)>=2: pm=im.copy();pm[:,:,:3]*=pm[:,:,3:];pm=vblur(pm,v);pm[:,:,:3]/=np.maximum(pm[:,:,3:],1e-4);im=pm
    return im[:,:,:3][:,:,::-1],im[:,:,3:]
def burn(f):
    """the wall falls into shade while the words are on it, like a cloud passing: keeps white type readable on pale tiles"""
    k=ss(seg(f,F['L1']-10,F['L1']+4))*(1-ss(seg(f,F['pair']-4,F['pair']+6)))
    if k==0: return None
    return (1-.34*k*np.clip(1-np.maximum(YY-330,0)/430,0,1)**1.3)[...,None]
def vign(f):
    a=.10 if F['m1']+14<=f<F['pair'] else 0.
    if a==0: return None
    return (1-a*np.clip((((XX-W/2)/(W*.72))**2+((YY-H/2)/(H*.62))**2)-.45,0,1.2))[...,None]
def grain(f,sh):
    """fine, luma-weighted, new every frame; heavier in the phone photos, light on clean CGI, almost none on UI pages"""
    p=F['m1'];g=lerp(.004,.020,seg(f,p,p+14)) if f<F['push'] else lerp(.020,.0085,seg(f,F['push'],F['push']+24)) if f<F['pair'] else lerp(.0085,.003,seg(f,F['pair'],F['pair']+10)) if f<F['plaque'] else .0065 if f<F['pipes'] else .009 if f<F['report'] else .0035 if f<F['end'] else .006
    r=np.random.default_rng(10007*f+13);n=r.standard_normal((H,W)).astype(np.float32);n=.62*n+.9*cv2.GaussianBlur(n,(0,0),.9);return n[...,None]*g
def frame(f,ov=True):
    p=picture(f).astype(np.float32).copy();v=vign(f)
    if v is not None: p*=v
    b=burn(f)
    if b is not None: p=np.maximum(p,0)**(1+.25*(1-b))*b
    l=p.mean(2,keepdims=True);p=p+grain(f,0)*(.35+1.5*np.sqrt(np.clip(l,0,1))*(1-np.clip(l,0,1)*.62))
    if ov:
        o=overlay(f)
        if o is not None: c,a=o;p=p*(1-a)+c*a
    return np.clip(p,0,1)
if __name__=='__main__':
    out,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);st=int(sys.argv[4]) if len(sys.argv)>4 else 1;sc=float(sys.argv[5]) if len(sys.argv)>5 else 1;os.makedirs(out,exist_ok=True)
    for f in range(a,min(b,N-1)+1,st):
        im=frame(f)[:,:,::-1]
        if sc!=1: imwrite(f'{out}/{f:05d}.jpg',(cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)*255+.5).astype(np.uint8),[1,94])
        else: imwrite(f'{out}/{f:05d}.png',(im*65535+.5).astype(np.uint16),[16,1])
    print('done',a,b,'missing:',sorted(MISS),flush=True)
