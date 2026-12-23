"""Qantas 32 (A380) · versión MOTOR 2.0 (23/12/2026). Misma locución que la v1.
Cambia: globo 3D con la ruta Londres → Singapur → Sídney y el avión saliendo de Changi (contexto) y gancho con el globo.
GANCHO: A = v1 (motor del A380) · B = v1 + tipografía cinética · C = globo 3D hasta Singapur y, en «este motor», el A380 (elegido).
"""
import os
import escenas as ES0
import estilo_ja as J
import tecnica_ja9 as G

pool = ES0.pool; AFINES = ES0.AFINES; COMODIN = ES0.COMODIN
LHR = (-0.454, 51.470); SIN = (103.989, 1.359); SYD = (151.177, -33.946)
IPA = {'/ˈkwɒntəs/': 'Qantas'}


def construir(L):
    esc, ev, cues, golpes = ES0.construir(L)
    t = L.t
    g = os.environ.get('GANCHO', 'C')
    prev = [list(x) for x in G.T8.gran_circulo(LHR, SIN, 120)] + [list(x) for x in G.T8.gran_circulo(SIN, SYD, 120)][1:]
    base = dict(ruta=(SIN, SYD), prevista=prev, puntos=[dict(lonlat=LHR, codigo='LHR', nombre='LONDRES'), dict(lonlat=SIN, codigo='SIN', nombre='SINGAPUR'),
                                                       dict(lonlat=SYD, codigo='SYD', nombre='SÍDNEY')],
                escala_avion=0.01, alt_vis=0.008)
    if g == 'C':
        for e in ev:
            if e['tipo'] == 'jq_a380' and e['en'] == 'Cuatro minutos después de despegar':
                e['en'] = 'este motor'; e['off'] = -0.1
        ev.append(dict(tipo='ja9_globo', en='Cuatro minutos después de despegar', off=-0.35, hasta='este motor',
                       p=dict(base, avion=[[0, 0.0], [1, 0.006]], t_ruta0=0.0, t_ruta=0.6, cam=[[0, 80, 20, 1.5, 0, 0], [1, 104.2, 0.9, 0.09, 45, 140]],
                              detalle=(100.5, -2.0, 108.0, 4.5), grosor=0.0007, esc_pin=0.4, esc_rot=0.6, escala_avion=0.0035, alt_vis=0.003,
                              hud=dict(datos='4 NOV 2010 · 4 MINUTOS DESPUÉS DE DESPEGAR DE SINGAPUR'))))
    ev = [e for e in ev if not (e['tipo'] == 'ja_rotulo' and e['en'] == 'El A trescientos ochenta es')] + [
        dict(tipo='ja9_globo', en='Cuatro de noviembre', hasta='El A trescientos ochenta es',
             p=dict(base, avion=[[0, 0.0], [0.4, 0.0], [1, 0.012]], t_ruta0=1.5, t_ruta=3.0,
                    cam=[[0, 30, 35, 1.9, 0, 0], [0.55, 95, 10, 1.0, 10, 0], [1, 106, -3, 0.35, 35, 140]], seguir=[[0, 0], [0.6, 0.3], [1, 0.6]],
                    hud=dict(datos='4 NOV 2010 · QANTAS 32 · LONDRES → SINGAPUR → SÍDNEY · AVIÓN GENÉRICO'))),
        dict(tipo='ja_rotulo', en='El A trescientos ochenta es', dur=4.2, p=dict(lineas=['AIRBUS A380', ('2 PISOS · 4 MOTORES', J.AMB)], y=340, size=120, stagger=0.6))]
    if g in ('B', 'C'):
        ev += G.eventos_subtitulo(L, 0.0, t('Cuatro de noviembre'), clave=['motor', 'reventó', 'ochenta', 'rasguño', 'cien', 'apagar'], sustituir=IPA)
    return esc, ev, cues, golpes
