# executed inside build.py: report, coin, CTA and brand frame, all in the same living hall
def finale(sc,col,fin,d,S):
    cu={c['id']:(c['from'],c['to']) for c in A.TL['cuts']}; SCR=lambda p:os.path.join(A_DIR,'screens',p); PH=lambda n:os.path.join(A_DIR,'photos',n+'.jpg')
    # --- REPORT: phone on marble, photo cards land beside it in shutter rhythm
    a,b=cu['REPORT']; p=P.phone(fin,d,'phone_rep',P.screen_mat('scr_rep',SCR('report/rep_0001.jpg'),(round(F(b)-F(a))+2,round(F(a))),1.45)); baker(p,lambda t:T(-.032,-.03,ZT)@E(0,0,9),a,b,1); visible(p,[(a,b)])
    lay=[('fix_faucet',.062,.052,-13,H['shots'][0]),('fix_ac',.070,-.028,8,H['shots'][1]),('fix_heater',.050,-.108,-7,H['shots'][2])]
    for i,(n,x,y,r_,t0) in enumerate(lay):
        c=P.card(fin,d,'card'+str(i),PH(n)); 
        def m(t,x=x,y=y,r_=r_,t0=t0,i=i):
            u=clamp((t0-t)/.20); h=.16*u*u+.05*u; return T(x+.10*u,y-.16*u,ZT+.0012+.0011*i+h)@E(38*u,-14*u,r_+60*u+ring(t,t0,3,26,11))
        baker(c,m,a,b); visible(c,[(t0-.21,b)])
    simplecam(sc,'CAM_REPORT',[(a,(.060,-.420,.800),(.018,-.026,.420),50,None),(b,(.030,-.360,.790),(.018,-.026,.420),50,None)],a,b,3.2,[(h,.0016) for h in H['shots']])
    # --- COIN: "any extra riyal" — one riyal tries its luck on the marble
    a,b=cu['COIN']; c=P.coin(fin,d); RR,hh=c['R'],c['h']; t0,t1=H['coin'],H['coin_rest']; cx,cy=-.004,-.075
    def coin(t):
        if t<t0+.16: q=clamp((t0+.16-t)/.30); return T(cx+.03*q,cy-.02*q,ZT+RR+.17*q*q)@E(0,0,t*900)@E(90,0,0)
        s=clamp((t-t0-.16)/(t1-t0-.16)); tilt=90-ss(s**1.6)*89.0 if s<1 else 0.8*math.exp(-(t-t1)*30); tilt=max(tilt,0.02)
        spin=1500*(s-.42*s*s)*(t1-t0)/1.9 if s<1 else 1500*.58*(t1-t0)/1.9; prec=260*s+ (1700*s**5) if s<1 else 1960
        lift=RR*math.sin(R(tilt))+hh/2*math.cos(R(tilt)); w=.010*(1-s)
        return T(cx+w*math.cos(t*5),cy+w*math.sin(t*5),ZT+lift+.0002)@E(0,0,prec)@E(tilt,0,0)@E(0,0,spin*(1 if tilt<45 else 0))@(E(0,spin,0) if tilt>=45 else Matrix())
    # spin axis must stay continuous: use one formula (vertical spin while upright melts into precession)
    def coin2(t):
        if t<t0+.16: q=clamp((t0+.16-t)/.30); sp=-(t0+.16-t)*1500; lift=RR+.17*q*q; return T(cx+.03*q,cy-.02*q,ZT+lift)@E(0,0,sp)@E(90,0,0)
        u=t-t0-.16; D_=t1-t0-.16; s=clamp(u/D_); tilt=max(.03,90*(1-ss(s**1.45))) if s<1 else .03+.9*math.exp(-(t-t1)*26)*abs(math.cos((t-t1)*70))
        sp=1500*u-(430*u*u if s<1 else 0) if s<1 else 1500*D_-430*D_*D_; sp+=2600*max(0,s-.70)**2/.09*.35*D_
        lift=RR*math.sin(R(tilt))+hh/2*math.cos(R(tilt)); w=.012*(1-s)
        return T(cx+w*math.cos(u*4.2),cy+w*math.sin(u*4.2),ZT+lift+.0002)@E(0,0,sp)@E(tilt,0,0)@E(0,0,-sp*(1-math.sin(R(tilt))) )
    TF=T(0,0,0)
    baker(c,coin2,a,b,.25); visible(c,[(a,b)])
    pc=P.phone(fin,d,'phone_coin',P.screen_mat('scr_ok',SCR('approve.jpg'),None,1.7)); baker(pc,lambda t:T(.070,.045,ZT)@E(0,0,-16),a,b,1); visible(pc,[(a,b)])
    simplecam(sc,'CAM_COIN',[(a,(-.070,-.335,.500),(.004,-.050,.446),52,.285),(b,(-.040,-.292,.512),(.006,-.052,.436),52,.245)],a,b,2.2)
    # --- CTA: the photos fly into the chat; phone stands against the dallah
    a,b=cu['CTA']; hw,hh2=.0735,.156; PM=T(.0,.055,ZT+.0776)@E(82,0,0); base=PM@T(0,0,-.0041)
    p=P.phone(fin,d,'phone_cta',P.screen_mat('scr_cta',SCR('cta/cta_0001.jpg'),(round(F(b)-F(a))+2,round(F(a))),1.3)); rise=lambda t:1-ss(clamp((t-a+.10)/.40)); baker(p,lambda t:T(.02*rise(t),-.03*rise(t),.22*rise(t)**1.4)@base@E(-20*rise(t)+ring(t,a+.30,2.2,26,9),6*rise(t),-14*rise(t)),a,b); visible(p,[(a,b)])
    slots=[(-.0125,.0355),(-.0125,.0035),(-.0125,-.0285)]  # card centres on the glass (metres), matched in screens.html
    for i,(n,t0) in enumerate(zip(('bad_faucet','bad_handle','bad_hose'),H['sent'][:3])):
        c=P.card(fin,d,'send'+str(i),PH(n)); sx,sy=slots[i]; G=base@T(sx,sy,.0086)@Matrix.Scale(.50,4)
        def m(t,i=i,t0=t0,G=G):
            u=clamp((t-(t0-.40))/.40); st=T((-.075,.085,-.06)[i],-.27,ZT+.045)@E(48,(-20,26,-32)[i],(24,-30,38)[i]); la,qa,sa=st.decompose(); lb,qb,sb=G.decompose()
            if qa.dot(qb)<0: qb=-qb
            e=u*u*(3-2*u); q=qa.slerp(qb,min(1,e*1.12)); l=la.lerp(lb,e)+Vector((0,-.012,.034))*4*e*(1-e); return T(*l)@q.to_matrix().to_4x4()@Matrix.Scale(lerp(1.0,.50,ss(e)),4)
        baker(c,m,a,b); visible(c,[(t0-.41,t0+.035)])
    simplecam(sc,'CAM_CTA',[(a,(.055,-.525,.560),(.000,.055,.494),56,.585),(a+.9,(.014,-.495,.545),(.000,.055,.494),56,.555),(b,(-.006,-.470,.537),(.000,.055,.494),56,.53)],a,b,3.5)
    # --- END: tidy room, price on the wall, brand; then we go down to the one thing outside the list
    a,b=cu['END']; k=P.toycar(fin,d,'car_end',1.6); hx=H['horn']; tp=H['end_push']; VOA={v['id']:v['at'] for v in A.TL['vo']}; q0=VOA['c2']
    roll=lambda t:.060*ss((t-q0-.10)/.60)+.030*ss((t-hx+.05)/.35)
    def cm_(t):
        x=-.060+roll(t); return T(x,-.215,ZT+max(0,ring(t,hx,.006,34,8)))@E(ring(t,hx,2.5,34,8),ring(t,q0+.72,-2.0,20,7)+ring(t,hx,-2.6,30,8),-40)
    baker(k,cm_,a,b); visible(k,[(a,b)])
    for w in k['wheels']: bake_val(bpy.data.objects[w],'rotation_euler',lambda t:roll(t)/(.0135*1.6),F(a),F(b),index=1)
    simplecam(sc,'CAM_END',[(a,(.0,-3.75,1.36),(0,3.2,1.34),37,None),(tp,(.0,-3.58,1.36),(0,3.2,1.34),37,None),(tp+1.15,(.085,-1.235,.830),(-.005,-.215,.436),43,1.05),(b,(.060,-1.150,.800),(.005,-.215,.438),43,.97)],a,b,2.0)
