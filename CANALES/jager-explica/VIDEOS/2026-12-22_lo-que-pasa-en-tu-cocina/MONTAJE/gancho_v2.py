"""COCINA · gancho 0–15,7 s rehecho con el motor «cuaderno 2.0» (0 créditos): grano con manómetro y termómetro que cuentan,
vapor dentro, reventón con partículas con física real, la espuma crece ×20–×50, lista de 7 que se dibuja y círculo en la 4ª."""
import os, sys, json, math, subprocess, random
sys.path.insert(0, '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim')
from cuaderno import *
from PIL import Image, ImageDraw
VID = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SAL = os.path.join(VID, 'MONTAJE', 'SALIDA')
W, H, FPS, DUR = 1920, 1080, 25, 15.9
PAL = [[w.replace('Jagger', 'Jager'), s, e] for w, s, e in json.load(open(os.path.join(VID, 'AUDIO', 'palabras_whisper.json')))['1'] if e <= DUR]
T_REV = 3.9   # reventón
cascara = Particulas(26, 600, 480, 500, 1300, g=2200, k=0.6, semilla=4, vida=3.5, tam=(10, 26), colores=((214, 150, 50), (190, 110, 30), (240, 190, 80)))
vapor = Particulas(40, 600, 480, 200, 700, g=-300, k=1.2, semilla=9, ang=(40, 140), vida=3.0, tam=(6, 14), colores=((235, 240, 250), (210, 220, 235)))
rnd = random.Random(2); BOLAS = [(rnd.uniform(-1, 1), rnd.uniform(-0.8, 0.8), rnd.uniform(0.45, 0.8)) for _ in range(16)]
ITEMS = ['Palomitas', 'Picante', 'Cebolla', 'Pan', 'Hielo', 'Sal', 'Cava']
def grano(d, cx, cy, s, t):
    d.ellipse((cx - 130 * s, cy - 170 * s, cx + 130 * s, cy + 170 * s), fill=(236, 170, 40), outline=NEGRO, width=8)
    d.polygon([(cx - 60 * s, cy + 150 * s), (cx, cy + 230 * s), (cx + 60 * s, cy + 150 * s)], fill=(200, 140, 30), outline=NEGRO)
    agit = 2 + 14 * min(1, t / 3.0)
    r = random.Random(int(t * 25))
    for i in range(14):   # gotas de agua que se agitan cada vez más
        a = i * 0.9; x = cx + 70 * s * math.cos(a * 1.7) + r.uniform(-agit, agit); y = cy + 100 * s * math.sin(a * 1.3) + r.uniform(-agit, agit)
        d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=(90, 160, 255), outline=NEGRO, width=2)
def espuma(d, cx, cy, k):
    R = 40 + 150 * k
    for bx, by, br in BOLAS: d.ellipse((cx + bx * R - br * R, cy + by * R - br * R, cx + bx * R + br * R, cy + by * R + br * R), fill=(255, 250, 230), outline=NEGRO, width=5)
def frame(t):
    img = papel(W, H); d = ImageDraw.Draw(img)
    if t < 8.0:
        atm = 1 + 8 * ease_io(t / (T_REV - 0.2)) if t < T_REV else 9.0
        temp = 20 + 160 * ease_io(t / (T_REV - 0.2)) if t < T_REV else 180
        manometro(d, 1500, 330, 170, atm, 10, 'atm', FB(40), FB(30))
        contador(img, atm, '{:.0f} atm', 1500, 520, FB(96), col=CORAL if atm >= 8.5 else TINTA)
        termometro(d, 1130, 170, 420, temp, 0, 200); contador(img, temp, '{:.0f} °C', 1130, 690, FB(80), col=CORAL if temp >= 170 else TINTA)
        if t < T_REV:
            sacude = 10 * max(0, (t - 2.6)) * math.sin(t * 60)
            grano(d, 600 + sacude, 480, 1.0, t)
            if t > 2.9:
                for i in range(int((t - 2.9) * 8)):   # grietas que se dibujan
                    a = i * 1.3; trazo(d, [(600 + 60 * math.cos(a), 480 + 80 * math.sin(a)), (600 + 125 * math.cos(a + 0.2), 480 + 165 * math.sin(a + 0.2))], 1, NEGRO, 5)
        else:
            u = t - T_REV; k = ease(u / 1.6)
            espuma(d, 600, 480, k); cascara.dibujar(d, u, suelo=1000); vapor.dibujar(d, u)
            if u < 0.25: d.ellipse((600 - 400 * u / 0.25, 480 - 400 * u / 0.25, 600 + 400 * u / 0.25, 480 + 400 * u / 0.25), outline=AMARILLO, width=18)
            esc = 1 + 49 * ease(u / 1.6); contador(img, esc, '×{:.0f}', 600, 760, FB(110), col=CORAL)
        if 0.3 < t < 3.2: pill(img, 'ESTE GRANO', 600, 70, FB(70), AMARILLO, rot=-2)
        if t > 2.7: pill(img, '9 ATMÓSFERAS', 600, 60, FB(96), CORAL, BLANCO, rot=-2, escala=min(1.0, 0.6 + (t - 2.7) * 2))
    else:
        u = t - 8.0
        pill(img, '7 COSAS DE TU COCINA', W / 2, 40, FB(80), AMARILLO, rot=-1.5)
        for i, it in enumerate(ITEMS):
            ti = i * 0.55; x0, y0 = 520, 210 + i * 108
            if u > ti:
                p = ease((u - ti) / 0.35)
                trazo(d, [(x0, y0 + 50), (x0 + 22, y0 + 78), (x0 + 62, y0 + 20)], p, VERDE if i != 3 else CORAL, 10)
                d.text((x0 + 100, y0 + 4), f'{i + 1}. {it}', font=FC(88), fill=TINTA)
        if t > 13.0:
            circulo_mano(d, 760, 210 + 3 * 108 + 55, 260, 70, ease((t - 13.0) / 0.7))
            pill(img, 'LO HACES MAL', 1400, 520, FB(84), CORAL, BLANCO, rot=4, escala=min(1.0, 0.5 + (t - 13.3) * 2))
    subt_karaoke(img, PAL, t, 960, W)
    return img.convert('RGB')
def render():
    os.makedirs(SAL, exist_ok=True); a = os.path.join(SAL, 'gancho_audio.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(VID, 'AUDIO', 'voz_1.mp3'), '-t', str(DUR), '-af', f'afade=t=out:st={DUR - 0.3}:d=0.3', a], check=True)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', a,
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart',
                          os.path.join(SAL, 'cocina_gancho_DESPUES_v2.mp4')], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); os.remove(a)
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'prueba':
        for s in sys.argv[2:]: frame(float(s)).save(os.path.join(SAL, f'g_{s}.jpg'), quality=80)
    else: render(); print('listo')
