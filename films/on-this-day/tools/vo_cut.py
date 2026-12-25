"""Cut the narrator's lines straight from his takes: A1 and A2 are the first session, A4 holds the report line. python tools/vo_cut.py
No time-stretch, no shortened pauses, no gates. In and out points were read from 20 ms level tables, so the first and last consonant of every line survive.
(The earlier edit sped the lines up, squeezed the pauses and started four of them inside their first consonant.)"""
import os,json,numpy as np,soundfile as sf
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));P=R+'/audio/vo/pick/';X={}
PRE=.05      # every file starts this long before the voice; mix.py takes it off again
#        take  first sound  last sound  fade in  fade out
L={'L1':('A1',.19,.82,.02,.07),'L2':('A1',2.04,5.14,.012,.09),'L3':('A1',6.32,8.44,.012,.09),
'L5':('A1',18.60,22.10,.012,.09),                                    # price and VAT in one breath, as he said it
'L4a':('A2',9.19,11.28,.012,.09),'L4b':('A2',11.76,14.48,.012,.06),'L4c':('A2',14.92,17.18,.012,.09),
'L5c':('A4',10.02,11.42,.012,.09),'L7a':('A1',27.89,28.24,.012,.09),'L7b':('A1',29.27,30.04,.045,.07),'L6':('A1',24.80,27.03,.012,.09)}
d={}
for k,(t,a,b,fi,fo) in L.items():
    if t not in X: X[t],SR=sf.read(P+t+'.wav')
    x=X[t][int((a-PRE)*SR):int((b+fo)*SR)].copy();n=int(fi*SR);m=int(fo*SR);x[:n]*=np.sin(np.linspace(0,np.pi/2,n))**2;x[-m:]*=np.cos(np.linspace(0,np.pi/2,m))**2
    sf.write(P+k+'.wav',x,SR,subtype='PCM_24');d[k]=round(b-a,3)
json.dump(d,open(P+'dur.json','w'));print(d)
