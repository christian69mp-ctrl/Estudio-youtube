"""Fotos de Wikimedia Commons con licencia libre, SIN pasar por commons.wikimedia.org (credencial inválida, 401):
API de es/en.wikipedia.org (prop=images de artículos concretos → prop=imageinfo con extmetadata) y descarga desde
upload.wikimedia.org. Solo se ejecuta en el TURNO que da Operaciones (IP compartida): 1 petición cada 1,2 s.
User-Agent autorizado por Christian (26/12): «EstudioDocBot/1.0 (https://www.youtube.com/@historiasprohibidas-s5h)».
Uso: python3 wikimedia.py listar   → wikimedia_candidatos.json (licencia, autor, tamaño)
     python3 wikimedia.py bajar    → MATERIAL/fotos/wm_*.jpg + entradas en catalogo.json (solo las marcadas "usar": true)
"""
import os, sys, json, time, re, urllib.request, urllib.parse
UA = 'EstudioDocBot/1.0 (https://www.youtube.com/@historiasprohibidas-s5h)'
V = os.path.dirname(os.path.abspath(__file__)); CAND = os.path.join(V, 'wikimedia_candidatos.json')
ARTICULOS = [  # (wiki, artículo, tema)
    ('es', 'Majadahonda', 'majadahonda'), ('es', 'Gran Vía del Marqués del Turia', 'valencia'), ('es', "L'Eixample (Valencia)", 'valencia'),
    ('es', 'Plaza de Cánovas del Castillo (Valencia)', 'valencia'), ('es', 'Ignacio Echeverría', 'echeverria'),
    ('es', 'Atentado de Londres de junio de 2017', 'atentado'), ('en', '2017 London Bridge attack', 'atentado'), ('en', 'London Bridge', 'puente'),
    ('en', 'Borough Market', 'borough'), ('en', 'Murder of Kitty Genovese', 'genovese'), ('en', 'Kew Gardens, Queens', 'genovese'),
    ('es', 'Las Rozas de Madrid', 'lasrozas'), ('es', 'Ferrol', 'ferrol'), ('en', 'George Medal', 'medalla'), ('es', 'Orden del Mérito Civil', 'medalla'),
    ('en', 'Lancaster, Lancashire', 'lancaster'), ('en', 'Cape Town', 'ciudad_cabo'), ('es', 'Policía Local de Valencia', 'policia_vlc'),
]
LIBRES = ('cc0', 'cc-by', 'cc by', 'public domain', 'dominio público', 'pd')
_ult = [0.0]


def get(url):
    espera = 1.2 - (time.time() - _ult[0])
    if espera > 0:
        time.sleep(espera)
    _ult[0] = time.time()
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read()


def api(wiki, **p):
    p.update(format='json', formatversion=2)
    return json.loads(get(f'https://{wiki}.wikipedia.org/w/api.php?' + urllib.parse.urlencode(p)))


def listar():
    cands = {}
    for wiki, art, tema in ARTICULOS:
        try:
            d = api(wiki, action='query', titles=art, prop='images', imlimit=60)
        except Exception as e:
            print('fallo', art, e); continue
        for pg in d['query']['pages']:
            for im in pg.get('images', []):
                t = im['title']
                if re.search(r'\.(jpe?g|png)$', t, re.I) and not re.search(r'logo|escudo|coat|flag|bandera|icon|map|mapa|locator|signature|firma', t, re.I):
                    cands.setdefault(t, dict(titulo=t, tema=tema, wiki=wiki, articulo=art))
    ts = list(cands)
    for i in range(0, len(ts), 40):
        d = api('en', action='query', titles='|'.join(ts[i:i + 40]), prop='imageinfo', iiprop='url|extmetadata|size', iiurlwidth=1920)
        for pg in d['query']['pages']:
            ii = (pg.get('imageinfo') or [{}])[0]; m = ii.get('extmetadata', {})
            g = lambda k: re.sub('<[^>]+>', '', (m.get(k) or {}).get('value', ''))[:200]
            c = cands.get(pg['title'])
            if c:
                c.update(url=ii.get('thumburl') or ii.get('url'), ancho=ii.get('width'), alto=ii.get('height'), licencia=g('LicenseShortName'),
                         autor=g('Artist'), descripcion=g('ImageDescription'), fecha=g('DateTimeOriginal'), pagina=ii.get('descriptionurl'),
                         libre=any(x in g('LicenseShortName').lower() for x in LIBRES), usar=False)
    json.dump(list(cands.values()), open(CAND, 'w'), ensure_ascii=False, indent=1)
    print(len(cands), 'candidatos ·', sum(1 for c in cands.values() if c.get('libre')), 'con licencia libre')


def bajar():
    cat_f = os.path.join(V, 'catalogo.json'); cat = json.load(open(cat_f)); ya = {x['origen'] for x in cat}
    for c in json.load(open(CAND)):
        if not c.get('usar') or not c.get('libre') or c['pagina'] in ya:
            continue
        fid = 'wm' + re.sub(r'\W+', '_', c['titulo'].split(':', 1)[1].rsplit('.', 1)[0])[:40]
        open(os.path.join(V, 'fotos', fid + '.jpg'), 'wb').write(get(c['url']))
        cat.append(dict(id=fid, tipo='foto', temas=[c['tema']], busqueda=c['articulo'], origen=c['pagina'], autor=c['autor'], fuente='Wikimedia Commons',
                        licencia=c['licencia'], descripcion=c['descripcion']))
        print('foto', fid, c['licencia'])
    json.dump(cat, open(cat_f, 'w'), ensure_ascii=False, indent=1)


def fichas():
    """Comprueba con la API (2 peticiones) las licencias de los archivos de LISTA_IMAGENES_PARA_CHRISTIAN.txt y los añade a candidatos."""
    ts = ['File:' + l.split('|')[1].strip()[5:].replace('_', ' ') for l in open(os.path.join(V, 'LISTA_IMAGENES_PARA_CHRISTIAN.txt'))
          if re.match(r'^\d+\s*\|\s*File:', l)]
    cands = {c['titulo']: c for c in (json.load(open(CAND)) if os.path.exists(CAND) else [])}
    for i in range(0, len(ts), 40):
        d = api('en', action='query', titles='|'.join(ts[i:i + 40]), prop='imageinfo', iiprop='url|extmetadata|size', iiurlwidth=1920)
        for pg in d['query']['pages']:
            ii = (pg.get('imageinfo') or [{}])[0]; m = ii.get('extmetadata', {})
            g = lambda k: re.sub('<[^>]+>', '', (m.get(k) or {}).get('value', ''))[:200]
            lic = g('LicenseShortName')
            cands[pg['title']] = dict(titulo=pg['title'], tema='lista', wiki='en', articulo='lista', url=ii.get('thumburl') or ii.get('url'),
                                      ancho=ii.get('width'), alto=ii.get('height'), licencia=lic, autor=g('Artist'), descripcion=g('ImageDescription'),
                                      pagina=ii.get('descriptionurl'), libre=any(x in lic.lower() for x in LIBRES), usar=any(x in lic.lower() for x in LIBRES))
            print(pg['title'], '·', lic or 'SIN DATOS')
    json.dump(list(cands.values()), open(CAND, 'w'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    {'listar': listar, 'bajar': bajar, 'fichas': fichas}[sys.argv[1]]()
