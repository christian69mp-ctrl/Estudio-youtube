"""Mapa en relieve 3D (vista oblicua) del mar Muerto y Moab con elevación real.
Datos: Terrain Tiles (AWS/Mapzen, «Terrarium»; SRTM y otras fuentes abiertas). Sin trazados añadidos: el cañón del Mujib es el del propio relieve.
uso: python3 relieve.py ESCENA DUR SALIDA.mp4    (ESCENA: mujib | qumran | dibon)"""
import sys, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import mapas as MP
S = '/tmp/claude-0/s/239389360154/scratchpad'; D = f'{S}/shap/dem'
W, H, FPS = 1920, 1080, 30
FT = f'{S}/fonts/Cinzel.ttf'; FS = f'{S}/fonts/CormorantGaramond.ttf'
TINTA = (64, 36, 14); ROJO = (150, 28, 20)
Z = 11; X0, Y0, _ = map(int, open(f'{D}/dem_z11.txt').read().split()); HM = np.load(f'{D}/dem_z11.npy')
def px(lon, lat):
    r = math.radians(lat); x = (lon + 180) / 360 * 2 ** Z; y = (1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * 2 ** Z
    return (x - X0) * 256 + MARGEN, (y - Y0) * 256 + MARGEN
MARGEN = 900
def textura():
    h = HM.copy(); hy, hx = np.gradient(h); az, alt = math.radians(315), math.radians(35)
    sl = np.arctan(np.hypot(hx, hy) / 45.0); asp = np.arctan2(-hx, hy)
    sh = np.clip(np.sin(alt) * np.cos(sl) + np.cos(alt) * np.sin(sl) * np.cos(az - asp), 0, 1)
    t = np.clip((h + 400) / 1500, 0, 1)[..., None]
    baja, alta = np.array([214, 190, 140]), np.array([170, 128, 84])
    col = baja * (1 - t) + alta * t
    col = col * (0.45 + 0.75 * sh[..., None])
    agua = (h < -395)
    col[agua] = np.array([118, 134, 136]) * (0.95 + 0.05 * sh[agua][..., None])
    im = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    return np.asarray(im), np.where(agua, -395, h)
TEX, ALT = textura(); TEX = np.pad(TEX, ((MARGEN, MARGEN), (MARGEN, MARGEN), (0, 0)), mode='edge'); ALT = np.pad(ALT, MARGEN, mode='edge'); TEXI = Image.fromarray(TEX); ALTI = Image.fromarray(ALT.astype(np.float32), 'F')
ESC = {   # claves (u, lon, lat, ancho en grados, inclinación), lugares (lon, lat, nombre, sub, aparece_en_u)
    'mujib': ([(0, 35.30, 31.72, 1.05, 0.5), (1, 35.62, 31.47, 0.55, 0.62)],
              [(35.21, 31.78, 'Jerusalén', '', 0.0), (35.50, 31.52, 'MAR MUERTO', '', 0.1), (35.62, 31.465, 'Wadi Mujib', 'el Arnón de la Biblia', 0.35),
               (35.776, 31.50, 'Dibón', '', 0.6)]),
    'qumran': ([(0, 35.40, 31.62, 0.75, 0.6), (1, 35.46, 31.74, 0.35, 0.75)],
               [(35.21, 31.78, 'Jerusalén', '', 0.0), (35.459, 31.741, 'Qumrán', 'las cuevas de los manuscritos', 0.3), (35.52, 31.62, 'MAR MUERTO', '', 0.15)]),
    'dibon': ([(0, 35.45, 31.62, 0.9, 0.55), (1, 35.74, 31.50, 0.45, 0.72)],
              [(35.50, 31.50, 'MAR MUERTO', '', 0.0), (35.776, 31.50, 'Dibón', 'donde apareció la estela, 1868', 0.4)]),
}
def frame(cam, lug, u):
    lon, lat, ancho, tilt = cam
    cx, cy = px(lon, lat); x_a, _ = px(lon - ancho / 2, lat); x_b, _ = px(lon + ancho / 2, lat); w = x_b - x_a; h = w * H / W / tilt
    gx, gy = W, 1500
    xs = np.linspace(cx - w / 2, cx + w / 2, gx); ys = np.linspace(cy - h * 0.62, cy + h * 0.38, gy)
    caja = (cx - w / 2, cy - h * 0.62, cx + w / 2, cy + h * 0.38)
    col = np.asarray(TEXI.resize((gx, gy), Image.BILINEAR, box=caja)); alt = np.asarray(ALTI.resize((gx, gy), Image.BILINEAR, box=caja))
    k = W / w; exag = 2.6 * k * (256 * 2 ** Z / 40075016.0) * 1.0 / math.cos(math.radians(lat))   # px por metro × exageración vertical
    sx = ((xs - cx) * k + W / 2)[None, :].repeat(gy, 0)
    sy = (((ys - cy) * k * tilt) + H * 0.58)[:, None] - alt * exag * 0.35
    out = np.zeros((H, W, 3), np.uint8); out[:] = (232, 214, 176)
    sxi = np.clip(sx.astype(int), 0, W - 1); syi = sy.astype(int)
    for dy in (0, 1, 2, 3):
        v = (syi + dy >= 0) & (syi + dy < H)
        out[(syi + dy)[v], sxi[v]] = col[v]
    im = Image.fromarray(out)
    fog = Image.new('L', (W, H), 0); ImageDraw.Draw(fog).rectangle((0, 0, W, int(H * 0.3)), fill=150); fog = fog.filter(ImageFilter.GaussianBlur(160))
    im = Image.composite(Image.new('RGB', (W, H), (236, 224, 196)), im, fog)
    d = ImageDraw.Draw(im, 'RGBA'); fp = ImageFont.truetype(FT, 58); fs = ImageFont.truetype(FS, 46)
    for lo, la, nom, sub, ta in lug:
        a = max(0.0, min(1.0, (u - ta) / 0.12))
        if a <= 0: continue
        X, Y = px(lo, la); hh = float(ALT[int(min(max(Y, 0), ALT.shape[0] - 1)), int(min(max(X, 0), ALT.shape[1] - 1))])
        x = (X - cx) * k + W / 2; y = (Y - cy) * k * tilt + H * 0.58 - hh * exag * 0.35
        if not (-200 < x < W + 200 and -100 < y < H + 100): continue
        if nom.isupper(): d.text((x, y), nom, font=ImageFont.truetype(FS, 44), fill=(60, 70, 76, int(220 * a)), anchor='mm'); continue
        d.line((x, y, x, y - 70), fill=TINTA + (int(230 * a),), width=3); d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=ROJO + (int(255 * a),))
        d.text((x + 12, y - 92), nom, font=fp, fill=TINTA + (int(255 * a),), stroke_width=3, stroke_fill=(240, 226, 196, int(220 * a)))
        if sub: d.text((x + 14, y - 40), sub, font=fs, fill=(96, 44, 22, int(255 * a)), stroke_width=2, stroke_fill=(240, 226, 196, int(200 * a)))
    d.text((W - 30, H - 24), 'relieve: Terrain Tiles (SRTM) · exageración vertical', font=ImageFont.truetype(FS, 28), fill=(90, 60, 30, 170), anchor='rb')
    return im
def interp(keys, u):
    for a, b in zip(keys[:-1], keys[1:]):
        if u <= b[0]:
            k = (u - a[0]) / (b[0] - a[0]); k = k * k * (3 - 2 * k)
            return tuple(a[i] + (b[i] - a[i]) * k if i != 3 else math.exp(math.log(a[i]) + (math.log(b[i]) - math.log(a[i])) * k) for i in range(1, 5))
    return keys[-1][1:]
def render(nombre, dur, sal):
    keys, lug = ESC[nombre]; n = int(round(dur * FPS))
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', sal], stdin=subprocess.PIPE)
    for i in range(n):
        u = i / max(1, n - 1); ff.stdin.write(np.asarray(frame(interp(keys, u), lug, u)).tobytes())
    ff.stdin.close(); ff.wait()
if __name__ == '__main__':
    if sys.argv[1] == 'prueba':
        for e in ESC: frame(interp(ESC[e][0], 0.9), ESC[e][1], 0.9).save(f'{S}/shap/prueba/relieve_{e}.jpg', quality=85)
    else: render(sys.argv[1], float(sys.argv[2]), sys.argv[3])
