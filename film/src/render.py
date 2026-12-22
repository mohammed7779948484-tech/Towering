"""Render the film in resumable segments.
  python src/render.py                 full film, 1080x1920, 60 fps
  python src/render.py --ending        only the offer (after changing PRICE), then re-join and re-mux
  python src/render.py --scale .5 --from 12 --to 18 --out out/test.mp4   a proof"""
import sys,os,subprocess,argparse,json,time
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import ROOT,W,H
from cues import K
FPS=60
def seg(a):
    f0,f1,sc,path,crf=a
    if os.path.exists(path): return path
    from draw import frame_at; import skia
    w,h=int(W*sc),int(H*sc); tmp=path+'.part.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{w}x{h}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium' if sc==1 else 'veryfast','-crf',str(crf),'-g','60','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',tmp],stdin=subprocess.PIPE)
    for f in range(f0,f1): p.stdin.write(frame_at(f/FPS,f,sc).makeImageSnapshot().tobytes() if False else frame_at(f/FPS,f,sc).makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,path); return path
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--scale',type=float,default=1); ap.add_argument('--from',dest='a',type=float,default=0); ap.add_argument('--to',dest='b',type=float,default=K.end); ap.add_argument('--out'); ap.add_argument('--ending',action='store_true'); ap.add_argument('--fresh',action='store_true'); ap.add_argument('--audio'); ap.add_argument('--crf',type=int,default=18)
    o=ap.parse_args(); d=os.path.join(ROOT,'out','segments' if o.scale==1 else f'proof_{o.scale}'); os.makedirs(d,exist_ok=True)
    n0,n1=round(o.a*FPS),round(o.b*FPS); cut=round(K.s11*FPS)-30; edges=[n0]
    while edges[-1]<n1:
        e=min(n1,(edges[-1]//120+1)*120)
        if edges[-1]<cut<e: e=cut
        edges.append(e)
    J=[(x,y,o.scale,os.path.join(d,f'{x:05d}_{y:05d}.mp4'),o.crf) for x,y in zip(edges,edges[1:])]
    for j in J:
        if (o.fresh or (o.ending and j[0]>=cut)) and os.path.exists(j[3]): os.remove(j[3])
    t=time.time()
    with ProcessPoolExecutor(4) as ex: P=list(ex.map(seg,sorted(J,key=lambda j:j[0])))
    P=[j[3] for j in J]; lst=os.path.join(d,'list.txt'); open(lst,'w').write(''.join(f"file '{p}'\n" for p in P))
    out=o.out or os.path.join(ROOT,'out','film.mp4'); au=o.audio or os.path.join(ROOT,'audio','mix.wav'); cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst]
    if os.path.exists(au): cmd+=['-ss',str(o.a),'-t',str(o.b-o.a),'-i',au,'-map','0:v','-map','1:a','-c:a','aac','-b:a','256k','-ar','48000']
    subprocess.check_call(cmd+['-c:v','copy','-movflags','+faststart',out]); print(out,f'{time.time()-t:.0f}s',n1-n0,'frames')
if __name__=='__main__': main()
