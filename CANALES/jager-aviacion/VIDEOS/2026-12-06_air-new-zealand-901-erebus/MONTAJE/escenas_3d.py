"""Erebus (TE901) · versión 3D real (D-ESTUDIO-047, 24/12/2026). Misma locución y línea de tiempo que la v2 aprobada.
Cada escena animada antigua (2D/2.5D) se sustituye por su equivalente en un único mundo three.js (globo3d/erebus3d.html):
isla de Ross y estrecho de McMurdo desde lon/lat reales (relieve esquemático), DC-10-30 GENÉRICO de tres motores sin librea,
cabina con las ventanas abiertas al mundo 3D (el whiteout se ve de verdad: cielo, suelo y luz se igualan y la ladera
desaparece), ventanilla de pasajero, rutas de la reunión (9/11) y cargada (28/11) como tubos sobre el hielo, oficina con la
terminal de 1979, la mesa de casa con el mapa y la mesa con los dos informes. Los huecos que antes eran banco de imágenes
pasan a planos 3D del mismo mundo. Más tres globos 3D (Auckland → Antártida, Londres, Japón). Banco: 0 %.
Rótulos, cifras, etiquetas, capítulos y llamadas de la v2 se conservan encima. Nada de lo que se ve es imagen real.
Novedad 3D respecto a Aloha: whiteout físico (niebla, cielo y luz animados) visto desde la cabina con ventanas abiertas al
terreno real proyectado; y sets de interior (oficina, casa, informes) dentro del mismo mundo.
"""
import math
import escenas as ES0
import estilo_ja as J
import vuelo_ja as V

pool = ES0.pool; AFINES = ES0.AFINES; COMODIN = ES0.COMODIN
PAG = 'erebus3d.html'
PIE = 'RECREACIÓN 3D · DC-10 GENÉRICO SIN LIBREA · RELIEVE ESQUEMÁTICO'
SOBRE = ['ja_telemetria', 'vj_palabra', 'ja_etiqueta', 'cajanegra', 'ja_rotulo', 'ja_pregunta', 'ja_capitulo', 'progreso', 'vj_bienvenida',
         'ja_suscribir', 'ja_cifra', 'ja_final', 'recreacion', 'llamada']
J.M.CONVIVEN |= {('ja9_globo', b) for b in SOBRE} | {(b, 'ja9_globo') for b in SOBRE}
AKL = J.AUCKLAND; ERB = J.EREBUS; LON = (-0.13, 51.51); HND = (139.78, 35.55)
IMP = J.IMPACTO                      # (167.45, -77.42) zona del impacto (ladera norte)


def rumbo_hacia(a, b):
    """Rumbo del mundo 3D (0 = +X este, 90 = norte) de a hacia b (lon, lat)."""
    dx = (b[0] - a[0]) * math.cos(math.radians(77.5)); dn = (b[1] - a[1])
    return math.degrees(math.atan2(dn, dx))


def punto(a, b, k):
    return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)


APROX0 = (167.75, -77.05)            # norte de la isla de Ross, rumbo hacia la ladera
RA = rumbo_hacia(APROX0, IMP)


def tramo_aprox(D, k0, k1, alt=450, roll=0):
    a = punto(APROX0, IMP, k0); b = punto(APROX0, IMP, k1)
    return [[0, a[0], a[1], alt, RA, roll, 0], [D, b[0], b[1], alt, RA, roll, 0]]


def mapacam(D, n, alto=(56000, 36000)):
    """Órbita alrededor de la isla de Ross: la cámara gira y baja sin pararse (nada quieto > 4 s)."""
    c = (166.9, -77.5); a0 = n * 1.3; ks = []; m = max(2, int(D / 4) + 1)
    for j in range(m + 1):
        u = j / m; a = a0 + u * (0.35 + D * 0.018)
        lo = c[0] + 1.6 * math.cos(a); la = c[1] + 0.42 * math.sin(a)
        ks.append([u * D, lo, la, alto[0] + (alto[1] - alto[0]) * u, c[0] + 0.15 * math.cos(a * 2), c[1] - 0.02, 0])
    return ks


def cabcam(D, n):
    """Cabina: la mirada recorre panel, parabrisas y ventana lateral (cámara 3D real, cambia el encuadre cada 3-5 s)."""
    puntos = [(21.7, 1.5, 1.4, 24.3, 0.7, -0.6), (22.3, 1.2, 0.2, 26.0, 1.4, -0.2), (22.0, 1.3, -1.0, 24.0, 1.2, -2.4),
              (22.5, 1.0, 0.6, 24.3, 0.45, 0.2), (21.8, 1.6, 0.0, 27.0, 1.6, 0.0)]
    m = max(2, int(D / 4) + 1); ks = []
    for j in range(m + 1):
        ks.append([j / m * D, *puntos[(n + j) % len(puntos)]])
    return ks


def construir(L):
    esc, ev, cues, golpes = ES0.construir(L)
    t = L.t
    viejos = [e for e in ev if e['tipo'] in V.LLENAS]
    ev = [e for e in ev if e['tipo'] not in V.LLENAS]
    out = []

    def tiempos(e):
        t0 = t(e['en']) + e.get('off', 0.0)
        t1 = t(e['hasta'], t0) if 'hasta' in e else t0 + e.get('dur', 3.0)
        return t0, t1

    def G(e, **p):
        t0, t1 = tiempos(e); D = t1 - t0
        d = {k: e[k] for k in ('en', 'hasta', 'off', 'dur') if k in e}
        d.update(tipo='ja9_globo', p=dict(pagina=PAG, pie=PIE, **{k: (v(D) if callable(v) else v) for k, v in p.items()}))
        out.append(d)

    i_v = [0]

    def exterior(D, era, i):
        """Plano exterior del DC-10 según la fase del relato; i alterna encuadres."""
        if era == 'crucero':
            k = i % 3
            offs = [[[0, -120, 30, 70], [D, -80, 18, 95]], [[0, 60, 12, -110], [D, 20, 25, -130]], [[0, -40, 60, -40], [D, -70, 40, 10]]][k]
            return dict(avion_ll=[[0, 170.5 - i * 0.3, -70.0 - i * 0.6, 9400, -100, 0, 1], [D, 170.45 - i * 0.3, -70.0 - i * 0.6 - D * 0.0021, 9400, -100, 0, 1]],
                        nubes_techo=6500, mar=True, cielo_azul=True, seguir=dict(off_keys=offs, mira=[0, 0, 0]), fov=[[0, 40]])
        k = i % 3
        offs = [[[0, -110, 20, 60], [D, -70, 12, 80]], [[0, 90, -15, 70], [D, 40, -10, 90]], [[0, -200, 80, -40], [D, -150, 60, -90]]][k]
        k0 = 0.05 + (i % 5) * 0.08
        return dict(avion_ll=tramo_aprox(D, k0, k0 + D * 0.0045), nubes_techo=2000, seguir=dict(off_keys=offs, mira=[0, 0, 0]), fov=[[0, 42]])

    for e in viejos:
        ty = e['tipo']; p = e.get('p', {}); t0, t1 = tiempos(e)
        era = 'crucero' if t0 < 330 else 'hielo'
        if ty == 'vj_vuelo':
            modo = p.get('modo', 'nubes_arriba')
            G(e, **(lambda D: exterior(D, 'crucero' if modo in ('nubes_arriba', 'oceano') and t0 < 400 else 'hielo', i_v[0]))(t1 - t0)); i_v[0] += 1
        elif ty == 'vj_pov':
            wo0, wo1 = p.get('whiteout', (0.85, 0.85)); rv = p.get('revelar')
            wo = [[0, wo0], [max(0.5, (rv or 0) - 0.2), wo1]] + ([[rv, wo1], [rv + 0.8, 0.25]] if rv is not None else [])
            k0 = 0.62 if t0 < 100 else 0.55
            G(e, avion_ll=lambda D, k0=k0: tramo_aprox(D, k0, k0 + D * 0.006), nubes_techo=2000, whiteout=wo, cabina=True, local=True,
              cam=lambda D: [[0, 22.6, 1.25, -0.85, 40, 1.3, -0.6], [D, 22.75, 1.2, -0.7, 40, 1.25, -0.4]], fov=[[0, 62]], sacudida=[[0, 0.15]])
        elif ty == 'vj_cabina':
            alt = p.get('alt', (31000, 31000))[0] * 0.3048; wo = p.get('fuera_wo', 0.2)
            alto = alt > 3000
            av = (lambda D: [[0, 170.5, -71.0, 9400, -100, 0, 1], [D, 170.45, -71.0 - D * 0.002, 9400, -100, 0, 1]]) if alto else (lambda D: tramo_aprox(D, 0.7, 0.7 + D * 0.005))
            al = [[0, 0], [0.5, 1]] if p.get('alarma') else None
            cams = [lambda D, n=len(out): cabcam(D, n)] * 3
            G(e, avion_ll=av, nubes_techo=6500 if alto else 2000, mar=alto, cielo_azul=alto, whiteout=[[0, wo]], cabina=True, local=True, cam=cams[len(out) % 3], fov=[[0, 58]],
              **({'alarma': al} if al else {}))
        elif ty == 'vj_ventanilla':
            wo = p.get('whiteout', 0.2); fl = p.get('flashes', [])
            G(e, avion_ll=lambda D: tramo_aprox(D, 0.3, 0.3 + D * 0.004, alt=600), nubes_techo=2000, whiteout=[[0, wo]], ventanilla=True, local=True, flashes=fl,
              cam=lambda D: [[0, 5, 0.6, -2.6, 6, -0.6, -30], [D, 5, 0.6, -2.6, 3, -0.4, -30]], fov=[[0, 55]])
        elif ty in ('ja_carta', 'ja_dos_rutas'):
            caps = str(p.get('capas', '')); reu = ty == 'ja_dos_rutas' or 'RUTA_REUNION' in caps or (166.0, -77.0) and 'REUNI' in caps.upper()
            car = ty == 'ja_dos_rutas' or 'RUTA_CARGADA' in caps or 'CARGADA' in caps.upper() or t0 > 250
            if 'NZ_N' in caps:      # carta grande Nueva Zelanda → Antártida: globo 3D
                out.append(dict({k: e[k] for k in ('en', 'hasta') if k in e}, tipo='ja9_globo',
                                p=dict(ruta=[AKL, (172.0, -60.0), (169.0, -75.6), ERB], gc=False, avion=[[0, 0.0], [1, 0.85]], t_ruta=0.7, escala_avion=0.012, alt_vis=0.008,
                                       cam=[[0, 176, -38, 1.6, 0, 0], [1, 170, -66, 0.8, 25, 0]], seguir=[[0, 0.0], [1, 0.4]],
                                       puntos=[dict(lonlat=AKL, codigo='AKL', nombre='AUCKLAND'), dict(lonlat=ERB, codigo='EREBUS', nombre='MONTE EREBUS', color=(255, 80, 80))],
                                       hud=dict(datos='28 NOV 1979 · VUELO 901 · AUCKLAND → ANTÁRTIDA · AVIÓN GENÉRICO'))))
                continue
            n = len(out)
            camk = (lambda D, n=n: mapacam(D, n))
            G(e, rutas=dict(reunion=1 if reu else 0, cargada=1 if car else 0), etiquetas=True, ll=True, cam=camk, fov=[[0, 45]], niebla=0.000003, sin_avion=True,
              avion_ll=[[0, 166.0, -79.5, -5000, 0, 0, 0]])
        elif ty == 'ja_espiral':
            def espiral(D):
                c = (166.9, -77.2); ks = []
                for j in range(13):
                    u = j / 12; a = u * 2 * math.pi * 1.6
                    lo = c[0] + 0.12 / math.cos(math.radians(77.3)) * math.cos(a); la = c[1] + 0.12 * math.sin(a)
                    ks.append([u * D, lo, la, 5000 - 4500 * u, math.degrees(a) + 90, -20, -3])
                return ks
            G(e, avion_ll=espiral, nubes_techo=2000, seguir=dict(off_keys=[[0, -900, 600, 900], [6, -700, 300, 700]], mira=[0, 0, 0]), fov=[[0, 45]])
        elif ty == 'vj_terminal':
            camb = p.get('cambio'); lineas = p.get('lineas', [])
            ca = [camb[0], camb[1], camb[2]] if camb else None
            G(e, set='oficina', lineas=lineas, **({'cambio': ca} if ca else {}),
              cam=lambda D: [[0, -0.6, 1.35, 1.6, 0.2, 1.05, -0.25], [D, 0.25, 1.12, 0.75, 0.2, 1.05, -0.25]], fov=[[0, 40]])
        elif ty == 'vj_mapa_casa':
            G(e, set='casa', **({'tachar': p['tachar']} if 'tachar' in p else {}),
              cam=lambda D: [[0, -1.3, 1.6, 1.2, -0.4, 0.8, 0.05], [D, -0.5, 1.8, 0.8, -0.4, 0.8, 0.05]], fov=[[0, 45]])
        elif ty in ('ja_informe', 'ja_dos_informes', 'ja_balanza'):
            G(e, set='informes', cam=lambda D: [[0, 0.2, 1.4, 1.4, 0.8, 0.8, 0.1], [D, 1.2, 1.25, 1.0, 0.85, 0.8, 0.1]], fov=[[0, 40]])
            if ty == 'ja_informe' and p.get('conclusion'):
                ev.append(dict(tipo='ja_rotulo', en=e['en'], off=1.0, dur=min(4.5, t1 - t0 - 1.0),
                               p=dict(lineas=[(x, J.AMB) for x in p['conclusion']], y=180, size=90, stagger=0.5, fondo=False)))
        elif ty == 'ja_ficha_avion':
            G(e, avion_ll=lambda D: [[0, 170.5, -71.5, 9400, -100, 0, 1], [D, 170.45, -71.5 - D * 0.002, 9400, -100, 0, 1]], nubes_techo=6500, mar=True, cielo_azul=True,
              seguir=lambda D: dict(off_keys=[[0, 70, 10, 40], [D, 25, 6, 75]], mira=[0, 0, 0]), fov=[[0, 38]])
            filas = p.get('filas', [])
            ev.append(dict(tipo='ja_rotulo', en=e['en'], off=0.6, dur=min(5.0, t1 - t0 - 0.6),
                           p=dict(lineas=[p.get('titulo', '')] + [(f'{a}: {b}', J.CYAN) for a, b in filas], y=170, size=70, stagger=0.5, fondo=False)))
        elif ty in ('ja_reloj', 'ja_inercial', 'ja_radioalt'):
            G(e, avion_ll=lambda D: tramo_aprox(D, 0.5, 0.5 + D * 0.004), nubes_techo=2000, whiteout=[[0, 0.6]], cabina=True, local=True,
              cam=lambda D, n=len(out): cabcam(D, n + 3), fov=[[0, 48]])
        elif ty == 'ja_whiteout':
            G(e, avion_ll=lambda D: tramo_aprox(D, 0.55, 0.55 + D * 0.004), nubes_techo=2000, whiteout=lambda D: [[0, 0], [D * 0.3, 0], [D * 0.7, 0.92], [D, 0.92]],
              seguir=lambda D: dict(off_keys=[[0, -300, 40, 260], [D, -200, 30, 300]], mira=[2500, 300, 0]), fov=[[0, 45]])
        else:
            G(e, **exterior(t1 - t0, era, i_v[0])); i_v[0] += 1

    # globos de la v2 (3D real)
    out += [dict(tipo='ja9_globo', en='El caso llegó hasta', hasta='Anuló la parte de la conspiración',
                 p=dict(ruta=(AKL, LON), avion=[[0, 0.0], [1, 0.9]], t_ruta=0.6, escala_avion=0.02, alt_vis=0.012,
                        cam=[[0, 174, -36, 1.8, 0, 0], [1, 40, 30, 2.4, 0, 0]], seguir=[[0, 0.0], [1, 0.3]], esc_pin=3.0,
                        puntos=[dict(lonlat=AKL, codigo='NZ', nombre='NUEVA ZELANDA'), dict(lonlat=LON, codigo='LDN', nombre='LONDRES · CONSEJO PRIVADO', color=(255, 196, 40))],
                        hud=dict(datos='SENTENCIA: 20 OCT 1983')))]

    # huecos (antes banco de imágenes): planos 3D del mismo mundo, alternando
    ocup = sorted([(t(d['en']) + d.get('off', 0.0), (t(d['hasta'], t(d['en'])) if 'hasta' in d else t(d['en']) + d.get('off', 0.0) + d.get('dur', 3.0))) for d in out])
    fin = L.fin + 30.0
    libres = []; cur = 0.3
    for a, b in ocup:
        if a > cur + 0.4:
            libres.append((cur, a))
        cur = max(cur, b)
    if fin > cur + 0.4:
        libres.append((cur, fin))
    k = 0
    for a, b in libres:
        n = max(1, math.ceil((b - a) / 6.0)); paso = (b - a) / n
        for j in range(n):
            ta = a + j * paso; D = paso
            era = 'crucero' if ta < 330 else ('hielo' if ta < 560 else 'despues')
            if era == 'despues':
                mod = k % 5; ang = k * 0.9
                if mod == 0:      # el monte, sin avión, cámara orbitando (memoria)
                    c = (167.17, -77.53); r0 = 0.55
                    p = dict(sin_avion=True, avion_ll=[[0, 166.0, -79.5, -5000, 0, 0, 0]], ll=True, niebla=0.000006, nubes_techo=4400,
                             cam=[[0, c[0] + r0 / 0.22 * 0.2 * math.cos(ang), c[1] + 0.2 * math.sin(ang), 2400, c[0], c[1], 1700],
                                  [D, c[0] + r0 / 0.22 * 0.2 * math.cos(ang + 0.5), c[1] + 0.2 * math.sin(ang + 0.5), 2900, c[0], c[1], 1900]], fov=[[0, 45]])
                elif mod == 1:
                    p = dict(rutas=dict(reunion=1, cargada=1), etiquetas=True, ll=True, niebla=0.000003, avion_ll=[[0, 166.0, -79.5, -5000, 0, 0, 0]],
                             cam=mapacam(D, k + 7), fov=[[0, 45]])
                elif mod == 2:
                    vis = [((0.2, 1.4, 1.4), (0.8, 0.8, 0.1)), ((1.9, 1.2, -0.6), (0.8, 0.8, 0.1)), ((0.8, 2.2, 0.2), (0.8, 0.8, 0.1)), ((-0.4, 1.1, 0.9), (0.8, 0.8, 0.1))][(k // 5) % 4]
                    p = dict(set='informes', cam=[[0, *vis[0], *vis[1]], [D, vis[0][0] + 0.4, vis[0][1] - 0.15, vis[0][2] - 0.2, *vis[1]]], fov=[[0, 38]])
                elif mod == 3:    # vuelo en un día claro junto a la isla (sin whiteout)
                    p = dict(avion_ll=[[0, 168.3, -77.05, 900, rumbo_hacia((168.3, -77.05), (166.8, -77.2)), -8, 0],
                                       [D, 168.3 - D * 0.006, -77.05 - D * 0.0006, 900, rumbo_hacia((168.3, -77.05), (166.8, -77.2)), -8, 0]],
                             nubes_techo=4400, seguir=dict(off_keys=[[0, -160, 30, 120], [D, -110, 20, 150]], mira=[0, 0, 0]), fov=[[0, 40]])
                else:             # ventanilla, cielo claro
                    p = dict(avion_ll=tramo_aprox(D, 0.2, 0.2 + D * 0.004, alt=900), nubes_techo=4400, ventanilla=True, local=True,
                             cam=[[0, 5, 0.6, -2.6, 6, -0.8, -30], [D, 5, 0.6, -2.6, 2, -0.5, -30]], fov=[[0, 55]])
            else:
                p = exterior(D, 'crucero' if era == 'crucero' else 'hielo', k)
            out.append(dict(tipo='ja9_globo', t=ta, dur=D, p=dict(pagina=PAG, pie=PIE, **p))); k += 1
    # ===== GANCHO PELÍCULA (D-ESTUDIO-049, 26/12): un plano por frase, siluetas sin cara, cámara de cine =====
    h1 = t('Esta es la historia')
    out = [d for d in out if (tiempos(d)[0] if 'en' in d else d.get('t', d.get('t0', 0))) >= h1 - 0.01]
    gan = []
    def GG(en, hasta, **p):
        D = t(hasta) - t(en)
        gan.append(dict(tipo='ja9_globo', en=en, hasta=hasta, p=dict(pagina=PAG, pie=PIE, **{k: (v(D) if callable(v) else v) for k, v in p.items()})))
    CAB_ = dict(cabina=True, local=True, nubes_techo=2000)
    GG('Veintiocho de noviembre', 'Un DC-10 con', avion_ll=lambda D: tramo_aprox(D, 0.08, 0.08 + D * 0.004), nubes_techo=2000, whiteout=[[0, 0.25]],
       seguir=lambda D: dict(off_keys=[[0, -420, 130, 260], [D, -300, 90, 290]], mira=[60, 0, 0]), fov=[[0, 42]])
    GG('Un DC-10 con', 'vuela a menos de', avion_ll=lambda D: tramo_aprox(D, 0.2, 0.2 + D * 0.004), nubes_techo=2000, whiteout=[[0, 0.3]],
       seguir=lambda D: dict(off_keys=[[0, 45, -5, 48], [D, 8, -3, 42]], mira=[0, 0, 0]), fov=[[0, 42]])
    GG('vuela a menos de', 'Los pilotos creen', avion_ll=lambda D: tramo_aprox(D, 0.3, 0.3 + D * 0.004), nubes_techo=2000, whiteout=[[0, 0.3]],
       seguir=lambda D: dict(off_keys=[[0, 160, -425, 70], [D, -40, -430, 95]], mira=[0, 0, 0]), fov=[[0, 50]])
    GG('Los pilotos creen', 'Plana', avion_ll=lambda D: tramo_aprox(D, 0.5, 0.5 + D * 0.005), whiteout=[[0, 0.85]], **CAB_,
       cam=lambda D: [[0, 21.35, 1.45, 0.05, 26, 0.95, 0], [D, 21.8, 1.38, 0.1, 26, 0.95, 0]], fov=[[0, 60]], sacudida=[[0, 0.1]])
    GG('Plana', 'Delante hay un volcán', avion_ll=lambda D: tramo_aprox(D, 0.6, 0.6 + D * 0.005), whiteout=[[0, 0.9]], **CAB_,
       cam=lambda D: [[0, 23.5, 1.35, -0.45, 40, 1.2, -0.4], [D, 23.8, 1.3, -0.3, 40, 1.2, -0.2]], fov=[[0, 62]])
    GG('Delante hay un volcán', 'Y no lo ven', avion_ll=lambda D: tramo_aprox(D, 0.72, 0.72 + D * 0.005), nubes_techo=2000, whiteout=[[0, 0.0]],
       seguir=lambda D: dict(off_keys=[[0, -110, -9, 40], [D, -80, -7, 32]], mira=[2500, 500, 0]), fov=[[0, 50]])
    GG('Y no lo ven', 'No por la niebla', avion_ll=lambda D: tramo_aprox(D, 0.84, 0.84 + D * 0.004), whiteout=[[0, 0.92]], **CAB_,
       cam=lambda D: [[0, 23.3, 1.4, 0.2, 40, 1.2, 0.0], [D, 23.7, 1.35, 0.15, 40, 1.2, 0.0]], fov=[[0, 60]])
    GG('No por la niebla', 'muestran el aire limpio', avion_ll=lambda D: tramo_aprox(D, 0.4, 0.4 + D * 0.004), nubes_techo=2000, whiteout=[[0, 0.3]],
       salon=True, local=True, near=0.05, flashes=[1.2], cam=lambda D: [[0, 12.6, 0.4, 1.2, 11.4, 0.25, 2.9], [D, 12.1, 0.42, 1.35, 11.0, 0.25, 2.9]], fov=[[0, 50]])
    GG('muestran el aire limpio', 'No lo ven porque esa misma', avion_ll=lambda D: tramo_aprox(D, 0.3, 0.3 + D * 0.004, alt=600), nubes_techo=2000,
       whiteout=[[0, 0.12]], ventanilla=True, local=True, flashes=[0.6], cam=lambda D: [[0, 5, 0.6, -2.6, 6, -0.6, -30], [D, 5, 0.6, -2.6, 3, -0.4, -30]], fov=[[0, 55]])
    GG('No lo ven porque esa misma', 'Y nadie se lo dijo', set='oficina', operador=True, lineas=ES0.TERM, cambio=[4, ES0.NUEVO, 2.6],
       cam=lambda D: [[0, 1.35, 1.45, 1.5, 0.15, 1.0, -0.25], [D, 1.0, 1.35, 1.25, 0.15, 1.0, -0.25]], fov=[[0, 44]])
    GG('Y nadie se lo dijo', 'Esta es la historia', avion_ll=lambda D: tramo_aprox(D, 0.9, 0.9 + D * 0.003), whiteout=[[0, 0.88]], **CAB_,
       cam=lambda D: [[0, 21.2, 1.5, 0.0, 24.5, 0.9, 0], [D, 21.7, 1.4, 0.0, 24.5, 0.9, 0]], fov=[[0, 58]])
    out = gan + out
    return esc, ev + out, cues, golpes
