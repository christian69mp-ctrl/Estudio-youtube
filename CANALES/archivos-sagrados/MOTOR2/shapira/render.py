"""Render de Shapira (formato expediente; base: motor del piloto Jaemuaset) a partir de plan.py (doc 4). Sin voz: subtítulos dinámicos con el guion.
uso: python3 render.py CAP [CAP...]   → clips/CAP.mp4 (sin audio) y clips/CAP_eventos.json (sonidos con tiempo)
      python3 render.py montar       → une capítulos + música + sonido + logo + acabado → piloto_jaemuaset_SIN_VOZ.mp4
Reglas: nada fijo más de 4 s (los planos largos se parten en dos encuadres); textos ≤ 5 palabras; subtítulos de 2-4 palabras
con la palabra clave en ámbar; «RECREACIÓN» en todo lo que no es material real."""
import os, sys, json, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageOps, ImageChops
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan as PL
import expediente as EX

S = '/tmp/claude-0/s/239389360154/scratchpad'
J = f'{S}/shap'; IMG = f'{J}/img'; CL = f'{J}/clips'; os.makedirs(CL, exist_ok=True)
FT = f'{S}/fonts/Cinzel.ttf'; FS = f'{S}/fonts/CormorantGaramond.ttf'
FB = '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/BarlowCondensed-Bold.ttf'   # subtítulos: sans robusta
FG = '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/EBGaramond-Bold.ttf'      # fichas: serif robusta
LOGO = '/home/user/Estudio-youtube/ESTUDIO/MARCA/logos/archivos-sagrados_avatar_800.jpg'
W, H, FPS = 1920, 1080, 30
AMB = (242, 196, 109); PERG = (243, 230, 200); NEG = (8, 6, 4)
CLAVE = ('shapira', 'tiras', 'falsa', 'falsas', 'auténtico', 'deuteronomio', 'moisés', 'mandamiento', 'qumrán', 'beduinos',
         'ginsburg', 'clermont', 'dershowitz', 'berlín', 'londres', 'millón', 'expediente', 'sello', 'cuero', 'cuevas')
_F = {}
def F(p, s):
    if (p, s) not in _F: _F[(p, s)] = ImageFont.truetype(p, s)
    return _F[(p, s)]
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def eout(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3


# ------------------------------------------------------------------ fuentes de imagen
_CACHE = {}
def fondo_oscuro():
    if 'fondo' not in _CACHE:
        cand = [resolver(f) for f in ('By_ovedc_-_Serapeum_of_Saqqara_-_15.jpg', 'Serapeum_in_Saqqara_6.jpg', 'Sacrophag_in_the_Serapeum_without_cover.jpg')]
        cand = [c for c in cand if c is not None]
        if cand:
            b = cand[0].convert('RGB'); b = ImageOps.fit(b, (W, H)).filter(ImageFilter.GaussianBlur(18))
            b = ImageEnhance.Brightness(b).enhance(0.35)
        else:
            n = np.random.default_rng(2).random((H // 6, W // 6)); n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255
            b = Image.fromarray(np.stack([30 + 22 * n, 22 + 16 * n, 14 + 10 * n], -1).astype(np.uint8))
        _CACHE['fondo'] = b
    return _CACHE['fondo']


def recorte_blanco(im):
    """piezas de museo fotografiadas sobre blanco → capa con alfa (para parallax sobre fondo oscuro)"""
    a = np.asarray(im.convert('RGB')).astype(np.int16)
    dist = np.abs(a - 255).sum(-1)
    m = Image.fromarray(np.clip((dist - 30) * 4, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
    rgba = im.convert('RGBA'); rgba.putalpha(m); return rgba


def pieza_museo(im):
    """fotos de estudio de museos CC0 (Met, AIC, Cleveland): la pieza entera sobre fondo oscuro, sin recortarla.
    Fondo liso → se recorta por color; fondo con degradado → la foto entera con bordes difuminados sobre su propio desenfoque."""
    a = np.asarray(im.convert('RGB')).astype(np.int16); h, w = a.shape[:2]
    b = np.concatenate([a[:4].reshape(-1, 3), a[-4:].reshape(-1, 3), a[:, :4].reshape(-1, 3), a[:, -4:].reshape(-1, 3)])
    lados = np.concatenate([a[:, :8], a[:, -8:]], 1)            # fondo de estudio: degradado vertical → modelo por filas
    fila = np.median(lados, 1)                                     # (h, 3)
    res = np.abs(lados - fila[:, None]).sum(-1).mean() + np.abs(a[:3] - fila[:3, None]).sum(-1).mean() * 0.5
    if res < 20:
        dist = np.abs(a - fila[:, None]).sum(-1)
        m = Image.fromarray(np.clip((dist - 34) * 4, 0, 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(1.5))
        rgba = im.convert('RGBA'); rgba.putalpha(m); bb = m.point(lambda v: 255 if v > 40 else 0).getbbox()
        return (rgba.crop(bb) if bb else rgba), None
    m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m); k = int(min(w, h) * 0.06); d.rectangle((k, k, w - k, h - k), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(k * 0.7)); rgba = im.convert('RGBA'); rgba.putalpha(m)
    BW, BH = int(W * 1.3), int(H * 1.3)
    fondo = ImageEnhance.Brightness(ImageOps.fit(im.convert('RGB'), (BW, BH)).filter(ImageFilter.GaussianBlur(40))).enhance(0.35)
    return rgba, fondo


def es_fondo_blanco(im):
    a = np.asarray(im.convert('L').resize((64, 64)))
    borde = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    return borde.mean() > 235


def resolver(nombre, _sin_alt=False):
    """mismo saneado que dl.py (acentos → «_», 90 caracteres) y, si no, coincidencia por prefijo; None si falta o no es imagen"""
    import re
    s = re.sub(r'[^A-Za-z0-9._-]', '_', nombre)[:90]
    cands = [s] if os.path.exists(f'{IMG}/{s}') else [f for f in os.listdir(IMG) if f.startswith(s[:40])]
    for c in cands:
        try:
            im = Image.open(f'{IMG}/{c}'); im.load(); return im
        except Exception: pass
    if nombre.startswith('p') and os.path.exists(f'{J}/pix/{nombre}'):
        im = Image.open(f'{J}/pix/{nombre}'); im.load(); return im
    sus = getattr(PL, 'SUST', {}).get(nombre)
    if sus and os.path.exists(f'{J}/pix/{sus}'):
        im = Image.open(f'{J}/pix/{sus}'); im.load(); return im
    if not _sin_alt:
        import plan2 as P2
        alt = P2.ALT_FALTA.get(nombre)
        if alt and alt[0] == 'EXP_SILUETA': return EX.ficha_silueta()
        if alt: return resolver(alt[0], _sin_alt=True)
    return None


def sustituido(nombre):
    """(alternativa, mantiene_rotulo, motivo) si la imagen original falta y se usa su sustituto; None si está"""
    import plan2 as P2
    if nombre in P2.ALT_FALTA and resolver(nombre, _sin_alt=True) is None: return P2.ALT_FALTA[nombre]
    return None


def fuente(nombre):
    """imagen grande (1,3 × pantalla, cubriendo) lista para recortar; las de fondo blanco se componen sobre fondo oscuro"""
    if nombre in _CACHE: return _CACHE[nombre]
    im = resolver(nombre)
    if im is None:
        print('FALTA', nombre, flush=True); _CACHE[nombre] = (fondo_oscuro().resize((int(W * 1.3), int(H * 1.3))), None); return _CACHE[nombre]
    BW, BH = int(W * 1.3), int(H * 1.3)
    if os.path.basename(nombre).startswith('foto_tira'):   # la tira real, como en la miniatura A: de cerca, a pantalla completa, luz ámbar rasante
        g = ImageEnhance.Contrast(im.convert('L')).enhance(1.35); c = ImageOps.colorize(g, (18, 9, 3), (220, 172, 112))
        fondo_m = im.convert('L').point(lambda v: 255 if v < 185 else 0).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(2))
        c = Image.composite(c, Image.new('RGB', c.size, (14, 9, 5)), fondo_m)
        c = ImageOps.fit(c, (BW, BH), Image.LANCZOS, centering=(0.5, 0.5))
        luz = Image.new('L', (BW, BH), 0); ImageDraw.Draw(luz).ellipse((-BW * 0.2, -BH * 0.3, BW * 0.85, BH * 1.2), fill=255)
        c = Image.composite(c, ImageEnhance.Brightness(c).enhance(0.35), luz.filter(ImageFilter.GaussianBlur(300)))
        _CACHE[nombre] = (c, None); return _CACHE[nombre]
    if nombre != 'EXP_SILUETA' and not (im.width >= 1900 and im.height >= 1000):   # foto de archivo pequeña: foto del expediente con marco; las de alta resolución, a pantalla completa (variedad, aspecto de cine)   # fotos de archivo de poca resolución: foto del expediente, con marco, sobre papel
        fondo = EX.papel_grande().resize((BW, BH)); ph = im.convert('RGB'); k = min(1320 / ph.height, 1900 / ph.width); ph = ph.resize((int(ph.width * k), int(ph.height * k)), Image.LANCZOS)
        mar = Image.new('RGB', (ph.width + 36, ph.height + 36), (236, 226, 204)); mar.paste(ph, (18, 18))
        capa = mar.convert('RGBA').rotate(((sum(map(ord, nombre)) % 7) - 3) * 0.8, expand=True, resample=Image.BICUBIC)
        sh = Image.new('L', (BW, BH), 0); x0, y0 = (BW - capa.width) // 2, (BH - capa.height) // 2
        sh.paste(capa.getchannel('A').point(lambda v: int(v * 0.6)), (x0 + 14, y0 + 16)); sh = sh.filter(ImageFilter.GaussianBlur(14))
        fondo.paste((40, 25, 10), (0, 0), sh); fondo.alpha_composite if False else None
        f2 = fondo.convert('RGBA'); f2.alpha_composite(capa, (x0, y0)); _CACHE[nombre] = (f2.convert('RGB'), None); return _CACHE[nombre]
    if os.path.basename(nombre).startswith(('met_', 'aic_', 'cma_')) or (PL.SUST.get(nombre) is None and str(getattr(im, 'filename', '')).split('/')[-1].startswith(('met_', 'aic_', 'cma_'))):
        capa, fondo = pieza_museo(im); capa.thumbnail((int(BW * 0.56), int(BH * 0.66)), Image.LANCZOS)
        _CACHE[nombre] = ((fondo if fondo is not None else fondo_oscuro().resize((BW, BH))), capa); return _CACHE[nombre]
    if es_fondo_blanco(im):
        capa = recorte_blanco(im); capa.thumbnail((int(BW * 0.62), int(BH * 0.86)), Image.LANCZOS)
        _CACHE[nombre] = (fondo_oscuro().resize((BW, BH)), capa); return _CACHE[nombre]
    im = ImageOps.fit(im.convert('RGB'), (BW, BH), Image.LANCZOS, centering=(0.5, 0.45))
    _CACHE[nombre] = (im, None); return _CACHE[nombre]


def encuadre(base, z, cx, cy):
    """recorta de base (1,3×) un rectángulo de zoom z centrado en (cx, cy) ∈ [0,1]"""
    BW, BH = base.size; cw, ch = W * 1.3 / z, H * 1.3 / z
    cw = min(cw, BW); ch = min(ch, BH)
    x0 = min(max(0, cx * BW - cw / 2), BW - cw); y0 = min(max(0, cy * BH - ch / 2), BH - ch)
    return base.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))


MOV = {   # (z0, z1, (cx0, cy0), (cx1, cy1))
    'kb_in': (1.0, 1.12, (0.5, 0.5), (0.5, 0.47)), 'kb_out': (1.14, 1.0, (0.5, 0.48), (0.5, 0.5)),
    'pan_r': (1.12, 1.14, (0.38, 0.5), (0.62, 0.5)), 'pan_l': (1.12, 1.14, (0.62, 0.5), (0.38, 0.5)),
    'tilt_d': (1.14, 1.16, (0.5, 0.36), (0.5, 0.62)), 'plx': (1.04, 1.1, (0.48, 0.5), (0.52, 0.5)),
    'punch': (1.0, 1.0, (0.5, 0.5), (0.5, 0.5)), 'fundido': (1.0, 1.08, (0.5, 0.5), (0.5, 0.5)), 'penumbra': (1.0, 1.06, (0.5, 0.5), (0.5, 0.5)), 'flash': (1.1, 1.14, (0.5, 0.5), (0.5, 0.5)), 'freeze': (1.0, 1.06, (0.5, 0.5), (0.5, 0.5)), 'shake': (1.08, 1.12, (0.5, 0.5), (0.5, 0.5)),
}
ALTERNA = {'penumbra': 'penumbra', 'kb_in': 'pan_r', 'kb_out': 'pan_l', 'pan_r': 'kb_in', 'pan_l': 'kb_out', 'tilt_d': 'kb_in', 'plx': 'kb_out', 'punch': 'kb_in',
           'freeze': 'kb_out', 'shake': 'kb_in', 'map': 'map', 'doc': 'doc', 'none': 'none', 'card': 'card'}


def plano_imagen(nombre, mov, u, t, dur):
    base, capa = fuente(nombre)
    z0, z1, c0, c1 = MOV.get(mov, MOV['kb_in']); k = ease(u)
    if mov == 'punch': z = 1.0 + 0.16 * eout(t / 0.13) + 0.02 * u
    else: z = z0 + (z1 - z0) * k
    cx = c0[0] + (c1[0] - c0[0]) * k; cy = c0[1] + (c1[1] - c0[1]) * k
    if mov in ('shake', 'flash'):
        amp = 0.012 * max(0.15, 1 - t / 0.8); r = random.Random(int(t * 30)); cx += r.uniform(-amp, amp); cy += r.uniform(-amp, amp)
    fr = encuadre(base, z, cx, cy)
    if capa is not None:   # parallax: la pieza se mueve más que el fondo
        sc = 1.0 + 0.10 * k if mov != 'punch' else 1.0 + 0.16 * eout(t / 0.13)
        c = capa.resize((int(capa.width * sc), int(capa.height * sc)), Image.LANCZOS) if abs(sc - 1) > 0.004 else capa
        dx = int((c0[0] - c1[0]) * 260 * (k - 0.5)) if mov in ('pan_r', 'pan_l', 'plx') else 0
        sombra = Image.new('RGBA', fr.size, (0, 0, 0, 0)); sh = c.getchannel('A').filter(ImageFilter.GaussianBlur(24))
        fr = fr.convert('RGBA'); px, py = (W - c.width) // 2 + dx, (H - c.height) // 2 - 20
        fr.alpha_composite(Image.merge('RGBA', [sh.point(lambda v: 0)] * 3 + [sh.point(lambda v: int(v * 0.7))]), (px + 18, py + 26))
        luz = Image.new('L', fr.size, 0); ImageDraw.Draw(luz).ellipse((W * 0.2, -H * 0.2, W * 0.8, H * 1.1), fill=90)
        fr.alpha_composite(Image.merge('RGBA', [Image.new('L', fr.size, v) for v in (255, 214, 150)] + [luz.filter(ImageFilter.GaussianBlur(120))]))
        fr.alpha_composite(c, (px, py)); fr = fr.convert('RGB')
    if mov == 'flash':
        k2 = max(0.0, 1 - abs(t - 0.35) / 0.35) if t < 0.7 else 0
        if k2 > 0: fr = Image.blend(fr, Image.new('RGB', fr.size, (255, 236, 200)), 0.85 * k2)
        polvo = min(1.0, max(0.0, (t - 0.4) / 1.2)) * 0.35
        if polvo > 0: fr = Image.blend(fr, fr.filter(ImageFilter.GaussianBlur(6)), polvo)
    if mov == 'penumbra':   # pausa dramática: el objeto en penumbra, nunca negro
        fr = ImageEnhance.Brightness(fr).enhance(0.38)
    if mov == 'fundido':
        fr = ImageEnhance.Brightness(fr).enhance(max(0.0, 1 - ease(u * 1.15)))
    if mov == 'freeze' and t > 0.25:
        fr = ImageEnhance.Color(fr).enhance(0.35)
    return fr


_VID = {}
def plano_clip(path, u, dur):
    """fotogramas de un clip ya renderizado (mapas, escenas 3D)"""
    if path not in _VID:
        for k_ in [k for k, v_ in _VID.items() if v_ is not None]: del _VID[k_]   # un solo clip en memoria (los 3D a 1080p ocupan ~1 GB)
        if not os.path.exists(path): _VID[path] = None
        else:
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', f'scale={W}:{H},fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            _VID[path] = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    v = _VID[path]
    if v is None:
        if path not in _CACHE: print('FALTA CLIP', path, flush=True); _CACHE[path] = 1
        return fondo_oscuro().copy()
    return Image.fromarray(v[min(len(v) - 1, int(u * (len(v) - 1)))])


def tarjeta(txt, t, dur, fondo=None):
    """tarjeta de capítulo: número y título que entran con desplazamiento; fondo de pergamino oscuro"""
    im = (fondo or fondo_oscuro()).copy(); d = ImageDraw.Draw(im, 'RGBA')
    if ' · ' in txt: num, tit = txt.split(' · ', 1)
    else: num, tit = '', txt
    a = eout(t / 0.4); y = 430 + (1 - a) * 18
    if num:
        f = F(FT, 92); sombra(im, (W / 2, y - 120), f'CAPÍTULO {num}', f, a, anchor='mm'); d = ImageDraw.Draw(im, 'RGBA')
        d.text((W / 2, y - 120), f'CAPÍTULO {num}', font=f, fill=AMB + (int(255 * a),), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0, int(220 * a)))
    f = F(FT, 140 if len(tit) < 18 else (112 if len(tit) < 26 else 88)); sombra(im, (W / 2, y + 30), tit, f, a, anchor='mm', off=7, blur=10, stroke=4); d = ImageDraw.Draw(im, 'RGBA')
    d.text((W / 2, y + 30), tit, font=f, fill=PERG + (int(255 * a),), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, int(230 * a)))
    ln = int(620 * eout((t - 0.2) / 0.5)); d.line((W / 2 - ln, y + 150, W / 2 + ln, y + 150), fill=AMB + (220,), width=4)
    return im


DOCS = {   # fichas del canal (resúmenes y datos marcados; sin citas inventadas). Fuentes en 01_INVESTIGACION.md
    'precio': ('LONDRES · VERANO DE 1883', ['Lo que pide Shapira', 'al Museo Británico por las tiras:', '1.000.000 £'], 'datos · fuente: Wikipedia «Shapira Scroll» y sus referencias'),
    'moabitica': ('BERLÍN · 1873', ['El museo compra a Shapira', '1.700 piezas de cerámica «moabita»', 'por 22.000 táleros'], 'datos · fuente: Wikipedia «Moses Wilhelm Shapira»'),
    'version1': ('VERSIÓN 1 · CARTA AL PROFESOR STRACK', ['Las tiras se encontraron', 'en julio de 1878.'], 'resumen (no es el texto de la carta) · 9/05/1883'),
    'version2': ('OTRA VERSIÓN · A LA SOCIEDAD DE EXPLORACIÓN DE PALESTINA', ['El hallazgo: «hacia 1865».', 'La compra: en 1878.'], 'resumen (no es el texto de la carta) · 20/07/1883'),
    'version3': ('Y OTRA MÁS · LO QUE CUENTA A CONDER', ['Junto al rollo', 'había una momia.'], 'resumen · fuente: Wikipedia «Shapira Scroll»'),
    'versiones': ('¿CUÁNDO Y CÓMO APARECIERON LAS TIRAS?', ['A la sociedad británica: hacia 1865', 'A Conder: con una momia al lado'], 'resumen · fuente: Wikipedia «Shapira Scroll»'),
    'lemaire': ('ANDRÉ LEMAIRE · EPIGRAFISTA · 1997', ['La escritura de las tiras', 'no coincide exactamente', 'con ninguna escritura conocida.'], 'resumen · fuente: Wikipedia «Shapira Scroll»'),
    'mandamiento': ('UN MANDAMIENTO QUE NO ESTÁ ENTRE LOS DIEZ', ['«No odiarás a tu hermano en tu corazón:', 'yo soy Dios, tu Dios».', 'la frase sí está en Levítico 19,17'], 'traducción al español de la versión inglesa citada en Wikipedia «Shapira Scroll»'),
    'ginsburg': ('MUSEO BRITÁNICO · 27 DE AGOSTO DE 1883', ['Christian D. Ginsburg,', 'examinador del museo:', 'las tiras son una falsificación.'], 'resumen (no es el informe original)'),
    'ganneau': ('CHARLES CLERMONT-GANNEAU · ARQUEÓLOGO', ['1873: denuncia la cerámica «moabita».', '1883: declara falsas las tiras.'], 'datos · fuente: Wikipedia «Shapira Scroll»'),
    'tiras': ('LAS TIRAS DE SHAPIRA · 1883', ['15 tiras de cuero de unos 9 × 18 cm', 'en hebreo antiguo', 'una versión distinta del Deuteronomio'], 'datos · fuente: Wikipedia «Shapira Scroll»'),
    'punch': ('PUNCH · SEPTIEMBRE DE 1883', ['Una viñeta dibuja a Shapira', 'con los estereotipos antisemitas', 'de la época.'], 'resumen · no reproducimos la caricatura'),
    'subasta': ('SOTHEBY\'S · LONDRES · 1885', ['Se subastan las tiras.', 'Las compra el librero Bernard Quaritch', 'por unas 10 libras.'], 'datos · fuente: Wikipedia «Shapira Scroll» y «Moses Wilhelm Shapira»'),
    'reabrir': ('AÑOS CINCUENTA · MENAHEM MANSOOR', ['Tras el hallazgo de Qumrán,', 'pide reabrir el caso Shapira.'], 'resumen · fuente: Wikipedia «Shapira Scroll» (1956 o 1958)'),
    'guil': ('SHLOMO GUIL · REVISTA PEQ · 2017', ['«El rollo de Shapira fue un auténtico', 'manuscrito del mar Muerto»'], 'traducción del título del artículo · PEQ 149 (2017)'),
    'dershowitz': ('BIBLIOTECA ESTATAL DE BERLÍN · 2021', ['Idan Dershowitz (Universidad de Potsdam)', 'revisa el inventario de la colección', 'de manuscritos hebreos de Shapira.'], 'resumen · fuente: Universidad de Potsdam, 18/03/2021'),
    'valediction': ('IDAN DERSHOWITZ · 2021', ['Artículo en la revista ZAW', 'y libro «La despedida de Moisés»', '(Mohr Siebeck, Tubinga)'], 'datos · fuente: las propias publicaciones'),
    'hendel': ('BIBLICAL ARCHAEOLOGY REVIEW · 2021', ['Ronald Hendel y Matthieu Richelle:', '«Las tiras de Shapira:', 'el caso de la falsificación»'], 'traducción del título del artículo'),
    'mesha': ('ESTELA DE MESHA · HACIA 840 A. C.', ['Mesha, rey de Moab,', 'cuenta sus guerras contra Israel.', 'Hallada en Dibón en 1868 · hoy en el Louvre'], 'datos · fuente: Wikipedia «Mesha Stele»'),
    'otomanos': ('¿POR QUÉ LA ROMPIERON?', ['Según las fuentes, para desafiar', 'a las autoridades otomanas, que presionaban', 'a los beduinos para entregarla.'], 'resumen · fuente: Wikipedia «Mesha Stele»'),
    'deuteronomio': ('EL DEUTERONOMIO', ['Quinto libro de la Biblia', 'y último de la Torá.', 'Moisés repite la ley antes de morir.'], 'datos'),
    'qumran33': ('LOS LIBROS MÁS COPIADOS EN LOS MANUSCRITOS DEL MAR MUERTO', ['Salmos: unas 39 copias', 'Deuteronomio: entre 30 y 33 copias', 'Isaías: unas 22 copias'], 'datos · el recuento varía según el estudio · fuente: Wikipedia «Dead Sea Scrolls»'),
    'rollston': ('CHRISTOPHER ROLLSTON · EPIGRAFISTA · 2021', ['También sostiene', 'que las tiras son falsas.'], 'resumen · fuente: su blog, 2021'),
}
FONDO_DOC = {'version2': 'graphic_wadi.jpg', 'version3': 'graphic_wadi.jpg', 'versiones': 'graphic_wadi.jpg', 'lemaire': 'Dersh_graphic.jpg',
             'mandamiento': 'Dersh_litografia.jpg', 'moabitica': 'berlin_c.jpg', 'subasta': 'bm_c.jpg', 'reabrir': 'loc_2019704381_c.jpg',
             'guil': 'loc_2019704383_c.jpg', 'dershowitz': 'notas1.jpg', 'valediction': 'notas2.jpg', 'hendel': 'Shapira_facsimil.jpg',
             'rollston': 'Mesha_detalle.jpg', 'deuteronomio': 'cma_108942.jpg', 'qumran33': 'loc_2019705556_c.jpg', 'punch': 'punch_cabecera.jpg',
             'tiras': 'foto_tira1.jpg', 'precio': 'bm_c.jpg', 'ginsburg': 'Ginsburg_retrato.jpg', 'ganneau': 'Clermont_Ganneau.jpg', 'mesha': 'Mesha_Louvre.jpg'}
_FD = {}
def fondo_doc(clave):
    """28/12 (biblia): la cita o el dato van sobre su foto relacionada, desenfocada y en penumbra, no sobre un panel vacío"""
    if clave not in _FD:
        n = FONDO_DOC.get(clave)
        if n is None: _FD[clave] = fondo_oscuro()
        else:
            b = fuente(n)[0].resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(16))
            _FD[clave] = ImageEnhance.Brightness(b).enhance(0.42)
    return _FD[clave]
CARTAS = ('version1', 'version2', 'version3', 'subasta', 'reabrir', 'moabitica')   # fichas sobre papel (variedad visual); siguen rotuladas RESUMEN / DATOS
def documento(clave, t, dur):
    """ficha del canal (NO imita un documento de archivo): panel oscuro con filo ámbar y etiqueta visible PARÁFRASIS / RESUMEN / TRADUCCIÓN / DATOS"""
    tit, lineas, pie = DOCS[clave]
    pl = pie.lower()
    etiqueta = 'PARÁFRASIS' if 'paráfrasis' in pl else 'RESUMEN' if ('resumen' in pl or 'nota oficial' in pl) else 'TRADUCCIÓN' if 'traducción' in pl else 'TRADICIÓN' if 'tradición' in pl else 'DATOS'
    if clave in CARTAS: return EX.ficha_papel(tit, lineas, pie, etiqueta, t, sem=sum(map(ord, clave)))
    im = fondo_doc(clave).copy().convert('RGBA'); a = eout(t / 0.35)
    pw, ph = 1680, 720; px, py = (W - pw) // 2, 110 + int((1 - a) * 14)   # por encima de la banda de subtítulos
    pan = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(pan)
    d.rounded_rectangle((px, py, px + pw, py + ph), 18, fill=(30, 22, 14, int(175 * a)), outline=AMB + (int(200 * a),), width=3)
    ew = d.textlength(etiqueta, font=F(FT, 38)) + 44
    d.rounded_rectangle((px + 40, py - 26, px + 40 + ew, py + 26), 10, fill=AMB + (int(255 * a),))
    d.text((px + 62, py), etiqueta, font=F(FT, 38), fill=(20, 12, 6, int(255 * a)), anchor='lm')
    ft = 58
    while ft > 40 and d.textlength(tit, font=F(FT, ft)) > pw - 120: ft -= 2
    d.text((px + pw / 2, py + 92), tit, font=F(FT, ft), fill=AMB + (int(255 * a),), anchor='mm')
    d.line((px + 160, py + 150, px + pw - 160, py + 150), fill=AMB + (int(120 * a),), width=2)
    vis = min(len(lineas), 1 + int(t / 0.9))
    for i, l in enumerate(lineas[:vis]):
        al = eout((t - i * 0.9) / 0.4); d.text((px + pw / 2, py + 260 + i * 120), l, font=F(FG, 74), fill=(252, 244, 226, int(255 * al * a)), anchor='mm')
    d.text((px + pw / 2, py + ph - 56), pie, font=F(FS, 44), fill=(225, 205, 170, int(235 * a)), anchor='mm')
    im.alpha_composite(pan)
    return im.convert('RGB')

_ESQ = {}
def esquema(etapa, t, dur):
    """corte del pozo de Tabbet el-Geish (esquema ilustrativo, proporciones aproximadas). Etapas 0-4, acumulativas."""
    if 'base' not in _ESQ:
        n = np.random.default_rng(5).random((H // 6, W // 6)); n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
        b = Image.fromarray(np.stack([222 + 14 * n, 200 + 12 * n, 154 + 10 * n], -1).astype(np.uint8)); d = ImageDraw.Draw(b)
        for i, y in enumerate(range(300, H, 34)):   # estratos de roca rayados
            d.line((0, y + 6 * math.sin(i), W, y - 6 * math.cos(i)), fill=(184, 156, 112), width=2)
        d.rectangle((0, 0, W, 296), fill=(236, 220, 184)); d.line((0, 298, W, 298), fill=(90, 60, 30), width=5)
        d.text((60, 250), 'SUPERFICIE · TABBET EL-GEISH (SAQQARA SUR)', font=F(FS, 38), fill=(90, 60, 30))
        _ESQ['base'] = b
    im = _ESQ['base'].copy(); d = ImageDraw.Draw(im, 'RGBA'); TIN = (70, 40, 16); ROJ = (150, 28, 20)
    X0, X1, Y0, M = 560, 680, 298, 52            # pozo: 11 m × 52 px/m
    prof = 11 * M
    a0 = eout(t / 0.5) if etapa == 0 else 1
    d.rectangle((X0, Y0, X1, Y0 + 40 * a0), fill=(40, 26, 14, 255))
    if etapa >= 1:
        k = eout(t / (dur * 0.8)) if etapa == 1 else 1
        d.rectangle((X0, Y0, X1, Y0 + prof * k), fill=(40, 26, 14, 255))
        for m in range(0, 12):   # regla de profundidad
            y = Y0 + m * M
            if y <= Y0 + prof * k + 1:
                d.line((X0 - 40, y, X0 - 12, y), fill=TIN, width=3); d.text((X0 - 52, y), f'{m} m', font=F(FS, 36), fill=TIN, anchor='rm')
        if etapa == 1: d.text((X1 + 40, Y0 + prof * k), f'{11 * k:.0f} METROS', font=F(FT, 64), fill=ROJ, anchor='lm')
    def sarco(x, y, w, h, nombre, a=1.0, roj=False):
        d.rounded_rectangle((x, y, x + w, y + h), 10, fill=(190, 120, 110, int(255 * a)) if not roj else (150, 98, 90, int(255 * a)), outline=TIN + (int(255 * a),), width=4)
        d.line((x + 12, y + 14, x + w - 12, y + 14), fill=TIN + (int(200 * a),), width=2)
        if nombre: d.text((x + w / 2, y - 14), nombre, font=F(FT, 38), fill=PERG + (int(255 * a),), anchor='mb')
    if etapa >= 2:   # cámara 1 con dos sarcófagos de granito rosa
        a = eout(t / 0.5) if etapa == 2 else 1
        cx0, cy0, cx1, cy1 = X1, Y0 + prof - 150, X1 + 620, Y0 + prof + 30
        d.rectangle((cx0, cy0, cx1, cy1), fill=(44, 28, 14, int(255 * a)))
        sarco(cx0 + 50, cy1 - 86, 230, 70, 'Isetnofret', a); sarco(cx0 + 330, cy1 - 86, 230, 70, 'Jaemuaset', a)
        d.text((cx0 + 310, cy0 - 18), 'CÁMARA 1 · GRANITO ROSA', font=F(FS, 36), fill=TIN + (int(255 * a),), anchor='mb')
    if etapa >= 3:   # cámara 2 sellada
        a = eout(t / 0.5) if etapa == 3 else 1
        sx0, sy0, sx1, sy1 = X0 - 520, Y0 + prof - 140, X0, Y0 + prof + 30
        d.rectangle((sx0, sy0, sx1, sy1), fill=(44, 28, 14, int(255 * a)))
        for yy in range(sy0, sy1, 22):   # tapiado
            for xx in range(sx1 - 40 + (11 if (yy // 22) % 2 else 0), sx1 + 10, 22): d.rectangle((xx, yy, xx + 18, yy + 18), outline=(170, 130, 90, int(255 * a)), width=2)
        sarco(sx0 + 70, sy1 - 80, 220, 64, 'Jaemuaset', a, roj=True)
        for i in range(4):
            x = sx0 + 330 + i * 34; d.rounded_rectangle((x, sy1 - 60, x + 24, sy1 - 8), 8, fill=(232, 222, 200, int(255 * a)), outline=TIN + (int(255 * a),), width=2)
        d.text((sx0 + 190, sy0 - 18), 'CÁMARA 2 · SELLADA', font=F(FS, 36), fill=ROJ + (int(255 * a),), anchor='mb')
        d.text((sx0 + 400, sy1 + 40), 'vasos canopos · amuletos', font=F(FS, 36), fill=TIN + (int(255 * a),), anchor='mm')
    if etapa >= 4:   # los dos con su nombre
        a = eout(t / 0.4)
        for (x, y, w, h) in ((X1 + 330, Y0 + prof - 56, 230, 70), (X0 - 450, Y0 + prof - 50, 220, 64)):
            for k in range(6): d.ellipse((x - 30 - k, y - 30 - k * 0.6, x + w + 30 + k, y + h + 30 + k * 0.6), outline=(220, 30, 24, int(255 * a)))
        d.text((W / 2, 150), '2 SARCÓFAGOS CON SU NOMBRE', font=F(FT, 62), fill=ROJ + (int(255 * a),), anchor='mm')
    # cámara virtual: baja con el pozo y se acerca a la etapa activa
    foco = {0: (620, 330, 1.25), 1: (620, 300 + 11 * M * 0.6, 1.15), 2: (900, Y0 + prof - 60, 1.35), 3: (330, Y0 + prof - 60, 1.35), 4: (700, Y0 + prof - 80, 1.05)}[etapa]
    z = foco[2] * (1 + 0.04 * ease(t / dur)); cw, ch = W / z, H / z
    x0 = min(max(0, foco[0] - cw / 2), W - cw); y0 = min(max(0, foco[1] - ch / 2), H - ch)
    out = im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    ImageDraw.Draw(out).text((W - 40, 40), 'RECREACIÓN', font=F(FS, 36), fill=(90, 60, 30, 180), anchor='ra')   # regla de créditos: solo «RECREACIÓN», discreto
    return out


_LG = {}
ST = 0.7   # stinger de marca al principio de cada tarjeta de capítulo (siempre el mismo diseño)
def stinger_frame(t, dur):
    """logo pequeño que entra con giro del aro y destello y sale hacia la tarjeta: 0,7 s"""
    if 'av' not in _LG: logo_frame(0.5, 1.0)
    im = fondo_oscuro().copy().convert('RGBA'); u = t / dur
    sc = 0.6 + 0.4 * eout(u / 0.45) + 0.25 * max(0, (u - 0.75) / 0.25) ** 2; sz = int(300 * sc)
    a = min(1, u / 0.15) * (1 - max(0, (u - 0.8) / 0.2))
    l = _LG['av'].resize((sz, sz), Image.LANCZOS); l.putalpha(l.getchannel('A').point(lambda v: int(v * a)))
    im.alpha_composite(l, ((W - sz) // 2, (H - sz) // 2)); d = ImageDraw.Draw(im); r = sz // 2 + 12
    d.arc((W // 2 - r, H // 2 - r, W // 2 + r, H // 2 + r), -90, -90 + 360 * min(1, u / 0.55), fill=AMB + (int(255 * a),), width=5)
    if 0.35 < u < 0.6:
        g = Image.new('L', (W, H), 0); k = 1 - abs(u - 0.47) / 0.13
        ImageDraw.Draw(g).ellipse((W // 2 - r - 60, H // 2 - r - 60, W // 2 + r + 60, H // 2 + r + 60), fill=int(120 * k)); g = g.filter(ImageFilter.GaussianBlur(50))
        im = Image.composite(Image.new('RGBA', (W, H), (255, 230, 170, 255)), im, g)
    return im.convert('RGB')


def logo_frame(t, dur, final=False):
    """logo original (avatar) en círculo con aro dorado: entra con escala y gira el aro; en el final, con el nombre del canal"""
    if 'av' not in _LG:
        av = Image.open(LOGO).convert('RGBA'); m = Image.new('L', av.size, 0); ImageDraw.Draw(m).ellipse((0, 0, av.size[0] - 1, av.size[1] - 1), fill=255); av.putalpha(m); _LG['av'] = av
    im = Image.new('RGB', (W, H), NEG).convert('RGBA'); a = min(1, t / 0.2) * min(1, (dur - t) / 0.3)
    k = min(1, t / 0.35); sc = 1.25 - 0.25 * (1 - (1 - k) ** 3); sz = int((440 if final else 520) * sc)
    l = _LG['av'].resize((sz, sz), Image.LANCZOS)
    if a < 1: l.putalpha(l.getchannel('A').point(lambda v: int(v * a)))
    cy = H // 2 - (90 if final else 20); im.alpha_composite(l, ((W - sz) // 2, cy - sz // 2))
    d = ImageDraw.Draw(im); r = sz // 2 + 16; ang = 360 * min(1, t / 0.6)
    d.arc((W // 2 - r, cy - r, W // 2 + r, cy + r), -90, -90 + ang, fill=AMB + (int(255 * a),), width=6)
    if final:
        d.text((W / 2, cy + r + 70), 'ARCHIVOS SAGRADOS', font=F(FT, 72), fill=PERG + (int(255 * a),), anchor='mm')
        d.text((W / 2, cy + r + 140), 'lo que dicen de verdad los textos y las piedras', font=F(FS, 40), fill=AMB + (int(255 * a),), anchor='mm')
    return im.convert('RGB')


def creditos_frame(t, dur):
    """rótulo final de créditos de imagen (4,5 s): autores y licencias agrupados; el detalle completo va en la descripción"""
    im = Image.new('RGB', (W, H), NEG); d = ImageDraw.Draw(im, 'RGBA'); a = min(1, t / 0.4) * min(1, (dur - t) / 0.4)
    lineas = ['IMÁGENES', 'Wikimedia Commons: The Athenaeum, The Graphic y Revue bleue (1883), Punch (cabecera), Lidzbarski (1898)',
              'Reproducciones de I. Dershowitz (CC BY 4.0) · Mbzt, Abzeronow, Fallaner, YousefTOmar (CC BY / CC BY-SA)',
              'Library of Congress (Matson, Photoglob, Bonfils) · Cleveland Museum of Art (CC0) · Relieve: Terrain Tiles (SRTM)',
              'Voz sintética (ElevenLabs) · Mapas, fichas, reconstrucciones y música: Archivos Sagrados', '',
              'Lista completa de autores y licencias en la descripción']
    y = 300
    for i, l in enumerate(lineas):
        f = F(FT, 54) if i == 0 else F(FS, 40); d.text((W / 2, y), l, font=f, fill=(AMB if i == 0 else PERG) + (int(255 * a),), anchor='mm'); y += 80 if i == 0 else 62
    return im


_ARENA = {}
LINEAS = {   # línea de tiempo propia: (año, rótulo, sub)
    '1883-2021': [(1883, '1883', 'Londres · «falsas»'), (2021, '2021', 'Potsdam · ¿auténticas?')],
    'shapira': [(1830, '1830', 'nace en el Imperio ruso'), (1856, '1856', 'llega a Tierra Santa'), (1869, 'h. 1869', 'tienda en Jerusalén')],
    '1873-1883': [(1873, '1873', 'la cerámica «moabita»'), (1883, '1883', 'las tiras')],
    'agosto1883': [(15, '15 de agosto', 'llega a Londres'), (18, '18 de agosto', 've las tiras'), (21, '21 de agosto', '«falsas»')],
    '1884-1947': [(1884, '1884', 'muere Shapira'), (1947, '1947', 'Qumrán')],
    'rastro1': [(1883, '1883', 'Londres'), (1885, '1885', 'las compra Quaritch')],
    'rastro2': [(1883, '1883', 'Londres'), (1885, '1885', 'Quaritch'), (1887, '1887', 'a la venta por 25 £')],
    'rastro3': [(1883, '1883', 'Londres'), (1885, '1885', 'Quaritch'), (1887, '1887', '25 £'), (1889, '1889', 'una conferencia')],
}
_PAP = {}
def papiro():
    if 'p' not in _PAP:
        rng = np.random.default_rng(12); n = rng.random((H // 4, W // 4)); n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
        up = lambda h, w: np.asarray(Image.fromarray((rng.random((h, w)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255 - .5
        fib = 0.8 * up(H // 2, W // 30) + 0.4 * up(H // 30, W // 2)   # fibras horizontales y verticales del papiro
        base = np.stack([200 + 24 * n + 30 * fib, 172 + 20 * n + 26 * fib, 120 + 14 * n + 18 * fib], -1)
        im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
        v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).ellipse((-W * .2, -H * .25, W * 1.2, H * 1.25), fill=255); v = v.filter(ImageFilter.GaussianBlur(220))
        _PAP['p'] = Image.composite(im, Image.new('RGB', (W, H), (60, 40, 22)), v)
    return _PAP['p']


def linea(clave, t, dur):
    """línea de tiempo sobre papiro: marcas de años intermedios, cámara que viaja hasta el punto activo y destello al llegar"""
    pts = LINEAS[clave]; rev = clave == '1852'
    LW = int(W * 1.2); LH = int(H * 1.2); im = EX.papel_grande().resize((LW, LH)); d = ImageDraw.Draw(im, 'RGBA')
    ys = sorted(y for y, _, _ in pts); x0, x1 = 320, LW - 320; Y = LH // 2 + 30
    if ys[0] > 100 and len(ys) == 2: X = lambda y: x0 + (x1 - x0) * (y - ys[0]) / (ys[-1] - ys[0])
    else: X = lambda y: x0 + (x1 - x0) * (ys.index(y) / max(1, len(ys) - 1))
    TIN = (64, 36, 14)
    d.line((x0 - 120, Y, x1 + 120, Y), fill=TIN + (255,), width=6)
    # marcas intermedias: cada tramo dividido en 4 con año interpolado (solo para años modernos) y marcas especiales
    extra = {'1852': [(1991, 'Waseda'), (1995, 'KV5')], '1852-2026': [(1991, 'Waseda'), (1995, 'KV5')]}.get(clave, [])
    for i in range(len(ys) - 1):
        for k in range(1, 4):
            xm = X(ys[i]) + (X(ys[i + 1]) - X(ys[i])) * k / 4; d.line((xm, Y - 12, xm, Y + 12), fill=TIN + (200,), width=3)
    if False:
        for k, (yr, txt) in enumerate(extra):
            xm = X(ys[0]) + (X(ys[1]) - X(ys[0])) * (yr - ys[0]) / (ys[1] - ys[0]); d.line((xm, Y - 22, xm, Y + 22), fill=TIN + (255,), width=4)
            al = 'rt' if k == 0 else 'lt'; xo = -10 if k == 0 else 10
            d.text((xm + xo, Y + 36), f'{yr}', font=F(FT, 40), fill=TIN + (235,), anchor=al); d.text((xm + xo, Y + 84), txt, font=F(FS, 36), fill=(110, 60, 30, 235), anchor=al)
    orden = list(range(len(pts))) if not rev else list(range(len(pts)))[::-1]
    dur_v = dur * 0.75
    for j, i in enumerate(orden):
        y, rot, sub = pts[i]; ap = j / max(1, len(pts) - 1) * dur_v
        a = eout((t - ap) / 0.3)
        if a <= 0: continue
        x = X(y); d.ellipse((x - 18, Y - 18, x + 18, Y + 18), fill=(150, 28, 20, int(255 * a)), outline=TIN + (int(255 * a),), width=4)
        kk = ys.index(y); anc, xx = ('ls', x - 30) if kk == 0 else (('rs', x + 30) if kk == len(ys) - 1 else ('ms', x))   # extremos hacia dentro: nada cortado
        d.text((xx, Y - 74), rot, font=F(FT, 76), fill=TIN + (int(255 * a),), anchor=anc)
        d.text((xx, Y - 160), sub, font=F(FS, 58), fill=(120, 40, 20, int(235 * a)), anchor=anc)
    # cámara: arranca cerca del primer punto y viaja abriendo plano hasta que se ven todos
    u = ease(min(1, t / dur_v)); xa = X(pts[orden[0]][0]); xb = X(pts[orden[-1]][0])
    xs = [X(y) for y in ys]; ce = (xs[0] + xs[-1]) / 2; ze = max(W / LW, min(1.2, W / (xs[-1] - xs[0] + 480)))
    cx = xa + (ce - xa) * u; z = 1.3 + (ze - 1.3) * u; cw, ch = W / z, H / z
    bx = min(max(0, cx - cw / 2), LW - cw); by = (LH - ch) / 2
    out = im.resize((W, H), Image.LANCZOS, box=(bx, by, bx + cw, by + ch))
    jf = next((j for j, i in enumerate(orden) if pts[i][0] == 1852), len(orden) - 1)   # destello en 1852 (o en el último punto)
    tl = t - jf / max(1, len(pts) - 1) * dur_v; xf = X(pts[orden[jf]][0])
    if 0 < tl < 0.5:
        k = 1 - tl / 0.5; g = Image.new('L', (W, H), 0); px = (xf - bx) * z
        ImageDraw.Draw(g).ellipse((px - 220, (Y - by) * z - 220, px + 220, (Y - by) * z + 220), fill=int(220 * k)); g = g.filter(ImageFilter.GaussianBlur(70))
        out = Image.composite(Image.new('RGB', (W, H), (255, 236, 190)), out, g)
    return out


def explosion(base_img, t, dur):
    """RECREACIÓN sin gasto sobre el grabado: dos capas con parallax 2,5D, destello, nube de polvo, cascotes con gravedad y temblor"""
    base, _ = fuente(base_img)
    sh = max(0.0, 1 - (t - 0.3) / 1.2) if t > 0.3 else 0.0; r = random.Random(int(t * 60))
    dx, dy = r.uniform(-1, 1) * 22 * sh, r.uniform(-1, 1) * 16 * sh
    z = 1.08 + 0.05 * ease(t / dur) + (0.05 * eout((t - 0.3) / 0.15) if t > 0.3 else 0)   # golpe de cámara en la detonación
    im = encuadre(base, z, 0.5 + dx / 2400, 0.5 + dy / 1800).convert('RGBA')
    if t > 0.3:   # el polvo «empuja» la imagen: desenfoque creciente de fondo (profundidad)
        im = Image.blend(im, im.filter(ImageFilter.GaussianBlur(5)), min(0.5, (t - 0.3) / 2.0))
    cx, cy = W * 0.5, H * 0.55
    if t > 0.25:   # nube de polvo que se expande
        u = min(1, (t - 0.25) / 1.6); nube = Image.new('L', (W, H), 0); dn = ImageDraw.Draw(nube); rr = 80 + 900 * eout(u)
        for j in range(14):
            a = j * 0.45; ox, oy = math.cos(a) * rr * 0.35, math.sin(a) * rr * 0.22
            dn.ellipse((cx + ox - rr * 0.5, cy + oy - rr * 0.32, cx + ox + rr * 0.5, cy + oy + rr * 0.32), fill=int(150 * (1 - u * 0.6)))
        nube = nube.filter(ImageFilter.GaussianBlur(60))
        if 'grano' not in _ARENA:
            g = np.random.default_rng(9).random((H // 8, W // 8)); _ARENA['grano'] = Image.fromarray((g * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
        nube = ImageChops.multiply(nube, _ARENA['grano'].point(lambda v: 90 + v * 0.65))
        im.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), v) for v in (196, 170, 130)] + [nube]))
    if 0.3 < t < 2.2:   # cascotes
        dd = ImageDraw.Draw(im); rg = random.Random(7); tt = t - 0.3
        for j in range(120):
            ang = rg.uniform(-math.pi, 0.2); v = rg.uniform(300, 1300); x = cx + math.cos(ang) * v * tt; y = cy + math.sin(ang) * v * tt + 900 * tt * tt
            sz = rg.uniform(2, 7); dd.ellipse((x - sz, y - sz, x + sz, y + sz), fill=(50, 38, 26, int(230 * max(0, 1 - tt / 1.9))))
        for j in range(18):   # cascotes en primer plano (más grandes, desenfocados, más rápidos)
            ang = rg.uniform(-math.pi, 0.0); v = rg.uniform(1500, 2600); x = cx + math.cos(ang) * v * tt; y = cy + math.sin(ang) * v * tt + 1400 * tt * tt
            sz = rg.uniform(10, 22); dd.ellipse((x - sz, y - sz, x + sz, y + sz), fill=(30, 22, 14, int(200 * max(0, 1 - tt / 1.2))))
    fr = im.convert('RGB')
    k = max(0.0, 1 - abs(t - 0.32) / 0.28) if t < 0.62 else 0
    if k > 0: fr = Image.blend(fr, Image.new('RGB', fr.size, (255, 238, 205)), 0.9 * k)
    return rotulo_recreacion(fr)


def arena(base_img, t, dur):
    """la arena se retira y descubre la esfinge (máscara animada con borde irregular y granos que caen)"""
    base, capa = fuente(base_img); fr = plano_imagen(base_img, 'kb_in', t / dur, t, dur)
    if 'tex' not in _ARENA:
        n = np.random.default_rng(3).random((H // 3, W // 3)); n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
        _ARENA['tex'] = Image.fromarray(np.stack([214 + 22 * n, 182 + 18 * n, 128 + 14 * n], -1).astype(np.uint8)); _ARENA['n'] = n
    u = eout(min(1, t / (dur * 0.8))); nivel = -0.1 + 1.25 * u   # la arena baja desde arriba
    yy = np.linspace(0, 1, H)[:, None]; borde = nivel + 0.06 * (_ARENA['n'] - 0.5) + 0.03 * np.sin(np.linspace(0, 12, W))[None, :]
    mask = Image.fromarray((np.clip((yy - borde) * 40, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))
    fr = Image.composite(_ARENA['tex'], fr, mask).convert('RGBA'); d = ImageDraw.Draw(fr); rg = random.Random(int(t * 20))
    for j in range(90):
        x = rg.uniform(0, W); y = (nivel * H + rg.uniform(-40, 140)) % H; d.ellipse((x, y, x + 3, y + 3), fill=(230, 200, 150, 160))
    return rotulo_recreacion(fr.convert('RGB'))


def sombra(im, xy, txt, font, a=1.0, anchor='la', off=5, blur=7, fuerza=0.85, stroke=0):
    """sombra paralela difuminada bajo un texto (contraste sobre cualquier fondo)"""
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).text((xy[0] + off, xy[1] + off), txt, font=font, fill=int(255 * fuerza * a), anchor=anchor, stroke_width=stroke + 2, stroke_fill=int(255 * fuerza * a))
    m = m.filter(ImageFilter.GaussianBlur(blur)); im.paste((0, 0, 0), (0, 0), m)


def texto_pantalla(im, txt, t, dur):
    """texto en pantalla (≤5 palabras): entra con desplazamiento de 10 px en 8 fotogramas, sale con fundido"""
    if not txt: return im
    if '§' in txt:   # dos rótulos en el mismo plano (título arriba + cartela abajo)
        for x in txt.split('§'): im = texto_pantalla(im, x, t, dur)
        return im
    if txt.startswith('SELLO:'): return EX.sello(im, txt[6:], t, respaldo=True)
    a = eout(t / 0.27) * min(1, (dur - t) / 0.2); a = max(0, a)
    peq = txt.islower() or txt.startswith(('según', 'HIPÓTESIS'))
    f = F(FG, 62) if peq else F(FT, 128 if len(txt) < 14 else (104 if len(txt) < 20 else 84))
    y = (110 if not peq else 100) + (1 - a) * 10
    if txt.startswith('HIPÓTESIS') or txt.startswith('TRADICIÓN'):
        fh = F(FT, 54); d = ImageDraw.Draw(im, 'RGBA')
        d.rounded_rectangle((60, 60, 60 + d.textlength(txt, font=fh) + 56, 140), 8, fill=(14, 10, 6, int(225 * a)), outline=AMB + (int(220 * a),), width=3)
        d.text((88, 100), txt, font=fh, fill=AMB + (int(255 * a),), anchor='lm'); return im
    sombra(im, (W / 2, y), txt, f, a, anchor='mt', off=6, blur=9, stroke=5)
    d = ImageDraw.Draw(im, 'RGBA')
    d.text((W / 2, y), txt, font=f, fill=(AMB if not peq else PERG) + (int(255 * a),), anchor='mt', stroke_width=5 if not peq else 3, stroke_fill=(0, 0, 0, int(235 * a)))
    return im


def subtitulo(im, sub, t, dur):
    """subtítulo dinámico: trozos de 2-4 palabras repartidos en el plano; palabra clave en ámbar"""
    if not sub: return im
    pal = sub.split(); trozos = []; i = 0
    while i < len(pal):
        n = 4 if len(pal) - i > 5 else (len(pal) - i if len(pal) - i <= 4 else 3); trozos.append(pal[i:i + n]); i += n
    k = min(len(trozos) - 1, int(t / dur * len(trozos))); tro = trozos[k]
    t0 = k * dur / len(trozos); a = eout((t - t0) / 0.12)
    f = F(FB, 66); d = ImageDraw.Draw(im, 'RGBA')
    tot = sum(d.textlength(w + ' ', font=f) for w in tro) - d.textlength(' ', font=f); x = (W - tot) / 2; y = H - 178 + (1 - a) * 8
    # banda oscura semitransparente detrás (se lee sobre cualquier fondo)
    d.rounded_rectangle((x - 30, y - 12, x + tot + 30, y + 84), 14, fill=(0, 0, 0, int(150 * a)))
    sombra(im, (x, y), ' '.join(tro), f, a, off=4, blur=6, stroke=3)
    d = ImageDraw.Draw(im, 'RGBA')
    for w in tro:
        lim = w.lower().strip('.,;:¿?¡!«»…')
        col = AMB if any(lim.startswith(c) for c in CLAVE) else (255, 250, 238)
        d.text((x, y), w, font=f, fill=col + (int(255 * a),), stroke_width=3, stroke_fill=(0, 0, 0, int(245 * a)))
        x += d.textlength(w + ' ', font=f)
    return im


def rotulo_recreacion(im, fuente_txt=None, grande=False):
    d = ImageDraw.Draw(im, 'RGBA'); txt = fuente_txt or 'RECREACIÓN'
    if grande:   # «RECREACIÓN 3D» (Operaciones, 30/12): versal de ~29 px a 1080p, placa oscura al ~40 %, margen seguro del 5 %
        f = F(FS, 46); mx, my, px, py = 96, 54, 20, 12
        tw = d.textlength(txt, font=f); bb = d.textbbox((0, 0), txt, font=f)
        x1 = W - mx; y0 = my; x0 = x1 - tw - 2 * px; y1 = y0 + (bb[3] - bb[1]) + 2 * py
        d.rounded_rectangle((x0, y0, x1, y1), 10, fill=(10, 7, 4, 102))
        d.text((x0 + px - bb[0], y0 + py - bb[1]), txt, font=f, fill=(245, 236, 216, 245))
        return im
    f = F(FS, 36)
    tw = d.textlength(txt, font=f); d.rounded_rectangle((W - 40 - tw - 18, 30, W - 22, 82), 8, fill=(12, 8, 4, 150))   # se lee también sobre papel claro
    d.text((W - 40, 40), txt, font=f, fill=(245, 236, 216, 235), anchor='ra')
    return im


# ------------------------------------------------------------------ capítulo
_TV = {}; FIN_VOZ = {}
def tiempos_voz(cap):
    """{índice de frase: (inicio en su audio, duración del plano, fin del segmento, audio)} a partir de la locución; {} si no hay voz.
    Las frases con voz='GRUPO' salen de su propio audio (tramos grabados aparte)."""
    if cap in _TV: return _TV[cap]
    import voz as VZ, plan2 as P2
    f = f'{CL}/voz_tiempos.json'
    T = json.load(open(f)) if os.path.exists(f) else {}
    grupos = [None] + sorted({e.get('voz') for e in P2.PLAN2[cap] if e.get('voz')})
    out = {}
    for g in grupos:
        key = cap if g is None else f'{cap}|{g}'; src = g or cap
        if key not in T and os.path.exists(f'{VZ.VOZ_DIR}/{src}.wav'):
            r, D = VZ.alinear(cap, grupo=g); T[key] = dict(D=D, frases=[[i, a, b] for i, a, b in r]); json.dump(T, open(f, 'w'))
        if key not in T: continue
        fr = T[key]['frases']; D = T[key]['D']
        if g is None:   # 28/12: los índices guardados son posiciones del plan al grabar; se reasignan por orden a las frases grabadas del plan actual
            rec = [j for j, e in enumerate(P2.PLAN2[cap]) if e['sub'] and not e.get('voz')]
            if len(rec) == len(fr): fr = [[rec[k], a, b] for k, (_, a, b) in enumerate(fr)]
            else: print('AVISO: desfase de frases grabadas en', cap, len(rec), len(fr), flush=True)
        for k, (i, a, b) in enumerate(fr):
            sig = fr[k + 1][1] if k + 1 < len(fr) else D + 0.9
            e_ = P2.PLAN2[cap][i]   # recortes dentro de una frase grabada (v6.1): 'desde' y 'hasta', en segundos desde su inicio
            if e_.get('hasta'): b = a + e_['hasta']; sig = min(sig, b + 0.9)
            if e_.get('desde'): a = a + e_['desde']
            d = max(1.0, min(sig - a, (b - a) + 1.0))   # pausas tras la frase: 1 s como mucho (panel del 28/12)
            out[i] = (a, d, min(sig if k + 1 < len(fr) else D, a + d, (b + 0.12) if e_.get('hasta') else 1e9), src)
            FIN_VOZ[(cap, i)] = b
    _TV[cap] = out; return out


_ROTA = {}
def rota_facsimil(cap, idx, i):
    """sin el facsímil de 1883, sus 18 apariciones rotan entre 4 sustitutos propios para no repetir el mismo plano"""
    import plan2 as P2
    if not _ROTA:   # elige el sustituto usado hace más tiempo (contando también sus apariciones propias en el plan)
        cand = ('DOC:tiras', 'ESQ_TIRAS15', 'ESQ_CUERO', 'ESQ_TIRA'); ult = {x: -99 for x in cand}; k = 0
        for c, lst in P2.PLAN2.items():
            for j, e in enumerate(lst):
                for n, pl in enumerate(e['planos']):
                    if pl[0] == P2.FACSIMIL:
                        x = min(cand, key=lambda y: (ult[y], cand.index(y))); _ROTA[(c, j, n)] = x; ult[x] = k
                    elif pl[0] in ult: ult[pl[0]] = k
                k += 1
    return _ROTA.get((cap, idx, i), 'DOC:tiras')


def expandir(cap):
    """plan2: cada frase → sus planos elegidos a mano (1-2). Un plano único de más de 4,8 s se parte en 2 encuadres de la MISMA
    imagen (máximo 2 encuadres por imagen). Fuera del prólogo, solo 1 de cada 2 whooshes (guía épica)."""
    import plan2 as P2
    out = []; nw = 0; V = tiempos_voz(cap)
    for idx, e in enumerate(P2.PLAN2[cap]):
        if not P2.activa(e): continue
        sub, sfx, planos = e.get('texto', e['sub']), e['sfx'], e['planos']
        pend = e['voz'][-1].lower() if (e.get('voz', '').startswith('NUEVA') and not os.path.exists(f"{P2.VOZ_DIR}/{e['voz']}.wav")) else ''
        if cap != 'PROLOGO' and 'whoosh' in sfx:
            nw += 1
            if nw % 2 == 0: sfx = sfx.replace('whoosh', 'none')
        img0 = planos[0][0]
        if img0.startswith(('CARD', 'LOGO', 'FINAL', 'CREDITOS')) or (img0.startswith('EXP:') and not sub): d = 3.3 if img0.startswith(('CARD', 'EXP:')) else (1.6 if img0 == 'LOGO' else (4.5 if img0 == 'CREDITOS' else 3.2))
        elif V and idx in V: d = V[idx][1]
        else: d = PL.dur(sub, sfx)
        planos = [(img, mov, txt if not (sustituido(img) and not sustituido(img)[1]) else '') for img, mov, txt in planos]
        planos = [(rota_facsimil(cap, idx, i) if img == P2.FACSIMIL and sustituido(img) else img, mov, txt) for i, (img, mov, txt) in enumerate(planos)]
        if len(planos) == 1 and d > 4.8 and not img0.startswith(('PLX', '3D:', 'MAPA', 'RELIEVE', 'DOC', 'ESQ', 'LINEA', 'EXPLOSION', 'ARENA', 'NEGRO', 'EXP')):
            img, mov, txt = planos[0]
            planos = [planos[0], (img, ALTERNA.get(mov, 'kb_in'), '')]
        if cap == 'PROLOGO' and not img0.startswith(('EXP', 'LOGO', 'LINEA', 'NEGRO', 'DOC', 'MAPA', 'RELIEVE')):   # D-078: de 0 a 30 s, un cambio cada 3 s como mucho
            nuevos = []
            for img, mov, txt in planos:
                if d / len(planos) > 3.0 and mov != 'fundido' and not img.startswith(('PLX', '3D:', 'EXP', 'NEGRO', 'LINEA', 'DOC', 'ESQ')): nuevos += [(img, mov, txt), (img, ALTERNA.get(mov, 'kb_in'), '')]
                else: nuevos.append((img, mov, txt))
            planos = nuevos
        k = len(planos)
        for i, (img, mov, txt) in enumerate(planos):
            out.append(dict(sub=sub, img=img, mov=mov, txt=txt, sfx=sfx if i == 0 else 'none', d=d / k, parte=(i, k), intencion=e.get('intencion', ''), idx=idx, pend=pend))
    return out


def es_real(img): return not img.startswith(('3D', 'MAPA', 'DOC', 'CARD', 'NEGRO', 'LOGO', 'FINAL', 'ESQ', 'LINEA', 'EXPLOSION', 'ARENA', 'CREDITOS', 'EXP', 'RELIEVE'))


ROTULO_CREDITO = {'Dersh_litografia.jpg': 'Litografía de Dangerfield, 1883 · reprod. I. Dershowitz, CC BY 4.0',
                  'notas1.jpg': 'Notas de M. W. Shapira · reprod. I. Dershowitz, CC BY 4.0', 'notas2.jpg': 'Notas de M. W. Shapira · reprod. I. Dershowitz, CC BY 4.0',
                  'notas3.jpg': 'Notas de M. W. Shapira · reprod. I. Dershowitz, CC BY 4.0', 'Dersh_graphic.jpg': 'The Graphic, 1883',
                  'PLX:rembrandt': 'Rembrandt, «Moisés con las tablas de la ley», 1659 · Gemäldegalerie de Berlín'}
MANUSCRITOS = {'Shapira_facsimil.jpg', 'graphic_pliegue.jpg', 'graphic_tira.jpg', 'Dersh_litografia.jpg', 'Dersh_graphic.jpg', 'foto_tira1.jpg', 'foto_tira2.jpg',
               'notas1.jpg', 'notas2.jpg', 'notas3.jpg', 'ganneau_margen.jpg', 'Mesha_detalle.jpg', 'rembrandt_moises.jpg', 'PLX:rembrandt', 'PLX:mesha', 'PLX:mesha_sala'}
def render_cap(cap):
    planos = expandir(cap); eventos = []; t_abs = 0.0
    sal = f'{CL}/{cap}.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-pix_fmt', 'yuv420p', sal], stdin=subprocess.PIPE)
    for p in planos:
        n = int(round(p['d'] * FPS)); img = p['img']
        for s in p['sfx'].split('+'):
            if s and s != 'none': eventos.append(dict(t=t_abs, tipo=s, d=p['d']))
        for i in range(n):
            t = i / FPS; u = (i / max(1, n - 1)) if p['parte'][1] == 1 else (p['parte'][0] + i / max(1, n - 1)) / 2
            tsub = t + (p['parte'][0] * p['d']); dsub = p['d'] * p['parte'][1]
            sus = sustituido(img)
            if sus and sus[0].startswith('DOC:'): img = sus[0]
            sin_texto = False
            if img.startswith('CARD'): fr = stinger_frame(t, ST) if t < ST else tarjeta(img.split(':', 1)[1], t - ST, p['d'] - ST)
            elif img.startswith('EXP:'):
                st = ST if not p['sub'] else 0
                fr = stinger_frame(t, ST) if t < st else EX.carpeta(img[4:], t - st, p['d'] - st)
            elif img == 'EXP_PAPEL': fr = EX.hoja(p['txt'], t, p['d'], sem=p['idx'] * 13 + sum(map(ord, cap)) % 97); sin_texto = True
            elif img == 'NEGRO_SUAVE': fr = EX.negro_suave(p['txt'], t, p['d']); sin_texto = True
            elif img == 'ESQ_TIRA': fr = EX.esq_tira(t, p['d'])
            elif img == 'ESQ_MARGEN': fr = EX.esq_margen(t, p['d'], modo=2 if p['txt'] == '2022' else 1)
            elif img == 'ESQ_TIRAS15': fr = EX.esq_tiras15(t, p['d'], sem=p['idx'] + len(cap), desaparecer=(p['mov'] == 'desaparecen'))
            elif img == 'ESQ_ESTELA': fr = EX.esq_estela(t, p['d'], 'calco')
            elif img == 'ESQ_ESTELA_ROTA': fr = EX.esq_estela(t, p['d'], 'rota')
            elif img == 'ESQ_ESTELA_REC': fr = EX.esq_estela(t, p['d'], 'rec')
            elif img == 'ESQ_CUERO': fr = EX.esq_cuero(t, p['d'])
            elif img == 'ESQ_ROLLO': fr = EX.esq_rollo(t, p['d'], sem=p['idx'] + len(cap))
            elif img == 'ESQ_NOTAS': fr = EX.esq_notas(t, p['d'], sem=p['idx'] + len(cap))
            elif img == 'NEGRO': fr = Image.new('RGB', (W, H), NEG)
            elif img in ('LOGO', 'FINAL'): fr = logo_frame(t, p['d'], final=(img == 'FINAL'))
            elif img == 'CREDITOS': fr = creditos_frame(t, p['d'])
            elif img.startswith('MAPA:'): fr = plano_clip(f'{CL}/map_{img[5:]}.mp4', u, p['d'])
            elif img.startswith('PLX:'): fr = plano_clip(f'{J}/plx/{img[4:]}.mp4', u, p['d'])
            elif img.startswith('RELIEVE:'): fr = plano_clip(f'{CL}/rel_{img[8:]}.mp4', u, p['d'])
            elif img.startswith('3D:'): fr = plano_clip(f'{CL}/esc_{img[3:]}.mp4', u, p['d'])
            elif img.startswith('DOC:'): fr = documento(img[4:], t, p['d'])
            elif img.startswith('ESQ:'): fr = esquema(int(img[4:]), t, p['d'])
            elif img.startswith('LINEA:'): fr = linea(img[6:], t, p['d'])
            elif img.startswith('EXPLOSION:'): fr = explosion(getattr(PL, img[10:].upper(), img[10:]), t, p['d'])
            elif img.startswith('ARENA:'): fr = arena(PL.ESFINGE, t, p['d'])
            else: fr = plano_imagen(img, p['mov'], u, t, p['d'])
            fr = fr.convert('RGB')
            if img.startswith(('DOC:', 'EXP_PAPEL', 'NEGRO_SUAVE', 'ESQ_TIRA', 'ESQ_MARGEN', 'ESQ_ESTELA', 'ESQ_ROLLO', 'ESQ_CUERO')):   # nada quieto: empuje lento de cámara también en fichas y dibujos
                zz = 1.0 + 0.045 * ease(tsub / max(0.5, dsub)); cw, ch = W / zz, H / zz
                fr = fr.resize((W, H), Image.BICUBIC, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
            if img in MANUSCRITOS or img.startswith(('DOC:', 'ESQ_TIRA', 'ESQ_ROLLO', 'ESQ_MARGEN')):
                if p['mov'] != 'fundido': fr = EX.vela(fr, tsub, sem=p['idx'], fuerza=0.25 if p['mov'] != 'penumbra' else 0.12)
            if os.path.basename(img).startswith('foto_tira'): fr = rotulo_recreacion(fr, 'REPRODUCCIÓN · fragmento E · I. Dershowitz, CC BY 4.0')
            elif img in ROTULO_CREDITO and not (img == 'PLX:rembrandt' and tsub < 1.0): fr = rotulo_recreacion(fr, ROTULO_CREDITO[img])   # el primer fotograma, sin texto
            if img.startswith(('3D:',)): fr = rotulo_recreacion(fr, 'RECREACIÓN 3D', grande=True)   # D-ESTUDIO-087
            if p['txt'] and not sin_texto and (not img.startswith(('DOC:', 'ESQ:4')) or p['txt'].startswith('SELLO:')): fr = texto_pantalla(fr, p['txt'], t, p['d'])   # el documento y el esquema final ya llevan su título
            if p.get('pend'):   # copia de revisión: marca de la frase pendiente de grabar
                dd = ImageDraw.Draw(fr, 'RGBA'); dd.rounded_rectangle((30, 30, 760, 100), 12, fill=(150, 28, 20, 230)); dd.text((52, 65), f"FRASE NUEVA ({p['pend']}) PENDIENTE DE GRABAR", font=F(FB, 46), fill=(255, 245, 230, 255), anchor='lm')
            if not os.environ.get('SIN_SUBS'): fr = subtitulo(fr, p['sub'], tsub, dsub)   # 28/12: los subtítulos van en .srt
            ff.stdin.write(np.asarray(fr).tobytes())
        t_abs += n / FPS
    ff.stdin.close(); ff.wait()
    json.dump(dict(dur=t_abs, eventos=eventos, reales=sum(p['d'] for p in planos if es_real(p['img'])), total=sum(p['d'] for p in planos)),
              open(f'{CL}/{cap}_eventos.json', 'w'), ensure_ascii=False, indent=1)
    print(cap, round(t_abs, 1), 's', flush=True)


if __name__ == '__main__':
    for c in sys.argv[1:]:
        if c == 'montar': import montar; montar.montar()
        else: render_cap(c)
