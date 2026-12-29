import re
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


FJP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'      # japonés (Barlow no tiene glifos CJK)
_CJK = re.compile(r'[\u3000-\u9fff\uff00-\uffef]')


def fuente_para(p, s, txt):
    return fuente(FJP if _CJK.search(txt or '') else p, s)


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
        texto_c(dr, 'GRABADORA DE CABINA · GRÁFICO, NO AUDIO REAL', 140, 40, CY)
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
    """10:31:30 sale el comandante · 10:32:06 copiloto inconsciente · 10:39 vuelve a la puerta (cifras del informe indexado, PENDIENTE PDF)."""
    def dib(dr, im, u, t):
        x0, x1 = 200, W - 200; T0, T1 = 10 * 3600 + 31 * 60 + 30, 10 * 3600 + 42 * 60 + 4
        X = lambda s_: x0 + (x1 - x0) * (s_ - T0) / (T1 - T0)
        ahora = T0 + (10 * 3600 + 39 * 60 - T0) * ease(u)
        dr.rectangle([x0, 470, x1, 530], outline=(*CY, 160), width=3)
        dr.rectangle([X(T0), 470, X(min(ahora, 10 * 3600 + 32 * 60 + 6)), 530], fill=(*AMB, 220))
        if ahora > 10 * 3600 + 32 * 60 + 6:
            dr.rectangle([X(10 * 3600 + 32 * 60 + 6), 470, X(ahora), 530], fill=(*ROJO, 230))
        for k_, (s_, lab) in enumerate(((T0, '10:31:30'), (10 * 3600 + 32 * 60 + 6, '10:32:06'), (10 * 3600 + 39 * 60, '10:39'), (T1, '10:42:04'))):
            dr.line([(X(s_), 450), (X(s_), 550 + (40 if k_ == 1 else 0))], fill=(*BL, 160), width=2)
            dr.text((X(s_) - (130 if k_ == 0 else 0 if k_ == 1 else 50), 565 + (40 if k_ == 1 else 0)), lab, font=fuente(FM, 30), fill=(*BL, 230))
        dr.text((x0, 380), 'EL COMANDANTE, FUERA', font=fuente(FB, 34), fill=(*AMB, 255))
        txt = 'EL COPILOTO, INCONSCIENTE'
        dr.text((x1 - dr.textlength(txt, font=fuente(FB, 34)), 380), txt, font=fuente(FB, 34), fill=(*ROJO, 255))
        texto_c(dr, 'EL COMANDANTE LLEVA FUERA ≈ 8 MIN', 660, 50, AMB)
        texto_c(dr, 'SIN NADIE DESPIERTO A LOS MANDOS: ≈ 7 MIN… Y SUMANDO', 730, 38, ROJO)
    return tarjeta(dib)


def negro():
    return lambda u, t: np.zeros((H, W, 3), np.float32)


def logo():
    v = Video(f'{S}/peli/L.mp4', 0)
    return lambda u, t: cv2.resize(v.frame(t), (W, H))


# ------------------------------------------------------------------ guion de planos (dur, fuente, texto en pantalla, rótulo, subtítulo, sfx)
PR, PA = f'{ES}/puerta_rojo.png', f'{ES}/puerta_ambar.png'
CDP, CV, PAS = f'{PX}/f2576889_noche.jpg', f'{PX}/f1669254.jpg', f'{PX}/f3274568.jpg'   # CDP: parabrisas sustituido por cielo nocturno (está en tierra en el original)
DA = f'{ES}/puerta_anim'
CK, P737, CW, AIS = f'{PX}/f5706266.jpg', f'{PX}/f562590.jpg', f'{PX}/f100624.jpg', f'{PX}/f2171956.jpg'
T = lambda h, m, s_: h * 3600 + m * 60 + s_
# (dur, imagen, texto en pantalla, rótulo, subtítulo, sonido [(archivo_del_banco | propio:..., desfase_s, ganancia_dB)])
P = [
    (3.4, fotogramas(f'{DA}/D1'), None, None, 'Llamó a la puerta. Y nadie abrió.', [('propio:golpes', 0.05, 0), ('braam_drone/drone_tenso_03.flac', 1.9, -6)]),
    (2.7, foto(PAS, (0.5, 0.55, 1.0), (0.5, 0.5, 1.12)), ('205', 'grande'), None, 'Doscientas cinco personas volaban hacia Sevilla.', []),
    (2.6, fotogramas(GLOBOS['fra_svq']), ('FRA → SVQ', 'arriba'), None, None, [('whoosh/whoosh_aire_03.flac', 0.0, -4)]),
    (4.2, foto(CDP, (0.76, 0.5, 1.45), (0.75, 0.48, 1.6)), None, None, 'Al otro lado de esa puerta, el único piloto que quedaba en la cabina no podía oír nada.', [('ambiente/ambiente_cabina_avion_01.flac', 0.0, -2)]),
    (4.0, foto(CK, (0.55, 0.5, 1.05), (0.6, 0.5, 1.25), temblor=0.4), None, None, 'Ni el timbre, ni los golpes, ni a su comandante.', [('propio:timbre', 0.3, -3), ('propio:golpes_sordos', 1.6, -4)]),
    (3.1, video(f'{PX}/v9761.mp4', 2.0), ('10 MIN', 'grande'), None, 'Durante diez minutos, el avión voló solo.', [('impacto/impacto_cine_02.flac', 0.0, -2)]),
    (3.6, foto(f'{PX}/f4936557.jpg', (0.5, 0.62, 1.0), (0.5, 0.6, 1.15), tono=(0.55, 0.65, 0.95)), None, None, 'Y lo peor: la puerta que estaba ahí para protegerles…', []),
    (4.2, foto(P737, (0.5, 0.6, 1.0), (0.5, 0.65, 1.25)), None, None, '…era la que impedía entrar al único que podía ayudar.', [('riser/riser_tension_02.flac', -1.5, -6)]),
    (4.6, informe(), None, None, 'Esto no es una película. Lo investigó la comisión española de accidentes aéreos, y su informe lo cuenta segundo a segundo.', [('foley/foley_papel_hoja_02.flac', 0.2, -4)]),
    (2.6, video(f'{PX}/v255761.mp4', 3.0), ((T(10, 31, 30), T(10, 42, 4)), 'reloj_corre'), None, None, [('foley/foley_reloj_01.flac', 0.0, -6)]),
    (3.4, video(f'{PX}/v10834.mp4', 1.0), None, None, 'Al final vas a saber si en tu próximo vuelo puede pasar lo mismo.', []),
    (3.6, fotogramas(GLOBOS['bos_den']), ('24 DIC 2026', 'arriba'), None, 'Porque esta última Nochebuena, otro piloto se quedó solo en su cabina.', [('whoosh/whoosh_doppler_02.flac', 0.0, -5)]),
    (1.2, logo(), None, None, None, [('propio:logo', 0.0, -4)]),
    (2.6, capitulo('1', 'UN SÁBADO NORMAL'), None, None, None, [('impacto/impacto_tambor_02.flac', 0.0, -2), ('silencio', 0, 0)]),
    (4.0, fotogramas(GLOBOS['fra_zoom']), ('17 · 02 · 2024', 'arriba'), None, 'Diecisiete de febrero de 2024. Aeropuerto de Fráncfort.', []),
    (3.6, video(f'{PX}/v26569.mp4', 2.0), None, None, 'Un Airbus A321 de Lufthansa despega rumbo a Sevilla.', [('ambiente/ambiente_viento_02.flac', 0.0, -2)]),
    (3.6, puntos_205(), None, None, 'Ciento noventa y nueve pasajeros y seis tripulantes.', []),
    (3.5, fotogramas(GLOBOS['fra_svq_vuelo']), None, None, 'Un vuelo de unas dos horas y media. Rutina.', []),
    (2.6, foto(CDP, (0.5, 0.55, 1.35), (0.5, 0.58, 1.5)), None, None, 'En crucero, los dos pilotos charlan…', [('ambiente/ambiente_cabina_avion_02.flac', 0.0, -2)]),
    (2.6, video(f'{PX}/v83156.mp4', 2.0), None, None, '…del tiempo y de la operación.', []),
    (3.2, foto(P737, (0.3, 0.55, 1.4), (0.32, 0.57, 1.55)), None, None, 'Y entonces el comandante hace algo que cualquier piloto hace en un vuelo así:', [('foley/foley_cerrojo_01.flac', 2.4, -6)]),
    (3.0, foto(CV, (0.5, 0.62, 1.2), (0.42, 0.62, 1.4)), None, None, 'se levanta para ir al aseo.', []),
    (3.6, video(f'{PX}/v32564.mp4', 2.0), ((T(10, 31, 0), T(10, 31, 30)), 'reloj_corre'), None, 'Son las diez y treinta y uno, hora universal.', []),
    (4.4, foto(CK, (0.5, 0.5, 1.3), (0.45, 0.5, 1.5)), ('10:31:30', 'arriba'), None, 'A las diez, treinta y uno y treinta segundos, la puerta de la cabina se cierra detrás de él.', [('foley/foley_puerta_golpe_01.flac', 2.6, -3)]),
    (2.6, foto(CV, (0.5, 0.55, 1.0), (0.5, 0.55, 1.1)), ('SOLO', 'grande'), None, 'Dentro queda el copiloto. Solo.', []),
    (4.4, foto(PAS, (0.5, 0.6, 1.1), (0.5, 0.45, 1.5)), None, None, 'Con un avión en piloto automático y doscientas cinco personas detrás.', []),
    (0.8, negro(), None, None, None, [('silencio', 0, 0)]),
    (5.2, video(f'{PX}/v22245.mp4', 4.0, (0.5, 0.5, 1.15), (0.5, 0.5, 1.3)), ((T(10, 32, 6), T(10, 32, 6)), 'reloj_rojo'), None, 'Treinta y seis segundos después, a las diez, treinta y dos y seis segundos…', [('impacto/impacto_seco_03.flac', 0.0, -2)]),
    (5.0, onda(), None, None, '…la grabadora de la cabina recoge algo que no debería estar ahí.', [('braam_drone/drone_tenso_06.flac', 0.0, -9), ('digital/digital_glitch_04.flac', 1.9, -8)]),
    (2.8, video(f'{PX}/v242.mp4', 40.0, (0.5, 0.5, 1.1), (0.45, 0.5, 1.35)), None, None, 'El copiloto acaba de quedar incapacitado.', [('impacto/impacto_cine_07.flac', 0.0, -3)]),
    (2.2, video(f'{PX}/v83156.mp4', 8.0, (0.6, 0.4, 1.3), (0.6, 0.4, 1.32)), None, None, 'De golpe. Sin aviso.', []),
    (3.6, video(f'{PX}/v32564.mp4', 9.0, (0.5, 0.5, 1.0), (0.5, 0.5, 1.12)), None, None, 'Y nadie, en todo el avión, lo sabe.', [('ambiente/ambiente_viento_01.flac', 0.0, -3)]),
    # salto a la fila 52 (3:00)
    (0.6, negro(), None, None, None, [('whoosh/whoosh_succion_reverse_03.flac', -0.6, -6)]),
    (5.4, foto(AIS, (0.5, 0.5, 1.0), (0.5, 0.45, 1.25)), None, None, 'Mientras tanto, al otro lado de la puerta, el comandante sale del aseo.', [('foley/foley_puerta_chirrido_01.flac', 0.3, -8)]),
    (3.0, foto(AIS, (0.45, 0.4, 1.45), (0.47, 0.4, 1.6)), ((T(10, 39, 0), T(10, 39, 0)), 'reloj'), None, 'Son las diez y treinta y nueve.', []),
    (2.4, barra_ocho(), None, None, 'Lleva fuera unos ocho minutos.', []),
    (3.0, fotogramas(f'{DA}/D2'), None, None, 'Va hacia la cabina. Marca el código.', [('propio:teclado', 0.0, -3)]),
    (3.2, fotogramas(f'{DA}/D3'), ('NO ABRE', 'grande'), None, 'Y la puerta no se abre.', [('digital/digital_alarma_02.flac', 0.1, -12), ('impacto/impacto_metal_03.flac', 0.0, -3)]),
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
    if txt and not txt[1].startswith('reloj'):
        s, modo = txt; a = int(255 * ease(min(1, u * d / 0.35)))
        if modo == 'mini_a':                               # primer plano = miniatura A: «10» blanco y «MINUTOS» ámbar en el tercio derecho
            n_, pal_ = s.split(' ', 1); sc_ = W / 1920; a = 255   # visible desde el fotograma 1
            for tx_, tam_, col_, y_ in ((n_, 330, BL, 190), (pal_, 185, (255, 176, 30), 575)):
                fo = fuente_para(FB, int(tam_ * sc_), tx_); w = dr.textlength(tx_, font=fo); x_ = W - 40 * sc_ - w
                sh_ = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh_).text((x_ + 10 * sc_, y_ * sc_ + 12 * sc_), tx_, font=fo, fill=(0, 0, 0, int(a * 0.92)))
                im.alpha_composite(Image.fromarray(cv2.GaussianBlur(np.asarray(sh_), (0, 0), 9 * sc_))); dr = ImageDraw.Draw(im)
                dr.text((x_, y_ * sc_), tx_, font=fo, fill=(*col_, a))
        elif modo == 'grande':
            fo = fuente_para(FB, 170, s); w = dr.textlength(s, font=fo); sc = 1 + 0.08 * (1 - ease(min(1, u * d / 0.4)))
            dr.text(((W - w) / 2 + 5, H / 2 - 110 + 6), s, font=fo, fill=(0, 0, 0, int(a * 0.6)))
            dr.text(((W - w) / 2, H / 2 - 110), s, font=fo, fill=(*BL, a))
        else:
            fo = fuente_para(FB, 54, s); w = dr.textlength(s, font=fo)
            caja = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(caja).rectangle([(W - w) / 2 - 24, 70, (W + w) / 2 + 24, 150], fill=(6, 14, 24, int(a * 0.75)))
            im.alpha_composite(caja); dr = ImageDraw.Draw(im)
            dr.text(((W - w) / 2, 82), s, font=fo, fill=(*CY, a))
    if txt and txt[1].startswith('reloj'):
        (a0, a1), modo = txt; sv = a0 + (a1 - a0) * ease(u)
        hh, mm, ss = int(sv // 3600), int(sv % 3600 // 60), int(sv % 60)
        s_ = f'{hh:02d}:{mm:02d}:{ss:02d}'; col = ROJO if modo == 'reloj_rojo' else BL
        fo = fuente(FM, 190); w = dr.textlength(s_, font=fo); al = int(255 * ease(min(1, u * d / 0.3)))
        capa_ = Image.new('RGBA', im.size, (0, 0, 0, 0)); dc = ImageDraw.Draw(capa_)
        dc.text(((W - w) / 2, H / 2 - 150), s_, font=fo, fill=(*col, al))
        glow = Image.fromarray(cv2.GaussianBlur(np.asarray(capa_), (0, 0), 14))
        velo = Image.new('RGBA', im.size, (0, 0, 0, int(80 * al / 255)))
        im.alpha_composite(velo); im.alpha_composite(glow); im.alpha_composite(capa_); dr = ImageDraw.Draw(im)
        fo2 = fuente(FB, 40); w2 = dr.textlength('UTC', font=fo2); dr.text(((W - w2) / 2, H / 2 + 70), 'UTC', font=fo2, fill=(*CY, al))
        txt = None
    if rot:
        fo = fuente(FB, 36); caja = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(caja).rectangle([50, 40, 60 + dr.textlength(rot, font=fo) + 20, 92], fill=(6, 14, 24, 190))
        im.alpha_composite(caja); dr = ImageDraw.Draw(im)
        dr.text((65, 46), rot, font=fo, fill=(*BL, 230))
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


BANCO = os.path.abspath(os.path.join(AQUI, '../../../../../ESTUDIO/SFX_BANCO'))
FAM_PROPIO = {'golpes': 'foley', 'golpes_sordos': 'foley', 'timbre': 'digital', 'teclado': 'digital', 'logo': 'impacto'}


def leer_flac(ruta):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', ruta, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)


def componer_audio(dur_tot, inicios):
    """Mezcla con el banco ESTUDIO/SFX_BANCO (más 5 foley propios del gráfico de la puerta) y escribe eventos_sfx.csv."""
    rng = np.random.default_rng(7); n = int(SR * (dur_tot + 1)); a = np.zeros(n)
    t = np.arange(n) / SR
    # cama musical PROVISIONAL (síntesis): prólogo = drone grave; cap. 1 = pulso; tramo del 3:00 = ostinato más tenso
    drone = 0.05 * np.sin(2 * np.pi * 55 * t) + 0.025 * np.sin(2 * np.pi * 82.4 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.2 * t))
    # sin puertas cuadradas (sonaban a tic de reloj continuo): envolventes suaves y lentas
    pulso = 0.022 * np.sin(2 * np.pi * 110 * t) * np.sin(np.pi * 0.4 * t) ** 2 + 0.03 * np.sin(2 * np.pi * 55 * t)
    osti = 0.02 * np.sin(2 * np.pi * 146.8 * t) * np.sin(np.pi * 0.8 * t) ** 2 + 0.03 * np.sin(2 * np.pi * 73.4 * t)
    mus = drone.copy(); filas = ['t_segundos,archivo,familia']
    t_cap = next((t0 for t0, d, l in inicios if any(x[0] == 'impacto/impacto_tambor_02.flac' for x in l)), None)
    t_300 = next((t0 for t0, d, l in inicios if any(x[0] == 'whoosh/whoosh_succion_reverse_03.flac' for x in l)), None)
    if t_cap is not None:
        s0 = int(t_cap * SR); mus[s0:] = pulso[s0:]
    if t_300 is not None:
        s0 = int(t_300 * SR); mus[s0:] = osti[s0:]
    for (t0, d, lista) in inicios:
        for nombre, off, gdb in lista:
            if nombre == 'silencio':
                i0, i1 = int(t0 * SR), int((t0 + d) * SR); mus[i0:i1] = 0; continue
            if nombre.startswith('propio:'):
                k = nombre.split(':')[1]; x = sfx(k, rng); fam = FAM_PROPIO[k]; clave = f'propio_{k}'
            else:
                x = leer_flac(os.path.join(BANCO, nombre)); fam = ''; clave = nombre
                if nombre.startswith('ambiente/'):
                    m = int(d * SR); x = x[:m]; ft = np.minimum(1, np.minimum(np.arange(len(x)), len(x) - np.arange(len(x))) / (0.6 * SR)); x = x * ft
            if 'reloj' in nombre:
                x = x[:int(min(d, 3.5) * SR)] * np.minimum(1, (np.arange(min(len(x), int(min(d, 3.5) * SR)))[::-1]) / (0.3 * SR))
            x = x * 10 ** (gdb / 20)
            s0 = int((t0 + off) * SR)
            if s0 < 0:
                x = x[-s0:]; s0 = 0
            e = min(len(a), s0 + len(x)); a[s0:e] += x[:e - s0]
            filas.append(f'{t0 + off:.2f},{clave},{fam}')
    out = a + mus
    out = out / (np.abs(out).max() + 1e-9)
    out = np.tanh(out * 2.2) / np.tanh(2.2) * 0.89      # saturación suave: sube la sonoridad sin picos (los picos los limita el máster)
    ruta = os.path.join(SAL, 'audio_banco.wav')
    with wave.open(ruta, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
    open(os.path.join(SAL, 'eventos_sfx.csv'), 'w').write('\n'.join(filas) + '\n')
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
