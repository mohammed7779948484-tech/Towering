import sys,subprocess,numpy as np
def load(p,sr=48000):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32)
def segs(x,sr=48000,th=-42,gap=.22,pad=.03):
    n=int(sr*.01); e=np.array([np.sqrt((x[i:i+n]**2).mean()+1e-12) for i in range(0,len(x)-n,n)]); on=20*np.log10(e/ e.max())>th
    out=[];s=None;last=0
    for i,o in enumerate(on):
        if o:
            if s is None: s=i
            last=i
        elif s is not None and (i-last)*.01>gap: out.append((s*.01-pad,last*.01+.01+pad)); s=None
    if s is not None: out.append((s*.01-pad,last*.01+.01+pad))
    return [(max(0,round(a,2)),round(b,2)) for a,b in out]
if __name__=='__main__':
    for p in sys.argv[1:]: print(p.split('/')[-1],segs(load(p)))
