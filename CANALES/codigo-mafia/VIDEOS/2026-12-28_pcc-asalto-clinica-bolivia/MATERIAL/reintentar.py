"""Rebaja los clips del catálogo que faltan, despacio y con reintentos (Pixabay devuelve 429 si vas rápido)."""
import os, json, time, urllib.request, urllib.parse
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64)'}; K = os.environ['PIXABAY_API_KEY']
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90)
cat = json.load(open('catalogo.json')); falt = [c for c in cat if not os.path.exists('clips/' + c['file'])]
print('faltan', len(falt), flush=True)
for c in falt:
    for intento in range(5):
        try:
            h = json.load(get('https://pixabay.com/api/videos/?' + urllib.parse.urlencode(dict(key=K, id=c['id']))))['hits'][0]
            v = h['videos']; s = v['large'] if v['large']['url'] and v['large']['size'] < 25e6 else v['medium']
            data = get(s['url']).read(); open('clips/' + c['file'], 'wb').write(data); print('ok', c['file'], flush=True); break
        except Exception as e:
            print('reintento', c['file'], intento, e, flush=True); time.sleep(20 * (intento + 1))
    time.sleep(5)
print('fin', flush=True)
