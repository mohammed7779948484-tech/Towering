import sys, subprocess, numpy as np
sr=48000
for p in sys.argv[1:]:
    raw = subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,dtype=np.float32)
    w=int(0.02*sr); n=len(x)//w
    rms=np.sqrt((x[:n*w].reshape(n,w)**2).mean(1)); db=20*np.log10(rms+1e-9)
    thr=db.max()-40
    idx=np.where(db>thr)[0]
    # internal silences > 150ms
    sil=[]; run=0
    for i,v in enumerate(db>thr):
        if not v: run+=1
        else:
            if run*0.02>=0.15 and i-run>idx[0]: sil.append((round((i-run)*0.02,2),round(i*0.02,2)))
            run=0
    print(f"{p.split('/')[-1]:22s} dur={len(x)/sr:.2f} speech {idx[0]*0.02:.2f}-{(idx[-1]+1)*0.02:.2f} = {(idx[-1]+1-idx[0])*0.02:.2f}s  pauses={sil}")
