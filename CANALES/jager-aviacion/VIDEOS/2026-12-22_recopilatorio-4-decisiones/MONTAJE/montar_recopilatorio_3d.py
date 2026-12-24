"""Recopilatorio «4 decisiones» · versión con apertura, separadores y cierre en 3D real (D-ESTUDIO-047, excepción aprobada
por Muse el 23/12: las piezas ya publicadas no se tocan; lo nuevo va en 3D y sin banco de imágenes).

- Apertura (4,5 s): globo 3D con los cuatro lugares y el título.
- Separadores (3,2 s): el globo viaja del caso anterior al siguiente, con «VUELO N DE 4».
- Cierre (6 s): el globo se aleja con los cuatro puntos y la pregunta del comentario fijado.
- Las piezas 1-3 son las publicadas (sin cambios); la 4 es Erebus en su versión 3D (la que se publica el 29/12).
Uso: python3 montar_recopilatorio_3d.py  → SALIDA_3D/recopilatorio_4_decisiones_3d.mp4
"""
import os, subprocess, sys, glob
from PIL import Image, ImageDraw
AQUI = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(AQUI); V = os.path.dirname(VID)
SAL = os.path.join(AQUI, 'SALIDA_3D'); TMP = os.path.join(SAL, 'tmp'); os.makedirs(TMP, exist_ok=True)
sys.path.insert(0, os.path.join(V, '../../../ESTUDIO/herramientas/video/montaje'))
import estilo_ja as J
import tecnica_ja9 as G

ATL = (-40.0, 38.0); PMI = (2.74, 39.55); CPH = (12.65, 55.62); ERB = (167.17, -77.53)   # ATL: punto de partida neutro en el Atlántico (sin marcador)
PUNTOS = [dict(lonlat=PMI, codigo='2', nombre='PALMA'),
          dict(lonlat=CPH, codigo='3', nombre='COPENHAGUE'), dict(lonlat=ERB, codigo='4', nombre='EREBUS · ANTÁRTIDA', color=(255, 80, 80))]
TROZOS = [
    ('2026-12-22_ruidos-del-avion/MONTAJE/SALIDA/ruidos_montaje.mp4', 0.0, 320.85, None),
    ('2026-12-18_easyjet-ezy8083-palma/MONTAJE/SALIDA/easyjet_ezy8083_montaje.mp4', 0.0, 417.0, (('VUELO 2 DE 4', 'PALMA · SIN FLAPS'), ATL, PMI)),
    ('2026-12-18_airbaltic-a220-software/MONTAJE/SALIDA/airbaltic_a220_montaje.mp4', 0.0, 372.4, (('VUELO 3 DE 4', 'COPENHAGUE · DECIDIÓ EL SOFTWARE'), PMI, CPH)),
    ('2026-12-06_air-new-zealand-901-erebus/MONTAJE/SALIDA_3D/erebus_3d_final.mp4', 0.0, None, (('VUELO 4 DE 4', 'ANTÁRTIDA · 1979'), CPH, ERB)),
]
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2']


def rotulo(lin, png, y=470, fondo=True):
    im = Image.new('RGBA', (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if fondo:
        d.rectangle([0, y - 90, 1920, y + 190], fill=(0, 0, 0, 120))
    d.text((960, y), lin[0], font=J.F(J.B6B, 60), fill=J.AMB, anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0))
    d.text((960, y + 110), lin[1], font=J.F(J.BCX, 110), fill=J.WHT, anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0))
    im.save(png)


def globo(p, D, nombre, lin, y=470):
    """Render 3D (three.js, mismo globo que los largos) + rótulo + whoosh."""
    carpeta = G.preparar(dict(p, puntos=PUNTOS, esc_pin=2.2), D)
    png = os.path.join(TMP, nombre + '_rot.png'); rotulo(lin, png, y)
    out = os.path.join(TMP, nombre + '.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(G.FPS), '-i', os.path.join(carpeta, 'f_%05d.jpg'), '-loop', '1', '-i', png,
                    '-f', 'lavfi', '-t', str(D), '-i', 'anoisesrc=color=pink:amplitude=0.6:r=48000',
                    '-filter_complex', f"[0:v]scale=1920:1080,trim=0:{D},setpts=PTS-STARTPTS[g];[1:v]format=rgba,fade=t=in:st=0.25:d=0.35:alpha=1[r];[g][r]overlay=0:0[v];"
                    f"[2:a]highpass=f=300,lowpass=f=3000,volume=0.18,afade=t=in:st=0:d={D * 0.45:.2f},afade=t=out:st={D * 0.55:.2f}:d={D * 0.45:.2f},aformat=channel_layouts=stereo[a]",
                    '-map', '[v]', '-map', '[a]', '-t', str(D)] + ENC + [out], check=True)
    return out


partes = []
partes.append(globo(dict(ruta=(ATL, ERB), sin_ruta=True, sin_avion=True, avion=[[0, 0], [1, 0]], cam=[[0, 40, 20, 3.2, 0, 0], [1, 90, 0, 2.6, 10, 0]]), 4.5,
                    'apertura', ('4 VUELOS · 4 DECISIONES', 'QUE LO CAMBIARON TODO'), y=440))
for i, (src, a, b, card) in enumerate(TROZOS):
    if card:
        lin, de, a2 = card
        mid = ((de[0] + a2[0]) / 2, (de[1] + a2[1]) / 2)
        partes.append(globo(dict(ruta=(de, a2), avion=[[0, 0.0], [1, 1.0]], t_ruta=0.8, escala_avion=0.03, alt_vis=0.02,
                                 cam=[[0, de[0], de[1], 2.2, 0, 0], [0.5, mid[0], mid[1], 2.6, 0, 0], [1, a2[0], a2[1], 1.2, 20, 0]], seguir=[[0, 0.2], [1, 0.2]]),
                            3.2, f'separador_{i}', lin))
    o = os.path.join(TMP, f'trozo_{i}.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(a)] + (['-to', str(b)] if b else []) + ['-i', os.path.join(V, src)] + ENC + [o]
    subprocess.run(cmd, check=True); partes.append(o); print('ok', i, flush=True)
partes.append(globo(dict(ruta=(ATL, ERB), sin_ruta=True, sin_avion=True, avion=[[0, 0], [1, 0]], cam=[[0, 167, -70, 1.4, 10, 0], [1, 60, 10, 3.4, 0, 0]]), 6.0,
                    'cierre', ('4 DECISIONES', '¿CUÁL FUE PEOR? 👇'), y=440))
lst = os.path.join(TMP, 'lista.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in partes))
crudo = os.path.join(TMP, 'crudo.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', crudo], check=True)
fin = os.path.join(SAL, 'recopilatorio_4_decisiones_3d.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', crudo, '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.75:level=false,aresample=48000',
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', fin], check=True)
print('FIN', fin)
