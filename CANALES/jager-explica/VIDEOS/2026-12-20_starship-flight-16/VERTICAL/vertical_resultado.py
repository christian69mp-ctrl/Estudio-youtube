"""Vertical 9:16 · Starship Flight 16, RESULTADO (22/12/2026). Fórmula viral: un solo mundo (el cuaderno con la torre de Starbase),
voz desde el fotograma 0, cifras en pantalla, subtítulos palabra a palabra. Uso: python3 vertical_resultado.py [prueba t...]"""
import os, sys, json, math, subprocess, unicodedata
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'short.py')).read()
src = src[:src.index('def subtitulo')].replace("PAL = json.load(open(os.path.join(VID, 'AUDIO', 'palabras_short.json')))", "")
exec(src)
PAL = json.load(open(os.path.join(VID, 'AUDIO', 'palabras_resultado.json')))
for w in PAL:
    w[0] = w[0].replace('Jáguer', 'Jager').replace('Jagger', 'Jager').replace('Hager', 'Jager').replace('Starbays', 'Starbase')
DUR = PAL[-1][2] + 2.8
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
def t_de(frase):
    ws = norm(frase).split(); P = [norm(w[0]).strip('.,¿?¡!…:') for w in PAL]
    for i in range(len(P)):
        if P[i:i + len(ws)] == ws: return PAL[i][1]
    raise KeyError(frase)
T = {k: t_de(v) for k, v in dict(B='es starship', C='el lunes', D='a los seis', E='pero eso ya', F='lo dificil', G='solto veinticuatro', H='y el martes',
                                   I='y la torre la', J='en el vuelo', K='esta vez', L='y por eso', M='te lo cuento').items()}
CLAVES = ('atrapado', 'nave', 'torre', 'seis', 'propulsor', 'veintidos', 'veinticuatro', 'martes', 'atrapo', 'perdieron', 'dos', 'usar')
FK = {s: F('Fredoka-Bold.ttf', s) for s in (84, 118)}
def karaoke(img, t):
    if t > PAL[-1][2] + 0.4: return
    i = max([k for k, w in enumerate(PAL) if w[1] <= t + 0.03] or [0]); ini = i - (i % 3); g = PAL[ini:ini + 3]
    d = ImageDraw.Draw(img); fs = [FK[118] if ini + j == i else FK[84] for j in range(len(g))]
    an = [f.getlength(w + ' ') for f, (w, s, e) in zip(fs, g)]
    if sum(an) > W - 80:
        k = (W - 80) / sum(an); fs = [F('Fredoka-Bold.ttf', int(f.size * k)) for f in fs]; an = [f.getlength(w + ' ') for f, (w, s, e) in zip(fs, g)]
    x = (W - sum(an)) / 2
    for j, ((w, s, e), a, f) in enumerate(zip(g, an, fs)):
        act = ini + j == i; reb = int(14 * max(0, 1 - (t - s) / 0.15)) if act else 0
        col = AMARILLO if act else ((255, 255, 255) if s <= t else (255, 255, 255, 110))
        d.text((x, 1440 - reb - (17 if act else 0)), w, font=f, fill=col, stroke_width=9, stroke_fill=NEGRO); x += a
def circulo(d, x, y, rx, ry, p, col=CORAL):
    n = int(60 * max(0, min(1, p)))
    pts = [(x + rx * math.cos(-math.pi / 2 + 2.1 * math.pi * i / 60), y + ry * math.sin(-math.pi / 2 + 2.1 * math.pi * i / 60)) for i in range(n + 1)]
    if len(pts) > 1: d.line(pts, fill=col, width=14)
def mundo(u_close=1.0):
    img = papel(); d = ImageDraw.Draw(img)
    d.line([(0, 1250), (W, 1250)], fill=NEGRO, width=6)
    torre(d, 330, 420, 1250, u_close)
    return img, d
def frame(t):
    if t < T['C']:   # 0: la torre cierra los brazos sobre la nave
        u = t / max(1, T['C'])
        img, d = mundo(ease(min(1, t / 1.2)))
        cohete(d, 640, 680, h=480, nave=True)
        caja(img, '¡ATRAPADA!', 140, FB[110], fg=(255, 255, 255), bg=CORAL, rot=-2)
        circulo(d, 560, 690, 300, 330, (t - 0.6) / 1.0)
        if t >= T['B']: caja(img, 'STARSHIP · VUELO 16', 1030, FB[64], bg=AMARILLO, rot=2)
    elif t < T['E']:   # lunes: despega y el propulsor vuelve a la torre en 6,5 min
        if t < T['D']:
            u = (t - T['C']) / (T['D'] - T['C']); img, d = mundo(0.0)
            y = 760 - 620 * ease(u); cohete(d, 640, y, h=560); cohete(d, 640, y - 380, h=200, nave=True); llama(d, 640, y + 280, t)
            caja(img, 'LUNES · TEXAS', 140, FB[80], bg=AMARILLO, rot=-2)
        else:
            u = (t - T['D']) / (T['E'] - T['D']); img, d = mundo(ease((u - 0.55) / 0.3))
            y = 120 + 520 * ease(u / 0.6); cohete(d, 640, y + 260, h=520)
            if u < 0.6: llama(d, 640, y + 520, t)
            caja(img, 'PROPULSOR', 140, FB[80], bg=AMARILLO, rot=-2)
            caja(img, '6,5 MIN', 1030, FK[118], fg=(255, 255, 255), bg=TINTA, rot=2)
    elif t < T['F']:   # ya lo habían hecho
        img, d = mundo(1.0); cohete(d, 640, 780, h=520)
        caja(img, 'NO ERA LA PRIMERA', 140, FB[80], bg=AMARILLO, rot=-2)
        caja(img, '4ª CAPTURA DE UN PROPULSOR', 1030, FB[54], fg=(255, 255, 255), bg=TINTA, rot=1.5)
    elif t < T['H']:   # la nave en órbita
        u = (t - T['F']) / (T['H'] - T['F']); img, d = mundo(1.0)
        d.ellipse([680, 600, 900, 820], fill=(120, 170, 255), outline=NEGRO, width=6)
        a = u * 2 * math.pi * 3; sx, sy = 790 + 210 * math.cos(a), 710 + 190 * math.sin(a); cohete(d, sx, sy, h=90, w=26, nave=True)
        d.ellipse([580, 520, 1000, 900], outline=TINTA, width=3)
        if t < T['G']: caja(img, '22,5 HORAS', 140, FB[110], bg=AMARILLO, rot=-2)
        else:
            caja(img, '24 SATÉLITES', 140, FB[110], bg=AMARILLO, rot=-2)
            k = (t - T['G']) / 2.0
            for i in range(24):
                ang = i / 24 * 2 * math.pi; r = 30 + 120 * min(1, k)
                d.rectangle([sx + r * math.cos(ang) - 7, sy + r * math.sin(ang) * 0.6 - 7, sx + r * math.cos(ang) + 7, sy + r * math.sin(ang) * 0.6 + 7], fill=NEGRO)
    elif t < T['J']:   # martes: vuelve y la atrapan
        u = (t - T['H']) / (T['J'] - T['H']); img, d = mundo(ease((u - 0.5) / 0.25))
        y = 100 + 380 * ease(u / 0.55); cohete(d, 640, y + 260, h=480, nave=True)
        if u < 0.55: llama(d, 640, y + 500, t)
        caja(img, 'MARTES', 140, FB[80], bg=AMARILLO, rot=-2)
        if t >= T['I']:
            caja(img, '¡TAMBIÉN!', 1030, FK[118], fg=(255, 255, 255), bg=VERDE, rot=2); circulo(d, 560, 740, 300, 330, (t - T['I']) / 1.0, VERDE)
    elif t < T['L']:   # vuelo 15 vs vuelo 16
        img = papel(); d = ImageDraw.Draw(img); d.line([(0, 1250), (W, 1250)], fill=NEGRO, width=6)
        caja(img, 'VUELO 15', 180, FB[80], bg=AMARILLO, rot=-2)
        caja(img, 'NAVE: SÍ · PROPULSOR: NO', 320, FB[64], fg=(255, 255, 255), bg=CORAL, rot=1)
        if t >= T['K']:
            caja(img, 'VUELO 16', 620, FB[80], bg=AMARILLO, rot=-2)
            caja(img, 'NAVE: SÍ · PROPULSOR: SÍ', 760, FB[64], fg=(255, 255, 255), bg=VERDE, rot=1)
            circulo(d, 540, 840, 470, 190, (t - T['K']) / 1.0, VERDE)
    elif t < T['M']:
        img, d = mundo(1.0); cohete(d, 640, 780, h=520); cohete(d, 640, 380, h=200, nave=True)
        caja(img, 'LO QUE VUELVE', 140, FB[96], bg=AMARILLO, rot=-2)
        caja(img, 'SE PUEDE REUTILIZAR', 1030, FB[80], fg=(255, 255, 255), bg=TINTA, rot=2)
    else:
        img = papel(); d = ImageDraw.Draw(img)
        caja(img, 'LA HISTORIA ENTERA', 560, FB[80], bg=AMARILLO, rot=-2)
        caja(img, 'en Jager Explica', 720, FC[84], fg=TINTA, bg=(255, 255, 255), rot=2)
        caja(img, 'SUSCRÍBETE', 900, FB[96], fg=(255, 255, 255), bg=CORAL, rot=-1)
    d = ImageDraw.Draw(img)
    d.text((W - 400, H - 120), 'esquema / ilustrativo', font=FC[50], fill=(255, 255, 255), stroke_width=3, stroke_fill=NEGRO)
    karaoke(img, t)
    return img.convert('RGB')
def portada_r():
    img, d = mundo(1.0); cohete(d, 640, 680, h=480, nave=True)
    caja(img, 'ATRAPARON', 380, FB[130], fg=(255, 255, 255), bg=CORAL, rot=-3)
    caja(img, 'LA NAVE', 560, FB[130], fg=(255, 255, 255), bg=CORAL, rot=2)
    img.convert('RGB').save(os.path.join(VID, 'VERTICAL', 'portada_vertical_atraparon_la_nave.jpg'), quality=92)
def render_r():
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', os.path.join(VID, 'AUDIO', 'resultado.mp3'), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '128k', '-af', 'apad', '-t', str(DUR), '-movflags', '+faststart',
                          os.path.join(SAL, 'starship16_vertical_resultado.mp4')], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'prueba':
        for s in sys.argv[2:]: frame(float(s)).save(os.path.join(SAL, f'r_{s}.jpg'), quality=80)
    else:
        portada_r(); render_r(); print('listo', round(DUR, 1))
