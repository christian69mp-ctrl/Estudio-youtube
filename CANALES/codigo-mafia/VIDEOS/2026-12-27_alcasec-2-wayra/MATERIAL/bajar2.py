"""Segunda tanda Pixabay (vídeo) para variar fondos repetidos en v5. Licencia Pixabay. Uso: python3 bajar2.py"""
import os, json, urllib.request, urllib.parse, time
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64)'}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60)
K = os.environ['PIXABAY_API_KEY']; D = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(D, 'clips')
Q = {
 'PASILLO2': ['dark hallway', 'corridor fluorescent light', 'empty corridor night'],
 'CELDA2': ['prison bars', 'jail door', 'handcuffs'],
 'CARTA': ['envelope letter', 'writing letter hand', 'mail letters'],
 'MOVIL2': ['phone hands dark', 'smartphone typing night', 'phone screen glow'],
 'PUERTO2': ['container stacks aerial', 'port drone', 'container yard'],
 'DATOS': ['data network digital', 'digital map lines', 'binary code'],
 'PRISION2': ['barbed wire fence', 'watchtower', 'high security fence'],
 'SOMBRA': ['shadow man walking', 'man silhouette window night'],
}
old = {x['id'] for x in json.load(open(os.path.join(D, 'catalogo.json')))}
cat = []
for code, qs in Q.items():
    for q in qs:
        u = 'https://pixabay.com/api/videos/?' + urllib.parse.urlencode(dict(key=K, q=q, per_page=12, safesearch='true'))
        hits = [h for h in json.load(get(u))['hits'] if h['id'] not in old][:4]
        for h in hits:
            v = h['videos']; s = v['large'] if v['large']['url'] and v['large']['size'] < 25e6 else v['medium']
            f = os.path.join(C, f"{code}_{h['id']}.mp4"); old.add(h['id'])
            if not os.path.exists(f):
                try: open(f, 'wb').write(get(s['url']).read())
                except Exception as e: print('fallo', code, h['id'], e); continue
            cat.append(dict(code=code, q=q, id=h['id'], dur=h['duration'], tags=h['tags'], file=os.path.basename(f), pagina=h['pageURL'], autor=h['user']))
        time.sleep(0.5)
json.dump(cat, open(os.path.join(D, 'catalogo2.json'), 'w'), ensure_ascii=False, indent=1)
print(len(cat))
