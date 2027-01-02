"""Copia de REVISIÓN del montaje (no es el máster): 540p, 12 fps duplicados a 24, H.264 + AAC mudo, con el texto del guion
sobreimpreso abajo porque todavía NO hay voz (solo la pista guía muda). Uso: python3 render_revision.py salida.mp4 [dir_frames]"""
import os, sys, subprocess, multiprocessing as mp
from PIL import Image, ImageDraw, ImageFont
import montar_jubany as M
FPS = 12; OW, OH = 960, 540
FUENTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), *(['..'] * 5), 'ESTUDIO', 'herramientas', 'video', 'fuentes', 'BarlowCondensed-SemiBold.ttf')
TL, TOT = M.linea()
def partir(txt, f, ancho, d):
    out, l = [], ''
    for w in txt.split():
        if d.textlength((l + ' ' + w).strip(), font=f) > ancho: out.append(l); l = w
        else: l = (l + ' ' + w).strip()
    return out + ([l] if l else [])
def frame(n):
    t = n / FPS; out = os.path.join(DIR, f'{n:06d}.jpg')
    if os.path.exists(out): return
    j = next(ii for ii, s in enumerate(TL) if s[0] <= t < s[1] or ii == len(TL) - 1)
    t0, t1, fila, frase = TL[j]
    im = M.plano(fila, frase, t - t0, t1 - t0, j).convert('RGB').resize((OW, OH), Image.BILINEAR); d = ImageDraw.Draw(im, 'RGBA')
    f = ImageFont.truetype(FUENTE, 24)
    if frase:
        ls = partir(frase, f, OW - 120, d)[-2:]; y = OH - 22 - 30 * len(ls)
        d.rectangle((40, y - 8, OW - 40, OH - 14), fill=(0, 0, 0, 165))
        for i, l in enumerate(ls): d.text((OW / 2, y + i * 30), l, font=f, fill=(245, 240, 230), anchor='ma')
    d.text((12, 10), 'REVISIÓN · SIN VOZ (texto del guion abajo) · montaje v7', font=ImageFont.truetype(FUENTE, 18), fill=(255, 210, 90, 230))
    im.save(out, quality=88)
if __name__ == '__main__':
    salida = sys.argv[1]; DIR = sys.argv[2] if len(sys.argv) > 2 else '/tmp/frames_rev'; os.makedirs(DIR, exist_ok=True)
    N = int(TOT * FPS)
    with mp.Pool(4, initializer=lambda d: globals().__setitem__('DIR', d), initargs=(DIR,)) as p:
        for k, _ in enumerate(p.imap_unordered(frame, range(N), chunksize=8)):
            if k % 600 == 0: print(k, '/', N, flush=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(DIR, '%06d.jpg'), '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
                    '-vf', 'fps=24,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '28', '-c:a', 'aac', '-b:a', '128k', '-shortest',
                    '-movflags', '+faststart', salida], check=True)
    print('ok', salida, os.path.getsize(salida) // 1024 // 1024, 'MB')
