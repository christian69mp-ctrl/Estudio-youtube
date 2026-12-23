"""Short 9:16 cortado de un largo v2 en 3D (D-ESTUDIO-047), con la misma voz y 0 créditos.
Toma los fotogramas 3D en bruto del largo (sin rótulos 16:9) y los reencuadra a 1080×1920, cambiando de encuadre cada 3 s,
con desenfoque de movimiento. Añade el gancho en texto en el fotograma 0, karaoke palabra a palabra, el rótulo «Recreación» y un cierre.
El audio sale del MP4 final del largo (voz, música por bloques y sonido) y se normaliza a −14 LUFS.
Uso: python3 short3d.py config.json
config: {"montaje": ".../MONTAJE", "mp4_largo": "...", "desde": s, "hasta": s, "salida": "x.mp4",
         "gancho": [["9", "coral"], ["ATMÓSFERAS", "coral"]], "final": [["¿POR QUÉ?", "amarillo"], ["MIRA EL VÍDEO", "blanco"]]}"""
import os, sys, json, subprocess, importlib, math
import numpy as np
from PIL import Image, ImageDraw
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'anim')); sys.path.insert(0, os.path.join(AQUI, 'anim3d'))
from cuaderno import FB, subt_karaoke
import acabado as A
C = json.load(open(sys.argv[1]))
sys.path.insert(0, C['montaje']); os.chdir(C['montaje'])
V = importlib.import_module('montar_v2'); M = V.M
W, H, FPS = 1080, 1920, 25
COL = dict(coral=(255, 90, 78), amarillo=(255, 212, 0), blanco=(255, 255, 255))
VENT = [(str(v[0]), v[-3], v[-2]) if len(v) == 5 else (str(v[0]), v[1], v[2]) for v in V.VENT]   # (carpeta, inicio, duración)
sys.path.insert(0, AQUI); import motor2_comun as C2
PAL = C2.arreglar(M.WORDS, M.VID)
t0, t1 = C['desde'], C['hasta']; dur = t1 - t0


def bruto(tg):
    for car, a, d in VENT:
        if a <= tg < a + d:
            n = int(d * FPS); j = min(int((tg - a) * FPS), n - 1)
            f = os.path.join(V.F3D, car, '%05d.jpg' % j)
            if os.path.exists(f): return Image.open(f).convert('RGB'), car, j
    return None, None, None


def texto(d, s, y, tam, col):
    f = FB(tam); w = d.textlength(s, font=f)
    while w > W - 80 and tam > 40: tam -= 6; f = FB(tam); w = d.textlength(s, font=f)
    for dx in range(-7, 8, 3):
        for dy in range(-7, 8, 3): d.text(((W - w) / 2 + dx, y + dy), s, font=f, fill=(0, 0, 0))
    d.text(((W - w) / 2, y), s, font=f, fill=COL[col])


def frame(i):
    t = i / FPS; tg = t0 + t
    cur, car, j = bruto(tg)
    if cur is None: raise SystemExit(f'sin 3D en {tg:.2f} s')
    prev = None
    if j and j > 0:
        f = os.path.join(V.F3D, car, '%05d.jpg' % (j - 1)); prev = Image.open(f).convert('RGB') if os.path.exists(f) else None
    img = Image.blend(prev, cur, 0.6) if prev else cur
    k = int(t // 3) % 3; z = [1.0, 1.25, 1.12][k]; cx = [0.5, 0.44, 0.56][k]          # nuevo encuadre cada 3 s
    ch = 1080 / z; cw = ch * 9 / 16; x0 = max(0, min(1920 - cw, cx * 1920 - cw / 2)); y0 = (1080 - ch) / 2
    img = img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)).convert('RGBA')
    d = ImageDraw.Draw(img)
    if t < 2.6:                                                          # gancho en el fotograma 0
        y = 300
        for s, col in C['gancho']: texto(d, s, y, 150, col); y += 170
    if t > dur - 2.2:
        y = 700
        for s, col in C['final']: texto(d, s, y, 110, col); y += 130
    subt_karaoke(img, [p for p in PAL if tg - 6 <= p[1] <= tg + 6 and t0 - 0.2 <= p[1] <= t1], tg, 1380, W, grande=104, peq=74)
    d.text((W - 190, H - 70), 'Recreación', font=FB(30), fill=(255, 255, 255, 220))
    return A.grano_vineta(img.convert('RGB'), i)


def main():
    sal = os.path.join(C['montaje'], '..', 'VERTICAL', 'SALIDA_3D'); os.makedirs(sal, exist_ok=True)
    out = os.path.join(sal, C['salida']); tmp = out + '.v.mp4'
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-vf', 'lut3d=' + A.lut_canal() + ',format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', tmp], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)): pr.stdin.write(frame(i).tobytes())
    pr.stdin.close(); pr.wait()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-ss', str(t0), '-t', str(dur), '-i', C['mp4_largo'], '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-af', 'afade=t=out:st=%.2f:d=0.4,alimiter=limit=0.35:level=false' % (dur - 0.4), '-c:a', 'aac', '-b:a', '256k', '-shortest', out + '.a.mp4'], check=True)
    subprocess.run(['bash', os.path.join(AQUI, 'normalizar_audio.sh'), out + '.a.mp4', out], check=True)
    os.remove(tmp); os.remove(out + '.a.mp4')
    m = subprocess.run(['ffmpeg', '-nostats', '-i', out, '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
    print('listo', out, [l.strip() for l in m.splitlines() if 'I:' in l or 'Peak:' in l][-2:])


if __name__ == '__main__':
    main()
