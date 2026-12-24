"""Miniaturas por código (21/12/2026): polizones y MH370. A/B con promesas distintas y ≤ 3 palabras.
Uso: python3 miniaturas_ja2.py polizones DIR | mh370 DIR"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import miniaturas_ja as MJ
import tecnica_ja2 as T2, tecnica_ja3 as T3
from estilo_ja import ICE
W, H = 1920, 1080


def _guardar(im, out, nombre):
    ImageEnhance.Contrast(im).enhance(1.12).resize((1280, 720), Image.LANCZOS).save(os.path.join(out, nombre), quality=92)


def polizones(out):
    base = Image.new('RGB', (W, H))
    im = T2.tren(base, 1.7, 10, dict(fase='sube', titulo=' ')).convert('RGB').crop((420, 40, 1580, 692)).resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 230], fill=(8, 20, 34))
    MJ.texto(im, 'AQUÍ', 'DENTRO', (255, 64, 64), size=190)
    MJ.flecha(d, (760, 980), (1260, 760))
    MJ.rec(im); _guardar(im, out, 'polizones_A_aqui-dentro.jpg')
    # B: rueda escarchada gigante + −60 °C
    im = Image.new('RGB', (W, H), (8, 20, 34)); d = ImageDraw.Draw(im, 'RGBA')
    cx, cy, r = 700, 640, 400
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(24, 26, 30), outline=(200, 230, 255), width=14)
    d.ellipse([cx - 180, cy - 180, cx + 180, cy + 180], fill=(170, 180, 192))
    for j in range(6):
        a = j * math.pi / 3
        d.line([(cx, cy), (cx + 170 * math.cos(a), cy + 170 * math.sin(a))], fill=(110, 118, 130), width=14)
    for i in range(70):                       # escarcha
        a = i * 0.9; rr = r - 20 - (i * 37) % 120
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        d.line([(x - 14, y), (x + 14, y)], fill=(220, 240, 255, 200), width=4); d.line([(x, y - 14), (x, y + 14)], fill=(220, 240, 255, 200), width=4)
    F = ImageFont.truetype(MJ.FB, 230)
    d.text((1480, 640), '−60 °C', font=F, fill=ICE, anchor='mm', stroke_width=12, stroke_fill=(0, 0, 0))
    # 24/12: «11 HORAS» no lo sostienen las fuentes como tiempo escondido (solo el vuelo completo) → «SOBREVIVIÓ» (Muse)
    MJ.texto(im, '', 'SOBREVIVIÓ', (90, 230, 140), size=200)
    MJ.rec(im); _guardar(im, out, 'polizones_B_sobrevivio.jpg')


def mh370(out):
    base = Image.new('RGB', (W, H))
    im = T3.radar(base, 1.0, 10, dict(apaga=1.5, hora=' ')).convert('RGB').crop((760, 100, 1720, 640)).resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 230], fill=(4, 14, 10))
    MJ.texto(im, 'SE', 'APAGÓ', (255, 64, 64), size=200)
    MJ.flecha(d, (500, 950), (1020, 640))
    MJ.rec(im); _guardar(im, out, 'mh370_A_se-apago.jpg')
    im = T3.mapa(base, 7.5, 20, dict(fase='arcos', sur=True, titulo=' ', cams=[(0, 88, -16, 26)])).convert('RGB')
    d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 250], fill=(8, 20, 34))
    MJ.texto(im, '', '¿AQUÍ?', (255, 64, 64), size=210)
    MJ.flecha(d, (560, 760), (1180, 850))
    MJ.rec(im); _guardar(im, out, 'mh370_B_aqui.jpg')


if __name__ == '__main__':
    if sys.argv[1] in ('polizones', 'mh370'):
        {'polizones': polizones, 'mh370': mh370}[sys.argv[1]](sys.argv[2])


def reempaquetado(out_spanair, out_erebus):
    """21/12: reempaquetado de Spanair (publicado) y Erebus (sale el 22/12)."""
    import tecnica_ja as T, vuelo_ja as V
    from PIL import ImageFont
    base = Image.new('RGB', (W, H))
    im = T.ala(base, 3.0, 10, dict(etapas=[(0, 0)], bloqueado=0.5, aviso=' ')).convert('RGB').crop((60, 180, 1500, 990)).resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 240], fill=(8, 20, 34))
    MJ.texto(im, 'SIN', 'FLAPS', (255, 64, 64), size=200)
    MJ.rec(im); _guardar(im, out_spanair, 'spanair_A_sin-flaps.jpg')
    im = Image.new('RGB', (W, H), (8, 20, 34)); d = ImageDraw.Draw(im)
    for i in range(172):
        r, c = divmod(i, 29); x = 70 + c * 62; y = 330 + r * 118
        T2.silueta(d, x, y + 60, 50, (240, 240, 240) if i >= 154 else (200, 50, 50), 255)
    MJ.texto(im, 'SOLO 18', 'VIVOS', (240, 240, 240), size=190)
    _guardar(im, out_spanair, 'spanair_B_solo-18-vivos.jpg')
    im = V.cabina(base, 1.0, 10, dict(alarma=0.0, alarma_txt='PULL UP', fuera_wo=1.0)).convert('RGB')
    im = im.crop((280, 330, 1640, 1095)).resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 240], fill=(8, 20, 34))
    d.rectangle([0, H - 120, 1000, H], fill=(22, 26, 32))
    MJ.texto(im, '6', 'SEGUNDOS', (255, 64, 64), size=200)
    MJ.rec(im); _guardar(im, out_erebus, 'erebus_B_6-segundos.jpg')


if __name__ == '__main__' and sys.argv[1] == 'reempaquetado':
    reempaquetado(sys.argv[2], sys.argv[3])


def learjet(out):
    """Learjet 60 Florida (21/12): A «NO ESTABA» (FDR no instalado) · B «LE AVISARON» (tormenta en el radar)."""
    import random
    from estilo_ja import avion_icono
    im = Image.new('RGB', (W, H), (8, 20, 34)); d = ImageDraw.Draw(im, 'RGBA')
    # hueco vacío del FDR (contorno discontinuo) + grabadora naranja apartada y tachada
    x0, y0, x1, y1 = 300, 380, 980, 900
    for i in range(0, 2 * (x1 - x0) + 2 * (y1 - y0), 60):
        pass
    for x in range(x0, x1, 50):
        d.line([(x, y0), (x + 28, y0)], fill=(200, 210, 220), width=8); d.line([(x, y1), (x + 28, y1)], fill=(200, 210, 220), width=8)
    for y in range(y0, y1, 50):
        d.line([(x0, y), (x0, y + 28)], fill=(200, 210, 220), width=8); d.line([(x1, y), (x1, y + 28)], fill=(200, 210, 220), width=8)
    d.text(((x0 + x1) / 2, (y0 + y1) / 2), 'VACÍO', font=ImageFont.truetype(MJ.FB, 110), fill=(200, 210, 220), anchor='mm')
    bx, by = 1180, 420
    d.rounded_rectangle([bx, by, bx + 560, by + 420], 30, fill=(240, 110, 20), outline=(0, 0, 0), width=10)
    d.text((bx + 280, by + 150), 'FLIGHT DATA', font=ImageFont.truetype(MJ.FB, 64), fill=(20, 20, 20), anchor='mm')
    d.text((bx + 280, by + 240), 'RECORDER', font=ImageFont.truetype(MJ.FB, 64), fill=(20, 20, 20), anchor='mm')
    for j in range(4):
        d.rectangle([bx + 60 + j * 120, by + 320, bx + 120 + j * 120, by + 350], fill=(250, 230, 60))
    MJ.flecha(d, (1180, 980), (1000, 820))
    MJ.texto(im, 'NO', 'ESTABA', (255, 64, 64), size=200)
    MJ.rec(im); _guardar(im, out, 'learjet_A_no-estaba.jpg')
    # B: radar meteorológico
    im = Image.new('RGB', (W, H), (6, 14, 12)); d = ImageDraw.Draw(im, 'RGBA')
    cx, cy = W / 2, 1100
    for r in range(200, 1200, 200):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(60, 160, 90, 120), width=3)
    random.seed(4)
    for col, n, rr in (((40, 170, 70), 60, 120), ((230, 210, 40), 40, 80), ((230, 50, 40), 28, 55), ((200, 40, 180), 10, 30)):
        for _ in range(n):
            x = 1150 + random.gauss(0, 230 * rr / 120); y = 560 + random.gauss(0, 150 * rr / 120)
            d.ellipse([x - rr, y - rr * 0.7, x + rr, y + rr * 0.7], fill=col + (150,))
    for t in range(0, 600, 40):
        d.ellipse([300 + t - 6, 700 - t * 0.25 - 6, 300 + t + 6, 700 - t * 0.25 + 6], fill=(255, 255, 255, 230))
    avion_icono(d, 930, 545, 70, math.atan2(-0.25, 1) + math.pi / 2, (255, 255, 255))
    MJ.texto(im, 'LE', 'AVISARON', (255, 210, 60), size=200)
    MJ.rec(im); _guardar(im, out, 'learjet_B_le-avisaron.jpg')


if __name__ == '__main__' and sys.argv[1] == 'learjet':
    learjet(sys.argv[2])


def qantas(out):
    """Qantas 32 (21/12): A «+80 ALARMAS» (A380 con el motor 2 reventando) · B «NO SE APAGABA» (motor 1 girando)."""
    import tecnica_ja5 as Q5
    negro = Image.new('RGB', (W, H))
    fr = Q5.a380(negro, 1.65, 9.0, dict(estalla=1.4, titulo=''))
    im, _ = Q5._base()
    im.paste(fr.crop((0, 40, W, 1040)).resize((int(W * 0.92), int(1000 * 0.92))), (int(W * 0.04), 230))
    d = ImageDraw.Draw(im, 'RGBA')
    MJ.texto(im, '+80', 'ALARMAS', (255, 64, 64), size=210)
    MJ.rec(im); _guardar(im, out, 'qantas_A_80-alarmas.jpg')
    # B: el motor 1 visto de frente, girando (varias exposiciones para el desenfoque)
    acc = None
    for j in range(6):
        f = Q5.motor(negro, 3.0 + j * 0.012, 9.0, dict(titulo='', sub=''))
        acc = f if acc is None else Image.blend(acc, f, 1 / (j + 1))
    im, _ = Q5._base()
    im.paste(acc.crop((520, 140, 1400, 1000)).resize((826, 807)), (547, 250))
    MJ.texto(im, 'NO SE', 'APAGABA', (255, 196, 40), size=210)
    MJ.rec(im); _guardar(im, out, 'qantas_B_no-se-apagaba.jpg')


if __name__ == '__main__' and sys.argv[1] == 'qantas':
    qantas(sys.argv[2])


def ruidos(out):
    """Ruidos del avión (22/12): A «¿ES UN PERRO?» (avión con la onda del ladrido) · B «¿SE HA ROTO?» (el tren recogiéndose)."""
    import math as _m
    import tecnica_ja6 as R6, tecnica_ja2 as _T2, vuelo_ja as _V
    negro = Image.new('RGB', (W, H))
    im, d = R6._base()
    spr = _V.bimotor_sprite(librea=(30, 50, 110), cola=(30, 50, 110))
    spr = spr.resize((int(spr.width * 1.3), int(spr.height * 1.3)))
    im.paste(spr, (W // 2 - spr.width // 2, 300), spr)
    d = ImageDraw.Draw(im, 'RGBA')
    cy = 900
    pts = []
    for x in range(160, W - 160, 4):
        t = (x - 160) / 260
        env = max(0.0, _m.sin(t * _m.pi)) ** 6 if (t % 2) < 1 else 0.0
        pts.append((x, cy - 150 * env * _m.sin(x * 0.35)))
    d.line(pts, fill=(80, 220, 255), width=9)
    MJ.texto(im, '¿ES UN', 'PERRO?', (255, 196, 40), size=210)
    MJ.rec(im); _guardar(im, out, 'ruidos_A_es-un-perro.jpg')
    fr = _T2.tren(negro, 2.2, 9.0, dict(fase='sube', silueta=False, espacio=False, titulo=''))
    im, _ = R6._base()
    im.paste(fr.crop((0, 140, W, 1040)).resize((int(W * 0.9), int(900 * 0.9))), (int(W * 0.05), 300))
    MJ.texto(im, '¿SE HA', 'ROTO?', (255, 64, 64), size=210)
    MJ.rec(im); _guardar(im, out, 'ruidos_B_se-ha-roto.jpg')


if __name__ == '__main__' and sys.argv[1] == 'ruidos':
    ruidos(sys.argv[2])


def aloha(out):
    """Aloha 243 (22/12): A «SIN TECHO» (el 737 con el hueco) · B «NO DIJO NADA» (la grieta en la fila de remaches)."""
    import tecnica_ja7 as A7
    negro = Image.new('RGB', (W, H))
    fr = A7.mundo(negro, 2.0, 9.0, dict(escena='sin_techo', cam=((3.4, -760, 230), (3.4, -760, 230))))
    im = fr.copy()
    MJ.texto(im, 'SIN', 'TECHO', (255, 64, 64), size=230)
    MJ.rec(im); _guardar(im, out, 'aloha_A_sin-techo.jpg')
    fr = A7.grieta(negro, 6.0, 7.0, dict(titulo=''))
    im = fr.copy()
    MJ.flecha(ImageDraw.Draw(im), (1400, 860), (1150, 470))
    MJ.texto(im, 'NO DIJO', 'NADA', (255, 64, 64), size=210)
    MJ.rec(im); _guardar(im, out, 'aloha_B_no-dijo-nada.jpg')


if __name__ == '__main__' and sys.argv[1] == 'aloha':
    aloha(sys.argv[2])


def recopilatorio(out, grid):
    """Recopilatorio (22/12): A «¿CUÁL FUE PEOR?» (rejilla de los 4 vuelos) · B «¿QUIÉN DECIDIÓ?»."""
    from PIL import ImageEnhance as IE
    base = IE.Brightness(Image.open(grid).convert('RGB').resize((W, H))).enhance(0.6)
    d = ImageDraw.Draw(base)
    for x, y in ((W // 2, 0), (0, H // 2)):
        d.rectangle([x - 6 if x else 0, y - 6 if y else 0, x + 6 if x else W, y + 6 if y else H], fill=(0, 0, 0))
    for i, (x, y) in enumerate(((60, 300), (W // 2 + 60, 300), (60, H // 2 + 250), (W // 2 + 60, H // 2 + 250))):
        d.text((x, y), str(i + 1), font=ImageFont.truetype(MJ.FB, 150), fill=(255, 196, 40), stroke_width=10, stroke_fill=(0, 0, 0))
    im = base.copy(); MJ.texto(im, '¿CUÁL FUE', 'PEOR?', (255, 196, 40), size=200)
    MJ.rec(im); _guardar(im, out, 'recopilatorio_A_cual-fue-peor.jpg')  # D-ESTUDIO-041: no repetir «4 decisiones» del título
    im = base.copy(); MJ.texto(im, '¿QUIÉN', 'DECIDIÓ?', (255, 64, 64), size=200)
    MJ.rec(im); _guardar(im, out, 'recopilatorio_B_quien-decidio.jpg')


if __name__ == '__main__' and sys.argv[1] == 'recopilatorio':
    recopilatorio(sys.argv[2], sys.argv[3])


def aloha_3d(out, png):
    """Aloha 243 · miniatura B en 3D (D-ESTUDIO-043): render three.js del reactor genérico con el techo arrancado,
    luz de atardecer a contraluz. Texto: «¿CÓMO ATERRIZÓ?» (no repite el título; abre la pregunta que el vídeo paga)."""
    im = Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    MJ.texto(im, '¿CÓMO', 'ATERRIZÓ?', (255, 196, 40), size=170)
    MJ.rec(im)
    _guardar(im, out, 'aloha_B3D_como-aterrizo.jpg')


if __name__ == '__main__' and sys.argv[1] == 'aloha_3d':
    aloha_3d(sys.argv[2], sys.argv[3])


def b3d(png, out, nombre, a, b, col=(255, 196, 40), size=170):
    """Miniatura B en 3D (D-ESTUDIO-043): render three.js (globo3d/miniatura2.html) + ≤3 palabras + RECREACIÓN."""
    im = ImageEnhance.Contrast(Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS)).enhance(1.08)
    MJ.texto(im, a, b, col, size=size); MJ.rec(im); _guardar(im, out, nombre)


if __name__ == '__main__' and sys.argv[1] == 'b3d':
    b3d(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6], (255, 64, 64) if len(sys.argv) > 7 and sys.argv[7] == 'rojo' else (255, 196, 40))


def _grade_desierto(im):
    """Luz dura de Las Vegas a mediodía con polvo: cielo oscurecido arriba, cálido, viñeta fuerte."""
    import numpy as np
    a = np.asarray(im).astype(np.float32) / 255.
    yy, xx = np.mgrid[0:H, 0:W]
    cielo = np.clip(1 - yy / (H * 0.45), 0, 1)[..., None]
    a = a * (1 - 0.45 * cielo) + cielo * 0.45 * a * np.array([0.55, 0.62, 0.85])
    a = a * np.array([1.08, 1.0, 0.86])
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - 0.55 * np.clip(r - 0.55, 0, 1))[..., None]
    a = np.clip((a - 0.5) * 1.18 + 0.5, 0, 1)
    return Image.fromarray((a * 255).astype('uint8'))


def ua652(dirr, out):
    """UA652 Las Vegas (22/12/2026) · 3 miniaturas 3D propias (D-ESTUDIO-044). Nunca afirman que el ala tocó:
    A y B son preguntas; C es el dato verificado de ráfagas (45-50 mph ≈ 72-80 km/h)."""
    # A: ala baja sobre la 26L, círculo rojo en la punta del ala
    im = _grade_desierto(Image.open(os.path.join(dirr, 'ua_A/f_00000.jpg')).convert('RGB'))
    d = ImageDraw.Draw(im); cx, cy, rx, ry = 700, 690, 170, 120
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=(0, 0, 0), width=24)
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=(235, 20, 20), width=13)
    MJ.flecha(d, (180, 1060), (cx - rx + 20, cy + ry - 20))
    MJ.texto(im, '¿CASI', 'TOCA?', (255, 64, 64), size=190); MJ.rec(im); _guardar(im, out, 'ua652_A_casi-toca.jpg')
    # B: motor y go-around sobre la pista
    im = _grade_desierto(Image.open(os.path.join(dirr, 'ua_B/f_00000.jpg')).convert('RGB'))
    MJ.texto(im, '¿Y', 'REMONTA?', (255, 196, 40), size=190); MJ.rec(im); _guardar(im, out, 'ua652_B_y-remonta.jpg')
    # C: el viento
    im = _grade_desierto(Image.open(os.path.join(dirr, 'ua_A/f_00000.jpg')).convert('RGB'))
    MJ.texto(im, 'RÁFAGAS', '80 KM/H', (255, 196, 40), size=170); MJ.rec(im); _guardar(im, out, 'ua652_C_rafagas-80.jpg')


if __name__ == '__main__' and sys.argv[1] == 'ua652':
    ua652(sys.argv[2], sys.argv[3])


def _camara(im, grano=0.06, blur=1.1, sat=0.8, osc=0.92, seed=3):
    """Acabado «captado por cámara» (D-ESTUDIO-044): desenfoque leve, menos saturación, grano fuerte y viñeta.
    Es una RECREACIÓN: siempre lleva el rótulo; no imita marcas de agua ni horas de cámaras reales."""
    import numpy as np
    from PIL import ImageFilter
    im = ImageEnhance.Color(im.filter(ImageFilter.GaussianBlur(blur))).enhance(sat)
    a = np.asarray(im).astype(np.float32) / 255. * osc
    rng = np.random.default_rng(seed)
    a += rng.normal(0, grano, a.shape[:2])[..., None]
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - 0.45 * np.clip(r - 0.6, 0, 1))[..., None]
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8'))


def _circulo(im, cx, cy, rx, ry, flecha=None):
    d = ImageDraw.Draw(im)
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=(0, 0, 0), width=24)
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=(235, 20, 20), width=13)
    if flecha:
        MJ.flecha(d, flecha, (cx - rx * 0.7, cy + ry * 0.7))


def _texto_abajo(im, a, b=None, col=(255, 60, 60), size=200):
    d = ImageDraw.Draw(im); F = ImageFont.truetype(MJ.FB, size)
    x = 60; y = H - 70 - size
    if b:
        wa = d.textlength(a + ' ', font=F)
        while wa + d.textlength(b, font=F) > W - 120:
            size -= 8; F = ImageFont.truetype(MJ.FB, size); wa = d.textlength(a + ' ', font=F); y = H - 70 - size
        d.text((x, y), a + ' ', font=F, fill=(255, 255, 255), stroke_width=14, stroke_fill=(0, 0, 0))
        d.text((x + wa, y), b, font=F, fill=col, stroke_width=14, stroke_fill=(0, 0, 0))
    else:
        d.text((x, y), a, font=F, fill=col, stroke_width=14, stroke_fill=(0, 0, 0))


def _recorte_avion(png):
    im = Image.open(png).convert('RGBA'); return im.crop(im.getbbox())


def erebus_camara(av_png, out):
    """Erebus · 3 miniaturas D-ESTUDIO-044 («captado por cámara»): whiteout, el DC-10 genérico (trirreactor, sin librea)
    volando bajo hacia una ladera que casi no se distingue. La ladera es una RECREACIÓN esquemática, no la foto del Erebus."""
    import numpy as np
    from PIL import ImageFilter
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cielo = np.array([112, 118, 127]) + (np.array([236, 237, 239]) - np.array([112, 118, 127])) * np.clip(yy / (H * 0.62), 0, 1)[..., None]
    # ladera: blanco casi igual que el cielo, borde suavísimo (el whiteout)
    lad = Image.new('L', (W, H), 0); ImageDraw.Draw(lad).polygon([(1020, H), (1500, 360), (1720, 300), (W, 420), (W, H)], fill=255)
    m = np.asarray(lad.filter(ImageFilter.GaussianBlur(28))).astype(np.float32)[..., None] / 255
    nieve = np.array([214, 218, 224]) + 26 * np.clip((xx - 1100) / 700, 0, 1)[..., None] + 8 * np.clip((yy - 300) / 700, 0, 1)[..., None]
    base = cielo * (1 - m * 0.85) + nieve * (m * 0.85)
    fondo = Image.fromarray(np.clip(base, 0, 255).astype('uint8'))
    av = _recorte_avion(av_png)
    def comp(esc, pos):
        f = fondo.copy(); a = av.resize((int(av.width * esc), int(av.height * esc)), Image.LANCZOS)
        f.paste(a, pos, a); return f
    # 1 · «¿LO VES?»: círculo sobre la ladera que no se ve, delante del avión
    im = _camara(comp(0.9, (120, 400)), grano=0.045)
    _circulo(im, 1480, 470, 260, 190); _texto_abajo(im, '¿LO VES?', col=(255, 60, 60), size=210); MJ.rec(im)
    _guardar(im, out, 'erebus_C1_lo-ves.jpg')
    # 2 · «TODO BLANCO»: el avión señalado, la montaña invisible
    im = _camara(comp(1.1, (160, 330)), grano=0.05)
    bx = 160 + int(av.width * 1.1 / 2); by = 330 + int(av.height * 1.1 / 2)
    _circulo(im, bx, by, int(av.width * 1.1 * 0.6), int(av.height * 1.1 * 0.75))
    _texto_abajo(im, 'TODO', 'BLANCO', col=(255, 60, 60), size=200); MJ.rec(im)
    _guardar(im, out, 'erebus_C2_todo-blanco.jpg')
    # 3 · «6 SEGUNDOS»: el avión ya muy cerca de la ladera
    im = _camara(comp(0.85, (620, 400)), grano=0.05)
    _circulo(im, 1420, 470, 300, 210); _texto_abajo(im, '6', 'SEGUNDOS', col=(255, 196, 40), size=210); MJ.rec(im)
    _guardar(im, out, 'erebus_C3_6-segundos.jpg')


def aloha_camara(png_a, png_b, out, hueco_a, hueco_b):
    """Aloha 243 · 3 miniaturas D-ESTUDIO-044 («captado por cámara»): reactor genérico con el techo arrancado visto desde
    fuera, como si lo grabara alguien; círculo rojo sobre el hueco. Recreación rotulada."""
    a = Image.open(png_a).convert('RGB'); b = Image.open(png_b).convert('RGB')
    im = _camara(a); _circulo(im, *hueco_a, 170, 130); _texto_abajo(im, '¿Y EL', 'TECHO?', size=200); MJ.rec(im)
    _guardar(im, out, 'aloha_C1_y-el-techo.jpg')
    im = _camara(b); _circulo(im, *hueco_b, 210, 120); _texto_abajo(im, 'SIN', 'TECHO', size=210); MJ.rec(im)
    _guardar(im, out, 'aloha_C2_sin-techo.jpg')
    im = _camara(a); _circulo(im, *hueco_a, 170, 130); _texto_abajo(im, 'A 24.000', 'PIES', col=(255, 196, 40), size=190); MJ.rec(im)
    _guardar(im, out, 'aloha_C3_24000-pies.jpg')


if __name__ == '__main__' and sys.argv[1] == 'erebus_camara':
    erebus_camara(sys.argv[2], sys.argv[3])
if __name__ == '__main__' and sys.argv[1] == 'aloha_camara':
    aloha_camara(sys.argv[2], sys.argv[3], sys.argv[4], tuple(map(int, sys.argv[5].split(','))), tuple(map(int, sys.argv[6].split(','))))
