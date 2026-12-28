"""Mapas propios (Shapira; motor del piloto) (estilo pergamino del canal, sin material de terceros).
Costa: Natural Earth 1:10 m (dominio público), en datos/natural_earth_10m.npz. Nilo: polilínea propia aproximada a partir de coordenadas de ciudades del valle.
Zoom continuo Egipto → Menfis → Saqqara. Ubicaciones aproximadas rotuladas como tales.
uso: python3 mapas.py NOMBRE DUR SALIDA.mp4     (NOMBRE: ruta_shapira | mujib | europa | qumran | berlin)"""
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
# mar Muerto (contorno aproximado del siglo XIX, con la cuenca sur llena), Jordán y Wadi Mujib: polilíneas propias aproximadas
MAR_MUERTO = [(35.53, 31.78), (35.47, 31.74), (35.44, 31.64), (35.40, 31.50), (35.39, 31.40), (35.39, 31.28), (35.38, 31.16), (35.40, 31.06),
              (35.45, 31.03), (35.50, 31.07), (35.53, 31.16), (35.50, 31.22), (35.47, 31.27), (35.52, 31.30), (35.57, 31.30), (35.58, 31.42),
              (35.59, 31.55), (35.58, 31.68), (35.56, 31.76)]
JORDAN = [(35.60, 32.70), (35.57, 32.40), (35.55, 32.10), (35.56, 31.95), (35.55, 31.78)]
GALILEA = [(35.53, 32.88), (35.59, 32.86), (35.65, 32.80), (35.64, 32.73), (35.59, 32.70), (35.55, 32.75)]
def _suave(l, cerrado=False, n=3):
    for _ in range(n):
        q = []; m = len(l) if cerrado else len(l) - 1
        for i in range(m):
            a, b = l[i], l[(i + 1) % len(l)]; q += [(a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75)]
        l = q if cerrado else [l[0]] + q + [l[-1]]
    return l
MUJIB = [(35.575, 31.466), (35.64, 31.47), (35.72, 31.45), (35.80, 31.44), (35.90, 31.42), (36.02, 31.38)]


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
        for lago in (MAR_MUERTO, GALILEA): lago = _suave(lago, True); dm.polygon([self.P(x, y) for x, y in lago], fill=0)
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
        for lin in (NILO, ROSETA, DAMIETA, _suave(JORDAN), _suave(MUJIB)):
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
    # (bbox del mapa base, claves de cámara (u, lon, lat, ancho en grados), lugares, etiquetas, mapas finos [(bbox, ancho_px, umbral)])
    # lugares: (lon, lat, nombre, sub, aparece_en_u, dx, dy, aproximado)
    'ruta_shapira': ((18.0, 42.0, 28.0, 52.0), [(0, 26.6, 47.0, 13.0), (0.45, 28.0, 43.0, 16.0), (1, 34.0, 33.5, 12.0)],
                     [(26.58, 48.68, 'Kamenets-Podolski', 'nace en 1830', 0.05, 0, 0), (26.10, 44.43, 'Bucarest', 'se convierte al cristianismo', 0.4, 0, 0),
                      (35.21, 31.78, 'Jerusalén', 'su tienda', 0.8, -420, -20)],
                     [(33.0, 34.4, 'MAR MEDITERRÁNEO', 56), (34.0, 43.2, 'MAR NEGRO', 56), (35.0, 30.4, 'contornos aproximados', 34), (28.0, 50.5, 'IMPERIO RUSO', 52)], []),
    'mujib': ((33.0, 38.0, 29.8, 33.4), [(0, 35.25, 31.75, 2.2), (1, 35.62, 31.50, 0.95)],
              [(35.21, 31.78, 'Jerusalén', '', 0.05, -260, -20), (35.62, 31.46, 'Wadi Mujib', 'el río Arnón de la Biblia', 0.45, 20, 70),
               (35.75, 31.47, 'Cuevas', 'zona del supuesto hallazgo', 0.75, 30, -110, True)],
              [(35.49, 31.38, 'MAR MUERTO', 38)], [((34.9, 36.3, 31.0, 32.2), 5200, 0.9)]),
    'dibon': ((33.0, 38.0, 29.8, 33.4), [(0, 35.40, 31.70, 2.0), (1, 35.70, 31.52, 0.9)],
              [(35.21, 31.78, 'Jerusalén', '', 0.05, -260, -20), (35.776, 31.50, 'Dibón', 'hoy Dhiban (Jordania)', 0.45, 20, 40)],
              [(35.49, 31.38, 'MAR MUERTO', 38), (35.95, 31.75, 'MOAB', 44)], [((34.9, 36.3, 31.0, 32.2), 5200, 0.9)]),
    'europa_mesha': ((-8.0, 40.0, 28.5, 58.0), [(0, 20.0, 44.0, 34.0), (1, 25.0, 40.0, 30.0)],
                     [(2.35, 48.86, 'Francia', '', 0.1, 0, 0), (-0.13, 51.51, 'Gran Bretaña', '', 0.3, -330, -40), (13.40, 52.52, 'Alemania', '', 0.5, 0, 0),
                      (35.776, 31.50, 'Dibón', 'la estela', 0.7, -260, 30)],
                     [(18.0, 34.0, 'MAR MEDITERRÁNEO', 60)], []),
    'europa': ((-8.0, 40.0, 28.5, 58.0), [(0, 35.2, 31.8, 9.0), (0.45, 13.4, 52.5, 14.0), (1, 4.0, 51.8, 14.0)],
               [(35.21, 31.78, 'Jerusalén', '', 0.05, -260, -20), (13.40, 52.52, 'Berlín', '10 de julio de 1883', 0.4, 0, 0),
                (-0.13, 51.51, 'Londres', 'agosto de 1883', 0.8, -260, 20)],
               [(18.0, 34.0, 'MAR MEDITERRÁNEO', 60), (3.5, 55.5, 'MAR DEL NORTE', 52)], []),
    'qumran': ((33.0, 38.0, 29.8, 33.4), [(0, 35.40, 31.60, 1.6), (1, 35.46, 31.72, 0.55)],
               [(35.21, 31.78, 'Jerusalén', '', 0.05, -260, -20), (35.459, 31.741, 'Qumrán', 'las cuevas de los manuscritos', 0.4, -560, -30),
                (35.62, 31.46, 'Wadi Mujib', 'la historia de Shapira', 0.7, 20, 20)],
               [(35.50, 31.50, 'MAR MUERTO', 40)], [((34.9, 36.3, 31.0, 32.2), 5200, 0.9)]),
    'berlin': ((-8.0, 40.0, 28.5, 58.0), [(0, 20.0, 50.0, 26.0), (1, 13.4, 52.8, 9.0)],
               [(13.40, 52.52, 'Berlín', 'Biblioteca Estatal', 0.5, 0, 0), (13.06, 52.39, 'Potsdam', 'su universidad', 0.75, -330, 40)],
               [(3.5, 55.5, 'MAR DEL NORTE', 52), (18.5, 55.4, 'MAR BÁLTICO', 52)], [((5.0, 22.0, 47.0, 56.0), 5200, 4.0)]),
}


def render(nombre, dur, sal):
    bbox, claves, lugares, etiquetas, finos = ESCENAS[nombre]
    mapas = [(Mapa(bbox, ancho=5200), 99)] + [(Mapa(b, ancho=px), u) for b, px, u in finos]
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
