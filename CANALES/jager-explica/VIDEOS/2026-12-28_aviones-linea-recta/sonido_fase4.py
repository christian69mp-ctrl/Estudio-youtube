"""Fase 4: hoja de eventos de SFX y tabla del guion sonoro, a partir de los tiempos de la fase 2.
Comprueba la regla de variedad (≥40 archivos, ≥6 familias, 90 s, ≤3 usos). Uso: python3 sonido_fase4.py"""
import os, re, csv, collections, guion_fase2 as g
BANCO = '/home/user/Estudio-youtube/ESTUDIO/SFX_BANCO/MANIFIESTO.csv'
MAN = {re.sub(r'^.*/|\.flac$', '', r['archivo']): r for r in csv.DictReader(open(BANCO))}
T = []; t = 0.4
for _, p, fr in g.B:
    t += p
    for f, _ in fr: T.append(t); t += max(1.2, g.pal(f) * 60 / g.WPM) + 0.25
CAP = {7: 1, 25: 2, 44: 3, 67: 4, 87: 5, 95: 6, 111: 7}
EV = [  # (frase, desplazamiento s, archivo, motivo)
 (0, 0.0, 'drone_tenso_01', 'el mapa plano, inquietante'), (0, 0.5, 'whoosh_doppler_01', 'el punto empieza a recorrer la ruta'),
 (1, 3.0, 'digital_bip_01', '«círculo polar» se ilumina'), (2, 1.2, 'whoosh_succion_reverse_01', 'el mapa se enrolla en globo'),
 (3, 0.0, 'impacto_cine_01', 'la curva se vuelve recta (revelación)'), (4, 0.2, 'digital_teletipo_01', 'el contador «+1.801 km»'),
 (5, 1.0, 'whoosh_grave_01', 'Groenlandia resaltada «¿?»'), (6, 2.5, 'whoosh_aire_01', 'logo: entra'), (6, 3.3, 'impacto_seco_01', 'logo: asiento'),
 (7, 0.0, 'whoosh_rapido_01', 'stinger cap. 1'), (7, 0.6, 'impacto_metal_01', 'stinger cap. 1: asiento'), (8, 0.3, 'foley_papel_hoja_01', 'la hoja de papel con la recta'),
 (10, 0.5, 'whoosh_aire_02', 'la recta se curva sobre la esfera'), (12, 0.3, 'foley_cerrojo_01', 'se coge el globo (clic de la base)'),
 (14, 0.0, 'foley_papel_arrugar_01', 'el hilo se tensa'), (16, 0.5, 'impacto_tambor_01', '«la línea recta de verdad»'),
 (20, 0.3, 'riser_tonal_01', 'líneas desde la antípoda hacia Madrid'), (22, 2.0, 'impacto_seco_02', 'las 12 líneas llegan a Madrid'),
 (23, 0.0, 'whoosh_grave_02', 'RE-GANCHO: mapa curvo frente a hilo recto'),
 (25, 0.0, 'whoosh_doppler_02', 'stinger cap. 2'), (25, 0.6, 'impacto_metal_02', 'stinger cap. 2: asiento'),
 (27, 0.5, 'foley_sello_01', 'chincheta de París'), (28, 0.5, 'foley_sello_02', 'chincheta de Copenhague'), (28, 3.0, 'foley_sello_03', 'chincheta de Estocolmo «5 km»'),
 (30, 2.5, 'ambiente_viento_01', 'mar Blanco, círculo polar (cama de 8 s)'), (31, 2.0, 'digital_bip_02', '«68,6° N»'),
 (35, 0.0, 'digital_teletipo_02', '«10.794 km»'), (36, 2.0, 'foley_papel_arrugar_02', 'la regla sobre el mapa'),
 (38, 0.3, 'digital_escaneo_01', 'la loxodrómica recorre los países'), (40, 0.0, 'impacto_distorsion_01', '«+1.801 km» (golpe)'),
 (44, 0.0, 'whoosh_aire_03', 'stinger cap. 3'), (44, 0.6, 'impacto_tambor_02', 'stinger cap. 3: asiento'), (45, 0.5, 'foley_papel_hoja_02', 'el mapa de 1569'),
 (47, 0.5, 'foley_sello_04', 'línea del tiempo: «atlas»'), (51, 1.5, 'foley_reloj_01', 'la brújula (tictac de aguja)'),
 (52, 1.0, 'whoosh_aire_04', 'el punto-barco sigue su rumbo recto'), (55, 0.3, 'foley_papel_hoja_03', 'la página de Snyder'),
 (57, 2.0, 'riser_tension_01', 'los paralelos se separan'), (59, 0.5, 'foley_maquina_escribir_01', 'línea del tiempo: Etzlaub'),
 (60, 0.5, 'foley_maquina_escribir_02', 'línea del tiempo: Wright'), (63, 0.5, 'foley_papel_arrugar_03', 'el tubo de papel'),
 (64, 1.0, 'whoosh_aspiracion_01', 'el papel se desenrolla'), (66, 1.5, 'whoosh_grave_03', 'RE-GANCHO: Groenlandia se hincha'),
 (67, 0.0, 'whoosh_rapido_02', 'stinger cap. 4'), (67, 0.6, 'impacto_metal_03', 'stinger cap. 4: asiento'),
 (68, 1.0, 'braam_cine_01', '«Groenlandia ocupa más que África» (golpe grande)'), (70, 0.5, 'impacto_cine_02', '«14 veces más»'),
 (71, 1.0, 'whoosh_aire_05', 'EE. UU., China e India entran en África'), (72, 0.5, 'digital_bip_03', '15 Españas'),
 (73, 1.0, 'whoosh_doppler_03', 'Rusia se desliza'), (75, 0.5, 'whoosh_succion_reverse_02', 'Groenlandia encoge en el ecuador'),
 (79, 1.0, 'digital_escaneo_02', 'los círculos de Tissot pasan al mapa'), (81, 0.5, 'impacto_seco_03', 'el círculo «casi seis»'),
 (83, 0.5, 'riser_shepard_01', 'el mapa se estira al infinito'), (84, 0.3, 'whoosh_aire_06', 'la península → «×1,72»'),
 (87, 0.0, 'whoosh_rapido_03', 'stinger cap. 5'), (87, 0.6, 'impacto_metal_04', 'stinger cap. 5: asiento'),
 (88, 0.5, 'digital_bip_04', 'la cuadrícula EPSG:3857'), (90, 0.5, 'ambiente_ciudad_noche_01', 'zoom a la calle (cama de 6 s)'),
 (94, 0.0, 'whoosh_grave_04', 'RE-GANCHO: España iluminada'),
 (95, 0.0, 'whoosh_doppler_04', 'stinger cap. 6'), (95, 0.6, 'impacto_tambor_03', 'stinger cap. 6: asiento'),
 (97, 0.3, 'digital_bip_05', 'ruta a Nueva York'), (98, 0.3, 'digital_bip_06', 'ruta a Los Ángeles'), (100, 0.3, 'digital_teletipo_03', 'ruta a Sídney'),
 (102, 0.3, 'impacto_seco_04', 'Tokio en rojo'), (103, 0.5, 'impacto_tambor_04', 'la sorpresa: Buenos Aires'),
 (108, 0.5, 'foley_papel_arrugar_04', 'el hilo en tu ciudad'),
 (111, 0.0, 'whoosh_rapido_04', 'stinger cap. 7'), (111, 0.6, 'impacto_metal_05', 'stinger cap. 7: asiento'),
 (113, 0.5, 'foley_papel_arrugar_05', 'la piel de naranja se rompe'), (115, 0.0, 'whoosh_aire_07', 'tres mapas distintos'),
 (118, 0.5, 'foley_sello_05', '«1967»'), (121, 0.5, 'whoosh_grave_05', 'la gnomónica: la ruta recta'),
 (125, 0.5, 'drone_agudo_01', 'el globo limpio (cama suave)'), (127, 0.5, 'whoosh_aspiracion_02', 'la Tierra se achata (exagerado)'),
 (130, 0.0, 'whoosh_doppler_05', 'la ruta a Tokio vuelve a ser recta'), (131, 1.0, 'riser_tonal_02', 'subida hacia el final'),
 (134, 2.5, 'whoosh_grave_06', 'tarjeta final: logo'), (134, 3.4, 'impacto_cine_03', 'tarjeta final: asiento del logo'),
]
ev = sorted((T[k] + dt, f, m) for k, dt, f, m in EV)
u = collections.defaultdict(list)
for t_, f, _ in ev: u[f].append(t_)
falta = [f for f in u if f not in MAN]; fams = {MAN[f]['familia'] for f in u if f in MAN}
mal = [(f, v) for f, v in u.items() if len(v) > 3 or any(b - a < 90 for a, b in zip(sorted(v), sorted(v)[1:]))]
cortes = len(T) - 1; con = len({k for k, *_ in EV if k not in CAP})
print(f'eventos {len(ev)} · archivos {len(u)} · familias {len(fams)} {sorted(fams)} · no están en el banco {falta} · fallos 90 s/3 usos {mal}')
print(f'frases {len(T)} · frases con SFX (sin contar tarjetas) {con} · en seco ≈ {100 * (1 - con / cortes):.0f} %')
open('eventos_sfx_borrador.csv', 'w').write('t_segundos,archivo\n' + ''.join(f'{t_:.2f},{MAN[f]["archivo"]}\n' for t_, f, _ in ev if f in MAN))
with open('_tabla_sfx.md', 'w') as o:
    o.write('| t | Archivo | Motivo en la imagen |\n|---|---|---|\n')
    for t_, f, m in ev: o.write(f'| {int(t_) // 60}:{int(t_) % 60:02d} | {f} | {m} |\n')
