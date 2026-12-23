"""Aloha 243 · versión con el MOTOR 2 (tecnica_ja8), 23/12/2026. Misma locución, misma mezcla y mismas escenas que la v1,
salvo cinco tramos que pasan a mapa real, esquema, parallax 2.5D y cronología. Datos: NTSB AAR-89/03 (INVESTIGACION.md).
- Mapa 1 (19,8-32,1 s): Hilo → Honolulu, altitud 0 → 24.000 ft (crucero a las 13:46).
- Esquema (50,8-58,3 s): la zona del techo que se desprendió (≈ 5,5 m, de detrás de la puerta de entrada a casi las alas).
- Mapa 2 (145,2-158,2 s): desvío a Kahului (Maui); hora 13:46 → 13:58 y altitud 24.000 → 0 (extremos del informe).
- Parallax (161,6-166,5 s): una pasarela (foto ilustrativa de Pixabay, no es la de Hilo).
- Cronología (176,6-191,8 s): 1969 · saltos entre islas · 89.680 ciclos · 2.º 737 con más ciclos.
"""
import os
import escenas as ES0
import estilo_ja as J

AQUI = os.path.dirname(os.path.abspath(__file__))
pool = ES0.pool; AFINES = ES0.AFINES; COMODIN = ES0.COMODIN
ITO = (-155.048, 19.721); HNL = (-157.922, 21.318); OGG = (-156.430, 20.899)


J.M.CONVIVEN |= {('ja9_globo', 'ja_final'), ('ja_final', 'ja9_globo')}
HND = (139.78, 35.55)


def construir(L):
    esc, ev, cues, golpes = ES0.construir(L)
    t = L.t
    quitar = {('ja7_mundo', 'Veintiocho de abril'), ('ja7_mundo', 'Se han soltado unos cinco'), ('ja7_mundo', 'A la una y cincuenta y ocho')}
    ev = [e for e in ev if (e['tipo'], e['en']) not in quitar]
    for e in ev:
        if e['tipo'] == 'ja7_grieta':
            e['en'] = 'Y vio una grieta'
        if e['tipo'] == 'ja7_junta' and e['p'].get('fase') == 'respira':
            e['en'] = 'Cada vuelo, la cabina'
    T0 = t('Porque este avión era de')
    ev += [
        dict(tipo='ja8_mapa', en='Veintiocho de abril', hasta='A la una y cuarenta y seis',
             p=dict(cam=[(0, -156.6, 20.5, 6.2), (1, -155.9, 20.25, 3.6)], ruta=(ITO, HNL), avion=[(0, 0.0), (0.15, 0.0), (1, 0.22)],
                    esc_avion=1.8, ruta_prevista='UN SALTO CORTO ENTRE ISLAS', estados=False,
                    puntos=[dict(lonlat=ITO, codigo='ITO', nombre='HILO'), dict(lonlat=HNL, codigo='HNL', nombre='HONOLULU')],
                    hud=dict(alt=(0, 24000), alt_t=(0.15, 1.0), etiqueta_alt='CRUCERO A LAS 13:46 (NTSB)',
                             datos='28 ABR 1988 · ALOHA 243 · BOEING 737-200'))),
        dict(tipo='ja8_esquema', en='Se han soltado unos cinco', hasta='En la cabina, la señal',
             p=dict(pieza='techo', sistemas=False, leyenda=False, zoom=(1.0, 1.7), titulo='LO QUE SE DESPRENDIÓ',
                    cita='DE DETRÁS DE LA PUERTA DE ENTRADA A CASI LAS ALAS', pie='ESQUEMA GENÉRICO DE BIRREACTOR · NO A ESCALA')),
        dict(tipo='ja8_mapa', en='A la una y cincuenta y ocho', hasta='Pero ahora viene lo que más',
             p=dict(cam=[(0, -156.0, 20.45, 3.4), (1, -156.43, 20.88, 1.2)], gc=False,
                    ruta=[ITO, (-155.75, 20.25), (-156.05, 20.55), (-156.30, 20.78), OGG], avion=[(0, 0.45), (0.75, 1.0), (1, 1.0)],
                    esc_avion=1.8, ruta_prevista='DESVÍO A MAUI', estados=False, t_ruta=0.6,
                    puntos=[dict(lonlat=OGG, codigo='OGG', nombre='KAHULUI · MAUI', color=(60, 220, 120)), dict(lonlat=ITO, codigo='ITO', nombre='HILO')],
                    hud=dict(alt=(24000, 0), alt_t=(0.0, 0.75), etiqueta_alt='DESDE EL ESTALLIDO · APROX.',
                             hora=('13:46', 12), hora_t=(0.0, 0.75), etiqueta_hora='NTSB: ESTALLIDO 13:46 · TOMA 13:58',
                             datos='PISTA 02 DE KAHULUI · 13 MINUTOS DESPUÉS'),
                    pie='MAPA: NATURAL EARTH · RECREACIÓN · TRAYECTORIA ORIENTATIVA')),
        dict(tipo='ja8_parallax', en='Antes de despegar, en Hilo', hasta='Y vio una grieta',
             p=dict(foto=os.path.join(AQUI, '..', 'MATERIAL', 'motor2', 'pf64382.jpg'), modo='tunel', vp=(0.5, 0.45), entra=(1.0, 1.32),
                    pie='FOTO: PIXABAY · PASARELA ILUSTRATIVA, NO ES LA DE HILO')),
        dict(tipo='ja8_cronologia', en='Porque este avión era de', hasta='Cada vuelo, la cabina',
             p=dict(titulo='UN AVIÓN DE 1969', fuente='DATOS: NTSB AAR-89/03',
                    hitos=[dict(t=0.3, arriba='SALE DE FÁBRICA', titulo='AÑO', cifra=(1969, '', 0), formato='anio', desde=1940, cuenta=1.4, color=J.CYAN),
                           dict(t=t('Y volaba entre islas') - T0, arriba='HAWÁI', titulo='SALTOS CORTOS ENTRE ISLAS'),
                           dict(t=t('ochenta y nueve mil') - T0, arriba='CADA VUELO, UN CICLO', titulo='CICLOS', cifra=(89680, '', 0), cuenta=2.2, color=J.RED),
                           dict(t=t('Era el segundo') - T0, arriba='EN 1988', titulo='EL 2.º 737 CON MÁS CICLOS DEL MUNDO', color=J.AMB)])),
    ]
    # Retoque D-ESTUDIO-046 (23/12): el puente final a JAL 123 pasa de banco de imágenes a globo 3D propio (Hawái → Japón)
    ev.append(dict(tipo='ja9_globo', en='Tres años antes, en Japón', dur=14.0,
                   p=dict(ruta=(HNL, HND), sin_ruta=True, sin_avion=True, avion=[[0, 0], [1, 0]], esc_pin=4.0,
                          cam=[[0, 202.5, 20.8, 1.2, 10, 0], [1, 139, 33, 0.8, 15, 0]],
                          puntos=[dict(lonlat=HNL, codigo='HNL', nombre='HAWÁI · 1988'), dict(lonlat=HND, codigo='JAL 123', nombre='JAPÓN · 1985', color=(255, 196, 40))],
                          hud=dict(datos='TRES AÑOS ANTES · JAPAN AIRLINES 123'))))
    return esc, ev, cues, golpes
