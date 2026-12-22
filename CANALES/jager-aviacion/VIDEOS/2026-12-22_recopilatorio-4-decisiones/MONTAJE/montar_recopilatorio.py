"""Recopilatorio «4 vuelos en los que una sola decisión lo cambió todo» (Jager Aviación, 22/12/2026).

Junta 4 largos ya publicados o programados antes del 30/12, sin voz nueva (0 créditos):
  1. Ruidos del avión (JetBlue 194: la aerolínea había decidido no instalar el arreglo) · 0:00–5:20.85, enlaza solo con:
  2. easyJet Palma (sin flaps) · 0:00–6:57.0 (se corta la remisión a Spanair).
  3. airBaltic A220 (el software apagó los motores) · 0:00–6:12.4 (se corta la remisión).
  4. Erebus (la ruta cambiada de madrugada) · completo; su remisión final a JAL 123 sirve de cierre.
Antes de los vuelos 2, 3 y 4 va una tarjeta de capítulo de 2,4 s. Sobre los primeros 3,5 s, el título del recopilatorio.
Uso: python3 montar_recopilatorio.py
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(AQUI); V = os.path.dirname(VID)
SAL = os.path.join(AQUI, 'SALIDA'); TMP = os.path.join(SAL, 'tmp'); os.makedirs(TMP, exist_ok=True)
sys.path.insert(0, os.path.join(V, '../../../ESTUDIO/herramientas/video/montaje'))
import estilo_ja as J
TROZOS = [
    ('2026-12-22_ruidos-del-avion/MONTAJE/SALIDA/ruidos_montaje.mp4', 0.0, 320.85, None),
    ('2026-12-18_easyjet-ezy8083-palma/MONTAJE/SALIDA/easyjet_ezy8083_montaje.mp4', 0.0, 417.0, ('VUELO 2 DE 4', 'PALMA · SIN FLAPS')),
    ('2026-12-18_airbaltic-a220-software/MONTAJE/SALIDA/airbaltic_a220_montaje.mp4', 0.0, 372.4, ('VUELO 3 DE 4', 'COPENHAGUE · DECIDIÓ EL SOFTWARE')),
    ('2026-12-06_air-new-zealand-901-erebus/MONTAJE/SALIDA/erebus_montaje.mp4', 0.0, None, ('VUELO 4 DE 4', 'ANTÁRTIDA · 1979')),
]
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2']


def tarjeta(lin, out):
    im = Image.new('RGB', (1920, 1080), J.NAVY if hasattr(J, 'NAVY') else (8, 18, 30)); d = ImageDraw.Draw(im)
    d.text((960, 470), lin[0], font=J.F(J.B6B, 60), fill=J.AMB, anchor='mm')
    d.text((960, 580), lin[1], font=J.F(J.BCX, 120), fill=J.WHT, anchor='mm')
    d.line([(660, 660), (1260, 660)], fill=J.CYAN, width=6)
    png = out.replace('.mp4', '.png'); im.save(png)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', '2.4', '-i', png, '-f', 'lavfi', '-t', '2.4', '-i', 'anullsrc=r=48000:cl=stereo',
                    '-vf', "zoompan=z='1+0.0015*on':d=72:s=1920x1080:fps=30"] + ENC + ['-shortest', out], check=True)


def titulo(out):
    im = Image.new('RGBA', (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 800, 1920, 1000], fill=(0, 0, 0, 170))
    d.text((960, 860), '4 VUELOS · 4 DECISIONES', font=J.F(J.BCX, 96), fill=J.WHT, anchor='mm')
    d.text((960, 950), 'QUE LO CAMBIARON TODO', font=J.F(J.BCX, 60), fill=J.AMB, anchor='mm')
    im.save(out)


partes = []
tp = os.path.join(TMP, 'titulo.png'); titulo(tp)
for i, (src, a, b, card) in enumerate(TROZOS):
    if card:
        c = os.path.join(TMP, f'tarjeta_{i}.mp4'); tarjeta(card, c); partes.append(c)
    o = os.path.join(TMP, f'trozo_{i}.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(a)] + (['-to', str(b)] if b else []) + ['-i', os.path.join(V, src)]
    if i == 0:
        cmd += ['-i', tp, '-filter_complex', "[0:v][1:v]overlay=0:0:enable='between(t,0.2,3.8)'[v]", '-map', '[v]', '-map', '0:a']
    cmd += ENC + [o]
    subprocess.run(cmd, check=True); partes.append(o); print('ok', i, flush=True)
lst = os.path.join(TMP, 'lista.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in partes))
fin = os.path.join(SAL, 'recopilatorio_4_decisiones.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', fin], check=True)
print('FIN', fin)
