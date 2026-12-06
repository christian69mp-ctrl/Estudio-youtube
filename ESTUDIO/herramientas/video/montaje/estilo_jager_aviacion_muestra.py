import math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

FD = '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/'
def F(n, s): return ImageFont.truetype(FD + n, s)
B6, B6B = 'B612-Regular.ttf', 'B612-Bold.ttf'
BC, BCX = 'BarlowCondensed-Bold.ttf', 'BarlowCondensed-ExtraBold.ttf'
NAVY = (11, 27, 43); CYAN = (63, 208, 255); MAG = (255, 63, 210); AMB = (255, 176, 0)
WHT = (235, 242, 248); GRY = (120, 140, 160); RED = (255, 60, 60)
W, H = 1920, 1080
OUT = sys.argv[1]

def tri(d, x, y, r, col, w=3):
    pts = [(x, y - r), (x + r * 0.87, y + r * 0.5), (x - r * 0.87, y + r * 0.5)]
    d.polygon(pts, outline=col, width=w)

# ---------- 1. Carta aeronáutica ----------
def carta():
    im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im)
    for x in range(0, W, 120): d.line([(x, 0), (x, H)], fill=(22, 44, 66), width=1)
    for y in range(0, H, 120): d.line([(0, y), (W, y)], fill=(22, 44, 66), width=1)
    for i, x in enumerate(range(120, W, 360)):
        d.text((x + 6, 8), f"16{4 + i}°E", font=F(B6, 22), fill=GRY)
    for i, y in enumerate(range(240, H, 240)):
        d.text((8, y + 6), ['77°20\'S','77°35\'S','77°50\'S','78°05\'S'][i], font=F(B6, 22), fill=GRY)
    # isla de Ross (esquemática)
    isla = [(1180, 260), (1420, 220), (1650, 300), (1720, 470), (1600, 640), (1380, 700), (1250, 620), (1150, 450)]
    d.polygon(isla, fill=(28, 52, 76), outline=(90, 130, 170))
    # Erebus
    ex, ey = 1420, 420
    for r, a in [(90, 40), (60, 70), (32, 120)]:
        d.ellipse([ex - r, ey - r * 0.7, ex + r, ey + r * 0.7], outline=(160, 180, 200, a), width=2)
    d.polygon([(ex, ey - 26), (ex + 24, ey + 16), (ex - 24, ey + 16)], fill=RED)
    d.text((ex + 40, ey - 60), 'MONTE EREBUS', font=F(B6B, 34), fill=WHT)
    d.text((ex + 40, ey - 20), '≈ 3.790 m', font=F(B6, 28), fill=GRY)
    d.text((560, 820), 'ESTRECHO DE McMURDO', font=F(B6B, 30), fill=(120, 170, 210))
    # rutas
    d.line([(820, 0), (860, 300), (900, 760), (940, 1080)], fill=CYAN, width=6)
    tri(d, 860, 300, 18, CYAN); tri(d, 900, 760, 18, CYAN)
    d.text((560, 380), 'RUTA DE LA REUNIÓN', font=F(B6B, 28), fill=CYAN)
    d.text((560, 416), '9 NOV 1979', font=F(B6, 26), fill=CYAN)
    for k in range(0, 40):
        if k % 2 == 0:
            t0, t1 = k / 40, (k + 1) / 40
            x0, y0 = 820 + (ex - 820) * t0, 0 + (ey) * t0
            x1, y1 = 820 + (ex - 820) * t1, 0 + (ey) * t1
            d.line([(x0, y0), (x1, y1)], fill=MAG, width=7)
    d.text((1080, 120), 'RUTA CARGADA EN EL AVIÓN', font=F(B6B, 28), fill=MAG)
    d.text((1080, 156), '28 NOV · MADRUGADA', font=F(B6, 26), fill=MAG)
    # cota
    d.line([(900, 520), (1290, 520)], fill=AMB, width=3)
    d.text((960, 530), '+ 40 km', font=F(BCX, 64), fill=AMB)
    d.text((W - 520, H - 50), 'ESQUEMA · NO A ESCALA', font=F(B6, 22), fill=GRY)
    return im

# ---------- 2. Telemetría sobre imagen ----------
def telemetria():
    bg = Image.open(OUT.rsplit('/', 1)[0] + '/fondo.jpg').convert('RGB').resize((W, int(W * 853 / 1280)))
    bg = bg.crop((0, (bg.height - H) // 2, W, (bg.height - H) // 2 + H))
    bg = ImageEnhance.Color(bg).enhance(0.55); bg = ImageEnhance.Brightness(bg).enhance(0.8)
    tint = Image.new('RGB', (W, H), NAVY); im = Image.blend(bg, tint, 0.25)
    d = ImageDraw.Draw(im, 'RGBA')
    # marco de visor
    for (x, y, sx, sy) in [(80, 80, 1, 1), (W - 80, 80, -1, 1), (80, H - 80, 1, -1), (W - 80, H - 80, -1, -1)]:
        d.line([(x, y), (x + 70 * sx, y)], fill=CYAN, width=4); d.line([(x, y), (x, y + 70 * sy)], fill=CYAN, width=4)
    # panel izquierdo
    d.rectangle([110, 130, 520, 400], fill=(11, 27, 43, 170))
    d.text((140, 150), 'ALT', font=F(B6, 30), fill=GRY)
    d.text((140, 185), '1.500 FT', font=F(B6B, 64), fill=WHT)
    d.text((140, 270), 'HORA', font=F(B6, 30), fill=GRY)
    d.text((140, 305), '12:50 NZST', font=F(B6B, 56), fill=WHT)
    # cuenta atrás
    d.rectangle([W - 560, 130, W - 110, 300], fill=(11, 27, 43, 170))
    d.text((W - 530, 150), 'ALERTA DE TERRENO', font=F(B6B, 30), fill=AMB)
    d.text((W - 530, 190), 'T−00:06', font=F(B6B, 80), fill=RED)
    # horizonte artificial
    cx, cy = W // 2, H // 2
    d.line([(cx - 260, cy + 20), (cx + 260, cy - 20)], fill=CYAN, width=3)
    d.line([(cx - 40, cy), (cx - 12, cy)], fill=AMB, width=5); d.line([(cx + 12, cy), (cx + 40, cy)], fill=AMB, width=5)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=AMB)
    d.text((110, H - 130), 'IMAGEN ILUSTRATIVA', font=F(B6, 26), fill=CYAN + (200,))
    return im

# ---------- 3. Progreso de vuelo + caja negra ----------
def progreso():
    im = Image.new('RGB', (W, H), (8, 18, 30)); d = ImageDraw.Draw(im)
    d.text((W // 2, 380), 'BLANCO SOBRE BLANCO', font=F(BCX, 150), fill=WHT, anchor='mm')
    d.text((W // 2, 490), 'PUNTO DE RUTA 4 · BLANC', font=F(B6B, 40), fill=CYAN, anchor='mm')
    y = H - 140; x0, x1 = 160, W - 160
    d.line([(x0, y), (x1, y)], fill=(40, 70, 100), width=4)
    nombres = ['LINEA', 'NOCHE', 'HIELO', 'BLANC', 'VERED', 'MAHON', 'RAZON']
    for i, n in enumerate(nombres):
        x = x0 + (x1 - x0) * i / (len(nombres) - 1)
        col = CYAN if i <= 3 else (60, 90, 120)
        tri(d, x, y, 14, col)
        d.text((x, y + 40), n, font=F(B6, 24), fill=col, anchor='mm')
    xa = x0 + (x1 - x0) * 3.4 / 6
    d.line([(x0, y), (xa, y)], fill=MAG, width=6)
    d.polygon([(xa + 26, y), (xa - 14, y - 14), (xa - 6, y), (xa - 14, y + 14)], fill=WHT)
    # caja negra
    bx, by = W - 520, 80
    d.rounded_rectangle([bx, by, bx + 420, by + 120], 14, fill=(255, 120, 20))
    d.rectangle([bx + 18, by + 18, bx + 102, by + 102], fill=(30, 20, 10))
    d.text((bx + 60, by + 60), 'FDR', font=F(B6B, 26), fill=(255, 120, 20), anchor='mm')
    d.text((bx + 125, by + 30), '¿QUIÉN TENÍA', font=F(BC, 38), fill=(20, 12, 4))
    d.text((bx + 125, by + 68), 'RAZÓN?', font=F(BCX, 42), fill=(20, 12, 4))
    return im

# ---------- 4. Ficha de informe ----------
def informe():
    im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im)
    px, py, pw, ph = 360, 110, 1200, 860
    d.rectangle([px, py, px + pw, py + ph], fill=(236, 238, 240))
    d.rectangle([px, py, px + pw, py + 110], fill=(30, 50, 72))
    d.text((px + 50, py + 30), 'INFORME DE INVESTIGACIÓN · 1980', font=F(B6B, 42), fill=WHT)
    lines = ['Aeronave: DC-10-30 · ZK-NZP', 'Fecha: 28/11/1979', 'Lugar: monte Erebus, isla de Ross', '', 'Conclusión:']
    for i, t in enumerate(lines):
        d.text((px + 60, py + 160 + i * 64), t, font=F(B6, 38), fill=(40, 50, 60))
    d.text((px + 60, py + 500), 'ERROR DEL PILOTO', font=F(B6B, 72), fill=(20, 30, 40))
    d.rectangle([px + 56, py + 590, px + 760, py + 600], fill=CYAN)
    d.text((px + 60, py + 680), 'Paráfrasis del informe · ver fuentes', font=F(B6, 28), fill=(110, 120, 130))
    return im

frames = [carta(), telemetria(), progreso(), informe()]
for i, f in enumerate(frames, 1): f.save(OUT.replace('.png', f'_{i}.png'))
sheet = Image.new('RGB', (W, H), (0, 0, 0))
for i, f in enumerate(frames):
    sheet.paste(f.resize((W // 2 - 6, H // 2 - 6)), ((i % 2) * (W // 2) + 3, (i // 2) * (H // 2) + 3))
sheet.save(OUT)
