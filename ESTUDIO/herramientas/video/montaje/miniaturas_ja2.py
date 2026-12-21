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
    MJ.texto(im, '11 HORAS', 'VIVO', (90, 230, 140), size=190)
    MJ.rec(im); _guardar(im, out, 'polizones_B_11-horas.jpg')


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
