"""Render del piloto Jaemuaset a partir de plan.py (doc 4). Sin voz: subtítulos dinámicos con el guion.
uso: python3 render.py CAP [CAP...]   → clips/CAP.mp4 (sin audio) y clips/CAP_eventos.json (sonidos con tiempo)
      python3 render.py montar       → une capítulos + música + sonido + logo + acabado → piloto_jaemuaset_SIN_VOZ.mp4
Reglas: nada fijo más de 4 s (los planos largos se parten en dos encuadres); textos ≤ 5 palabras; subtítulos de 2-4 palabras
con la palabra clave en ámbar; «RECREACIÓN» en todo lo que no es material real."""
import os, sys, json, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan as PL

S = '/tmp/claude-0/s/239389360154/scratchpad'
J = f'{S}/jaem'; IMG = f'{J}/img'; CL = f'{J}/clips'; os.makedirs(CL, exist_ok=True)
FT = f'{S}/fonts/Cinzel.ttf'; FS = f'{S}/fonts/CormorantGaramond.ttf'
LOGO = '/home/user/Estudio-youtube/ESTUDIO/MARCA/logos/archivos-sagrados_avatar_800.jpg'
W, H, FPS = 1920, 1080, 30
AMB = (242, 196, 109); PERG = (243, 230, 200); NEG = (8, 6, 4)
CLAVE = ('toro', 'oro', 'jaemuaset', 'ramsés', 'sellada', 'serapeo', 'apis', 'resina', 'huesos', 'pirámides', 'nombre', 'tumba', 'pozo',
         'isetnofret', 'granito', 'mariette', 'setne', 'thot', 'kv5', 'hermano', 'egiptólogo', 'arqueólogo', 'sarcófago', 'sarcófagos')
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


def es_fondo_blanco(im):
    a = np.asarray(im.convert('L').resize((64, 64)))
    borde = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    return borde.mean() > 235


def resolver(nombre):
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
    return None


def fuente(nombre):
    """imagen grande (1,3 × pantalla, cubriendo) lista para recortar; las de fondo blanco se componen sobre fondo oscuro"""
    if nombre in _CACHE: return _CACHE[nombre]
    im = resolver(nombre)
    if im is None:
        print('FALTA', nombre, flush=True); _CACHE[nombre] = (fondo_oscuro().resize((int(W * 1.3), int(H * 1.3))), None); return _CACHE[nombre]
    BW, BH = int(W * 1.3), int(H * 1.3)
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
    'punch': (1.0, 1.0, (0.5, 0.5), (0.5, 0.5)), 'flash': (1.1, 1.14, (0.5, 0.5), (0.5, 0.5)), 'freeze': (1.0, 1.06, (0.5, 0.5), (0.5, 0.5)), 'shake': (1.08, 1.12, (0.5, 0.5), (0.5, 0.5)),
}
ALTERNA = {'kb_in': 'pan_r', 'kb_out': 'pan_l', 'pan_r': 'kb_in', 'pan_l': 'kb_out', 'tilt_d': 'kb_in', 'plx': 'kb_out', 'punch': 'kb_in',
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
    if mov == 'freeze' and t > 0.25:
        fr = ImageEnhance.Color(fr).enhance(0.35)
    return fr


_VID = {}
def plano_clip(path, u, dur):
    """fotogramas de un clip ya renderizado (mapas, escenas 3D)"""
    if path not in _VID:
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
        f = F(FT, 64); d.text((W / 2, y - 90), f'CAPÍTULO {num}', font=f, fill=AMB + (int(255 * a),), anchor='mm')
    f = F(FT, 96 if len(tit) < 22 else 72); d.text((W / 2, y + 30), tit, font=f, fill=PERG + (int(255 * a),), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0, int(200 * a)))
    ln = int(520 * eout((t - 0.2) / 0.5)); d.line((W / 2 - ln, y + 120, W / 2 + ln, y + 120), fill=AMB + (200,), width=3)
    return im


DOCS = {   # tarjetas de documento (paráfrasis marcadas; sin citas inventadas)
    'estrabon': ('ESTRABÓN · GEOGRAFÍA, LIBRO XVII', ['Un templo de Serapis en un lugar muy arenoso,', 'con esfinges que el viento cubre de arena,', 'unas hasta la cabeza, otras a medias.'], 'paráfrasis'),
    'unas': ('PIRÁMIDE DE UNAS · CARA SUR', ['El nombre del rey ya no se hallaba en su pirámide.', 'El príncipe Jaemuaset lo devolvió.'], 'resumen de la inscripción'),
    'kawab': ('ESTATUA DEL PRÍNCIPE KAWAB · INSCRIPCIÓN DE JAEMUASET', ['«…tanto amaba la antigüedad', 'y a los nobles que vivieron antes…»'], 'traducción, según Wikipedia «Khaemweset»'),
    'setne': ('CUENTO DE SETNE JAMUÁS · PAPIRO DEMÓTICO', ['Setne baja a la tumba de Naneferkaptah', 'para llevarse el libro del dios Thot.'], 'TRADICIÓN · literatura, siglos después'),
    'kv5': ('KV5 · VALLE DE LOS REYES', ['Tumba de los hijos de Ramsés II.', 'Redescubierta en 1995 por Kent Weeks.', 'Más de 100 pasillos y cámaras.'], 'Theban Mapping Project'),
    'equipo': ('MISIÓN ARQUEOLÓGICA · 2020-2026', ['Consejo Supremo de Antigüedades de Egipto', '+ Universidad Misr de Ciencia y Tecnología', 'Tabbet el-Geish, Saqqara Sur'], 'nota oficial, 21/12/2026'),
    'anuncio': ('21 DE DICIEMBRE DE 2026 · SAQQARA', ['Ministerio de Turismo y Antigüedades:', 'pozo de 11 m, sarcófagos de granito', 'con los nombres de Isetnofret y Jaemuaset.'], 'nota oficial'),
}
def documento(clave, t, dur):
    tit, lineas, pie = DOCS[clave]
    im = fondo_oscuro().copy().convert('RGBA')
    papel = Image.new('RGBA', (1320, 620), (228, 210, 170, 255)); n = Image.effect_noise((1320, 620), 30).convert('L')
    papel = Image.composite(papel, Image.new('RGBA', papel.size, (200, 178, 132, 255)), n.point(lambda v: 150 + v // 3))
    dp = ImageDraw.Draw(papel); dp.text((660, 80), tit, font=F(FT, 40), fill=(70, 40, 18), anchor='mm')
    dp.line((180, 125, 1140, 125), fill=(120, 80, 40), width=2)
    vis = min(len(lineas), 1 + int(t / 0.9))
    for i, l in enumerate(lineas[:vis]):
        a = eout((t - i * 0.9) / 0.4); dp.text((660, 210 + i * 82), l, font=F(FS, 52), fill=(40, 24, 10, int(255 * a)), anchor='mm')
    dp.text((660, 560), pie, font=F(FS, 32), fill=(110, 70, 40), anchor='mm')
    ang = -2.5 + 1.2 * ease(t / dur); papel = papel.rotate(ang, expand=True, resample=Image.BICUBIC)
    sc = 1.0 + 0.05 * ease(t / dur); papel = papel.resize((int(papel.width * sc), int(papel.height * sc)), Image.LANCZOS)
    sh = papel.getchannel('A').filter(ImageFilter.GaussianBlur(20))
    im.alpha_composite(Image.merge('RGBA', [sh.point(lambda v: 0)] * 3 + [sh.point(lambda v: int(v * 0.6))]), ((W - papel.width) // 2 + 20, (H - papel.height) // 2 + 30))
    im.alpha_composite(papel, ((W - papel.width) // 2, (H - papel.height) // 2))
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
        d.text((60, 250), 'SUPERFICIE · TABBET EL-GEISH (SAQQARA SUR)', font=F(FS, 34), fill=(90, 60, 30))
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
                d.line((X0 - 40, y, X0 - 12, y), fill=TIN, width=3); d.text((X0 - 52, y), f'{m} m', font=F(FS, 28), fill=TIN, anchor='rm')
        if etapa == 1: d.text((X1 + 40, Y0 + prof * k), f'{11 * k:.0f} METROS', font=F(FT, 64), fill=ROJ, anchor='lm')
    def sarco(x, y, w, h, nombre, a=1.0, roj=False):
        d.rounded_rectangle((x, y, x + w, y + h), 10, fill=(190, 120, 110, int(255 * a)) if not roj else (150, 98, 90, int(255 * a)), outline=TIN + (int(255 * a),), width=4)
        d.line((x + 12, y + 14, x + w - 12, y + 14), fill=TIN + (int(200 * a),), width=2)
        if nombre: d.text((x + w / 2, y - 14), nombre, font=F(FT, 34), fill=PERG + (int(255 * a),), anchor='mb')
    if etapa >= 2:   # cámara 1 con dos sarcófagos de granito rosa
        a = eout(t / 0.5) if etapa == 2 else 1
        cx0, cy0, cx1, cy1 = X1, Y0 + prof - 150, X1 + 620, Y0 + prof + 30
        d.rectangle((cx0, cy0, cx1, cy1), fill=(44, 28, 14, int(255 * a)))
        sarco(cx0 + 50, cy1 - 86, 230, 70, 'Isetnofret', a); sarco(cx0 + 330, cy1 - 86, 230, 70, 'Jaemuaset', a)
        d.text((cx0 + 310, cy0 - 18), 'CÁMARA 1 · GRANITO ROSA', font=F(FS, 32), fill=TIN + (int(255 * a),), anchor='mb')
    if etapa >= 3:   # cámara 2 sellada
        a = eout(t / 0.5) if etapa == 3 else 1
        sx0, sy0, sx1, sy1 = X0 - 520, Y0 + prof - 140, X0, Y0 + prof + 30
        d.rectangle((sx0, sy0, sx1, sy1), fill=(44, 28, 14, int(255 * a)))
        for yy in range(sy0, sy1, 22):   # tapiado
            for xx in range(sx1 - 40 + (11 if (yy // 22) % 2 else 0), sx1 + 10, 22): d.rectangle((xx, yy, xx + 18, yy + 18), outline=(170, 130, 90, int(255 * a)), width=2)
        sarco(sx0 + 70, sy1 - 80, 220, 64, 'Jaemuaset', a, roj=True)
        for i in range(4):
            x = sx0 + 330 + i * 34; d.rounded_rectangle((x, sy1 - 60, x + 24, sy1 - 8), 8, fill=(232, 222, 200, int(255 * a)), outline=TIN + (int(255 * a),), width=2)
        d.text((sx0 + 260, sy0 - 18), 'CÁMARA 2 · SELLADA', font=F(FS, 32), fill=ROJ + (int(255 * a),), anchor='mb')
        d.text((sx0 + 400, sy1 + 40), 'vasos canopos · amuletos', font=F(FS, 28), fill=TIN + (int(255 * a),), anchor='mm')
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
    ImageDraw.Draw(out).text((W - 40, 40), 'RECREACIÓN', font=F(FS, 28), fill=(90, 60, 30, 180), anchor='ra')   # regla de créditos: solo «RECREACIÓN», discreto
    return out


_LG = {}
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
    lineas = ['IMÁGENES', 'Musée du Louvre (fotografías CC BY-SA, Wikimedia Commons)', 'Serapeo de Saqqara: grabados de A. Mariette y A. Rhoné (dominio público)',
              'Fotografías CC de Wikimedia Commons · Pixabay (Saqqara, Menfis, Guiza)', 'Mapas, esquema y música: Archivos Sagrados', '',
              'Lista completa de autores y licencias en la descripción']
    y = 300
    for i, l in enumerate(lineas):
        f = F(FT, 54) if i == 0 else F(FS, 40); d.text((W / 2, y), l, font=f, fill=(AMB if i == 0 else PERG) + (int(255 * a),), anchor='mm'); y += 80 if i == 0 else 62
    return im


def texto_pantalla(im, txt, t, dur):
    """texto en pantalla (≤5 palabras): entra con desplazamiento de 10 px en 8 fotogramas, sale con fundido"""
    if not txt: return im
    a = eout(t / 0.27) * min(1, (dur - t) / 0.2); a = max(0, a)
    d = ImageDraw.Draw(im, 'RGBA'); peq = txt.islower() or txt.startswith(('según', 'HIPÓTESIS'))
    f = F(FS, 44) if peq else F(FT, 88 if len(txt) < 16 else 64)
    y = (150 if not peq else 120) + (1 - a) * 10
    if txt.startswith('HIPÓTESIS') or txt.startswith('TRADICIÓN'):
        d.rounded_rectangle((60, 60, 60 + d.textlength(txt, font=F(FS, 34)) + 40, 110), 6, fill=(20, 14, 8, int(200 * a)))
        d.text((80, 66), txt, font=F(FS, 34), fill=AMB + (int(255 * a),)); return im
    d.text((W / 2, y), txt, font=f, fill=(AMB if not peq else PERG) + (int(255 * a),), anchor='mt', stroke_width=4 if not peq else 2, stroke_fill=(0, 0, 0, int(210 * a)))
    return im


def subtitulo(im, sub, t, dur):
    """subtítulo dinámico: trozos de 2-4 palabras repartidos en el plano; palabra clave en ámbar"""
    if not sub: return im
    pal = sub.split(); trozos = []; i = 0
    while i < len(pal):
        n = 4 if len(pal) - i > 5 else (len(pal) - i if len(pal) - i <= 4 else 3); trozos.append(pal[i:i + n]); i += n
    k = min(len(trozos) - 1, int(t / dur * len(trozos))); tro = trozos[k]
    t0 = k * dur / len(trozos); a = eout((t - t0) / 0.12)
    d = ImageDraw.Draw(im, 'RGBA'); f = F(FT, 58)
    tot = sum(d.textlength(w + ' ', font=f) for w in tro); x = (W - tot) / 2; y = H - 170
    for w in tro:
        lim = w.lower().strip('.,;:¿?¡!«»…')
        col = AMB if any(lim.startswith(c) for c in CLAVE) else (250, 244, 230)
        d.text((x, y + (1 - a) * 8), w, font=f, fill=col + (int(255 * a),), stroke_width=4, stroke_fill=(0, 0, 0, int(230 * a)))
        x += d.textlength(w + ' ', font=f)
    return im


def rotulo_recreacion(im, fuente_txt=None):
    d = ImageDraw.Draw(im, 'RGBA'); txt = fuente_txt or 'RECREACIÓN'
    d.text((W - 40, 40), txt, font=F(FS, 28), fill=(240, 230, 210, 170), anchor='ra')
    return im


# ------------------------------------------------------------------ capítulo
def expandir(cap):
    """planos → subplanos de ≤ 4,8 s (los largos se parten con un encuadre distinto).
    Fuera del prólogo, solo 1 de cada 2 whooshes (guía épica: 4-10 efectos por minuto)."""
    out = []; nw = 0
    for sub, img, mov, txt, sfx in PL.PLAN[cap]:
        if cap != 'PROLOGO' and 'whoosh' in sfx:
            nw += 1
            if nw % 2 == 0: sfx = sfx.replace('whoosh', 'none')
        d = PL.dur(sub, sfx)
        if img.startswith(('CARD', 'LOGO', 'FINAL', 'CREDITOS')): d = 2.6 if img.startswith('CARD') else (1.6 if img == 'LOGO' else (4.5 if img == 'CREDITOS' else 3.2))
        if d > 4.8 and not img.startswith(('MAPA', '3D', 'DOC')):
            out.append(dict(sub=sub, img=img, mov=mov, txt=txt, sfx=sfx, d=d / 2, parte=(0, 2)))
            out.append(dict(sub=sub, img=img, mov=ALTERNA.get(mov, 'kb_in'), txt='', sfx='none', d=d / 2, parte=(1, 2)))
        else:
            out.append(dict(sub=sub, img=img, mov=mov, txt=txt, sfx=sfx, d=d, parte=(0, 1)))
    return out


def es_real(img): return not img.startswith(('3D', 'MAPA', 'DOC', 'CARD', 'NEGRO', 'LOGO', 'FINAL', 'ESQ'))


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
            if img.startswith('CARD'): fr = tarjeta(img.split(':', 1)[1], t, p['d'])
            elif img == 'NEGRO': fr = Image.new('RGB', (W, H), NEG)
            elif img in ('LOGO', 'FINAL'): fr = logo_frame(t, p['d'], final=(img == 'FINAL'))
            elif img == 'CREDITOS': fr = creditos_frame(t, p['d'])
            elif img.startswith('MAPA:'): fr = plano_clip(f'{CL}/map_{img[5:]}.mp4', u, p['d'])
            elif img.startswith('3D:'): fr = plano_clip(f'{CL}/esc_{img[3:]}.mp4', u, p['d'])
            elif img.startswith('DOC:'): fr = documento(img[4:], t, p['d'])
            elif img.startswith('ESQ:'): fr = esquema(int(img[4:]), t, p['d'])
            else: fr = plano_imagen(img, p['mov'], u, t, p['d'])
            fr = fr.convert('RGB')
            if img.startswith(('3D:',)): fr = rotulo_recreacion(fr)
            if p['parte'][0] == 0 and not img.startswith(('DOC:', 'ESQ:4')): fr = texto_pantalla(fr, p['txt'], t, p['d'])   # el documento y el esquema final ya llevan su título
            fr = subtitulo(fr, p['sub'], tsub, dsub)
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
