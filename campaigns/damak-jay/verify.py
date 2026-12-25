"""Objective checks on a finished MP4. python verify.py film.mp4 --size 1080x1920 [--reference preview.mp4]"""
import argparse, json, os, subprocess, sys, re
import numpy as np
R=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(os.path.join(R,'timeline.json'),encoding='utf8')); FF=os.environ.get('FFMPEG','ffmpeg'); FP=os.environ.get('FFPROBE','ffprobe')
a=argparse.ArgumentParser(); a.add_argument('film'); a.add_argument('--size',default='1080x1920'); a.add_argument('--reference'); o=a.parse_args(); W,H=map(int,o.size.split('x')); N=round(T['duration']*T['fps']); bad=[];info=[]
def ck(n,ok,v): (info if ok else bad).append(f'{n}: {v}'); print(('  OK  ' if ok else ' FAIL ')+n+': '+str(v))
p=json.loads(subprocess.run([FP,'-v','error','-count_packets','-show_streams','-show_format','-of','json',o.film],capture_output=True,text=True,check=True).stdout); v=next(s for s in p['streams'] if s['codec_type']=='video'); u=next((s for s in p['streams'] if s['codec_type']=='audio'),None)
ck('size',(v['width'],v['height'])==(W,H),f"{v['width']}x{v['height']}"); ck('codec',v['codec_name']=='h264' and v['pix_fmt']=='yuv420p',f"{v['codec_name']} {v.get('profile')} {v['pix_fmt']}"); ck('frame rate',v['r_frame_rate']==f"{T['fps']}/1" and v['avg_frame_rate']==v['r_frame_rate'],v['avg_frame_rate']); ck('frame count',int(v['nb_read_packets'])==N,f"{v['nb_read_packets']} (expected {N})"); ck('audio',bool(u) and u['codec_name']=='aac' and u['sample_rate']=='48000' and u['channels']==2,u and f"{u['codec_name']} {u['sample_rate']} Hz {u['channels']}ch"); ck('duration',abs(float(p['format']['duration'])-T['duration'])<.05,p['format']['duration'])
def thumbs(f,w=54,h=96): b=subprocess.run([FF,'-v','error','-i',f,'-vf',f'scale={w}:{h}:flags=area,format=gray','-f','rawvideo','-'],capture_output=True,check=True).stdout; return np.frombuffer(b,np.uint8).reshape(-1,h,w).astype(np.float32)
x=thumbs(o.film); ck('decoded frames',len(x)==N,len(x)); m=x.mean((1,2)); d=np.abs(np.diff(x,axis=0)).mean((1,2)); ck('no blank frames',bool((x.std((1,2))>4).all()),f'min contrast {x.std((1,2)).min():.1f}, mean luma {m.min():.0f}-{m.max():.0f}')
dup=np.where(d<.02)[0]; runs=[]; 
for i in dup:
    if runs and i==runs[-1][1]+1: runs[-1][1]=i
    else: runs.append([i,i])
ck('no frozen runs',not [r for r in runs if r[1]-r[0]>=4],[(int(r[0]),int(r[1])) for r in runs if r[1]-r[0]>=2] or 'none')
fl=np.abs(m[2:]-2*m[1:-1]+m[:-2]); cuts={round(c['from']*T['fps']) for c in T['cuts']}; hits=set()
for k,t in T['hit'].items():
    for q in (t if isinstance(t,list) else [t]): hits|=set(range(int(q*T['fps'])-4,int(q*T['fps'])+9))
odd=[int(i+1) for i in np.where(fl>9)[0] if not any(abs(i+1-c)<=1 for c in cuts) and (i+1) not in hits]; ck('no exposure flicker outside hits and cuts',len(odd)==0,odd[:12] or 'none')
if o.reference and os.path.exists(o.reference):
    y=thumbs(o.reference); n=min(len(x),len(y)); e=np.abs(x[:n]-y[:n]).mean((1,2)); w=np.argsort(-e)[:5]; ck('same picture as the approved preview',e.mean()<6 and e.max()<26,f'mean diff {e.mean():.2f}, worst frames {[(int(i),round(float(e[i]),1)) for i in w]}')
r=subprocess.run([FF,'-hide_banner','-nostats','-i',o.film,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]); TP=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1]); ck('loudness',-16<I<-12.5,f'{I} LUFS'); ck('true peak',TP<=-.8,f'{TP} dBTP')
print('\nRESULT:', 'PASS' if not bad else f'{len(bad)} item(s) to look at'); sys.exit(0 if not bad else 2)
