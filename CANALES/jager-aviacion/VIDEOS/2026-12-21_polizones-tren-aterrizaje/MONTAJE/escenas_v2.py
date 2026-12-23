"""Polizones en el tren de aterrizaje · versión MOTOR 2.0 (23/12/2026). Misma locución que la v1.
Cambia: globo 3D hasta Abuya en la noticia (19/12/2026, FAAN; sin ruta: no consta de dónde venía) y tipografía cinética en el gancho.
GANCHO: A = v1 · B = v1 + tipografía cinética (elegido: la rueda que se mete «aquí dentro» tiene que verse en el segundo 1) ·
C = globo 3D primero.
"""
import os
import escenas as ES0
import estilo_ja as J
import tecnica_ja9 as G

pool = ES0.pool; AFINES = ES0.AFINES; COMODIN = ES0.COMODIN
ABV = (7.263, 9.007)
IPA = {}


def construir(L):
    esc, ev, cues, golpes = ES0.construir(L)
    t = L.t
    g = os.environ.get('GANCHO', 'B')
    glob = dict(ruta=[list(ABV), [ABV[0] + 0.01, ABV[1] + 0.01]], gc=False, sin_ruta=True, sin_avion=True, avion=[[0, 0]],
                cam=[[0, -10, 25, 1.6, 0, 0], [0.6, 4, 12, 0.35, 20, 0], [1, 7.2, 8.6, 0.12, 40, 15]],
                puntos=[dict(lonlat=ABV, codigo='ABUYA', nombre='NIGERIA · 19 DIC 2026', color='#ff4040')], esc_pin=0.6,
                hud=dict(datos='19 DIC 2026 · AEROPUERTO DE ABUYA · CONFIRMADO POR LA FAAN'))
    if g == 'C':
        ev = [e for e in ev if not (e['tipo'] == 'jp_tren' and e['en'] == 'Segundos después de despegar')]
        ev.append(dict(tipo='ja9_globo', en='Segundos después de despegar', off=-0.35, hasta='De cada cuatro personas', p=dict(glob, cam=[[0, -10, 25, 1.6, 0, 0], [1, 7.2, 8.6, 0.12, 40, 15]])))
    ev.append(dict(tipo='ja9_globo', en='El diecinueve de diciembre', hasta='Para sobrevivir ahí dentro', p=glob))
    if g in ('B', 'C'):
        ev += G.eventos_subtitulo(L, 0.0, t('El diecinueve de diciembre'), clave=['rueda', 'alguien', 'tres', 'mueren', 'días'], sustituir=IPA)
    return esc, ev, cues, golpes
