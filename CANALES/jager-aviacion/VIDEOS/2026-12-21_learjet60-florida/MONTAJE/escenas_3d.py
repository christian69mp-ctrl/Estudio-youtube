"""Learjet 60 (Florida) · versión 3D real (D-ESTUDIO-047, 24/12/2026). Misma locución y línea de tiempo que la versión aprobada.
Base 3D: mundo three.js propio (globo3d/learjet3d.html): reactor ejecutivo GENÉRICO de cola en T sin librea (no es el avión real),
tormenta con cumulonimbos, rayos y lluvia; cabina con instrumentos vivos (horizonte, altitud, velocidad vertical, OVERSPEED);
separación del timón de profundidad izquierdo; vista de radar (ESQUEMA meteorológico) con la traza; suelo urbano esquemático con
el impacto y las piezas a sus distancias del preliminar; estudio con las dos grabadoras (FDR: ya no estaba instalada; CVR: dañada).
Más el globo three.js (ruta Austin → Bahamas) y, para el cierre, el 7.º arco del MH370.
Veracidad: fuente, el preliminar de la NTSB ERA27MA026 (INVESTIGACION.md). Sin nombres, sin audio de radio, sin causa: cuándo se
separó la cola NO se sabe (las dos hipótesis se rotulan como hipótesis). Distancias de las piezas: las del informe; las direcciones
son aproximadas (NNE, NNO, NO). Novedad 3D: instrumentos de cabina que se redibujan en directo con la actitud del avión y un rayo
con destello físico que ilumina las nubes.
"""
import math
import escenas as ES0
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja3 as T3
import tecnica_ja4  # noqa: F401  (registra los jl_* para poder sustituirlos)
import tecnica_ja9 as G

pool = ES0.pool; AFINES = ES0.AFINES; COMODIN = ES0.COMODIN
SOBRE = ['ja_telemetria', 'vj_palabra', 'ja_etiqueta', 'cajanegra', 'ja_rotulo', 'ja_pregunta', 'ja_capitulo', 'progreso', 'vj_bienvenida',
         'ja_suscribir', 'ja_cifra', 'ja_final', 'recreacion', 'llamada', 'ja_cita', 'ja_altimetro', 'ja9_subtitulo']
J.M.CONVIVEN |= {('ja9_globo', b) for b in SOBRE} | {(b, 'ja9_globo') for b in SOBRE}
PAG = 'learjet3d.html'
PIE3 = 'RECREACIÓN 3D · AVIÓN GENÉRICO, NO EL REAL · DATOS: PRELIMINAR NTSB ERA27MA026'
PIER = 'ESQUEMA METEOROLÓGICO ILUSTRATIVO · NO ES LA IMAGEN DE RADAR REAL'
PIES = 'ESQUEMA · DISTANCIAS DEL PRELIMINAR NTSB · DIRECCIONES APROXIMADAS'
PIEG = 'RECREACIÓN 3D · TIERRA: NATURAL EARTH · RUTA ORIENTATIVA'
AUS = (-97.670, 30.194); MYEH = (-76.684, 25.475); FMB = (-81.95, 26.45); GRE = (-80.128, 26.626)
VUELO = [list(AUS), [-92.5, 29.2], [-88.5, 28.2], [-83.9, 27.6], list(FMB), [-81.0, 26.55], list(GRE)]
IPA = {'/ˈlɪərdʒɛt/': 'Learjet', '/ˈɒstɪn/': 'Austin', '/ˈɡriːneɪkərz/': 'Greenacres', 'ene': '', 'te': '', 'ese': '', 'be,': 'NTSB,', 'be': 'NTSB'}
# radar (metros; WPB en el origen, este +X, norte −Z)
KM = 1000.0
def xz(lon, lat): return [(lon + 80.05) * 99.5 * KM, -(lat - 26.71) * 111 * KM]
TRAZA = [xz(-84.6, 27.75), xz(-83.9, 27.6), xz(*FMB), xz(-81.0, 26.55), xz(*GRE)]
MARCAS_R = [xz(-81.87, 26.64) + ['FORT MYERS', '#ffffff'], xz(*GRE) + ['GREENACRES', '#ff4040'], xz(-78.70, 26.53) + ['FREEPORT', '#9fe3ff']]
EXT = [((-28, 5, 14), (-18, 3, 20)), ((22, 4, 12), (8, 2, 18)), ((-12, 14, 2), (6, 12, -6)), ((-34, 3, 0), (-24, 1, -10)),
       ((6, -5, 16), (-12, -3, 18)), ((14, 6, -16), (-4, 4, -20))]
COLA = [((-16, 4, -9), (-13, 5, -6)), ((-14, 7, 6), (-17, 5, 9)), ((-3, 6, -8), (-6, 7, -4))]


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
        """Trocea [t0, t0+D] en tomas de ≤ maxd s; gen(Dc, k, j, n) devuelve los parámetros de la página."""
        n = max(1, math.ceil(D / maxd)); Dc = D / n
        for j in range(n):
            k = nm[0]; nm[0] += 1
            p = gen(Dc, k, j, n)
            base = dict(pagina=PAG, pie=PIE3)
            base.update(p)
            out.append(dict(tipo='ja9_globo', t=t0 + j * Dc, dur=Dc, p=base))

    def vuelo(D, x0=0.0, z0=0.0, rumbo=60, v=230, alt=10700, al=(0, 0), cab=(0, 0), dalt=0.0):
        dx, dz = math.cos(math.radians(rumbo)), -math.sin(math.radians(rumbo))
        return [[0, x0, alt, z0, rumbo, al[0], cab[0]], [D, x0 + dx * v * D, alt + dalt, z0 + dz * v * D, rumbo, al[1], cab[1]]]

    # ---- tipos de toma
    def ext_torm(Dc, k, j, n, temblor=0.4, al=(4, 12), rayos=True, lluvia=0.5):
        a, b = EXT[k % len(EXT)]
        return dict(tormenta=True, avion=vuelo(Dc, x0=-800 + 300 * (k % 5), z0=200 * (k % 3), al=al), seguir=dict(off_keys=[[0, *a], [Dc, *b]], mira=[0, 0, 0]),
                    temblor=[[0, temblor]], lluvia=[[0, lluvia]], rayos=([0.6 + (k % 3) * 0.8] if rayos else []), fov=[[0, 42], [Dc, 38]], sacudida=[[0, temblor * 0.6]])

    def cabina(Dc, k, j, n, alt=(35000, 35000), vs=(0, 0), al=(0, 0), hielo=0.0, aviso=0.0, temblor=0.3, lluvia=0.4):
        cams = [[[0, 5.75, 0.5, 0.4, 8, 0.45, 0.1], [Dc, 5.8, 0.48, 0.3, 8, 0.4, -0.2]],
                [[0, 5.6, 0.45, -0.4, 8, 0.4, 0.3], [Dc, 5.75, 0.5, -0.3, 8, 0.45, -0.1]],
                [[0, 6.1, 0.35, 0.0, 6.7, 0.12, -0.42], [Dc, 6.05, 0.38, 0.1, 6.7, 0.12, 0.42]]]
        fr = j / n; fr2 = (j + 1) / n
        a0 = alt[0] + (alt[1] - alt[0]) * fr; a1 = alt[0] + (alt[1] - alt[0]) * fr2
        v0 = vs[0] + (vs[1] - vs[0]) * fr; v1 = vs[0] + (vs[1] - vs[0]) * fr2
        b0 = al[0] + (al[1] - al[0]) * fr; b1 = al[0] + (al[1] - al[0]) * fr2
        cab = -8 if vs[1] < -5000 else 0
        return dict(tormenta=True, avion=vuelo(Dc, al=(b0, b1), cab=(cab, cab), dalt=(a1 - a0) * 0.3048), local=True, cam=cams[(k + j) % 3],
                    fov=[[0, 64 if (k + j) % 3 < 2 else 50]], hielo=[[0, hielo]], temblor=[[0, temblor]], lluvia=[[0, lluvia]], rayos=[Dc * 0.6],
                    pfd=dict(alt=[[0, a0], [Dc, a1]], vs=[[0, v0], [Dc, v1]], aviso=[[0, aviso]], texto='OVERSPEED'))

    def cola(Dc, k, j, n, separa=(0.0, 0.0), resalta=0.0, torm=True):
        a, b = COLA[k % len(COLA)]
        return dict(tormenta=torm, avion=vuelo(Dc, al=(6, 10)), seguir=dict(off_keys=[[0, *a], [Dc, *b]], mira=[-8, 2, 0]),
                    separa=[[0, separa[0]], [Dc, separa[1]]], resalta=[[0, resalta]], temblor=[[0, 0.3]], lluvia=[[0, 0.3 if torm else 0]], fov=[[0, 44], [Dc, 40]])

    def radar(Dc, k, j, n, t0=0.0, t1=1.0, foco=None):
        cx, cz = foco or xz(-80.9, 26.6)
        h = [150, 120, 190][k % 3] * KM
        fr = j / n; fr2 = (j + 1) / n
        return dict(pie=PIER, radar=dict(traza=TRAZA, t=[[0, t0 + (t1 - t0) * fr], [Dc, t0 + (t1 - t0) * fr2]], marcas=MARCAS_R), avion=[[0, 0, -5000, 0, 0, 0, 0]],
                    cam=[[0, cx - 25 * KM + (k % 3) * 18 * KM, h, cz + 95 * KM, cx, 0, cz], [Dc, cx + 12 * KM, h * 0.85, cz + 70 * KM, cx + 15 * KM, 0, cz]], fov=[[0, 45]])

    def suelo(Dc, k, j, n, piezas=(1.0, 1.0)):
        ang = math.radians(65 + 25 * (k % 3)); ang2 = ang + math.radians(15)
        cxc, czc = -1600, -3100
        R = [5500, 4500, 6500][k % 3]; Hh = [7000, 6000, 8500][k % 3]
        return dict(pie=PIES, tierra=True, sin_nubes=True, niebla=0.00003, sin_avion=True, avion=[[0, 0, -5000, 0, 0, 0, 0]],
                    cam=[[0, cxc + R * math.cos(ang), Hh, czc + R * math.sin(ang), cxc, 0, czc], [Dc, cxc + R * math.cos(ang2), Hh * 0.92, czc + R * math.sin(ang2), cxc, 0, czc]],
                    piezas=[[0, piezas[0]], [Dc, piezas[1]]], fov=[[0, 50]])

    def caida_alta(Dc, k, j, n):
        a, b = EXT[(k + 2) % len(EXT)]
        al0, al1 = 20 + 40 * j / n, 20 + 40 * (j + 1) / n
        return dict(tormenta=True, avion=[[0, 0, 9000 - 1500 * j, 0, 60, al0, -25], [Dc, 230 * Dc * 0.5, 9000 - 1500 * j - 100 * Dc * 6, -230 * Dc * 0.8, 70, al1, -32]],
                    seguir=dict(off_keys=[[0, *a], [Dc, *b]], mira=[0, 0, 0]), temblor=[[0, 0.8]], lluvia=[[0, 0.6]], rayos=[0.4 + 0.7 * (k % 2)], sacudida=[[0, 0.8]], fov=[[0, 46]])

    def caida_tierra(Dc, k, j, n):
        # vista desde tierra (como los vídeos): picado pronunciado, morro abajo; termina en el aire, sin el impacto
        a0 = 1100 - 900 * j / n; a1 = 1100 - 900 * (j + 1) / n
        x0 = -420 + 300 * j / n; x1 = -420 + 300 * (j + 1) / n
        return dict(tierra=True, avion=[[0, x0, a0, 650 - 500 * j / n, 100, 10, -55], [Dc, x1, a1, 650 - 500 * (j + 1) / n, 100, 12, -62]],
                    cam=[[0, -150 + 40 * (k % 2), 3, 760, x0, a0 - 10, 650 - 500 * j / n], [Dc, -146 + 40 * (k % 2), 3, 764, x1, a1 - 10, 650 - 500 * (j + 1) / n]],
                    fov=[[0, 14], [Dc, 10]], near=0.5, piezas=[[0, -1]])

    def cargas(Dc, k, j, n, c0=0.2, c1=1.0):
        offs = [[[0, -10, 9, 22], [Dc, -4, 8, 24]], [[0, 12, 6, -20], [Dc, 4, 7, -24]], [[0, -24, 4, -8], [Dc, -20, 6, 8]]][k % 3]
        return dict(avion=vuelo(Dc, al=(0, 0), alt=7000), seguir=dict(off_keys=offs, mira=[-2, 0, 0]), cargas=[[0, c0 + (c1 - c0) * j / n], [Dc, c0 + (c1 - c0) * (j + 1) / n]], fov=[[0, 44]])

    def estudio(Dc, k, j, n):
        cams = [[[0, -2.4, 2.0, 3.6, -0.6, 1.2, 0], [Dc, -1.2, 1.8, 3.0, -0.6, 1.2, 0]], [[0, 2.6, 1.9, 3.4, 0.8, 1.2, 0], [Dc, 1.4, 1.7, 2.8, 0.8, 1.2, 0]],
                [[0, 0, 2.4, 4.8, 0, 1.2, 0], [Dc, 0.6, 2.1, 4.0, 0, 1.2, 0]]]
        return dict(estudio=True, avion=[[0, 0, -5000, 0, 0, 0, 0]], cam=cams[(k + j) % 3], fov=[[0, 42]])

    def globo_ruta(t0, D):
        out.append(dict(tipo='ja9_globo', t=t0, dur=D,
                        p=dict(pie=PIEG, ruta=VUELO, gc=False, prevista=[list(AUS), list(MYEH)], avion=[[0, 0.0], [0.15, 0.0], [0.85, 1.0], [1, 1.0]],
                               t_ruta0=0.3, t_ruta=min(6.0, D - 0.5), cam=[[0, -88, 28.5, 1.1, 10, 0], [0.5, -86, 28.0, 0.55, 30, 40], [1, -80.6, 26.6, 0.14, 45, 60]],
                               seguir=[[0, 0.0], [0.3, 0.5], [0.85, 0.6], [1, 0.4]],
                               puntos=[dict(lonlat=AUS, codigo='AUS', nombre='AUSTIN'), dict(lonlat=MYEH, codigo='MYEH', nombre='NORTH ELEUTHERA · BAHAMAS'),
                                       dict(lonlat=GRE, codigo='GREENACRES', nombre='FLORIDA', color='#ff4040')],
                               escala_avion=0.007, alt_vis=0.006, esc_rot=1.0, grosor=0.0009, esc_pin=0.6, detalle=(-84.5, 24.0, -75.8, 28.8),
                               hud=dict(datos='1 NOV 2026 · LEARJET 60 · AUSTIN → BAHAMAS · 9 A BORDO'))))

    def globo_mh370(t0, D):
        SUB = T3.SUBSAT
        lin = [dict(pts=[list(q) for q in T3.circulo_geo(SUB, r, *T3.ARCO_SECTOR, n=60)], color='#ff4040' if i == 6 else '#e6be5a', t0=0.3 + i * 0.35, t1=0.6 + i * 0.35)
               for i, r in enumerate(T3.ARCOS[:7])]
        out.append(dict(tipo='ja9_globo', t=t0, dur=D, p=dict(pie='RECREACIÓN 3D · TIERRA: NATURAL EARTH · ARCOS: ESQUEMA', ruta=(SUB, (95, -30)), sin_ruta=True, sin_avion=True,
                                                            avion=[[0, 0], [1, 0]], lineas=lin, cam=[[0, 86, -4, 1.7, 0, 0], [1, 92, -18, 1.25, 15, 10]],
                                                            puntos=[dict(lonlat=SUB, codigo='INMARSAT', nombre='')], esc_pin=1.4, hud=dict(datos='MH370 · LAS DOS GRABADORAS, EN EL FONDO DEL MAR'))))

    # ---- sustitución de las escenas antiguas
    for e in viejos:
        ty = e['tipo']; p = e.get('p', {}); t0, t1 = tiempos(e); D = t1 - t0
        if D <= 0.2:
            continue
        if ty == 'jl_cola':
            if p.get('separa', 1.0) <= 1.0:   # gancho: el trozo se suelta en plena tormenta
                plano(t0, D, lambda Dc, k, j, n: cola(Dc, k, j, n, separa=(0.0 if j == 0 else 0.55, 0.55 if j == 0 else 1.0), resalta=0.6), maxd=4.0)
            else:                              # explicación: superficies resaltadas, luego la separación
                plano(t0, D, lambda Dc, k, j, n: cola(Dc, k, j, n, separa=(0.0, 0.0) if j < n - 1 else (0.0, 0.9), resalta=1.0, torm=False), maxd=4.5)
        elif ty == 'jl_meteo':
            plano(t0, D, lambda Dc, k, j, n: radar(Dc, k, j, n, 0.75, 0.88, foco=xz(-81.0, 26.6)), maxd=4.5)
        elif ty == 'jl_florida':
            fase = p.get('fase', 'ruta')
            if fase == 'ruta' and t0 < 40:
                globo_ruta(t0, min(D, 12.0))
            elif fase == 'ruta':
                plano(t0, D, lambda Dc, k, j, n: radar(Dc, k, j, n, 0.3, 0.71, foco=xz(-82.6, 27.0)), maxd=4.5)
            elif fase == 'aviso':
                plano(t0, D, lambda Dc, k, j, n: radar(Dc, k, j, n, 0.71, 0.76, foco=xz(-81.5, 26.5)), maxd=4.5)
            else:   # final: vídeos desde tierra
                plano(t0, D, caida_tierra, maxd=3.5)
        elif ty == 'jl_grabadoras':
            plano(t0, D, estudio, maxd=4.5)
        elif ty == 'jl_caida':
            plano(t0, D, caida_alta, maxd=4.0)
        elif ty == 'jl_piezas':
            plano(t0, D, lambda Dc, k, j, n: suelo(Dc, k, j, n, piezas=(j / n, (j + 1) / n + 0.1)), maxd=4.5)
        elif ty == 'vj_cabina':
            a = p.get('alt', (35000, 35000)); bn = p.get('banco', (0, 0)); ala = p.get('alarma', 0)
            if a[0] == a[1] and bn == (0, 0):     # hielo a 35.000 pies
                plano(t0, D, lambda Dc, k, j, n: cabina(Dc, k, j, n, alt=a, hielo=0.3 + 0.5 * (j + 1) / n, temblor=0.2), maxd=4.5)
            elif a[1] - a[0] > 0:                 # turbulencia ±300 ft
                plano(t0, D, lambda Dc, k, j, n: cabina(Dc, k, j, n, alt=(35000, 35300), vs=(1500, -1800), al=bn, hielo=0.8, temblor=0.9), maxd=4.5)
            elif ala:                             # sobrevelocidad
                plano(t0, D, lambda Dc, k, j, n: cabina(Dc, k, j, n, alt=(30000, 22000), vs=(-10000, -20000), al=bn, hielo=0.8, aviso=1.0, temblor=1.0), maxd=4.0)
            else:                                 # 60° de alabeo
                plano(t0, D, lambda Dc, k, j, n: cabina(Dc, k, j, n, alt=(15000, 6000), vs=(-20000, -30000), al=bn, hielo=0.8, aviso=1.0, temblor=1.0), maxd=4.0)
        elif ty == 'vj_vuelo':
            plano(t0, D, cargas, maxd=4.5)
        elif ty == 'ja_dos_informes':
            h = D / 2
            plano(t0, h, lambda Dc, k, j, n: cola(Dc, k, j, n, separa=(0.0, 0.9), resalta=0.8), maxd=4.5)
            plano(t0 + h, D - h, caida_alta, maxd=4.5)
            ev.append(dict(tipo='ja_rotulo', t=t0 + 0.4, dur=min(4.0, h - 0.4), p=dict(lineas=[('HIPÓTESIS A', J.AMB), 'SE ROMPE, LUEGO CAE'], y=170, size=90, stagger=0.5, fondo=False)))
            ev.append(dict(tipo='ja_rotulo', t=t0 + h + 0.4, dur=min(4.0, D - h - 0.4), p=dict(lineas=[('HIPÓTESIS B', J.AMB), 'CAE, LUEGO SE ROMPE'], y=170, size=90, stagger=0.5, fondo=False)))
        elif ty == 'jp_fichas':
            items = p.get('items', []); paso = p.get('paso', 3.6)
            gens = [lambda Dc, k, j, n: radar(Dc, k, j, n, 0.71, 0.78), lambda Dc, k, j, n: cabina(Dc, k, j, n, hielo=0.8, temblor=0.2),
                    lambda Dc, k, j, n: ext_torm(Dc, k, j, n, temblor=0.9), lambda Dc, k, j, n: cabina(Dc, k, j, n, alt=(30000, 22000), vs=(-10000, -20000), al=(20, 40), hielo=0.8, aviso=1.0, temblor=1.0),
                    lambda Dc, k, j, n: suelo(Dc, k, j, n)]
            seg = D / max(1, len(items))
            for i, (hh, txt, col) in enumerate(items):
                plano(t0 + i * seg, seg, gens[i % len(gens)], maxd=4.5)
                ev.append(dict(tipo='ja_rotulo', t=t0 + i * seg + 0.2, dur=seg - 0.4, p=dict(lineas=[(hh, col), txt], y=160, size=84, stagger=0.4, fondo=False)))
        elif ty == 'jm_mapa':
            globo_mh370(t0, D)
        else:
            plano(t0, D, ext_torm)

    # ---- huecos: alternar exterior en tormenta, cabina tranquila, radar y suelo
    occ = sorted(iv(d) for d in out)
    fin = L.fin + 32.0; libres = []; cur = 0.3
    for a, b in occ:
        if a > cur + 0.4:
            libres.append((cur, a))
        cur = max(cur, b)
    if fin > cur + 0.4:
        libres.append((cur, fin))
    gens = [ext_torm, lambda Dc, k, j, n: cabina(Dc, k, j, n, hielo=0.0, temblor=0.15, lluvia=0.2), lambda Dc, k, j, n: radar(Dc, k, j, n, 0.6, 0.9), ext_torm]
    m = 0
    for a, b in libres:
        n = max(1, math.ceil((b - a) / 5.0)); paso = (b - a) / n
        for j in range(n):
            plano(a + j * paso, paso, gens[m % len(gens)]); m += 1

    # ---- D-047: nada de rachas largas del mismo tipo de toma (más de ~9 s): se intercala otro tipo
    def tipo(p):
        if 'pagina' not in p: return 'globo'
        if 'radar' in p: return 'radar'
        if p.get('estudio'): return 'estudio'
        if p.get('local'): return 'cabina'
        if p.get('tierra') and p.get('sin_avion'): return 'suelo'
        return 'ext'
    out.sort(key=lambda d: iv(d)[0])
    prev, ini = None, 0.0
    for i, d in enumerate(out):
        a, b = iv(d); ty = tipo(d['p'])
        if ty == prev and a - ini >= 7.0 and a > 12:
            Dc = b - a; k = nm[0]; nm[0] += 1
            alt = cabina(Dc, k, 0, 1, hielo=0.4, temblor=0.4) if ty == 'ext' else ext_torm(Dc, k, 0, 1)
            base = dict(pagina=PAG, pie=PIE3); base.update(alt); d['p'] = base; ty = tipo(base); ini = a
        elif ty != prev:
            ini = a
        prev = ty

    # ---- tipografía cinética en el gancho (como la v2)
    ev += G.eventos_subtitulo(L, 0.0, t('Uno de noviembre'), clave=['cola', 'seis', 'cincuenta', 'nueve', 'tormenta', 'grabadora', 'ni'], sustituir=IPA)
    golpes = list(golpes) + [t('Y en el último segundo')]
    return esc, ev + out, cues, golpes
