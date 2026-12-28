"""Descarga candidatos de Pixabay (vídeo) para PCC/Clínica. Licencia Pixabay."""
import os, json, urllib.request, urllib.parse, time
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64)'}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60)
K = os.environ['PIXABAY_API_KEY']; D = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(D, 'clips')
Q = {
 'CLINICA_N': ['hospital exterior night', 'hospital entrance night', 'clinic building night'],
 'PASILLO_HOSP': ['hospital corridor', 'hospital hallway dark', 'empty hospital hallway'],
 'HABITACION_HOSP': ['hospital room bed', 'hospital bed monitor', 'heart monitor'],
 'SUV_NOCHE': ['suv night driving', 'black car night street', 'cars convoy night'],
 'TACTICO': ['tactical team silhouette', 'swat team', 'soldier silhouette night', 'armed man silhouette'],
 'POLICIA_N': ['police car lights night', 'police siren night', 'police tape'],
 'LINTERNA': ['flashlight dark corridor', 'flashlight night'],
 'SANTACRUZ': ['santa cruz bolivia', 'bolivia city aerial', 'bolivia'],
 'SELVA': ['jungle aerial', 'amazon rainforest aerial', 'river jungle aerial'],
 'SAOPAULO': ['sao paulo aerial', 'sao paulo skyline', 'sao paulo night', 'sao paulo traffic'],
 'PRISION': ['prison yard', 'prison fence', 'prison bars', 'prison cell'],
 'FUTBOL': ['football dirt field', 'soccer ball kick slow motion', 'street football'],
 'AUTOBUS': ['bus night street', 'burning car', 'fire night smoke'],
 'CALLE_VACIA': ['empty street night', 'deserted city street', 'shop shutter closing'],
 'ATASCO': ['traffic jam night', 'traffic jam aerial'],
 'PUERTO': ['container port aerial', 'port cranes night', 'container ship sea', 'container terminal'],
 'COCA': ['white powder', 'drug packages', 'cocaine'],
 'AVION': ['private jet', 'airplane night runway', 'small plane takeoff'],
 'MOVIL': ['smartphone dark', 'phone screen dark room', 'phone video recording'],
 'DOCUMENTOS': ['documents desk', 'police report', 'old files folder'],
 'BILLETES': ['counting money', 'money stack', 'cash bundle'],
 'PISTA': ['dirt airstrip', 'small plane field', 'dirt road aerial'],
 'COCHES': ['car parking lot night', 'used cars lot'],
 'AMBERES': ['antwerp port', 'rotterdam port'],
 'LISBOA': ['lisbon aerial', 'lisbon port'],
 'ESPANA_PUERTO': ['algeciras port', 'spain port aerial', 'valencia port'],
 'ESPOSAS': ['handcuffs', 'arrest handcuffs'],
 'ARMAS': ['rifle table', 'bulletproof vest', 'ammunition'],
}
import os.path
cat = json.load(open(os.path.join(D,'catalogo.json'))) if os.path.exists(os.path.join(D,'catalogo.json')) else []
vistos={c['file'] for c in cat}
for code, qs in Q.items():
    for q in qs:
        time.sleep(3)
        try:
            u = 'https://pixabay.com/api/videos/?' + urllib.parse.urlencode(dict(key=K, q=q, per_page=6, safesearch='true'))
            hits = json.load(get(u))['hits'][:3]
        except Exception as e: print('fallo busq', q, e, flush=True); time.sleep(30); continue
        for h in hits:
            v = h['videos']; s = v['large'] if v['large']['url'] and v['large']['size'] < 25e6 else v['medium']
            f = os.path.join(C, f"{code}_{h['id']}.mp4")
            if not os.path.exists(f):
                ok=False
                for k in range(4):
                    try: data=get(s['url']).read(); open(f, 'wb').write(data); ok=True; break
                    except Exception as e: print('reintento', code, h['id'], e, flush=True); time.sleep(20*(k+1))
                if not ok: continue
                time.sleep(4)
            if os.path.basename(f) in vistos: continue
            vistos.add(os.path.basename(f))
            cat.append(dict(code=code, q=q, id=h['id'], dur=h['duration'], tags=h['tags'], file=os.path.basename(f), pagina=h['pageURL'], autor=h['user']))
        time.sleep(1.2)
json.dump(cat, open(os.path.join(D, 'catalogo.json'), 'w'), ensure_ascii=False, indent=1)
print(len(cat))
