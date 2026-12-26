"""Busca y lista vídeos de Pixabay (licencia de contenido de Pixabay: uso libre, sin atribución obligatoria). Uso: python3 pixabay.py buscar consultas.json | bajar elegidos.json"""
import json, sys, os, urllib.request, urllib.parse
K = os.environ['PIXABAY_API_KEY']; D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'MATERIAL', 'pixabay')
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'EstudioBot/1.0'}), timeout=120).read()
if sys.argv[1] == 'buscar':
    out = {}
    for clave, q in json.load(open(sys.argv[2])).items():
        d = json.loads(get('https://pixabay.com/api/videos/?' + urllib.parse.urlencode(dict(key=K, q=q, per_page=8, safesearch='true'))))
        out[clave] = [dict(id=h['id'], tags=h['tags'][:120], dur=h['duration'], w=h['videos']['large']['width'] or h['videos']['medium']['width'], url=(h['videos']['large']['url'] or h['videos']['medium']['url']), thumb=h['videos']['medium']['thumbnail'], autor=h.get('user')) for h in d.get('hits', [])]
        print(clave, len(out[clave]), flush=True)
    json.dump(out, open(os.path.join(D, 'busqueda.json'), 'w'), ensure_ascii=False, indent=1)
else:
    b = json.load(open(os.path.join(D, 'busqueda.json'))); meta = json.load(open(os.path.join(D, 'pixabay.json'))) if os.path.exists(os.path.join(D, 'pixabay.json')) else {}
    for clave, idx in json.load(open(sys.argv[2])).items():
        h = b[clave][idx]; fn = f'{clave}.mp4'
        if not os.path.exists(os.path.join(D, fn)): open(os.path.join(D, fn), 'wb').write(get(h['url']))
        meta[clave] = dict(archivo=fn, id=h['id'], autor=h['autor'], tags=h['tags'], dur=h['dur'], licencia='Pixabay Content License', url=f"https://pixabay.com/videos/id-{h['id']}/"); print('ok', fn, flush=True)
    json.dump(meta, open(os.path.join(D, 'pixabay.json'), 'w'), ensure_ascii=False, indent=1)
