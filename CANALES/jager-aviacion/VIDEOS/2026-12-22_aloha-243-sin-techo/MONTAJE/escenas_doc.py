"""Aloha 243 · versión REFORZADA con material real (D-ESTUDIO-055, 26-27/12/2026).
Parte de escenas_3d (gancho película incluido) y sustituye los planos que parecían maqueta (siluetas, cabina genérica,
pasarela) por material REAL del informe oficial NTSB AAR-89/03 (dominio público): las dos fotos del N73711 en Kahului,
el resumen y las conclusiones, la figura 1 (zona perdida), la figura 3 (junta solapada) y la figura 6 (grieta en la fila de
remaches). Más globo con la geografía real (Hilo, Maui). Se conserva el 3D técnico (junta que «respira», corrosión) y
algunos planos exteriores a distancia. Librea visible solo en las fotos del informe (permitido por Operaciones, 26/12).
"""
import os
import escenas_3d as E3
import tecnica_ja10  # noqa: F401 (registra ja10_doc)
from escenas_3d import pool, AFINES, COMODIN  # noqa: F401

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'MATERIAL_REAL', 'ntsb')
F = lambda n: os.path.abspath(os.path.join(R, n))
PF = 'FOTO: NTSB, INFORME AAR-89/03 (DOMINIO PÚBLICO)'
PD = 'FIGURA: NTSB, INFORME AAR-89/03 (DOMINIO PÚBLICO)'
PT = 'DOCUMENTO: NTSB, INFORME AAR-89/03 (DOMINIO PÚBLICO)'
X0, X1 = 0.07, 0.88


def linea(a, b, pag):
    """Rectángulo de subrayado de las líneas a..b del resumen (pag 6) o de las conclusiones (pag 77)."""
    L6 = {1: .087, 2: .102, 3: .117, 4: .13, 5: .147, 6: .162, 7: .177, 8: .192, 9: .207, 10: .222, 11: .252, 12: .267, 13: .283, 14: .297,
          15: .312, 16: .327, 17: .342, 18: .357}
    L77 = {15: .389, 16: .404, 17: .419, 18: .434, 19: .449, 20: .464, 21: .494, 22: .509, 23: .524, 24: .541, 25: .568, 26: .583, 27: .597,
           28: .612, 29: .627, 39: .82, 40: .835, 41: .85}
    L = L6 if pag == 6 else L77; x0 = X0 if pag == 6 else 0.22
    return (x0, L[a] - 0.003, X1 - x0, L[b] - L[a] + 0.016)


def D(img, modo, cam, titulo, pie, marcas=()):
    return dict(img=F(img), modo=modo, cam=cam, titulo=titulo, pie=pie, marcas=list(marcas))


SUST = {
    # gancho
    'A veinticuatro mil pies': D('foto_fig2b_hd.png', 'impresa', [[0, .5, .48, 1.2], [1, .46, .36, .6]], 'FOTO REAL · EL N73711, YA EN TIERRA', PF,
                                 [dict(tipo='circulo', rect=(.33, .1, .28, .42), t0=0.9)]),
    'Noventa y cinco personas': D('pag-006.png', 'pagina', [[0, .5, .2, .95], [1, .5, .17, .78]], 'INFORME NTSB · RESUMEN', PT,
                                  [dict(tipo='subrayado', rect=linea(6, 6, 6), t0=0.5)]),
    'Pero todos los pasajeros': D('foto_fig2a_hd.png', 'impresa', [[0, .5, .5, 1.15], [1, .44, .42, .55]], 'FOTO REAL · LAS FILAS AL AIRE', PF,
                                  [dict(tipo='circulo', rect=(.3, .14, .3, .46), t0=1.2, texto='SUS ASIENTOS')]),
    'Y todos sobrevivieron': D('pag-006.png', 'pagina', [[0, .5, .19, .8], [1, .5, .2, .72]], 'INFORME NTSB · RESUMEN', PT,
                               [dict(tipo='subrayado', rect=linea(7, 8, 6), t0=0.3)]),
    'Pero lo más inquietante': D('pag-001.png', 'pagina', [[0, .45, .5, 1.15], [1, .42, .52, .8]], 'EL INFORME OFICIAL', PT,
                                 [dict(tipo='caja', rect=(.12, .5, .5, .14), t0=0.9)]),
    'Y nadie dijo nada': D('pag-038.png', 'pagina', [[0, .5, .27, .75], [1, .56, .24, .5]], 'INFORME NTSB · FIGURA 6A', PD,
                           [dict(tipo='circulo', rect=(.532, .2, .056, .056), t0=0.3, texto='LA GRIETA')]),
    # cuerpo
    'Y los pilotos oyen': D('foto_fig2a_hd.png', 'impresa', [[0, .55, .5, .7], [1, .5, .45, 1.1]], 'FOTO REAL · NTSB', PF),
    'La puerta de la cabina': D('foto_fig2a_hd.png', 'impresa', [[0, .3, .45, .6], [1, .25, .4, .45]], 'FOTO REAL · LA PARTE DELANTERA', PF,
                                [dict(tipo='caja', rect=(.1, .1, .25, .45), t0=1.0)]),
    'Se han soltado unos cinco': D('pag-012r.png', 'pagina', [[0, .5, .62, .9], [1, .36, .6, .5]], 'INFORME NTSB · FIGURA 1', PD,
                                   [dict(tipo='caja', rect=(.295, .545, .105, .07), t0=1.0, texto='≈ 5,5 M')]),
    'En la cabina, la señal': D('pag-006.png', 'pagina', [[0, .5, .18, .7], [1, .52, .19, .62]], 'INFORME NTSB · RESUMEN', PT,
                                [dict(tipo='subrayado', rect=linea(7, 7, 6), t0=0.6)]),
    'El comandante toma': D('pag-077.png', 'pagina', [[0, .55, .42, .85], [1, .55, .43, .7]], 'INFORME NTSB · CONCLUSIÓN 5', PT,
                            [dict(tipo='subrayado', rect=linea(15, 17, 77), t0=0.8)]),
    'Hay tanto ruido': D('pag-006.png', 'pagina', [[0, .5, .21, .72], [1, .48, .215, .6]], 'INFORME NTSB · RESUMEN', PT,
                         [dict(tipo='subrayado', rect=linea(9, 10, 6), t0=0.8)]),
    'Y los problemas no paran': D('pag-077.png', 'pagina', [[0, .55, .5, .8], [1, .55, .52, .68]], 'INFORME NTSB · CONCLUSIÓN 6', PT,
                                  [dict(tipo='subrayado', rect=linea(21, 24, 77), t0=0.7)]),
    'Pero ahora viene lo que más': D('foto_fig2b_hd.png', 'impresa', [[0, .5, .45, .6], [1, .5, .5, 1.1]], 'FOTO REAL · KAHULUI (MAUI)', PF),
    'Y vio una grieta': D('pag-038.png', 'pagina', [[0, .5, .28, .95], [1, .56, .23, .45]], 'INFORME NTSB · FIGURA 6A', PD,
                          [dict(tipo='circulo', rect=(.532, .2, .056, .056), t0=1.2, texto='LA GRIETA')]),
    'Y las chapas del fuselaje': D('pag-021.png', 'pagina', [[0, .5, .33, .85], [1, .55, .32, .55]], 'INFORME NTSB · FIGURA 3', PD,
                                   [dict(tipo='caja', rect=(.28, .14, .3, .2), t0=1.0, texto='LA JUNTA')]),
    'La ene te ese be concluyó': D('pag-006.png', 'pagina', [[0, .5, .3, .8], [1, .5, .29, .7]], 'INFORME NTSB · CAUSA PROBABLE', PT,
                                   [dict(tipo='subrayado', rect=linea(11, 14, 6), t0=0.8)]),
    'Una grieta que alguien vio': D('pag-038.png', 'pagina', [[0, .45, .66, .7], [1, .49, .67, .42]], 'INFORME NTSB · FIGURA 6B', PD,
                                    [dict(tipo='circulo', rect=(.455, .635, .065, .06), t0=0.6, texto='ORIGEN')]),
}
HILO = (-155.048, 19.721); OGG = (-156.430, 20.899)
GLOBO = {
    'El avión aterrizó trece': dict(ruta=(HILO, (-157.922, 21.318)), avion=[[0, 0.0], [1, 0.55]], t_ruta=0.6, escala_avion=0.006, alt_vis=0.004,
                                    cam=[[0, -156.2, 20.4, 0.12, 30, 200], [1, -156.4, 20.8, 0.07, 40, 260]], esc_pin=0.6,
                                    puntos=[dict(lonlat=OGG, codigo='OGG', nombre='KAHULUI (MAUI)'), dict(lonlat=HILO, codigo='ITO', nombre='HILO')],
                                    hud=dict(datos='28 ABR 1988 · ATERRIZAJE EN MAUI · 13 MIN DESPUÉS')),
    'pasó antes de despegar': dict(ruta=(HILO, (-157.922, 21.318)), avion=[[0, 0.0], [1, 0.0]], t_ruta=0.0, escala_avion=0.006, alt_vis=0.004,
                                   cam=[[0, -155.3, 19.9, 0.1, 20, 150], [1, -155.1, 19.75, 0.05, 25, 200]], esc_pin=0.6,
                                   puntos=[dict(lonlat=HILO, codigo='ITO', nombre='HILO')], hud=dict(datos='HILO · ANTES DE DESPEGAR')),
    'A catorce mil pies': dict(ruta=(HILO, (-157.922, 21.318)), avion=[[0, 0.3], [1, 0.42]], t_ruta=1.0, escala_avion=0.006, alt_vis=0.004,
                               cam=[[0, -156.0, 20.6, 0.15, 35, 220], [1, -156.35, 20.85, 0.09, 40, 260]], esc_pin=0.6,
                               puntos=[dict(lonlat=OGG, codigo='OGG', nombre='KAHULUI (MAUI)')], hud=dict(datos='CONTACTO CON LA TORRE DE MAUI')),
    'Antes de despegar, en Hilo': dict(ruta=(HILO, (-157.922, 21.318)), avion=[[0, 0.0], [1, 0.0]], t_ruta=0.0, escala_avion=0.006, alt_vis=0.004,
                                       cam=[[0, -154.6, 19.5, 0.2, 10, 120], [1, -155.0, 19.7, 0.06, 25, 200]], esc_pin=0.6,
                                       puntos=[dict(lonlat=HILO, codigo='ITO', nombre='HILO')], hud=dict(datos='HILO · LA PASAJERA EMBARCA')),
}


LIH = (-159.339, 21.979); HNL = (-157.922, 21.318); KOA = (-156.046, 19.739)
GLOBO.update({
    'Nunca la encontraron': dict(ruta=(HILO, HNL), avion=[[0, 0.35], [1, 0.4]], t_ruta=1.0, escala_avion=0.006, alt_vis=0.004,
                                 cam=[[0, -156.6, 20.4, 0.09, 30, 230], [1, -156.6, 20.2, 0.3, 10, 250]], esc_pin=0.6, puntos=[],
                                 hud=dict(datos='OCÉANO PACÍFICO · ENTRE HAWÁI Y MAUI')),
    'Si te gusta entender': dict(ruta=(HILO, HNL), avion=[[0, 0.4], [1, 0.45]], t_ruta=1.0, escala_avion=0.006, alt_vis=0.004,
                                 cam=[[0, -157.5, 20.0, 0.5, 5, 260], [1, -156.8, 20.5, 0.25, 25, 220]], esc_pin=0.6,
                                 puntos=[dict(lonlat=HILO, codigo='ITO', nombre='HILO'), dict(lonlat=OGG, codigo='OGG', nombre='MAUI'), dict(lonlat=HNL, codigo='HNL', nombre='HONOLULU')],
                                 hud=dict(datos='28 ABR 1988 · ALOHA 243')),
    'Se ponen las máscaras': dict(ruta=(HILO, OGG), avion=[[0, 0.35], [1, 0.55]], t_ruta=1.0, escala_avion=0.006, alt_vis=0.004,
                                  cam=[[0, -155.7, 20.0, 0.18, 30, 210], [1, -155.95, 20.4, 0.12, 40, 240]], esc_pin=0.6,
                                  puntos=[dict(lonlat=OGG, codigo='OGG', nombre='KAHULUI (MAUI)')], hud=dict(datos='DESCENSO DE EMERGENCIA · ≈ 4.100 FT/MIN')),
    'El comandante lo resume': dict(ruta=(HILO, OGG), avion=[[0, 0.8], [1, 0.92]], t_ruta=1.0, escala_avion=0.006, alt_vis=0.004,
                                    cam=[[0, -156.2, 20.75, 0.12, 40, 250], [1, -156.34, 20.84, 0.09, 45, 260]], esc_pin=0.6,
                                    puntos=[dict(lonlat=OGG, codigo='OGG', nombre='KAHULUI (MAUI)')], hud=dict(datos='APROXIMACIÓN A LA PISTA 02')),
    'A la una y cincuenta y ocho': dict(ruta=(HILO, OGG), avion=[[0, 0.92], [1, 1.0]], t_ruta=1.0, escala_avion=0.006, alt_vis=0.004,
                                        cam=[[0, -156.38, 20.85, 0.09, 45, 260], [1, -156.42, 20.88, 0.065, 50, 270]], esc_pin=0.6,
                                        puntos=[dict(lonlat=OGG, codigo='OGG', nombre='KAHULUI (MAUI)')], hud=dict(datos='13:58 · ATERRIZA EN KAHULUI')),
    '¿Por qué había una grieta?': dict(ruta=(HNL, HILO), avion=[[0, 0.0], [1, 1.0]], t_ruta=1.0, escala_avion=0.006, alt_vis=0.004,
                                       cam=[[0, -157.6, 21.0, 0.17, 25, 230], [1, -155.6, 19.9, 0.15, 30, 250]], esc_pin=0.6,
                                       puntos=[dict(lonlat=LIH, codigo='LIH', nombre='KAUAI'), dict(lonlat=HNL, codigo='HNL', nombre='HONOLULU'),
                                               dict(lonlat=OGG, codigo='OGG', nombre='MAUI'), dict(lonlat=KOA, codigo='KOA', nombre='KONA'), dict(lonlat=HILO, codigo='ITO', nombre='HILO')],
                                       hud=dict(datos='VUELOS CORTOS ENTRE ISLAS · 89.680 CICLOS')),
})


# --- Revisión puerta B (27/12): fuera el 3D de baja calidad que quedaba (cilindro, ala, remaches, avión exterior) ---
PA = 'INFORME NTSB · LA APROXIMACIÓN'
SUST.update({
    'Más abajo, el comandante': [
        D('pag-010.png', 'pagina', [[0, .48, .31, .78], [1, .48, .315, .6]], PA, PT, [dict(tipo='subrayado', rect=(.1, .304, .76, .03), t0=0.5)]),
        D('pag-010.png', 'pagina', [[0, .5, .335, .62], [1, .46, .34, .5]], PA, PT, [dict(tipo='subrayado', rect=(.1, .319, .76, .045), t0=0.3)]),
        D('pag-010.png', 'pagina', [[0, .48, .39, .7], [1, .5, .395, .55]], PA, PT, [dict(tipo='subrayado', rect=(.1, .378, .76, .045), t0=0.4, texto='170 NUDOS')]),
    ],
    'Cada vuelo, la cabina': D('pag-022.png', 'pagina', [[0, .5, .42, .95], [1, .38, .44, .55]], 'INFORME NTSB · FIGURA 4A · LA PIEL DEL FUSELAJE', PD,
                               [dict(tipo='caja', rect=(.32, .3, .1, .3), t0=1.2, texto='LA JUNTA')]),
    'En este avión, ese pegado': [
        D('pag-022.png', 'pagina', [[0, .42, .5, .5], [1, .45, .55, .34]], 'INFORME NTSB · FIGURA 4A', PD,
          [dict(tipo='caja', rect=(.405, .535, .105, .04), t0=0.4, texto='EL PEGADO')]),
        D('pag-025r.png', 'pagina', [[0, .4, .45, .75], [1, .32, .47, .45]], 'INFORME NTSB · FIGURA 5 · PRIMEROS AVISOS', PD,
          [dict(tipo='caja', rect=(.28, .45, .08, .05), t0=0.5, texto='1970 · CORROSIÓN')]),
        D('pag-025r.png', 'pagina', [[0, .6, .45, .6], [1, .67, .45, .4]], 'INFORME NTSB · FIGURA 5 · PRIMEROS AVISOS', PD,
          [dict(tipo='caja', rect=(.64, .43, .065, .06), t0=0.4, texto='GRIETAS MÚLTIPLES')]),
    ],
    'También señaló a la autoridad': [
        D('pag-078.png', 'pagina', [[0, .53, .38, .8], [1, .53, .385, .62]], 'INFORME NTSB · CONCLUSIÓN 13', PT,
          [dict(tipo='subrayado', rect=(.19, .36, .67, .048), t0=0.5)]),
        D('pag-025r.png', 'pagina', [[0, .62, .55, .55], [1, .68, .57, .38]], 'INFORME NTSB · FIGURA 5', PD,
          [dict(tipo='caja', rect=(.642, .555, .072, .018), t0=0.4, texto='ORDEN DE LA FAA · 1987')]),
    ],
    'Un avión con casi noventa mil': D('foto_fig2a_hd.png', 'impresa', [[0, .5, .5, 1.1], [1, .48, .46, .8]], 'FOTO REAL · EL N73711', PF),
    'Y un mantenimiento que no': D('pag-078.png', 'pagina', [[0, .53, .31, .8], [1, .53, .31, .64]], 'INFORME NTSB · CONCLUSIÓN 12', PT,
                                   [dict(tipo='subrayado', rect=(.19, .272, .67, .08), t0=0.4)]),
})
GLOBO['A la una y cuarenta y seis'] = dict(ruta=(HILO, HNL), avion=[[0, 0.12], [1, 0.22]], t_ruta=1.0, escala_avion=0.006, alt_vis=0.004,
                                           cam=[[0, -155.3, 19.9, 0.14, 25, 200], [1, -155.6, 20.15, 0.1, 35, 240]], esc_pin=0.6,
                                           puntos=[dict(lonlat=HILO, codigo='ITO', nombre='HILO')], hud=dict(datos='13:46 · 24.000 PIES'))
TOMA = D('foto_fig2a_hd.png', 'impresa', [[0, .5, .5, 1.15], [1, .55, .5, .85]], 'FOTO REAL · YA EN TIERRA, EN KAHULUI', PF)


def variantes(p):
    """Para planos largos: el mismo documento con otro encuadre (más cerca, más lejos o en sentido contrario)."""
    import copy
    (k0, x0, y0, a0), (k1, x1, y1, a1) = p['cam'][0], p['cam'][-1]
    v1 = copy.deepcopy(p); v1['cam'] = [[0, x1, y1, a1 * 0.8], [1, x1 + (x0 - x1) * 0.3, y1 + (y0 - y1) * 0.3, a1 * 0.62]]
    v2 = copy.deepcopy(p); v2['cam'] = [[0, x0, y0, a0 * 1.08], [1, (x0 + x1) / 2, (y0 + y1) / 2, (a0 + a1) / 2]]
    for v in (v1, v2):
        for m in v['marcas']:
            m['t0'] = 0.2
    v2['marcas'] = []
    return [p, v1, v2]


def construir(L):
    esc, ev, cues, golpes = E3.construir(L)
    out = []
    for e in ev:
        en = e.get('en')
        es3d = e.get('tipo') == 'ja9_globo' and e.get('p', {}).get('pagina') == E3.PAG
        if es3d and en in SUST:
            t0 = L.t(en) + e.get('off', 0.0); t1 = L.t(e['hasta'], t0) if 'hasta' in e else t0 + e.get('dur', 3.0)
            Dt = t1 - t0; n = max(1, int(round(Dt / 3.8)))
            s_ = SUST[en]
            vs = list(s_) if isinstance(s_, list) else variantes(s_)
            if isinstance(s_, list):
                n = len(vs)
            for i in range(n):
                d = dict(tipo='ja10_doc', en=en, off=e.get('off', 0.0) + Dt * i / n, dur=Dt / n, p=vs[i % len(vs)]); out.append(d)
        elif es3d and en in GLOBO:
            d = {k: e[k] for k in ('en', 'hasta', 'off', 'dur') if k in e}; d.update(tipo='ja9_globo', p=GLOBO[en])
            if en == 'A la una y cincuenta y ocho':
                # la toma y la salida de los pasajeros, con la foto real del avión ya en la pista
                d.pop('dur', None); d['hasta'] = 'Una toma normal'; out.append(d)
                t0 = L.t('Una toma normal'); t1 = L.t('Pero ahora viene lo que más', t0)
                out.append(dict(tipo='ja10_doc', en='Una toma normal', dur=t1 - t0, p=TOMA))
                continue
            out.append(d)
        else:
            out.append(e)
    return esc, out, cues, golpes
