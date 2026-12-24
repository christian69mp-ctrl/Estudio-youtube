"""Polizones en el tren de aterrizaje · versión 3D real (D-ESTUDIO-047, 24/12/2026). Misma locución y línea de tiempo que la versión aprobada.
Base 3D: mundo three.js propio (globo3d/polizones3d.html): bimotor de fuselaje ancho GENÉRICO sin librea, tren de 6 ruedas que se
recoge, CORTE en rayos X del vientre con el hueco del tren y el poco espacio libre (ESQUEMA), aeropuerto y ciudad esquemáticos; estudio
de datos (columnas 3D de altura, temperatura y oxígeno con los valores aproximados de la versión aprobada, indicador del tren en cabina,
fichas abstractas para las proporciones y un maniquí esquemático sin rostro para el frío). Más el globo three.js con las rutas reales.
Veracidad (Muse, 24/12): víctimas reales → sin caras, sin nombres de menores, sin recrear muertes; hipotermia e hipoxia con datos,
nunca con dramatización gráfica. Ninguna figura humana cae ni aparece herida; las personas solo existen como fichas abstractas.
Novedad 3D: el corte en rayos X (el fuselaje pasa a malla y el hueco del tren se ilumina por dentro mientras la pata sube).
"""
import math
import escenas as ES0
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja2  # noqa: F401  (registra los jp_*)
import tecnica_ja9 as G

pool = ES0.pool; AFINES = ES0.AFINES; COMODIN = ES0.COMODIN
SOBRE = ['ja_telemetria', 'vj_palabra', 'ja_etiqueta', 'cajanegra', 'ja_rotulo', 'ja_pregunta', 'ja_capitulo', 'progreso', 'vj_bienvenida',
         'ja_suscribir', 'ja_cifra', 'ja_final', 'recreacion', 'llamada', 'ja_cita', 'ja_altimetro', 'ja9_subtitulo']
J.M.CONVIVEN |= {('ja9_globo', b) for b in SOBRE} | {(b, 'ja9_globo') for b in SOBRE}
PAG = 'polizones3d.html'
PIE3 = 'RECREACIÓN 3D · AVIÓN GENÉRICO SIN LIBREA · HUECO DEL TREN: ESQUEMA'
PIED = 'ESQUEMA · VALORES APROXIMADOS · FAA, ESTUDIO DE 1996'
PIEG = 'RECREACIÓN 3D · TIERRA: NATURAL EARTH · RUTAS ORIENTATIVAS'
ABV = (7.263, 9.007); NBO = (36.93, -1.32); LHR = (-0.45, 51.47); JNB = (28.24, -26.14); AMS = (4.76, 52.31)
SJC = (-121.93, 37.36); OGG = (-156.43, 20.90); KBL = (69.21, 34.56); DEL = (77.10, 28.56)
ORD = (-87.9, 41.98); FLA = (-81.5, 28.0); CLT = (-80.94, 35.21)
IPA = {}
EXT = [((-80, 12, 60), (-60, 8, 70)), ((60, -10, 70), (30, -14, 80)), ((-110, 30, -30), (-90, 20, -60)), ((20, -25, -60), (-20, -20, -70)),
       ((-40, 4, 90), (-70, 6, 80))]
RX = [((-9, -7, 3), (-5, -7.5, 5)), ((4, -8, 6), (-1, -7, 7)), ((-6, -6, -5), (-2, -6.5, -6))]


def construir(L):
    esc, ev, cues, golpes = ES0.construir(L)
    t = L.t
    viejos = [e for e in ev if e['tipo'] in V.LLENAS]
    ev = [e for e in ev if e['tipo'] not in V.LLENAS]
    out = []

    def tiempos(e):
        t0 = t(e['en']) + e.get('off', 0.0)
        return t0, (t(e['hasta'], t0) if 'hasta' in e else t0 + e.get('dur', 3.0))

    def iv(d):
        if 't' in d:
            return d['t'], d['t'] + d['dur']
        return tiempos(d)

    nm = [0]

    def plano(t0, D, gen, maxd=5.0):
        n = max(1, math.ceil(D / maxd)); Dc = D / n
        for j in range(n):
            k = nm[0]; nm[0] += 1
            base = dict(pagina=PAG, pie=PIE3); base.update(gen(Dc, k, j, n))
            out.append(dict(tipo='ja9_globo', t=t0 + j * Dc, dur=Dc, p=base))

    # ---- tipos de toma
    def ext(Dc, k, j, n, alt=10000, tren=(0, 0), cab=2, nubes='abajo', aero=False, ciudad=False, gris=False, oceano=False, v=240):
        a, b = EXT[k % len(EXT)]
        return dict(avion=[[0, 0, alt, 0, 0, 0, cab], [Dc, v * Dc, alt + (25 * Dc if cab > 4 else 0), 0, 0, 0, cab]], tren=[[0, tren[0]], [Dc, tren[1]]],
                    seguir=dict(off_keys=[[0, *a], [Dc, *b]], mira=[0, -2, 0]), nubes=nubes, aeropuerto=aero, ciudad=ciudad, gris=gris, oceano=oceano, fov=[[0, 40], [Dc, 36]])

    def despegue(Dc, k, j, n, tren=(1, 0.4)):
        offs = [[[0, -40, -6, 50], [Dc, -24, -8, 48]], [[0, 60, -4, 40], [Dc, 40, -6, 46]], [[0, -70, 2, -30], [Dc, -50, 0, -40]]][k % 3]
        x0 = -600 + 80 * k % 300
        return dict(aeropuerto=True, nubes='arriba', avion=[[0, x0, 40 + 60 * j, 0, 0, 0, 9], [Dc, x0 + 85 * Dc, 40 + 60 * j + 22 * Dc, 0, 0, 0, 9]],
                    tren=[[0, tren[0]], [Dc, tren[1]]], seguir=dict(off_keys=offs, mira=[0, -2, 0]), fov=[[0, 42], [Dc, 38]])

    def corte(Dc, k, j, n, tren=(0.4, 0.0), hueco=(0.0, 1.0)):
        a, b = RX[k % len(RX)]
        return dict(avion=[[0, 0, 3000, 0, 0, 0, 2], [Dc, 230 * Dc, 3000, 0, 0, 0, 2]], tren=[[0, tren[0]], [Dc, tren[1]]], corte=[[0, 1]],
                    hueco=[[0, hueco[0]], [Dc, hueco[1]]], seguir=dict(off_keys=[[0, *a], [Dc, *b]], mira=[-2, -2.5, 1]), fov=[[0, 55], [Dc, 50]])

    def columnas(Dc, k, j, n, a0=0, a1=11000, crono=0.0, descenso=False):
        fr, fr2 = j / n, (j + 1) / n
        cams = [[[0, -2, 6, 16, 0, 4.5, 0], [Dc, 2, 6, 15, 0, 4.5, 0]], [[0, -9, 5, 11, -1, 4.5, 0], [Dc, -7, 6, 13, 0, 4.5, 0]], [[0, 8, 7, 12, 1, 4.5, 0], [Dc, 5, 6, 14, 0, 4.5, 0]]]
        return dict(pie=PIED, estudio='columnas', avion=[[0, 0, -5000, 0, 0, 0, 0]], col=dict(alt=[[0, a0 + (a1 - a0) * fr], [Dc, a0 + (a1 - a0) * fr2]], crono=[[0, crono]], descenso=descenso),
                    cam=cams[k % 3], fov=[[0, 45]])

    def indicador(Dc, k, j, n):
        return dict(pie='ESQUEMA · NO ES UN PANEL REAL', estudio='indicador', avion=[[0, 0, -5000, 0, 0, 0, 0]], tren=[[0, 1], [Dc * 0.5, 0]],
                    cam=[[0, -1.2, 3.6, 7.5, 0, 3, 0], [Dc, 1.2, 3.3, 6.2, 0, 3, 0]], fov=[[0, 45]])

    def fichas(Dc, k, j, n, nn=4, vivos=1, titulo=''):
        cams = [[[0, 0, 5, 9, 0, 1.8, 0], [Dc, 1.5, 4.5, 8, 0, 1.8, 0]], [[0, -6, 3, 6, 0, 1.5, 0], [Dc, -4, 3.5, 8, 0, 1.5, 0]]]
        if nn > 6:
            cams = [[[0, 0, 9, 14, 0, 1.5, 0], [Dc, 2, 8, 12, 0, 1.5, 0]], [[0, -8, 6, 10, 0, 1.5, 0], [Dc, -5, 7, 12, 0, 1.5, 0]]]
        return dict(pie='ESQUEMA · PROPORCIONES: FAA, ESTUDIO DE 1996', estudio='fichas', fichas=dict(n=nn, vivos=vivos, t=[[0, 0 if j == 0 else 1], [Dc * 0.8, 1]], titulo=titulo),
                    avion=[[0, 0, -5000, 0, 0, 0, 0]], cam=cams[k % 2], fov=[[0, 45]])

    def cuerpo(Dc, k, j, n):
        return dict(pie=PIED, estudio='cuerpo', frio=[[0, j / n], [Dc, (j + 1) / n]], avion=[[0, 0, -5000, 0, 0, 0, 0]],
                    cam=[[0, -2 + 3 * (k % 2), 4, 10, 0, 3.5, 0], [Dc, 2 - 3 * (k % 2), 4.2, 9, 0, 3.5, 0]], fov=[[0, 45]])

    def globo(t0, D, ruta, puntos, cam, hud, lineas=None):
        p = dict(pie=PIEG, ruta=ruta, gc=True, sin_ruta=bool(lineas), avion=[[0, 0.0], [0.15, 0.0], [0.85, 1.0], [1, 1.0]], t_ruta0=0.3, t_ruta=min(4.0, D - 0.5),
                 cam=cam, puntos=puntos, escala_avion=0.01, alt_vis=0.006, esc_rot=1.0, grosor=0.0012, esc_pin=0.9, hud=dict(datos=hud))
        if lineas:
            p.update(lineas=lineas, sin_avion=True)
        out.append(dict(tipo='ja9_globo', t=t0, dur=D, p=p))

    # ---- sustitución de las escenas antiguas
    for e in viejos:
        ty = e['tipo']; p = e.get('p', {}); t0, t1 = tiempos(e); D = t1 - t0
        if D <= 0.2:
            continue
        if ty == 'jp_tren':
            fase = p.get('fase', 'sube')
            if fase == 'sube' and t0 < 5:      # gancho: despegue y, en rayos X, la rueda que se mete
                h = min(3.6, D * 0.45)
                plano(t0, h, lambda Dc, k, j, n: despegue(Dc, k, j, n, tren=(1.0, 0.55)), maxd=4.0)
                plano(t0 + h, D - h, lambda Dc, k, j, n: corte(Dc, k, j, n, tren=(0.55 - 0.55 * j / n, 0.55 - 0.55 * (j + 1) / n), hueco=(0.0, 0.0)), maxd=4.0)
            elif fase == 'sube':                # el único rincón libre
                plano(t0, D, lambda Dc, k, j, n: corte(Dc, k, j, n, tren=(1.0 - j / n, 1.0 - (j + 1) / n), hueco=(j / n, (j + 1) / n)), maxd=4.5)
            elif 'LONDRES' in str(p.get('aviso', '')) or 'CLAPHAM' in str(p.get('aviso', '')):
                plano(t0, D, lambda Dc, k, j, n: ext(Dc, k, j, n, alt=700 - 120 * j, tren=(j / n, (j + 1) / n), cab=-3, nubes='arriba', ciudad=True, gris=True, v=80), maxd=4.0)
            else:                               # 1970: las compuertas se abren (sin figura humana)
                plano(t0, D, lambda Dc, k, j, n: despegue(Dc, k, j, n, tren=(0.6, 1.0)), maxd=4.0)
        elif ty == 'jp_siluetas':
            tit = p.get('titulo', '3 DE CADA 4 MUEREN')
            if '11' in tit:
                plano(t0, D, lambda Dc, k, j, n: fichas(Dc, k, j, n, nn=11, vivos=5, titulo='11 CASOS · 5 SOBREVIVEN'), maxd=4.5)
            else:
                plano(t0, D, lambda Dc, k, j, n: fichas(Dc, k, j, n, nn=4, vivos=1, titulo=tit), maxd=4.5)
        elif ty == 'jp_pruebas':
            seg = D / 3
            for i, (txt, gen) in enumerate([('1 · EL HUECO', lambda Dc, k, j, n: corte(Dc, k, j, n, tren=(1, 0.2), hueco=(0, 1))),
                                            ('2 · FRÍO Y FALTA DE OXÍGENO', lambda Dc, k, j, n: ext(Dc, k, j, n)),
                                            ('3 · AL BAJAR EL TREN', lambda Dc, k, j, n: ext(Dc, k, j, n, alt=600, tren=(0, 1), cab=-3, nubes='arriba', ciudad=True, gris=True, v=80))]):
                plano(t0 + i * seg, seg, gen, maxd=4.5)
                ev.append(dict(tipo='ja_rotulo', t=t0 + i * seg + 0.2, dur=seg - 0.4, p=dict(lineas=[('PRUEBA ' + txt.split(' · ')[0], J.AMB), txt.split(' · ')[1]], y=170, size=90, stagger=0.4, fondo=False)))
        elif ty == 'jp_indicador':
            plano(t0, D, indicador, maxd=4.5)
        elif ty == 'jp_altura':
            if p.get('descenso'):
                plano(t0, D, lambda Dc, k, j, n: columnas(Dc, k, j, n, a0=11000, a1=0, descenso=True), maxd=4.5)
            elif p.get('crono'):
                plano(t0, D, lambda Dc, k, j, n: columnas(Dc, k, j, n, a0=11000, a1=11000, crono=1.0), maxd=4.5)
            else:
                hh = p.get('hasta', 11000)
                plano(t0, D, lambda Dc, k, j, n: columnas(Dc, k, j, n, a0=0, a1=hh), maxd=4.5)
        elif ty == 'jp_cuerpo':
            plano(t0, D, cuerpo, maxd=4.5)
        elif ty == 'jp_fichas':
            items = p.get('items', [])
            if p.get('titulo') == 'LA LISTA SIGUE':
                seg = D / max(1, len(items)); pins = [(ORD, OGG, 'CHICAGO → MAUI'), (FLA, FLA, 'FLORIDA'), (CLT, CLT, 'CHARLOTTE')]
                for i, (f, txt, col) in enumerate(items):
                    a, b, nom = pins[i % len(pins)]
                    globo(t0 + i * seg, seg, [list(a), list(b)] if a != b else [list(a), [a[0] + 0.3, a[1] + 0.3]],
                          [dict(lonlat=b, codigo=f, nombre=nom, color='#ff5a50')], [[0, a[0] - 8, a[1] - 4, 0.9, 15, 0], [1, b[0] - 2, b[1] - 2, 0.6, 30, 15]], 'LA LISTA SIGUE')
                    ev.append(dict(tipo='ja_rotulo', t=t0 + i * seg + 0.2, dur=seg - 0.4, p=dict(lineas=[(f, J.RED), txt], y=170, size=80, stagger=0.4, fondo=False)))
            else:                                # Londres: el hueco, ya en tierra (sin persona)
                plano(t0, D, lambda Dc, k, j, n: corte(Dc, k, j, n, tren=(1, 1), hueco=(1, 1)), maxd=4.0)
                seg = D / max(1, len(items))
                for i, (f, txt, col) in enumerate(items):
                    ev.append(dict(tipo='ja_rotulo', t=t0 + i * seg + 0.1, dur=max(0.8, seg - 0.2), p=dict(lineas=[(f, col), txt], y=170, size=80, stagger=0.3, fondo=False)))
        elif ty == 'vj_vuelo':
            if p.get('modo') == 'oceano':
                plano(t0, D, lambda Dc, k, j, n: ext(Dc, k, j, n, alt=11000, oceano=True, nubes='abajo'), maxd=4.5)
            else:
                plano(t0, D, lambda Dc, k, j, n: ext(Dc, k, j, n, alt=600 + 2500 * j, tren=(0, 0), cab=8, nubes='arriba'), maxd=4.5)
        else:
            plano(t0, D, ext)

    # ---- globos con las rutas de cada caso (bajo los rótulos de fecha)
    def fr(a, b):
        return t(a), t(b) - t(a)
    a, d = fr('El diecinueve de diciembre', 'Para sobrevivir ahí dentro')
    out.append(dict(tipo='ja9_globo', t=a, dur=d, p=dict(pie=PIEG, ruta=[list(ABV), [ABV[0] + 0.01, ABV[1] + 0.01]], gc=False, sin_ruta=True, sin_avion=True, avion=[[0, 0]],
                    cam=[[0, -10, 25, 1.6, 0, 0], [0.6, 4, 12, 0.35, 20, 0], [1, 7.2, 8.6, 0.12, 40, 15]],
                    puntos=[dict(lonlat=ABV, codigo='ABUYA', nombre='NIGERIA · 19 DIC 2026', color='#ff4040')], esc_pin=0.6,
                    hud=dict(datos='19 DIC 2026 · AEROPUERTO DE ABUYA · CONFIRMADO POR LA FAAN'))))
    a, d = fr('El treinta de junio', 'Cuando el avión bajó el tren')
    globo(a, d, [list(NBO), list(LHR)], [dict(lonlat=NBO, codigo='NBO', nombre='NAIROBI'), dict(lonlat=LHR, codigo='LHR', nombre='LONDRES · 30 JUN 2019')],
          [[0, 30, 10, 1.6, 0, 0], [1, 10, 40, 1.1, 20, 10]], '30 JUN 2019 · NAIROBI → LONDRES')
    a, d = fr('Enero de dos mil veintidós', 'Y en el hueco de la rueda delantera')
    globo(a, d, [list(JNB), list(NBO), list(AMS)], [dict(lonlat=JNB, codigo='JNB', nombre='JOHANNESBURGO'), dict(lonlat=NBO, codigo='NBO', nombre='NAIROBI'),
                                                   dict(lonlat=AMS, codigo='AMS', nombre='ÁMSTERDAM · ENE 2022')], [[0, 28, -10, 1.8, 0, 0], [1, 12, 30, 1.4, 20, 10]], 'ENE 2022 · 747 DE CARGA · MÁS DE 11 HORAS')
    a, d = fr('No es el único', 'Cinco horas y media de vuelo')
    globo(a, d, [list(SJC), list(OGG)], [dict(lonlat=SJC, codigo='SJC', nombre='SAN JOSÉ (CALIFORNIA)'), dict(lonlat=OGG, codigo='OGG', nombre='MAUI · ABR 2014')],
          [[0, -130, 32, 1.2, 0, 0], [1, -145, 26, 0.9, 20, 10]], 'ABR 2014 · SAN JOSÉ → MAUI · 5 H 30 MIN')
    a, d = fr('Y en septiembre de dos mil veinticinco', 'Según la prensa india')
    globo(a, d, [list(KBL), list(DEL)], [dict(lonlat=KBL, codigo='KBL', nombre='KABUL'), dict(lonlat=DEL, codigo='DEL', nombre='DELHI · SEP 2025')],
          [[0, 70, 33, 0.8, 0, 0], [1, 74, 30, 0.5, 25, 10]], 'SEP 2025 · KABUL → DELHI · ≈ 94 MIN')
    # los globos nuevos mandan: lo que se solape con ellos se recorta
    nuevos = [iv(d) for d in out if 'pagina' not in d['p']]
    keep = []
    for d in out:
        if 'pagina' not in d['p']:
            keep.append(d); continue
        a0, a1 = iv(d)
        if any(a0 < g1 - 0.05 and a1 > g0 + 0.05 for g0, g1 in nuevos):
            continue
        keep.append(d)
    out[:] = keep

    # ---- huecos: crucero sobre nubes, rayos X, columnas, despegue
    occ = sorted(iv(d) for d in out)
    fin = L.fin + 32.0; libres = []; cur = 0.3
    for a, b in occ:
        if a > cur + 0.4:
            libres.append((cur, a))
        cur = max(cur, b)
    if fin > cur + 0.4:
        libres.append((cur, fin))
    gens = [ext, lambda Dc, k, j, n: corte(Dc, k, j, n, tren=(0, 0), hueco=(1, 1)), ext, lambda Dc, k, j, n: ext(Dc, k, j, n, alt=11000, oceano=True)]
    m = 0
    for a, b in libres:
        n = max(1, math.ceil((b - a) / 5.0)); paso = (b - a) / n
        for j in range(n):
            plano(a + j * paso, paso, gens[m % len(gens)]); m += 1

    # ---- D-047: nada de rachas largas del mismo tipo de toma
    def tipo(p):
        if 'pagina' not in p: return 'globo'
        if p.get('estudio'): return 'est-' + p['estudio']
        if p.get('corte'): return 'corte'
        return 'ext'
    out.sort(key=lambda d: iv(d)[0])
    prev, ini = None, 0.0
    for d in out:
        a, b = iv(d); ty = tipo(d['p'])
        if ty == prev and a - ini >= 7.0 and a > 12 and ty != 'globo':
            Dc = b - a; k = nm[0]; nm[0] += 1
            alt = corte(Dc, k, 0, 1, tren=(0, 0), hueco=(1, 1)) if ty != 'corte' else ext(Dc, k, 0, 1)
            base = dict(pagina=PAG, pie=PIE3); base.update(alt); d['p'] = base; ty = tipo(base); ini = a
        elif ty != prev:
            ini = a
        prev = ty

    for d in out:   # globos largos: la cámara cambia de rumbo cada ~4,5 s
        cam = d['p'].get('cam')
        if 'pagina' in d['p'] or not cam or len(cam) != 2:
            continue
        a, b = iv(d); nn = math.ceil((b - a) / 4.5)
        if nn >= 2:
            A, B = cam; ks = []
            for j in range(nn + 1):
                f = j / nn; sg = (1 if j % 2 else -1) if 0 < j < nn else 0
                k_ = [f] + [A[c] + (B[c] - A[c]) * f for c in range(1, len(A))]
                k_[1] += 4 * sg; k_[3] *= (1 + 0.12 * sg); k_[4] += 8 * sg
                ks.append(k_)
            d['p']['cam'] = ks

    ev += G.eventos_subtitulo(L, 0.0, t('El diecinueve de diciembre'), clave=['rueda', 'alguien', 'tres', 'mueren', 'días'], sustituir=IPA)
    return esc, ev + out, cues, golpes
