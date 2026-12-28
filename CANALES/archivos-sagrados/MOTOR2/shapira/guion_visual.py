"""Genera 05_FASE3_GUION_VISUAL.md a partir de plan2.py (frase → planos → intención → disponibilidad)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan2 as P, plan as PL
IMG = '/tmp/claude-0/s/239389360154/scratchpad/shap/img'
V = '/home/user/Estudio-youtube/CANALES/archivos-sagrados/VIDEOS/2026-12-28_pergamino-shapira/05_FASE3_GUION_VISUAL.md'
GEN = ('MAPA', 'DOC', 'EXP', 'LINEA', 'ESQ', 'NEGRO', 'LOGO', 'FINAL', 'CREDITOS')
def disp(img):
    if img in P.ALT_FALTA:
        alt = 'rota entre 4 sustitutos propios (ficha, 15 tiras dibujadas, cuero, tira a escala)' if img == P.FACSIMIL else P.ALT_FALTA[img][0]
        return f'COMMONS (lista) · si no llega: {alt}'
    if img.startswith(GEN): return 'generado'
    return 'en disco' if os.path.exists(f'{IMG}/{img}') else 'FALTA'
L = ['# 05 · Fase 3 · Guion visual plano a plano · Shapira', '',
     'Formato expediente: cada prueba se abre con una carpeta (EXP, con el stinger de marca) y se cierra con un SELLO (A FAVOR DE FALSO, A FAVOR DE AUTÉNTICO o SIN RESOLVER). Estética de papel, tinta y sello rojo. Toda foto real aparece como foto del expediente: con marco, sobre papel y sin ampliarla de más.', '',
     'Fuentes de imagen: Library of Congress (colección Matson: cuevas y excavación de Qumrán, réplica de la estela de Mesha y calle de los Cristianos; fotocromos del British Museum y del museo de Berlín de hacia 1890; Bonfils, Jerusalén, hacia 1870), Cleveland Museum of Art (CC0: «El mar Muerto hacia Moab», litografía de 1839) y, de Wikimedia Commons, la lista para Christian (`LISTA_IMAGENES_COMMONS.txt`). Si algo de Commons no llega, cada imagen tiene un sustituto honesto (columna «disponible»).', '',
     '**Descartadas por derechos:** las dos diapositivas Matson de un rollo de Qumrán (LoC 2019704385 y 2019705558). La Library of Congress no les conoce restricciones, pero la propia diapositiva lleva escrito a mano «copyright Y. Yadin». Las sustituyen un rollo genérico dibujado (RECREACIÓN) y otra foto Matson de una cueva de Qumrán (LoC 2019705557).', '',
     'Generado por el canal: carpetas, sellos, fichas (sobre fondo oscuro o sobre papel, siempre con la etiqueta TRADUCCIÓN, RESUMEN o DATOS), líneas de tiempo y mapas (ruta de Shapira, Wadi Mujib, Europa, Qumrán, Berlín; contornos aproximados). Además, varios dibujos rotulados RECREACIÓN: tira a escala, las 15 tiras, cuero, rollo genérico, margen recortado y cuaderno con tachones. Ninguno es un original, y sus «letras» son trazos abstractos.', '',
     'Normas: el suicidio va sobre un fundido oscuro, con un solo rótulo de fechas y silencio, sin imagen del lugar ni recreación. De Punch solo se ve la cabecera. No sale ninguna foto de personas vivas: Dershowitz, Hendel, Richelle y Rollston van en ficha. Ningún rótulo dice que un rollo de Qumrán sea el de Shapira.', '',
     '| t | frase | plano(s) [movimiento · rótulo] | intención | disponible |', '|---|---|---|---|---|']
t = 0
for cap, lst in P.PLAN2.items():
    L.append(f'| **{cap}** | | | | |')
    for e in lst:
        i0 = e['planos'][0][0]
        d = 3.3 if (i0.startswith('CARD') or (i0.startswith('EXP:') and not e['sub'])) else 1.6 if i0 == 'LOGO' else 4.5 if i0 == 'CREDITOS' else 3.2 if i0 == 'FINAL' else PL.dur(e['sub'], e['sfx'])
        pl = ' → '.join(f"{i} [{m}{(' · «' + x + '»') if x else ''}]" for i, m, x in e['planos'])
        L.append(f"| {int(t) // 60}:{int(t) % 60:02d} | {e['sub'] or '—'} | {pl} | {e['intencion']} | {'; '.join(disp(p[0]) for p in e['planos'])} |")
        t += d
L += ['', f'Duración estimada sin voz: {int(t) // 60}:{int(t) % 60:02d}. La definitiva sale de la locución.']
open(V, 'w').write('\n'.join(L) + '\n'); print(int(t) // 60, int(t) % 60)
