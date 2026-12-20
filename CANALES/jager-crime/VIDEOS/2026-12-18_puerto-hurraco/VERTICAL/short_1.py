"""Short de apoyo 1 de Puerto Hurraco (HistoriasProhibidas, D-ESTUDIO-032): 0:00–0:47 del largo en 9:16.

Recorte vertical del montaje (pantalla completa, sin bandas), subtítulos palabra a palabra (Whisper) en EB Garamond
con la palabra clave en rojo lacre, hook fijo los 2 primeros segundos y cierre en bucle hacia el largo.
Uso: python3 short_1.py
"""
import os, sys, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(AQUI)
FD = os.path.join(VID, '../../../../ESTUDIO/herramientas/video/fuentes')
GAR = ImageFont.truetype(os.path.join(FD, 'EBGaramond-ExtraBold.ttf'), 92)
GAR2 = ImageFont.truetype(os.path.join(FD, 'EBGaramond-ExtraBold.ttf'), 150)
GAR3 = ImageFont.truetype(os.path.join(FD, 'EBGaramond-ExtraBold.ttf'), 112)
ELI = ImageFont.truetype(os.path.join(FD, 'SpecialElite-Regular.ttf'), 52)
HUESO = (240, 230, 210); LACRE = (190, 38, 34)
W, H, FPS = 1080, 1920, 30
T0, T1 = 0.0, 47.3            # hasta «…un incendio que nadie supo explicar.»
CLAVE = {'caza', 'escopetas', 'nueve', 'niñas', 'hermanos', 'tierras', 'cuchilladas', 'incendio', 'víctimas', 'izquierdo'}
SRC = os.path.join(VID, 'MONTAJE', 'SALIDA', 'puerto_hurraco_montaje.mp4')

pw = json.load(open(os.path.join(VID, 'AUDIO', 'palabras_whisper.json')))['1']
pal = [(w, s + 0.35, e + 0.35) for w, s, e in pw if s + 0.35 < T1]
# grupos de 3 palabras para subtítulo
grupos = [pal[i:i + 3] for i in range(0, len(pal), 3)]
T_HOOK = next(s_ for w, s_, e in pal if w.strip().lower().startswith('domingo'))   # fin del rótulo horizontal


def subt(d, t):
    for g in grupos:
        if g[0][1] - 0.05 <= t < (g[-1][2] + 0.25):
            ws = [w.strip() for w, _, _ in g]
            ancho = sum(d.textlength(w + ' ', font=GAR) for w in ws)
            x = (W - ancho) / 2; y = 1330
            d.rounded_rectangle([x - 30, y - 18, x + ancho + 10, y + 118], 18, fill=(18, 15, 13, 255))
            for (w, s, e), txt in zip(g, ws):
                limpio = txt.lower().strip('.,;:«»"¿?¡!')
                col = LACRE if limpio in CLAVE else HUESO
                if t < s:
                    col = (150, 140, 125)
                d.text((x + 3, y + 4), txt, font=GAR, fill=(0, 0, 0, 200)); d.text((x, y), txt, font=GAR, fill=col)
                x += d.textlength(txt + ' ', font=GAR)
            return


def frame(arr, t):
    im = Image.fromarray(arr)
    im = im.resize((int(1920 * H / 1080), H), Image.BILINEAR)
    x0 = (im.width - W) // 2
    im = im.crop((x0, 0, x0 + W, H)).convert('RGBA')
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if t < T_HOOK:   # hook propio a pantalla completa (tapa el rótulo horizontal, que en vertical sale cortado)
        d.rectangle([0, 0, W, H], fill=(18, 15, 13, 255))
        d.text((W / 2, 300), 'NO IBAN', font=GAR2, fill=HUESO, anchor='ma')
        d.text((W / 2, 470), 'DE CAZA', font=GAR2, fill=LACRE, anchor='ma')
    else:
        d.text((W / 2, 150), 'PUERTO HURRACO · 1990', font=ELI, fill=HUESO + (230,), anchor='ma')
    subt(d, t)
    if t > T1 - 3.2:  # cierre en bucle hacia el largo
        k = min(1, (t - (T1 - 3.2)) / 0.4)
        d.rectangle([0, 0, W, H], fill=(15, 12, 10, int(200 * k)))
        d.text((W / 2, 720), '¿QUIÉN CARGÓ', font=GAR3, fill=HUESO + (int(255 * k),), anchor='ma')
        d.text((W / 2, 850), 'LAS ESCOPETAS?', font=GAR3, fill=LACRE + (int(255 * k),), anchor='ma')
        d.text((W / 2, 1120), 'La historia completa, en el canal', font=ELI, fill=HUESO + (int(255 * k),), anchor='ma')
        d.text((W / 2, 1200), 'Sigue el canal: hay más expedientes', font=ELI, fill=LACRE + (int(255 * k),), anchor='ma')
    im.alpha_composite(L)
    return np.asarray(im.convert('RGB'))


if __name__ == '__main__':
    out = os.path.join(AQUI, 'SALIDA', 'short_1_no_iban_de_caza.mp4'); mudo = out + '.mudo.mp4'
    lee = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(T0), '-t', str(T1 - T0), '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    esc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-pix_fmt', 'yuv420p', mudo], stdin=subprocess.PIPE)
    n = 0; tam = 1920 * 1080 * 3
    while True:
        b = lee.stdout.read(tam)
        if len(b) < tam:
            break
        esc.stdin.write(frame(np.frombuffer(b, np.uint8).reshape(1080, 1920, 3), T0 + n / FPS).tobytes()); n += 1
    esc.stdin.close(); esc.wait()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mudo, '-ss', str(T0), '-t', str(T1 - T0), '-i', SRC, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', out], check=True)
    os.remove(mudo); print('ok', out, n, 'fotogramas')
