"""Control de márgenes de los mapas (petición de Operaciones, 27/12): marca todo punto o rótulo de mapa a menos de 40 px del
borde del gráfico encuadrado o a menos de 60 px de la caja del título. Coordenadas finales (1920×1080), fotograma a fotograma."""
import os
os.environ.setdefault('GRAF_S', '1')
from PIL import Image, ImageDraw
import montar_v10 as V, montar_filas as MF
ESC = V.ESC; GX0 = (1920 - 1920 * ESC) / 2; GY0 = 14; GX1 = GX0 + 1920 * ESC; GY1 = GY0 + 1080 * ESC
d = ImageDraw.Draw(Image.new('RGB', (10, 10)))
fallos = {}
for s in V.segmentos():
    i = s['i']
    if not isinstance(i, int): continue
    partes = V.PLAN[i]; partes = partes[0]['partes'] if partes[0]['t'] == 'montaje' else partes
    n = max(1, round((s['b'] - s['a']) * 30)); cortes = [round(n * j / len(partes)) for j in range(len(partes) + 1)]
    for j, p in enumerate(partes):
        if p['t'] not in ('mapa', 'ruta'): continue
        nn = cortes[j + 1] - cortes[j]; tx = V.tx_de(i)
        titulo = None
        if p['t'] == 'mapa' and tx and tx != '¿?' and not any(w in p['row'] for w in ('barcelona', 'andorra', 'estremera')):
            f = MF.font(MF.FA, 96); bx = d.textbbox((0, 0), tx, font=f, stroke_width=7); w = bx[2] - bx[0]
            titulo = (960 - w / 2, 40 + bx[1], 960 + w / 2, 50 + bx[3])
        for k in range(0, nn, 3):
            reg = []
            if p['t'] == 'mapa': V.mapa_v(k, nn, p['row'], tx if 'estremera' not in p['row'] else 'ESTREMERA', reg)
            else: V.ruta_v(k, nn, reg)
            for a, b, c, e, nm in reg:
                A, B, Cc, E = GX0 + a * ESC, GY0 + b * ESC, GX0 + c * ESC, GY0 + e * ESC
                borde = min(A - GX0, B - GY0, GX1 - Cc, GY1 - E)
                malo = borde < 40
                if titulo:
                    dx = max(titulo[0] - Cc, A - titulo[2], 0); dy = max(titulo[1] - E, B - titulo[3], 0)
                    if (dx ** 2 + dy ** 2) ** 0.5 < 60: malo = True
                if malo: fallos.setdefault((i, nm), 0); fallos[(i, nm)] += 1
print('mapas revisados; elementos fuera de márgenes:', len(fallos), sorted(fallos.items()))
