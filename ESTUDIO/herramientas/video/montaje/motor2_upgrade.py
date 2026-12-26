"""Mejora Motor 2.0 para largos YA producidos (D-ESTUDIO-043): misma voz, 0 créditos.

Se activa en montar.py con MOTOR2=1. Sobre las escenas y eventos originales:
  1. cada 'mapa3' se sustituye por un MAPA 3D con relieve (estilizado) y vuelo continuo con los mismos puntos y una ruta;
  2. 'numero' con cifra → 'cifra' contada; 'contador' → 'cifra';
  3. TABLERO 3D de investigación en el tramo que diga MONTAJE/motor2.json (rehook visual);
  4. las tomas 3D son continuas (se unen los planos del mismo clip 3D);
Config opcional MONTAJE/motor2.json:
  {"tablero": {"en": "...", "hasta": "...", "titulo": "...", "items": [{"nombre": "...", "sub": "...", "foto": "MATERIAL/fotos/x.jpg"}], "hilos": [[0,1],[1,2]]},
   "extra_mapas": [...]}
"""
import os, sys, json, math, re, subprocess, hashlib
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '3d'))


def _clip(vid, nombre, mp4):
    d = os.path.join(vid, 'MATERIAL', 'clips', nombre)
    if os.path.exists(os.path.join(d, 'fps.txt')):
        return nombre
    os.makedirs(d, exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-vf', "tmix=frames=3:weights='1 2 1'", '-q:v', '2', os.path.join(d, 'f_%04d.jpg')], check=True)
    open(os.path.join(d, 'fps.txt'), 'w').write('30')
    return nombre


def _render_mapa(vid, clave, puntos, dur):
    """puntos [(lon, lat, etiqueta, t)] → mapa 3D con vuelo y ruta entre ellos."""
    import escenas3d as E3
    out3 = os.path.join(vid, 'MONTAJE', '3d'); os.makedirs(out3, exist_ok=True)
    nombre = '3d_m2_' + clave
    mp4 = os.path.join(out3, nombre + '.mp4')
    if not os.path.exists(mp4):
        los = [p[0] for p in puntos]; las = [p[1] for p in puntos]
        span = max(max(los) - min(los), (max(las) - min(las)) * 1.3, 1.2)
        pad = max(0.8, span * 0.45)
        bb = (min(los) - pad, max(los) + pad, min(las) - pad * 0.8, max(las) + pad * 0.8)
        bb = (max(bb[0], -10.0), min(bb[1], 4.4), max(bb[2], 35.2), min(bb[3], 44.4))
        if span > 2.2:
            bb = (-10.0, 4.4, 35.6, 44.2)          # España entera: los bordes son mar, no una losa recortada
        cx, cy = sum(los) / len(los), sum(las) / len(las)
        alto = 55 + span * 38
        cam = [(0, (cx - span * 0.2, cy - span * 1.25 - 0.6, alto * 2.2), (cx, cy)),
               (dur, (cx + span * 0.05, cy - span * 0.85 - 0.3, alto * 1.45), (cx, cy))]
        rutas = []
        escala = 10.0 if span > 3 else 14.0
        if len(puntos) >= 2:
            rutas = [dict(puntos=[(a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k) for k in (0, 0.25, 0.5, 0.75, 1)], t=max(0.4, b[3] - 0.3), dur=1.6,
                          alto=escala * 1.15 + 2, radio=0.9 + span * 0.25)
                     for a, b in zip(puntos, puntos[1:])]
        spec, P = E3.mapa3d(os.path.join(out3, nombre), bb, puertos=[(p[2], p[0], p[1], p[3]) for p in puntos], rutas=rutas, cam=cam, escala=escala, polvo=True)
        for o in spec['objetos']:                      # etiquetas proporcionales al tamaño del mapa
            if o['tipo'] == 'etiqueta':
                k = max(1.6, span / 1.0); o['size'] = [o['size'][0] * k, o['size'][1] * k]; o['pos'][1] += escala * 1.1 + 4 * k
        spec['niebla'] = [alto * 1.2, alto * 6]
        E3.render(spec, os.path.join(out3, nombre), mp4, dur)
    return _clip(vid, nombre, mp4)


def _render_tablero(vid, cfg, dur):
    import escenas3d as E3
    out3 = os.path.join(vid, 'MONTAJE', '3d'); os.makedirs(out3, exist_ok=True)
    nombre = '3d_m2_tablero'
    mp4 = os.path.join(out3, nombre + '.mp4')
    if not os.path.exists(mp4):
        n = len(cfg['items'])
        pos = [(-58, 8), (6, 24), (58, 2), (2, -34), (-40, -36)][:n]
        items = []
        for k, it in enumerate(cfg['items']):
            foto = os.path.join(vid, it['foto']) if it.get('foto') else None
            if foto and os.path.isdir(foto):                       # clip: fotograma central
                fs = sorted(f for f in os.listdir(foto) if f.endswith('.jpg')); foto = os.path.join(foto, fs[len(fs) // 2]) if fs else None
            items.append(dict(nombre=it['nombre'], sub=it.get('sub'), foto=foto, x=pos[k][0], y=pos[k][1], t=0.2 + k * 0.8))
        hilos = [(a, b, 0.6 + (max(a, b)) * 0.8 + 0.4) for a, b in cfg.get('hilos', [[i, i + 1] for i in range(n - 1)])]
        cam = [(0, (-62, 0, 44), (-55, 8, 0)), (min(3.0, dur / 3), (-40, 4, 72), (-30, 8, 0)), (dur, (5, -2, 125), (0, 0, 0))]
        spec = E3.tablero3d(os.path.join(out3, nombre), items, hilos=hilos, cam=cam)
        E3.render(spec, os.path.join(out3, nombre), mp4, dur)
    return _clip(vid, nombre, mp4)


def aplicar(L, esc, ev, vid):
    cfgp = os.path.join(vid, 'MONTAJE', 'motor2.json')
    cfg = json.load(open(cfgp)) if os.path.exists(cfgp) else {}
    t = L.t
    nuevos = []
    for e in list(ev):
        t0 = e['t'] if 't' in e else t(e['en'], e.get('desde', 0)) + e.get('off', 0)
        t1 = t(e['hasta'], t0) if 'hasta' in e else t0 + e.get('dur', 3.0)
        if e['tipo'] == 'mapa3' and e.get('p', {}).get('puntos'):
            pts = [(p[0], p[1], p[2], p[3]) for p in e['p']['puntos']]
            if all(-10 <= p[0] <= 4.4 and 35.2 <= p[1] <= 44.4 for p in pts):
                clave = hashlib.md5(json.dumps(pts).encode()).hexdigest()[:8]
                nom = _render_mapa(vid, clave, pts, t1 - t0 + 0.6)
                nuevos.append(dict(t=t0, img=[nom], plano=99, tr='zoom'))
                nuevos.append(dict(t=t1, tema=_tema_siguiente(esc, L, t1), plano=1.9))
                tit = e['p'].get('titulo')
                ev.remove(e)
                if tit:
                    ev.append(dict(tipo='etiqueta', t=t0 + 0.4, dur=min(5.0, t1 - t0 - 0.4), p=dict(texto=tit + (' · ' + e['p']['sub'] if e['p'].get('sub') else ''), color=(255, 210, 0))))
        elif e['tipo'] == 'numero':
            m = re.fullmatch(r'\s*([\d\.]+)\s*(.*)', str(e['p'].get('n', '')))
            if m:
                n = int(m.group(1).replace('.', '')); suf = m.group(2)
                e['tipo'] = 'cifra'
                e['p'] = dict(n=n, sufijo=(' ' + suf) if suf else '', pie=e['p'].get('pie'), dur=min(1.4, max(0.6, e.get('dur', 2.0) - 0.8)),
                              size=300, sep=n >= 10000, desde=None)
        elif e['tipo'] == 'logo':                           # logo ORIGINAL del canal (avatar de YouTube), orden de Christian 26/12
            nuevo = os.path.join(vid, '..', '..', 'MARCA', 'logo_canal_original.png')
            if os.path.exists(nuevo):
                e['p'] = dict(e['p'], ruta=os.path.abspath(nuevo))
        elif e['tipo'] == 'contador':
            e['tipo'] = 'cifra'; pp = e['p']
            e['p'] = dict(n=int(pp['n']), sufijo=pp.get('sufijo', ''), pie=pp.get('pie'), pie2=pp.get('pie2'), dur=pp.get('dur', 1.4), size=300)
    for mp in cfg.get('mapas', []):                                  # mapas 3D añadidos por configuración
        a = t(mp['en']); b = t(mp['hasta'], a)
        pts = [tuple(p) for p in mp['puntos']]
        clave = hashlib.md5(json.dumps(pts).encode()).hexdigest()[:8]
        nom = _render_mapa(vid, clave, pts, b - a + 0.6)
        nuevos.append(dict(t=a, img=[nom], plano=99, tr='zoom'))
        nuevos.append(dict(t=b, tema=_tema_siguiente(esc, L, b), plano=1.9))
        if mp.get('titulo'):
            ev.append(dict(tipo='etiqueta', t=a + 0.3, dur=min(5.0, b - a - 0.3), p=dict(texto=mp['titulo'], color=(255, 210, 0))))
        for e in list(ev):
            if e['tipo'] in ('evidencias', 'flujo', 'lista', 'ficha', 'esquema', 'mapa', 'mapa2') and 'en' in e and a - 0.1 <= t(e['en']) < b:
                ev.remove(e)
    tb = cfg.get('tablero')
    if tb:
        a = t(tb['en']); b = t(tb['hasta'], a)
        nom = _render_tablero(vid, tb, b - a + 0.6)
        nuevos.append(dict(t=a, img=[nom], plano=99, tr='zoom'))
        nuevos.append(dict(t=b, tema=_tema_siguiente(esc, L, b), plano=1.9))
        if tb.get('titulo'):
            ev.append(dict(tipo='etiqueta', t=a + 0.3, dur=5.0, p=dict(texto=tb['titulo'], color=(255, 210, 0))))
        for e in list(ev):                                            # lo central de ese tramo se retira (lo tapa el tablero)
            if e['tipo'] in ('evidencias', 'flujo', 'lista', 'ficha', 'esquema') and 'en' in e and a - 0.1 <= t(e['en']) < b:
                ev.remove(e)
    if cfg.get('base'):
        esc = _base3d(L, esc, vid, cfg)
    # las escenas originales que empiezan dentro de un tramo 3D se eliminan
    tramos = [(n['t'], nx['t']) for n, nx in zip(nuevos[::2], nuevos[1::2])]
    out = []
    for e in esc:
        te = e['t'] if 't' in e else t(e['en'], e.get('desde', 0))
        if any(a - 0.05 <= te < b - 0.05 for a, b in tramos):
            continue
        out.append(e)
    return out + nuevos, ev


def _tema_siguiente(esc, L, t1):
    best = None
    for e in esc:
        te = e['t'] if 't' in e else L.t(e['en'], e.get('desde', 0))
        if te <= t1 and e.get('tema'):
            best = e['tema']
    return best or ['noche']


def unir_3d(mo):
    pl = []
    for p in mo.planos:
        if pl and str(p['img']).startswith('3d_') and p['img'] == pl[-1]['img']:
            pl[-1]['t1'] = p['t1']; continue
        if str(p['img']).startswith('3d_m2_'):
            p['seed'] = 0; p['mov'] = 'in'
        elif str(p['img']).startswith('3d_b_') or str(p['img']).startswith('3d_d'):
            p['mov'] = 'in'
        pl.append(p)
    mo.planos = pl
    return mo


def _render_base(vid, cfg):
    """Mundos 3D neutros (sin texto del caso) para sustituir planos de banco: mapa amplio, mapa de la zona, mesa de expedientes x2, tablero."""
    import escenas3d as E3
    out3 = os.path.join(vid, 'MONTAJE', '3d'); os.makedirs(out3, exist_ok=True)
    zona = cfg['base'].get('zona', 'ESPAÑA'); cx, cy = cfg['base'].get('centro', (-3.7, 40.2))
    D = 15.0; specs = {}
    if not cfg['base'].get('sin_mapas'):   # D-055: el mapa vacío como relleno no aporta nada; los casos sin geografía lo desactivan
        specs['3d_b_mapa_esp'] = lambda d: E3.mapa_vuelo(d, 'ESPAÑA', cam=[(0, (-6.5, 33.5, 330), (-3.5, 40.0)), (D, (-1.0, 34.5, 260), (-3.0, 40.0))], escala=10)
        specs['3d_b_mapa_zona'] = lambda d: E3.mapa_vuelo(d, zona if isinstance(zona, str) else tuple(zona), cam=[(0, (cx - 0.6, cy - 1.3, 95), (cx, cy)), (D, (cx + 0.5, cy - 1.0, 70), (cx, cy))], escala=14)
    specs['3d_b_mesa_a'] = lambda d: E3.mesa3d(d, cam=[(0, (-80, 55, 70), (-30, 0, 0)), (D, (40, 40, 60), (10, 0, -5))])
    specs['3d_b_mesa_b'] = lambda d: E3.mesa3d(d, cam=[(0, (60, 30, -50), (0, 0, 0)), (D, (-50, 70, 30), (-10, 0, 0))])
    tb = cfg.get('tablero')
    if tb:
        n = len(tb['items']); pos = [(-58, 8), (6, 24), (58, 2), (2, -34), (-40, -36)][:n]
        items = []
        for k, it in enumerate(tb['items']):
            foto = os.path.join(vid, it['foto']) if it.get('foto') else None
            if foto and os.path.isdir(foto):
                fs = sorted(f for f in os.listdir(foto) if f.endswith('.jpg')); foto = os.path.join(foto, fs[len(fs) // 2]) if fs else None
            items.append(dict(nombre=it['nombre'], sub=it.get('sub'), foto=foto, x=pos[k][0], y=pos[k][1], t=0.0))
        hilos = [(a, b, 0.0) for a, b in tb.get('hilos', [[i, i + 1] for i in range(n - 1)])]
        specs['3d_b_tablero'] = lambda d: E3.tablero3d(d, items, hilos=hilos, cam=[(0, (60, -30, 60), (40, -10, 0)), (D, (-40, 20, 95), (-20, 5, 0))])
    noms = []
    comun = os.path.abspath(os.path.join(vid, '..', '..', '3D_COMUN')); os.makedirs(comun, exist_ok=True)
    for nom, f in specs.items():
        mp4 = os.path.join(out3, nom + '.mp4')
        cache = os.path.join(comun, nom + '.mp4') if nom in ('3d_b_mapa_esp', '3d_b_mesa_a', '3d_b_mesa_b') else None
        if not os.path.exists(mp4) and cache and os.path.exists(cache):
            import shutil; shutil.copy(cache, mp4)
        if not os.path.exists(mp4):
            d = os.path.join(out3, nom); E3.render(f(d), d, mp4, D)
        if cache and not os.path.exists(cache):
            import shutil; shutil.copy(mp4, cache)
        noms.append(_clip(vid, nom, mp4))
    return noms


def _base3d(L, esc, vid, cfg):
    """Sustituye planos de banco por mundos 3D hasta dejar el banco en ≤ banco_max del tiempo."""
    noms = _render_base(vid, cfg)
    t = L.t; fin = L.fin + 21
    items = []
    for e in esc:
        te = e['t'] if 't' in e else t(e['en'], e.get('desde', 0))
        items.append([te, e])
    items.sort(key=lambda x: x[0])
    for i, it in enumerate(items):
        it.append(items[i + 1][0] if i + 1 < len(items) else fin)
    tot = fin - items[0][0]
    banco = [it for it in items if not it[1].get('img')]
    conservar = [a for a in cfg['base'].get('conservar', [])]
    maxb = cfg['base'].get('banco_max', 0.25) * tot
    def es_cons(it):
        return 'en' in it[1] and any(it[1]['en'].startswith(c) or c in it[1]['en'] for c in conservar)
    orden = [it for it in banco if es_cons(it)] + [it for k, it in enumerate(banco) if not es_cons(it) and k % 4 == 0]
    usado = 0; quedan = set()
    for it in orden:
        dur = it[2] - it[0]
        if usado + dur <= maxb:
            usado += dur; quedan.add(id(it[1]))
    # v4 (D-047): dioramas por tema y alternancia de tipo de escena (nunca dos del mismo tipo seguidas)
    dio = _render_dioramas(vid, cfg)                       # {tema: [clips]}
    tipo = lambda n: n.split('_')[1] if n.startswith('3d_d') else (n.split('_')[2] if n.count('_') >= 2 else n)
    k = 0; prev = None; usos_d = {}
    for it in banco:
        if id(it[1]) in quedan:
            prev = 'banco'; continue
        e = it[1]; temas = e.get('tema') or []
        cand = [c for t_ in temas for c in dio.get(t_, [])]
        if not cand:
            cand = noms[k % len(noms):] + noms[:k % len(noms)]
        uso = usos_d if cand and cand[0].startswith('3d_d') else {}
        cand = sorted(cand, key=lambda c: uso.get(c, 0))
        lim = cfg['base'].get('max_usos_diorama')
        if lim and cand and cand[0].startswith('3d_d') and all(uso.get(c, 0) >= lim for c in cand):
            cand = noms[k % len(noms):] + noms[:k % len(noms)]; uso = {}
        elige = next((c for c in cand if tipo(c) != prev), cand[0]); usos_d[elige] = usos_d.get(elige, 0) + 1
        e.pop('tema', None); e['img'] = [elige]; e['plano'] = 99; e.setdefault('tr', 'zoom'); k += 1; prev = tipo(elige)
        if elige.startswith('3d_d'):
            e['rec'] = 'RECREACIÓN 3D'
    print(f'base3d: banco {usado / tot * 100:.0f} % del tiempo · {k} escenas pasadas a 3D', file=sys.stderr)
    return esc


def _render_dioramas(vid, cfg):
    """cfg['base']['dioramas'] = {"tema": "puerto"|"terraza", ...} → dos tomas por diorama (cámaras distintas). Caché común."""
    import escenas3d as E3
    out = {}
    m = cfg['base'].get('dioramas', {})
    if not m:
        return out
    out3 = os.path.join(vid, 'MONTAJE', '3d'); comun = os.path.abspath(os.path.join(vid, '..', '..', '3D_COMUN'))
    D = 15.0
    camaras = {
        'puerto': [[(0, (-150, 45, 140), (0, 5, -60)), (D, (40, 30, 110), (0, 5, -70))], [(0, (120, 18, 40), (0, 6, -60)), (D, (-60, 22, 30), (-20, 6, -70))],
                   [(0, (0, 140, 60), (0, 0, -40)), (D, (20, 70, -10), (0, 0, -60))], [(0, (-40, 8, 20), (30, 10, -80)), (D, (50, 10, 0), (-30, 10, -80))]],
        'terraza': [[(0, (-80, 36, 100), (0, 8, -10)), (D, (30, 20, 60), (0, 8, -20))], [(0, (60, 14, 40), (0, 9, -10)), (D, (-40, 16, 30), (-10, 9, -20))],
                    [(0, (0, 80, 40), (0, 5, -10)), (D, (0, 40, 10), (0, 9, -30))], [(0, (-20, 11, 30), (-40, 10, -15)), (D, (20, 11, 30), (40, 10, -15))]],
        'nave': [[(0, (-130, 50, 120), (0, 15, 0)), (D, (60, 30, 110), (0, 12, 10))], [(0, (90, 14, 80), (0, 10, 40)), (D, (-30, 18, 90), (-10, 12, 40))],
                 [(0, (-110, 12, 30), (0, 16, -10)), (D, (-80, 20, 60), (20, 14, -10))], [(0, (0, 110, 60), (0, 0, 20)), (D, (40, 70, 20), (0, 5, 30))]],
        'celda': [[(0, (18, 24, 34), (-14, 10, -14)), (D, (6, 16, 20), (-17, 11, -10))], [(0, (0, 30, 60), (0, 20, -20)), (D, (-4, 26, 42), (8, 36, -38))],
                  [(0, (-6, 14, 10), (-17, 11, -10)), (D, (-12, 13, 2), (-17, 11, -10))], [(0, (20, 40, 30), (-10, 5, -10)), (D, (-5, 38, 30), (10, 8, -20))]],
        'servidores': [[(0, (0, 30, 140), (0, 26, 0)), (D, (0, 26, 20), (0, 26, -120))], [(0, (8, 50, -40), (0, 20, -100)), (D, (-6, 14, 60), (0, 30, -40))],
                       [(0, (-8, 20, 0), (14, 30, -20)), (D, (-8, 22, -80), (14, 30, -100))], [(0, (6, 10, 80), (-14, 40, 40)), (D, (6, 40, 80), (-14, 10, 30))]],
    }
    fabrica = {'puerto': E3.diorama_puerto, 'terraza': E3.diorama_terraza, 'nave': E3.diorama_nave, 'servidores': E3.diorama_servidores, 'celda': E3.diorama_celda}
    for tema, dtipo in m.items():
        lista = []
        for j, cam in enumerate(camaras[dtipo]):
            nom = f'3d_d{dtipo}_{j}'
            mp4 = os.path.join(out3, nom + '.mp4'); cache = os.path.join(comun, nom + '.mp4')
            if not os.path.exists(mp4) and os.path.exists(cache):
                import shutil; shutil.copy(cache, mp4)
            if not os.path.exists(mp4):
                dd = os.path.join(out3, nom); E3.render(fabrica[dtipo](dd, cam=cam), dd, mp4, D)
            if not os.path.exists(cache):
                import shutil; shutil.copy(mp4, cache)
            lista.append(_clip(vid, nom, mp4))
        out[tema] = lista
    return out
