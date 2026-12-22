"""Turn recorded takes into the film's clock.
audio/voice/takes.json: {"hook1": {"file": "x.mp3", "in": 0.0, "out": 1.2, "words": [0.0, .35, .6]}, ...}  (seconds inside the file; words = onset of each on-screen word)
Lines are laid end to end with the comic pauses below; every picture and sound cue is then derived from the voice.
Writes audio/voice/voice_track.wav and audio/voice_timing.json."""
import json, os, numpy as np, soundfile as sf, subprocess
from kit import ROOT
SR=48000; V=os.path.join(ROOT,'audio','voice')
def load(f):
    w=os.path.join(V,os.path.splitext(os.path.basename(f))[0]+'.48k.wav')
    if not os.path.exists(w): subprocess.check_call(['ffmpeg','-v','error','-y','-i',os.path.join(V,f),'-ac','1','-ar',str(SR),w])
    return sf.read(w)[0]
def build():
    T=json.load(open(os.path.join(V,'takes.json'))); K={}; tr=np.zeros(SR*60)
    L=lambda n:T[n]['out']-T[n]['in']; w=lambda n,i:T[n]['words'][i]-T[n]['in']
    def put(n,t):
        q=T[n]; x=load(q['file'])[int(q['in']*SR):int(q['out']*SR)].copy(); m=int(.012*SR); x[:m]*=np.linspace(0,1,m); x[-m:]*=np.linspace(1,0,m); a=int(t*SR); tr[a:a+len(x)]+=x*q.get('gain',1.); return t+L(n)
    t=.12; K['hook_a']=t+w('hook1',1)-.25; e=put('hook1',t); K['hook_lose']=e+.22; e=put('hook2',K['hook_lose']); K['hook_one']=K['hook_lose']+w('hook2',2)
    K['s2']=e+.30; K['dear']=K['s2']+.30; e=put('dear',K['dear']); K['wash']=e+.16; e=put('wash',K['wash']); K['s3']=e+.42
    K['door']=K['s3']+.10; e=put('door',K['door']); K['shoulder']=K['door']+w('door',2); K['push']=e+.12; K['open']=K['push']+.40; K['close']=K['open']+.72; e=put('close',K['close']); K['faith']=K['close']+w('close',1); K['click']=e+.80; K['s4']=K['click']+.32
    K['ac']=K['s4']+.08; e=put('ac',K['ac']); K['drip']=K['ac']+w('ac',1); K['pot']=max(e+.62,K['drip']+1.35); e=put('pot',K['pot']); K['notdinner']=K['pot']+w('pot',1); K['s5']=e+.55
    K['same']=K['s5']+.08; e=put('same',K['same']); K['quarter']=e+.22; e=put('quarter',K['quarter']); K['turn']=K['quarter']+.10; K['over']=max(e+.30,K['turn']+.95); K['clunk']=K['over']+.17; K['said']=K['clunk']+.62; e=put('said',K['said']); K['up']=e+.18
    K['heater']=K['up']+.55; e=put('heater',K['heater']); K['natural']=e+.38; e=put('natural',K['natural']); K['s7']=e+.42; K['burst']=K['s7']+.04; K['s8']=K['burst']+2.95
    K['back']=K['s8']+.22; e=put('back',K['back']); K['need']=e+.16; e=put('need',K['need']); K['s9']=e+1.0; K['ph1']=K['s9']+.14; K['ph2']=K['ph1']+.42; K['ph3']=K['ph2']+.42; K['sent']=K['ph3']+.38; K['bell']=K['sent']+.78; K['s10']=K['bell']+.86
    K['reach']=K['s10']+.10; e=put('reach',K['reach']); K['aopen']=e-.12; K['awater']=K['aopen']+1.10; K['inhale']=K['aopen']+.62; K['please']=K['awater']+1.95; e=put('please',K['please']); K['s11']=e+.62
    K['send']=K['s11']+.34; e=put('send',K['send']); K['price']=e-.10; K['promise']=e+.42; e=put('promise',K['promise']); K['end']=round((e+1.75)*60)/60
    json.dump({k:round(v,4) for k,v in K.items()},open(os.path.join(ROOT,'audio','voice_timing.json'),'w'),indent=1); sf.write(os.path.join(V,'voice_track.wav'),tr[:int(K['end']*SR)].astype('f4'),SR); print('film length',K['end']); return K
if __name__=='__main__': build()
