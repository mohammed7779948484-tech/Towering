"""Objective checks on the mix: voice margin, mono fold-down, small-speaker band, silences, sync of key hits. python3 tools/audio_check.py [wav]"""
import sys,json,numpy as np,soundfile as sf,pyloudnorm as pyln
from scipy import signal as sg
import os;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));T=json.load(open(R+'/comp/timeline.json'));D=json.load(open(R+'/audio/vo/pick/dur.json'))
x,sr=sf.read(sys.argv[1] if len(sys.argv)>1 else R+'/audio/mix.wav');st={k:sf.read(f'{R}/audio/stems/{k}.wav')[0] for k in('vo','music','ambience','water','phone','repair','ac','transitions','brand')}
rms=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9);S=lambda a,t0,t1:a[int(t0*sr):int(t1*sr)]
bp=sg.butter(3,(500,7000),'band',fs=sr,output='sos');ph=lambda a:sg.sosfilt(bp,a.mean(1))
oth=sum(v for k,v in st.items() if k!='vo')
print('integrated %.2f LUFS'%pyln.Meter(sr).integrated_loudness(x),'peak %.2f dBFS'%(20*np.log10(np.abs(x).max())),'clipped',int((np.abs(x)>=.999).sum()))
for k,d in D.items(): a,b=T[k],T[k]+d;print(f'{k:4s} voice {rms(S(st["vo"],a,b)):6.1f}  rest {rms(S(oth,a,b)):6.1f}  margin {rms(S(st["vo"],a,b))-rms(S(oth,a,b)):5.1f}  on phone speaker {rms(S(ph(st["vo"]),a,b))-rms(S(ph(oth),a,b)):5.1f}')
print('mono fold loss dB: '+' '.join(f'{k} {rms(v.mean(1))-rms(v):.1f}' for k,v in st.items()),'| mix %.1f'%(rms(x.mean(1))-rms(x)))
for n,a,b in(('silence after drop',T['impact']+.55,T['L1']-.05),('silence after للحين',T['L1']+D['L1']+.15,T['plink2']-.05),('listen',T['L7a']+D['L7a']+.0,T['L7b']),('end',T['L7b']+D['L7b']+.25,T['card']-.05)): print(n,'%.1f dB'%rms(S(x,a,b)))
def on(k,t,w=.12): v=np.abs(S(st[k],t-w,t+w)).max(1);j=v.argmax();return j/sr-w
for n,k,t in(('plink','water',T['impact']),('plink2','water',T['plink2']),('send','phone',T['send']),('doorbell','brand',T['plaque']+.075)): print(n,'peak offset %.0f ms'%(1000*on(k,t)))
m=np.abs(st['music']).max(1);print('music last sample before cut %.4f s'%(np.flatnonzero(m[:int(10*sr)]>1e-4)[-1]/sr))
