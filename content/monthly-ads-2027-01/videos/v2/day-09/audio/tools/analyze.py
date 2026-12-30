import sys, subprocess, numpy as np
def load(p, sr=48000, ch=1):
    raw = subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1,ch)
for p in sys.argv[1:]:
    x = load(p)[:,0]; sr=48000
    peak = np.abs(x).max()+1e-12
    env = np.sqrt(np.convolve(x**2, np.ones(480)/480, 'same'))
    envdb = 20*np.log10(env/peak+1e-9)
    above = np.where(envdb > -30)[0]
    on = above[0]/sr if len(above) else -1; off = above[-1]/sr if len(above) else -1
    pk_t = np.argmax(np.abs(x))/sr
    X = np.abs(np.fft.rfft(x*np.hanning(len(x)))); f = np.fft.rfftfreq(len(x),1/sr)
    cent = (X*f).sum()/X.sum()
    # number of transients: peaks in env above -12 dB separated by 80ms
    pk = []
    e = envdb
    i=0
    while i < len(e):
        if e[i] > -12:
            j = i+np.argmax(e[i:i+int(0.08*sr)]); pk.append(round(j/sr,3)); i = j+int(0.08*sr)
        else: i+=1
    print(f"{p.split('/')[-1]:22s} len={len(x)/sr:.2f} peak={20*np.log10(peak):6.1f}dB on={on:.3f} off={off:.3f} peak_t={pk_t:.3f} centroid={cent:6.0f}Hz bursts={pk[:6]} tail_db={envdb[-int(0.05*sr):].mean():.1f}")
