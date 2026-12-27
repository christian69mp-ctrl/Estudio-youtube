"""Planos de la puerta para el montaje completo (DOC4 v2): D2 largo, D2b, D4 (despiece), D5, D5c, D6, D7 (interruptor), D8a, D8b.
Mismo motor que la puerta v2 aprobada (grafico_puerta.py: cámara look-at, luz aditiva del LED, profundidad de campo).
Se renderiza a 15 fps (movimientos lentos); el compositor repite cada fotograma. Salida: scratchpad/escena/puerta_anim/<plano>/f_00000.jpg
Uso: python3 puerta_v2.py [plano ...]
"""
import sys, os, math
sys.path.insert(0, '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/montaje')
from multiprocessing import Pool
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import grafico_puerta as G
cv2.setNumThreads(1)
G.K = 1; G.WW, G.HH = G.W, G.H   # render directo a 1920x1080 (4 veces más rápido; mismo aspecto)

OUT = '/tmp/claude-0/s/681878284490/scratchpad/escena/puerta_anim'
FPS = 15
AMB, CY, VERDE = (255, 176, 0), (63, 208, 255), (60, 255, 120)
FB = '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/BarlowCondensed-Bold.ttf'


def lerp(a, b, k): return [a[i] + (b[i] - a[i]) * k for i in range(len(a))]
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)


TOMAS = {
    # D2 largo: teclado en 3/4, cinco pulsaciones (código normal)
    'D2': dict(dur=5.0, cam=((-1.1, 1.3, 1.3), (-1.02, 1.28, 1.1)), obj=((-0.27, 1.17, 0.02), (-0.265, 1.17, 0.02)), foc=(3600, 4000), teclas=[1, 4, 7, 10, 2], foco=(-0.27, 1.17, 0.04)),
    # D2b: otro encuadre del teclado, desde abajo y a la derecha, LED apagado (clímax)
    'D2b': dict(dur=3.8, cam=((0.4, 0.9, 1.4), (0.25, 0.95, 1.2)), obj=((-0.27, 1.17, 0.02), (-0.27, 1.17, 0.02)), foc=(2600, 2800), gan=0.0, foco=(-0.27, 1.17, 0.04)),
    # D5: LED ámbar que se enciende y anillo de espera que aparece (código de emergencia explicado)
    'D5': dict(dur=7.6, cam=((-0.2, 1.2, 3.2), (-0.4, 1.2, 2.4)), obj=((0.1, 1.1, 0), (-0.1, 1.15, 0)), foc=(1500, 1600), rgb=AMB, gan_rampa=True, anillo=(0.0, 0.35), foco=(-0.2, 1.17, 0)),
    # D5c: el comandante marca el código de emergencia a las 10:41:52: el anillo corre
    'D5c': dict(dur=6.5, cam=((-1.4, 1.25, 1.9), (-1.2, 1.22, 1.5)), obj=((-0.2, 1.15, 0), (-0.22, 1.16, 0)), foc=(2000, 2300), rgb=AMB, anillo=(0.0, 0.8), teclas=[3, 6, 9, 0], foco=(-0.27, 1.17, 0.04)),
    # D6: la puerta se entreabre desde dentro; rendija de luz, LED verde
    'D6': dict(dur=5.4, cam=((1.6, 1.2, 2.9), (1.35, 1.18, 2.4)), obj=((0.5, 1.0, 0), (0.6, 1.0, 0)), foc=(1300, 1350), rgb=VERDE, apertura=(0.0, 0.8), foco=(0.8, 1.0, 0)),
    # D8a/D8b: eco del gancho, mismo encuadre que D1, LED apagado
    'D8a': dict(dur=3.5, cam=((-1.35, 1.3, 2.7), (-1.2, 1.28, 2.3)), obj=((0.5, 1.0, 0), (0.3, 1.05, 0)), foc=(1350, 1350), gan=0.0),
    'D8b': dict(dur=5.4, cam=((-1.35, 1.3, 2.7), (-0.95, 1.25, 1.55)), obj=((0.5, 1.0, 0), (-0.05, 1.15, 0)), foc=(1350, 1350), gan=0.0),
}


def frame_puerta(arg):
    nombre, i = arg; T = TOMAS[nombre]; n = int(round(T['dur'] * FPS)); u = ease(i / max(1, n - 1)); t = i / FPS
    G.FOCO = T.get('foco', (0.35, 1.2, 0))
    G.poner_camara(lerp(T['cam'][0], T['cam'][1], u), lerp(T['obj'][0], T['obj'][1], u), T['foc'][0] + (T['foc'][1] - T['foc'][0]) * u)
    gan = T.get('gan', 1.0 + 0.1 * math.sin(t * 5))
    if T.get('gan_rampa'):
        gan = 1.1 * ease(min(1, t / 1.2))
    tecla = None
    if T.get('teclas'):
        k = int((t - 0.3) / 0.45) if t > 0.3 else -1
        tecla = T['teclas'][k] if 0 <= k < len(T['teclas']) else None
    an = None
    if 'anillo' in T:
        a0, a1 = T['anillo']; an = a0 + (a1 - a0) * (i / max(1, n - 1))
    ap = 0.0
    if 'apertura' in T:
        a0, a1 = T['apertura']; ap = a0 + (a1 - a0) * ease(max(0, (i / max(1, n - 1) - 0.15) / 0.85))
    G.main(os.path.join(OUT, nombre, f'f_{i:05d}.jpg'), textos=False, led_rgb=T.get('rgb'), led_gan=gan, tecla=tecla, anillo=an, apertura=ap)


# ----------------------------------------------------------------- D4: despiece del blindaje (3 capas que se separan)
def frame_d4(i, n=int(round(11.0 * FPS))):
    u = ease(i / max(1, n - 1)); t = i / FPS
    G.poner_camara(lerp((-2.5, 1.45, 2.6), (-2.0, 1.3, 2.0), u), (0.35, 1.0, -0.4), 1250)
    K = G.K; WW, HH = G.WW, G.HH
    yy, xx = np.mgrid[0:HH, 0:WW]
    d = np.sqrt(((xx - WW * 0.5) / WW) ** 2 + ((yy - HH * 0.5) / HH) ** 2)
    base = np.zeros((HH, WW, 3), np.float32)
    for c in range(3):
        base[..., c] = G.NOCHE[c] * (1.35 - 1.1 * d)
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA')
    sep = 0.42 * ease(max(0, (i / max(1, n - 1) - 0.2) / 0.6))   # las capas se separan a partir del 20 % del plano
    capas = [('ACERO', (150, 160, 172), (96, 104, 114), 0.0, 0.03),
             ('NÚCLEO COMPUESTO', (86, 108, 74), (52, 68, 44), -0.03, -0.11),
             ('ACERO', (150, 160, 172), (96, 104, 114), -0.11, -0.14)]
    dr = ImageDraw.Draw(img)
    etiquetas = []
    for k_, (nom, c0, c1, z0, z1) in reversed(list(enumerate(capas))):
        dz = -sep * k_
        z0_, z1_ = z0 + dz, z1 + dz
        x0, x1, y0, y1 = 0.05, 0.85, 0.05, 1.95
        frente = [(x0, y0, z0_), (x1, y0, z0_), (x1, y1, z0_), (x0, y1, z0_)]
        canto = [(x0, y0, z0_), (x0, y0, z1_), (x0, y1, z1_), (x0, y1, z0_)]
        arriba = [(x0, y1, z0_), (x1, y1, z0_), (x1, y1, z1_), (x0, y1, z1_)]
        G.degradado_poli(img, canto, c1, tuple(int(v * 0.6) for v in c1)); dr = ImageDraw.Draw(img)
        G.poli(dr, arriba, fill=(*c0, 255))
        G.degradado_poli(img, frente, c0, c1, eje=0); dr = ImageDraw.Draw(img)
        if k_ == 1:
            for yv in np.arange(0.1, 1.9, 0.07):
                G.linea(dr, [(x0 + 0.02, yv, z0_ + 0.001), (x1 - 0.02, yv + 0.05, z0_ + 0.001)], (40, 55, 35, 255), 2 * K)
        G.linea(dr, [frente[0], frente[1], frente[2], frente[3], frente[0]], (*CY, 200), 2 * K)
        etiquetas.append((nom, (x0, 1.65 - 0.5 * k_, (z0_ + z1_) / 2), k_))
    a = np.asarray(img.convert('RGB')).astype(np.float32)
    a = a + cv2.GaussianBlur(a, (0, 0), 10 * K) * 0.15
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA'); dr = ImageDraw.Draw(img)
    al = int(255 * ease(max(0, (i / max(1, n - 1) - 0.45) / 0.2)))
    if al > 0:
        fo = ImageFont.truetype(FB, 46 * K)
        for nom, p3, k_ in etiquetas:
            ax, ay = G.proy(p3)
            wt = dr.textlength(nom, font=fo); tx, ty = ax - 90 * K - wt, ay - 20 * K
            dr.ellipse([ax - 6 * K, ay - 6 * K, ax + 6 * K, ay + 6 * K], fill=(*CY, al))
            dr.line([(ax, ay), (tx + wt + 12 * K, ty + 20 * K)], fill=(*CY, al), width=2 * K)
            dr.text((tx, ty), nom, font=fo, fill=(236, 244, 255, al))
        fo2 = ImageFont.truetype(FB, 38 * K)
        dr.text((90 * K, HH - 120 * K), 'Esquema ilustrativo · no a escala', font=fo2, fill=(200, 210, 220, int(al * 0.8)))
    im = img.convert('RGB').resize((G.W, G.H), Image.LANCZOS)
    im.save(os.path.join(OUT, 'D4', f'f_{i:05d}.jpg'), quality=92)


# ----------------------------------------------------------------- D7: interruptor de la puerta en el pedestal (UNLOCK · NORM · LOCK)
def frame_d7(i, n=int(round(12.0 * FPS))):
    u = ease(i / max(1, n - 1))
    G.poner_camara(lerp((-0.55, 0.62, 0.75), (-0.38, 0.55, 0.55), u), (0.0, 0.08, 0.0), 1500)
    K = G.K; WW, HH = G.WW, G.HH
    yy, xx = np.mgrid[0:HH, 0:WW]
    d = np.sqrt(((xx - WW * 0.5) / WW) ** 2 + ((yy - HH * 0.45) / HH) ** 2)
    base = np.zeros((HH, WW, 3), np.float32)
    for c in range(3):
        base[..., c] = (8, 14, 22)[c] * (1.4 - 1.1 * d)
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA')
    # panel del pedestal (placa con volumen) en el plano y = 0
    pw, pd_, ph = 0.22, 0.14, 0.02
    top = [(-pw, ph, -pd_), (pw, ph, -pd_), (pw, ph, pd_), (-pw, ph, pd_)]
    frontal = [(-pw, 0, pd_), (pw, 0, pd_), (pw, ph, pd_), (-pw, ph, pd_)]
    lat = [(-pw, 0, -pd_), (-pw, 0, pd_), (-pw, ph, pd_), (-pw, ph, -pd_)]
    G.degradado_poli(img, top, (46, 52, 60), (26, 30, 36)); dr = ImageDraw.Draw(img)
    G.poli(dr, frontal, fill=(16, 19, 24, 255)); G.poli(dr, lat, fill=(30, 34, 40, 255))
    # tornillos y rótulo
    for sx in (-pw + 0.02, pw - 0.02):
        for sz in (-pd_ + 0.02, pd_ - 0.02):
            cx_, cy_ = G.proy((sx, ph, sz)); dr.ellipse([cx_ - 6 * K, cy_ - 6 * K, cx_ + 6 * K, cy_ + 6 * K], fill=(90, 96, 104, 255))
    fo = ImageFont.truetype(FB, 42 * K); fo2 = ImageFont.truetype(FB, 38 * K)
    cx_, cy_ = G.proy((0, ph, -pd_ + 0.035)); t_ = 'COCKPIT DOOR'; w_ = dr.textlength(t_, font=fo); dr.text((cx_ - w_ / 2, cy_ - 14 * K), t_, font=fo, fill=(230, 235, 240, 255))
    pos = {'UNLOCK': -0.09, 'NORM': 0.0, 'LOCK': 0.09}
    k_lock = ease(max(0, (i / max(1, n - 1) - 0.3) / 0.15))   # la palanca pasa de NORM a LOCK
    for nom, x in pos.items():
        cx_, cy_ = G.proy((x, ph, 0.075)); w_ = dr.textlength(nom, font=fo2)
        col = (255, 176, 0, 255) if (nom == 'LOCK' and k_lock > 0.5) else (200, 208, 216, 255)
        dr.text((cx_ - w_ / 2, cy_ - 10 * K), nom, font=fo2, fill=col)
    # guarda del interruptor y palanca
    G.poli(dr, [(-0.12, ph, -0.02), (0.12, ph, -0.02), (0.12, ph + 0.012, -0.02), (-0.12, ph + 0.012, -0.02)], fill=(60, 66, 74, 255))
    xb = 0.0 + 0.09 * k_lock
    base_ = G.proy((0, ph, 0.02)); punta = G.proy((xb, ph + 0.06, 0.02))
    dr.line([base_, punta], fill=(200, 206, 214, 255), width=22 * K)
    dr.ellipse([base_[0] - 26 * K, base_[1] - 16 * K, base_[0] + 26 * K, base_[1] + 16 * K], fill=(70, 76, 84, 255))
    dr.ellipse([punta[0] - 14 * K, punta[1] - 14 * K, punta[0] + 14 * K, punta[1] + 14 * K], fill=(220, 226, 232, 255), outline=(*CY, 200), width=2 * K)
    a = np.asarray(img.convert('RGB')).astype(np.float32)
    borroso = cv2.GaussianBlur(a, (0, 0), 6 * K)
    px, py = G.proy((0, ph, 0.02))
    m = np.clip((np.sqrt((xx - px) ** 2 + (yy - py) ** 2) - 520 * K) / (600 * K), 0, 1)[..., None]
    a = a * (1 - m) + borroso * m + cv2.GaussianBlur(a, (0, 0), 12 * K) * 0.15
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((G.W, G.H), Image.LANCZOS)
    im.save(os.path.join(OUT, 'D7', f'f_{i:05d}.jpg'), quality=92)


def tarea(arg):
    nombre, i = arg
    if nombre == 'D4':
        frame_d4(i)
    elif nombre == 'D7':
        frame_d7(i)
    else:
        frame_puerta(arg)


if __name__ == '__main__':
    pedidos = sys.argv[1:] or list(TOMAS) + ['D4', 'D7']
    tareas = []
    for nombre in pedidos:
        os.makedirs(os.path.join(OUT, nombre), exist_ok=True)
        dur = TOMAS[nombre]['dur'] if nombre in TOMAS else (11.0 if nombre == 'D4' else 12.0)
        tareas += [(nombre, i) for i in range(int(round(dur * FPS)))]
    with Pool(4) as p:
        p.map(tarea, tareas, chunksize=2)
    print('ok', len(tareas))
