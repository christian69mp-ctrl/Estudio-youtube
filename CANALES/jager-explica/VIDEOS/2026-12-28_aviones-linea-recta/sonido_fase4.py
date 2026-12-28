"""Fase 4: hoja de eventos de SFX y tabla del guion sonoro, a partir de los tiempos de la fase 2.
Comprueba la regla de variedad (≥40 archivos, ≥6 familias, 90 s, ≤3 usos). Uso: python3 sonido_fase4.py"""
import os, re, csv, collections, guion_fase2 as g
BANCO = '/home/user/Estudio-youtube/ESTUDIO/SFX_BANCO/MANIFIESTO.csv'
MAN = {re.sub(r'^.*/|\.flac$', '', r['archivo']): r for r in csv.DictReader(open(BANCO))}
T = []; t = 0.4
for _, p, fr in g.B:
    t += p
    for f, _ in fr: T.append(t); t += max(1.2, g.pal(f) * 60 / g.WPM) + 0.25
CAP = {7: 1, 26: 2, 44: 3, 55: 4, 62: 5, 76: 6, 113: 7}
EV = [  # (frase, desplazamiento s, archivo, motivo)
 (0, 0.0, 'drone_tenso_01', 'el mapa plano, inquietante'), (0, 0.5, 'whoosh_doppler_01', 'el punto empieza a recorrer la ruta'),
 (1, 3.0, 'digital_bip_01', '«círculo polar» se ilumina'), (2, 1.2, 'whoosh_succion_reverse_01', 'el mapa se enrolla en globo'),
 (3, 0.0, 'impacto_cine_01', 'la curva se vuelve recta (revelación)'), (4, 0.2, 'digital_teletipo_01', 'el contador «+1.801 km»'),
 (5, 1.0, 'whoosh_grave_01', 'Groenlandia resaltada «¿?»'), (6, 2.5, 'whoosh_aire_01', 'logo: entra'), (6, 3.3, 'impacto_seco_01', 'logo: asiento'),
 (26, 0.0, 'whoosh_rapido_01', 'stinger cap. 1'), (26, 0.6, 'impacto_metal_01', 'stinger cap. 1: asiento'), (27, 0.3, 'foley_papel_hoja_01', 'la hoja de papel con la recta'),
 (29, 0.5, 'whoosh_aire_02', 'la recta se curva sobre la esfera'), (31, 0.3, 'foley_cerrojo_01', 'se coge el globo (clic de la base)'),
 (33, 0.0, 'foley_papel_arrugar_01', 'el hilo se tensa'), (35, 0.5, 'impacto_tambor_01', '«la línea recta de verdad»'),
 (39, 0.3, 'riser_tonal_01', 'líneas desde la antípoda hacia Madrid'), (41, 2.0, 'impacto_seco_02', 'las 12 líneas llegan a Madrid'),
 (42, 0.0, 'whoosh_grave_02', 'RE-GANCHO: mapa curvo frente a hilo recto'),
 (7, 0.0, 'whoosh_doppler_02', 'stinger cap. 2'), (7, 0.6, 'impacto_metal_02', 'stinger cap. 2: asiento'),
 (9, 0.5, 'foley_sello_01', 'chincheta de París'), (10, 0.5, 'foley_sello_02', 'chincheta de Copenhague'), (10, 3.0, 'foley_sello_03', 'chincheta de Estocolmo «5 km»'),
 (12, 2.5, 'ambiente_viento_01', 'mar Blanco, círculo polar (cama de 8 s)'), (13, 2.0, 'digital_bip_02', '«68,6° N»'),
 (17, 0.0, 'digital_teletipo_02', '«10.794 km»'), (18, 2.0, 'foley_papel_arrugar_02', 'la regla sobre el mapa'),
 (20, 0.3, 'digital_escaneo_01', 'la loxodrómica recorre los países'), (22, 0.0, 'impacto_distorsion_01', '«+1.801 km» (golpe)'),
 (76, 0.0, 'whoosh_aire_03', 'stinger cap. 3'), (76, 0.6, 'impacto_tambor_02', 'stinger cap. 3: asiento'), (77, 0.5, 'foley_papel_hoja_02', 'el mapa de 1569'),
 (79, 0.5, 'foley_sello_04', 'línea del tiempo: «atlas»'), (83, 1.5, 'foley_reloj_01', 'la brújula (tictac de aguja)'),
 (84, 1.0, 'whoosh_aire_04', 'el punto-barco sigue su rumbo recto'), (87, 0.3, 'foley_papel_hoja_03', 'la página de Snyder'),
 (89, 2.0, 'riser_tension_01', 'los paralelos se separan'), (91, 0.5, 'foley_maquina_escribir_01', 'línea del tiempo: Etzlaub'),
 (92, 0.5, 'foley_maquina_escribir_02', 'línea del tiempo: Wright'), (95, 0.5, 'foley_papel_arrugar_03', 'el tubo de papel'),
 (96, 1.0, 'whoosh_aspiracion_01', 'el papel se desenrolla'), (98, 1.5, 'whoosh_grave_03', 'RE-GANCHO: Groenlandia se hincha'),
 (44, 0.0, 'whoosh_rapido_02', 'stinger cap. 4'), (44, 0.6, 'impacto_metal_03', 'stinger cap. 4: asiento'),
 (45, 1.0, 'braam_cine_01', '«Groenlandia ocupa más que África» (golpe grande)'), (47, 0.5, 'impacto_cine_02', '«14 veces más»'),
 (48, 1.0, 'whoosh_aire_05', 'EE. UU., China e India entran en África'), (49, 0.5, 'digital_bip_03', '15 Españas'),
 (50, 1.0, 'whoosh_doppler_03', 'Rusia se desliza'), (52, 0.5, 'whoosh_succion_reverse_02', 'Groenlandia encoge en el ecuador'),
 (102, 1.0, 'digital_escaneo_02', 'los círculos de Tissot pasan al mapa'), (104, 0.5, 'impacto_seco_03', 'el círculo «casi seis»'),
 (106, 0.5, 'riser_shepard_01', 'el mapa se estira al infinito'), (53, 0.3, 'whoosh_aire_06', 'la península → «×1,72»'),
 (55, 0.0, 'whoosh_rapido_03', 'stinger cap. 5'), (55, 0.6, 'impacto_metal_04', 'stinger cap. 5: asiento'),
 (56, 0.5, 'digital_bip_04', 'la cuadrícula EPSG:3857'), (58, 0.5, 'ambiente_ciudad_noche_01', 'zoom a la calle (cama de 6 s)'),
 (75, 0.0, 'whoosh_grave_04', 'RE-GANCHO: España iluminada'),
 (62, 0.0, 'whoosh_doppler_04', 'stinger cap. 6'), (62, 0.6, 'impacto_tambor_03', 'stinger cap. 6: asiento'),
 (64, 0.3, 'digital_bip_05', 'ruta a Nueva York'), (65, 0.3, 'digital_bip_06', 'ruta a Los Ángeles'), (67, 0.3, 'digital_teletipo_03', 'ruta a Sídney'),
 (69, 0.3, 'impacto_seco_04', 'Tokio en rojo'), (70, 0.5, 'impacto_tambor_04', 'la sorpresa: Buenos Aires'),
 (72, 0.5, 'foley_papel_arrugar_04', 'el hilo en tu ciudad'),
 (113, 0.0, 'whoosh_rapido_04', 'stinger cap. 7'), (113, 0.6, 'impacto_metal_05', 'stinger cap. 7: asiento'),
 (115, 0.5, 'foley_papel_arrugar_05', 'la piel de naranja se rompe'), (117, 0.0, 'whoosh_aire_07', 'tres mapas distintos'),
 (120, 0.5, 'foley_sello_05', '«1967»'), (123, 0.5, 'whoosh_grave_05', 'la gnomónica: la ruta recta'),
 (127, 0.5, 'drone_agudo_01', 'el globo limpio (cama suave)'), (129, 0.5, 'whoosh_aspiracion_02', 'la Tierra se achata (exagerado)'),
 (132, 0.0, 'whoosh_doppler_05', 'la ruta a Tokio vuelve a ser recta'), (133, 1.0, 'riser_tonal_02', 'subida hacia el final'),
 (136, 2.5, 'whoosh_grave_06', 'tarjeta final: logo'), (136, 3.4, 'impacto_cine_03', 'tarjeta final: asiento del logo'),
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
