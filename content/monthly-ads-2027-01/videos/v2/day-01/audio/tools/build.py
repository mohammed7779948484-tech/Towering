import subprocess, json, re, numpy as np, os
SR=48000
os.makedirs('sfx', exist_ok=True)
def load(p, ch=2):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,dtype=np.float32).reshape(-1,ch).copy()
def save(p, x):
    x=np.asarray(x,dtype=np.float32); ch=1 if x.ndim==1 else x.shape[1]
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac',str(ch),'-i','-','-c:a','pcm_s24le',p],input=x.tobytes(),check=True)
def lufs(p):
    out=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    s=out[out.rfind('Summary'):]
    I=float(re.search(r'I:\s+(-?[\d.]+) LUFS',s).group(1)); tp=float(re.search(r'Peak:\s+(-?[\d.]+|-inf) dBFS',s).group(1))
    return I,tp
def fade(x,fi,fo):
    x=x.copy(); n=len(x); a=int(fi*SR); b=int(fo*SR)
    if a: x[:a]*=np.linspace(0,1,a)[:,None] if x.ndim>1 else np.linspace(0,1,a)
    if b: x[n-b:]*=np.linspace(1,0,b)[:,None] if x.ndim>1 else np.linspace(1,0,b)
    return x
db=lambda g: 10**(g/20)

script={1:"آخر يوم بالسنة… وللحين الحنفية اللي قلت عنها بعدين تنقّط؟",
2:"زيارة وحدة تخلّص لك قائمة بعدين: ثلاث إصلاحات صغيرة، وغسيل لين أربع مكيفات، وفحص للسباكة والسخان.",
3:"قبل نجيك نأكد لك وش ينصلح، والقطع بموافقتك المكتوبة.",
4:"صوّرها وأرسلها لنا واتساب."}
# independent Scribe transcription (word, start, end) of the chosen takes, in file time
asr={1:[["آخر",0.12,0.46],["يوم",0.52,0.74],["بالسنة.",0.78,1.26],["وللحين",1.86,2.52],["الحنفية",2.66,3.22],["اللي",3.24,3.38],["قلت",3.4,3.62],["عنها",3.66,4.04],["بعدين",4.18,4.52],["تنقط",4.56,5.08]],
2:[["زيارة",0.18,0.54],["وحدة",0.58,0.94],["تخلص",1.18,1.52],["لك",1.56,1.74],["قائمة",1.78,2.12],["بعدين.",2.16,2.6],["ثلاث",2.98,3.24],["إصلاحات",3.28,3.78],["صغيرة",3.86,4.28],["وغسيل",4.54,5.06],["لين",5.12,5.38],["أربع",5.44,5.72],["مكيفات",5.76,6.5],["وفحص",6.68,7.08],["للسباكة",7.14,7.7],["والسخان",7.74,8.3]],
3:[["قبل",0.1,0.34],["نجيك",0.38,0.8],["نأكد",0.88,1.3],["لك",1.34,1.48],["وش",1.58,1.66],["ينصلح",1.72,2.14],["والقطع",2.54,3.1],["بموافقتك",3.14,3.84],["المكتوبة.",3.86,4.44]],
4:[["صورها",0.1,0.74],["وأرسلها",0.82,1.38],["لنا",1.42,1.64],["WhatsApp",1.68,2.18]]}
takes={1:('raw/L1_b_L4XWiifj.mp3','L4XWiifjIOK2m8YLCnXt',0.02,5.14),
       2:('raw/L2_b_lvGxz74f.mp3','lvGxz74fBYGizyNXFzgV',0.10,8.32),
       3:('raw/L3_b_WNNeS8PS.mp3','WNNeS8PSrFCz8C3THZOu',0.02,4.48),
       4:('raw/L4_b_8W9neiaN.mp3','8W9neiaNIRQhmSuRCKSg',0.02,2.18)}
GAP={2:0.45,3:0.40,4:0.50}
FILM=25.0
N=int(FILM*SR)

# ---- VO
vo=np.zeros(N,dtype=np.float32); lines=[]; words=[]; prev_end=None
for L in (1,2,3,4):
    p,gid,s0,s1=takes[L]; x=load(p,1)[:,0]
    a=max(0,int((s0-0.03)*SR)); b=min(len(x),int((s1+0.15)*SR)); seg=fade(x[a:b],0.01,0.06)
    if L==1: off=0.25-asr[1][0][1]          # first word at 0.25 s
    else: off=prev_end+GAP[L]-s0
    st=int(round((off+a/SR)*SR)); vo[st:st+len(seg)]+=seg
    sw=script[L].split()
    assert len(sw)==len(asr[L]), (L,len(sw),len(asr[L]))
    ws=[{"text":w,"asr":r[0],"start":round(off+r[1],3),"end":round(off+r[2],3)} for w,r in zip(sw,asr[L])]
    words+= [dict(w,line=L) for w in ws]
    lines.append({"line":L,"text":script[L],"take_generation_id":gid,"source_file":p,"file_offset_s":round(off,3),
                  "speech_start":round(off+s0,3),"speech_end":round(off+s1,3),"first_word_start":ws[0]["start"],"last_word_end":ws[-1]["end"]})
    prev_end=off+s1
save('vo_tmp.wav',vo); I,_=lufs('vo_tmp.wav'); vo*=db(-16.0-I)   # VO stem at about -16 LUFS integrated
vo_end=max(w["end"] for w in words)

# ---- music (take b), unducked stem + ducked mix version
mus=load('raw/music_b_NxjYn8qb.mp3',2)[:N]
if len(mus)<N: mus=np.vstack([mus,np.zeros((N-len(mus),2),np.float32)])
mus=fade(mus,0.0,0.8)
save('music.wav',mus)
# ducking envelope from VO activity
w=int(0.01*SR); n=N//w
act=(20*np.log10(np.sqrt((vo[:n*w].reshape(n,w)**2).mean(1))+1e-9) > -45).astype(float)
k=12; act=np.convolve(act,np.ones(2*k+1),'same')>0   # hold ~120 ms around speech
g_speech, g_gap = -21.0, -11.0                   # music gain (dB) under VO vs between lines
env=np.where(act,g_speech,g_gap).astype(float)
t=np.arange(n)*w/SR
env[t>=vo_end+0.35]=-6.0                          # end card: music up
env[t<0.20]=g_gap
# smooth: attack 60 ms (down), release 350 ms (up)
sm=np.empty_like(env); sm[0]=env[0]
for i in range(1,n):
    tau=0.06 if env[i]<sm[i-1] else 0.35
    a=np.exp(-0.01/tau); sm[i]=a*sm[i-1]+(1-a)*env[i]
genv=np.repeat(db(sm),w); genv=np.concatenate([genv,np.full(N-len(genv),genv[-1])])
mus_d=mus*genv[:,None]
save('music-ducked.wav',mus_d)

# ---- SFX: trim to onset, normalise to -1.5 dBFS peak
sfx_src={'drip':'raw/sfx_drip_b.mp3','whoosh':'raw/sfx_whoosh_b.mp3','tick':'raw/sfx_tick_b.mp3','toolbox-latch':'raw/sfx_latch_b.mp3',
         'msg-sent':'raw/sfx_sent_b.mp3','msg-received':'raw/sfx_recv_a.mp3','logo-sting':'raw/sfx_sting_a.mp3'}
sfx={}; sfxinfo={}
for name,p in sfx_src.items():
    x=load(p,2); m=np.abs(x).max(1); pk=m.max()
    env_=np.convolve(m,np.ones(96)/96,'same'); idx=np.where(env_>pk*db(-40))[0]
    a=max(0,idx[0]-int(0.005*SR)); b=min(len(x),idx[-1]+int(0.08*SR))
    y=fade(x[a:b],0.002,min(0.05,(b-a)/SR/4)); y*=db(-1.5)/np.abs(y).max()
    sfx[name]=y; save(f'sfx/{name}.wav',y)
    sfxinfo[name]={"file":f"sfx/{name}.wav","source":p,"duration_s":round(len(y)/SR,3),"transient_at_s":round(np.argmax(np.abs(y).max(1))/SR,3)}

def wstart(txt,line): return next(w["start"] for w in words if w["line"]==line and w["text"].startswith(txt))
def wend(txt,line): return next(w["end"] for w in words if w["line"]==line and w["text"].startswith(txt))
L2=next(l for l in lines if l["line"]==2); L3=next(l for l in lines if l["line"]==3); L4=next(l for l in lines if l["line"]==4)
cues=[
 {"t":0.05,"sfx":"drip","gain_db":-8,"why":"cold open: single drip before first word"},
 {"t":round(wstart("الحنفية",1)+0.1,3),"sfx":"drip","gain_db":-14,"why":"on «الحنفية» (tap on screen)"},
 {"t":round(wstart("تنقّط",1),3),"sfx":"drip","gain_db":-12,"why":"on «تنقّط»"},
 {"t":round(L2["speech_start"]-0.12,3),"sfx":"whoosh","gain_db":-10,"why":"list card slides in as line 2 starts"},
 {"t":round(wstart("تخلّص",2),3),"sfx":"toolbox-latch","gain_db":-16,"why":"toolbox opens on «تخلّص لك»"},
 {"t":round(wstart("إصلاحات",2)+0.05,3),"sfx":"tick","gain_db":-12,"why":"check 1 «إصلاحات»"},
 {"t":round(wstart("مكيفات",2)+0.05,3),"sfx":"tick","gain_db":-12,"why":"check 2 «مكيفات»"},
 {"t":round(wstart("للسباكة",2)+0.05,3),"sfx":"tick","gain_db":-12,"why":"check 3 «السباكة»"},
 {"t":round(wstart("والسخان",2)+0.05,3),"sfx":"tick","gain_db":-12,"why":"check 4 «السخان»"},
 {"t":round(L3["speech_start"]-0.12,3),"sfx":"whoosh","gain_db":-12,"why":"approval card slides in as line 3 starts"},
 {"t":round(L4["speech_start"]-0.12,3),"sfx":"whoosh","gain_db":-13,"why":"phone / WhatsApp screen slides in"},
 {"t":round(wstart("وأرسلها",4)+0.1,3),"sfx":"msg-sent","gain_db":-11,"why":"photo sent on «أرسلها»"},
 {"t":round(vo_end+0.2,3),"sfx":"msg-received","gain_db":-11,"why":"reply arrives after «واتساب»"},
 {"t":round(vo_end+0.55,3),"sfx":"logo-sting","gain_db":-6,"why":"end card / logo in"},
]
fx=np.zeros((N,2),np.float32)
for c in cues:
    y=sfx[c["sfx"]]*db(c["gain_db"]); st=int(c["t"]*SR); e=min(N,st+len(y)); fx[st:e]+=y[:e-st]
save('sfx-bus.wav',fx)

mix=vo[:,None]+mus_d+fx
save('mix_tmp.wav',mix)
# loudness: integrated -14 LUFS, true peak <= -1 dBTP (gain + gentle limiter, then verify)
I,tp=lufs('mix_tmp.wav'); g=-14.0-I
subprocess.run(['ffmpeg','-v','error','-y','-i','mix_tmp.wav','-af',f'volume={g:.3f}dB,alimiter=limit={db(-1.6):.4f}:attack=2:release=50:level=disabled,aresample=48000','-c:a','pcm_s24le','mix-preview.wav'],check=True)
I2,tp2=lufs('mix-preview.wav')
for f in ('vo_tmp.wav','mix_tmp.wav'): os.remove(f)
# VO stem: written mono
save('vo.wav',vo)
tl={"film":"Towering Structure day-01 (31 Dec 2026) v2, 9:16","sample_rate":SR,"film_length_s":FILM,
    "vo_first_word_s":words[0]["start"],"vo_end_s":vo_end,"end_card_from_s":round(vo_end+0.5,3),
    "voice":{"name":"Ziyad - Natural Saudi Arabic","voice_id":"pNGUEZc2WLum9bjP611g","model":"eleven_v4","tag":"[warmly]"},
    "timing_source":"word times from an independent ElevenLabs Scribe transcription of each chosen take, offset onto the final timeline; text field is the script spelling",
    "lines":lines,"words":words,"sfx":sfxinfo,"sfx_cues":cues,
    "music":{"file":"music.wav","ducked_file":"music-ducked.wav","source":"raw/music_b_NxjYn8qb.mp3","gain_under_vo_db":g_speech,"gain_between_lines_db":g_gap,"gain_end_card_db":-6.0,"fade_out_s":0.8},
    "loudness":{"mix_integrated_lufs":I2,"mix_true_peak_dbtp":tp2,"recipe":"mix-preview = (vo.wav + music-ducked.wav + sfx-bus.wav) * mix_gain_db, then limiter at -1.6 dBFS","mix_gain_db":round(g,2),"vo_stem_lufs":-16.0}}
json.dump(tl,open('timeline.json','w'),ensure_ascii=False,indent=1)
print(json.dumps({"vo_end":vo_end,"I":I2,"TP":tp2,"lines":[(l['line'],l['speech_start'],l['speech_end']) for l in lines]},ensure_ascii=False))
