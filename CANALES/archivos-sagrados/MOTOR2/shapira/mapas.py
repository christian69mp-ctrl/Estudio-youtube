"""Mapas propios del piloto (estilo pergamino del canal, sin material de terceros).
Costa: Natural Earth 1:10 m (dominio público), en datos/natural_earth_10m.npz. Nilo: polilínea propia aproximada a partir de coordenadas de ciudades del valle.
Zoom continuo Egipto → Menfis → Saqqara. Ubicaciones aproximadas rotuladas como tales.
uso: python3 mapas.py NOMBRE DUR SALIDA.mp4     (NOMBRE: saqqara_zoom | menfis | piramides | egipto_kv5)"""
import sys, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

S = '/tmp/claude-0/s/239389360154/scratchpad'
NE = '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/montaje/datos/natural_earth_10m.npz'
FT = f'{S}/fonts/Cinzel.ttf'; FS = f'{S}/fonts/CormorantGaramond.ttf'
W, H, FPS = 1920, 1080, 30
TINTA = (64, 36, 14); ROJO = (138, 26, 18); AMB = (242, 196, 109)

# Nilo (lon, lat) de sur a norte, aproximado por ciudades del valle; delta en dos brazos
NILO = [(32.90, 24.09), (32.88, 24.97), (32.64, 25.70), (32.72, 26.16), (32.25, 26.56), (31.70, 26.90), (31.18, 27.18), (30.83, 27.75),
        (30.75, 28.10), (30.76, 28.50), (31.10, 29.07), (31.25, 29.50), (31.25, 29.85), (31.23, 30.06), (31.18, 30.20)]
ROSETA = [(31.18, 30.20), (30.95, 30.60), (30.75, 30.95), (30.58, 31.25), (30.40, 31.45)]
DAMIETA = [(31.18, 30.20), (31.30, 30.60), (31.45, 30.95), (31.70, 31.25), (31.82, 31.45)]


class Mapa:
    def __init__(self, bbox, ancho=3840):
        self.lo0, self.lo1, self.la0, self.la1 = bbox
        lat_c = math.radians((self.la0 + self.la1) / 2)
        asp = (self.lo1 - self.lo0) * math.cos(lat_c) / (self.la1 - self.la0)
        self.MW = ancho; self.MH = int(ancho / asp)
        sz = (self.MW, self.MH)
        rng = np.random.default_rng(3)
        n = rng.random((self.MH // 8, self.MW // 8)); n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize(sz, Image.BICUBIC)).astype(np.float32) / 255
        mar = np.stack([200 + 14 * n, 178 + 12 * n, 132 + 10 * n], -1)
        tierra = np.stack([226 + 12 * n, 206 + 10 * n, 160 + 8 * n], -1)
        m = Image.new('L', sz, 0); dm = ImageDraw.Draw(m)
        d = np.load(NE, allow_pickle=True)
        for key in ('land', 'islas'):
            pts, idx = d[key + '_pts'], d[key + '_idx']
            for a, b in zip(idx[:-1], idx[1:]):
                r = pts[a:b]
                if r[:, 0].max() < self.lo0 - 3 or r[:, 0].min() > self.lo1 + 3 or r[:, 1].max() < self.la0 - 3 or r[:, 1].min() > self.la1 + 3: continue
                dm.polygon([self.P(x, y) for x, y in r], fill=255)
        mk = np.asarray(m).astype(np.float32)[..., None] / 255
        base = mar * (1 - mk) + tierra * mk
        im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
        borde = m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(3))
        im.paste(TINTA, (0, 0), borde.point(lambda v: 200 if v > 40 else 0))
        dr = ImageDraw.Draw(im)
        # retícula de grados
        for lon in range(int(self.lo0) - 1, int(self.lo1) + 2):
            x, _ = self.P(lon, self.la0); dr.line((x, 0, x, self.MH), fill=(170, 140, 96), width=2)
        for lat in range(int(self.la0) - 1, int(self.la1) + 2):
            _, y = self.P(self.lo0, lat); dr.line((0, y, self.MW, y), fill=(170, 140, 96), width=2)
        # Nilo y franja fértil
        verde = Image.new('L', sz, 0); dv = ImageDraw.Draw(verde)
        for lin in (NILO, ROSETA, DAMIETA):
            dv.line([self.P(*p) for p in lin], fill=255, width=max(6, int(self.MW / 160)))
        verde = verde.filter(ImageFilter.GaussianBlur(self.MW / 300))
        im.paste((150, 160, 104), (0, 0), verde.point(lambda v: int(v * 0.55)))
        for lin in (NILO, ROSETA, DAMIETA):
            dr.line([self.P(*p) for p in lin], fill=(58, 92, 112), width=max(3, int(self.MW / 600)))
        self.base = ImageEnhance.Contrast(im).enhance(1.04)
        v = Image.new('L', sz, 0); ImageDraw.Draw(v).ellipse((-self.MW * 0.15, -self.MH * 0.15, self.MW * 1.15, self.MH * 1.15), fill=255)
        self.vig = v.filter(ImageFilter.GaussianBlur(self.MW / 12))

    def P(self, lon, lat):
        return ((lon - self.lo0) / (self.lo1 - self.lo0) * self.MW, (self.la1 - lat) / (self.la1 - self.la0) * self.MH)

    def crop(self, lon, lat, ancho):
        cx, cy = self.P(lon, lat); cw = self.MW * ancho / (self.lo1 - self.lo0); ch = cw * H / W
        x0, y0 = min(max(0, cx - cw / 2), self.MW - cw), min(max(0, cy - ch / 2), self.MH - ch)
        out = self.base.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
        vg = self.vig.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
        return out, vg, (x0, y0, W / cw)


def frame(mapas, u, lugares, cam, etiquetas=()):
    """mapas: [(Mapa, ancho_min_en_grados)] de grueso a fino; se funden según el zoom. Rótulos en espacio de pantalla, a tamaño fijo."""
    lon, lat, ancho = cam(u)
    g = mapas[0][0]; out, vg, (x0, y0, sc) = g.crop(lon, lat, ancho)
    for fino, umbral in mapas[1:]:
        if ancho < umbral * 1.6 and ancho < (fino.lo1 - fino.lo0) * 0.9:
            k = max(0.0, min(1.0, (umbral * 1.6 - ancho) / (umbral * 0.8)))
            o2, _, _ = fino.crop(lon, lat, ancho); out = Image.blend(out, o2, k)
    out = Image.composite(out, Image.new('RGB', (W, H), (40, 26, 14)), vg.point(lambda v: int(90 + v * 0.65))).convert('RGBA')
    d = ImageDraw.Draw(out); scr = lambda lo, la: ((g.P(lo, la)[0] - x0) * sc, (g.P(lo, la)[1] - y0) * sc)
    for (x, y, txt, tam) in etiquetas:
        px, py = scr(x, y); d.text((px, py), txt, font=ImageFont.truetype(FS, tam), fill=(110, 84, 50, 190), anchor='mm')
    fp = ImageFont.truetype(FT, 50); fs = ImageFont.truetype(FS, 38)
    for lg in lugares:
        lo, la, nom, sub, ta = lg[:5]; dx, dy = (lg[5], lg[6]) if len(lg) > 6 else (0, 0); aprox = len(lg) > 7 and lg[7]
        a = max(0.0, min(1.0, (u - ta) / 0.12))
        if a <= 0: continue
        x, y = scr(lo, la)
        if aprox: d.ellipse((x - 34, y - 34, x + 34, y + 34), outline=ROJO + (int(230 * a),), width=4)
        else: d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=ROJO + (int(255 * a),), outline=TINTA + (int(255 * a),), width=3)
        tx, ty = x + 26 + dx, y - 34 + dy
        d.text((tx, ty), nom, font=fp, fill=TINTA + (int(255 * a),), stroke_width=3, stroke_fill=(240, 224, 190, int(200 * a)))
        if sub: d.text((tx + 2, ty + 54), sub, font=fs, fill=(96, 44, 22, int(255 * a)), stroke_width=2, stroke_fill=(240, 224, 190, int(160 * a)))
    return out.convert('RGB')


def interp(keys, u):
    """claves [(u, lon, lat, ancho)] con suavizado; el ancho se interpola en logaritmo (zoom natural)"""
    for (u0, a0, b0, w0), (u1, a1, b1, w1) in zip(keys[:-1], keys[1:]):
        if u <= u1:
            k = 0 if u1 == u0 else (u - u0) / (u1 - u0); k = k * k * (3 - 2 * k)
            return a0 + (a1 - a0) * k, b0 + (b1 - b0) * k, math.exp(math.log(w0) + (math.log(w1) - math.log(w0)) * k)
    return keys[-1][1:]


ESCENAS = {
    # (bbox del mapa base, claves de cámara, lugares, etiquetas)
    'saqqara_zoom': ((28.0, 35.5, 24.0, 32.2), [(0, 31.5, 28.2, 7.0), (0.55, 31.25, 29.86, 1.2), (1, 31.22, 29.86, 0.42)],
                     [(31.24, 30.05, 'El Cairo', 'hoy', 0.15, 0, -10), (31.255, 29.845, 'Menfis', '', 0.35, 10, 0),
                      (31.216, 29.871, 'Saqqara', '', 0.5, -260, -20), (31.215, 29.83, 'Saqqara Sur', 'zona aproximada', 0.72, -380, 40, True)],
                     [(30.0, 31.75, 'MAR MEDITERRÁNEO', 70), (33.8, 27.0, 'MAR ROJO', 60), (29.6, 26.5, 'DESIERTO OCCIDENTAL', 56)]),
    'serapeo': ((28.0, 35.5, 24.0, 32.2), [(0, 31.235, 29.87, 0.30), (1, 31.215, 29.868, 0.14)],
                [(31.2165, 29.8713, 'Djoser', 'pirámide escalonada', 0.1, 10, -10), (31.2078, 29.8752, 'Serapeo', 'galerías de los Apis', 0.35, -330, -20),
                 (31.2153, 29.8686, 'Unas', '', 0.55, 20, 30), (31.215, 29.855, 'Saqqara Sur', 'zona aproximada', 0.75, 30, 20, True)], []),
    'menfis': ((28.0, 35.5, 24.0, 32.2), [(0, 31.4, 28.6, 5.5), (1, 31.25, 29.85, 1.0)],
               [(31.255, 29.845, 'Menfis', 'la capital antigua', 0.3, 10, 30), (31.216, 29.871, 'Saqqara', 'su necrópolis', 0.55, -300, -20)],
               [(30.0, 31.75, 'MAR MEDITERRÁNEO', 70)]),
    'piramides': ((28.0, 35.5, 24.0, 32.2), [(0, 31.2, 29.93, 0.55), (1, 31.2, 29.88, 0.38)],
                  [(31.134, 29.979, 'Guiza', 'Keops', 0.1, 0, 0), (31.216, 29.871, 'Djoser', '', 0.3, 10, -10),
                   (31.215, 29.866, 'Unas', '', 0.45, -150, 40), (31.203, 29.897, 'Abusir', 'Sahure', 0.6, -10, -10),
                   (31.219, 29.875, 'Userkaf', '', 0.75, 20, -50)], []),
    'egipto_kv5': ((28.0, 35.5, 24.0, 32.2), [(0, 31.3, 29.8, 1.4), (0.5, 32.0, 27.6, 6.5), (1, 32.6, 25.74, 1.6)],
                   [(31.216, 29.871, 'Saqqara', '', 0.05, -260, -20), (32.601, 25.740, 'Valle de los Reyes', 'KV5', 0.7, 20, 0)],
                   [(33.8, 27.0, 'MAR ROJO', 60)]),
}


def render(nombre, dur, sal):
    bbox, claves, lugares, etiquetas = ESCENAS[nombre]
    mapas = [(Mapa(bbox, ancho=5200), 99)]
    if min(c[3] for c in claves) < 1.2: mapas.append((Mapa((30.2, 32.3, 29.1, 30.6), ancho=6000), 0.7))
    if min(c[3] for c in claves) < 0.35: mapas.append((Mapa((31.10, 31.35, 29.78, 29.95), ancho=4600), 0.22))
    n = int(round(dur * FPS))
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', sal], stdin=subprocess.PIPE)
    for i in range(n):
        u = i / max(1, n - 1)
        ff.stdin.write(np.asarray(frame(mapas, u, lugares, lambda uu: interp(claves, uu), etiquetas)).tobytes())
    ff.stdin.close(); ff.wait()
    return sal


if __name__ == '__main__':
    render(sys.argv[1], float(sys.argv[2]), sys.argv[3])
