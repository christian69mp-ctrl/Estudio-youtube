import json,sys,subprocess,os
r=json.load(open(sys.argv[1]))
ses=json.load(open('sesiones_tts.json')); gid2b={v[1]:k for k,v in ses.items()}
st={}
for g in r.get('generations',[]): st[g['id']]=g['status']
for m in r.get('media',[]):
    b=gid2b.get(m['generation_id'])
    if not b: continue
    if not os.path.exists(b+'.mp3'):
        subprocess.run(['curl','-sfL','-o',b+'.mp3',m['url']],check=True)
    json.dump(m.get('words',[]),open(b+'_palabras.json','w'),ensure_ascii=False)
for gid,s in st.items(): print(gid2b.get(gid),s)
print(sorted(f for f in os.listdir('.') if f.endswith('.mp3')))
