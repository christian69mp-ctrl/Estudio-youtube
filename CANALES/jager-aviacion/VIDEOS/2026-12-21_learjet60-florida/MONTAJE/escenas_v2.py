"""Learjet 60 (Florida) · versión MOTOR 2.0 (23/12/2026). Misma locución que la v1; cambian el gancho y el contexto.
Datos: INVESTIGACION.md (preliminar NTSB ERA27MA026 y fuentes citadas). La ubicación de Greenacres es la del municipio
(el punto exacto del impacto no se dibuja); las rutas son orientativas y van rotuladas.
GANCHO (variable de entorno GANCHO): A = v1 (trozo de la cola) · B = globo 3D hasta Greenacres (elegido) · C = cifra primero.
"""
import os
import escenas as ES0
import estilo_ja as J
import tecnica_ja9 as G

pool = ES0.pool; AFINES = ES0.AFINES; COMODIN = ES0.COMODIN
AUS = (-97.670, 30.194); MYEH = (-76.684, 25.475); FMB = (-81.95, 26.45); GRE = (-80.128, 26.626)
VUELO = [list(AUS), [-92.5, 29.2], [-88.5, 28.2], [-83.9, 27.6], list(FMB), [-81.0, 26.55], list(GRE)]
IPA = {'/ˈlɪərdʒɛt/': 'Learjet', '/ˈɒstɪn/': 'Austin', '/ˈɡriːneɪkərz/': 'Greenacres', 'ene': '', 'te': '', 'ese': '', 'be,': 'NTSB,', 'be': 'NTSB'}


def construir(L):
    esc, ev, cues, golpes = ES0.construir(L)
    t = L.t
    g = os.environ.get('GANCHO', 'B')
    quitar = set()
    if g in ('B', 'C'):
        quitar |= {('jl_cola', 'Este trozo de la cola')}
    quitar |= {('jl_florida', 'Uno de noviembre')}
    ev = [e for e in ev if (e['tipo'], e['en']) not in quitar]
    if g == 'B':
        ev.append(dict(tipo='ja9_globo', en='Este trozo de la cola', off=-0.35, hasta='Y en el último segundo',
                       p=dict(ruta=VUELO, gc=False, prevista=[list(AUS), list(MYEH)], avion=[[0, 0.80], [1, 0.995]], t_ruta0=0.0, t_ruta=0.01,
                              cam=[[0, -88, 27, 2.2, 0, 0], [0.55, -82, 26.8, 0.35, 25, 20], [1, -80.3, 26.55, 0.06, 55, 35]],
                              puntos=[dict(lonlat=GRE, codigo='GREENACRES', nombre='FLORIDA · 1 NOV 2026', color='#ff4040')],
                              escala_avion=0.003, alt_vis=0.003, esc_rot=0.5, estela=0.03, grosor=0.0005, esc_pin=0.3, detalle=(-84.5, 24.0, -75.8, 28.8),
                              titulo='', hud=dict(datos='PIEZAS DE LA COLA A HASTA 6 KM DEL IMPACTO (NTSB)'))))
    if g == 'C':
        ev.append(dict(tipo='ja_cifra', en='Este trozo de la cola', off=-0.35, dur=5.0,
                       p=dict(n=50000, prefijo='+', sufijo=' PIES/MIN', pie='CÁLCULO DE LA NTSB · ÚLTIMO DATO ADS-B', size=170)))
        ev.append(dict(tipo='jl_cola', en='Y en el último segundo', hasta='Nueve personas a bordo', p=dict(separa=1.0, aviso='APARECIÓ A 6 KM DEL IMPACTO')))
        ev = [e for e in ev if not (e['tipo'] == 'ja_cifra' and e['en'] == 'Y en el último segundo')]
    ev.append(dict(tipo='ja9_globo', en='Uno de noviembre', hasta='El dieciséis de diciembre',
                   p=dict(ruta=VUELO, gc=False, prevista=[list(AUS), list(MYEH)], avion=[[0, 0.0], [0.15, 0.0], [0.85, 1.0], [1, 1.0]],
                          t_ruta0=0.3, t_ruta=6.0, cam=[[0, -88, 28.5, 1.1, 10, 0], [0.5, -86, 28.0, 0.55, 30, 40], [1, -80.6, 26.6, 0.14, 45, 60]],
                          seguir=[[0, 0.0], [0.3, 0.5], [0.85, 0.6], [1, 0.4]],
                          puntos=[dict(lonlat=AUS, codigo='AUS', nombre='AUSTIN'), dict(lonlat=MYEH, codigo='MYEH', nombre='NORTH ELEUTHERA · BAHAMAS'),
                                  dict(lonlat=GRE, codigo='GREENACRES', nombre='FLORIDA', color='#ff4040')],
                          escala_avion=0.007, alt_vis=0.006, esc_rot=1.0, grosor=0.0009, esc_pin=0.6, detalle=(-84.5, 24.0, -75.8, 28.8),
                          hud=dict(datos='1 NOV 2026 · LEARJET 60 · AUSTIN → BAHAMAS · 9 A BORDO'))))
    # tipografía cinética en el gancho (0-23 s)
    ev += G.eventos_subtitulo(L, 0.0, t('Uno de noviembre'), clave=['cola', 'seis', 'cincuenta', 'nueve', 'tormenta', 'grabadora', 'ni'], sustituir=IPA)
    golpes = list(golpes) + [t('Y en el último segundo')]
    return esc, ev, cues, golpes
