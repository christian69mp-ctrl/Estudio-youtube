"""Escenas animadas por código de Jager Aviación (D-MONTAJE-JA-2): el suceso contado con imágenes hechas a medida.

- escena_vuelo: el avión (perfil de trirreactor de los 70, librea genérica) volando con paralaje sobre océano, mar de
  nubes, llanura de nieve bajo un techo gris, con volcán y efecto whiteout regulables.
- pov: lo que se ve por el parabrisas (horizonte, nieve que pasa, la ladera que aparece o se borra).
- cabina: panel de instrumentos animado (horizonte artificial, altímetro, aviso de terreno).
- terminal79: terminal ámbar de los 70 con la ruta (recreación esquemática).
- mapa_casa: carta sobre la mesa de casa, trazada a lápiz.
- ventanilla: ventanilla de pasajero con fotos (destellos de cámara).
- palabra: palabra clave en pantalla con golpe (tipografía del canal).
- logo: el piloto del canal volando su avión (transición de capítulo «pasa página») y pancarta de bienvenida.
Todo lo que recrea el suceso lleva rótulo de recreación o de esquema.
"""
import math, os, random
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps, ImageChops
import estilo_ja as J

W, H = J.W, J.H
NAVY, CYAN, MAG, AMB, WHT, GRY, RED = J.NAVY, J.CYAN, J.MAG, J.AMB, J.WHT, J.GRY, J.RED
F, ease, ease_back, fade, cl = J.F, J.ease, J.ease_back, J.fade, J.cl
LOGO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../CANALES/jager-aviacion/MARCA/logo_piloto.png'))
REC = 'RECREACIÓN · ANIMACIÓN'


# ------------------------------------------------------------------ texturas
def _ruido(w, h, escalas=((4, .5), (8, .3), (16, .15), (32, .05)), seed=1):
    r = np.random.default_rng(seed); m = np.zeros((h, w), np.float32)
    for e, p in escalas:
        n = r.random((e + 2, int(e * w / h) + 2)).astype(np.float32)
        m += np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255 * p
    m -= m.min(); m /= max(m.max(), 1e-6)
    return m


@lru_cache(None)
def tex_nubes(seed=3):
    return _ruido(W * 2, H // 2, ((3, .45), (7, .3), (15, .17), (31, .08)), seed)


@lru_cache(None)
def tex_suelo(seed=5):
    return _ruido(W * 2, H // 2, ((2, .3), (6, .3), (20, .25), (60, .15)), seed)


def _scroll(tex, off):
    off = int(off) % tex.shape[1]
    return np.concatenate([tex[:, off:], tex[:, :off]], axis=1)[:, :W]


# ------------------------------------------------------------------ sprites
@lru_cache(None)
def avion_sprite(largo=1100, librea=(26, 64, 132)):
    """Perfil lateral de un trirreactor de fuselaje ancho de los 70 (tercer motor en la base de la deriva). Librea genérica."""
    S = 2; L = largo * S; Hs = int(L * 0.50)
    im = Image.new('RGBA', (L, Hs), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cy = int(Hs * 0.74); r = int(L * 0.050); top = cy - r
    X = lambda f: int(L * f)
    bl = (240, 243, 247, 255); gr = (178, 187, 198, 255); os_ = (36, 44, 56, 255); azul = librea + (255,)
    # estabilizador horizontal (lado lejano, más oscuro)
    d.polygon([(X(.10), cy - int(r * .1)), (X(.015), cy - int(r * .55)), (X(.05), cy - int(r * .55)), (X(.17), cy - int(r * .05))], fill=(150, 160, 172, 255))
    # deriva: arranca encima del motor de cola
    d.polygon([(X(.230), top - X(.060)), (X(.115), top - X(.285)), (X(.060), top - X(.285)), (X(.100), top - X(.060))], fill=azul)
    d.polygon([(X(.115), top - X(.285)), (X(.060), top - X(.285)), (X(.066), top - X(.255)), (X(.125), top - X(.255))], fill=(63, 208, 255, 255))
    # fuselaje con cono de cola que sube
    d.polygon([(X(.20), top), (X(.04), top + int(r * .25)), (X(.025), cy - int(r * .05)), (X(.20), cy + r)], fill=bl)
    d.rounded_rectangle([X(.16), top, X(.90), cy + r], radius=r, fill=bl)
    d.ellipse([X(.80), top, X(.985), cy + r], fill=bl)
    d.rectangle([X(.80), top, X(.89), cy + r], fill=bl)
    # motor de cola: góndola encima del fuselaje (la deriva arranca de ella) unida por un carenado
    d.polygon([(X(.10), top + int(r * .2)), (X(.12), top - X(.035)), (X(.24), top - X(.035)), (X(.27), top + int(r * .2))], fill=bl)
    d.rounded_rectangle([X(.095), top - X(.068), X(.27), top - X(.018)], radius=X(.024), fill=(222, 228, 236, 255))
    d.ellipse([X(.255), top - X(.068), X(.282), top - X(.018)], fill=(200, 206, 214, 255))
    d.ellipse([X(.262), top - X(.060), X(.280), top - X(.026)], fill=os_)
    d.rectangle([X(.085), top - X(.060), X(.10), top - X(.026)], fill=(110, 118, 128, 255))
    # sombra del vientre
    sh = Image.new('L', (L, Hs), 0); ds = ImageDraw.Draw(sh)
    for k in range(r):
        ds.line([(X(.03), cy + k), (X(.95), cy + k)], fill=int(70 * k / r))
    im.paste((150, 160, 175, 255), (0, 0), ImageChops.multiply(sh, im.getchannel('A')))
    # franja de librea, filete cian y ventanillas
    d.polygon([(X(.20), cy - int(r * .30)), (X(.93), cy - int(r * .30)), (X(.97), cy - int(r * .05)), (X(.20), cy - int(r * .05))], fill=azul)
    d.rectangle([X(.20), cy - int(r * .01), X(.95), cy + int(r * .07)], fill=(63, 208, 255, 255))
    for k in range(52):
        wx = X(.83) - k * X(.0118)
        if wx < X(.22):
            break
        d.rounded_rectangle([wx, cy - int(r * .62), wx + X(.0052), cy - int(r * .42)], radius=3, fill=(28, 36, 48, 255))
    d.polygon([(X(.915), cy - int(r * .62)), (X(.955), cy - int(r * .50)), (X(.962), cy - int(r * .36)), (X(.905), cy - int(r * .38))], fill=(20, 26, 36, 255))
    for xd in (X(.86), X(.62), X(.40), X(.24)):
        d.rounded_rectangle([xd, cy - int(r * .80), xd + X(.011), cy + int(r * .30)], radius=3, outline=(160, 168, 180, 255), width=3)
    # ala (borde visible) y motor colgado con su pilón
    d.polygon([(X(.62), cy + int(r * .45)), (X(.40), cy + int(r * .78)), (X(.43), cy + int(r * .92)), (X(.66), cy + int(r * .62))], fill=(160, 168, 180, 255))
    d.polygon([(X(.56), cy + int(r * .55)), (X(.60), cy + int(r * .55)), (X(.62), cy + int(r * 1.0)), (X(.55), cy + int(r * 1.0))], fill=gr)
    d.rounded_rectangle([X(.50), cy + int(r * .95), X(.665), cy + int(r * 1.65)], radius=int(r * .33), fill=(214, 220, 228, 255))
    d.ellipse([X(.648), cy + int(r * .95), X(.678), cy + int(r * 1.65)], fill=os_)
    d.rectangle([X(.50), cy + int(r * 1.15), X(.52), cy + int(r * 1.45)], fill=(120, 128, 138, 255))
    im = im.filter(ImageFilter.GaussianBlur(0.7)).resize((largo, int(Hs / S)), Image.LANCZOS)
    return im


@lru_cache(None)
def bimotor_sprite(largo=1100, librea=(26, 64, 132), cola=None, flaps=0.0):
    """Perfil lateral de un bimotor de pasillo único (familia A320 / A220): dos motores bajo las alas, cola baja.
    Librea genérica (sin logotipos). flaps 0–1 dibuja el flap del borde de salida desplegado."""
    S = 2; L = largo * S; Hs = int(L * 0.42)
    im = Image.new('RGBA', (L, Hs), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cy = int(Hs * 0.70); r = int(L * 0.054); top = cy - r
    X = lambda f: int(L * f)
    bl = (242, 244, 247, 255); gr = (178, 187, 198, 255); os_ = (36, 44, 56, 255)
    col = (cola or librea) + (255,); azul = librea + (255,)
    d.polygon([(X(.10), cy - int(r * .1)), (X(.012), cy - int(r * .6)), (X(.05), cy - int(r * .6)), (X(.17), cy - int(r * .05))], fill=(150, 160, 172, 255))
    d.polygon([(X(.20), top + 4), (X(.085), top - X(.15)), (X(.04), top - X(.15)), (X(.06), top + 4)], fill=col)
    d.polygon([(X(.20), top), (X(.035), top + int(r * .35)), (X(.022), cy - int(r * .05)), (X(.20), cy + r)], fill=bl)
    d.rounded_rectangle([X(.16), top, X(.90), cy + r], radius=r, fill=bl)
    d.ellipse([X(.80), top, X(.985), cy + r], fill=bl)
    d.rectangle([X(.80), top, X(.89), cy + r], fill=bl)
    sh = Image.new('L', (L, Hs), 0); ds = ImageDraw.Draw(sh)
    for k in range(r):
        ds.line([(X(.03), cy + k), (X(.95), cy + k)], fill=int(70 * k / r))
    im.paste((150, 160, 175, 255), (0, 0), ImageChops.multiply(sh, im.getchannel('A')))
    d.rectangle([X(.20), cy - int(r * .02), X(.95), cy + int(r * .10)], fill=azul)
    for k in range(48):
        wx = X(.83) - k * X(.0125)
        if wx < X(.22):
            break
        d.rounded_rectangle([wx, cy - int(r * .55), wx + X(.0055), cy - int(r * .33)], radius=3, fill=(28, 36, 48, 255))
    d.polygon([(X(.915), cy - int(r * .58)), (X(.955), cy - int(r * .46)), (X(.962), cy - int(r * .32)), (X(.905), cy - int(r * .34))], fill=(20, 26, 36, 255))
    for xd in (X(.86), X(.60), X(.26)):
        d.rounded_rectangle([xd, cy - int(r * .78), xd + X(.011), cy + int(r * .28)], radius=3, outline=(160, 168, 180, 255), width=3)
    # ala y flap
    d.polygon([(X(.60), cy + int(r * .40)), (X(.40), cy + int(r * .72)), (X(.43), cy + int(r * .88)), (X(.64), cy + int(r * .58))], fill=(160, 168, 180, 255))
    if flaps > 0:
        fa = flaps
        d.polygon([(X(.40), cy + int(r * .72)), (X(.43), cy + int(r * .88)), (X(.43) - X(.04 * fa), cy + int(r * (0.88 + 0.55 * fa))),
                   (X(.40) - X(.045 * fa), cy + int(r * (0.72 + 0.50 * fa)))], fill=(140, 148, 160, 255))
    # motor bajo el ala
    d.polygon([(X(.54), cy + int(r * .55)), (X(.58), cy + int(r * .55)), (X(.60), cy + int(r * 1.0)), (X(.53), cy + int(r * 1.0))], fill=gr)
    d.rounded_rectangle([X(.49), cy + int(r * .95), X(.64), cy + int(r * 1.75)], radius=int(r * .38), fill=(214, 220, 228, 255))
    d.ellipse([X(.625), cy + int(r * .95), X(.655), cy + int(r * 1.75)], fill=os_)
    d.rectangle([X(.49), cy + int(r * 1.15), X(.51), cy + int(r * 1.55)], fill=(120, 128, 138, 255))
    im = im.filter(ImageFilter.GaussianBlur(0.7)).resize((largo, int(Hs / S)), Image.LANCZOS)
    return im


LIBREAS = {'a319': ((255, 102, 0), (255, 102, 0)), 'a220': ((40, 70, 60), (46, 120, 90)), 'b777': ((30, 50, 110), (30, 50, 110)),
           'lj60': ((60, 60, 70), (60, 60, 70))}
SPRITES = {'dc10': lambda: avion_sprite(), 'a319': lambda: bimotor_sprite(librea=(255, 102, 0), cola=(255, 102, 0)),
           'a319_flaps': lambda: bimotor_sprite(librea=(255, 102, 0), cola=(255, 102, 0), flaps=1.0),
           'a220': lambda: bimotor_sprite(librea=(40, 70, 60), cola=(46, 120, 90)),
           'b777': lambda: bimotor_sprite(librea=(30, 50, 110), cola=(30, 50, 110)),   # genérico, sin librea real
           'lj60': lambda: bimotor_sprite(librea=(60, 60, 70), cola=(60, 60, 70))}


@lru_cache(None)
def logo_img(tam):
    lg = Image.open(LOGO).convert('RGBA')
    return lg.resize((tam, int(tam * lg.height / lg.width)), Image.LANCZOS)


@lru_cache(None)
def avion_logo_sprite(largo=760):
    """Avión de dibujos del canal con el piloto del logo en la cabina (morro a la derecha)."""
    S = 2; L = largo * S; Hs = int(L * 0.62)
    im = Image.new('RGBA', (L, Hs), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cy = int(Hs * 0.62); r = int(L * .12)
    ln = (10, 14, 20, 255); bl = (250, 252, 255, 255); cy_c = (63, 208, 255, 255)
    # cola
    d.polygon([(int(L * .1), cy - int(r * .3)), (int(L * .02), cy - int(r * 1.9)), (int(L * .16), cy - int(r * 1.9)), (int(L * .30), cy - int(r * .5))], fill=cy_c, outline=ln, width=10)
    # fuselaje regordete
    d.rounded_rectangle([int(L * .08), cy - r, int(L * .86), cy + r], radius=r, fill=bl, outline=ln, width=12)
    d.ellipse([int(L * .70), cy - r, int(L * .98), cy + r], fill=bl, outline=ln, width=12)
    d.rectangle([int(L * .72), cy - r + 12, int(L * .86), cy + r - 12], fill=bl)
    d.pieslice([int(L * .82), cy - int(r * .7), int(L * .98), cy + int(r * .7)], -90, 90, fill=cy_c)
    d.rectangle([int(L * .12), cy + int(r * .15), int(L * .80), cy + int(r * .38)], fill=cy_c)
    # ala
    d.polygon([(int(L * .40), cy + int(r * .3)), (int(L * .30), cy + int(r * 1.5)), (int(L * .46), cy + int(r * 1.5)), (int(L * .60), cy + int(r * .3))], fill=(215, 225, 235, 255), outline=ln, width=10)
    # cabina burbuja
    d.ellipse([int(L * .44), cy - int(r * 2.2), int(L * .78), cy - int(r * .2)], fill=(150, 220, 255, 140), outline=ln, width=10)
    im = im.resize((largo, int(Hs / S)), Image.LANCZOS)
    cab = logo_img(int(largo * .19))
    im.alpha_composite(cab, (int(largo * .515), int(Hs / S * .62 - (r / S) * 2.15)))
    # reflejo de la burbuja por encima del piloto
    d2 = ImageDraw.Draw(im)
    d2.arc([int(largo * .45), int(Hs / S * .62 - r / S * 2.1), int(largo * .77), int(Hs / S * .62 - r / S * .25)], 200, 250, fill=(255, 255, 255, 200), width=6)
    return im


def suave(t):
    t = cl(t); return t * t * (3 - 2 * t)


def pegar_rot(base, spr, cx, cy, ang=0.0, esc=1.0):
    s = spr if esc == 1 else spr.resize((max(1, int(spr.width * esc)), max(1, int(spr.height * esc))), Image.BILINEAR)
    if ang:
        s = s.rotate(ang, resample=Image.BICUBIC, expand=True)
    base.paste(s, (int(cx - s.width / 2), int(cy - s.height / 2)), s)


# ------------------------------------------------------------------ escena de vuelo (vista lateral con paralaje)
def _cielo(modo):
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    if modo == 'bajo_nubes':
        a = np.array([150, 158, 168], np.float32); b = np.array([214, 220, 228], np.float32)
    elif modo == 'nubes_arriba':
        a = np.array([40, 92, 160], np.float32); b = np.array([170, 205, 235], np.float32)
    elif modo == 'noche':
        a = np.array([6, 12, 24], np.float32); b = np.array([22, 40, 66], np.float32)
    else:
        a = np.array([60, 120, 190], np.float32); b = np.array([190, 215, 235], np.float32)
    return a + (b - a) * y


_CIELOS = {}


def escena_vuelo(img, u, D, p):
    """p: modo ('oceano'|'nubes_arriba'|'bajo_nubes'|'despegue'|'noche'), whiteout (0–1 o (a,b) animado),
    monte (x0,x1 recorrido de la ladera, opcional), avion=(x0,y0,x1,y1) en fracciones, esc, inclin, vel, etiquetas"""
    modo = p.get('modo', 'oceano')
    if modo not in _CIELOS:
        _CIELOS[modo] = _cielo(modo)
    a = _CIELOS[modo].repeat(W, axis=1).copy() if False else np.broadcast_to(_CIELOS[modo], (H, W, 3)).copy()
    k = u / max(D, 0.01)
    vel = p.get('vel', 900)
    wo = p.get('whiteout', 0.0)
    if isinstance(wo, (tuple, list)):
        wo = wo[0] + (wo[1] - wo[0]) * ease(cl(k))
    horizonte = int(H * p.get('horizonte', 0.62))
    # suelo
    if modo in ('oceano', 'nubes_arriba', 'bajo_nubes', 'despegue', 'noche'):
        ts = _scroll(tex_suelo(), u * vel * 0.9)[: H - horizonte]
        hh = H - horizonte
        prof = np.linspace(0.3, 1.0, hh, dtype=np.float32)[:, None]
        if modo == 'oceano':
            base = np.array([22, 58, 96], np.float32); luz = np.array([90, 140, 180], np.float32)
            g = base + (luz - base) * (ts[:hh, :, None] ** 2.2) * prof[..., None]
        elif modo == 'nubes_arriba':
            base = np.array([200, 210, 225], np.float32); luz = np.array([255, 255, 255], np.float32)
            g = base + (luz - base) * (ts[:hh, :, None] ** 0.8)
        elif modo == 'noche':
            base = np.array([8, 16, 28], np.float32); g = base + 20 * ts[:hh, :, None]
        else:   # nieve
            base = np.array([214, 222, 232], np.float32); luz = np.array([246, 249, 252], np.float32)
            g = base + (luz - base) * (0.6 + 0.4 * ts[:hh, :, None]) * (1 - 0.25 * (1 - prof[..., None]))
        a[horizonte:] = g
    # techo de nubes / mar de nubes
    tn = _scroll(tex_nubes(), u * vel * 0.25)
    if modo == 'bajo_nubes':
        hn = int(H * 0.30); m = tn[:hn]
        nub = np.array([168, 174, 184], np.float32) + 40 * m[..., None]
        alfa = np.clip(1.15 - np.linspace(0, 1.2, hn, dtype=np.float32)[:, None] - (1 - m) * 0.35, 0, 1)[..., None]
        a[:hn] = a[:hn] * (1 - alfa) + nub * alfa
    elif modo in ('oceano', 'despegue'):
        hn = int(H * 0.45); m = tn[:hn]
        alfa = np.clip((m - 0.55) * 2.2, 0, 0.85)[..., None]
        a[:hn] = a[:hn] * (1 - alfa) + 250 * alfa
    # montaña (volcán) que entra por la derecha; su contraste baja con el whiteout
    if p.get('monte'):
        mx0, mx1 = p['monte']
        cx = W * (mx0 + (mx1 - mx0) * ease(cl(k)))
        pts_x = np.arange(W)
        alt = np.clip(1 - np.abs(pts_x - cx) / (W * 0.55), 0, 1) ** 1.3 * H * 0.55
        top = horizonte - alt
        ys = np.arange(H)[:, None]
        mask = (ys >= top[None, :]) & (ys < horizonte + 4)
        lado = (pts_x[None, :] > cx).astype(np.float32)           # ladera en sombra a la derecha
        tono = np.array([150, 162, 178], np.float32) * (1 - wo) + np.array([234, 238, 243], np.float32) * wo
        luz = np.array([244, 247, 250], np.float32)
        col = luz * (1 - lado[..., None]) + tono * lado[..., None]
        col = np.broadcast_to(col, (H, W, 3))
        a = np.where(mask[..., None], col, a)
    if wo > 0:   # todo tiende a blanco uniforme: desaparecen los contrastes
        a = a * (1 - wo * 0.85) + np.array([236, 240, 245], np.float32) * wo * 0.85
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, 'RGBA')
    if modo == 'despegue':   # pista y siluetas de ciudad
        for i in range(8):
            x = (i * 300 - u * vel * 1.4) % (W + 300) - 150
            d.rectangle([x, horizonte + 70, x + 120, horizonte + 80], fill=(240, 240, 240, 255))
        d.rectangle([0, horizonte + 40, W, horizonte + 110], fill=(70, 74, 80, 255))
    # partículas de velocidad
    rnd = random.Random(int(u * 10) // 3)
    for i in range(14 if modo != 'noche' else 6):
        y = rnd.uniform(H * 0.1, H * 0.95); x = (rnd.uniform(0, W) - u * vel * 2.2) % W
        d.line([(x, y), (x + 120, y)], fill=(255, 255, 255, 50), width=2)
    # avión
    if p.get('avion'):
        x0, y0, x1, y1 = p['avion']
        x = W * (x0 + (x1 - x0) * cl(k)); y = H * (y0 + (y1 - y0) * ease(cl(k))) + 6 * math.sin(u * 2.1)
        ang = p.get('inclin', 0) + 1.2 * math.sin(u * 1.3)
        pegar_rot(im, SPRITES[p.get('sprite', 'dc10')](), x, y, ang, p.get('esc', 0.9))
    if p.get('etiquetas'):
        for (t0, txt, xy, col) in p['etiquetas']:
            if u >= t0:
                kk = ease(cl((u - t0) / 0.3))
                ft = F(J.B6B, 34); tw = ft.getlength(txt)
                x, y = W * xy[0], H * xy[1]
                d.rectangle([x - 16, y - 10, x + tw + 16, y + 52], fill=NAVY + (int(210 * kk),))
                d.rectangle([x - 16, y - 10, x - 8, y + 52], fill=col + (int(255 * kk),))
                d.text((x, y), txt, font=ft, fill=WHT + (int(255 * kk),))
    out = im
    a_ = fade(u, D, p.get('fi', 0.25), 0.25)
    out = Image.blend(img, out, a_) if a_ < 1 else out
    return J.recreacion(out, u, D, {'texto': p.get('rec', REC)})


# ------------------------------------------------------------------ vista por el parabrisas
def pov(img, u, D, p):
    """p: whiteout (a,b), monte (escala inicial, final) o None, horizonte, texto_esperado"""
    k = cl(u / max(D, 0.01))
    wo = p.get('whiteout', (0.0, 0.0)); wo = wo[0] + (wo[1] - wo[0]) * ease(k)
    hz = int(H * 0.50)
    a = np.zeros((H, W, 3), np.float32)
    y = np.linspace(0, 1, hz, dtype=np.float32)[:, None, None]
    a[:hz] = np.array([168, 176, 186], np.float32) + (np.array([218, 224, 232], np.float32) - np.array([168, 176, 186], np.float32)) * y
    # nieve en perspectiva con vetas que vienen hacia la cámara
    yy = np.arange(H - hz, dtype=np.float32)[:, None] + 1
    z = 1.0 / yy * 400
    xx = (np.arange(W, dtype=np.float32)[None, :] - W / 2) * z / 400
    vet = (np.sin((z * 3 + u * 9) * 2.0) * 0.5 + 0.5) * np.clip(1 - z / 60, 0, 1)
    vet2 = (np.sin(xx * 2.5 + np.sin(z * 0.7) * 2) * 0.5 + 0.5)
    nieve = np.array([226, 232, 238], np.float32)[None, None] + (vet[..., None] * 14 + vet2[..., None] * 6 - 10)
    a[hz:] = nieve
    if p.get('monte'):
        s0, s1 = p['monte']; s = s0 + (s1 - s0) * ease(k)
        xs = np.arange(W)
        alt = np.clip(1 - np.abs(xs - W * 0.56) / (W * 0.62 * s), 0, 1) ** 1.25 * H * 0.27 * s
        top = hz - alt
        ys = np.arange(H)[:, None]
        mask = (ys >= top[None, :]) & (ys < hz + 2)
        sombra = np.clip((xs - W * 0.56) / (W * 0.3), 0, 1)[None, :, None]
        col = np.array([242, 245, 248], np.float32) * (1 - sombra) + np.array([150, 160, 176], np.float32) * sombra
        a = np.where(mask[..., None], np.broadcast_to(col, (H, W, 3)), a)
    if wo > 0:
        a = a * (1 - wo * 0.9) + np.array([232, 236, 241], np.float32) * wo * 0.9
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, 'RGBA')
    if p.get('revelar') is not None and u >= p['revelar']:       # «rayos X»: contorno rojo del volcán escondido
        kr = cl((u - p['revelar']) / 0.7)
        s_ = p['monte'][1] if p.get('monte') else 1.0
        xs = np.arange(0, W, 6)
        alt = np.clip(1 - np.abs(xs - W * 0.56) / (W * 0.62 * s_), 0, 1) ** 1.25 * H * 0.27 * s_
        pts = [(x, hz - a_) for x, a_ in zip(xs, alt) if a_ > 1]
        n = int(len(pts) * ease(kr))
        if n > 1:
            d.line(pts[:n], fill=RED + (255,), width=7)
            for q in pts[:n:12]:
                d.line([q, (q[0], hz)], fill=RED + (60,), width=2)
        if kr > 0.6:
            cima = min(pts, key=lambda q: q[1])
            d.text((cima[0] + 30, cima[1] - 70), '3.794 m', font=F(J.BCX, 90), fill=RED + (255,), stroke_width=5, stroke_fill=(0, 0, 0))
        ysc = int(hz - H * 0.45 + (H * 0.5) * kr)
        d.line([(0, ysc), (W, ysc)], fill=RED + (int(160 * (1 - kr)),), width=4)
    # marco del parabrisas y panel (genérico)
    d.polygon([(0, 0), (W, 0), (W, 150), (1450, 110), (470, 110), (0, 150)], fill=(16, 20, 26, 255))
    d.polygon([(0, H), (W, H), (W, 860), (1500, 900), (420, 900), (0, 860)], fill=(16, 20, 26, 255))
    d.line([(W / 2, 110), (W / 2, 900)], fill=(16, 20, 26, 255), width=30)
    for i, cx in enumerate((620, 800, 1120, 1300)):
        d.ellipse([cx - 60, 945, cx + 60, 1065], outline=(90, 100, 110, 255), width=4)
        ang = u * (0.6 + i * 0.3) + i
        d.line([(cx, 1005), (cx + 45 * math.cos(ang), 1005 + 45 * math.sin(ang))], fill=(230, 230, 230, 255), width=4)
    if p.get('texto'):
        d.text((W / 2, 935), p['texto'], font=F(J.B6B, 34), fill=AMB + (255,), anchor='mm')
    out = Image.blend(img, im, fade(u, D, 0.25, 0.25)) if fade(u, D, 0.25, 0.25) < 1 else im
    return J.recreacion(out, u, D, {'texto': p.get('rec', 'RECREACIÓN · ESQUEMA')})


# ------------------------------------------------------------------ cabina e instrumentos
def _horizonte_art(d, cx, cy, r, banco, cabeceo):
    """Horizonte artificial: cielo azul / tierra marrón girando."""
    m = Image.new('L', (int(2 * r), int(2 * r)), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * r - 1, 2 * r - 1], fill=255)
    bola = Image.new('RGB', (int(4 * r), int(4 * r)), (40, 120, 200)); db = ImageDraw.Draw(bola)
    db.rectangle([0, 2 * r + cabeceo, 4 * r, 4 * r], fill=(140, 92, 50)); db.line([(0, 2 * r + cabeceo), (4 * r, 2 * r + cabeceo)], fill=(255, 255, 255), width=4)
    for k in (-2, -1, 1, 2):
        db.line([(2 * r - 30, 2 * r + cabeceo + k * 28), (2 * r + 30, 2 * r + cabeceo + k * 28)], fill=(255, 255, 255), width=2)
    bola = bola.rotate(banco, resample=Image.BILINEAR).crop((r, r, 3 * r, 3 * r))
    return bola, m


def cabina(img, u, D, p):
    """Panel de instrumentos. p: alt=(a,b) pies, banco=(a,b) grados, alarma=t (s) o None, cantos=[(t,'500')], fuera_wo"""
    k = cl(u / max(D, 0.01))
    im = Image.new('RGB', (W, H), (22, 26, 32)); d = ImageDraw.Draw(im, 'RGBA')
    # parabrisas arriba con lo de fuera (blanco difuso)
    wo = p.get('fuera_wo', 0.7)
    fuera = int(200 + 40 * wo)
    d.polygon([(260, 0), (W - 260, 0), (W - 360, 300), (360, 300)], fill=(fuera - 20, fuera - 15, fuera - 8, 255))
    d.rectangle([360, 180, W - 360, 300], fill=(fuera, fuera + 3, fuera + 8, 255))
    d.line([(W / 2, 0), (W / 2, 300)], fill=(14, 16, 20, 255), width=24)
    d.rectangle([0, 300, W, 340], fill=(12, 14, 18, 255))
    # instrumentos
    banco = p.get('banco', (0, 0)); bn = banco[0] + (banco[1] - banco[0]) * ease(k) + 2 * math.sin(u * 1.7)
    bola, m = _horizonte_art(d, 0, 0, 170, bn, int(10 * math.sin(u * 0.8)))
    im.paste(bola, (W // 2 - 170, 470), m)
    d.ellipse([W // 2 - 175, 465, W // 2 + 175, 815], outline=(80, 88, 98, 255), width=8)
    d.line([(W // 2 - 90, 640), (W // 2 - 25, 640)], fill=AMB + (255,), width=8); d.line([(W // 2 + 25, 640), (W // 2 + 90, 640)], fill=AMB + (255,), width=8)
    alt = p.get('alt', (1500, 1500)); v = alt[0] + (alt[1] - alt[0]) * ease(k)
    for (cx, et, val, mx) in ((520, 'ALT', v, 10000), (1400, 'VEL', 260, 500)):
        d.ellipse([cx - 160, 480, cx + 160, 800], fill=(10, 12, 14, 255), outline=(80, 88, 98, 255), width=8)
        for t in range(10):
            a_ = -math.pi / 2 + t * 2 * math.pi / 10
            d.line([(cx + 130 * math.cos(a_), 640 + 130 * math.sin(a_)), (cx + 150 * math.cos(a_), 640 + 150 * math.sin(a_))], fill=(220, 220, 220, 255), width=4)
        a_ = -math.pi / 2 + (val % 1000 / 1000 if et == 'ALT' else val / mx) * 2 * math.pi
        d.line([(cx, 640), (cx + 120 * math.cos(a_), 640 + 120 * math.sin(a_))], fill=(255, 255, 255, 255), width=7)
        d.text((cx, 700), et, font=F(J.B6B, 28), fill=GRY + (255,), anchor='mm')
        if et == 'ALT':
            d.rectangle([cx - 80, 560, cx + 80, 600], fill=(0, 0, 0, 255)); d.text((cx, 580), f"{int(v):,}".replace(',', '.') + ' FT', font=F(J.B6B, 26), fill=WHT + (255,), anchor='mm')
    # aviso de terreno
    ta = p.get('alarma')
    if ta is not None and u >= ta:
        parp = int(u * 4) % 2 == 0
        d.rounded_rectangle([W // 2 - 220, 860, W // 2 + 220, 960], 10, fill=((200, 30, 30, 255) if parp else (60, 10, 10, 255)))
        d.text((W // 2, 910), p.get('alarma_txt', 'ALERTA DE TERRENO'), font=F(J.B6B, 40), fill=WHT + (255,), anchor='mm')
    for (tc, txt) in p.get('cantos', []):
        if tc <= u < tc + 1.6:
            kk = ease_back(cl((u - tc) / 0.3))
            d.text((W // 2, 400), txt, font=F(J.BCX, int(150 * kk) + 1), fill=AMB + (255,), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0))
    out = Image.blend(img, im, fade(u, D, 0.25, 0.25)) if fade(u, D, 0.25, 0.25) < 1 else im
    return J.recreacion(out, u, D, {'texto': 'RECREACIÓN · ESQUEMA DE CABINA'})


# ------------------------------------------------------------------ terminal de la época (ámbar)
def terminal79(img, u, D, p):
    """p: lineas=[str], cambio=(indice, texto_nuevo, t), titulo"""
    im = Image.new('RGB', (W, H), (14, 10, 6)); d = ImageDraw.Draw(im, 'RGBA')
    # cinta de datos girando (dos bobinas)
    for cx in (180, 380):
        d.ellipse([cx - 80, 120, cx + 80, 280], outline=(120, 110, 90, 255), width=8)
        for s in range(3):
            a_ = u * 3 + s * 2.09
            d.line([(cx, 200), (cx + 70 * math.cos(a_), 200 + 70 * math.sin(a_))], fill=(120, 110, 90, 255), width=6)
    # pantalla CRT
    x0, y0, x1, y1 = 560, 120, W - 140, H - 140
    d.rounded_rectangle([x0 - 30, y0 - 30, x1 + 30, y1 + 30], 40, fill=(30, 26, 22, 255))
    d.rounded_rectangle([x0, y0, x1, y1], 30, fill=(24, 14, 4, 255))
    ambar = (255, 176, 40)
    ft = F(J.B6B, 38)
    d.text((x0 + 50, y0 + 40), p.get('titulo', 'PLAN DE VUELO · TE901'), font=ft, fill=ambar + (255,))
    t_esc = 0.4
    for i, ln in enumerate(p['lineas']):
        ti = t_esc + i * 0.35
        if u < ti:
            break
        txt = ln
        cam = p.get('cambio')
        if cam and i == cam[0] and u >= cam[2]:
            kk = cl((u - cam[2]) / 0.8)
            if kk < 0.5:
                txt = ln[:int(len(ln) * (1 - kk * 2))]
            else:
                txt = cam[1][:int(len(cam[1]) * (kk - 0.5) * 2)]
            col = (255, 90, 90)
        else:
            col = ambar
        d.text((x0 + 50, y0 + 120 + i * 62), J.escribir(txt, u - ti, 45), font=F(J.B6, 34), fill=col + (255,))
    # líneas de barrido y brillo
    sc = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sc)
    for yy in range(y0, y1, 4):
        ds.line([(x0, yy), (x1, yy)], fill=(0, 0, 0, 50))
    im.paste(sc, (0, 0), sc)
    glow = im.filter(ImageFilter.GaussianBlur(6)); im = ImageChops.screen(im, ImageEnhance.Brightness(glow).enhance(0.5))
    out = Image.blend(img, im, fade(u, D, 0.25, 0.25)) if fade(u, D, 0.25, 0.25) < 1 else im
    return J.recreacion(out, u, D, {'texto': 'RECREACIÓN · ESQUEMA'})


# ------------------------------------------------------------------ mapa en la mesa de casa
@lru_cache(None)
def _mesa():
    r = np.random.default_rng(2); n = _ruido(W, H, ((3, .4), (40, .3), (200, .3)), 9)
    vet = (np.sin(np.linspace(0, 60, W)[None, :] + n * 6) * 0.5 + 0.5)
    a = np.array([92, 58, 32], np.float32) + (vet[..., None] * 40 - 10)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def mapa_casa(img, u, D, p):
    """p: tachar (t) opcional"""
    k = cl(u / max(D, 0.01))
    im = _mesa().copy(); d = ImageDraw.Draw(im, 'RGBA')
    zx = 1 + 0.06 * k
    px0, py0, px1, py1 = 260, 110, W - 260, H - 110
    d.rectangle([px0 + 14, py0 + 18, px1 + 14, py1 + 18], fill=(0, 0, 0, 90))
    d.rectangle([px0, py0, px1, py1], fill=(232, 226, 204, 255))
    for x in range(px0, px1, 90):
        d.line([(x, py0), (x, py1)], fill=(190, 184, 160, 255), width=1)
    for y in range(py0, py1, 90):
        d.line([(px0, y), (px1, y)], fill=(190, 184, 160, 255), width=1)
    P = J.Proy(166.4, -77.45, 520, (px0 + px1) / 2, (py0 + py1) / 2 + 40)
    d.polygon([P(*q) for q in J.VICTORIA], fill=(214, 206, 180, 255), outline=(120, 110, 90, 255))
    d.polygon([P(*q) for q in J.ROSS], fill=(214, 206, 180, 255), outline=(120, 110, 90, 255))
    x, y = P(*J.EREBUS); d.polygon([(x, y - 16), (x + 14, y + 10), (x - 14, y + 10)], outline=(120, 40, 30, 255), width=3)
    d.text((x + 22, y - 16), 'Erebus', font=F(J.B6, 26), fill=(90, 70, 50, 255))
    # trazo a lápiz de la ruta de la reunión
    seg = [P(*q) for q in J.RUTA_REUNION]
    Ls = [math.dist(a, b) for a, b in zip(seg, seg[1:])]; tot = sum(Ls) * ease(cl(u / max(D * 0.6, 0.1))); acc = 0; ult = seg[0]
    for (a, b), l in zip(zip(seg, seg[1:]), Ls):
        if acc >= tot:
            break
        f = min(1, (tot - acc) / l); ult = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        d.line([a, ult], fill=(50, 50, 60, 255), width=5); acc += l
    # lápiz
    d.polygon([(ult[0], ult[1]), (ult[0] + 30, ult[1] - 18), (ult[0] + 260, ult[1] - 160), (ult[0] + 240, ult[1] - 190), (ult[0] + 12, ult[1] - 42)], fill=(230, 180, 40, 255), outline=(60, 40, 20, 255))
    if p.get('tachar') is not None and u > p['tachar']:
        kk = ease(cl((u - p['tachar']) / 0.5))
        s0, s1 = seg[0], seg[-1]
        d.line([s0, (s0[0] + (s1[0] - s0[0]) * kk, s0[1] + (s1[1] - s0[1]) * kk)], fill=(220, 30, 30, 200), width=14)
    # luz cálida de lámpara
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.ogrid[0:H, 0:W]
    lz = np.exp(-(((xx - W * 0.35) / (W * 0.6)) ** 2 + ((yy - H * 0.3) / (H * 0.7)) ** 2))[..., None]
    a = a * (0.45 + 0.75 * lz) + np.array([30, 18, 0]) * lz
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    im = im.resize((int(W * zx), int(H * zx)), Image.BILINEAR).crop((int((W * zx - W) / 2), int((H * zx - H) / 2), int((W * zx - W) / 2) + W, int((H * zx - H) / 2) + H))
    out = Image.blend(img, im, fade(u, D, 0.3, 0.3)) if fade(u, D, 0.3, 0.3) < 1 else im
    return J.recreacion(out, u, D, {'texto': 'RECREACIÓN · ILUSTRATIVO'})


# ------------------------------------------------------------------ ventanilla de pasajero con fotos
def ventanilla(img, u, D, p):
    """p: flashes=[t...], whiteout (0–1)"""
    k = cl(u / max(D, 0.01))
    fuera = escena_vuelo(Image.new('RGB', (W, H)), u + 3, D + 6, {'modo': 'bajo_nubes', 'whiteout': p.get('whiteout', 0.2), 'vel': 300, 'rec': ''})
    fuera = fuera.resize((int(W * 1.3), int(H * 1.3))).crop((int(W * .15), int(H * .15), int(W * .15) + W, int(H * .15) + H))
    fuera = ImageEnhance.Contrast(fuera).enhance(1.6 - 0.8 * p.get('whiteout', 0.2))
    dg = ImageDraw.Draw(fuera, 'RGBA')
    for i in range(7):     # vetas de nieve que pasan
        yv = H * 0.62 + i * 40; xv = (i * 380 - u * 700) % (W + 400) - 200
        dg.line([(xv, yv), (xv + 260, yv + 6)], fill=(170, 182, 196, 120), width=5)
    dfu = ImageDraw.Draw(fuera, 'RGBA')
    dfu.polygon([(W * .30, H * .78), (W * .95, H * .60), (W * .98, H * .64), (W * .32, H * .86)], fill=(205, 210, 218, 255))
    dfu.line([(W * .32, H * .86), (W * .98, H * .64)], fill=(120, 128, 140, 255), width=5)
    im = Image.new('RGB', (W, H), (196, 200, 206)); d = ImageDraw.Draw(im, 'RGBA')
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rounded_rectangle([W / 2 - 330, H / 2 - 420, W / 2 + 330, H / 2 + 420], 260, fill=255)
    im.paste(fuera, (0, 0), m)
    d.rounded_rectangle([W / 2 - 360, H / 2 - 450, W / 2 + 360, H / 2 + 450], 290, outline=(230, 232, 236, 255), width=40)
    d.rounded_rectangle([W / 2 - 330, H / 2 - 420, W / 2 + 330, H / 2 + 420], 260, outline=(150, 156, 164, 255), width=8)
    for tf in p.get('flashes', []):
        if 0 <= u - tf < 0.25:
            im = Image.blend(im, Image.new('RGB', (W, H), (255, 255, 255)), 0.75 * (1 - (u - tf) / 0.25))
    out = Image.blend(img, im, fade(u, D, 0.25, 0.25)) if fade(u, D, 0.25, 0.25) < 1 else im
    return J.recreacion(out, u, D, {'texto': 'RECREACIÓN · ANIMACIÓN'})


# ------------------------------------------------------------------ palabra clave
def palabra(img, u, D, p):
    """Palabra(s) clave con golpe: entra grande, se asienta; caja con barrido cian. p: texto, color, y, size"""
    L, d = J.capa(); a = fade(u, D, 0.01, 0.25)
    k = ease_back(cl(u / 0.28))
    size = int(p.get('size', 190) * (1.35 - 0.35 * k))
    ft = F(J.BCX, size); t = p['texto']; tw = ft.getlength(t)
    y = p.get('y', H * 0.42)
    bw = tw * ease(cl((u - 0.05) / 0.25))
    d.rectangle([W / 2 - tw / 2 - 30, y - size * 0.62, W / 2 - tw / 2 - 30 + bw + 60, y + size * 0.62], fill=NAVY + (200,))
    d.rectangle([W / 2 - tw / 2 - 30, y + size * 0.58, W / 2 - tw / 2 - 30 + bw + 60, y + size * 0.64], fill=p.get('color', CYAN) + (255,))
    d.text((W / 2, y), t, font=ft, fill=WHT + (255,), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0))
    return J.pegar(img, L, a)


# ------------------------------------------------------------------ logo: bienvenida con pancarta
def bienvenida(img, u, D, p):
    """El avión del piloto cruza remolcando la pancarta «JAGER AVIACIÓN»."""
    L, d = J.capa(); k = cl(u / max(D, 0.01))
    x = -700 + (W + 2300) * suave(k)
    y = H * 0.32 + 18 * math.sin(u * 3)
    spr = avion_logo_sprite(560)
    # pancarta ondeando
    bw, bh = 760, 150; bx = x - 560 - bw
    pts_top = [(bx + i * bw / 20, y - bh / 2 + 10 * math.sin(u * 6 + i * 0.6)) for i in range(21)]
    pts_bot = [(q[0], q[1] + bh) for q in pts_top]
    d.polygon(pts_top + pts_bot[::-1], fill=(250, 250, 250, 255), outline=(10, 14, 20, 255))
    d.line([(bx + bw, y - bh / 2), (x - 250, y)], fill=(30, 30, 30, 255), width=4)
    d.text((bx + bw / 2, y + 4 * math.sin(u * 6 + 10 * 0.6)), 'JAGER AVIACIÓN', font=F(J.BCX, 96), fill=NAVY + (255,), anchor='mm')
    L.alpha_composite(spr, (int(x - spr.width / 2), int(y - spr.height * 0.62)))
    return J.pegar(img, L, fade(u, D, 0.01, 0.2))


# ------------------------------------------------------------------ transición con el logo: el avión pasa página
def tr_logo(a, b, k):
    """El avión del piloto cruza de izquierda a derecha; detrás de él (izquierda) ya está la escena nueva, separada por su estela."""
    x = -420 + (W + 840) * suave(k)
    m = np.zeros((H, W), np.float32)
    cols = np.arange(W)[None, :]
    yy = np.arange(H)[:, None]
    borde = x - 160 + 40 * np.sin(yy / 60.0 + k * 8)
    m = np.clip((borde - cols) / 60.0 + 0.5, 0, 1)
    A = np.asarray(a).astype(np.float32); B = np.asarray(b).astype(np.float32)
    out = A * (1 - m[..., None]) + B * m[..., None]
    estela = np.exp(-((cols - borde) / 45.0) ** 2)[..., None]
    out = out * (1 - estela * 0.85) + 250 * estela * 0.85
    im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert('RGBA')
    spr = avion_logo_sprite(620)
    im.alpha_composite(spr, (int(x - spr.width / 2), int(H * 0.5 - spr.height / 2 + 20 * math.sin(k * 6))))
    return im.convert('RGB')


ANIM = dict(vj_vuelo=escena_vuelo, vj_pov=pov, vj_cabina=cabina, vj_terminal=terminal79, vj_mapa_casa=mapa_casa,
            vj_ventanilla=ventanilla, vj_palabra=palabra, vj_bienvenida=bienvenida)
J.M.ANIM.update(ANIM)
J.M.CENTRALES |= {'vj_vuelo', 'vj_pov', 'vj_cabina', 'vj_terminal', 'vj_mapa_casa', 'vj_ventanilla', 'vj_palabra'}
J.TR_DUR['logo'] = 1.3
J.TR_FUNCS['logo'] = tr_logo

# escenas a pantalla completa con rótulos o palabras encima: conviven (no se cortan)
LLENAS = {'vj_vuelo', 'vj_pov', 'vj_cabina', 'vj_terminal', 'vj_mapa_casa', 'vj_ventanilla', 'ja_carta', 'ja_dos_rutas', 'ja_whiteout',
          'ja_radioalt', 'ja_espiral', 'ja_inercial', 'ja_reloj', 'ja_informe', 'ja_dos_informes', 'ja_ficha_avion', 'ja_balanza'}
ENCIMA = {'ja_rotulo', 'vj_palabra', 'ja_pregunta', 'ja_cifra'}
J.M.CONVIVEN |= {(a, b) for a in LLENAS for b in ENCIMA}
J.MotorJA.LLENAS = LLENAS
