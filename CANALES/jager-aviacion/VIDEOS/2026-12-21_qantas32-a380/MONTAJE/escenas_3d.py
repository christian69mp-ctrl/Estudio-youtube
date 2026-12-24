"""Qantas 32 (A380) · versión 3D real (D-ESTUDIO-047, 24/12/2026). Misma locución y línea de tiempo que la versión aprobada.
Base 3D: mundo three.js propio (globo3d/qantas3d.html): cuatrimotor de dos pisos GENÉRICO sin librea (no es el avión real), estallido no
contenido del motor 2 con metralla y humo, agujeros en el ala izquierda y fuga de combustible, pista larga con el margen del cálculo marcado
(ESQUEMA), neumáticos que revientan, motor 1 que no se apaga y bomberos con espuma; estudio con una pantalla de avisos GENÉRICA (sin textos
reales, solo el recuento) y la tubería de aceite en corte (pared fina, grieta, fuego interno: ESQUEMA). Más el globo three.js con la ruta
Londres → Singapur → Sídney y el área de Singapur/Batam.
Veracidad: INVESTIGACION.md (ATSB AO-2010-089 vía resúmenes y Wikipedia). Nadie resultó herido: no hay figuras humanas. Las vueltas de
espera son un esquema (no se conoce aquí la trayectoria exacta). Novedad 3D: estallido con partículas físicas (metralla que sale del motor,
destello y humo que se queda atrás) y chorros de espuma que siguen al motor 1.
"""
import math
import escenas as ES0
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja5  # noqa: F401  (registra los jq_*)
import tecnica_ja9 as G

pool = ES0.pool; AFINES = ES0.AFINES; COMODIN = ES0.COMODIN
SOBRE = ['ja_telemetria', 'vj_palabra', 'ja_etiqueta', 'cajanegra', 'ja_rotulo', 'ja_pregunta', 'ja_capitulo', 'progreso', 'vj_bienvenida',
         'ja_suscribir', 'ja_cifra', 'ja_final', 'recreacion', 'llamada', 'ja_cita', 'ja_altimetro', 'ja9_subtitulo']
J.M.CONVIVEN |= {('ja9_globo', b) for b in SOBRE} | {(b, 'ja9_globo') for b in SOBRE}
PAG = 'qantas3d.html'
PIE3 = 'RECREACIÓN 3D · AVIÓN GENÉRICO SIN LIBREA · DATOS: ATSB AO-2010-089'
PIED = 'ESQUEMA · NO ES UNA PANTALLA NI UNA PIEZA REAL'
PIEG = 'RECREACIÓN 3D · TIERRA: NATURAL EARTH · TRAYECTORIAS: ESQUEMA'
LHR = (-0.454, 51.470); SIN = (103.989, 1.359); SYD = (151.177, -33.946); BTM = (104.03, 1.08)
IPA = {'/ˈkwɒntəs/': 'Qantas'}
EXT = [((-40, 8, -70), (-30, 6, -78)), ((-10, 30, -30), (-5, 28, -36)), ((30, -6, -60), (15, -8, -66)), ((-80, 12, -20), (-70, 8, -40)), ((-25, 5, -45), (-35, 9, -40))]
DANOS = ['FUGAS DE COMBUSTIBLE', 'UN SISTEMA HIDRÁULICO', 'SIN ANTIBLOQUEO', 'MOTOR 1 · MANDOS']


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

    def vuelo(Dc, alt=1500, cab=8, v=110, al=0):
        return [[0, 0, alt, 0, 0, al, cab], [Dc, v * Dc, alt + (v * 0.12 * Dc if cab > 4 else 0), 0, 0, al, cab]]

    def ext(Dc, k, j, n, estalla=None, humo=1.0, fuga=0.0, danos=None, cab=8, alt=1500, et2=False, sac=0.0):
        a, b = EXT[k % len(EXT)]
        p = dict(avion=vuelo(Dc, alt=alt, cab=cab), seguir=dict(off_keys=[[0, *a], [Dc, *b]], mira=[0, -3, -14]), humo=[[0, humo]], fuga=[[0, fuga]], fov=[[0, 42], [Dc, 38]])
        p['estalla'] = estalla if estalla is not None else [[0, 1]]
        if danos:
            p['danos'] = danos
        if et2:
            p['etiqueta2'] = True
        if sac:
            p['sacudida'] = [[0, sac], [Dc, 0]]
        return p

    def ala(Dc, k, j, n, d0=0.0, d1=1.0):
        offs = [[[0, -10, 30, -30], [Dc, -5, 28, -36]], [[0, 8, 26, -40], [Dc, 0, 24, -34]], [[0, -20, 22, -20], [Dc, -14, 26, -28]]][k % 3]
        return dict(avion=vuelo(Dc, cab=2, alt=2500), estalla=[[0, 1]], danos=[[0, d0], [Dc, d1]], fuga=[[0, 1]], humo=[[0, 0.6]], etiqueta2=True,
                    seguir=dict(off_keys=offs, mira=[0, -3, -16]), fov=[[0, 46]])

    def pista(Dc, k, j, n, x0=0.0, x1=0.0, margen=(1, 1), reventon=0.0, aprox=False):
        if aprox:   # aproximación: el avión aún en el aire, por delante la pista con el margen final marcado
            offs = [[[0, -160, 45, -70], [Dc, -130, 38, -80]], [[0, -170, 55, 60], [Dc, -140, 45, 75]], [[0, -120, 30, -40], [Dc, -100, 26, -55]]][k % 3]
            return dict(pista=True, avion=[[0, -1800 + 400 * j, 120 - 30 * j, 0, 0, 0, 3], [Dc, -1800 + 400 * (j + 1), 120 - 30 * (j + 1), 0, 0, 0, 3]], tren=[[0, 1]],
                        estalla=[[0, 1]], fuga=[[0, 0.5]], humo=[[0, 0.3]], margen=[[0, margen[0]], [Dc, margen[1]]],
                        seguir=dict(off_keys=offs, mira=[400, -60, 0]), fov=[[0, 40]])
        offs = [[[0, -60, 12, 50], [Dc, -40, 10, 60]], [[0, 70, 8, 40], [Dc, 50, 10, 55]], [[0, -90, 30, -40], [Dc, -70, 26, -55]]][k % 3]
        return dict(pista=True, avion=[[0, x0, 6.4, 0, 0, 0, 0], [Dc, x1, 6.4, 0, 0, 0, 0]], tren=[[0, 1]], estalla=[[0, 1]], fuga=[[0, 0.5]], humo=[[0, 0.2]],
                    reventon=[[0, reventon]], margen=[[0, margen[0]], [Dc, margen[1]]], seguir=dict(off_keys=offs, mira=[0, 0, 0]), fov=[[0, 44]])

    def suelo_motor(Dc, k, j, n, espuma=(0, 0), apaga1=False, apaga=(1, 1)):
        cams = [[[0, -40, 12, -80, -6, 4, -25], [Dc, -30, 10, -85, -6, 4, -25]], [[0, 20, 6, -60, -6, 2, -25], [Dc, 10, 7, -55, -6, 2, -25]],
                [[0, -60, 20, -50, -6, 2, -20], [Dc, -50, 16, -60, -6, 2, -20]]]
        ap = [2, 3, 4] + ([1] if apaga1 else [])
        return dict(pista=True, bomberos=espuma[1] > 0, avion=[[0, LP_STOP, 6.4, 0, 0, 0, 0]], tren=[[0, 1]], estalla=[[0, 1]], apagados=ap, apaga=[[0, apaga[0]], [Dc, apaga[1]]],
                    espuma=[[0, espuma[0]], [Dc, espuma[1]]], etiqueta1=True, resalta=[[0, 0.6]], fuga=[[0, 0.6]], humo=[[0, 0.1]],
                    cam=[[c[0], c[1] + LP_STOP, c[2], c[3], c[4] + LP_STOP, c[5], c[6]] for c in cams[k % 3]], fov=[[0, 44]])

    def avisos(Dc, k, j, n, a0=0, a1=80):
        fr, fr2 = j / n, (j + 1) / n
        cams = [[[0, -1, 3, 9, 0, 3, 0], [Dc, 1, 3, 8, 0, 3, 0]], [[0, -4, 3.5, 7, 0, 3, 0], [Dc, -2.5, 3.2, 8, 0, 3, 0]], [[0, 3.5, 2.8, 6.5, 0.5, 3, 0], [Dc, 2, 3, 7.5, 0, 3, 0]]]
        return dict(pie=PIED, estudio='avisos', avisos=[[0, a0 + (a1 - a0) * fr], [Dc, a0 + (a1 - a0) * fr2]], avion=[[0, 0, -5000, 0, 0, 0, 0]], cam=cams[k % 3], fov=[[0, 45]])

    def tuberia(Dc, k, j, n, grieta=(0, 0), fuego=(0, 0)):
        cams = [[[0, 8, 5, 4, 3, 3.2, 0], [Dc, 7, 4, 5, 3, 3.2, 0]], [[0, -3, 5, 8, 0, 3.5, 0], [Dc, 3, 4.5, 7, 0, 3.5, 0]], [[0, 2, 7, 3, 0.5, 3.6, 0.5], [Dc, -1, 6.5, 4, 0.5, 3.6, 0.5]]]
        return dict(pie=PIED, estudio='tuberia', grieta=[[0, grieta[0]], [Dc, grieta[1]]], fuego=[[0, fuego[0]], [Dc, fuego[1]]], resalta=[[0, 1]], avion=[[0, 0, -5000, 0, 0, 0, 0]],
                    cam=cams[k % 3], fov=[[0, 45]])

    LP_STOP = 3850.0   # se detiene antes del final de la pista (esquema del margen)

    def globo(t0, D, p):
        out.append(dict(tipo='ja9_globo', t=t0, dur=D, p=dict(pie=PIEG, **p)))

    prev = [list(x) for x in G.T8.gran_circulo(LHR, SIN, 120)] + [list(x) for x in G.T8.gran_circulo(SIN, SYD, 120)][1:]
    base = dict(ruta=(SIN, SYD), prevista=prev, puntos=[dict(lonlat=LHR, codigo='LHR', nombre='LONDRES'), dict(lonlat=SIN, codigo='SIN', nombre='SINGAPUR'),
                                                       dict(lonlat=SYD, codigo='SYD', nombre='SÍDNEY')], escala_avion=0.01, alt_vis=0.008)

    def espera_lineas(t0l, t1l, vueltas=3):
        pts = []
        for i in range(vueltas * 40 + 1):
            a = i / 40 * 2 * math.pi
            pts.append([104.35 + 0.25 * math.cos(a), 1.75 + 0.12 * math.sin(a) + 0.002 * i])
        return [dict(pts=pts, color='#3fd0ff', t0=t0l, t1=t1l)]

    # ---- sustitución de las escenas antiguas
    for e in viejos:
        ty = e['tipo']; p = e.get('p', {}); t0, t1 = tiempos(e); D = t1 - t0
        if D <= 0.2:
            continue
        if ty == 'jq_a380':
            if 'estalla' in p and p['estalla'] > 0:
                te = p['estalla']
                if e['en'] == 'Cuatro minutos después de despegar':   # el globo de la v2 abre; el A380 entra en «este motor»
                    t0 = t('este motor') - 0.1; D = t1 - t0; te = 0.4
                def g(Dc, k, j, n, te=te, t0=t0):
                    s0 = t0 + j * Dc
                    if s0 + Dc < t0 + te:
                        return ext(Dc, k, j, n, estalla=[[0, 0]], humo=0)
                    if s0 <= t0 + te:
                        r = t0 + te - s0
                        return ext(Dc, k, j, n, estalla=[[0, 0], [r, 0], [r + 2.2, 1]], humo=1, sac=1.0)
                    return ext(Dc, k, j, n, humo=1, fuga=0.6, et2=True)
                plano(t0, D, g, maxd=4.0)
            elif 'danos' in p:
                plano(t0, D, lambda Dc, k, j, n: ala(Dc, k, j, n, d0=j / n, d1=(j + 1) / n), maxd=4.0)
                for i, (tt, txt, _) in enumerate(p['danos']):
                    if tt > 0:
                        ev.append(dict(tipo='ja_etiqueta', t=t0 + tt, dur=1.8, p=dict(texto=txt, color=J.AMB if i else J.RED)))
            elif 'apagados' in p:
                plano(t0, D, lambda Dc, k, j, n: suelo_motor(Dc, k, j, n, apaga=(j / n, (j + 1) / n)), maxd=4.0)
            else:   # ¿cómo van a frenar? vueltas con el avión dañado
                plano(t0, D, lambda Dc, k, j, n: ext(Dc, k, j, n, humo=0.5, fuga=0.8, cab=1, alt=3000), maxd=4.5)
        elif ty == 'jq_avisos':
            plano(t0, D, lambda Dc, k, j, n: avisos(Dc, k, j, n, 0, 80), maxd=4.0)
        elif ty == 'jq_pista':
            if 'ruedas' in p:          # toma: más rápido de lo normal, revientan cuatro neumáticos, se detiene
                plano(t0, D, lambda Dc, k, j, n: pista(Dc, k, j, n, x0=300 + (LP_STOP - 300) * (1 - (1 - j / n) ** 2), x1=300 + (LP_STOP - 300) * (1 - (1 - (j + 1) / n) ** 2),
                                                       reventon=1.0 if j > 0 else 0.4, margen=(1, 1)), maxd=4.0)
            else:                      # el cálculo: el margen de ~100 m
                plano(t0, D, lambda Dc, k, j, n: pista(Dc, k, j, n, aprox=True, margen=(j / n, (j + 1) / n + 0.2)), maxd=4.5)
        elif ty == 'jq_motor':
            if 'espuma' in p:
                plano(t0, D, lambda Dc, k, j, n: suelo_motor(Dc, k, j, n, espuma=(min(1, j / n * 2), 1), apaga1=j == n - 1, apaga=(0, 1) if j == n - 1 else (1, 1)), maxd=4.0)
            else:
                plano(t0, D, lambda Dc, k, j, n: suelo_motor(Dc, k, j, n), maxd=4.0)
        elif ty == 'jq_tuberia':
            if p.get('fase') == 'grieta':
                plano(t0, D, lambda Dc, k, j, n: tuberia(Dc, k, j, n, grieta=(j / n, (j + 1) / n), fuego=(max(0, j / n - 0.4), max(0, (j + 1) / n - 0.3))), maxd=4.5)
            else:
                plano(t0, D, lambda Dc, k, j, n: tuberia(Dc, k, j, n), maxd=4.5)
        elif ty == 'jq_mapa':
            fase = p.get('fase', 'salida')
            pts = [dict(lonlat=SIN, codigo='SIN', nombre='CHANGI'), dict(lonlat=BTM, codigo='BATAM', nombre='INDONESIA', color='#ffb000')]
            if fase == 'salida':
                globo(t0, D, dict(ruta=[list(SIN), [104.15, 1.2], list(BTM)], gc=False, avion=[[0, 0.0], [1, 1.0]], t_ruta0=0.2, t_ruta=min(4, D - 0.4),
                                  cam=[[0, 103.6, 0.6, 0.25, 20, 0], [1, 104.1, 1.0, 0.12, 45, 30]], puntos=pts, escala_avion=0.004, alt_vis=0.002, esc_pin=0.4, hud=dict(datos='10:01 · SOBRE BATAM · MOTOR 2')))
            elif fase == 'espera':
                globo(t0, D, dict(ruta=[list(SIN), list(SIN)], gc=False, sin_ruta=True, sin_avion=True, avion=[[0, 0]], lineas=espera_lineas(0.2, D - 0.3),
                                  cam=[[0, 104.0, 1.2, 0.3, 25, 0], [1, 104.4, 1.6, 0.2, 40, 25]], puntos=pts, esc_pin=0.4, hud=dict(datos='VUELTAS DE ESPERA CERCA DE SINGAPUR · ESQUEMA')))
            else:
                globo(t0, D, dict(ruta=[[104.35, 1.75], [104.2, 1.5], list(SIN)], gc=False, avion=[[0, 0.0], [1, 1.0]], t_ruta0=0.2, t_ruta=min(4, D - 0.4),
                                  cam=[[0, 104.4, 1.8, 0.22, 30, 0], [1, 104.0, 1.36, 0.1, 50, 20]], puntos=pts, escala_avion=0.004, alt_vis=0.002, esc_pin=0.4, hud=dict(datos='11:45 · DE VUELTA A CHANGI')))
        else:
            plano(t0, D, ext)

    # ---- los dos globos de la v2 (gancho y contexto)
    for e in viejos:
        if e['tipo'] == 'jq_a380' and e['en'] == 'Cuatro minutos después de despegar':
            a0 = t('Cuatro minutos después de despegar') - 0.35; a1 = t('este motor') - 0.1
            globo(a0, a1 - a0, dict(base, avion=[[0, 0.0], [1, 0.006]], t_ruta0=0.0, t_ruta=0.6, cam=[[0, 80, 20, 1.5, 0, 0], [1, 104.2, 0.9, 0.09, 45, 140]],
                                    detalle=(100.5, -2.0, 108.0, 4.5), grosor=0.0007, esc_pin=0.4, esc_rot=0.6, escala_avion=0.0035, alt_vis=0.003,
                                    hud=dict(datos='4 NOV 2010 · 4 MINUTOS DESPUÉS DE DESPEGAR DE SINGAPUR')))
    a0 = t('Cuatro de noviembre'); a1 = t('Si te gusta entender')
    out[:] = [d for d in out if not (iv(d)[0] < a1 - 0.05 and iv(d)[1] > a0 + 0.05)]
    globo(a0, min(10.0, a1 - a0), dict(base, avion=[[0, 0.0], [0.4, 0.0], [1, 0.012]], t_ruta0=1.5, t_ruta=3.0,
                                      cam=[[0, 30, 35, 1.9, 0, 0], [0.55, 95, 10, 1.0, 10, 0], [1, 106, -3, 0.35, 35, 140]], seguir=[[0, 0], [0.6, 0.3], [1, 0.6]],
                                      hud=dict(datos='4 NOV 2010 · QANTAS 32 · LONDRES → SINGAPUR → SÍDNEY · AVIÓN GENÉRICO')))
    ev = [e for e in ev if not (e['tipo'] == 'ja_rotulo' and e['en'] == 'El A trescientos ochenta es')]
    ev.append(dict(tipo='ja_rotulo', en='El A trescientos ochenta es', dur=4.2, p=dict(lineas=['AIRBUS A380', ('2 PISOS · 4 MOTORES', J.AMB)], y=340, size=120, stagger=0.6)))

    # ---- huecos
    occ = sorted(iv(d) for d in out)
    fin = L.fin + 32.0; libres = []; cur = 0.3
    for a, b in occ:
        if a > cur + 0.4:
            libres.append((cur, a))
        cur = max(cur, b)
    if fin > cur + 0.4:
        libres.append((cur, fin))
    gens = [lambda Dc, k, j, n: ext(Dc, k, j, n, humo=0.4, fuga=0.6, cab=1, alt=3000), lambda Dc, k, j, n: ala(Dc, k, j, n, 1, 1),
            lambda Dc, k, j, n: ext(Dc, k, j, n, humo=0.4, fuga=0.6, cab=1, alt=3000)]
    m = 0
    for a, b in libres:
        n = max(1, math.ceil((b - a) / 5.0)); paso = (b - a) / n
        for j in range(n):
            if a + j * paso > t('Aterrizar más rápido de lo normal') - 0.5:
                plano(a + j * paso, paso, lambda Dc, k, jj, nn: pista(Dc, k, jj, nn, x0=LP_STOP - 20, x1=LP_STOP, margen=(0, 0))); continue
            plano(a + j * paso, paso, gens[m % len(gens)]); m += 1

    # ---- D-047: nada de rachas largas del mismo tipo de toma
    def tipo(p):
        if 'pagina' not in p: return 'globo'
        if p.get('estudio'): return 'est-' + p['estudio']
        if p.get('pista'): return 'pista'
        return 'ext'
    out.sort(key=lambda d: iv(d)[0])
    prev_, ini = None, 0.0
    for d in out:
        a, b = iv(d); ty = tipo(d['p'])
        if ty == prev_ and a - ini >= 7.0 and a > 12 and ty != 'globo':
            Dc = b - a; k = nm[0]; nm[0] += 1
            alt = ala(Dc, k, 0, 1, 1, 1) if ty != 'ext' else ext(Dc, k + 2, 0, 1, humo=0.4, fuga=0.6, cab=1, alt=3000)
            if ty == 'pista':
                alt = ext(Dc, k, 0, 1, humo=0.3, fuga=0.5, cab=1, alt=1500)
            if ty == 'ext' and k % 2:
                alt = ala(Dc, k, 0, 1, 1, 1)
            base_ = dict(pagina=PAG, pie=PIE3); base_.update(alt); d['p'] = base_; ty = tipo(base_); ini = a
        elif ty != prev_:
            ini = a
        prev_ = ty
    for d in out:   # globos largos: reencuadre cada ~4,5 s
        cam = d['p'].get('cam')
        if 'pagina' in d['p'] or not cam or len(cam) != 2:
            continue
        a, b = iv(d); nn = math.ceil((b - a) / 4.5)
        if nn >= 2:
            A, B = cam; ks = []
            for j in range(nn + 1):
                f = j / nn; sg = (1 if j % 2 else -1) if 0 < j < nn else 0
                k_ = [f] + [A[c] + (B[c] - A[c]) * f for c in range(1, len(A))]
                k_[1] += 0.3 * sg; k_[3] *= (1 + 0.12 * sg); k_[4] += 8 * sg
                ks.append(k_)
            d['p']['cam'] = ks

    ev += G.eventos_subtitulo(L, 0.0, t('Cuatro de noviembre'), clave=['motor', 'reventó', 'ochenta', 'rasguño', 'cien', 'apagar'], sustituir=IPA)
    return esc, ev + out, cues, golpes
