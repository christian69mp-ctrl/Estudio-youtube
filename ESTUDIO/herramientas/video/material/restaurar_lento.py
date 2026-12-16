"""Restaura MATERIAL de Erebus sin tocar catalogo.json: una pieza cada ~2 s; si hay 429, espera y reintenta."""
import sys, os, json, time, subprocess, urllib.request, urllib.parse, shutil
VID=sys.argv[1]; KEY=os.environ['PIXABAY_API_KEY']
cat=json.load(open(os.path.join(VID,'MATERIAL','catalogo.json')))
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent':'montaje/1.0'}), timeout=40))
def bajar(u,d):
    with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent':'montaje/1.0'}), timeout=180) as r, open(d,'wb') as f: shutil.copyfileobj(r,f)
fallos=[]
for x in cat:
    if x.get('fuente')!='Pixabay' or x.get('vetado'): continue
    i=x['id']
    for intento in range(6):
        try:
            if x['tipo']=='foto':
                dst=os.path.join(VID,'MATERIAL','fotos',i+'.jpg')
                if os.path.exists(dst): break
                h=get('https://pixabay.com/api/?'+urllib.parse.urlencode({'key':KEY,'id':i[2:]}))['hits'][0]
                os.makedirs(os.path.dirname(dst),exist_ok=True); bajar(h['largeImageURL'],dst+'.tmp'); os.rename(dst+'.tmp',dst)
            else:
                dest=os.path.join(VID,'MATERIAL','clips',i)
                if os.path.isdir(dest) and any(f.endswith('.jpg') for f in os.listdir(dest)): break
                h=get('https://pixabay.com/api/videos/?'+urllib.parse.urlencode({'key':KEY,'id':i[2:]}))['hits'][0]
                v=h['videos'].get('large') or h['videos'].get('medium')
                os.makedirs(dest,exist_ok=True); tmp=os.path.join(dest,'src.mp4'); bajar(v['url'],tmp)
                subprocess.run(['ffmpeg','-v','error','-y','-t',str(min(h['duration'],x.get('dur',14),14)),'-i',tmp,'-vf','fps=15,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080','-q:v','4',os.path.join(dest,'f_%04d.jpg')],check=True)
                os.remove(tmp); open(os.path.join(dest,'fps.txt'),'w').write('15')
            print('ok',i,flush=True); time.sleep(2); break
        except urllib.error.HTTPError as e:
            if e.code==429: print('429',i,'espera',60*(intento+1),flush=True); time.sleep(60*(intento+1))
            else: print('error',i,e,flush=True); fallos.append(i); break
        except Exception as e:
            print('error',i,e,flush=True); fallos.append(i); break
    else: fallos.append(i)
print('FIN · fallos:',fallos)
