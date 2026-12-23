"""Erebus · v3 (D-ESTUDIO-043 y -046, 23/12/2026). Misma locución y escenas que la v2 aprobada; los huecos de banco de
imágenes más largos pasan a animación propia, alternando tipos para que no se vea en bucle (orden de Muse del 23/12):
- Globo 3D (98 s): Auckland → Antártida, «le habían dicho otro sitio».
- Cabina 3D genérica (396 s): «¿te habrías fiado del sistema o de la ventana?».
- Globo 3D con parche de alta resolución (459 s): isla de Ross y el monte Erebus.
- Cronología (541 s): accidente → recuperación → investigación oficial.
- Mapa de ruta (694 s): Nueva Zelanda → Londres, el Consejo Privado.
- Cronología (792 s): 1979 → 2019, cuarenta años hasta el perdón.
- Globo 3D (824 s): de la Antártida a Japón, puente al vídeo de JAL 123.
Datos: INVESTIGACION.md (fechas de Chippindale 1980, Mahon 1981, Consejo Privado 20/10/1983, perdón 28/11/2019).
"""
import escenas as ES0
import estilo_ja as J

pool = ES0.pool; AFINES = ES0.AFINES; COMODIN = ES0.COMODIN
AKL = J.AUCKLAND; ERB = J.EREBUS; LON = (-0.13, 51.51); HND = (139.78, 35.55)


import tecnica_ja9 as G9
G9._PROPIA.discard('vj_pov')   # auditoría 23/12: los POV de whiteout quedaban quietos > 4 s; aquí llevan cámara viva
J.M.CONVIVEN |= {('ja9_globo', 'ja_suscribir'), ('ja9_globo', 'ja_final'), ('ja_final', 'ja9_globo')}


def construir(L):
    esc, ev, cues, golpes = ES0.construir(L)
    ev = [e for e in ev if not (e['tipo'] == 'ja_etiqueta' and e['en'] in ('Se la llamó Operación', 'La dirigió Ron'))]
    pin_erb = dict(lonlat=ERB, codigo='EREBUS', nombre='MONTE EREBUS · VOLCÁN', color=(255, 80, 80))
    ev += [
        dict(tipo='ja9_globo', en='El problema es que le habían dicho', hasta='Air New Zealand ofrecía',
             p=dict(ruta=(AKL, ERB), avion=[[0, 0.0], [1, 0.85]], t_ruta=0.7, escala_avion=0.012, alt_vis=0.008,
                    cam=[[0, 176, -36, 1.7, 0, 0], [1, 170, -66, 0.75, 25, 0]], seguir=[[0, 0.0], [1, 0.4]],
                    puntos=[dict(lonlat=AKL, codigo='AKL', nombre='AUCKLAND'), pin_erb],
                    hud=dict(datos='28 NOV 1979 · VUELO 901 · AUCKLAND → ANTÁRTIDA · AVIÓN GENÉRICO'))),
        dict(tipo='vj_cabina', en='¿cómo es posible que nadie', hasta='La respuesta tiene nombre', p=dict(alt=(1500, 1500), fuera_wo=0.85)),
        dict(tipo='ja9_globo', en='Las cámaras de los pasajeros', hasta='Unos seis segundos antes',
             p=dict(ruta=[(165.2, -75.6), (166.2, -76.6), ERB], gc=False, avion=[[0, 0.15], [1, 0.9]], t_ruta=0.5,
                    detalle=(162.0, -79.0, 172.0, -75.0), escala_avion=0.0035, alt_vis=0.002, grosor=0.0006, esc_pin=0.45,
                    cam=[[0, 165.0, -73.8, 0.45, 15, 150], [0.35, 166.6, -75.6, 0.22, 35, 175], [1, 167.3, -76.9, 0.11, 50, 200]], puntos=[pin_erb],
                    hud=dict(datos='ISLA DE ROSS · TRAYECTORIA ORIENTATIVA'))),
        dict(tipo='ja8_cronologia', en='La recuperación, en el hielo', off=2.4, hasta='Su informe se publicó',
             p=dict(titulo='¿DE QUIÉN ERA LA CULPA?', fuente='DATOS: NZHISTORY · INFORME DE 1980',
                    hitos=[dict(t=0.3, arriba='28 DE NOVIEMBRE', titulo='AÑO', cifra=(1979, '', 0), formato='anio', desde=1960, cuenta=1.0, color=J.RED),
                           dict(t=L.t('Se la llamó') - L.t('La recuperación, en el hielo') - 2.4, arriba='OPERACIÓN OVERDUE', titulo='RECUPERACIÓN EN EL HIELO', color=J.CYAN),
                           dict(t=L.t('Y mientras tanto, empezó') - L.t('La recuperación, en el hielo') - 2.4, arriba='DIRIGIDA POR RON CHIPPINDALE', titulo='INVESTIGACIÓN OFICIAL', color=J.AMB)])),
        dict(tipo='ja8_mapa', en='El caso llegó hasta', hasta='Anuló la parte de la conspiración',
             p=dict(cam=[(0, 165, -30, 70), (1, 70, 22, 185)], ruta=(AKL, LON), avion=[(0, 0.0), (0.15, 0.0), (1, 1.0)], esc_avion=1.6,
                    ruta_prevista='ÚLTIMA INSTANCIA JUDICIAL', estados=False,
                    puntos=[dict(lonlat=AKL, codigo='NZ', nombre='NUEVA ZELANDA'), dict(lonlat=LON, codigo='LDN', nombre='LONDRES · CONSEJO PRIVADO', color=(255, 196, 40))],
                    hud=dict(datos='SENTENCIA: 20 OCT 1983'), pie='MAPA: NATURAL EARTH · RUTA SIMBÓLICA')),
        dict(tipo='ja8_cronologia', en='Cuarenta años después', hasta='Y queda la lección',
             p=dict(titulo='CUARENTA AÑOS', fuente='DATOS: NZHISTORY',
                    hitos=[dict(t=0.3, arriba='VUELO 901', titulo='AÑO', cifra=(1979, '', 0), formato='anio', desde=1979, cuenta=0.6, color=J.RED),
                           dict(t=1.8, arriba='28 DE NOVIEMBRE', titulo='AÑO', cifra=(2019, '', 0), formato='anio', desde=1979, cuenta=2.0, color=J.CYAN),
                           dict(t=L.t('Y también en nombre') - L.t('Cuarenta años después'), arriba='EL GOBIERNO', titulo='PIDE PERDÓN', color=J.AMB)])),
        dict(tipo='ja9_globo', en='Si quieres ver qué pasa', dur=32.0,
             p=dict(ruta=(ERB, HND), sin_ruta=True, sin_avion=True, avion=[[0, 0], [1, 0]], cam=[[0, 167, -72, 0.9, 10, 0], [0.6, 150, -10, 1.6, 0, 0], [1, 140, 30, 1.3, 10, 0]],
                    puntos=[pin_erb, dict(lonlat=HND, codigo='JAL 123', nombre='JAPÓN · 1985', color=(255, 196, 40))],
                    hud=dict(datos='SIGUIENTE CASO · JAPAN AIRLINES 123'))),
    ]
    return esc, ev, cues, golpes
