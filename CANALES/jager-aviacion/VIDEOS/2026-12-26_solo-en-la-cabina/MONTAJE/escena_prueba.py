"""«Solo en la cabina» · ESCENA DE PRUEBA (filas 1-35 + 52-56 del doc 4), sin voz y con subtítulos del guion.
Material: fotos y vídeos de Pixabay (licencia de Pixabay; los generados con IA o 3D van rotulados RECREACIÓN),
globo propio (ja9), gráfico de la puerta propio y tarjetas propias. Audio PROVISIONAL (síntesis) hasta tener ESTUDIO/SFX_BANCO.
Uso: python3 escena_prueba.py   → SALIDA_PRUEBA/escena_prueba.mp4
"""
import os, sys, json, math, subprocess, wave
from multiprocessing import Pool
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
S = '/tmp/claude-0/s/681878284490/scratchpad'
PX = f'{S}/pxb/big'; ES = f'{S}/escena'; CAB = f'{S}/cab2'
SAL = os.path.join(AQUI, 'SALIDA_PRUEBA'); os.makedirs(SAL, exist_ok=True)
W, H, FPS = 1920, 1080, 30
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FM = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
CY = (63, 208, 255); AMB = (255, 176, 0); ROJO = (255, 60, 50); BL = (240, 244, 250)
GLOBOS = json.load(open(f'{ES}/globos.json'))
_fc = {}


def fuente(p, s):
    k = (p, s)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(p, s)
    return _fc[k]


def ease(u):
    u = min(1, max(0, u)); return u * u * (3 - 2 * u)


# ------------------------------------------------------------------ fuentes de imagen
_cache_img = {}


def img_alta(ruta):
    if ruta not in _cache_img:
        _cache_img[ruta] = cv2.cvtColor(cv2.imread(ruta), cv2.COLOR_BGR2RGB).astype(np.float32)
    return _cache_img[ruta]


def encuadre(src, cx, cy, z):
    """Recorta un 16:9 centrado en (cx, cy) (fracciones) con zoom z (1 = todo el ancho posible) y lo lleva a 1920x1080."""
    h, w = src.shape[:2]
    tw = min(w, h * 16 / 9) / z; th = tw * 9 / 16
    x0 = min(max(cx * w - tw / 2, 0), w - tw); y0 = min(max(cy * h - th / 2, 0), h - th)
    M = np.float32([[W / tw, 0, -x0 * W / tw], [0, H / th, -y0 * H / th]])
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


def foto(ruta, a, b, temblor=0.0, tono=(0.8, 0.85, 0.95)):
    """Plano de foto con movimiento 2,5D: interpolación suave del encuadre a → b (cx, cy, zoom) y respiración."""
    src = img_alta(ruta)

    def f(u, t):
        k = ease(u); cx, cy, z = [a[i] + (b[i] - a[i]) * k for i in range(3)]
        cx += 0.002 * math.sin(t * 1.3); cy += 0.0015 * math.sin(t * 0.9)
        if temblor:
            cx += temblor * (np.random.rand() - 0.5) * 0.01; cy += temblor * (np.random.rand() - 0.5) * 0.01
        return encuadre(src, cx, cy, z) * np.array(tono, np.float32)
    return f


class Video:
    def __init__(self, ruta, desde):
        self.ruta, self.desde = ruta, desde; self.cap = None; self.n = -1; self.ult = None

    def frame(self, t):
        if self.cap is None:
            self.cap = cv2.VideoCapture(self.ruta); self.fps = self.cap.get(5) or 30
            self.cap.set(cv2.CAP_PROP_POS_MSEC, self.desde * 1000)
        ok, fr = self.cap.read()
        if ok:
            self.ult = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB).astype(np.float32)
        return self.ult


def video(ruta, desde, a=(0.5, 0.5, 1.0), b=(0.5, 0.5, 1.08), veloc=1.0):
    v = Video(ruta, desde)

    def f(u, t):
        src = v.frame(t); k = ease(u)
        cx, cy, z = [a[i] + (b[i] - a[i]) * k for i in range(3)]
        return encuadre(src, cx, cy, z)
    return f


def fotogramas(carpeta, a=(0.5, 0.5, 1.0), b=(0.5, 0.5, 1.0)):
    fs = sorted(x for x in os.listdir(carpeta) if x.startswith('f_'))

    def f(u, t):
        i = min(len(fs) - 1, int(t * FPS)); src = cv2.cvtColor(cv2.imread(os.path.join(carpeta, fs[i])), cv2.COLOR_BGR2RGB).astype(np.float32)
        k = ease(u); cx, cy, z = [a[j] + (b[j] - a[j]) * k for j in range(3)]
        return encuadre(src, cx, cy, z) if (z != 1.0 or cx != 0.5 or cy != 0.5) else src
    return f


# ------------------------------------------------------------------ tarjetas propias
def fondo_noche():
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2)
    g = np.zeros((H, W, 3), np.float32)
    for i, c in enumerate((11, 27, 43)):
        g[..., i] = c * (1.2 - 1.2 * d)
    return np.clip(g, 0, 255)


FONDO = None


def tarjeta(dibujar):
    def f(u, t):
        global FONDO
        if FONDO is None:
            FONDO = fondo_noche()
        im = Image.fromarray(FONDO.astype(np.uint8)).convert('RGBA'); dr = ImageDraw.Draw(im)
        dibujar(dr, im, u, t)
        a = np.asarray(im.convert('RGB')).astype(np.float32)
        return encuadre(a, 0.5, 0.5, 1.0 + 0.07 * ease(u))      # empuje lento: ninguna tarjeta queda quieta
    return f


def texto_c(dr, txt, y, size, col, fnt=FB, a=255):
    fo = fuente(fnt, size); w = dr.textlength(txt, font=fo)
    dr.text(((W - w) / 2, y), txt, font=fo, fill=(*col, a))


def reloj(desde, hasta, col=BL, etiqueta='UTC', rojo_final=False):
    """Hora que corre de desde→hasta (segundos del día)."""
    def dib(dr, im, u, t):
        s = desde + (hasta - desde) * ease(u)
        hh, mm, ss = int(s // 3600), int(s % 3600 // 60), int(s % 60)
        c = ROJO if (rojo_final and u > 0.85) else col
        texto_c(dr, f'{hh:02d}:{mm:02d}:{ss:02d}', 380, 210, c, FM)
        texto_c(dr, etiqueta, 640, 44, CY)
    return tarjeta(dib)


def contador(n, etiqueta, fondo=None):
    def dib(dr, im, u, t):
        texto_c(dr, str(int(round(n * ease(min(1, u * 1.6))))), 330, 300, BL, FM)
        texto_c(dr, etiqueta, 700, 52, CY)
    return tarjeta(dib)


def capitulo(num, titulo):
    def dib(dr, im, u, t):
        a = int(255 * ease(min(1, u * 3)))
        texto_c(dr, num, 330, 160, CY, FB, a)
        txt = titulo[:max(1, int(len(titulo) * min(1, u * 2.2)))]
        texto_c(dr, txt, 560, 92, BL, FB, a)
        dr.line([(W / 2 - 220, 690), (W / 2 - 220 + 440 * ease(u * 1.5), 690)], fill=(*CY, a), width=5)
    return tarjeta(dib)


def informe():
    """Recreación tipográfica de la portada (sin el PDF todavía): se rotula la fuente."""
    def dib(dr, im, u, t):
        z = 1 + 0.05 * u
        pw, ph = int(760 * z), int(1000 * z); x0, y0 = (W - pw) // 2, int(60 - 40 * u)
        dr.rectangle([x0 + 14, y0 + 14, x0 + pw + 14, y0 + ph + 14], fill=(0, 0, 0, 120))
        dr.rectangle([x0, y0, x0 + pw, y0 + ph], fill=(232, 228, 218, 255))
        f1, f2, f3 = fuente(FB, int(30 * z)), fuente(FB, int(46 * z)), fuente(FM, int(26 * z))
        dr.text((x0 + 60 * z, y0 + 90 * z), 'COMISIÓN DE INVESTIGACIÓN DE ACCIDENTES', font=f1, fill=(40, 40, 46))
        dr.text((x0 + 60 * z, y0 + 130 * z), 'E INCIDENTES DE AVIACIÓN CIVIL', font=f1, fill=(40, 40, 46))
        dr.text((x0 + 60 * z, y0 + 300 * z), 'Informe técnico', font=f2, fill=(20, 20, 24))
        dr.text((x0 + 60 * z, y0 + 360 * z), 'IN-001/2024', font=f2, fill=(20, 20, 24))
        dr.text((x0 + 60 * z, y0 + 470 * z), '17 · 02 · 2024', font=f3, fill=(60, 60, 66))
        dr.text((x0 + 60 * z, y0 + 510 * z), 'Airbus A321 · Fráncfort → Sevilla', font=f3, fill=(60, 60, 66))
        dr.text((x0 + 60 * z, y0 + 550 * z), 'Desvío a Madrid-Barajas', font=f3, fill=(60, 60, 66))
        lbl = 'Informe CIAIAC IN-001/2024 · recreación tipográfica'
        dr.rectangle([60, H - 92, 60 + dr.textlength(lbl, font=fuente(FB, 26)) + 30, H - 46], fill=(6, 14, 24, 200))
        dr.text((75, H - 86), lbl, font=fuente(FB, 26), fill=(*BL, 255))
    return tarjeta(dib)


def onda():
    def dib(dr, im, u, t):
        texto_c(dr, 'GRABADORA DE CABINA · GRÁFICO, NO AUDIO REAL', 140, 34, CY)
        pts = []
        for x in range(120, W - 120, 4):
            k = (x - 120) / (W - 240); amp = 26 + (240 if k > 0.55 and k < 0.75 and u > 0.35 else 0) * math.exp(-((k - 0.65) / 0.05) ** 2)
            y = H / 2 + amp * math.sin(x * 0.045 + t * 9) * (0.6 + 0.4 * math.sin(x * 0.011))
            pts.append((x, y))
        n = max(2, int(len(pts) * min(1, u * 1.3)))
        dr.line(pts[:n], fill=(*CY, 255), width=4)
        if u > 0.45:
            texto_c(dr, '10:32:06', 760, 64, ROJO, FM)
    return tarjeta(dib)


def puntos_205():
    def dib(dr, im, u, t):
        k = int(205 * ease(min(1, u * 1.4)))
        for i in range(205):
            col, fila = i % 41, i // 41
            x, y = 210 + col * 37, 330 + fila * 70
            c = (AMB if i >= 199 else CY) if i < k else (40, 60, 80)
            dr.ellipse([x - 11, y - 11, x + 11, y + 11], fill=(*c, 255))
        texto_c(dr, '199 PASAJEROS + 6 TRIPULANTES', 760, 56, BL)
    return tarjeta(dib)


def barra_ocho():
    def dib(dr, im, u, t):
        texto_c(dr, 'FUERA DE LA CABINA', 300, 50, CY)
        x0, x1 = 260, W - 260; xe = x0 + (x1 - x0) * ease(u)
        dr.rectangle([x0, 470, x1, 530], outline=(*CY, 200), width=3)
        dr.rectangle([x0, 470, xe, 530], fill=(*AMB, 230))
        dr.text((x0, 560), '10:31:30', font=fuente(FM, 40), fill=(*BL, 255))
        dr.text((x1 - 190, 560), '10:39', font=fuente(FM, 40), fill=(*BL, 255))
        texto_c(dr, '≈ 8 MIN', 650, 90, AMB, FM)
    return tarjeta(dib)


def negro():
    return lambda u, t: np.zeros((H, W, 3), np.float32)


def logo():
    v = Video(f'{S}/peli/L.mp4', 0)
    return lambda u, t: cv2.resize(v.frame(t), (W, H))


# ------------------------------------------------------------------ guion de planos (dur, fuente, texto en pantalla, rótulo, subtítulo, sfx)
PR, PA = f'{ES}/puerta_rojo.png', f'{ES}/puerta_ambar.png'
CDP, CV, PAS = f'{PX}/f2576889_noche.jpg', f'{PX}/f1669254.jpg', f'{PX}/f3274568.jpg'   # CDP: parabrisas sustituido por cielo nocturno (está en tierra en el original)
P = [
    (2.0, foto(PR, (0.36, 0.48, 1.6), (0.34, 0.47, 2.0), tono=(1, 1, 1)), None, None, 'Llamó a la puerta.', ['golpes']),
    (1.4, foto(PR, (0.5, 0.5, 1.0), (0.5, 0.5, 1.06), tono=(1, 1, 1)), None, None, 'Y nadie abrió.', ['silencio', 'drone']),
    (2.7, foto(PAS, (0.5, 0.55, 1.0), (0.5, 0.5, 1.12)), ('205', 'grande'), None, 'Doscientas cinco personas volaban hacia Sevilla.', []),
    (2.6, fotogramas(GLOBOS['fra_svq']), ('FRA → SVQ', 'arriba'), None, None, ['whoosh']),
    (4.2, foto(CDP, (0.76, 0.5, 1.45), (0.75, 0.48, 1.6)), None, None, 'Al otro lado de esa puerta, el único piloto que quedaba en la cabina no podía oír nada.', ['motor']),
    (4.0, foto(PR, (0.33, 0.47, 1.7), (0.33, 0.47, 1.9), temblor=0.6, tono=(1, 1, 1)), None, None, 'Ni el timbre, ni los golpes, ni a su comandante.', ['timbre', 'golpes_sordos']),
    (3.1, video(f'{PX}/v276550.mp4', 0.5), ('10 MIN', 'grande'), 'RECREACIÓN', 'Durante diez minutos, el avión voló solo.', ['impacto']),
    (3.6, foto(PA, (0.5, 0.5, 1.15), (0.42, 0.48, 1.4), tono=(1, 1, 1)), None, None, 'Y lo peor: la puerta que estaba ahí para protegerles…', []),
    (4.2, foto(PAS, (0.5, 0.5, 1.2), (0.5, 0.45, 1.45)), None, None, '…era la que impedía entrar al único que podía ayudar.', ['riser']),
    (4.6, informe(), None, None, 'Esto no es una película. Lo investigó la comisión española de accidentes aéreos, y su informe lo cuenta segundo a segundo.', ['papel']),
    (2.6, reloj(10 * 3600 + 31 * 60 + 30, 10 * 3600 + 42 * 60 + 4), None, None, None, ['tic']),
    (3.4, video(f'{PX}/v10834.mp4', 1.0), None, None, 'Al final vas a saber si en tu próximo vuelo puede pasar lo mismo.', []),
    (3.6, fotogramas(GLOBOS['bos_den']), ('24 DIC 2026', 'arriba'), None, 'Porque esta última Nochebuena, otro piloto se quedó solo en su cabina.', ['whoosh2']),
    (1.2, logo(), None, None, None, ['logo']),
    (2.6, capitulo('1', 'UN SÁBADO NORMAL'), None, None, None, ['capitulo']),
    (4.0, fotogramas(GLOBOS['fra_zoom']), ('17 · 02 · 2024', 'arriba'), None, 'Diecisiete de febrero de 2024. Aeropuerto de Fráncfort.', []),
    (3.6, video(f'{PX}/v264862.mp4', 1.5), None, 'RECREACIÓN', 'Un Airbus A321 de Lufthansa despega rumbo a Sevilla.', ['motor_potencia']),
    (3.6, puntos_205(), None, None, 'Ciento noventa y nueve pasajeros y seis tripulantes.', ['clics']),
    (3.5, fotogramas(GLOBOS['fra_svq_vuelo']), None, None, 'Un vuelo de unas dos horas y media. Rutina.', []),
    (2.6, foto(CDP, (0.5, 0.55, 1.35), (0.5, 0.58, 1.5)), None, None, 'En crucero, los dos pilotos charlan…', ['ambiente_cabina']),
    (2.6, video(f'{PX}/v83156.mp4', 2.0), None, None, '…del tiempo y de la operación.', []),
    (3.2, foto(CDP, (0.27, 0.5, 1.45), (0.28, 0.52, 1.6)), None, None, 'Y entonces el comandante hace algo que cualquier piloto hace en un vuelo así:', ['hebilla']),
    (3.0, foto(CV, (0.5, 0.62, 1.2), (0.42, 0.62, 1.4)), None, None, 'se levanta para ir al aseo.', []),
    (3.6, reloj(10 * 3600 + 31 * 60, 10 * 3600 + 31 * 60 + 30), None, None, 'Son las diez y treinta y uno, hora universal.', ['tic2']),
    (4.4, foto(PR, (0.58, 0.55, 1.4), (0.6, 0.55, 1.7), tono=(1, 1, 1)), ('10:31:30', 'arriba'), None, 'A las diez, treinta y uno y treinta segundos, la puerta de la cabina se cierra detrás de él.', ['cierre_puerta']),
    (2.6, foto(CV, (0.5, 0.55, 1.0), (0.5, 0.55, 1.1)), ('SOLO', 'grande'), None, 'Dentro queda el copiloto. Solo.', ['drone2']),
    (4.4, foto(PAS, (0.5, 0.6, 1.1), (0.5, 0.45, 1.5)), None, None, 'Con un avión en piloto automático y doscientas cinco personas detrás.', ['ambiente_pasaje']),
    (0.8, negro(), None, None, None, ['silencio']),
    (5.2, reloj(10 * 3600 + 32 * 60 + 6, 10 * 3600 + 32 * 60 + 6, col=ROJO), None, None, 'Treinta y seis segundos después, a las diez, treinta y dos y seis segundos…', ['impacto_seco']),
    (5.0, onda(), None, None, '…la grabadora de la cabina recoge algo que no debería estar ahí.', ['tension']),
    (2.8, video(f'{PX}/v242.mp4', 40.0, (0.5, 0.5, 1.1), (0.45, 0.5, 1.35)), None, None, 'El copiloto acaba de quedar incapacitado.', ['impacto_grave']),
    (2.2, foto(CV, (0.5, 0.6, 1.35), (0.5, 0.6, 1.37)), None, None, 'De golpe. Sin aviso.', []),
    (3.6, video(f'{PX}/v276550.mp4', 5.0, (0.5, 0.5, 1.15), (0.5, 0.5, 1.0)), None, 'RECREACIÓN', 'Y nadie, en todo el avión, lo sabe.', ['viento']),
    # salto a la fila 52 (3:00)
    (0.6, negro(), None, None, None, []),
    (5.4, foto(PAS, (0.5, 0.45, 1.3), (0.5, 0.4, 1.55)), None, None, 'Mientras tanto, al otro lado de la puerta, el comandante sale del aseo.', ['pestillo']),
    (3.0, reloj(10 * 3600 + 39 * 60, 10 * 3600 + 39 * 60), None, None, 'Son las diez y treinta y nueve.', []),
    (2.4, barra_ocho(), None, None, 'Lleva fuera unos ocho minutos.', []),
    (3.0, foto(PR, (0.34, 0.47, 2.4), (0.34, 0.47, 2.8), tono=(1, 1, 1)), None, None, 'Va hacia la cabina. Marca el código.', ['teclado']),
    (3.2, foto(PR, (0.42, 0.5, 1.2), (0.42, 0.5, 1.3), tono=(1, 1, 1)), ('NO ABRE', 'grande'), None, 'Y la puerta no se abre.', ['impacto_seco2']),
]


def subtitulos(txt, d):
    """Trozos de 2-4 palabras repartidos en el plano según su longitud."""
    if not txt:
        return []
    pal = txt.split(); trozos = []; i = 0
    while i < len(pal):
        n = 3 if len(pal) - i > 4 else len(pal) - i
        trozos.append(' '.join(pal[i:i + n])); i += n
    tot = sum(len(t) for t in trozos); t0 = 0.05; out = []
    for t in trozos:
        dd = (d - 0.1) * len(t) / tot; out.append((t0, t0 + dd, t)); t0 += dd
    return out


def pintar_capas(img, u, t, d, txt, rot, subs):
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA'); dr = ImageDraw.Draw(im)
    if txt:
        s, modo = txt; a = int(255 * ease(min(1, u * d / 0.35)))
        if modo == 'grande':
            fo = fuente(FB, 170); w = dr.textlength(s, font=fo); sc = 1 + 0.08 * (1 - ease(min(1, u * d / 0.4)))
            dr.text(((W - w) / 2 + 5, H / 2 - 110 + 6), s, font=fo, fill=(0, 0, 0, int(a * 0.6)))
            dr.text(((W - w) / 2, H / 2 - 110), s, font=fo, fill=(*BL, a))
        else:
            fo = fuente(FB, 54); w = dr.textlength(s, font=fo)
            dr.rectangle([(W - w) / 2 - 24, 70, (W + w) / 2 + 24, 150], fill=(6, 14, 24, int(a * 0.75)))
            dr.text(((W - w) / 2, 82), s, font=fo, fill=(*CY, a))
    if rot:
        fo = fuente(FB, 24); dr.rectangle([50, 46, 60 + dr.textlength(rot, font=fo) + 20, 88], fill=(6, 14, 24, 190))
        dr.text((65, 52), rot, font=fo, fill=(*BL, 230))
    for t0, t1, s in subs:
        if t0 <= t < t1:
            fo = fuente(FB, 58); w = dr.textlength(s, font=fo); y = H - 190
            for dx, dy in ((3, 4), (0, 0)):
                col = (0, 0, 0, 200) if dx else (*BL, 255)
                dr.text(((W - w) / 2 + dx, y + dy), s, font=fo, fill=col)
            break
    return np.asarray(im.convert('RGB')).astype(np.float32)


def acabado(a, semilla):
    a = a * np.array([0.97, 1.0, 1.04]); a = np.clip((a - 128) * 1.06 + 128, 0, 255)
    global VIN
    a *= VIN
    a += np.random.default_rng(semilla).normal(0, 3.2, (H, W, 1))
    return np.clip(a, 0, 255).astype(np.uint8)


yy, xx = np.mgrid[0:H, 0:W]
VIN = (1 - 0.45 * np.clip(np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) - 0.45, 0, 1) ** 1.6)[..., None]


def render_plano(i):
    d, fuente_f, txt, rot, sub, _ = P[i]
    out = os.path.join(SAL, f'p{i:03d}.mp4')
    n = int(round(d * FPS)); subs = subtitulos(sub, d)
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for k in range(n):
        t = k / FPS; u = k / max(1, n - 1)
        img = fuente_f(u, t)
        img = pintar_capas(img, u, t, d, txt, rot, subs)
        pr.stdin.write(acabado(img, i * 1000 + k).tobytes())
    pr.stdin.close(); pr.wait()
    return out


# ------------------------------------------------------------------ audio provisional (síntesis variada; se sustituye por el banco)
SR = 48000


def env(n, a=0.005, r=0.3):
    t = np.arange(n) / SR; e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / r); return e


def sfx(nombre, rng):
    n = int(SR * 1.6)
    if nombre.startswith('golpes'):
        out = np.zeros(int(SR * 1.4))
        for j in range(3 if nombre == 'golpes' else 2):
            m = int(SR * 0.09); t = np.arange(m) / SR
            g = (np.sin(2 * np.pi * (90 + 20 * j) * t) * 0.9 + rng.normal(0, 0.3, m)) * np.exp(-t / 0.03)
            if nombre == 'golpes_sordos':
                g = np.convolve(g, np.ones(40) / 40, 'same')
            s = int(SR * (0.05 + j * 0.42)); out[s:s + m] += g
        return out * 0.9
    t = np.arange(n) / SR
    if nombre in ('whoosh', 'whoosh2'):
        f0 = 300 if nombre == 'whoosh' else 520
        r = rng.normal(0, 1, n); b = cv2.GaussianBlur(r.reshape(1, -1), (0, 0), sigmaX=3 if nombre == 'whoosh' else 1.5).ravel()
        return b * np.sin(np.pi * np.clip(t / 0.9, 0, 1)) ** 2 * 0.6
    if nombre.startswith('impacto'):
        f0 = {'impacto': 48, 'impacto_seco': 70, 'impacto_grave': 38, 'impacto_seco2': 62}[nombre]
        return (np.sin(2 * np.pi * f0 * t * (1 - 0.3 * t)) + rng.normal(0, 0.15, n) * np.exp(-t / 0.02)) * np.exp(-t / 0.45) * 0.9
    if nombre == 'riser':
        return np.sin(2 * np.pi * (200 + 900 * t ** 2) * t) * (t / 1.6) ** 2 * 0.35
    if nombre in ('tic', 'tic2'):
        out = np.zeros(int(SR * 2.4)); f = 2500 if nombre == 'tic' else 1800
        for j in range(8 if nombre == 'tic' else 3):
            m = 900; s = int(SR * j * (0.3 if nombre == 'tic' else 0.8)); out[s:s + m] += np.sin(2 * np.pi * f * np.arange(m) / SR) * np.exp(-np.arange(m) / 150)
        return out * 0.35
    if nombre == 'timbre':
        tt = t[:int(SR * 0.9)]; return (np.sin(2 * np.pi * 880 * tt) + 0.5 * np.sin(2 * np.pi * 1320 * tt)) * np.exp(-tt / 0.5) * 0.25
    if nombre == 'papel':
        r = rng.normal(0, 1, int(SR * 0.6)); return np.convolve(r, [1, -1], 'same') * np.exp(-np.arange(len(r)) / (SR * 0.2)) * 0.15
    if nombre == 'cierre_puerta':
        m = int(SR * 0.5); tt = np.arange(m) / SR
        return (np.sin(2 * np.pi * 120 * tt) * np.exp(-tt / 0.08) + 0.5 * np.sin(2 * np.pi * 2200 * tt) * np.exp(-tt / 0.01)) * 0.8
    if nombre == 'hebilla':
        m = int(SR * 0.25); tt = np.arange(m) / SR; return np.sin(2 * np.pi * 3100 * tt) * np.exp(-tt / 0.008) * 0.5
    if nombre == 'pestillo':
        m = int(SR * 0.3); tt = np.arange(m) / SR; return (np.sin(2 * np.pi * 1700 * tt) * np.exp(-tt / 0.012) + rng.normal(0, 0.1, m) * np.exp(-tt / 0.02)) * 0.5
    if nombre == 'teclado':
        out = np.zeros(int(SR * 1.6))
        for j, f in enumerate((1209, 1336, 1477, 1209)):
            m = int(SR * 0.12); s = int(SR * (0.1 + j * 0.28)); out[s:s + m] += np.sin(2 * np.pi * f * np.arange(m) / SR) * 0.3
        return out
    if nombre == 'clics':
        out = np.zeros(int(SR * 2.0))
        for j in range(14):
            s = int(SR * j * 0.13); out[s:s + 300] += rng.normal(0, 0.3, 300) * np.exp(-np.arange(300) / 60)
        return out
    if nombre == 'logo':
        return np.sin(2 * np.pi * 220 * t * (1 + t)) * np.exp(-t / 0.4) * 0.3
    if nombre == 'capitulo':
        return np.sin(2 * np.pi * 42 * t) * np.exp(-t / 0.7) * 0.9
    return np.zeros(1)


AMBIENTES = {'motor': (110, 0.10), 'motor_potencia': (160, 0.18), 'ambiente_cabina': (95, 0.08), 'ambiente_pasaje': (80, 0.07), 'viento': (60, 0.12),
             'drone': (55, 0.10), 'drone2': (46, 0.12), 'tension': (73, 0.10)}


def componer_audio(dur_tot, inicios):
    rng = np.random.default_rng(7); n = int(SR * (dur_tot + 1)); a = np.zeros(n)
    # cama musical provisional por bloques: prólogo (drone), cap. 1 (pulso suave), salto a 3:00 (ostinato)
    t = np.arange(n) / SR
    cama = 0.06 * np.sin(2 * np.pi * 55 * t) + 0.03 * np.sin(2 * np.pi * 82.4 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.25 * t))
    pulso = 0.05 * np.sin(2 * np.pi * 110 * t) * (np.sin(2 * np.pi * 1.6 * t) > 0.6)
    silencios = []
    for (t0, d, nombres) in inicios:
        for nm in nombres:
            s = int(t0 * SR)
            if nm == 'silencio':
                silencios.append((t0, t0 + d)); continue
            if nm in AMBIENTES:
                f0, g = AMBIENTES[nm]; m = int(d * SR); tt = np.arange(m) / SR
                r = cv2.GaussianBlur(rng.normal(0, 1, m).reshape(1, -1), (0, 0), sigmaX=SR / f0 / 2).ravel()
                x = (r / (np.abs(r).max() + 1e-9)) * g * np.minimum(1, tt / 0.3) * np.minimum(1, (d - tt) / 0.3)
                a[s:s + m] += x[:len(a) - s]; continue
            x = sfx(nm, rng); a[s:s + len(x)] += x[:len(a) - s]
    mus = cama.copy(); i_cap = [t0 for t0, d, nm in inicios if 'capitulo' in nm]
    if i_cap:
        s = int(i_cap[0] * SR); mus[s:] = cama[s:] * 0.6 + pulso[s:]
    for s0, s1 in silencios:
        i0, i1 = int(s0 * SR), int(s1 * SR); mus[i0:i1] = 0; a[i0:i1] *= 0
    out = a + mus
    out = out / (np.abs(out).max() + 1e-9) * 0.8
    ruta = os.path.join(SAL, 'audio_provisional.wav')
    with wave.open(ruta, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
    return ruta


if __name__ == '__main__':
    with Pool(4) as pool:
        fs = pool.map(render_plano, range(len(P)))
    lst = os.path.join(SAL, 'lista.txt'); open(lst, 'w').write(''.join(f"file '{f}'\n" for f in fs))
    mudo = os.path.join(SAL, 'mudo.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', mudo], check=True)
    t = 0.0; inicios = []
    for d, _, _, _, _, nm in P:
        inicios.append((t, d, nm)); t += d
    au = componer_audio(t, inicios)
    final = os.path.join(SAL, 'escena_prueba_sin_norm.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mudo, '-i', au, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-shortest', final], check=True)
    for f in fs:
        os.remove(f)
    print('duración', round(t, 1), final)
