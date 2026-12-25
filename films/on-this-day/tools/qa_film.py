"""Decode the delivered MP4 and check every frame. python3 tools/qa_film.py FILE [sheets_dir]
Flags: near-black, frozen/duplicate, exposure jumps, motion jumps, flicker, frame count and timing. Intended events come from the timeline."""
import sys,json,subprocess,os,numpy as np,cv2
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));T=json.load(open(R+'/comp/timeline.json'));fi={k:int(np.floor(v*30+.5)) for k,v in T.items() if k not in('fps','dur')}
f=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else None;W,H=1080,1920
P=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',f]));v=[s for s in P['streams'] if s['codec_type']=='video'][0];a=[s for s in P['streams'] if s['codec_type']=='audio']
pts=[float(x) for x in subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=pts_time','-of','csv=p=0',f]).decode().replace(',','').split()]
W,H=v['width'],v['height'];p=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,bufsize=W*H*3*2)
L=[];D=[];Hi=[];Lo=[];Tl=[];pr=None;i=0;sheet=[];C=12;tw=164;th=int(tw*H/W);per=C*7
if out: os.makedirs(out,exist_ok=True)
def flush():
    global sheet
    if not sheet or not out: return
    rows=[];n0=sheet[0][0];im=[s[1] for s in sheet]
    while len(im)%C: im.append(np.zeros_like(im[0]))
    cv2.imwrite(f'{out}/sheet_{n0:04d}-{sheet[-1][0]:04d}.jpg',np.concatenate([np.concatenate(im[r:r+C],1) for r in range(0,len(im),C)],0),[1,88]);sheet=[]
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    x=np.frombuffer(b,np.uint8).reshape(H,W,3);s=cv2.resize(x,(270,480),interpolation=cv2.INTER_AREA);g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY).astype(np.float32);L.append(g.mean());Hi.append((g>250).mean());Lo.append((g<8).mean());D.append(0 if pr is None else np.abs(g-pr).mean());Tl.append(np.array([c.mean() for r in np.array_split(g,8) for c in np.array_split(r,5,axis=1)]));pr=g
    if out:
        t=cv2.resize(x,(tw-4,th-4),interpolation=cv2.INTER_AREA);t=cv2.copyMakeBorder(t,2,2,2,2,cv2.BORDER_CONSTANT);cv2.putText(t,str(i),(5,15),0,.45,(0,0,0),3,cv2.LINE_AA);cv2.putText(t,str(i),(5,15),0,.45,(255,255,255),1,cv2.LINE_AA);sheet.append((i,t))
        if len(sheet)==per: flush()
    i+=1
flush();L,D,Tl=np.array(L),np.array(D),np.array(Tl);n=len(L)
cuts=sorted(set(fi[k] for k in('m1','m2','m3','tap','push','pinch','impact','pull','pair','pick','sheet','chat','send','offer','plaque','ac','pipes','report','end','card')));near=lambda q,w=6:any(abs(q-c)<=w for c in cuts)
dt=np.diff(pts);res=dict(file=os.path.basename(f),size=[W,H],codec=v['codec_name'],profile=v.get('profile'),pix_fmt=v['pix_fmt'],fps=v['r_frame_rate'],frames=n,duration=float(P['format']['duration']),bitrate_mbps=round(int(P['format']['bit_rate'])/1e6,2),audio=[dict(codec=s['codec_name'],rate=s['sample_rate'],ch=s['channels']) for s in a],colour=[v.get('color_primaries'),v.get('color_transfer'),v.get('color_space'),v.get('color_range')])
res['timing_ok']=bool(np.allclose(dt,1/30,atol=2e-4));res['near_black']=[int(q) for q in np.flatnonzero(L<6)]
still=np.flatnonzero(D[1:]<.012)+1;res['identical_to_previous']=[int(q) for q in still]
res['exposure_jumps']=[[int(q),round(float(L[q]-L[q-1]),1)] for q in range(1,n) if abs(L[q]-L[q-1])>7]
med=np.array([np.median(D[max(0,q-4):q+5]) for q in range(n)]);res['motion_spikes']=[[int(q),round(float(D[q]),1)] for q in range(1,n) if D[q]>6*med[q]+3]
d2=Tl[2:]-2*Tl[1:-1]+Tl[:-2];fl=[int(q+1) for q in range(len(d2)) if (np.abs(d2[q])>5).sum()>=3 and not near(q+1,3)];res['flicker_suspects']=fl
print(json.dumps(res,ensure_ascii=False,indent=1));json.dump(res,open(R+'/qa/'+os.path.basename(f)+'.qa.json','w'),indent=1)
