"""Utilidades comunes para verticales 9:16 (TikTok / Reels) hechos por código.

Solo herramientas neutras (escritor de vídeo, texto, curvas, mezcla). El estilo de cada marca va en su propio script
(D-ESTUDIO-020: ningún recurso visual de un canal se reutiliza en otro con el mismo aspecto).
"""
import os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FUENTES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fuentes')


def fuente(nombre, tam):
    ruta = os.path.join(FUENTES, nombre)
    if not os.path.exists(ruta):
        ruta = nombre
    return ImageFont.truetype(ruta, tam)


# ---------------------------------------------------------------- curvas
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def prog(t, t0, t1):
    return clamp((t - t0) / max(1e-6, t1 - t0))


def ease_out(x):
    return 1 - (1 - x) ** 3


def ease_in_out(x):
    return 3 * x * x - 2 * x * x * x


def back_out(x, s=1.70158):
    x -= 1
    return x * x * ((s + 1) * x + s) + 1


# ---------------------------------------------------------------- texto
def medir(txt, f):
    l, t, r, b = f.getbbox(txt)
    return r - l, b - t, l, t


def capa_texto(txt, f, relleno=(255, 255, 255), borde=0, color_borde=(0, 0, 0), sombra=0, gradiente=None):
    """Devuelve una imagen RGBA recortada con el texto. gradiente = [(r,g,b) arriba, (r,g,b) abajo]."""
    w, h, l, t = medir(txt, f)
    m = borde + sombra + 8
    im = Image.new('RGBA', (w + 2 * m, h + 2 * m), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pos = (m - l, m - t)
    if sombra:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((pos[0] + sombra // 2, pos[1] + sombra), txt, font=f, fill=(0, 0, 0, 170),
                                stroke_width=borde, stroke_fill=(0, 0, 0, 170))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(sombra / 2)))
        d = ImageDraw.Draw(im)
    if borde:
        d.text(pos, txt, font=f, fill=color_borde, stroke_width=borde, stroke_fill=color_borde)
    if gradiente:
        mask = Image.new('L', im.size, 0)
        ImageDraw.Draw(mask).text(pos, txt, font=f, fill=255)
        a = np.array(gradiente[0], float); b = np.array(gradiente[1], float)
        k = np.linspace(0, 1, im.size[1])[:, None]
        g = (a + (b - a) * k[..., None]).astype(np.uint8)
        g = np.repeat(g, im.size[0], axis=1)
        gi = Image.fromarray(g, 'RGB').convert('RGBA'); gi.putalpha(mask)
        im = Image.alpha_composite(im, gi)
    else:
        d.text(pos, txt, font=f, fill=relleno)
    return im


def pegar(base, capa, cx, cy, escala=1.0, alfa=1.0, rot=0.0):
    """Pega una capa RGBA centrada en (cx, cy)."""
    if escala <= 0.01 or alfa <= 0.01:
        return
    c = capa
    if abs(escala - 1) > 1e-3:
        c = c.resize((max(1, int(c.width * escala)), max(1, int(c.height * escala))), Image.LANCZOS)
    if rot:
        c = c.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alfa < 1:
        c = c.copy(); c.putalpha(c.getchannel('A').point(lambda v: int(v * alfa)))
    base.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))


# ---------------------------------------------------------------- vídeo
class Escritor:
    def __init__(self, ruta, fps=FPS, crf=24):
        self.p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                                   '-s', f'{W}x{H}', '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-preset', 'medium',
                                   '-crf', str(crf), '-pix_fmt', 'yuv420p', ruta], stdin=subprocess.PIPE)

    def frame(self, im):
        self.p.stdin.write(im.convert('RGB').tobytes())

    def cerrar(self):
        self.p.stdin.close(); self.p.wait()


def unir(video, audio, salida, max_mb=6.8):
    """Une vídeo y audio (AAC) y comprueba que el archivo cabe en Drive desde el conector (< ~7 MB)."""
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', video, '-i', audio, '-c:v', 'copy', '-c:a', 'aac',
                    '-b:a', '128k', '-shortest', '-movflags', '+faststart', salida], check=True)
    mb = os.path.getsize(salida) / 1e6
    if mb > max_mb:
        raise SystemExit(f'AVISO: {salida} pesa {mb:.1f} MB (> {max_mb} MB)')
    return mb
