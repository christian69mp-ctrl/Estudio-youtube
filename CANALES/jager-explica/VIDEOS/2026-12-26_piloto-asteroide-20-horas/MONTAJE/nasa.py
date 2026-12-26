"""Descarga imágenes de la NASA Image and Video Library (images-api.nasa.gov). Uso: python3 nasa.py consultas.json
consultas: {"clave": ["búsqueda", n]} → MATERIAL/nasa/clave_k.jpg + nasa.json (título, nasa_id, centro, autor, descripción)."""
import json, sys, os, urllib.request, urllib.parse, time
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'MATERIAL', 'nasa')
UA = {'User-Agent': 'EstudioBot/1.0 (educational video)'}
meta = json.load(open(os.path.join(D, 'nasa.json'))) if os.path.exists(os.path.join(D, 'nasa.json')) else {}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
for clave, (q, n) in json.load(open(sys.argv[1])).items():
    if any(k.startswith(clave + '_') for k in meta): continue
    d = json.loads(get('https://images-api.nasa.gov/search?' + urllib.parse.urlencode(dict(q=q, media_type='image'))))
    its = d['collection']['items'][:n]
    for k, it in enumerate(its):
        m = it['data'][0]; nid = m['nasa_id']
        try:
            urls = json.loads(get(it['href'])); cand = [u for u in urls if u.endswith('~large.jpg')] or [u for u in urls if u.endswith('~medium.jpg')] or [u for u in urls if u.lower().endswith('.jpg')]
            if not cand: continue
            u = cand[0].replace('http://', 'https://'); fn = f'{clave}_{k}.jpg'; open(os.path.join(D, fn), 'wb').write(get(urllib.parse.quote(u, safe=':/~')))
            meta[f'{clave}_{k}'] = dict(archivo=fn, titulo=m.get('title'), nasa_id=nid, centro=m.get('center'), autor=m.get('photographer') or m.get('secondary_creator') or '', fecha=m.get('date_created', '')[:10], desc=(m.get('description') or '')[:300], q=q)
            print('ok', fn, m.get('title', '')[:70], flush=True)
        except Exception as e: print('fallo', nid, e)
        time.sleep(0.4)
    json.dump(meta, open(os.path.join(D, 'nasa.json'), 'w'), ensure_ascii=False, indent=1)
