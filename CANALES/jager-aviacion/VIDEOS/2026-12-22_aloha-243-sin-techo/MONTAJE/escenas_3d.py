"""Aloha 243 · versión 3D real (D-ESTUDIO-047, 23-24/12/2026). Misma locución y misma línea de tiempo que la v1.
Todo el fondo es un único mundo three.js (globo3d/aloha3d.html) renderizado con la cámara 3D del propio motor:
737-200 GENÉRICO sin librea (techo que se arranca, interior con siluetas sin cara, cabina de vuelo), océano e islas
ESQUEMÁTICAS, pista 02 de Kahului esquemática, pasarela ilustrativa en Hilo, junta solapada en macro y tramo de fuselaje
que «respira». Más el globo 3D (Hawái y el puente a Japón). Sin banco de imágenes.
Rótulos, cifras, capítulos y llamadas se conservan de la v1 (escenas.py) encima del 3D.
Datos: NTSB AAR-89/03 (ver INVESTIGACION.md). La escena es una recreación: nada de lo que se ve es imagen real.
Novedad 3D respecto a la pieza anterior: un solo mundo continuo con el ESTADO del avión animado (techo, restos, flaps,
tren, temblor) y cámara que pasa de plano general a cabina de vuelo, pasillo y macro de la junta sin cambiar de motor.
"""
import math
import escenas as ES0
import estilo_ja as J
import vuelo_ja as V

pool = ES0.pool; AFINES = ES0.AFINES; COMODIN = ES0.COMODIN
PAG = 'aloha3d.html'
PIE = 'RECREACIÓN 3D · AVIÓN GENÉRICO SIN LIBREA · ISLAS Y PISTA ESQUEMÁTICAS'
ITO = (-155.048, 19.721); HNL = (-157.922, 21.318); OGG = (-156.430, 20.899); HND = (139.78, 35.55)
SOBRE = ['ja_cifra', 'vj_palabra', 'ja_capitulo', 'progreso', 'ja_rotulo', 'vj_bienvenida', 'ja_suscribir', 'ja_final', 'ja_etiqueta']
J.M.CONVIVEN |= {('ja9_globo', b) for b in SOBRE} | {(b, 'ja9_globo') for b in SOBRE}

H = (-60000.0, 2.0, 12500.0)                  # plataforma de Hilo (ilustrativa)
T = (241.0, -9513.0); DIR = (0.342, -0.940)   # umbral y sentido de la pista 02 (esquemática); rumbo 70° en el mundo
SUELO = 6.9                                   # altura del centro del avión con las ruedas en la pista


def vuelo(x0, z0, a0, rumbo, v, D, a1=None, roll=(0, 0), pitch=(2, 2)):
    dx, dz = math.cos(math.radians(rumbo)), -math.sin(math.radians(rumbo))
    a1 = a0 if a1 is None else a1
    return [[0, x0, a0, z0, rumbo, roll[0], pitch[0]], [D, x0 + dx * v * D, a1, z0 + dz * v * D, rumbo, roll[1], pitch[1]]]


def pista(s, alt):
    return T[0] + DIR[0] * s, alt, T[1] + DIR[1] * s


def construir(L):
    esc, ev, cues, golpes = ES0.construir(L)
    ev = [e for e in ev if e['tipo'] not in V.LLENAS]
    t = L.t
    out = []

    def E(en, hasta, off=0.0, **p):
        D = t(hasta) - t(en) - off
        d = dict(tipo='ja9_globo', en=en, hasta=hasta, p=dict(pagina=PAG, pie=PIE, **{k: (v(D) if callable(v) else v) for k, v in p.items()}))
        if off:
            d['off'] = off
        out.append(d)

    CRU = (-30000.0, 25000.0); A = 7300.0
    # ===== GANCHO PELÍCULA (D-ESTUDIO-049, 26/12): un plano por frase, siluetas sin cara, cámara de cine =====
    # P1 · travelling bajo junto al fuselaje: crucero tranquilo, sol
    E('A veinticuatro mil pies', 'se quedó sin techo', avion=lambda D: vuelo(CRU[0], CRU[1], A, 40, 130, D),
      seguir=lambda D: dict(off_keys=[[0, 34, -3, 15], [D, 14, -1, 12]], mira=[0, 1, 0]), fov=[[0, 38]])
    # P2 · picado desde atrás: el techo se arranca con la palabra «techo»
    E('se quedó sin techo', 'Noventa y cinco personas', avion=lambda D: vuelo(CRU[0] + 300, CRU[1] - 250, A, 40, 130, D),
      techo=[[0.55, 0], [1.0, 1]], restos=[[0.6, 0], [2.4, 1]], viento=[[0.6, 0], [0.9, 1]],
      seguir=lambda D: dict(off_keys=[[0, -16, 9, 7], [D, -13, 10.5, 5]], mira=[5, 0, 0]), sacudida=[[0.5, 0], [0.62, 1], [1.1, 0.5]], fov=[[0, 44]])
    # P3 · cabina abierta: 95 siluetas sentadas bajo el cielo, travelling hacia atrás
    E('Noventa y cinco personas', 'Pero todos los pasajeros', techo=[[0, 1]], local=True, viento=[[0, 1]], temblor=[[0, 0.6]],
      avion=lambda D: vuelo(CRU[0] + 600, CRU[1] - 500, A, 40, 130, D),
      cam=lambda D: [[0, 10.2, 1.25, 0.15, -6, 0.2, 0], [D, 10.9, 1.7, 0.05, -6, 0.0, 0]], fov=[[0, 64]], sacudida=[[0, 0.3]])
    # P4 · detalle: los cinturones abrochados, travelling lateral a la altura del regazo
    E('Pero todos los pasajeros', 'Y todos sobrevivieron', techo=[[0, 1]], local=True, temblor=[[0, 0.7]], viento=[[0, 0.6]],
      avion=lambda D: vuelo(CRU[0] + 900, CRU[1] - 760, A, 40, 130, D),
      cam=lambda D: [[0, 5.52, 0.2, -1.15, 4.85, -0.02, -0.95], [D, 5.5, 0.24, -0.55, 4.85, 0.0, -0.75]], fov=[[0, 72]])
    # P5 · contraplano cenital: desde el cielo, mirando dentro del hueco; la cámara sube
    E('Y todos sobrevivieron', 'El avión aterrizó trece', techo=[[0, 1]], local=True, viento=[[0, 1]], temblor=[[0, 0.4]],
      avion=lambda D: vuelo(CRU[0] + 1500, CRU[1] - 1260, A, 40, 130, D),
      cam=lambda D: [[0, 4.4, 3.6, 0.2, 6.0, 0, 0], [D, 3.6, 8.5, 0.6, 6.0, 0, 0]], fov=[[0, 52]])
    # P6 · la toma en Maui: cámara baja que corre junto al avión, bomberos al fondo
    def toma_g(D):
        a = pista(-420, 0); b = pista(40, 0); c = pista(380, 0)
        return [[0, a[0], 34, a[2], 70, 0, 3], [1.6, b[0], SUELO, b[2], 70, 0, 4], [D, c[0], SUELO, c[2], 70, 0, 0.5]]
    E('El avión aterrizó trece', 'Pero lo más inquietante', techo=[[0, 1]], flaps=[[0, 0.3]], tren=[[0, 1]], avion=toma_g,
      seguir=lambda D: dict(off_keys=[[0, 6, -3.5, 34], [D, -22, -4.5, 30]], mira=[2, -1.5, 0]), fov=[[0, 40]], sacudida=[[1.5, 0], [1.65, 0.8], [2.2, 0]])
    # P7 · grúa sobre Hilo, horas antes: plataforma, terminal y el avión en la pasarela
    E('Pero lo más inquietante', 'pasó antes de despegar', avion=[[0, H[0], 5.75, H[2], 0, 0, 0]], sin_mar=True, pasajero=[[0, 0.2]],
      cam=lambda D: [[0, H[0] - 70, 55, H[2] + 85, H[0] + 6, 4, H[2] - 6], [D, H[0] - 12, 9, H[2] + 24, H[0] + 8, 5, H[2] - 5]], fov=[[0, 40]])
    # P8 · por encima del hombro: la pasajera (silueta sin cara) avanza por la pasarela hacia la puerta
    E('pasó antes de despegar', 'Y nadie dijo nada', avion=[[0, H[0], 5.75, H[2], 0, 0, 0]], sin_mar=True, grieta=[[0, 1]],
      pasajero=lambda D: [[0, 0.5], [D, 0.78]],
      cam=lambda D: [[0, H[0] + 10.55, 6.15, H[2] - 2.3 - 19 + 0.5 * 17 - 2.4, H[0] + 10.3, 5.7, H[2] - 1.9],
                     [D, H[0] + 10.5, 6.1, H[2] - 2.3 - 19 + 0.78 * 17 - 2.0, H[0] + 10.3, 5.8, H[2] - 1.9]], fov=[[0, 46]])
    # P9 · empuje lento hacia la grieta de la fila de remaches; la silueta, parada, mira el fuselaje
    E('Y nadie dijo nada', 'Veintiocho de abril', avion=[[0, H[0], 5.75, H[2], 0, 0, 0]], sin_mar=True, grieta=[[0, 1]],
      pasajero=[[0, 0.84]], sil_gira=[[0, 90]],
      cam=lambda D: [[0, H[0] + 9.5, 6.6, H[2] - 3.1, H[0] + 10.4, 6.6, H[2] - 1.75], [D, H[0] + 10.3, 6.63, H[2] - 2.35, H[0] + 10.55, 6.6, H[2] - 1.75]], fov=lambda D: [[0, 40], [D, 30]])
    # 5 · globo 3D: Hilo → Honolulu (real)
    out.append(dict(tipo='ja9_globo', en='Veintiocho de abril', hasta='A la una y cuarenta y seis',
                    p=dict(ruta=(ITO, HNL), avion=[[0, 0.0], [0.25, 0.0], [1, 0.25]], t_ruta=0.6, escala_avion=0.006, alt_vis=0.004,
                           cam=[[0, -150, 12, 1.4, 0, 0], [1, -156.3, 20.2, 0.16, 35, 300]], esc_pin=0.6,
                           puntos=[dict(lonlat=ITO, codigo='ITO', nombre='HILO'), dict(lonlat=HNL, codigo='HNL', nombre='HONOLULU'), dict(lonlat=OGG, codigo='OGG', nombre='MAUI')],
                           hud=dict(datos='28 ABR 1988 · ALOHA 243 · BOEING 737-200'))))
    # 6 · crucero tranquilo, techo entero
    E('A la una y cuarenta y seis', 'Y los pilotos oyen', avion=lambda D: vuelo(CRU[0] - 800, CRU[1] + 700, A, 40, 130, D),
      seguir=dict(off_keys=[[0, 30, 6, 40], [3.5, -10, 10, 45]], mira=[0, 0, 0]), fov=[[0, 38]])
    # 7 · cabina: estallido seco, silbido, viento
    E('Y los pilotos oyen', 'La puerta de la cabina', avion=lambda D: vuelo(CRU[0], CRU[1], A, 40, 130, D), techo=[[0.5, 0], [1.0, 1]], local=True,
      cam=lambda D: [[0, 12.2, 0.6, 0.15, 16, 0.4, -0.3], [D, 12.3, 0.6, 0.1, 16, 0.6, 0.3]], sacudida=lambda D: [[0.4, 0], [0.6, 1], [D, 0.5]], temblor=[[0.6, 0], [1.2, 0.8]], fov=[[0, 62]])
    # 8 · se gira: no hay puerta, cielo azul donde estaba el techo
    E('La puerta de la cabina', 'Se han soltado unos cinco', techo=[[0, 1]], local=True, avion=lambda D: vuelo(CRU[0], CRU[1], A, 40, 130, D), temblor=[[0, 0.7]],
      cam=lambda D: [[0, 12.4, 0.75, -0.55, 16, 0.6, -0.4], [2.0, 12.5, 0.8, -0.5, 13, 0.9, 1.5], [D, 12.5, 0.85, -0.3, 4, 1.3, 0.1]], fov=[[0, 60]], sacudida=[[0, 0.4]])
    # 9 · el hueco desde fuera: cinco metros y medio
    E('Se han soltado unos cinco', 'En la cabina, la señal', techo=[[0, 1]], restos=[[0, 0.5], [7, 1]], local=True, avion=lambda D: vuelo(CRU[0] + 2000, CRU[1] - 1700, A, 40, 130, D),
      cam=lambda D: [[0, 14, 9, -9, 5.7, 0, 0], [D, 0, 10, 8, 5.7, 0, 0]], fov=[[0, 40]], temblor=[[0, 0.5]])
    # 10 · la señal de cinturones encendida; azafatas de pie (sin mostrar a nadie salir despedido)
    E('En la cabina, la señal', 'Nunca la encontraron', techo=[[0, 1]], local=True, avion=lambda D: vuelo(CRU[0] + 2600, CRU[1] - 2200, A, 40, 130, D),
      cam=lambda D: [[0, 1.0, 0.7, 0.2, 9, 0.9, 0], [D, 2.5, 0.75, 0.15, 9, 1.4, 0]], fov=[[0, 55]], temblor=[[0, 0.6]])
    E('Nunca la encontraron', 'Si te gusta entender', techo=[[0, 1]], avion=lambda D: vuelo(CRU[0] + 3400, CRU[1] - 2900, A, 40, 130, D),
      seguir=dict(off_keys=[[0, 60, 30, 70], [9, 20, 55, 95]], mira=[0, 0, 0]), fov=[[0, 34]])
    # 11 · llamada a suscribirse: plano amplio entre nubes
    E('Si te gusta entender', 'El comandante toma', techo=[[0, 1]], avion=lambda D: vuelo(CRU[0] + 5000, CRU[1] - 4200, A, 40, 130, D),
      seguir=dict(off_keys=[[0, -160, 40, -120], [7, -120, 25, -170]], mira=[0, 0, 0]), fov=[[0, 30]])
    # 12 · el comandante a los mandos: lo nota «suelto»
    E('El comandante toma', 'Se ponen las máscaras', techo=[[0, 1]], local=True, avion=lambda D: vuelo(CRU[0] + 6000, CRU[1] - 5000, A, 40, 130, D, roll=(-3, 4)), temblor=[[0, 1]],
      cam=lambda D: [[0, 11.9, 0.95, 0.35, 14, 0.15, -0.6], [D, 12.0, 0.9, 0.0, 14, 0.25, -0.6]], fov=[[0, 55]])
    # 13 · descenso de emergencia (≈ 4.100 ft/min)
    E('Se ponen las máscaras', 'Hay tanto ruido', techo=[[0, 1]], avion=lambda D: vuelo(-8000, 6000, 6600, 40, 125, D, 5400, pitch=(-6, -7), roll=(0, -4)), temblor=[[0, 0.7]],
      seguir=dict(off_keys=[[0, 45, 18, -50], [10, -30, 25, -70]], mira=[0, -5, 0]), fov=[[0, 38]])
    # 14 · ruido: se hablan por señas; 7700 en el transpondedor
    E('Hay tanto ruido', 'A catorce mil pies', techo=[[0, 1]], local=True, avion=lambda D: vuelo(-6000, 4500, 5000, 40, 120, D, 4400, pitch=(-6, -6)), temblor=[[0, 0.8]],
      cam=lambda D: [[0, 12.0, 0.4, 0.6, 13.6, 0.1, -0.2], [D, 13.0, 0.25, 0.2, 13.6, 0.0, 0.25]], fov=[[0, 50]])
    # 15 · contacto con Maui: el océano y la isla delante
    E('A catorce mil pies', 'Más abajo, el comandante', techo=[[0, 1]], avion=lambda D: vuelo(-5000, 3000, 4270, 55, 115, D, 3500, pitch=(-5, -5)),
      seguir=dict(off_keys=[[0, -70, 25, 30], [7, -55, 10, 45]], mira=[200, -120, 0]), fov=[[0, 45]])
    # 16 · flaps: más allá de 5 se vuelve más difícil de controlar
    E('Más abajo, el comandante', 'Y los problemas no paran', techo=[[0, 1]], flaps=[[0, 0.15], [3, 0.6], [6, 0.6], [8, 0.3]], temblor=[[0, 0.3], [3.5, 1], [8, 0.4]],
      avion=lambda D: vuelo(-3500, 600, 2500, 60, 100, D, 1500, pitch=(-3, -3)),
      seguir=lambda D: dict(off_keys=[[0, -14, 3, 14], [D, -10, 2.5, 11]], mira=[-3, -1, 6]), fov=[[0, 50]])
    # 17 · la luz del tren de morro no se enciende; el motor izquierdo deja de funcionar
    E('Y los problemas no paran', 'El comandante lo resume', techo=[[0, 1]], flaps=[[0, 0.3]], tren=[[0, 0], [2.5, 1]],
      avion=lambda D: vuelo(-2200, -2000, 1300, 65, 90, D, 1100, pitch=(-2, -2)),
      seguir=lambda D: dict(off_keys=[[0, 16, -4, -9], [3.5, 4, -3, -12], [D, -2, -1.5, -11]], mira_keys=[[0, 10, -2.5, 0], [3.5, 1.6, -1.7, -4.9], [7, 1.6, -1.7, -4.9]]), fov=[[0, 45]])
    # 18 · temblando, balanceándose, elástico: aproximación a la 02
    E('El comandante lo resume', 'A la una y cincuenta y ocho', techo=[[0, 1]], flaps=[[0, 0.3]], tren=[[0, 1]], temblor=[[0, 1]],
      avion=lambda D: [[0, *pista(-3200, 260)[0:1], 260, pista(-3200, 260)[2], 70, -4, -1], [D, pista(-3200 + 88 * D, 0)[0], 260 - 18 * D, pista(-3200 + 88 * D, 0)[2], 70, 4, -1]],
      seguir=lambda D: dict(off_keys=[[0, -40, 6, 22], [D, -30, 3, 18]], mira=[300, -30, 0]), fov=[[0, 42]])
    # 19 · toma en la pista 02 de Kahului, 13 minutos después; se detiene
    def toma(D):
        a = pista(-700, 0); b = pista(0, 0); c = pista(350, 0); d = pista(1400, 0); e = pista(1600, 0)
        return [[0, a[0], 70, a[2], 70, 0, 0], [3.5, b[0], 20, b[2], 70, 0, 2], [5.0, c[0], SUELO, c[2], 70, 0, 4], [6.0, c[0] + DIR[0] * 80, SUELO, c[2] + DIR[1] * 80, 70, 0, 0],
                [D - 1.5, d[0], SUELO, d[2], 70, 0, 0], [D, e[0], SUELO, e[2], 70, 0, 0]]
    E('A la una y cincuenta y ocho', 'Pero ahora viene lo que más', techo=[[0, 1]], flaps=[[0, 0.3]], tren=[[0, 1]], avion=toma, relativo=True,
      cam=lambda D: [[0, -140, 10, 90, 0, 0, 0], [5, -60, 6, 60, 0, 2, 0], [D, 40, 18, 70, 0, 0, 0]], fov=[[0, 40]])
    # 20 · lo que más pesa: la cámara sube sobre el avión parado
    E('Pero ahora viene lo que más', 'Antes de despegar, en Hilo', techo=[[0, 1]], flaps=[[0, 0.3]], tren=[[0, 1]], avion=[[0, *pista(1600, 0)[0:1], SUELO, pista(1600, 0)[2], 70, 0, 0]],
      relativo=True, cam=[[0, 20, 6, 40, 0, 0, 0], [3.4, 10, 60, 30, 0, 0, 0]], fov=[[0, 45]])
    # 21 · Hilo: la pasajera sube por la pasarela (silueta sin cara) y ve la grieta en la fila de remaches
    E('Antes de despegar, en Hilo', 'Y vio una grieta', avion=[[0, H[0], 5.75, H[2], 0, 0, 0]], sin_mar=True, pasajero=[[0, 0.15], [5, 0.85]], grieta=[[0, 1]],
      cam=lambda D: [[0, H[0] + 10.3, 6.3, H[2] - 20.0, H[0] + 10.3, 5.6, H[2] - 2.0], [D, H[0] + 10.4, 6.0, H[2] - 9.0, H[0] + 10.3, 5.8, H[2] - 1.9]], fov=[[0, 50]])
    E('Y vio una grieta', '¿Por qué había una grieta?', avion=[[0, H[0], 5.75, H[2], 0, 0, 0]], sin_mar=True, grieta=[[0, 0.15], [3, 1]], pasajero=[[0, 0.9]],
      cam=lambda D: [[0, H[0] + 9.6, 6.55, H[2] - 2.9, H[0] + 10.2, 6.6, H[2] - 1.7], [D, H[0] + 10.9, 6.62, H[2] - 2.25, H[0] + 10.7, 6.6, H[2] - 1.7]], fov=[[0, 40], [8, 30]])
    # 22 · un avión de 1969 con 89.680 ciclos: saltos cortos entre islas
    E('¿Por qué había una grieta?', 'Cada vuelo, la cabina', avion=lambda D: vuelo(-20000, 15000, 1800, 40, 120, D, 2400, pitch=(6, 4)),
      seguir=lambda D: dict(off_keys=[[0, -60, -10, 40], [8, 10, -20, 60], [D, 60, 5, 50]], mira=[0, 0, 0]), fov=[[0, 36]])
    # 23 · la cabina se infla y se desinfla; la junta solapada con tres filas de remaches
    E('Cada vuelo, la cabina', 'Y las chapas del fuselaje', estudio=True, respira=[[0, 1]], cam=lambda D: [[0, 9, 6, 2, 0, 3, -8], [D, 5, 5, 6, 0, 3, -8]], fov=[[0, 40]])
    E('Y las chapas del fuselaje', 'En este avión, ese pegado', estudio=True, cam=lambda D: [[0, -1.6, 0.9, 1.4, 0, 0, 0], [D, -0.4, 0.45, 0.7, 0.1, 0, 0]], fov=[[0, 35]])
    # 24 · el pegado se suelta, entra corrosión, aparecen grietas por fatiga
    E('En este avión, ese pegado', 'La ene te ese be concluyó', estudio=True, corrosion=[[1.5, 0], [4, 0.9]], grieta=[[4.5, 0], [8.5, 1]],
      cam=lambda D: [[0, 0.5, 0.55, 0.8, 0, 0, 0.1], [D, 0.9, 0.3, 0.5, 0.4, 0, 0.15]], fov=lambda D: [[0, 35], [D, 28]])
    # 25 · la NTSB: el mantenimiento no lo detectó; la FAA
    E('La ene te ese be concluyó', 'También señaló a la autoridad', avion=[[0, H[0], 5.75, H[2], 0, 0, 0]], sin_mar=True, grieta=[[0, 1]],
      cam=lambda D: [[0, H[0] + 110, 28, H[2] + 70, H[0], 6, H[2]], [D, H[0] + 45, 10, H[2] + 40, H[0] + 4, 6, H[2]]], fov=[[0, 35]])
    E('También señaló a la autoridad', 'Una grieta que alguien vio', estudio=True, corrosion=[[0, 0.9]], grieta=[[0, 1]],
      cam=lambda D: [[0, -1.2, 1.2, -1.0, 0, 0, 0], [D, 1.2, 1.0, -0.8, 0, 0, 0]], fov=[[0, 35]])
    # 26 · resumen en tres planos
    E('Una grieta que alguien vio', 'Un avión con casi noventa mil', avion=[[0, H[0], 5.75, H[2], 0, 0, 0]], sin_mar=True, grieta=[[0, 1]],
      cam=lambda D: [[0, H[0] + 10.0, 6.62, H[2] - 2.6, H[0] + 10.5, 6.6, H[2] - 1.7], [D, H[0] + 10.6, 6.6, H[2] - 2.5, H[0] + 10.7, 6.6, H[2] - 1.7]], fov=[[0, 32]])
    E('Un avión con casi noventa mil', 'Y un mantenimiento que no', avion=lambda D: vuelo(-15000, 12000, 900, 40, 110, D, 1100, pitch=(5, 5)),
      seguir=lambda D: dict(off_keys=[[0, 30, 4, 30], [D, -10, 8, 35]], mira=[0, 0, 0]), fov=[[0, 40]])
    E('Y un mantenimiento que no', 'Tres años antes, en Japón', estudio=True, corrosion=[[0, 0.9]], grieta=[[0, 1]],
      cam=lambda D: [[0, 0.3, 0.35, 0.45, 0.6, 0, 0.1], [D, 0.8, 0.25, 0.35, 0.8, 0, 0.12]], fov=[[0, 30]])
    # 27 · puente a JAL 123: globo Hawái → Japón (como en la v5)
    out.append(dict(tipo='ja9_globo', en='Tres años antes, en Japón', dur=40.0,
                    p=dict(ruta=(HNL, HND), sin_ruta=True, sin_avion=True, avion=[[0, 0], [1, 0]], esc_pin=4.0,
                           cam=[[0, 202.5, 20.8, 1.2, 10, 0], [0.35, 139, 33, 0.8, 15, 0], [1, 139, 33, 0.7, 20, 0]],
                           puntos=[dict(lonlat=HNL, codigo='HNL', nombre='HAWÁI · 1988'), dict(lonlat=HND, codigo='JAL 123', nombre='JAPÓN · 1985', color=(255, 196, 40))],
                           hud=dict(datos='TRES AÑOS ANTES · JAPAN AIRLINES 123'))))
    # cifras sobre el 3D (D-047: los datos van encima de la escena, no en tarjetas planas)
    ev += [dict(tipo='ja_cifra', en='Porque este avión era de', dur=2.6, p=dict(n=1969, prefijo='', sufijo='', pie='AÑO DE FABRICACIÓN · NTSB', size=150)),
           dict(tipo='ja_cifra', en='ochenta y nueve mil', dur=3.6, p=dict(n=89680, prefijo='', sufijo=' CICLOS', pie='DESPEGUES Y ATERRIZAJES · NTSB', size=130))]
    return esc, ev + out, cues, golpes
