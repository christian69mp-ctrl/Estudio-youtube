"""Cuenta los cruces entre las cajas de título y las de subtítulo, fotograma a fotograma (30 fps), para un esquema de encuadre.
Cajas de subtítulo: cada evento de SALIDA/subs.ass; ancho medido con Anton 76 y alto medido en el vídeo final (glifos 958-997 px, con contorno y margen de seguridad: 940-1010 px).
Cajas de título:
- planos de clip: texto_grande en y=110 (normal) o centrado (grande), con su deslizamiento de entrada de 10 px;
- planos de mapa: rótulo en y_mapa;
- gráficos propios: el rectángulo completo del gráfico encuadrado (cualquier título suyo vive dentro).
Uso: python3 cruces_titulo_subtitulo.py v10|v12"""
import sys, re, os
os.environ.setdefault('GRAF_S', '1')
from PIL import ImageFont, Image, ImageDraw
import montar_v10 as V, montar_filas as MF
modo = sys.argv[1]
FA = ImageFont.truetype(MF.FA, 76); d = ImageDraw.Draw(Image.new('RGB', (10, 10)))
def ts(x): h, m, s = x.split(':'); return int(h) * 3600 + int(m) * 60 + float(s)
subs = []
for l in open(os.path.join(MF.SAL, 'subs.ass')):
    if l.startswith('Dialogue:'):
        p = l.split(',', 9); txt = re.sub(r'\{[^}]*\}', '', p[9]).strip()
        w = d.textlength(txt, font=FA); asc, desc = FA.getmetrics()
        subs.append((ts(p[1]), ts(p[2]), (960 - w / 2 - 12, 940, 960 + w / 2 + 12, 1010)))
def cajas_titulo(i, k, n):
    partes = V.PLAN[i]
    if partes[0]['t'] == 'montaje': partes = partes[0]['partes']
    j = min(len(partes) - 1, int(k * len(partes) / n)); p = partes[j]; tx = V.tx_de(i)
    if p['t'] in ('g', 'ruta') or (p['t'] == 'mapa' and modo == 'v12'):
        esc = 0.82 if modo == 'v12' else 1.0
        if modo == 'v12': return [((1920 - 1920 * esc) / 2, 14, (1920 + 1920 * esc) / 2, 14 + 1080 * esc)]
        return [(0, 0, 1920, 1080)] if p['t'] == 'g' and False else []
    if p['t'] == 'mapa':
        if not tx or tx == '¿?' or any(w in p['row'] for w in ('barcelona', 'andorra', 'estremera')): return []
        y = 1080 - 250 if modo == 'v10' else 40
        f = MF.font(MF.FA, 112); w = d.textlength(tx, font=f); return [(960 - w / 2, y, 960 + w / 2, y + 10 + 112 * 1.25)]
    if p['t'] == 'clip' and tx and p.get('txt', 1) and not (j > 0 and False):
        g = p.get('grande'); size = 150 if g else 112; y0 = 1080 / 2 - 90 if g else 110
        f = MF.font(MF.FA, size); lines = [tx] if d.textlength(tx, font=f) < 1920 - 160 else MF._partir(tx, f, d)
        out = []
        for jj, ln in enumerate(lines):
            w = d.textlength(ln, font=f); yy = y0 + jj * int(size * 1.05)
            out.append((960 - w / 2, yy, 960 + w / 2, yy + 10 + size * 1.25))
        return out
    return []
def cruza(a, b): return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
total = 0; momentos = []
for s in V.segmentos():
    i = s['i']
    if not isinstance(i, int): continue
    n = max(1, round((s['b'] - s['a']) * 30))
    for k in range(n):
        t = s['a'] + k / 30
        act = [b for a_, z_, b in subs if a_ <= t < z_]
        if not act: continue
        if any(cruza(c, b) for c in cajas_titulo(i, k, n) for b in act):
            total += 1; momentos.append((i, round(t, 2)))
filas = sorted({i for i, _ in momentos})
print(f'{modo}: {total} fotogramas con cruce título/subtítulo en {len(filas)} planos: {filas}')
