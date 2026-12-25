"""Finish: frames + type layer + grade + audio -> MP4.
python comp.py --frames frames/preview --type overlay/out --out renders/preview.mp4 --size 540x960 [--step 2] [--crf 18] [--nogrs]"""
import argparse, os, subprocess, json, sys, glob
R=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(os.path.join(R,'timeline.json'),encoding='utf8')); FF=os.environ.get('FFMPEG','ffmpeg')
a=argparse.ArgumentParser(); a.add_argument('--frames',required=True); a.add_argument('--type',default=os.path.join(R,'overlay','type')); a.add_argument('--out',required=True); a.add_argument('--size',default='1080x1920'); a.add_argument('--step',type=int,default=1); a.add_argument('--crf',default='16'); a.add_argument('--preset',default='slow'); a.add_argument('--grain',type=float,default=5); a.add_argument('--encoder',default='libx264'); a.add_argument('--audio',default=os.path.join(R,'audio','master.wav')); o=a.parse_args()
w,h=map(int,o.size.split('x')); fps=T['fps']; N=round(T['duration']*fps); miss=[f for f in range(0,N,o.step) if not os.path.exists(os.path.join(o.frames,f'f{f:05d}.png'))]
if miss: sys.exit(f'{len(miss)} frames missing in {o.frames}, first {miss[:8]} - run the renderer again, it resumes')
lst=os.path.join(o.frames,'_list.txt'); open(lst,'w').write(''.join(f"file 'f{f:05d}.png'\nduration {o.step/fps:.9f}\n" for f in range(0,N,o.step)))
k=w/1080; Z=T['hit']['freeze']; FO=T['hit']['focus']   # stopped time drains the colour for a moment, the price brings it back
# bloom from highlights only, gentle S-curve with warm highlights / cool navy shadows, vignette, fine temporal grain that sits UNDER the type
g=(f"[0:v]scale={w}:{h}:flags=lanczos,format=gbrpf32le,split=3[a][b][c];[b]colorlevels=rimin=0.70:gimin=0.70:bimin=0.70,format=gbrp16le,format=gbrpf32le,gblur=sigma={26*k:.2f}[b1];[c]colorlevels=rimin=0.86:gimin=0.86:bimin=0.86,format=gbrp16le,format=gbrpf32le,gblur=sigma={7*k:.2f},colorchannelmixer=1:0:0:0:0:.72:0:0:0:0:.48[c1];"
   f"[a][b1]blend=all_mode=screen:all_opacity=0.20[d];[d][c1]blend=all_mode=screen:all_opacity=0.16,format=gbrp16le[e];"
   f"[e]curves=master='0/0 0.20/0.172 0.5/0.505 0.80/0.835 1/1':r='0/0 0.5/0.506 1/1':b='0/0.012 0.5/0.492 1/0.975',eq=saturation='1.07-0.26*clip((t-{Z})/0.10,0,1)*clip(({FO}-t)/1.4,0,1)':brightness='0.085*between(t,{Z},{Z}+0.22)*(1-(t-{Z})/0.22)':eval=frame,vignette=a=0.30:mode=forward,noise=alls={o.grain}:allf=t+u,format=gbrp[v0];")
rj=os.path.join(o.type,'runs.json'); has=os.path.exists(rj); cmd=[FF,'-y','-v','error','-stats','-f','concat','-safe','0','-i',lst]
if has:  # expand the run list into exact per-frame links, so type and picture can never drift
    import shutil
    seq=os.path.join(os.path.dirname(os.path.abspath(o.out)),'_type'); shutil.rmtree(seq,ignore_errors=True); os.makedirs(seq); i=0
    for n,c in json.load(open(rj)):
        for _ in range(c):
            q=os.path.join(seq,f't{i:05d}.png'); i+=1
            try: os.link(os.path.join(o.type,n),q)
            except OSError: shutil.copyfile(os.path.join(o.type,n),q)
    assert i>=N,(i,N); cmd+=['-framerate',str(fps),'-start_number','0','-i',os.path.join(seq,'t%05d.png')]
    g+=f"[v0]fps={fps}[v1];[1:v]scale={w}:{h}:flags=lanczos,format=gbrap[t];[v1][t]overlay=format=gbrp:eof_action=pass,format=yuv420p[v]"
else: g+=f"[v0]fps={fps},format=yuv420p[v]"
os.makedirs(os.path.dirname(os.path.abspath(o.out)),exist_ok=True); enc=['-c:v',o.encoder]+(['-crf',o.crf,'-preset',o.preset,'-profile:v','high','-x264-params','aq-mode=3:deblock=-1,-1'] if o.encoder=='libx264' else ['-cq',o.crf,'-preset','p7','-rc','vbr','-b:v','0','-profile:v','high'])
cmd+=['-i',o.audio,'-filter_complex',g,'-map','[v]','-map',f'{2 if has else 1}:a',*enc,'-r',str(fps),'-g',str(fps*2),'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-t',str(T['duration']),o.out]
subprocess.run(cmd,check=True)
if has: shutil.rmtree(seq,ignore_errors=True)
print('\nwrote',o.out,round(os.path.getsize(o.out)/1e6,1),'MB; type layer:',has)
