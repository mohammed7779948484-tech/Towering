"""Turn recorded takes into the film's clock.
audio/voice/takes.json: {"hook1": {"file": "x.mp3", "in": 0.0, "out": 1.2, "words": [0.0, .35, .6]}, ...}  (seconds inside the file; words = onset of each on-screen word)
Lines are laid end to end with the comic pauses below; every picture and sound cue is then derived from the voice.
Writes audio/voice/voice_track.wav and audio/voice_timing.json."""
import json, os, numpy as np, soundfile as sf, subprocess
from kit import ROOT
SR=48000; V=os.path.join(ROOT,'audio','voice')
RATE=1.09      # a touch brisker than recorded, pitch kept
def load(f):
    w=os.path.join(V,os.path.splitext(os.path.basename(f))[0]+f'.x{RATE}.wav')
    if not os.path.exists(w): subprocess.check_call(['ffmpeg','-v','error','-y','-i',os.path.join(V,f),'-ac','1','-ar',str(SR),'-af',f'atempo={RATE}',w])
    return sf.read(w)[0]
def build():
    T=json.load(open(os.path.join(V,'takes.json'))); K={}; tr=np.zeros(SR*60)
    for q in T.values(): q['in']/=RATE; q['out']/=RATE; q['words']=[x/RATE for x in q['words']]
    w=lambda n,i:T[n]['words'][i]-T[n]['in']
    def put(n,t):
        q=T[n]; pre,post=.03,.10; x=load(q['file'])[int((q['in']-pre)*SR):int((q['out']+post)*SR)].copy(); m=int(.02*SR); x[:m]*=np.linspace(0,1,m); x[-4*m:]*=np.linspace(1,0,4*m); a=int((t-pre)*SR); tr[a:a+len(x)]+=x*q.get('gain',1.)
        K['w_'+n]=[round(t+i-q['in'],4) for i in q['words']]; return t+q['out']-q['in']
    t=.46; K['rip']=.16; K['hook_a']=t; e=put('hook1',t); K['hook_lose']=e+.22; e=put('hook2',K['hook_lose']); K['hook_one']=K['w_hook2'][2]
    K['s2']=e+.18; K['dear']=K['s2']+.12; e=put('dear',K['dear']); K['wash']=e+.12; e=put('wash',K['wash']); K['s3']=e+.92
    K['door']=K['s3']+.06; e=put('door',K['door']); K['shoulder']=K['w_door'][2]; K['push']=e+.05; K['open']=K['push']+.28; K['close']=K['open']+.44; e=put('close',K['close']); K['faith']=K['w_close'][1]; K['click']=e+.68; K['s4']=K['click']+.24
    K['ac']=K['s4']+.05; e=put('ac',K['ac']); K['drip']=K['w_ac'][1]; K['pot']=max(e+.40,K['drip']+1.12); e=put('pot',K['pot']); K['notdinner']=K['w_pot'][1]; K['s5']=e+.40
    K['same']=K['s5']+.05; e=put('same',K['same']); K['quarter']=e+.14; e=put('quarter',K['quarter']); K['turn']=K['quarter']+.05; K['over']=max(e+.14,K['turn']+.85); K['clunk']=K['over']+.17; K['said']=K['clunk']+.66; e=put('said',K['said']); K['up']=e+.14
    K['heater']=K['up']+.52; e=put('heater',K['heater']); K['natural']=e+.30; e=put('natural',K['natural']); K['s7']=e+.30; K['burst']=K['s7']+.04; K['s8']=K['burst']+2.50
    K['back']=K['s8']+.16; e=put('back',K['back']); K['need']=e+.12; e=put('need',K['need']); K['s9']=e+.86; K['ph1']=K['s9']+.16; K['ph2']=K['ph1']+.44; K['ph3']=K['ph2']+.44; K['sent']=K['ph3']+.36; K['bell']=K['sent']+.74; K['s10']=K['bell']+.72
    K['reach']=K['s10']+.06; e=put('reach',K['reach']); K['aopen']=e-.30; K['awater']=K['aopen']+1.0; K['inhale']=K['aopen']+.60; K['please']=K['awater']+1.42; e=put('please',K['please']); K['s11']=e+.52
    K['send']=K['s11']+.62; e=put('send',K['send']); K['promise']=e+.22; e=put('promise',K['promise']); K['end']=round((e+1.30)*60)/60
    json.dump({k:(v if isinstance(v,list) else round(v,4)) for k,v in K.items()},open(os.path.join(ROOT,'audio','voice_timing.json'),'w'),indent=1); sf.write(os.path.join(V,'voice_track.wav'),tr[:int(K['end']*SR)].astype('f4'),SR); print('film length',K['end']); return K
if __name__=='__main__': build()
