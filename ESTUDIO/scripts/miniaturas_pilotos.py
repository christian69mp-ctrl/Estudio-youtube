from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import os
U = "/root/.claude/uploads/6043a31d-b26d-58ee-a946-2935784e52bf/"
F = "/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/"
ANTON = "/home/user/Estudio-youtube/ESTUDIO/herramientas/video/montaje/datos/fuentes/Anton-Regular.ttf"
FRED = "/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf"
BARLOW = F + "BarlowCondensed-ExtraBold.ttf"
GARA = F + "EBGaramond-ExtraBold.ttf"
OUT = "/home/user/Estudio-youtube/SUBIDAS/miniaturas"
os.makedirs(OUT, exist_ok=True)
W, H = 1280, 720
YEL = (255, 214, 0); WHITE = (255, 255, 255); CYAN = (90, 220, 255)
BONE = (240, 228, 205); LACRE = (200, 30, 35); GOLD = (245, 196, 80)


def load(name, sat=1.15, con=1.12, bri=1.0):
    im = Image.open(U + name).convert("RGB")
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = (im.width - W) // 2; y = (im.height - H) // 2
    im = im.crop((x, y, x + W, y + H))
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Contrast(im).enhance(con)
    im = ImageEnhance.Brightness(im).enhance(bri)
    return im


def shade(im, box, alpha=170, blur=60):
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rectangle(box, fill=alpha)
    m = m.filter(ImageFilter.GaussianBlur(blur))
    black = Image.new("RGB", (W, H), (0, 0, 0))
    return Image.composite(black, im, m)


def vignette(im, s=0.55):
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse((-W * 0.15, -H * 0.2, W * 1.15, H * 1.2), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(160))
    dark = ImageEnhance.Brightness(im).enhance(s)
    return Image.composite(im, dark, m)


def fit(font, text, maxw, size):
    while size > 20:
        f = ImageFont.truetype(font, size)
        if f.getbbox(text)[2] <= maxw:
            return f
        size -= 4
    return ImageFont.truetype(font, size)


def text(im, lines, x, y, font, size, maxw, colors, stroke=8, gap=0.95, align="left", shadow=True):
    d = ImageDraw.Draw(im)
    cy = y
    for i, t in enumerate(lines):
        f = fit(font, t, maxw, size)
        bb = f.getbbox(t)
        tw = bb[2]
        tx = x if align == "left" else (x - tw // 2 if align == "center" else x - tw)
        col = colors[i] if isinstance(colors, list) else colors
        if shadow:
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(sh).text((tx + 6, cy + 8), t, font=f, fill=(0, 0, 0, 200), stroke_width=stroke, stroke_fill=(0, 0, 0, 200))
            sh = sh.filter(ImageFilter.GaussianBlur(8))
            im.paste(sh, (0, 0), sh)
            d = ImageDraw.Draw(im)
        d.text((tx, cy), t, font=f, fill=col, stroke_width=stroke, stroke_fill=(0, 0, 0))
        cy += int((bb[3]) * gap) + stroke
    return im


def save(im, n):
    im.save(f"{OUT}/{n}.jpg", quality=92)

# 1 Explica A: meteoro sobre Madrid
im = load("8dc3b540-image.png", 1.2, 1.15)
im = shade(im, (0, 380, 760, 720), 150)
im = text(im, ["¿QUÉ", "HARÍAS?"], 50, 300, FRED, 170, 700, [WHITE, YEL], 10)
save(vignette(im, 0.7), "01_Explica_A_QUE_HARIAS")
# 2 Explica B: ventanal con destello
im = load("91ae3154-image.png", 1.1, 1.15)
im = shade(im, (700, 380, 1280, 720), 150)
im = text(im, ["NO", "MIRES"], 1230, 250, FRED, 190, 520, [WHITE, YEL], 10, align="right")
save(vignette(im, 0.7), "02_Explica_B_NO_MIRES")
# 3 Aviación A: puerta con teclado
im = load("b50e334c-image.png", 1.2, 1.2)
im = shade(im, (0, 0, 640, 720), 140)
im = text(im, ["NADIE", "ABRE"], 50, 150, BARLOW, 230, 560, [WHITE, (255, 70, 60)], 9)
save(vignette(im, 0.65), "03_Aviacion_A_NADIE_ABRE")
# 4 Aviación B: cabina, asiento vacío
im = load("cf774005-image.png", 1.15, 1.15)
im = shade(im, (0, 0, 1280, 260), 150)
im = text(im, ["SE DESMAYÓ"], 640, 40, BARLOW, 190, 1150, [WHITE], 9, align="center")
save(vignette(im, 0.65), "04_Aviacion_B_SE_DESMAYO")
# 5 CM A: móvil en la celda
im = load("a90646a1-image.png", 1.1, 1.2)
im = shade(im, (0, 0, 700, 720), 150)
im = text(im, ["DESDE", "LA CELDA"], 50, 120, ANTON, 200, 600, [WHITE, YEL], 8)
save(vignette(im, 0.6), "05_CM_A_DESDE_LA_CELDA")
# 6 CM B: contenedor iluminado
im = load("98c34861-image.png", 1.15, 1.2, 1.05)
im = shade(im, (0, 0, 1280, 300), 140)
im = text(im, ["¿PARA QUIÉN?"], 640, 40, ANTON, 190, 1150, [YEL], 8, align="center")
save(vignette(im, 0.6), "06_CM_B_PARA_QUIEN")
# 7 HP A: calle con farolillo rojo
im = load("a8d425dd-image.png", 1.05, 1.15)
im = shade(im, (0, 0, 820, 720), 150)
im = text(im, ["¿TÚ QUÉ", "HARÍAS?"], 50, 170, GARA, 170, 720, [BONE, LACRE], 7)
save(vignette(im, 0.6), "07_HP_A_TU_QUE_HARIAS")
# 8 HP B: tres expedientes
im = load("8ceeb445-image.png", 1.05, 1.15)
d = ImageDraw.Draw(im)
# etiquetas de las carpetas (coordenadas aproximadas sobre 1280x720)
for (cx, cy, t) in [(472, 420, "VALÈNCIA\n2026"), (646, 410, "LONDRES\n2017"), (868, 452, "MAJADAHONDA\n2008")]:
    f = fit(F + "SpecialElite-Regular.ttf", "MAJADAHONDA", 84, 22)
    d.multiline_text((cx, cy), t, font=f, fill=(40, 30, 25), anchor="mm", align="center", spacing=2)
im = shade(im, (0, 0, 1280, 230), 160)
im = text(im, ["NO ES EL PRIMERO"], 640, 35, GARA, 140, 1180, [BONE], 7, align="center")
save(vignette(im, 0.6), "08_HP_B_NO_ES_EL_PRIMERO")
# 9 Archivos A: máscara de oro
im = load("27473dfb-image.png", 1.1, 1.15)
im = shade(im, (0, 0, 640, 720), 150)
im = text(im, ["¿ESTA", "VEZ SÍ?"], 50, 170, GARA, 190, 600, [GOLD, WHITE], 7)
save(vignette(im, 0.6), "09_Archivos_A_ESTA_VEZ_SI")
# 10 Archivos B: toro Apis
im = load("c08da681-image.png", 1.1, 1.15)
im = shade(im, (620, 0, 1280, 720), 140)
im = text(im, ["174", "AÑOS"], 1230, 150, GARA, 230, 560, [GOLD, WHITE], 7, align="right")
save(vignette(im, 0.6), "10_Archivos_B_174_ANOS")
# 11 Stickman A: frasco MUMIA
im = load("81e96539-image.png", 1.15, 1.15)
d = ImageDraw.Draw(im)
f = ImageFont.truetype(GARA, 64)
d.text((330, 382), "MUMIA", font=f, fill=(60, 35, 20), anchor="mm")
im = shade(im, (640, 0, 1280, 720), 120)
im = text(im, ["¿TE LO", "COMERÍAS?"], 1230, 170, ANTON, 170, 560, [WHITE, YEL], 8, align="right")
save(vignette(im, 0.65), "11_Stickman_A_TE_LO_COMERIAS")
# 12 Stickman B: médico con fuelle
im = load("bcc58e82-image.png", 1.15, 1.1)
im = shade(im, (640, 0, 1280, 720), 130)
im = text(im, ["¿POR", "DÓNDE?"], 1230, 170, ANTON, 200, 520, [WHITE, YEL], 8, align="right")
save(vignette(im, 0.65), "12_Stickman_B_POR_DONDE")
print("ok")
