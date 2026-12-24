"""MH370 · versión 3D real (D-ESTUDIO-047, 24/12/2026). Misma locución y línea de tiempo que la versión aprobada.
Base 3D: el globo three.js (rutas reales: Kuala Lumpur → IGARI → hacia Pekín, el giro sobre Malasia y el estrecho de Malaca,
el subsatélite de Inmarsat y los siete arcos, el corredor sur, las zonas de búsqueda y los restos en Reunión y el oeste del
Índico) y un mundo nocturno (globo3d/aloha3d.html en modo noche): 777 GENÉRICO sin librea, cabina rotulada RECREACIÓN y
sin pilotos, océano de noche, fondo marino con un sonar remolcado y un estudio con dos grabadoras genéricas.
Veracidad (Muse, 24/12): el giro, los saludos de Inmarsat, el 7.º arco y el flaperón de Reunión (2015) son hechos; lo que pasó
en cabina NO se sabe y ninguna teoría se presenta como hecho. Arcos y trayectorias: esquemas rotulados. Sin caras reales.
Novedad 3D respecto a Erebus: noche física (estrellas, luces de navegación y destellos) y un fondo marino con luz propia del
sonar; en el globo, los siete arcos se trazan uno a uno sincronizados con la palabra.
"""
import math
import escenas as ES0
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja3 as T3

pool = ES0.pool; AFINES = ES0.AFINES; COMODIN = ES0.COMODIN
SOBRE = ['ja_telemetria', 'vj_palabra', 'ja_etiqueta', 'cajanegra', 'ja_rotulo', 'ja_pregunta', 'ja_capitulo', 'progreso', 'vj_bienvenida',
         'ja_suscribir', 'ja_cifra', 'ja_final', 'recreacion', 'llamada', 'ja_cita']
J.M.CONVIVEN |= {('ja9_globo', b) for b in SOBRE} | {(b, 'ja9_globo') for b in SOBRE}
PAG = 'aloha3d.html'
PIE3 = 'RECREACIÓN 3D · AVIÓN GENÉRICO SIN LIBREA · NO SE SABE QUÉ PASÓ EN CABINA'
PIEG = 'RECREACIÓN 3D · TIERRA: NATURAL EARTH · ARCOS Y TRAYECTORIAS: ESQUEMA'
KUL, IGARI, PENANG, MEKAR, PEK, ULT, SUB = T3.KUL, T3.IGARI, T3.PENANG, T3.MEKAR, T3.PEK_DIR, T3.ULTIMO_RADAR, T3.SUBSAT
GIRO = [IGARI, (102.8, 6.2), (101.5, 5.6), PENANG, MEKAR, ULT]
SUR = [ULT, (95.5, 2.0), (95.0, -8.0), (94.0, -20.0), (93.0, -30.0), T3.circulo_geo(SUB, T3.ARCOS[6], 147, 147, 1)[0]]
COLARCO = ['#ffd27a', '#e6be5a', '#ffd27a', '#e6be5a', '#ffd27a', '#e6be5a', '#ff4040']


def arcos(t0, paso, n=7):
    return [dict(pts=[list(q) for q in T3.circulo_geo(SUB, r, *T3.ARCO_SECTOR, n=60)], color=COLARCO[i], t0=t0 + i * paso, t1=t0 + i * paso + paso * 0.9)
            for i, r in enumerate(T3.ARCOS[:n])]


def construir(L):
    esc, ev, cues, golpes = ES0.construir(L)
    t = L.t
    viejos = [e for e in ev if e['tipo'] in V.LLENAS]
    ev = [e for e in ev if e['tipo'] not in V.LLENAS]
    out = []

    def tiempos(e):
        t0 = t(e['en']) + e.get('off', 0.0)
        return t0, (t(e['hasta'], t0) if 'hasta' in e else t0 + e.get('dur', 3.0))

    def base(e):
        return {k: e[k] for k in ('en', 'hasta', 'off', 'dur') if k in e}

    def globo(e, **p):
        d = base(e); d.update(tipo='ja9_globo', p=dict(pie=PIEG, **p)); out.append(d)

    EXT = [((-140, 40, 90), (-60, 20, 140)), ((90, 14, 40), (10, 6, 95)), ((-40, 140, 20), (40, 110, -30)),
           ((-170, 18, 10), (-100, 8, -50)), ((20, -18, 80), (-50, -8, 100)), ((60, 30, -90), (-20, 20, -130))]
    nm = [0]

    def mundo(e, **p):
        # D-047: ningún plano de más de ~5 s; los largos se trocean con cámaras distintas
        t0, t1 = tiempos(e); D = t1 - t0
        n = max(1, math.ceil(D / 5.0)); Dc = D / n
        for j in range(n):
            kk = nm[0]; nm[0] += 1
            q = {}
            for k_, v in p.items():
                if k_ == 'seguir' and callable(v):
                    a, b = EXT[kk % len(EXT)]
                    q[k_] = dict(off_keys=[[0, *a], [Dc, *b]], mira=[0, 0, 0])
                elif callable(v):
                    try:
                        q[k_] = v(Dc, kk)
                    except TypeError:
                        q[k_] = v(Dc)
                else:
                    q[k_] = v
            if 'fov' in q and n > 1:
                f0 = q['fov'][0][1]; q['fov'] = [[0, f0 + (4 if j % 2 else -3)], [Dc, f0 + (-3 if j % 2 else 4)]]
            out.append(dict(tipo='ja9_globo', t=t0 + j * Dc, dur=Dc,
                            p=dict(pagina=PAG, pie=PIE3, noche=True, sin_islas=True, escala=1.7, sin_pasajeros=True, **q)))

    def vuelo(D, x0=-60000, z0=-60000, rumbo=40, v=240, alt=10700):
        dx, dz = math.cos(math.radians(rumbo)), -math.sin(math.radians(rumbo))
        return [[0, x0, alt, z0, rumbo, 0, 1], [D, x0 + dx * v * D, alt, z0 + dz * v * D, rumbo, 0, 1]]

    n_ext = [0]
    for e in viejos:
        ty = e['tipo']; p = e.get('p', {}); t0, t1 = tiempos(e); D = t1 - t0; i = len(out)
        if ty == 'jm_mapa':
            fase = p.get('fase', 'ruta')
            if fase in ('ruta', 'giro'):
                lin = [dict(pts=[list(q) for q in [KUL, IGARI, PEK]], color='#3fd0ff', t0=0.3, t1=2.2 if fase == 'ruta' else 0.8)]
                if fase == 'giro':
                    lin.append(dict(pts=[list(q) for q in GIRO], color='#ff40b4', t0=0.9, t1=min(D - 0.5, 4.5)))
                globo(e, ruta=GIRO if fase == 'giro' else [KUL, IGARI], gc=False, sin_ruta=True, avion=[[0, 0.0], [1, 0.95]], escala_avion=0.004, alt_vis=0.003,
                      lineas=lin, cam=[[0, 101.5, 4.0, 0.55, 20, 0], [1, 100.0 if fase == 'giro' else 103.0, 5.8, 0.32, 35, 330 if fase == 'giro' else 20]],
                      puntos=[dict(lonlat=KUL, codigo='KUL', nombre='KUALA LUMPUR'), dict(lonlat=IGARI, codigo='IGARI', nombre='ÚLTIMO CONTACTO · 01:19')] +
                             ([dict(lonlat=PENANG, codigo='PENANG', nombre=''), dict(lonlat=ULT, codigo='02:22', nombre='ÚLTIMO ECO DE RADAR', color=(255, 60, 60))] if fase == 'giro' else []),
                      esc_pin=0.8, hud=dict(datos=p.get('titulo', '8 MAR 2014 · MH370 · BOEING 777 · AVIÓN GENÉRICO')))
            elif fase == 'arcos':
                lin = arcos(0.3, min(0.9, max(0.35, (D - 1.0) / 8)))
                if p.get('sur'):
                    lin.append(dict(pts=[list(q) for q in SUR], color='#ff40b4', t0=min(D * 0.55, 3.6), t1=min(D - 0.3, 6.6)))
                globo(e, ruta=(SUB, (95, -30)), sin_ruta=True, sin_avion=True, avion=[[0, 0], [1, 0]], lineas=lin,
                      cam=[[0, 80 + (i % 3) * 4, -2, 1.6, 0, 0], [1, 88, -14, 1.25, 15, 10]],
                      puntos=[dict(lonlat=SUB, codigo='INMARSAT', nombre='BAJO EL SATÉLITE'), dict(lonlat=KUL, codigo='KUL', nombre='')], esc_pin=1.4,
                      hud=dict(datos=p.get('titulo', 'SIETE SALUDOS · SIETE ARCOS (ESQUEMA)')))
            elif fase == 'busqueda':
                globo(e, ruta=(SUB, (95, -30)), sin_ruta=True, sin_avion=True, avion=[[0, 0], [1, 0]], lineas=arcos(0.0, 0.05)[6:],
                      cam=[[0, 100, 8, 1.4, 0, 0], [1, 96, -24, 1.2, 15, 0]],
                      puntos=[dict(lonlat=(103, 8), codigo='1', nombre='GOLFO DE TAILANDIA'), dict(lonlat=(99, 3), codigo='2', nombre='MALACA'),
                              dict(lonlat=(94, 10), codigo='3', nombre='ANDAMÁN'), dict(lonlat=(95, -30), codigo='4', nombre='SUR DEL ÍNDICO', color=(255, 60, 60))], esc_pin=1.4,
                      hud=dict(datos='DÓNDE SE BUSCÓ'))
            else:   # restos
                globo(e, ruta=((92, -35), T3.REUNION), sin_ruta=True, sin_avion=True, avion=[[0, 0], [1, 0]], lineas=arcos(0.0, 0.05)[6:],
                      cam=[[0, 70, -25, 1.3, 0, 0], [1, 56, -21, 0.45 if 'cams' in p else 0.9, 25, 0]],
                      puntos=[dict(lonlat=T3.REUNION, codigo='REUNIÓN', nombre='FLAPERÓN · JULIO 2015', color=(255, 196, 40))] +
                             [dict(lonlat=ll, codigo='', nombre=lab) for ll, lab in T3.RESTOS[1:] if lab], esc_pin=1.3,
                      hud=dict(datos='LO QUE TRAJO EL MAR'))
        elif ty == 'jm_radar':
            mil = p.get('modo') == 'militar'
            mundo(e, avion=lambda D: vuelo(D, rumbo=40 if not mil else 220), seguir=lambda D, k=i: dict(off_keys=[[0, -140, 40, 90 - (k % 3) * 60], [D, -90, 25, 120 - (k % 3) * 60]], mira=[0, 0, 0]),
                  fov=[[0, 40]])
        elif ty == 'jm_pulsos':
            globo(e, ruta=(SUB, (95, -30)), sin_ruta=True, sin_avion=True, avion=[[0, 0], [1, 0]],
                  lineas=[dict(pts=[list(q) for q in T3.circulo_geo(SUB, r, 0, 360, 120)], color='#3fd0ff', t0=0.2 + k * 1.1, t1=1.0 + k * 1.1, grosor=0.0011) for k, r in enumerate([8, 16, 24])],
                  cam=[[0, 64.5, 0, 2.6, 0, 0], [1, 72, -4, 2.0, 10, 0]], puntos=[dict(lonlat=SUB, codigo='INMARSAT 3-F1', nombre='SATÉLITE SOBRE EL ÍNDICO')], esc_pin=1.6,
                  hud=dict(datos='UN SALUDO POR HORA · SIN POSICIÓN'))
        elif ty in ('jm_faro', 'jm_doppler'):
            lin = arcos(0.3, 0.4)
            if ty == 'jm_doppler':
                lin += [dict(pts=[list(q) for q in [ULT, (92, 15), (88, 30), (85, 40)]], color='#8094a8', t0=1.0, t1=2.5),
                        dict(pts=[list(q) for q in SUR], color='#ff40b4', t0=2.6, t1=4.5)]
            globo(e, ruta=(SUB, (95, -30)), sin_ruta=True, sin_avion=True, avion=[[0, 0], [1, 0]], lineas=lin, cam=[[0, 90, 10, 1.7, 0, 0], [1, 92, -8, 1.4, 15, 0]],
                  puntos=[dict(lonlat=SUB, codigo='INMARSAT', nombre='')], esc_pin=1.4,
                  hud=dict(datos='NORTE O SUR: EL EFECTO DOPPLER' if ty == 'jm_doppler' else 'A QUÉ DISTANCIA, NO EN QUÉ DIRECCIÓN'))
        elif ty in ('jm_fondo', 'jm_superficies'):
            mundo(e, fondo=True, sin_avion=True, avion=[[0, 0, -5000, 0, 0, 0, 0]], escala_avion=bool(p.get('avion')),
                  sonar=lambda D, k=0: [[0, -60 - (k % 3) * 40, 0], [D, 60 + D * 3, 0]],
                  cam=lambda D, k=0: [[0, -260 + (k % 3) * 60, 860 + (k % 2) * 60, 400 - (k % 2) * 820, -80 + (k % 3) * 30, 450, 0], [D, 40 + (k % 3) * 60, 760 + (k % 2) * 60, 330 - (k % 2) * 660, 60 + (k % 3) * 30, 450, 0]], fov=[[0, 55]])
        elif ty == 'jm_grabadoras':
            mundo(e, estudio=True, grabadoras=True, sin_avion=True, avion=[[0, 0, -5000, 0, 0, 0, 0]], cam=lambda D, k=0: [[0, -1.8 + (k % 2) * 3.6, 3.8, 5.5 - (k % 3), 0, 3, 2], [D, 1.8 - (k % 2) * 3.6, 3.5, 5.0 - (k % 3), 0, 3, 2]], fov=[[0, 40]])
        elif ty == 'vj_cabina':
            mundo(e, avion=lambda D: vuelo(D), local=True, cam=lambda D, k=0: [[[0, 12.2, 0.6, 0.15, 16, 0.4, -0.3], [D, 12.6, 0.55, -0.3, 14, 0.2, 1.4]], [[0, 11.8, 0.7, -0.4, 15, 0.1, 0.0], [D, 12.4, 0.6, 0.4, 15, 0.5, -1.2]], [[0, 12.8, 0.5, 0.5, 13, 0.3, 2.0], [D, 12.3, 0.65, -0.2, 16, 0.3, 0.3]]][k % 3],
                  fov=[[0, 60]])
        elif ty in ('vj_vuelo', 'ja_ficha_avion'):
            mundo(e, avion=lambda D: vuelo(D), seguir=lambda D: dict(off_keys=[[0, 70, 12, 45], [D, 20, 8, 80]], mira=[0, 0, 0]), fov=[[0, 38]])
            if ty == 'ja_ficha_avion':
                ev.append(dict(tipo='ja_rotulo', en=e['en'], off=0.8, dur=min(5.0, D - 0.8),
                               p=dict(lineas=[p.get('titulo', 'BOEING 777-200ER')] + [(f'{a}: {b}', J.CYAN) for a, b in p.get('filas', [])], y=170, size=70, stagger=0.5, fondo=False)))
        elif ty == 'ja_informe':
            mundo(e, sin_avion=True, avion=[[0, 0, -5000, 0, 0, 0, 0]], cam=lambda D, k=0: [[0, -40 + (k % 3) * 40, 25 + (k % 2) * 15, 0, 900, 5, 300 - (k % 4) * 150], [D, 20 + (k % 3) * 40, 18 + (k % 2) * 15, 20, 900, 8, 200 - (k % 4) * 150]], fov=[[0, 50]])
            if p.get('conclusion'):
                ev.append(dict(tipo='ja_rotulo', en=e['en'], off=1.0, dur=min(4.5, D - 1.0),
                               p=dict(lineas=[(x, J.AMB) for x in p['conclusion']], y=180, size=90, stagger=0.5, fondo=False)))
        else:   # jp_fichas y cualquier otro: globo con todo lo que se sabe
            globo(e, ruta=(KUL, IGARI), sin_ruta=True, sin_avion=True, avion=[[0, 0], [1, 0]],
                  lineas=[dict(pts=[list(q) for q in [KUL, IGARI]], color='#3fd0ff', t0=0.2, t1=0.8), dict(pts=[list(q) for q in GIRO], color='#ff40b4', t0=0.8, t1=1.6)] + arcos(1.6, 0.3),
                  cam=lambda D=None: [[0, 101, 5, 0.9, 10, 0], [1, 88, -14, 1.5, 0, 0]] if False else [[0, 101, 5, 0.9, 10, 0], [1, 88, -14, 1.5, 0, 0]],
                  puntos=[dict(lonlat=KUL, codigo='KUL', nombre=''), dict(lonlat=T3.REUNION, codigo='REUNIÓN', nombre='2015', color=(255, 196, 40))], esc_pin=1.2,
                  hud=dict(datos='LO QUE SABEMOS'))
    # fijar las cámaras-lambda del caso «else» (se evalúan aquí)
    for d in out:
        if callable(d['p'].get('cam')):
            d['p']['cam'] = d['p']['cam']()
        if 'pagina' not in d['p'] and len(d['p'].get('cam', [])) == 2:
            t0 = t(d['en']) + d.get('off', 0.0)
            D = (t(d['hasta'], t0) if 'hasta' in d else t0 + d.get('dur', 3.0)) - t0
            n = math.ceil(D / 4.5)
            if n >= 2:
                A, B = d['p']['cam']; ks = []
                for j in range(n + 1):
                    f = j / n; sg = (1 if j % 2 else -1) if 0 < j < n else 0
                    k_ = [f] + [A[c] + (B[c] - A[c]) * f for c in range(1, len(A))]
                    k_[1] += 5 * sg; k_[3] *= (1 + 0.12 * sg); k_[4] += 8 * sg
                    ks.append(k_)
                d['p']['cam'] = ks

    def _iv(d):
        if 't' in d:
            return d['t'], d['t'] + d['dur']
        a = t(d['en']) + d.get('off', 0.0)
        return a, (t(d['hasta'], t(d['en'])) if 'hasta' in d else a + d.get('dur', 3.0))
    # D-047: nunca dos globos seguidos sin respiro: los últimos 3,4 s de un globo largo que va pegado a otro
    # pasan a un plano 3D distinto (exterior nocturno u océano), con las líneas ya dibujadas
    ivs = sorted([(_iv(d), d) for d in out], key=lambda x: x[0][0])
    ins = 0
    for (a0, a1), d in ivs:
        if 'pagina' in d['p']:
            continue
        sig = [dd for (b0, b1), dd in ivs if abs(b0 - a1) < 0.3]
        if not sig or 'pagina' in sig[0]['p']:
            continue
        DA = a1 - a0
        Dc = 3.4 if DA >= 6.5 else (DA if DA <= 3.2 else 2.4)
        if Dc < DA:
            for k_ in ('en', 'hasta', 'off'):
                d.pop(k_, None)
            d['t'] = a0; d['dur'] = DA - Dc
        else:
            out.remove(d)
        m = ins % 2
        if m == 0:
            a, b = EXT[(ins * 3) % len(EXT)]
            p = dict(pagina=PAG, pie=PIE3, noche=True, sin_islas=True, escala=1.7, sin_pasajeros=True, avion=vuelo(Dc),
                     seguir=dict(off_keys=[[0, *a], [Dc, *b]], mira=[0, 0, 0]), fov=[[0, 36], [Dc, 42]])
        else:
            p = dict(pagina=PAG, pie=PIE3, noche=True, sin_islas=True, sin_avion=True, avion=[[0, 0, -5000, 0, 0, 0, 0]],
                     cam=[[0, -30 + (ins % 3) * 30, 22, 0, 900, 0, 260], [Dc, 30 + (ins % 3) * 30, 34, 10, 900, 0, 120]], fov=[[0, 50]])
        out.append(dict(tipo='ja9_globo', t=a1 - Dc, dur=Dc, p=p)); ins += 1

    # huecos: alternar exterior nocturno, océano y globo
    ocup = sorted([_iv(d) for d in out])
    fin = L.fin + 32.0; libres = []; cur = 0.3
    for a, b in ocup:
        if a > cur + 0.4:
            libres.append((cur, a))
        cur = max(cur, b)
    if fin > cur + 0.4:
        libres.append((cur, fin))
    globos_lim = [x for d in out if 'pagina' not in d['p'] for x in _iv(d)]
    k = 0
    for a, b in libres:
        n = max(1, math.ceil((b - a) / 6.0)); paso = (b - a) / n
        for j in range(n):
            ta = a + j * paso; D = paso; m = k % 3
            if m == 2 and any(abs(x - ta) < 0.4 or abs(x - (ta + D)) < 0.4 for x in globos_lim):
                m = 0
            if m == 0:
                p = dict(pagina=PAG, pie=PIE3, noche=True, sin_islas=True, escala=1.7, sin_pasajeros=True,
                         avion=[[0, -60000, 10700, -60000, 40, 0, 1], [D, -60000 + 184 * D, 10700, -60000 - 154 * D, 40, 0, 1]],
                         seguir=dict(off_keys=[[0, -120, 30, -80 + (k % 4) * 50], [D, -80, 20, -40 + (k % 4) * 50]], mira=[0, 0, 0]), fov=[[0, 40]])
            elif m == 1:
                p = dict(pagina=PAG, pie=PIE3, noche=True, sin_islas=True, sin_avion=True, avion=[[0, 0, -5000, 0, 0, 0, 0]],
                         cam=[[0, 0, 30 + (k % 3) * 20, 0, 900, 0, 300 - (k % 4) * 150], [D, 40, 25 + (k % 3) * 20, 10, 900, 0, 200 - (k % 4) * 150]], fov=[[0, 50]])
            else:
                p = dict(pie=PIEG, ruta=(SUB, (95, -30)), sin_ruta=True, sin_avion=True, avion=[[0, 0], [1, 0]], lineas=arcos(0.0, 0.05),
                         cam=[[0, 85 + k % 7, -10, 1.5, 0, 0], [1, 90 + k % 5, -16, 1.3, 15, 10]], puntos=[dict(lonlat=SUB, codigo='INMARSAT', nombre='')], esc_pin=1.4,
                         hud=dict(datos='EL 7.º ARCO'))
            out.append(dict(tipo='ja9_globo', t=ta, dur=D, p=p)); k += 1
    return esc, ev + out, cues, golpes
