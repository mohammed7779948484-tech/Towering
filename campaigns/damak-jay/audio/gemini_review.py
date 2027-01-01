"""Send real media files to Gemini. usage: gemini_review.py model prompt.txt out.md file1 [file2...]  (key from GEMINI_API_KEY)"""
import sys,os,json,base64,urllib.request,mimetypes
model,pf,out,*files=sys.argv[1:]
parts=[{'text':open(pf,encoding='utf8').read()}]
for f in files:
    mt={'.mp3':'audio/mp3','.wav':'audio/wav','.mp4':'video/mp4','.png':'image/png','.jpg':'image/jpeg','.m4a':'audio/mp4'}[os.path.splitext(f)[1]]
    parts+=[{'text':f'FILE: {os.path.splitext(os.path.basename(f))[0]}'},{'inline_data':{'mime_type':mt,'data':base64.b64encode(open(f,'rb').read()).decode()}}]
body={'contents':[{'role':'user','parts':parts}]}
r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',data=json.dumps(body).encode(),headers={'Content-Type':'application/json','x-goog-api-key':os.environ['GEMINI_API_KEY']})
try: d=json.load(urllib.request.urlopen(r,timeout=280))
except urllib.error.HTTPError as e: print('HTTP',e.code,e.read().decode()[:1500]); sys.exit(1)
t=''.join(p.get('text','') for p in d['candidates'][0]['content']['parts'] if not p.get('thought'))
u=d.get('usageMetadata',{}); open(out,'w',encoding='utf8').write(f"<!-- model={d.get('modelVersion',model)} usage={json.dumps(u.get('promptTokensDetails'))} files={[os.path.basename(f) for f in files]} -->\n"+t)
print('modelVersion',d.get('modelVersion'),'| prompt tokens by modality',u.get('promptTokensDetails')); print(t)
