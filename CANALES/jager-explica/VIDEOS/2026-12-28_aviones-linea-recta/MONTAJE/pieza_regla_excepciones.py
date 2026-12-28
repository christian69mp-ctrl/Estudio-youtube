"""Pieza REGLA EN LAS EXCEPCIONES (v7, panel v6 corrección 4): «el hilo y la regla coinciden».
Sobre el último fotograma de la escena 3D «excepciones» (mapa de Mercator con el hilo verde: Madrid → ecuador por el meridiano
y un tramo del ecuador), acercamiento y la misma regla amarilla de pieza_regla.py se posa primero sobre el meridiano y después
sobre el ecuador; en los dos casos, rótulo «COINCIDEN». [HECHO: Snyder 1987, p. 39 — en Mercator, meridianos y ecuador son a la vez
rectas y círculos máximos.] 1920×1080, 25 fps, 6 s. Uso: python3 pieza_regla_excepciones.py SALIDA.mp4"""
import sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, S, FPS, DUR = 1920, 1080, 2, 25, 6.0
FB = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf'
FONDO = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim3d/fotogramas/avi4_excepciones/00199.jpg'
# hilo verde medido en el fotograma (píxeles): meridiano x=819, y 386→658; ecuador y=652, x 812→1179
CX, CY, Z = 995, 520, 1.8
def tr(x, y, z): return np.array([((x - CX) * z + W / 2) * S, ((y - CY) * z + H / 2) * S])
ease = lambda x: (lambda t: t * t * (3 - 2 * t))(min(max(x, 0), 1))
base = Image.open(FONDO).convert('RGB')
F = ImageFont.truetype(FB, 64 * S)
def regla(dd, A, B, lado):
    v = (B - A) / np.linalg.norm(B - A); n = np.array([-v[1], v[0]]) * lado; L = np.linalg.norm(B - A) * 1.06
    c0 = A - v * L * 0.03 + n * 8 * S; esq = [c0, c0 + v * L, c0 + v * L + n * 64 * S, c0 + n * 64 * S]
    dd.polygon([tuple(p + np.array([9, 12]) * S) for p in esq], fill=(0, 0, 0, 70))
    dd.polygon([tuple(p) for p in esq], fill=(255, 212, 0, 240), outline=(120, 90, 0, 255))
    for k in range(41):
        p0 = c0 + v * L * k / 40; dd.line([tuple(p0), tuple(p0 + n * (22 if k % 5 == 0 else 11) * S)], fill=(60, 45, 0, 255), width=3)
def chip(dd, s, x, y, al):
    w = dd.textlength(s, font=F); dd.rounded_rectangle((x, y, x + w + 60 * S, y + 90 * S), 20 * S, fill=(60, 210, 120, int(240 * al)))
    dd.text((x + 30 * S, y + 6 * S), s, font=F, fill=(12, 12, 12, int(255 * al)))
pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', sys.argv[1]], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    t = i / FPS; z = 1 + (Z - 1) * ease(t / 0.6)
    cw, ch = W / z, H / z; cx = CX * (z - 1) / (Z - 1) + W / 2 * (1 - (z - 1) / (Z - 1)) if Z != 1 else W / 2
    cy = CY * (z - 1) / (Z - 1) + H / 2 * (1 - (z - 1) / (Z - 1))
    fondo = base.transform((W * S, H * S), Image.EXTENT, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), Image.BICUBIC).convert('RGBA')
    dd = ImageDraw.Draw(fondo)
    if t >= 0.6:
        M0, M1 = tr(819, 386, Z), tr(819, 658, Z); E0, E1 = tr(812, 652, Z), tr(1179, 652, Z)
        mueve = ease((t - 2.7) / 0.8)                                   # de meridiano a ecuador
        baja = ease((t - 0.6) / 0.7)
        A = M0 + (E0 - M0) * mueve; B = M1 + (E1 - M1) * mueve
        off = np.array([400 * S, 0]) * (1 - baja)
        lado = -1 if mueve < 0.5 else 1                                 # meridiano: regla a la derecha; ecuador: por debajo
        regla(dd, A + off, B + off, lado)
        # el hilo verde, por encima de la regla, para que se vea que encaja
        for P0, P1, al in ((M0, M1, 1 - mueve), (E0, E1, mueve)):
            if al > 0.05: dd.line([tuple(P0), tuple(P1)], fill=(109, 255, 138, int(255 * max(al, 0.6))), width=9 * S)
        for a, b_ in ((1.4, 2.6), (3.6, 6.0)):
            if a <= t <= b_: chip(dd, 'COINCIDEN', 1180 * S if b_ < 3 else 760 * S, (420 if b_ < 3 else 860) * S, min(1, (t - a) / 0.2))
    zz = 1 + 0.07 * ease((t - 3.4) / 2.6); cw2, ch2 = W * S / zz, H * S / zz; cx2, cy2 = W * S * 0.47, H * S * 0.6   # v9: empuje lento en el final
    pr.stdin.write(fondo.convert('RGB').crop((int(cx2 - cw2 / 2), int(cy2 - ch2 / 2), int(cx2 + cw2 / 2), int(cy2 + ch2 / 2))).resize((W, H), Image.LANCZOS).tobytes())
pr.stdin.close(); pr.wait(); print('ok', sys.argv[1])
