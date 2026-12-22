"""Second opinion from Gemini. python src/ears.py MODEL file.{wav,mp3,mp4} "question"   (key read from the environment, never printed)"""
import os,sys,json,base64,subprocess,urllib.request,time,tempfile
LOG=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'audio','gemini_log.jsonl')
def ask(model,path,q,think=None):
    if path.endswith('.wav'):
        m=tempfile.mktemp('.mp3'); subprocess.check_call(['ffmpeg','-v','error','-y','-i',path,'-b:a','160k',m]); path=m
    mime={'mp3':'audio/mp3','mp4':'video/mp4','png':'image/png'}[path.rsplit('.',1)[1]]
    body={'contents':[{'parts':[{'inline_data':{'mime_type':mime,'data':base64.b64encode(open(path,'rb').read()).decode()}},{'text':q}]}],'generationConfig':{'temperature':.3}}
    r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',json.dumps(body).encode(),{'Content-Type':'application/json','x-goog-api-key':os.environ['GEMINI_API_KEY']})
    try: d=json.load(urllib.request.urlopen(r,timeout=110))
    except urllib.error.HTTPError as e: return f'HTTP {e.code} '+e.read().decode()[:400]
    t=''.join(p.get('text','') for p in d['candidates'][0]['content'].get('parts',[])); open(LOG,'a').write(json.dumps(dict(t=time.time(),model=model,file=os.path.basename(path),q=q[:300],a=t),ensure_ascii=False)+'\n'); return t
if __name__=='__main__': print(ask(*sys.argv[1:4]))
