"""Short de apoyo a partir del arranque de un largo de HistoriasProhibidas (estilo «El expediente»).

Formato vertical 1080x1920 sin recortar los rótulos del largo: el fotograma 16:9 entero va centrado sobre una
copia ampliada, desenfocada y oscurecida; arriba la etiqueta del caso; abajo subtítulos palabra a palabra
(Whisper del largo) con las palabras clave en rojo lacre. Tarjeta de gancho a pantalla completa al principio y
tarjeta de bucle al final, 2,5 s tras la última palabra (pregunta abierta + «La historia completa, en el canal»).

Uso: python3 short_hp.py config.json
config: {"src": mp4 del largo, ["t0": inicio en s, "linea": linea_tiempo.json (para cortar a mitad del largo)], "palabras": palabras_whisper.json, "t1": fin en s, "salida": mp4,
         "etiqueta": "FAGO · HUESCA · 2007", "gancho": [["NO FUE UN", "h"], ["DESCONOCIDO", "r"]], "t_gancho": s,
         "cierre": [["¿POR QUÉ", "h"], ["CONFESÓ?", "r"]], "clave": [palabras], "una_palabra": true (D-ESTUDIO-038: subtítulo de una palabra, grande y centrado)}
"""
import os, sys, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fuentes')
f = lambda n, s: ImageFont.truetype(os.path.join(FD, n), s)
GAR = f('EBGaramond-ExtraBold.ttf', 84); GAR_P = f('EBGaramond-ExtraBold.ttf', 70); BIG = f('EBGaramond-ExtraBold.ttf', 150)
ELI = f('SpecialElite-Regular.ttf', 50); ELI_S = f('SpecialElite-Regular.ttf', 44)
HUESO = (240, 230, 210); LACRE = (190, 38, 34); OSCURO = (18, 15, 13)
W, H, FPS = 1080, 1920, 30
COL = {'h': HUESO, 'r': LACRE}


def cargar(cfg):
    t0 = cfg.get('t0', 0.0)
    if cfg.get('linea'):      # corte desde cualquier punto del largo: palabras absolutas de linea_tiempo.json
        pal = [(w.strip(), s - t0, e - t0) for f in json.load(open(cfg['linea'])) for w, s, e in f['palabras']
               if s >= t0 - 0.01 and e <= cfg['t1']]
    else:
        pw = json.load(open(cfg['palabras']))
        pal = [(w.strip(), s + 0.35, e + 0.35) for w, s, e in pw['1'] if e + 0.35 <= cfg['t1']]
    from subtitulos_hp import comprobar; comprobar(pal, cfg.get('salida', ''))   # para si hay alfabeto fonético
    return [pal[i:i + 3] for i in range(0, len(pal), 3)], pal


def tarjeta(d, lineas, k, y0=640, sub=None):
    d.rectangle([0, 0, W, H], fill=OSCURO + (int(255 * k),))
    y = y0
    for txt, c in lineas:
        ft = BIG
        while d.textlength(txt, font=ft) > W - 100:
            ft = f('EBGaramond-ExtraBold.ttf', ft.size - 8)
        d.text((W / 2, y), txt, font=ft, fill=COL[c] + (int(255 * k),), anchor='ma'); y += ft.size + 30
    if sub:
        d.text((W / 2, y + 60), sub, font=ELI_S, fill=HUESO + (int(255 * k),), anchor='ma')
        d.text((W / 2, y + 130), 'Sigue el canal: hay más expedientes', font=ELI_S, fill=LACRE + (int(255 * k),), anchor='ma')


def subt_palabra(d, pal, clave, t):
    """D-ESTUDIO-038: una palabra cada vez, grande y centrada."""
    for w, s, e in pal:
        if s - 0.03 <= t < max(e, s + 0.18):
            limpio = w.lower().strip('.,;:«»"¿?¡!')
            ft = f('EBGaramond-ExtraBold.ttf', 150)
            while d.textlength(w, font=ft) > W - 120:
                ft = f('EBGaramond-ExtraBold.ttf', ft.size - 10)
            col = LACRE if limpio in clave else HUESO
            d.text((W / 2 + 4, 1420 + 5), w, font=ft, fill=(0, 0, 0), anchor='ma')
            d.text((W / 2, 1420), w, font=ft, fill=col, anchor='ma')
            return


def subt(d, grupos, clave, t):
    for g in grupos:
        if g[0][1] - 0.05 <= t < g[-1][2] + 0.25:
            ft = GAR; ws = [w for w, _, _ in g]
            ancho = sum(d.textlength(w + ' ', font=ft) for w in ws)
            if ancho > W - 120:
                ft = GAR_P; ancho = sum(d.textlength(w + ' ', font=ft) for w in ws)
            x = (W - ancho) / 2; y = 1430
            d.rounded_rectangle([x - 30, y - 16, x + ancho + 10, y + ft.size + 28], 18, fill=OSCURO + (255,))
            for w, s, e in g:
                col = LACRE if w.lower().strip('.,;:«»"¿?¡!') in clave else HUESO
                if t < s:
                    col = (150, 140, 125)
                d.text((x + 3, y + 4), w, font=ft, fill=(0, 0, 0)); d.text((x, y), w, font=ft, fill=col)
                x += d.textlength(w + ' ', font=ft)
            return


def frame(arr, t, cfg, grupos, clave, fin):
    src = Image.fromarray(arr)
    fondo = src.resize((int(1920 * H / 1080), H), Image.BILINEAR)
    x0 = (fondo.width - W) // 2
    fondo = fondo.crop((x0, 0, x0 + W, H)).resize((W // 8, H // 8)).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
    fondo = ImageEnhance.Brightness(fondo).enhance(0.35).convert('RGBA')
    fg = src.resize((W, 608), Image.LANCZOS)
    fondo.paste(fg, (0, 620))
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text((W / 2, 300), cfg['etiqueta'], font=ELI, fill=HUESO + (230,), anchor='ma')
    d.rectangle([W / 2 - 120, 380, W / 2 + 120, 386], fill=LACRE + (230,))
    if cfg.get('una_palabra'):
        subt_palabra(d, [w for g in grupos for w in g], clave, t)
    else:
        subt(d, grupos, clave, t)
    if t < cfg['t_gancho']:
        tarjeta(d, cfg['gancho'], 1.0)
    if t > fin - 0.5:
        k = min(1, (t - (fin - 0.5)) / 0.4)
        tarjeta(d, cfg['cierre'], k * 0.94, sub='La historia completa, en el canal')
    fondo.alpha_composite(L)
    return np.asarray(fondo.convert('RGB'))


if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    grupos, pal = cargar(cfg); clave = set(cfg['clave']); T0 = cfg.get('t0', 0.0); fin = cfg['t1'] - T0
    out = cfg['salida']; mudo = out + '.mudo.mp4'
    if len(sys.argv) > 2:   # pruebas: tiempos sueltos
        lee = None
        for s in sys.argv[2:]:
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(T0 + float(s)), '-i', cfg['src'], '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            Image.fromarray(frame(np.frombuffer(raw, np.uint8).reshape(1080, 1920, 3), float(s), cfg, grupos, clave, fin)).save(out + f'.prueba_{float(s):04.1f}.jpg', quality=85)
        sys.exit()
    lee = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(T0), '-t', str(fin), '-i', cfg['src'], '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-r', str(FPS), '-'], stdout=subprocess.PIPE)
    esc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', mudo], stdin=subprocess.PIPE)
    n = 0; tam = 1920 * 1080 * 3; ult = None; total = fin + 2.5
    while True:
        b = lee.stdout.read(tam)
        if len(b) < tam:
            break
        ult = np.frombuffer(b, np.uint8).reshape(1080, 1920, 3)
        esc.stdin.write(frame(ult, n / FPS, cfg, grupos, clave, fin).tobytes()); n += 1
    while n / FPS < total:      # cierre: la tarjeta se queda 2,5 s sobre el último fotograma
        esc.stdin.write(frame(ult, n / FPS, cfg, grupos, clave, fin).tobytes()); n += 1
    esc.stdin.close(); esc.wait()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mudo, '-ss', str(T0), '-t', str(fin), '-i', cfg['src'], '-map', '0:v', '-map', '1:a',
                    '-af', (f'afade=t=in:st=0:d=0.25,' if T0 else '') + f'afade=t=out:st={fin - 0.5}:d=0.5,apad,' + __import__('audio_hp').AF_LIMITE, '-t', str(total), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', out], check=True)
    os.remove(mudo)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(T0 + 0.2), '-i', cfg['src'], '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    Image.fromarray(frame(np.frombuffer(raw, np.uint8).reshape(1080, 1920, 3), 0.2, cfg, grupos, clave, fin)).save(out.replace('.mp4', '_portada.jpg'), quality=92)
    print('ok', out, n, 'fotogramas')
