"""One clock for picture and sound. voice_timing.json (made from the recorded voice) overrides the planned times."""
import json,os
from kit import ROOT
# name: (start, [(word, onset), ...], end) -- absolute seconds in the film
PLAN={
 'hook':(0.10,1.25,['هذي','يد','الباب'],0.0), }
T=dict(
 hook_a=0.15, hook_lose=1.35, hook_one=2.25, s2=3.40,
 dear=3.55, wash=4.70, s3=6.35,
 door=6.45, shoulder=7.35, push=7.75, open=8.15, close=9.00, faith=9.55, click=10.75, s4=11.15,
 ac=11.25, drip=11.95, pot=13.35, notdinner=13.95, s5=14.95,
 same=15.05, quarter=16.15, turn=16.35, over=17.45, clunk=17.62, said=18.10, up=18.75,
 heater=19.25, natural=20.75, s7=21.90, burst=21.95, s8=25.00,
 back=25.20, need=26.35, s9=28.30, ph1=28.45, ph2=28.90, ph3=29.35, sent=29.75, bell=30.55, s10=31.35,
 reach=31.45, aopen=32.45, awater=33.60, inhale=33.05, please=35.75, s11=36.75,
 send=37.00, promise=38.90, end=42.0)
_p=os.path.join(ROOT,'audio','voice_timing.json')
if os.path.exists(_p): T.update(json.load(open(_p)))
class K: pass
for k,v in T.items(): setattr(K,k,v)

def WD(n,default):
    """Absolute onset of every spoken word of a line."""
    return getattr(K,'w_'+n,default)
