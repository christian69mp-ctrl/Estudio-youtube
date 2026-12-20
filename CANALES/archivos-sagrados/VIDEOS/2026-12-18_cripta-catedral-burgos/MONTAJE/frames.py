"""Genera los fotogramas fijos (1920x1080) del montaje de Burgos, estilo «archivo iluminado»."""
import sys, json, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

B = sys.argv[1]
FT = f"{B}/../fonts/Cinzel.ttf"
FS = f"{B}/../fonts/CormorantGaramond.ttf"
W, H = 1920, 1080
NEGRO = (14, 11, 8); AMBAR = (232, 163, 61); ORO = (201, 162, 91); PERG = (233, 220, 192); ROJO = (170, 40, 30)

def font(path, size, bold=True):
    f = ImageFont.truetype(path, size)
    try:
        f.set_variation_by_name("Bold" if bold else "Regular")
    except Exception:
        pass
    return f

def fondo():
    random.seed(7)
    im = Image.new("RGB", (W, H), NEGRO)
    # viñeta cálida
    g = Image.radial_gradient("L").resize((W, H))
    luz = Image.new("RGB", (W, H), (60, 40, 18))
    im = Image.composite(im, luz, g)
    noise = Image.effect_noise((W, H), 18).convert("RGB")
    im = Image.blend(im, noise, 0.06)
    return im

def foto(path, oscuro=0.8):
    im = Image.open(path).convert("RGB")
    im = ImageOps.fit(im, (W, H), Image.LANCZOS)
    im = ImageEnhance.Brightness(im).enhance(oscuro)
    # tinte cálido
    tint = Image.new("RGB", (W, H), (40, 25, 8))
    return Image.blend(im, tint, 0.18)

def etiqueta(d, texto):
    if not texto: return
    f = font(FT, 30)
    w = d.textlength(texto, font=f)
    d.rectangle((40, 36, 40 + w + 40, 92), fill=(14, 11, 8))
    d.rectangle((40, 36, 46, 92), fill=ORO)
    d.text((66, 44), texto, font=f, fill=PERG)

def centrado(d, lineas, y0, size, color, fuente=None, sep=24):
    fuente = fuente or FT
    f = font(fuente, size)
    alto = 0; medidas = []
    for t in lineas:
        bb = d.textbbox((0, 0), t, font=f); medidas.append(bb); alto += bb[3] - bb[1] + sep
    y = y0 if y0 is not None else (H - alto) / 2
    for t, bb in zip(lineas, medidas):
        w = bb[2] - bb[0]
        d.text(((W - w) / 2 - bb[0], y - bb[1]), t, font=f, fill=color, stroke_width=3, stroke_fill=NEGRO)
        y += bb[3] - bb[1] + sep
    return y

def rotulo_inferior(im, l1, l2=""):
    d = ImageDraw.Draw(im, "RGBA")
    d.rectangle((0, H - 220, W, H), fill=(14, 11, 8, 200))
    d.line((120, H - 200, 520, H - 200), fill=ORO, width=3)
    d.text((120, H - 180), l1, font=font(FT, 52), fill=PERG)
    if l2: d.text((120, H - 105), l2, font=font(FS, 44, False), fill=AMBAR)

def tarjeta(spec):
    k = spec["kind"]
    if k in ("photo", "img"):
        im = foto(f"{B}/{spec['src']}", spec.get("dark", 0.8))
        if spec.get("big"):
            d = ImageDraw.Draw(im)
            centrado(d, spec["big"], spec.get("y"), spec.get("size", 110), spec.get("color", PERG))
        if spec.get("lower"):
            rotulo_inferior(im, *spec["lower"])
    else:
        im = fondo()
        d = ImageDraw.Draw(im)
        if k == "card":
            y = centrado(d, spec["lines"], spec.get("y"), spec.get("size", 110), spec.get("color", PERG))
            if spec.get("sub"):
                centrado(d, spec["sub"], y + 20, spec.get("subsize", 54), AMBAR, FS)
        elif k == "two":
            f1 = font(FT, 60); f2 = font(FS, 46, False)
            for col, (tit, items, color, x0) in enumerate([(spec["left"][0], spec["left"][1], ORO, 170), (spec["right"][0], spec["right"][1], AMBAR, 1010)]):
                if col == 1 and not spec.get("show_right", True): continue
                d.text((x0, 240), tit, font=f1, fill=color)
                d.line((x0, 330, x0 + 700, 330), fill=color, width=3)
                y = 380
                for it in items:
                    d.text((x0, y), "· " + it, font=f2, fill=PERG); y += 80
        elif k == "timeline":
            d.line((260, 560, 1660, 560), fill=ORO, width=4)
            for x, an, txt in spec["points"]:
                d.ellipse((x - 18, 542, x + 18, 578), fill=AMBAR)
                f = font(FT, 90); w = d.textlength(an, font=f)
                d.text((x - w / 2, 400), an, font=f, fill=PERG)
                f2 = font(FS, 46, False); w2 = d.textlength(txt, font=f2)
                d.text((x - w2 / 2, 620), txt, font=f2, fill=AMBAR)
        elif k == "salts":
            pasos = ["AGUA DEL SUBSUELO", "ARRASTRA SALES", "SE SECA", "LAS SALES CRISTALIZAN", "LA PIEDRA SE ROMPE"]
            y = 210
            for i, p in enumerate(pasos):
                color = PERG if i < len(pasos) - 1 else AMBAR
                centrado(d, [p], y, 66, color)
                if i < len(pasos) - 1:
                    d.polygon([(W / 2 - 16, y + 100), (W / 2 + 16, y + 100), (W / 2, y + 126)], fill=ORO)
                y += 150
        elif k == "helix":
            import math
            for i in range(0, 900, 6):
                x = 510 + i; a = i / 70
                y1 = 540 + 150 * math.sin(a); y2 = 540 - 150 * math.sin(a)
                d.ellipse((x - 5, y1 - 5, x + 5, y1 + 5), fill=AMBAR); d.ellipse((x - 5, y2 - 5, x + 5, y2 + 5), fill=ORO)
                if i % 48 == 0: d.line((x, y1, x, y2), fill=(120, 95, 60), width=3)
            centrado(d, spec["lines"], 120, 90, PERG)
            if spec.get("sub"): centrado(d, spec["sub"], 820, 54, AMBAR, FS)
    d = ImageDraw.Draw(im)
    etiqueta(d, spec.get("label"))
    return im

if __name__ == "__main__":
    specs = json.load(open(f"{B}/timeline.json"))
    for i, s in enumerate(specs):
        tarjeta(s).save(f"{B}/frames/f{i:03d}.png")
    print(len(specs), "fotogramas")
