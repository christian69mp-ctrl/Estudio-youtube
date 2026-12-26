"""Descarga candidatos de Pixabay (vídeo) por clave de imagen. Licencia Pixabay. Uso: python3 bajar.py"""
import os, json, urllib.request, urllib.parse, time
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64)'}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60)
K = os.environ['PIXABAY_API_KEY']; D = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(D, 'clips')
Q = {
 'CELDA': ['prison cell', 'jail bars', 'smartphone dark room', 'phone screen light dark'],
 'PRISION_EXT': ['prison wall barbed wire', 'prison tower'], 'PASILLO': ['prison corridor', 'dark corridor'],
 'ENFERMERIA': ['hospital bed empty', 'hospital corridor'], 'PUERTO_N': ['container port night', 'port cranes night', 'container terminal aerial'],
 'CONT_CERCA': ['shipping container'], 'FOLIOS': ['paper stack', 'documents desk'], 'SILUETA': ['hacker hoodie', 'typing keyboard dark'],
 'PANTALLA': ['code screen', 'server room'], 'BILLETES': ['euro banknotes', 'counting money'], 'CRIPTO': ['cryptocurrency'],
 'TIERRA': ['earth from space', 'earth rotating'], 'BARCELONA': ['barcelona port', 'barcelona aerial'], 'MADRID': ['madrid city night', 'madrid building'],
 'HABITACION': ['laptop night room', 'teenager computer'], 'PODCAST': ['podcast microphone'], 'CAMARA': ['security camera'],
 'ESCANER': ['xray scanner'], 'MECHERO': ['lighter flame'], 'RELOJ': ['hourglass'], 'CAMARA_ACOR': ['vault door'], 'JUSTICIA': ['justice statue'],
 'PLATO': ['tv studio'], 'LUCES_AZULES': ['police lights night'], 'BARCO': ['container ship sea'], 'CAMION': ['truck port'], 'LANCHA': ['speedboat night'],
 'ESTIBADOR': ['port worker silhouette'], 'GRUAS_AMANECER': ['port cranes sunrise'], 'ESCALERA': ['stairs climbing'], 'DISCO': ['hard drive'],
 'PUERTA': ['door opening light'], 'GOTA': ['water drop slow motion'],
}
cat = []
for code, qs in Q.items():
    for q in qs:
        u = 'https://pixabay.com/api/videos/?' + urllib.parse.urlencode(dict(key=K, q=q, per_page=6, safesearch='true'))
        hits = json.load(get(u))['hits'][:3]
        for h in hits:
            v = h['videos']; s = v['large'] if v['large']['url'] and v['large']['size'] < 25e6 else v['medium']
            f = os.path.join(C, f"{code}_{h['id']}.mp4")
            if not os.path.exists(f):
                try: open(f, 'wb').write(get(s['url']).read())
                except Exception as e: print('fallo', code, h['id'], e); continue
            cat.append(dict(code=code, q=q, id=h['id'], dur=h['duration'], tags=h['tags'], file=os.path.basename(f), pagina=h['pageURL'], autor=h['user']))
        time.sleep(0.4)
json.dump(cat, open(os.path.join(D, 'catalogo.json'), 'w'), ensure_ascii=False, indent=1)
print(len(cat))
