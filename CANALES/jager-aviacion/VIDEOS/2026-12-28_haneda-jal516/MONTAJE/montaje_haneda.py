"""Haneda, JAL 516 · montaje completo a partir de plan_haneda.py (fases 2-4 aprobadas por Operaciones el 28/12). Motor heredado de montaje_v2.py (Solo en la cabina).
Estilo de la escena v3 aprobada: Pixabay etalonado con 2,5D, puerta propia, páginas reales del informe con marcador,
globo propio, relojes integrados y gráficos propios. Música PROVISIONAL (síntesis) hasta que Christian decida.
Uso: python3 montaje_v2.py [--desde N --hasta M]  → SALIDA_V2/solo_en_la_cabina_v2_sin_voz.mp4
"""
import os, sys, json, math, re, subprocess, wave, hashlib
from multiprocessing import Pool
import numpy as np, cv2
cv2.setNumThreads(1)
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import escena_prueba as E          # utilidades de la escena v3 aprobada (encuadre, foto, vídeo, capas, acabado, audio)
import plan_haneda as PL
from escena_prueba import W, H, FPS, CY, AMB, ROJO, BL, fuente, ease, encuadre
# tipografía del canal (ESTILO.md): Barlow Condensed para títulos y subtítulos, B612 para datos y horas
FUENTES = '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes'
FB = f'{FUENTES}/BarlowCondensed-Bold.ttf'; FM = f'{FUENTES}/B612-Bold.ttf'
E.FB, E.FM = FB, FM
E.texto_c.__defaults__ = (FB, 255)
texto_c = E.texto_c

S = E.S; PX = E.PX; ES = E.ES
PAG = os.path.join(os.path.dirname(AQUI), 'INFORME_PAGINAS')
SAL = os.path.join(AQUI, 'SALIDA' if PL.USAR_VOZ else 'SALIDA_SIN_VOZ'); os.makedirs(SAL, exist_ok=True)
VOZ_DIR = os.path.join(os.path.dirname(AQUI), 'AUDIO')
DA = f'{ES}/puerta_anim'
VERDE = (80, 230, 140)
GL = {**json.load(open(f'{ES}/globos.json')), **json.load(open(f'{ES}/globos2.json')), **json.load(open(f'{ES}/globos3.json'))}
BBOX = json.load(open(f'{S}/ciaiac_pdf/bbox.json'))
FUENTE_DOC = 'Fuente: Informe CIAIAC IN-001/2024'

FOTOS = {'CDP': 'f2576889_noche', 'CV': 'f1669254', 'PAS': 'f3274568', 'CK': 'f5706266', 'P737': 'f562590', 'AIS': 'f2171956',
         'CAB': 'f4936557', 'GAL': 'f64383', 'BAR': 'f2872910', 'T12': 'f3482242', 'PIL2': 'f2671082', 'PAX1': 'f2594469', 'PAX2': 'f698539', 'PAX3': 'f612508', 'VEN2': 'f4252410'}
VIDEOS = {'RWY': 'v396019', 'RWY2': 'v131432', 'APT': 'v255761', 'TOK': 'v213815', 'TOKT': 'v211067', 'VENT': 'v10834', 'FUEGO': 'v21531', 'FUEGO2': 'v200715', 'HUMO': 'v3068', 'HUMO2': 'v36098', 'CKN': 'v242', 'SKY': 'v256109', 'LUNA': 'v365284', 'OVH': 'v83156'}
VID_ENC = {'RWY': ((0.5, 0.78, 1.9), (0.5, 0.74, 2.1)), 'RWY2': ((0.84, 0.62, 2.1), (0.82, 0.6, 2.2)), 'TOKT': ((0.5, 0.5, 1.0), (0.5, 0.45, 1.08))}
# encuadres fijos para fotos que lo necesitan (BAR: recorte sin aviones con librea; CAB: vertical)
ENC_FIJO = {'PAX3': ((0.3, 0.15, 2.0), (0.36, 0.17, 2.1)),   # solo los compartimentos: fuera la pegatina «A320-200» y la cara del tripulante
            'BAR': ((0.5, 0.28, 1.6), (0.55, 0.27, 1.75)), 'CAB': ((0.5, 0.62, 1.0), (0.5, 0.6, 1.15)),
            'CDP': ((0.76, 0.5, 1.45), (0.75, 0.48, 1.6))}      # CDP: solo el asiento derecho (un piloto)
CDP_IZQ = ((0.26, 0.5, 1.45), (0.27, 0.48, 1.6))                 # el comandante en su asiento (fila de «toma los mandos»)
PRESETS = [((0.5, 0.5, 1.05), (0.5, 0.5, 1.22)), ((0.38, 0.5, 1.25), (0.62, 0.5, 1.25)), ((0.62, 0.5, 1.25), (0.4, 0.52, 1.3)),
           ((0.5, 0.42, 1.35), (0.5, 0.55, 1.15)), ((0.5, 0.55, 1.3), (0.5, 0.5, 1.05)), ((0.45, 0.6, 1.2), (0.55, 0.4, 1.35))]


def h(n, k=0):
    return int(hashlib.md5(f'{n}-{k}'.encode()).hexdigest(), 16)


# ------------------------------------------------------------------ fuentes base
_dur_vid = {}


def dur_video(clave):
    if clave not in _dur_vid:
        c = cv2.VideoCapture(f'{PX}/{VIDEOS[clave]}.mp4'); _dur_vid[clave] = c.get(7) / (c.get(5) or 30); c.release()
    return _dur_vid[clave]


def src_foto(clave, n, k=0):
    a, b = ENC_FIJO.get(clave, PRESETS[h(n, k) % len(PRESETS)])
    if clave == 'CDP' and PL.P[n - 1][1].startswith('A las diez y cuarenta y dos toma'):
        a, b = CDP_IZQ
    if clave == 'CDP' and k == 3:
        a, b = (a[0], a[1], a[2] + 0.25), (b[0], b[1] + 0.03, b[2] + 0.3)
    tono = (0.55, 0.65, 0.95) if clave == 'CAB' else (0.8, 0.85, 0.95)
    return E.foto(f'{PX}/{FOTOS[clave]}.jpg', a, b, tono=tono)


def src_video(clave, n, dur, k=0):
    dv = dur_video(clave); desde = (h(n, k) % 1000) / 1000 * max(0.0, dv - dur - 0.5)
    a, b = VID_ENC.get(clave, PRESETS[h(n, k + 7) % 3])
    if clave not in VID_ENC:
        a = (a[0], a[1], max(1.0, a[2] - 0.1)); b = (b[0], b[1], max(1.02, b[2] - 0.1))
    zmin = {'LUNA': 1.24}.get(clave)              # el vídeo de la luna trae bandas negras laterales de ~150 px
    if zmin:
        a = (0.5, a[1], max(zmin, a[2])); b = (0.5, b[1], max(zmin + 0.04, b[2]))
    f = E.video(f'{PX}/{VIDEOS[clave]}.mp4', desde, a, b)
    return lambda u, t: f(u, t) * np.array((0.85, 0.9, 1.0), np.float32)


def src_frames(carpeta, fps, inicio=0.0, a=(0.5, 0.5, 1.0), b=(0.5, 0.5, 1.06)):
    fs = sorted(x for x in os.listdir(carpeta) if x.startswith('f_'))
    cache = {}

    def f(u, t):
        i = min(len(fs) - 1, int((inicio + t) * fps))
        if i not in cache:
            cache.clear(); cache[i] = cv2.cvtColor(cv2.imread(os.path.join(carpeta, fs[i])), cv2.COLOR_BGR2RGB).astype(np.float32)
        k = ease(u); cx, cy, z = [a[j] + (b[j] - a[j]) * k for j in range(3)]
        return encuadre(cache[i], cx, cy, z)
    return f


# ------------------------------------------------------------------ fondos y placas para gráficos
_placas = {}


def placa(clave='CDP'):
    if clave not in _placas:
        im = E.img_alta(f'{PX}/{FOTOS[clave]}.jpg'); im = encuadre(im, 0.5, 0.5, 1.0)
        im = cv2.GaussianBlur(im, (0, 0), 28) * np.array((0.32, 0.38, 0.5), np.float32)
        _placas[clave] = im
    return _placas[clave]


def lienzo(u, clave='CDP'):
    a = encuadre(placa(clave), 0.5, 0.5, 1.0 + 0.06 * ease(u))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')


def panel(im, caja, alfa=170, borde=CY):
    c = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle(caja, 18, fill=(6, 14, 24, alfa), outline=(*borde, 110), width=2)
    im.alpha_composite(c)


def glow_texto(im, xy, txt, size, col, fnt=FB, a=255, centro=True, blur=10):
    """Texto con halo; el desenfoque se hace solo en la caja del texto (rápido)."""
    size = max(36, size)
    if fnt == FB:
        txt = txt.replace('→', '›')
    fo = E.fuente_para(fnt, size, txt); x, y = xy
    l, t_, r, b_ = fo.getbbox(txt)
    if centro:
        x -= (r - l) / 2 + l
    pad = int(blur * 3) + 4
    cw, ch = int(r - l) + 2 * pad, int(b_ - t_) + 2 * pad
    c = Image.new('RGBA', (max(1, cw), max(1, ch)), (0, 0, 0, 0))
    ImageDraw.Draw(c).text((pad - l, pad - t_), txt, font=fo, fill=(*col, a))
    g = Image.fromarray(cv2.GaussianBlur(np.asarray(c), (0, 0), blur))
    ox, oy = int(round(x + l - pad)), int(round(y + t_ - pad))
    sx, sy = max(0, -ox), max(0, -oy)
    if ox >= im.width or oy >= im.height or ox + c.width <= 0 or oy + c.height <= 0:
        return
    for capa_ in (g, c):
        cr = capa_.crop((sx, sy, min(capa_.width, im.width - ox), min(capa_.height, im.height - oy)))
        if cr.width > 0 and cr.height > 0:
            im.alpha_composite(cr, dest=(ox + sx, oy + sy))


def a_float(im, u, empuje=0.05):
    a = np.asarray(im.convert('RGB')).astype(np.float32)
    return encuadre(a, 0.5, 0.5, 1.0 + empuje * ease(u))


def pie_fuente(im, txt, a=230):
    d = ImageDraw.Draw(im); fo = fuente(FB, 36); w = d.textlength(txt, font=fo)
    c = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(c).rectangle([50, 40, 60 + w + 30, 92], fill=(6, 14, 24, 200)); im.alpha_composite(c)
    ImageDraw.Draw(im).text((65, 46), txt, font=fo, fill=(*BL, a))


# ------------------------------------------------------------------ documento (páginas reales con marcador)
_pag = {}


def pagina(p):
    if p not in _pag:
        im = cv2.cvtColor(cv2.imread(f'{PAG}/ciaiac_in001_p{p:02d}.jpg'), cv2.COLOR_BGR2RGB).astype(np.float32)
        _pag[p] = im
    return _pag[p]


def buscar(p, frase):
    """Rectángulos (en píxeles de la página a 200 ppp) de las palabras de la frase, por renglón."""
    d = BBOX[str(p)]; ws = d['words']; esc = 200 / 72
    tok = [re.sub(r'\W', '', x).lower() for x in frase.split()]
    lim = [re.sub(r'\W', '', w[4]).lower() for w in ws]
    for i in range(len(ws) - len(tok) + 1):
        if all(lim[i + j] == tok[j] for j in range(len(tok))):
            sel = ws[i:i + len(tok)]; filas = {}
            for x0, y0, x1, y1, _ in sel:
                k = round(y0)
                filas.setdefault(k, [x0, y0, x1, y1]); r = filas[k]
                r[0], r[1], r[2], r[3] = min(r[0], x0), min(r[1], y0), max(r[2], x1), max(r[3], y1)
            return [[v * esc for v in r] for r in filas.values()]
    raise ValueError(f'frase no encontrada en pág. {p}: {frase}')


def src_doc(p, frase=None, region=None, entera=False):
    """Página sobre mesa oscura; la cámara va de la página entera al detalle (frase o región) y el marcador barre la frase."""
    pg = pagina(p); ph, pw = pg.shape[:2]
    rects = buscar(p, frase) if frase else []
    if rects:
        x0 = min(r[0] for r in rects); y0 = min(r[1] for r in rects); x1 = max(r[2] for r in rects); y1 = max(r[3] for r in rects)
        cx, cy = (x0 + x1) / 2 / pw, (y0 + y1) / 2 / ph; ancho = max(0.55, (x1 - x0) / pw + 0.25)
    elif region:
        cx, cy, ancho = region
    else:
        cx, cy, ancho = 0.5, 0.45, 1.0
    # lienzo grande: la página a escala de 2 px por píxel de salida en el detalle
    mesa = None

    def f(u, t):
        nonlocal mesa
        if mesa is None:
            mesa = np.zeros((ph + 400, pw + 400, 3), np.float32)
            yy, xx = np.mgrid[0:mesa.shape[0], 0:mesa.shape[1]]
            dd = np.sqrt(((xx - mesa.shape[1] / 2) / mesa.shape[1]) ** 2 + ((yy - mesa.shape[0] / 2) / mesa.shape[0]) ** 2)
            fondo_pg = cv2.GaussianBlur(cv2.resize(pg, (mesa.shape[1], mesa.shape[0])), (0, 0), 25)
            for c, v in enumerate((0.20, 0.24, 0.32)):
                mesa[..., c] = fondo_pg[..., c] * v * (1.25 - 0.6 * dd)      # fondo: la propia página, desenfocada y oscura (sin bandas negras)
            sombra = np.zeros(mesa.shape[:2], np.float32); sombra[230:230 + ph, 225:225 + pw] = 1
            sombra = cv2.GaussianBlur(sombra, (0, 0), 30)
            mesa *= (1 - 0.7 * sombra)[..., None]
            mesa[200:200 + ph, 200:200 + pw] = pg * np.array((0.93, 0.92, 0.88), np.float32)
        img = mesa.copy()
        # marcador: barre cada renglón entre el 25 % y el 60 % del plano
        if rects:
            k = ease((u - 0.25) / 0.35)
            if k > 0:
                capa_ = img.copy()
                for r in rects:
                    xa, ya, xb, yb = r; xe = xa + (xb - xa) * k
                    cv2.rectangle(capa_, (int(200 + xa - 6), int(200 + ya - 6)), (int(200 + xe + 6), int(200 + yb + 6)), (63, 208, 255), -1)
                img = img * 0.6 + capa_ * 0.4
                img = np.minimum(img, np.maximum(capa_ * 0.4 + img * 0.6, img))
        MH, MW = img.shape[:2]
        if entera:
            z0, z1, c0, c1 = 1.0, 1.12, (0.5, 0.5), (0.5, 0.48)
        else:
            z0 = 1.0; z1 = max(1.4, (pw / MW) / ancho * 1.25)
            c0 = (0.5, 0.5); c1 = ((200 + cx * pw) / MW, (200 + cy * ph) / MH)
        k = ease(min(1, u * 1.5))
        z = z0 + (z1 - z0) * k
        cxx = c0[0] + (c1[0] - c0[0]) * k; cyy = c0[1] + (c1[1] - c0[1]) * k
        # encuadre: la página es vertical; el ancho visible = alto * 16/9 / z
        th = MH / z * 0.62; tw = th * 16 / 9
        x0_ = (MW - tw) / 2 if tw >= MW else min(max(cxx * MW - tw / 2, 0), MW - tw)
        y0_ = (MH - th) / 2 if th >= MH else min(max(cyy * MH - th / 2, 0), MH - th)
        M = np.float32([[W / tw, 0, -x0_ * W / tw], [0, H / th, -y0_ * H / th]])
        out = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_AREA if z < 2 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        return out * FRANJA
    return f


_g = np.clip((np.arange(H) - (H - 330)) / 200.0, 0, 1)
FRANJA = (1 - 0.72 * _g)[:, None, None].astype(np.float32)

DOC_FILAS = {   # fila: (página, frase | None, región (cx, cy, ancho) | None, página entera)
    8: (16, 'flew for about 10 minutes', None, False),
    11: (1, None, None, True),
    37: (14, None, (0.66, 0.15, 0.5), False),
    38: (27, None, (0.36, 0.62, 0.55), False),
    52: (14, 'between 45 and 50 daN', None, False),
    53: (15, None, (0.42, 0.43, 0.4), False),
    56: (11, 'made three attempts to contact the crew', None, False),
    59: (11, None, (0.6, 0.66, 0.38), False),
    67: (9, 'can only be opened from inside the flight deck', None, False),
    68: (10, None, (0.4, 0.55, 0.45), False),
    75: (14, 'up to five times without success', None, False),
    82: (10, 'after a specified delay', None, False),
    93: (7, 'Before the emergency access code timer expired', None, False),
    97: (15, 'gaining entry to the flight deck at 10:42:04', None, False),
    110: (12, '10:43:51 UTC', None, False),
    114: (12, 'parking stand nº. 10', None, True),
    116: (8, 'Unharmed', None, False),
    122: (16, 'due to a seizure disorder', None, False),
    127: (23, 'The training provided by the operator in this regard proved effective', None, False),
    141: (23, 'did not require the presence of two authorised persons', None, False),
    145: (25, 'If another authorised person had been present on the flight deck', None, False),
    146: (25, 'REC 02/25: It is recommended that EASA inform operators about this event', None, False),
}



# ------------------------------------------------------------------ documento traducido: la página al fondo, la cita en castellano encima
DOC_REALES = {11, 38, 53, 114}        # como mucho 4 planos con la página real a la vista (portada, gráfica del pedal, mapa de GOTOR, pista y puesto)
DOC_ES = {   # fila: (página, cita traducida fielmente, palabras subrayadas)
    8: (16, 'El avión voló unos 10 minutos en crucero, con el piloto automático y sin la supervisión de ninguno de los dos pilotos', 'unos 10 minutos'),
    37: (14, 'Durante los primeros 46 segundos, el copiloto accionó sin querer mandos e interruptores de la cabina', 'sin querer'),
    52: (14, 'Para desconectar el piloto automático con el pedal hace falta un esfuerzo de entre 45 y 50 daN', 'entre 45 y 50 daN'),
    56: (11, 'El controlador hizo tres intentos de contactar con la tripulación. No hubo respuesta', 'tres intentos'),
    59: (11, 'El controlador del sector TLU llamó por error al otro avión con el indicativo LH77X', 'por error'),
    67: (9, 'En condiciones normales, la puerta permanece cerrada con llave todo el vuelo y solo se puede abrir desde dentro', 'solo se puede abrir desde dentro'),
    68: (10, 'Fuera, un teclado junto a la puerta. Dentro, un interruptor en el pedestal para desbloquearla', 'un interruptor'),
    75: (14, 'Desde las 10:39:27, el comandante intentó entrar con el procedimiento normal hasta cinco veces, sin éxito', 'hasta cinco veces'),
    82: (10, 'Con el código de emergencia, la puerta se desbloquea sola tras un retardo determinado', 'un retardo determinado'),
    93: (7, 'Antes de que venciera el temporizador, el copiloto abrió la puerta a mano desde dentro', 'a mano desde dentro'),
    97: (15, 'El comandante entra en la cabina a las 10:42:04', '10:42:04'),
    110: (12, '10:43:51 · el comandante pide descender: «tenemos un problema médico a bordo»', 'problema médico'),
    116: (8, 'Lesiones: ninguna. Las 205 personas a bordo, ilesas', 'ilesas'),
    122: (16, 'Incapacitación súbita y grave debida a un trastorno convulsivo', 'trastorno convulsivo'),
    127: (23, 'La formación que dio el operador para estas situaciones resultó eficaz', 'resultó eficaz'),
    141: (23, 'El operador no exigía la presencia de dos personas autorizadas en la cabina en todo momento', 'no exigía'),
    145: (25, 'Si hubiera habido otra persona autorizada en la cabina, habría detectado enseguida la incapacitación y habría abierto la puerta', 'otra persona autorizada'),
    146: (25, 'REC 02/25: que EASA informe a los operadores para que vuelvan a evaluar el riesgo de que un piloto se quede solo en la cabina', 'vuelvan a evaluar el riesgo'),
}


def envolver(txt, fo, ancho, dr):
    lineas = []; act = ''
    for w in txt.split():
        p = (act + ' ' + w).strip()
        if dr.textlength(p, font=fo) <= ancho:
            act = p
        else:
            lineas.append(act); act = w
    if act:
        lineas.append(act)
    return lineas


def src_doc_es(p, cita, clave):
    pg = pagina(p); fondo = None

    def f(u, t):
        nonlocal fondo
        if fondo is None:
            a = encuadre(pg, 0.5, 0.42, 1.25)
            fondo = cv2.GaussianBlur(a, (0, 0), 7) * np.array((0.30, 0.33, 0.40), np.float32)
        im = Image.fromarray(np.clip(encuadre(fondo, 0.5, 0.5, 1.0 + 0.06 * ease(u)), 0, 255).astype(np.uint8)).convert('RGBA')
        d = ImageDraw.Draw(im); fo = fuente(FB, 70)
        lineas = envolver('«' + cita + '»', fo, 1500, d)[:4]
        y0 = H / 2 - len(lineas) * 46 - 60
        a = int(255 * ease(min(1, t / 0.35)))
        k = ease(min(1, max(0, (t - 0.35) / 0.8)))       # subrayado en cian de las palabras clave
        for i, ln in enumerate(lineas):
            y = y0 + i * 92; x = (W - d.textlength(ln, font=fo)) / 2
            if clave and clave.split()[0] in ln:
                j = ln.find(clave.split()[0]); x1 = x + d.textlength(ln[:j], font=fo)
                frag = clave if clave in ln else ln[j:]
                x2 = x1 + d.textlength(frag, font=fo)
                d.rectangle([x1, y + 78, x1 + (x2 - x1) * k, y + 86], fill=(*CY, 255))
            d.text((x + 3, y + 4), ln, font=fo, fill=(0, 0, 0, int(a * 0.6))); d.text((x, y), ln, font=fo, fill=(*BL, a))
        fs = fuente(FM, 36); s_ = f'Informe CIAIAC IN-001/2024 · pág. {p} (traducción propia)'
        d.text(((W - d.textlength(s_, font=fs)) / 2, y0 + len(lineas) * 92 + 40), s_, font=fs, fill=(*CY, a))
        return np.asarray(im.convert('RGB')).astype(np.float32)
    return f


# ------------------------------------------------------------------ gráficos propios
def T_(hh, mm, ss=0): return hh * 3600 + mm * 60 + ss


def g_tarjeta(dib, clave='CDP', empuje=0.05):
    def f(u, t):
        im = lienzo(u, clave); dib(im, u, t); return a_float(im, u, empuje * 0.4)
    return f


def g46(estado):
    ev = [(T_(10, 32, 15), 'SEC 3 OFF', 'alarma ámbar'), (T_(10, 32, 19), 'PEDAL 488 N', 'STOP RUDDER INPUT'),
          (T_(10, 32, 29), 'RADAR › TURB', 'cambio de modo'), (T_(10, 32, 49), 'MORSE VOR BAN', 'en los auriculares')]
    t0, t1 = T_(10, 32, 6), T_(10, 32, 52)

    def dib(im, u, t):
        x0, x1, y = 180, W - 180, 520
        X = lambda s: x0 + (x1 - x0) * (s - t0) / (t1 - t0)
        d = ImageDraw.Draw(im)
        if estado == 'chico':
            panel(im, (120, 330, W - 120, 760), 150)
        k = ease(min(1, t / 0.45)) if estado == 'abre' else 1.0
        d = ImageDraw.Draw(im)
        d.line([(x0, y), (x0 + (x1 - x0) * k, y)], fill=(*CY, 255), width=6)
        glow_texto(im, (x0, y + 40), '10:32:06', 34, ROJO, FM, centro=False, blur=6)
        glow_texto(im, (x1 + 20, y - 18), '+46 s', 34, BL, FM, centro=False, blur=6)
        glow_texto(im, (W / 2, 180), 'LOS PRIMEROS 46 SEGUNDOS', 56, BL, blur=8)
        enc = {'abre': 4, 'todos': 4, 'chico': 4}[estado]
        if estado == 'todos':
            enc = min(4, 3 + int(u > 0.15))
        for i, (s, a1, a2) in enumerate(ev):
            x = X(s); on = i < enc
            hl = estado == 'chico' and i in (0, 2)
            col = ((AMB if hl else ROJO) if on else (70, 90, 110)) if estado != 'abre' else (120, 150, 175)
            d = ImageDraw.Draw(im)
            d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(*col, 255))
            if on:
                arr = i % 2 == 0
                yy = y - 170 if arr else y + 110
                d.line([(x, y - 18 if arr else y + 18), (x, yy + (60 if arr else 0))], fill=(*col, 200), width=2)
                hh = int(s % 3600 // 60); ss_ = int(s % 60)
                glow_texto(im, (x, yy - 40), f'10:{hh:02d}:{ss_:02d}', 30, BL, FM, blur=4)
                glow_texto(im, (x, yy), a1, 34, col, blur=6)
                glow_texto(im, (x, yy + 40), a2, 24, (200, 214, 228), blur=3)
        if estado == 'todos' and u > 0.55:
            glow_texto(im, (W / 2, 780), 'NADIE LOS DECIDE', 60, AMB, a=int(255 * ease((u - 0.55) / 0.2)))
    return g_tarjeta(dib, 'P737')


def g_newton(fase):
    def dib(im, u, t):
        x0, x1, y = 200, W - 200, 600
        X = lambda n: x0 + (x1 - x0) * n / 600
        d = ImageDraw.Draw(im)
        glow_texto(im, (W / 2, 160), 'FUERZA EN EL PEDAL DERECHO', 54, BL, blur=8)
        d.rounded_rectangle([x0, y - 30, x1, y + 30], 14, fill=(20, 34, 48, 230), outline=(*CY, 120), width=2)
        kb = ease(min(1, u * 1.6)) if fase == 'banda' else 1.0
        d.rounded_rectangle([X(450), y - 30, X(450) + (X(500) - X(450)) * kb, y + 30], 6, fill=(*AMB, 230))
        for n in range(0, 601, 100):
            d.line([(X(n), y + 36), (X(n), y + 56)], fill=(*BL, 160), width=2)
            glow_texto(im, (X(n), y + 64), str(n), 26, (190, 204, 218), FM, blur=2)
        glow_texto(im, (X(475), y - 150), 'DESCONEXIÓN DEL PILOTO AUTOMÁTICO', 30, AMB, blur=5)
        glow_texto(im, (X(475), y - 108), 'CON EL PEDAL: 450-500 N', 34, AMB, FM, blur=5)
        if fase == 'aguja':
            n = 488 * ease(min(1, u * 1.3)); xa = X(n)
            d = ImageDraw.Draw(im)
            d.polygon([(xa, y - 44), (xa - 16, y - 76), (xa + 16, y - 76)], fill=(*ROJO, 255))
            d.line([(xa, y - 44), (xa, y + 44)], fill=(*ROJO, 255), width=6)
            glow_texto(im, (xa, y + 120), f'{int(round(n))} N', 80, ROJO, FM, blur=12)
            if u > 0.8:
                glow_texto(im, (W / 2, 800), 'EL PILOTO AUTOMÁTICO SIGUIÓ CONECTADO', 38, BL, a=int(255 * ease((u - 0.8) / 0.15)))
        pie_fuente(im, f'{FUENTE_DOC} · pág. 14, nota 9')
    return g_tarjeta(dib, 'CK')


def g_radio(fase):
    def dib(im, u, t):
        ax, ay, px_ = 330, 560, W - 360
        d = ImageDraw.Draw(im)
        d.polygon([(ax - 40, ay + 120), (ax + 40, ay + 120), (ax, ay - 10)], outline=(*CY, 255), width=4)
        d.line([(ax, ay - 10), (ax, ay - 60)], fill=(*CY, 255), width=4)
        glow_texto(im, (ax, ay + 140), 'CONTROL · SECTOR DE MADRID', 28, CY, blur=4)
        # avión (silueta simple vista en planta) y etiqueta
        d.polygon([(px_ - 70, ay), (px_ + 70, ay), (px_ + 10, ay - 14), (px_ + 10, ay - 60), (px_ - 10, ay - 60), (px_ - 10, ay - 14)], fill=(200, 210, 220, 255))
        d.polygon([(px_ - 10, ay + 10), (px_ + 10, ay + 10), (px_ + 4, ay + 70), (px_ - 4, ay + 70)], fill=(200, 210, 220, 255))
        glow_texto(im, (px_, ay + 120), 'LH77X · FL350', 30, BL, FM, blur=4)
        n = 1 if fase == 'una' else 3
        for k in range(n):
            t0 = 0.05 + k * (0.85 / n); uk = (u - t0) / (0.85 / n)
            if 0 < uk < 1.3:
                for r_ in range(3):
                    rr = 60 + (px_ - ax - 140) * min(1, uk) + r_ * 40
                    al = int(220 * max(0, 1 - uk) * (1 - r_ * 0.3))
                    d = ImageDraw.Draw(im)
                    d.arc([ax - rr, ay - 20 - rr * 0.6, ax + rr, ay - 20 + rr * 0.6], -35, 35, fill=(*CY, max(0, al)), width=5)
            if fase == 'tres' and u > t0 + 0.1:
                glow_texto(im, (W / 2 - 220 + k * 220, 220), str(k + 1), 110, BL if u < t0 + 0.28 else (120, 140, 160), FM, blur=10)
        if fase == 'tres' and u > 0.85:
            glow_texto(im, (W / 2, 790), 'SIN RESPUESTA', 64, ROJO, a=int(255 * ease((u - 0.85) / 0.1)))
    return g_tarjeta(dib, 'NOC' if False else 'PAS')


def g_indic(fase):
    def ficha(im, x, y, txt, sub, col, a=255):
        panel(im, (x, y, x + 620, y + 150), 200, col)
        d = ImageDraw.Draw(im)
        d.rectangle([x, y, x + 18, y + 150], fill=(*col, a))
        glow_texto(im, (x + 50, y + 22), txt, 64, col, FM, centro=False, blur=6)
        glow_texto(im, (x + 52, y + 100), sub, 26, (200, 214, 228), centro=False, blur=2)

    def dib(im, u, t):
        glow_texto(im, (W / 2, 150), '10:35:31 · DOS AVIONES, UN INDICATIVO', 48, BL, blur=8)
        if fase == 'cruce':
            k = ease(min(1, u * 1.5))
            ficha(im, int(-700 + 900 * k), 360, 'LH77X', 'nuestro avión · no contesta', CY)
            ficha(im, int(W + 80 - 900 * k), 600, 'MISMA AEROLÍNEA', 'otro avión · llama al sector siguiente', AMB)
        else:
            k = ease(min(1, u * 1.2))
            x1 = int(200 + 900 * k); x2 = int(1100 - 900 * k)
            ficha(im, x1, 360, '¿LH77X?', 'el controlador cree que es este', AMB)
            ficha(im, x2, 600, 'LH77X', 'el avión que no contesta', CY)
            if u > 0.6:
                glow_texto(im, (W / 2, 800), 'NADIE ECHA EN FALTA AL AVIÓN', 50, ROJO, a=int(255 * ease((u - 0.6) / 0.2)))
        pie_fuente(im, f'{FUENTE_DOC} · pág. 11')
    return g_tarjeta(dib, 'PAS')


def g_c12():
    def dib(im, u, t):
        cx, cy, r = W / 2, H / 2 - 30, 260
        d = ImageDraw.Draw(im)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(*AMB, 60), width=14)
        d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * u, fill=(*AMB, 255), width=18)
        glow_texto(im, (cx, cy - 90), f'{int(12 * u):02d} s', 150, BL, FM, blur=14)
        glow_texto(im, (cx, cy + r + 50), '10:41:52 → 10:42:04', 40, AMB, FM, blur=6)
    return g_tarjeta(dib, 'AIS')


def g_barra(modo):
    T0, T1 = T_(10, 31, 30), T_(10, 42, 4); TI, TV = T_(10, 32, 6), T_(10, 39, 27)

    def dib(im, u, t):
        x0, x1 = 200, W - 200
        X = lambda s_: x0 + (x1 - x0) * (s_ - T0) / (T1 - T0)
        d = ImageDraw.Draw(im)
        ahora = T0 + (TV - T0) * ease(u) if modo == 'ocho' else (T0 + (T1 - T0) * ease(min(1, u * 1.3)) if modo == 'total' else T1)
        d.rectangle([x0, 470, x1, 530], outline=(*CY, 160), width=3)
        d.rectangle([X(T0), 470, X(min(ahora, TI)), 530], fill=(*AMB, 220))
        if ahora > TI:
            d.rectangle([X(TI), 470, X(ahora), 530], fill=(*ROJO, 230))
        if modo == 'puerta':
            k = ease(min(1, u * 1.5))
            d.rectangle([X(TV), 455, X(TV) + (X(T1) - X(TV)) * k, 545], outline=(*BL, 255), width=5)
        marcas = [(T0, '10:31:30'), (TI, '10:32:06'), (TV, '10:39:27'), (T1, '10:42:04')]
        for k_, (s_, lab) in enumerate(marcas):
            if modo == 'ocho' and s_ > ahora + 1:
                continue
            d.line([(X(s_), 450), (X(s_), 550 + (40 if k_ == 1 else 0))], fill=(*BL, 160), width=2)
            d.text((X(s_) - (130 if k_ == 0 else 0 if k_ == 1 else 80 if k_ == 2 else 150), 565 + (40 if k_ == 1 else 0)), lab, font=fuente(FM, 36), fill=(*BL, 230))
        d.text((x0, 380), 'COMANDANTE FUERA DESDE 10:31:30', font=fuente(FB, 40), fill=(*AMB, 255))
        txt = 'COPILOTO INCONSCIENTE DESDE 10:32:06'
        d.text((x1 - d.textlength(txt, font=fuente(FB, 40)), 380), txt, font=fuente(FB, 40), fill=(*ROJO, 255))
        if modo == 'ocho':
            glow_texto(im, (W / 2, 700), 'EL COMANDANTE LLEVA FUERA ≈ 8 MIN', 54, AMB)
        elif modo == 'total':
            glow_texto(im, (W / 2, 700), '9 MIN 58 S SIN NADIE DESPIERTO A LOS MANDOS', 50, ROJO)
        else:
            glow_texto(im, (W / 2, 700), '2 MIN 37 S DELANTE DE LA PUERTA', 54, BL)
        pie_fuente(im, f'{FUENTE_DOC} · págs. 13-15')
    return g_tarjeta(dib, 'AIS')


def g_easa(paso):
    hitos = [('27 · 03 · 2015', 'EASA recomienda', 'siempre 2 personas en cabina'),
             ('21 · 07 · 2016', 'EASA cambia de criterio', 'cada aerolínea evalúa y decide'),
             ('18 · 05 · 2026', 'EASA rectifica', 'vuelve a preferir 2 personas · recomienda, no obliga')]

    def dib(im, u, t):
        x0, x1, y = 260, W - 260, 520
        d = ImageDraw.Draw(im)
        glow_texto(im, (W / 2, 150), 'LA REGLA DE LAS DOS PERSONAS EN EUROPA', 50, BL, blur=8)
        prog = (paso - 1 + ease(min(1, u * 1.5))) / 2 if paso > 1 else 0.0
        d.line([(x0, y), (x1, y)], fill=(60, 80, 100, 255), width=6)
        d.line([(x0, y), (x0 + (x1 - x0) * prog, y)], fill=(*CY, 255), width=6)
        for i, (fe, t1, t2) in enumerate(hitos):
            x = x0 + (x1 - x0) * i / 2; on = i < paso
            col = (CY if i != 1 else AMB) if on else (70, 90, 110)
            d = ImageDraw.Draw(im); d.ellipse([x - 20, y - 20, x + 20, y + 20], fill=(*col, 255))
            if on:
                al = 255 if i < paso - 1 else int(255 * ease(min(1, u * 2.5)))
                glow_texto(im, (x, y - 140), fe, 38, BL, FM, a=al, blur=5)
                glow_texto(im, (x, y + 60), t1, 32, col, a=al, blur=5)
                for j, linea in enumerate(re.findall(r'.{1,26}(?:\s|$)', t2)):
                    glow_texto(im, (x, y + 112 + j * 44), linea.strip(), 36, (205, 218, 230), a=al, blur=2)
        pie_fuente(im, 'Fuentes: EASA SIB 2015-04, 2016-09 y 2016-09R1 · Informe CIAIAC IN-001/2024, pág. 17')
    return g_tarjeta(dib, 'PAX1')


def g_cifras(fase):
    def dib(im, u, t):
        d = ImageDraw.Draw(im)
        if fase == 'num':
            for i, (n, a1, a2) in enumerate(((30, 'INCAPACITACIONES EN ESPAÑA', 'en 10 años'), (287, 'EN EL REPOSITORIO EUROPEO', '2019 - octubre de 2024'))):
                x = W / 2 + (-420 if i == 0 else 420)
                k = ease(min(1, (t - i * 0.3) / 0.6))
                if k > 0:
                    glow_texto(im, (x, 300), str(int(round(n * k))), 200, CY if i == 0 else BL, FM, blur=16)
                    glow_texto(im, (x, 560), a1, 34, CY if i == 0 else BL, blur=5)
                    glow_texto(im, (x, 610), a2, 28, (200, 214, 228), blur=2)
            pie_fuente(im, f'{FUENTE_DOC} · págs. 20 y 34')
        else:
            glow_texto(im, (W / 2, 170), 'PILOTO QUE SE DESPLOMA Y TOCA LOS MANDOS', 46, BL, blur=8)
            for i in range(3):
                x = W / 2 + (i - 1) * 420; k = ease(min(1, (u - i * 0.12) * 3))
                if k <= 0:
                    continue
                off = i < 2 and u > 0.45
                col = ROJO if off else CY
                d = ImageDraw.Draw(im)
                d.rounded_rectangle([x - 150, 340, x + 150, 640], 24, outline=(*col, int(255 * k)), width=5)
                glow_texto(im, (x, 400), f'CASO {i + 1}', 40, BL, a=int(255 * k), blur=4)
                glow_texto(im, (x, 480), 'AP OFF' if off else 'AP ON', 56, col, FM, a=int(255 * k), blur=8)
                if u > 0.75:
                    glow_texto(im, (x, 680), '2 PILOTOS EN CABINA', 26, AMB, a=int(255 * ease((u - 0.75) / 0.15)), blur=3)
            pie_fuente(im, f'{FUENTE_DOC} · pág. 21')
    return g_tarjeta(dib, 'T12')


def g_cuatro():
    rej = None

    def dib(im, u, t):
        nonlocal rej
        glow_texto(im, (W / 2, 120), 'PRIMERA CRISIS EN VUELO', 50, BL, blur=8)
        d = ImageDraw.Draw(im)
        # 10.000 pilotos = rejilla de 200 x 50 puntos
        x0, y0, paso = 160, 200, 8
        panel(im, (x0 - 30, y0 - 30, x0 + 200 * paso + 20, y0 + 50 * paso + 20), 200)
        d = ImageDraw.Draw(im)
        k = ease(min(1, t / 0.4)); nvis = int(10000 * k)
        for q in range(nvis):
            j, i = divmod(q, 200)
            d.rectangle([x0 + i * paso, y0 + j * paso, x0 + i * paso + 5, y0 + j * paso + 5], fill=(120, 195, 240, 255))
        glow_texto(im, (W / 2, y0 + 50 * paso + 40), '10.000 PILOTOS · cada cuadrado, un piloto', 30, (205, 218, 230), blur=3)
        if t > 0.6:
            px_, py_ = x0 + 137 * paso + 3, y0 + 31 * paso + 3
            al = int(255 * ease((t - 0.6) / 0.25))
            d.ellipse([px_ - 9, py_ - 9, px_ + 9, py_ + 9], fill=(*ROJO, al)); rr = 26 + 6 * math.sin(t * 6)
            d.ellipse([px_ - rr, py_ - rr, px_ + rr, py_ + rr], outline=(*ROJO, al), width=4)
            glow_texto(im, (W / 2, 690), '≈ 0,25 AL AÑO', 46, BL, a=al, blur=6)
            glow_texto(im, (W / 2, 745), '1 CADA 4 AÑOS', 80, ROJO, FM, a=al, blur=12)
        pie_fuente(im, f'{FUENTE_DOC} · pág. 22 (estudio para EASA, 2019)')
    return g_tarjeta(dib, 'CV')


def asiento(d, x, y, lleno, col):
    d.rounded_rectangle([x - 70, y - 90, x + 70, y + 90], 26, outline=(*col, 255), width=5, fill=(*col, 90) if lleno else None)


def g_split():
    def dib(im, u, t):
        d = ImageDraw.Draw(im)
        d.line([(W / 2, 140), (W / 2, H - 140)], fill=(*BL, 120), width=3)
        for lado, (anio, txt, col, otro) in enumerate((('2024', 'NADIE MÁS DENTRO', ROJO, False), ('2026', 'ALGUIEN MÁS DENTRO', VERDE, True))):
            cx = W / 4 + lado * W / 2; k = ease(min(1, (u - lado * 0.3) * 2.2))
            if k <= 0:
                continue
            glow_texto(im, (cx, 170), anio, 90, BL, FM, a=int(255 * k), blur=10)
            d = ImageDraw.Draw(im)
            asiento(d, cx - 110, 520, False, (150, 160, 170)); asiento(d, cx + 110, 520, True, (150, 160, 170))
            if otro:
                d.ellipse([cx - 40, 660, cx + 40, 740], outline=(*VERDE, 255), width=5, fill=(*VERDE, 120))
            glow_texto(im, (cx, 800), txt, 44, col, a=int(255 * k), blur=6)
    return g_tarjeta(dib, 'CDP')


def g_tres():
    items = [('UN PILOTO SALE', 0.12), ('UNA PUERTA BLINDADA CON ESPERA', 0.38), ('NADIE MÁS EN LA CABINA', 0.62)]

    def dib(im, u, t):
        for i, (txt, t0) in enumerate(items):
            k = ease((u - t0) / 0.12)
            if k <= 0:
                continue
            y = 300 + i * 190
            d = ImageDraw.Draw(im)
            d.ellipse([300, y - 10, 380, y + 70], outline=(*AMB, int(255 * k)), width=5)
            glow_texto(im, (340, y + 2), str(i + 1), 54, AMB, FM, a=int(255 * k), blur=6)
            glow_texto(im, (440 - 60 * (1 - k), y + 6), txt, 46, BL, centro=False, a=int(255 * k), blur=6)
    return g_tarjeta(dib, 'PAS')


def g_cert(fase):
    def dib(im, u, t):
        x0, y0, x1, y1 = 600, 110, 1320, 780
        c = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        d.rectangle([x0 + 16, y0 + 16, x1 + 16, y1 + 16], fill=(0, 0, 0, 120)); d.rectangle([x0, y0, x1, y1], fill=(226, 224, 216, 255))
        im.alpha_composite(c); d = ImageDraw.Draw(im)
        d.text((x0 + 60, y0 + 60), 'CERTIFICADO MÉDICO', font=fuente(FB, 44), fill=(30, 34, 40))
        d.text((x0 + 60, y0 + 120), 'Recreación genérica', font=fuente(FB, 38), fill=(110, 110, 116))
        d.text((x0 + 60, y0 + 200), 'CLASE 1', font=fuente(FM, 110), fill=(20, 60, 110))
        for j in range(5):
            d.rectangle([x0 + 60, y0 + 360 + j * 44, x1 - 60 - (j % 2) * 160, y0 + 378 + j * 44], fill=(190, 188, 180))
        if fase in ('vigor', 'meses'):
            k = 1.0 if fase == 'meses' else ease((u - 0.3) / 0.08)
            if k > 0:
                sz = 1 + 0.5 * (1 - k)
                c = Image.new('RGBA', im.size, (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
                fo = fuente(FB, int(46 * sz)); txt = 'EN VIGOR · SIN LIMITACIONES'; w = dc.textlength(txt, font=fo)
                cx, cy = (x0 + x1) / 2, y0 + 590
                dc.rounded_rectangle([cx - w / 2 - 24, cy - 40 * sz, cx + w / 2 + 24, cy + 40 * sz], 12, outline=(200, 30, 30, int(230 * k)), width=6)
                dc.text((cx - w / 2, cy - 28 * sz), txt, font=fo, fill=(200, 30, 30, int(230 * k)))
                c = c.rotate(-6, center=(cx, cy)); im.alpha_composite(c)
        if fase == 'meses':
            m = int(9 * ease(min(1, u * 1.3)))
            glow_texto(im, (W / 2, 805), f'ÚLTIMO RECONOCIMIENTO: HACE {m} MESES', 44, BL, blur=6)
    return g_tarjeta(dib, 'GAL')


def g_txt(txt, n):
    def dib(im, u, t):
        a = int(255 * ease(min(1, u * 4)))
        if txt == 'STOP RUDDER INPUT':
            c = Image.new('RGBA', im.size, (0, 0, 0, 230)); im.alpha_composite(c)
            on = (t % 0.6) < 0.4
            glow_texto(im, (W / 2, H / 2 - 70), 'STOP RUDDER INPUT', 110, ROJO if on else (90, 20, 20), FM, blur=14)
            glow_texto(im, (W / 2, H / 2 + 90), 'Recreación del aviso · deja de mover el timón', 30, BL, blur=3)
            return
        if txt.startswith('FEB 2024') or txt == 'ENE 2024':
            mes = 'FEBRERO 2024' if txt.startswith('FEB') else 'ENERO 2024'
            quien = 'EL COPILOTO: ENTRENAMIENTO DE INCAPACITACIÓN' if txt.startswith('FEB') else 'EL COMANDANTE: UN MES ANTES'
            panel(im, (560, 200, 1360, 820), 200)
            glow_texto(im, (W / 2, 240), mes, 60, AMB, FM, blur=8)
            d = ImageDraw.Draw(im)
            for i in range(29 if mes.startswith('F') else 31):
                x = 620 + (i % 7) * 100; y = 360 + (i // 7) * 85
                d.rounded_rectangle([x, y, x + 80, y + 66], 10, outline=(*CY, 120), width=2)
            if mes.startswith('F'):
                d.rounded_rectangle([600, 345, 1320, 790], 20, outline=(*AMB, int(255 * ease((u - 0.2) / 0.2))), width=6)
            glow_texto(im, (W / 2, 805), quien, 40, BL, blur=6)
            pie_fuente(im, f'{FUENTE_DOC} · pág. 9')
            return
        if txt == '10 MINUTOS EN BLANCO':
            c = Image.new('RGBA', im.size, (0, 0, 0, 160)); im.alpha_composite(c)
            k = 1 - ease((u - 0.45) / 0.4); vis = txt[:max(0, int(len(txt) * k))]
            glow_texto(im, (W / 2, H / 2 - 60), vis, 96, BL, blur=12)
            return
        if txt == '¿CORAZÓN?':
            d = ImageDraw.Draw(im); pts = []
            for x in range(100, W - 100, 4):
                ph_ = ((x / 600 + t * 0.8) % 1)
                y = H / 2 + 160 - (120 * math.exp(-((ph_ - 0.5) / 0.02) ** 2) - 40 * math.exp(-((ph_ - 0.56) / 0.02) ** 2))
                pts.append((x, y))
            d.line(pts, fill=(*ROJO, 200), width=4)
            glow_texto(im, (W / 2, H / 2 - 160), '¿CORAZÓN?', 120, BL, blur=14)
            glow_texto(im, (W / 2, H / 2 - 20), 'primera impresión del médico a bordo', 34, (205, 218, 230), blur=3)
            return
        col = ROJO if txt in ('NO SE PODÍA SABER',) else (AMB if 'NO OBLIGA' in txt or 'QUITADO' in txt else BL)
        if txt == 'NO SE PODÍA SABER':
            im.alpha_composite(Image.new('RGBA', im.size, (0, 0, 0, 235)))
        tam = 120 if len(txt) <= 18 else (90 if len(txt) <= 26 else 72)
        sc = 1 + 0.06 * (1 - ease(min(1, u * 3)))
        glow_texto(im, (W / 2, H / 2 - tam * 0.7 * sc), txt, int(tam * sc), col, a=a, blur=14)
        if txt == '«UN RETARDO DETERMINADO»':
            glow_texto(im, (W / 2, H / 2 + 110), 'el informe no da la duración', 36, (205, 218, 230), a=a, blur=3)
            pie_fuente(im, f'{FUENTE_DOC} · pág. 10')
    clave = ['CDP', 'PAS', 'CV', 'AIS', 'P737', 'PAX1'][h(n) % 6]
    return g_tarjeta(dib, clave)


# ------------------------------------------------------------------ marca: logo del canal (avatar con cascos)
LOGO_PNG = os.path.abspath(os.path.join(AQUI, '../../../MARCA/logo_piloto.png'))
_logo = {}


def logo_rgba(alto):
    if alto not in _logo:
        im = Image.open(LOGO_PNG).convert('RGBA'); w = int(im.width * alto / im.height)
        _logo[alto] = im.resize((w, alto), Image.LANCZOS)
    return _logo[alto]


def pegar_logo(im, cx, cy, alto, alfa=1.0, brillo=0.0):
    lg = logo_rgba(max(8, int(alto)))
    if alfa < 1:
        a = np.asarray(lg).copy(); a[..., 3] = (a[..., 3] * alfa).astype(np.uint8); lg = Image.fromarray(a)
    if brillo > 0:
        g = np.asarray(lg).astype(np.float32); halo = cv2.GaussianBlur(g, (0, 0), 18) * brillo
        halo[..., :3] = np.array(CY, np.float32); hl = Image.fromarray(np.clip(halo, 0, 255).astype(np.uint8))
        im.alpha_composite(hl, dest=(int(cx - lg.width / 2), int(cy - lg.height / 2)))
    im.alpha_composite(lg, dest=(int(cx - lg.width / 2), int(cy - lg.height / 2)))


def stinger(t, dur=0.7):
    """Stinger de marca (0,7 s): el logo entra con escala, destella y sale."""
    im = Image.fromarray(np.clip(E.fondo_noche(), 0, 255).astype(np.uint8)).convert('RGBA')
    u = t / dur
    esc = 0.6 + 0.55 * ease(min(1, u / 0.45)) - 0.15 * ease(max(0, (u - 0.45) / 0.2))
    alfa = 1.0 if u < 0.8 else max(0.0, 1 - (u - 0.8) / 0.2)
    brillo = 1.6 * max(0.0, 1 - abs(u - 0.45) / 0.15)
    pegar_logo(im, W / 2, H / 2, 520 * esc, alfa, brillo)
    a = np.asarray(im.convert('RGB')).astype(np.float32)
    if abs(u - 0.45) < 0.06:
        a = a + 45 * (1 - abs(u - 0.45) / 0.06)
    return np.clip(a, 0, 255)


# ------------------------------------------------------------------ HANEDA · recursos propios
FUENTE_JTSB = 'Fuente: JTSB, borrador del informe de hechos (17/12/2026)'
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'JTSB', 'figuras')     # recortes guardados en el repo
VERDE2 = (70, 220, 120); GRIS = (120, 135, 150)
_fig = {}


def figura(k):
    if k not in _fig:
        im = cv2.cvtColor(cv2.imread(f'{FIG}/{k}.png'), cv2.COLOR_BGR2RGB).astype(np.float32)
        h0, w0 = im.shape[:2]
        # lienzo 16:9 con la figura completa y relleno con la propia figura desenfocada y oscurecida (sin bordes negros)
        fondo = cv2.resize(im, (W, H)); fondo = cv2.GaussianBlur(fondo, (0, 0), 30) * np.array((0.25, 0.3, 0.38), np.float32)
        esc = min((W * 0.86) / w0, (H * 0.80) / h0)
        fg = cv2.resize(im, (int(w0 * esc), int(h0 * esc)), interpolation=cv2.INTER_AREA)
        x0 = (W - fg.shape[1]) // 2; y0 = (H - fg.shape[0]) // 2 + 30
        lien = fondo.copy()
        sombra = np.zeros_like(lien); sombra[y0 + 10:y0 + fg.shape[0] + 10, x0 + 10:x0 + fg.shape[1] + 10] = 1
        lien = lien * (1 - 0.5 * cv2.GaussianBlur(sombra, (0, 0), 12))
        lien[y0:y0 + fg.shape[0], x0:x0 + fg.shape[1]] = fg * 0.93
        _fig[k] = lien
    return _fig[k]


def src_jtsb(k, n):
    a, b = [((0.5, 0.5, 1.0), (0.5, 0.48, 1.10)), ((0.45, 0.5, 1.06), (0.55, 0.5, 1.12)), ((0.5, 0.55, 1.12), (0.5, 0.45, 1.02))][h(n) % 3]

    def f(u, t):
        k_ = ease(u); cx, cy, z = [a[j] + (b[j] - a[j]) * k_ for j in range(3)]
        a_ = encuadre(figura(k), cx, cy, z)
        im = Image.fromarray(np.clip(a_, 0, 255).astype(np.uint8)).convert('RGBA'); fo = fuente(FB, 36)
        ImageDraw.Draw(im).rectangle([40, 990, 60 + ImageDraw.Draw(im).textlength(FUENTE_JTSB, font=fo) + 20, 1046], fill=(6, 14, 24, 200))
        ImageDraw.Draw(im).text((60, 996), FUENTE_JTSB, font=fo, fill=(*BL, 235))
        return np.asarray(im.convert('RGB')).astype(np.float32)
    return f


# --- plano cenital del A350: morro a la izquierda; L = lado inferior, R = lado superior
PX0, PX1, PY0, PY1 = 300, 1660, 430, 650            # fuselaje
PUERTAS_X = {'1': 380, '2': 700, '3': 1180, '4': 1560}
_pas = None


def pasajeros():
    global _pas
    if _pas is None:
        rng = np.random.default_rng(5); pts = []
        cols = [x for x in range(430, 1560, 12) if not (650 <= x <= 740 or 1140 <= x <= 1220)]
        filas = [455, 475, 495, 525, 545, 565, 595, 615, 635]
        for x in cols:
            for y in filas:
                pts.append((x + rng.uniform(-1, 1), y))
        idx = rng.choice(len(pts), 379, replace=False)
        _pas = np.array([pts[i] for i in sorted(idx)], np.float32)
    return _pas


def puerta(d, lado, num, estado, t, pop=1.0):
    x = PUERTAS_X[num]; y = PY1 if lado == 'L' else PY0
    col = {'blanco': BL, 'rojo': ROJO, 'verde': VERDE2, 'gris': GRIS}[estado]
    if estado == 'verde':
        k = 0.6 + 0.4 * math.sin(t * 6) ** 2; col = tuple(int(c * k + 40 * (1 - k)) for c in col)
    d.rectangle([x - 30, y - 14, x + 30, y + 14], fill=(*col, 255))
    fo = fuente(FB, 56); s = f'{lado}{num}'; w = d.textlength(s, font=fo)
    yy_ = y + 30 if lado == 'L' else y - 92
    d.text((x - w / 2, yy_), s, font=fo, fill=(*col, 255))
    if estado == 'rojo':
        r_ = 30 * pop
        d.line([(x - r_, y - r_), (x + r_, y + r_)], fill=(255, 255, 255, 240), width=10)
        d.line([(x - r_, y + r_), (x + r_, y - r_)], fill=(255, 255, 255, 240), width=10)


def avion(d):
    d.rounded_rectangle([PX0, PY0, PX1, PY1], 110, fill=(14, 30, 48, 255), outline=(*CY, 200), width=4)
    d.polygon([(760, PY0), (1060, 160), (1180, 160), (1000, PY0)], fill=(10, 22, 36, 255), outline=(*CY, 120))
    d.polygon([(760, PY1), (1060, 920), (1180, 920), (1000, PY1)], fill=(10, 22, 36, 255), outline=(*CY, 120))
    d.polygon([(1560, PY0 + 20), (1720, 300), (1780, 300), (1660, PY0 + 60)], fill=(10, 22, 36, 255), outline=(*CY, 90))
    d.polygon([(1560, PY1 - 20), (1720, 780), (1780, 780), (1660, PY1 - 60)], fill=(10, 22, 36, 255), outline=(*CY, 90))
    for ex, ey in ((900, 290), (900, 790)):
        d.rounded_rectangle([ex - 60, ey - 24, ex + 60, ey + 24], 12, fill=(20, 40, 60, 255), outline=(*CY, 120))


def _titulo_plano(a, txt, u):
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    glow_texto(im, (W / 2, 70), txt, 64, BL, a=int(255 * ease(min(1, u * 4))), blur=6)
    return np.asarray(im.convert('RGB')).astype(np.float32)


ORDEN5 = [('L', '2'), ('R', '2'), ('L', '3'), ('R', '3'), ('R', '4')]


def g_plano(clave, txt, camara=True):
    rojo5 = {('L', '2'), ('R', '2'), ('L', '3'), ('R', '3'), ('R', '4')}
    gancho = camara and clave == 'PL1' and txt.startswith('5')

    def f(u, t):
        im = Image.fromarray(np.clip(E.fondo_noche(), 0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(im)
        avion(d)
        est = {(l, n): 'blanco' for l in 'LR' for n in '1234'}
        if clave in ('PL1',):
            ks = sorted(rojo5)
            if 'L2' in txt and 'L3' not in txt:
                ks = [('L', '2'), ('R', '2')]
            if 'L4' in txt:
                ks = list(rojo5) + [('L', '4')]
            nvis = len(ks) if clave == 'PL1' and not txt.startswith('5') else int(len(ks) * min(1, u * 1.6) + 0.999)
            if gancho:
                ks = ORDEN5; nvis = min(5, int(u / 0.8 * 5) + 1)
            for k_ in ks[:nvis]:
                est[k_] = 'rojo'
        if clave in ('PL3', 'PL4', 'PL5', 'PL6', 'PL7'):
            for k_ in rojo5: est[k_] = 'rojo'
            est[('L', '4')] = 'rojo'
            est[('L', '1')] = 'verde'; est[('R', '1')] = 'verde' if (clave != 'PL3' or '03:16' not in txt or u > 0.5) else 'blanco'
        if clave in ('PL6', 'PL7'):
            est[('L', '4')] = 'verde'
        if clave == 'PL2':
            for k_ in est: est[k_] = 'gris'
        for (l, n_), e in est.items():
            pop = 1.0
            if gancho and (l, n_) in ORDEN5:
                i_ = ORDEN5.index((l, n_)); fr = u / 0.8 * 5 - i_
                pop = 1.0 + 0.8 * max(0.0, 1 - fr / 0.35) if 0 <= fr < 0.35 else 1.0
            puerta(d, l, n_, e, t, pop)
        pts = pasajeros().copy()
        delante = pts[:, 0] < 1150
        if clave == 'PL3' and ('340' in txt):
            k_ = ease(u); m = delante
            pts[m, 0] = pts[m, 0] - k_ * (pts[m, 0] - 300) * 1.2
        if clave in ('PL4', 'PL5'):
            pts = pts[~delante] if clave == 'PL4' else pts[~delante]
            if clave == 'PL5' and '140' in txt:
                pts[:, 0] = pts[:, 0] - ease(u) * 380
        if clave == 'PL6':
            pts = pts[~delante][-30:].copy(); pts[:, 0] = pts[:, 0] + ease(u) * 120; pts[:, 1] = pts[:, 1] + ease(u) * 90
        if clave == 'PL7':
            pts = np.zeros((0, 2), np.float32)
        r = 5
        col = (230, 236, 245, 235)
        for x, y in pts:
            if 180 < x < 1800:
                d.ellipse([x - r, y - r, x + r, y + r], fill=col)
        if clave == 'PL2':
            velo = Image.new('RGBA', im.size, (0, 0, 0, 120)); im.alpha_composite(velo); d = ImageDraw.Draw(im)
            for i, (lab, x) in enumerate((('MEGAFONÍA', 560), ('INTERFONO', 960), ('ORDEN DE EVACUAR', 1360))):
                d.rounded_rectangle([x - 170, 760, x + 170, 860], 16, fill=(10, 20, 34, 230), outline=(*BL, 160), width=2)
                fo = fuente(FB, 50); w = d.textlength(lab, font=fo); d.text((x - w / 2, 782), lab, font=fo, fill=(*BL, 255))
                if 'NINGUNA' in txt or 'SIN' in txt or u > 0.5:
                    k_ = ease(min(1, (u - (0.15 + 0.12 * i)) * 4)) if 'SIN' in txt or 'NINGUNA' in txt else ease(min(1, (u - 0.5) * 3))
                    d.line([(x - 150, 850), (x - 150 + 300 * k_, 770)], fill=(*ROJO, 255), width=8)
        if clave == 'PL5':
            x = 1150 + ease(u) * 260 if '140' not in txt else 1410
            d.ellipse([x - 9, 540 - 9, x + 9, 540 + 9], fill=(*AMB, 255))
            d.polygon([(x + 8, 540), (x + 120, 500), (x + 120, 580)], fill=(255, 230, 150, 90))
        if clave == 'PL4':
            for x in (1180, 1560):
                for rr in (30, 55, 80):
                    a_ = int(160 * (1 - ((t * 0.8 + rr / 100) % 1)))
                    d.ellipse([x - rr, PY1 - rr, x + rr, PY1 + rr], outline=(*AMB, a_), width=3)
        if clave == 'PL7':
            k_ = ease(u); x = 450 + k_ * 1110
            d.ellipse([x - 9, 540 - 9, x + 9, 540 + 9], fill=(*AMB, 255))
            for i in range(6):
                fx = 1100 + 25 * i; fy = 540 + 8 * math.sin(t * 7 + i)
                d.ellipse([fx - 18, fy - 18, fx + 18, fy + 18], fill=(255, 110, 30, 110))
        if clave in ('PL0', 'PL1') and txt in ('8 PUERTAS',):
            pass
        etiqueta = {'PL0': '379 A BORDO', 'PL3': 'SALEN POR L1 Y R1', 'PL4': 'ATRÁS: ESPERAN', 'PL5': 'SOBRECARGO JEFE: HACIA ATRÁS',
                    'PL6': 'L4 ABIERTA', 'PL7': 'NO QUEDA NADIE'}.get(clave)
        if etiqueta:
            fo = fuente(FB, 56); w = d.textlength(etiqueta, font=fo); d.text(((W - w) / 2, 955), etiqueta, font=fo, fill=(*AMB, 240))
        a = np.asarray(im.convert('RGB')).astype(np.float32)
        if gancho:                                   # cámara: zoom a cada puerta inutilizada y, al final, plano entero
            s_ = u / 0.8 * 5
            if s_ < 5:
                i_ = int(s_); l_, n_ = ORDEN5[i_]
                cx = PUERTAS_X[n_] / W; cy = (PY1 if l_ == 'L' else PY0) / H
                if i_ > 0:                           # barrido rápido desde la puerta anterior
                    lp, np_ = ORDEN5[i_ - 1]; k_ = ease(min(1, (s_ - i_) / 0.25))
                    cx = PUERTAS_X[np_] / W + (cx - PUERTAS_X[np_] / W) * k_
                    cy = (PY1 if lp == 'L' else PY0) / H + (cy - (PY1 if lp == 'L' else PY0) / H) * k_
                return pie_tras(encuadre(a, cx, cy, 2.3 - 0.15 * (s_ - i_)), 'RECREACIÓN · datos JTSB', -1)
            k_ = ease(min(1, (u - 0.8) / 0.12))
            return pie_tras(encuadre(a, 0.5, 0.5, 2.0 - 0.85 * k_), 'RECREACIÓN · datos JTSB', -1)
        if clave == 'PL2' and 'SIN' in txt:
            return pie_tras(encuadre(a, 0.5, 0.68, 1.12 + 0.45 * ease(min(1, u * 1.6))), 'RECREACIÓN · datos JTSB', -1)
        return pie_tras(encuadre(a, 0.5, 0.52, 1.12 + 0.05 * ease(u)), 'RECREACIÓN · datos JTSB', -1)
    if txt and not re.fullmatch(r'\d\d:\d\d', txt) and clave not in ('PL2',):     # título después del zoom: que no lo corte el encuadre
        return lambda u, t: _titulo_plano(f(u, t), txt, u)
    return f


def g_plq():
    base = g_plano('PL1', '', camara=False)

    def f(u, t):
        a = base(1.0, t)
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(im)
        x = W / 2 + (PUERTAS_X['4'] - W / 2) * 1.17; y = H / 2 + (PY1 - H * 0.52) * 1.17
        k = 0.6 + 0.4 * math.sin(t * 9) ** 2
        d.rectangle([x - 36, y - 18, x + 36, y + 18], fill=(int(AMB[0] * k), int(AMB[1] * k), int(AMB[2] * k), 255))
        glow_texto(im, (x, y + 70), '?', 150, AMB, FM, blur=10)
        return np.asarray(im.convert('RGB')).astype(np.float32)
    return f


def g_reloj(txt):
    def f(u, t):
        im = Image.fromarray(np.clip(E.fondo_noche(), 0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(im)
        if txt == '≈ 10 MIN':
            s = 600 * ease(min(1, t / 2.6)); lab = 'DESDE QUE EL AVIÓN SE PARA'
        elif txt == '17:48:14':
            s = None; lab = 'HORA DE TOKIO'
        elif txt == 'FF':                                   # flash-forward: el reloj de evacuación espera en 00:00
            s = 0.0; lab = 'RELOJ DE EVACUACIÓN'
        else:
            s = t; lab = 'RELOJ DE EVACUACIÓN'
        val = '17:48:14' if s is None else f'{int(s // 60):02d}:{int(s % 60):02d}'
        if txt == 'FF' and int(t * 3) % 2 == 1:
            val = ''
        if s is None and u > 0.6:
            val = '00:00'
        glow_texto(im, (W / 2, 330), val, 260, BL, FM, blur=16)
        glow_texto(im, (W / 2, 700), lab, 48, CY, blur=6)
        a = np.asarray(im.convert('RGB')).astype(np.float32)
        return encuadre(a, 0.5, 0.5, 1.0 + 0.06 * ease(u))
    return f


def g_radio(txt, voz):
    def dib(im, u, t):
        panel(im, (160, 260, 1760, 820), 210)
        orig = {'«No.1, taxi to…»': 'No.1, taxi to holding point C5', 'NO.1 · TAXI TO HOLDING POINT C5': 'JA722A, Tokyo Tower, good evening. No.1, taxi to holding point C5.',
                '«TO HOLDING POINT C5» ✓': 'To holding point C5, JA722A, No.1, thank you.', '«JAL516どうなってますか？»': 'ＪＡＬ５１６どうなってますか？'}.get(txt, txt)
        trad = {'NO.1 · TAXI TO HOLDING POINT C5': 'Número uno. Ruede hasta el punto de espera de C5.', '«TO HOLDING POINT C5» ✓': 'Colación correcta',
                '«JAL516どうなってますか？»': '«¿JAL516, qué pasa?»'}.get(txt, '')
        quien = {'NO.1 · TAXI TO HOLDING POINT C5': 'TORRE → JA722A · 17:45:14', '«TO HOLDING POINT C5» ✓': 'JA722A → TORRE · 17:45:18',
                 '«JAL516どうなってますか？»': 'CONTROL TERMINAL → TORRE · 17:47:12', '«No.1, taxi to…»': 'TORRE · 17:45:14'}.get(txt, '')
        corte = 0.55 if txt == '«No.1, taxi to…»' else 1.0
        n = int(len(orig) * min(corte, ease(min(1, u * 1.8))))
        fnt = FM if 'どう' not in orig else E.FJP
        if not os.path.exists(fnt):
            fnt = FB
        sz = 52 if len(orig) < 40 else 40
        glow_texto(im, (W / 2, 330), orig[:n] + ('_' if (t % 0.8) < 0.4 and n < len(orig) else ''), sz, BL, fnt, blur=4)
        if trad and u > 0.45:
            glow_texto(im, (W / 2, 480), trad, 48, CY, blur=4, a=int(255 * ease(min(1, (u - 0.45) * 4))))
        glow_texto(im, (W / 2, 720), quien, 36, AMB, blur=3)
        dd = ImageDraw.Draw(im); pts = []
        for x in range(260, 1660, 6):
            amp = 40 * (0.3 + 0.7 * abs(math.sin(x * 0.03 + t * 9))) * (1 if n < len(orig) else 0.15)
            pts.append((x, 620 + amp * math.sin(x * 0.21 + t * 20)))
        dd.line(pts, fill=(*CY, 160), width=3)
    return g_tarjeta(dib, 'PIL2')


def g_taps(txt):
    def f(u, t):
        im = Image.new('RGBA', (W, H), (4, 10, 16, 255)); d = ImageDraw.Draw(im)
        d.rectangle([140, 120, 1780, 960], outline=(70, 90, 110, 255), width=4)
        for i in range(12):
            d.line([(180 + i * 140, 140), (180 + i * 140, 940)], fill=(20, 35, 50, 255), width=1)
        amarillo = (255, 220, 40)
        encendida = ('68' in txt) or u > 0.35
        col = amarillo if encendida else (150, 170, 190)
        d.rectangle([360, 480, 1600, 580], fill=(*col, 255 if encendida else 160))
        d.text((1615, 495), '34R', font=fuente(FM, 64), fill=(*col, 255))
        d.polygon([(890, 530), (950, 505), (950, 555)], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255))
        d.text((820, 395), 'JA722A', font=fuente(FM, 64), fill=(*BL, 255))
        x = 1550 - 300 * ease(u)
        d.polygon([(x, 530), (x + 60, 505), (x + 60, 555)], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255))
        d.text((x - 40, 595), 'JAL516', font=fuente(FM, 64), fill=(*BL, 255))
        if '68' in txt:
            glow_texto(im, (W / 2, 720), f'{int(68 * ease(min(1, u * 1.2)))} s', 120, amarillo, FM, blur=10)
        else:
            glow_texto(im, (W / 2, 760), 'SIN SONIDO · SOLO COLOR', 72, amarillo, blur=6)
        a = np.asarray(im.convert('RGB')).astype(np.float32)
        return pie_tras(encuadre(a, 0.55, 0.55, 1.3 + 0.06 * ease(u)), 'RECREACIÓN de la pantalla TAPS (datos JTSB)')
    return f


def g_luzc():
    def dib(im, u, t):
        d = ImageDraw.Draw(im); base = 840
        for i, (v, lab, col) in enumerate(((400, 'MÍNIMO DE REFERENCIA', BL), (9.7, 'LÁMPARA MEDIDA', ROJO))):
            x = 700 + i * 520; hh = (v / 400) * 560 * ease(min(1, u * 1.5 - i * 0.2))
            d.rectangle([x - 90, base - hh, x + 90, base], fill=(*col, 230))
            glow_texto(im, (x, base + 20), lab, 40, col, blur=3)
            glow_texto(im, (x, base - max(hh, 4) - 90), f'{v:g} cd'.replace('.', ','), 64, col, FM, blur=5)
        glow_texto(im, (W / 2, 120), 'LUZ ANTICOLISIÓN', 56, CY, blur=5)
    return g_tarjeta(dib, 'PAS')


ENC_MAPA = {'MAPA': (0.55, 0.55, 1.2), 'MAPA2': (0.6, 0.58, 1.75), 'MAPA3': (0.5, 0.55, 1.15), 'MAPA5': (0.68, 0.52, 1.6), 'MAPA4': (0.5, 0.5, 1.05)}


def pie_tras(a, texto, x=60, y=1000):
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA'); dd = ImageDraw.Draw(im); fo = fuente(FB, 36)
    w = dd.textlength(texto, font=fo)
    if x < 0:
        x = W - w - 60
    c = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(c).rectangle([x - 12, y - 6, x + w + 12, y + 46], fill=(6, 14, 24, 170))
    im.alpha_composite(c); ImageDraw.Draw(im).text((x, y), texto, font=fo, fill=(*BL, 220))
    return np.asarray(im.convert('RGB')).astype(np.float32)


def esquema(dib_extra, txt, clave=''):
    cx_, cy_, z_ = ENC_MAPA.get(clave, (0.5, 0.5, 1.0))

    def f(u, t):
        im = Image.fromarray(np.clip(E.fondo_noche(), 0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(im)
        dib_extra(im, d, u, t)
        a = np.asarray(im.convert('RGB')).astype(np.float32)
        return pie_tras(encuadre(a, cx_, cy_, z_ + 0.07 * ease(u)), 'RECREACIÓN · esquema propio con datos de la JTSB · no a escala')
    return f


def pista(d, y=520):
    d.rectangle([200, y - 45, 1720, y + 45], fill=(40, 46, 54, 255))
    for x in range(240, 1700, 80):
        d.line([(x, y), (x + 44, y)], fill=(235, 235, 235, 255), width=8)
    d.text((1730, y - 34), '34R', font=fuente(FM, 60), fill=(*BL, 255)); d.text((80, y - 34), '16L', font=fuente(FM, 60), fill=(*BL, 255))
    d.line([(200, y + 190), (1720, y + 190)], fill=(90, 100, 110, 255), width=40)
    d.text((1730, y + 158), 'C', font=fuente(FM, 60), fill=(*BL, 220))
    d.line([(1180, y + 45), (1180, y + 190)], fill=(90, 100, 110, 255), width=40)
    d.text((1215, y + 92), 'C5', font=fuente(FM, 64), fill=(*AMB, 255))


def g_mapa(clave, txt):
    def dib(im, d, u, t):
        if 'NIIGATA' in txt:
            pts = [(1400, 760), (700, 330)]
            for (x, y), lab in zip(pts, ('HANEDA (TOKIO)', 'NIIGATA')):
                d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=(*CY, 255)); glow_texto(im, (x, y + 30), lab, 44, BL, blur=3)
            k_ = ease(u); m = [(1400 + (700 - 1400) * s, 760 + (330 - 760) * s - 160 * math.sin(math.pi * s)) for s in np.linspace(0, k_, 40)]
            if len(m) > 1: d.line(m, fill=(*AMB, 255), width=6)
            glow_texto(im, (W / 2, 120), 'AYUDA PARA EL TERREMOTO DE NOTO', 52, CY, blur=4)
            return
        pista(d)
        if clave in ('MAPA', 'MAPA2'):
            k_ = (t * 2) % 1
            d.line([(1140, 600), (1220, 600)], fill=(*AMB, 255 if (k_ < 0.6 or clave == 'MAPA2') else 90), width=10)
            glow_texto(im, (1180, 830), 'PUNTO DE ESPERA', 60, AMB, blur=5)
            if '1)' in txt or 'ATERRIZA' in txt:
                d.line([(1700, 470), (1700 - 900 * ease(u), 470)], fill=(*BL, 255), width=12)
                glow_texto(im, (1400, 380), '1) A350 ATERRIZA', 60, BL, blur=5)
                if u > 0.5:
                    glow_texto(im, (700, 380), '2) DASH 8 DESPEGA', 60, AMB, blur=5)
        if clave == 'MAPA3':
            d.polygon([(1150, 505), (1190, 520), (1150, 535)], fill=(*AMB, 255))
            glow_texto(im, (1170, 360), 'CHOQUE', 60, ROJO, blur=5)
            k_ = ease(u); x = 1690 - k_ * 1100; y = 520 + max(0, (k_ - 0.75) / 0.25) * 150
            d.line([(1690, 520), (min(1690, 1170), 520), (x, y)], fill=(255, 120, 40, 255), width=14)
            glow_texto(im, (W / 2, 820), '≈ 1.740 m HASTA LA HIERBA', 60, BL, blur=5)
        if clave == 'MAPA5':
            d.polygon([(1150, 505), (1190, 520), (1150, 535)], fill=(*AMB, 255))
            glow_texto(im, (1170, 380), 'PARADO EN EL EJE · A 560 m DEL UMBRAL', 60, AMB, blur=5)
            d.ellipse([1490 - 12, 520 - 12, 1490 + 12, 520 + 12], outline=(*CY, 255), width=5)
            glow_texto(im, (1490, 600), 'TOMA DEL A350', 60, BL, blur=5)
        if clave == 'MAPA4':
            d.ellipse([330, 230, 450, 330], outline=(*CY, 255), width=6); glow_texto(im, (390, 160), 'PUNTO DE REUNIÓN (505)', 60, BL, blur=5)
            for i in range(3):
                k_ = ease(min(1, u * 1.3 - 0.15 * i)); x0, y0 = 1150 + 60 * i, 620
                d.line([(x0, y0), (x0 + (390 - x0) * k_, y0 + (280 - y0) * k_)], fill=(*BL, 200), width=5)
            if '18' in txt:
                d.ellipse([1560, 650, 1640, 730], outline=(*AMB, 255), width=6); glow_texto(im, (1600, 760), '18 AISLADOS', 60, AMB, blur=5)
    return esquema(dib, txt, '' if 'NIIGATA' in txt else clave)


def g_linea(txt):
    marcas = [('17:44:56', 'ATERRIZAJE AUTORIZADO'), ('17:45:10', 'DASH 8 LLAMA'), ('17:45:14', '«C5, Nº 1»'), ('17:46:13', 'CRUZA C5'),
              ('17:46:46', 'PARADO EN PISTA'), ('17:47:12', '«¿JAL516?»'), ('17:47:27', 'CHOQUE')]
    hasta = max(i for i, (hh, _) in enumerate(marcas) if hh <= txt[:8]) if txt[:2] == '17' else 0

    def dib(im, u, t):
        d = ImageDraw.Draw(im); y = 560
        d.line([(160, y), (1760, y)], fill=(*GRIS, 255), width=8)
        for i, (hh, lab) in enumerate(marcas):
            x = 160 + i * (1600 / (len(marcas) - 1))
            a = 255 if i < hasta else (int(255 * ease(min(1, u * 3))) if i == hasta else 70)
            r_ = 24 if i == hasta else 14
            d.ellipse([x - r_, y - r_, x + r_, y + r_], fill=(*(AMB if i == hasta else BL), a))
        x = 160 + hasta * (1600 / (len(marcas) - 1)); a = int(255 * ease(min(1, u * 3)))
        xc = min(max(x, 330), W - 330)
        glow_texto(im, (xc, y - 190), marcas[hasta][0], 96, BL, FM, a=a, blur=8)
        glow_texto(im, (xc, y + 110), marcas[hasta][1], 64, AMB, a=a, blur=5)
    return g_tarjeta(dib, 'PAX2')


def g_aprox(txt):
    def f(u, t):
        im = Image.new('RGBA', (W, H), (3, 6, 12, 255)); d = ImageDraw.Draw(im)
        for i in range(40):                      # cielo y horizonte de ciudad
            y = 300 + i; d.line([(0, y), (W, y)], fill=(10 + i // 3, 14 + i // 3, 24 + i // 2, 255))
        for i in range(160):
            x = (i * 137) % W; d.point((x, 300 + (i * 31) % 30), fill=(200, 170, 120, 180))
        avance = (t * 0.6) % 1
        for k in range(26):                      # luces de eje en perspectiva
            z = (k + avance) / 26; zz = z ** 2.2
            y = 340 + zz * 740; x = W / 2; r = 2 + zz * 16
            d.ellipse([x - r, y - r * 0.5, x + r, y + r * 0.5], fill=(255, 250, 235, 255))
            for s in (-1, 1):
                xe = W / 2 + s * (40 + zz * 900); d.ellipse([xe - r * 0.8, y - r * 0.4, xe + r * 0.8, y + r * 0.4], fill=(255, 240, 210, 220))
        pulso = 0.5 + 0.5 * math.sin(t * 12) if 'funde' in txt or True else 1
        x, y = W / 2 + 3, 352; r = 3.2
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(150 + 100 * pulso)))
        a = np.asarray(im.convert('RGB')).astype(np.float32)
        a = cv2.GaussianBlur(a, (0, 0), 1.2)
        im2 = Image.fromarray(a.astype(np.uint8)).convert('RGBA')
        if txt:
            glow_texto(im2, (W / 2, 215), txt, 90 if len(txt) <= 12 else 64, BL, FM, blur=8)   # por debajo de la cuenta atrás
        ImageDraw.Draw(im2).text((60, 990), 'RECREACIÓN', font=fuente(FB, 36), fill=(*BL, 170))
        return encuadre(np.asarray(im2.convert('RGB')).astype(np.float32), 0.5, 0.5, 1.0 + 0.12 * ease(u))
    return f


def g_cifras2(txt):
    def dib(im, u, t):
        if 'FUERA' in txt:
            n = int(379 * ease(min(1, u * 1.4))); glow_texto(im, (W / 2, 330), str(n), 300, BL, FM, blur=16)
            glow_texto(im, (W / 2, 700), 'FUERA · 1 HERIDO GRAVE · 4 LEVES', 52, CY, blur=5); return
        for i, (v, lab) in enumerate(((379, 'PERSONAS'), (42, 'NIÑOS'), (8, 'BEBÉS'))):
            x = 420 + i * 540; k_ = ease(min(1, max(0, t / 2.2 - i * 0.12)))
            glow_texto(im, (x, 380), str(int(v * k_)), 200, BL if i == 0 else CY, FM, blur=12)
            glow_texto(im, (x, 640), lab, 52, CY if i == 0 else BL, blur=4)
    return g_tarjeta(dib, 'PAX1')


def g_fin():
    def f(u, t):
        im = Image.fromarray(np.clip(E.fondo_noche(), 0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(im)
        if t < 5.0:
            texto_c(d, 'CRÉDITOS', 200, 54, CY)
            lin = ['Fuente: JTSB, borrador del informe de hechos (17/12/2026), resumen y figuras',
                   'Imágenes y vídeos: Pixabay (licencia de Pixabay) · NASA (dominio público)',
                   'Plano de cabina, mapas y recreaciones: Jager Aviación (rotulados)',
                   'Sin audio real del control ni de cabina · frases de radio como texto',
                   'Música: Jager Aviación (original)']
            for i, l in enumerate(lin):
                texto_c(d, l, 320 + i * 70, 40, BL)
        else:
            tt = t - 5.0; esc = 0.7 + 0.3 * ease(min(1, tt / 0.6)) + 0.02 * math.sin(tt * 2)
            pegar_logo(im, W / 2, 400, 420 * esc, 1.0, 0.8 + 0.4 * math.sin(tt * 2.5) ** 2)
            d = ImageDraw.Draw(im)
            texto_c(d, 'JAGER AVIACIÓN', 640, 64, CY)
            texto_c(d, 'Otra historia del canal', 730, 40, BL)
        return np.asarray(im.convert('RGB')).astype(np.float32)
    return f


# ------------------------------------------------------------------ capas de fuego y humo sobre el plano
_capa_cache = {}


def capa_video(clave, t, dur_ok=8.0):
    c = cv2.VideoCapture(f'{PX}/{VIDEOS[clave]}.mp4'); fps = c.get(5) or 25; c.set(1, int((t % dur_ok) * fps)); ok, fr = c.read(); c.release()
    if not ok:
        return np.zeros((H, W, 3), np.float32)
    return cv2.resize(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB), (W, H)).astype(np.float32)


def fuego_denso(t):
    """Llamas reales de v21531 en su tramo más denso (≈ 10,5-15,5 s), recortadas a la zona con más fuego y ampliadas."""
    c = cv2.VideoCapture(f'{PX}/{VIDEOS["FUEGO"]}.mp4'); fps = c.get(5) or 24
    c.set(1, int((10.5 + (t % 5.0)) * fps)); ok, fr = c.read(); c.release()
    if not ok:
        return np.zeros((H, W, 3), np.float32)
    g = cv2.GaussianBlur(fr.mean(axis=2), (0, 0), 25); y, x = np.unravel_index(np.argmax(g), g.shape)
    h, w = fr.shape[:2]; cw, ch = int(w / 2.2), int(h / 2.2)
    x0 = int(min(max(x - cw / 2, 0), w - cw)); y0 = int(min(max(y - ch * 0.4, 0), h - ch))
    return cv2.resize(cv2.cvtColor(fr[y0:y0 + ch, x0:x0 + cw], cv2.COLOR_BGR2RGB), (W, H)).astype(np.float32) * 1.25


H3D = {'H3D_VENT': os.path.join(os.path.dirname(os.path.abspath(__file__)), '3D', 'H3D_ventanilla_fuego.mp4'),
       'H3D_PAS': os.path.join(os.path.dirname(os.path.abspath(__file__)), '3D', 'H3D_pasillo_humo.mp4'),
       'H3D_PUE': os.path.join(os.path.dirname(os.path.abspath(__file__)), '3D', 'H3D_puerta_fuego.mp4')}   # D-087: planos 3D de cine
CAPA_FUEGO = {}      # v2.3: las filas 1 y 2 pasan a los planos 3D H3D_VENT y H3D_PAS (ya traen el fuego)      # plan B (29/12): 1 = fuego visto POR la ventanilla (miniatura A); 2 = resplandor en la cabina
_gy, _gx = np.mgrid[0:H, 0:W]
GLOW_NARANJA = (np.clip(1 - np.abs(_gx - W * 0.82) / (W * 0.35), 0, 1) * np.clip(1 - np.abs(_gy - H * 0.38) / (H * 0.5), 0, 1))[..., None] * np.array((120, 55, 10), np.float32)          # gancho: resplandor por las ventanillas


_FF = None


def reloj_historia(n, t):
    """Segundo de la evacuación (00:00 = 17:48:14) para el fotograma t de la fila n, interpolado entre anclas del borrador."""
    global _FF
    if _FF is None:
        F_, _ = PL.filas(); _FF = {f['n']: f for f in F_}
        anc = []
        for f in F_:
            v = {'Cero minutos.': 0, 'Tres minutos y dieciséis': 196, 'Seis minutos.': 376, 'Siete minutos y medio.': 451, 'Diez minutos y dieciséis': 616}
            for k_, sv in v.items():
                if f['voz'].startswith(k_): anc.append((f['t'], sv))
        fin = [f for f in F_ if f['voz'].startswith('Trescientas setenta y nueve personas fuera')][0]
        _FF['anc'] = anc; _FF['rango'] = (anc[0][0], fin['t'] + fin['dur'])
    tv = _FF[n]['t'] + t; r0, r1 = _FF['rango']
    if not (r0 <= tv < r1): return None
    ts, ss = zip(*_FF['anc']); i = max(j for j in range(len(ts)) if ts[j] <= tv) if tv >= ts[0] else 0
    lim = ss[i + 1] - 1 if i + 1 < len(ss) else ss[i] + 60
    return float(min(ss[i] + (tv - ts[i]), lim))


_CA = None


def cuenta_atras(n, t):
    """«IMPACTO EN mm:ss» desde el cap. 1 hasta el choque; anclas = horas del borrador (17:47:27 − hora)."""
    global _CA
    if _CA is None:
        F_, _ = PL.filas(); ff = {f['n']: f for f in F_}
        v = {'A las cinco, cuarenta y cuatro y cincuenta y seis': 151, 'Catorce segundos después': 137, 'Y a las cinco, cuarenta y cinco y catorce': 133,
             'Cuatro segundos después': 129, 'A las cinco, cuarenta y seis y trece': 74, 'Siete segundos después': 67,
             'A las cinco, cuarenta y seis y cuarenta y seis': 41, 'A las cinco, cuarenta y siete y doce': 15, 'El Dash 8 lleva cuarenta y un': 3}
        anc = sorted((f['t'], sv) for f in F_ for k_, sv in v.items() if f['voz'].startswith(k_))
        ini = [f for f in F_ if f['bloque'].startswith('CAPÍTULO 1')][0]['t']
        fin = [f for f in F_ if f['voz'].startswith('El Airbus toca la pista')][0]['t']
        _CA = (ff, anc, ini, fin)
    ff, anc, ini, fin = _CA
    tv = ff[n]['t'] + t
    if not (ini <= tv < fin) or ff[n]['img'] in ('CAP', 'PLR', 'NEGRO') or ff[n]['txt'] == 'FF':
        return None
    if tv < anc[0][0]:
        return 'fija'
    i = max(j for j in range(len(anc)) if anc[j][0] <= tv)
    lim = anc[i + 1][1] + 1 if i + 1 < len(anc) else 1
    return max(lim, anc[i][1] - (tv - anc[i][0]))


def efecto(n, img, t, d):
    ca = cuenta_atras(n, t)
    if ca is not None:
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA')
        c = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle([1500, 40, 1880, 150], 16, fill=(20, 6, 6, 205), outline=(*ROJO, 200), width=3)
        im.alpha_composite(c); dd = ImageDraw.Draw(im)
        if ca == 'fija':
            dd.text((1525, 48), '17:47:27', font=fuente(FM, 60), fill=(*BL, 255)); dd.text((1528, 116), 'HORA DEL CHOQUE', font=fuente(FB, 36), fill=(*ROJO, 235))
        else:
            dd.text((1525, 48), f'-{int(ca // 60):02d}:{int(ca % 60):02d}', font=fuente(FM, 60), fill=(*BL, 255)); dd.text((1528, 116), 'PARA EL CHOQUE', font=fuente(FB, 36), fill=(*ROJO, 235))
        img = np.asarray(im.convert('RGB')).astype(np.float32)
    sv = reloj_historia(n, t)
    if sv is not None and FILA_IMG.get(n) != 'CAP' and n not in SIN_RELOJ:
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA')
        c = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle([1580, 40, 1880, 150], 16, fill=(6, 14, 24, 200), outline=(*AMB, 180), width=3)
        im.alpha_composite(c); dd = ImageDraw.Draw(im)
        dd.text((1605, 48), f'{int(sv // 60):02d}:{int(sv % 60):02d}', font=fuente(FM, 64), fill=(*BL, 255))
        dd.text((1608, 118), 'TRAS PARARSE', font=fuente(FB, 36), fill=(*AMB, 230))
        img = np.asarray(im.convert('RGB')).astype(np.float32)
    f = PL.filas()[0][n - 1] if False else None
    k = FILA_IMG.get(n)
    if n in CAPA_FUEGO and CAPA_FUEGO[n][0] == 'VENTANA':
        # el cristal (lo más claro del plano) se sustituye por fuego de noche; el marco y la cabina quedan
        lum = img.mean(axis=2)
        mask = cv2.GaussianBlur((lum > np.percentile(lum, 82)).astype(np.float32), (0, 0), 6)[..., None]
        fuego = 255 - (255 - fuego_denso(t)) * (255 - capa_video('HUMO', t + 2.0) * 0.12) / 255   # llamas reales (zona densa) + algo de humo, sin chispas
        fuego = np.clip(fuego * 1.1 + np.array((22, 8, 0), np.float32), 0, 255)
        img = img * (1 - mask) + fuego * mask
        fl = 0.75 + 0.25 * math.sin(t * 7.3) * math.sin(t * 3.1 + 1)
        img = img + GLOW_NARANJA * 0.6 * fl
    elif n in CAPA_FUEGO and CAPA_FUEGO[n][0] == 'GLOW':
        fl = 0.75 + 0.25 * math.sin(t * 7.3) * math.sin(t * 3.1 + 1)
        img = img + GLOW_NARANJA * fl * 1.8
    elif n in CAPA_FUEGO:
        cl, g = CAPA_FUEGO[n]; cap = capa_video(cl, t + 2)
        img = 255 - (255 - img) * (255 - cap * g) / 255
    if n in CAPA_HUMO:
        ff_ = FILA_IMG.get(n) == 'RELOJ'
        cap = capa_video('HUMO2', t + 1) if not ff_ else capa_video('HUMO', t + 3)
        img = 255 - (255 - img) * (255 - cap * (0.9 if ff_ else 0.55)) / 255
        if ff_:                                             # flash-forward: resplandor naranja que late
            img = img + GLOW_NARANJA * (0.6 + 0.4 * math.sin(t * 9))
    if n in RELOJ_GRANDE and t < T_RELOJ:
        im = Image.fromarray(np.clip(img * 0.28, 0, 255).astype(np.uint8)).convert('RGBA')
        glow_texto(im, (W / 2, H / 2 - 150), RELOJ_GRANDE[n], 230, BL, FM, blur=14)
        glow_texto(im, (W / 2, H / 2 + 150), 'HORA DE TOKIO', 44, AMB, blur=5)
        img = np.asarray(im.convert('RGB')).astype(np.float32)
    if FILA_IMG.get(n) == 'CAP' and t < 0.35:
        img = img + (255 - img) * (1 - t / 0.35) ** 2
    if n in IMPACTO and t < 0.5:
        k_ = 1 - t / 0.5; img = img + 200 * k_ ** 2
        dx = int(18 * k_ * math.sin(t * 90)); img = np.roll(img, dx, axis=1)
    if n in CONGELA and 0.3 < t < 0.9:
        g = img.mean(axis=2, keepdims=True); img = img * 0.4 + g * 0.6
    return np.clip(img, 0, 255)


FILA_IMG = {i: r[2] for i, r in enumerate(PL.P, 1)}
SIN_RELOJ = {i for i, r in enumerate(PL.P, 1) if r[1].startswith('Si te está gustando')}   # la suscripción no lleva reloj del relato
IMPACTO = set()      # v2.0: sin destello ni temblor en el choque (respeto por las 5 víctimas)
CONGELA = {i for i, r in enumerate(PL.P, 1) if r[1].startswith('Nadie se lo ordena')}
CAPA_HUMO = {i for i, r in enumerate(PL.P, 1) if r[1].startswith(('Empieza justo al pararse', 'Los pasajeros de atrás esperan', 'En la cabina de pasajeros, desde el suelo'))} | \
            {i for i, r in enumerate(PL.P, 1) if r[2] == 'RELOJ' and r[3] == 'FF'}
# cada hora dicha en voz: reloj grande a pantalla completa durante 1,4 s, con corte seco (Operaciones, 28/12)
RELOJ_GRANDE = {i: re.search(r'\d\d:\d\d:\d\d', r[3]).group(0) for i, r in enumerate(PL.P, 1)
                if r[2] != 'NEGRO' and re.search(r'\d\d:\d\d:\d\d', r[3] or '')
                and r[1].startswith(('A las cinco', 'Y a las cinco', 'Catorce segundos después', 'Siete segundos después'))}
T_RELOJ = 1.4
PORTADA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'MATERIAL', 'primer_fotograma.jpg')


def fuente_fila(f, tomas_previas, n_toma_ini, t_en_toma, dur_toma):
    k, n, txt = f['img'], f['n'], f['txt']
    if k in H3D:                                            # planos 3D propios (Blender) · RECREACIÓN
        if k == 'H3D_VENT':
            return E.video(H3D[k], 0.0, (0.55, 0.5, 1.11), (0.55, 0.5, 1.15)), False   # mismo encuadre que la miniatura A
        return E.video(H3D[k], 0.0, (0.5, 0.5, 1.0), (0.5, 0.5, 1.03)), False
    if k in FOTOS:
        return src_foto(k, n_toma_ini), False
    if k == 'PORT':                                         # primer fotograma = miniatura A (hueco hasta que llegue la imagen)
        if os.path.exists(PORTADA):
            return E.foto(PORTADA, (0.5, 0.5, 1.0), (0.5, 0.5, 1.12), tono=(0.9, 0.9, 0.95)), False
        return src_video('FUEGO2', n_toma_ini, dur_toma), False
    if k in VIDEOS:
        return src_video(k, n_toma_ini, dur_toma), False
    if k.startswith('J_'):
        return src_jtsb(k, n_toma_ini), False
    if k == 'PLR':
        return g_plano('PL1', '5 INUTILIZABLES POR EL FUEGO', camara=False), True
    if k == 'PLQ':
        return g_plq(), True
    if k.startswith('PL'):
        return g_plano(k, txt), True
    if k == 'RELOJ':
        return g_reloj(txt), True
    if k == 'RADIO':
        return g_radio(txt, f['voz']), True
    if k == 'TAPS':
        return g_taps(txt), True
    if k == 'LUZC':
        return g_luzc(), True
    if k.startswith('MAPA'):
        return g_mapa(k, txt), True
    if k == 'LINEA':
        return g_linea(txt), True
    if k == 'APROX':
        return g_aprox(txt), True
    if k == 'CIFRAS':
        return g_cifras2(txt), True
    if k == 'TXT':
        return g_txt(txt, n), True
    if k == 'CAP':
        num, tit = txt.split(' · ', 1); cap = E.capitulo(num, tit); d_ = f['dur']
        return (lambda u, t: stinger(t) if t < 0.7 else cap(min(1, (t - 0.7) / max(0.1, d_ - 0.7)), t - 0.7)), True
    if k == 'LOGO':
        return E.logo(), True
    if k == 'NEGRO':
        def neg(u, t, s=txt):
            im = Image.new('RGBA', (W, H), (0, 0, 0, 255))
            if s:
                glow_texto(im, (W / 2, H / 2 - 80), s, 140, BL, FM, blur=10)
            return np.asarray(im.convert('RGB')).astype(np.float32)
        return neg, True
    if k == 'FIN':
        return g_fin(), True
    raise KeyError(k)


INSERTOS = {}
LUT_CANAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'aviacion_085.cube')   # luts.py --canal jager-aviacion --intensidad 0.85
DIA_POR_NOCHE = {'PAX1', 'PAX2', 'PAX3', 'AIS', 'GAL'}      # cabina de día en el archivo → noche (Operaciones, 28/12)
# stock que acompaña a frases sobre personas o el avión del suceso: rótulo discreto para que no parezca la tripulación
# ni el JA13XJ reales (Operaciones, 28/12). Tokio, pista y fuego no lo llevan.
ILUSTRATIVA = {'CKN', 'CK', 'CDP', 'CV', 'OVH', 'GAL', 'AIS', 'PAS', 'PAX1', 'PAX2', 'PAX3', 'VEN2', 'VENT', 'FUEGO', 'FUEGO2', 'HUMO', 'HUMO2'}   # v2.2: también el fuego de archivo
SIN_ROTULO_ILUS = ('Ese mismo día, la autoridad pidió', '¿Y tú?')


def texto_capa(f):
    k, txt = f['img'], f['txt']
    if k.startswith('J_'):
        return ((txt, 'arriba') if txt else None), None
    if not txt or k in ('NEGRO',):
        return None, None
    if k == 'H3D_VENT' and txt == '10 MINUTOS':
        return (txt, 'mini_a'), None
    if len(txt) <= 12 and (k in FOTOS or k in VIDEOS):
        return (txt.replace('→', '›'), 'grande'), None
    return (txt.replace('→', '›'), 'arriba'), None


# ------------------------------------------------------------------ tomas (filas continuas) y planos
def construir():
    F, total = PL.filas()
    planos = []          # (t0, dur, fuente, txt_capa, rot, subtítulo, n)
    usado_hasta = {}     # puertas: segundo por el que va cada secuencia
    i = 0
    while i < len(F):
        j = i
        while j + 1 < len(F) and F[j + 1]['trans'] == 'continuo' and F[j + 1]['img'] == F[i]['img']:
            j += 1
        toma = F[i:j + 1]; dur_toma = sum(x['dur'] for x in toma); t_ini = toma[0]['t']
        for x in toma:
            planos.append(dict(f=x, toma_ini=toma[0]['n'], t_en_toma=x['t'] - t_ini, dur_toma=dur_toma))
        if F[i]['img'].startswith('D') and not F[i]['img'].startswith('DOC'):
            kp = clave_puerta(F[i]); usado_hasta[kp] = usado_hasta.get(kp, 0.0)
        i = j + 1
    return F, total, planos


def render_plano(arg):
    idx, pl, prev_puerta = arg
    f = pl['f']; d = f['dur']; n = f['n']
    out = os.path.join(SAL, f'p{n:03d}.mp4')
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        return out
    tomas_prev = dict(prev_puerta)
    fuente_, sin_txt = fuente_fila(f, tomas_prev, pl['toma_ini'], pl['t_en_toma'], pl['dur_toma'])
    # inserto en las filas > 8 s: los últimos 2,8 s con el segundo recurso
    ins = None
    if n in INSERTOS and d > 8:
        kk = INSERTOS[n]
        if kk in FOTOS:
            ins = src_foto(kk, n, 9)
        elif kk in VIDEOS:
            ins = src_video(kk, n, 3.0, 9)
        elif kk == 'TXT':
            ins = g_txt(PL.SUB[n].split('«')[1].split('»')[0], n + 1)
        elif kk == 'G46':
            ins = g46('chico')
        elif kk == 'RADIO':
            ins = g_radio('una')
        elif kk == 'D6':
            ins = src_frames(f'{DA}/D6', 15, 1.5)
    t_ins = d - 2.8 if ins else 99
    # subplano: las fotos de más de 6 s cambian de encuadre a mitad (corte en la misma foto)
    f2 = src_foto(f['img'], n, 3) if (f['img'] in FOTOS and d > 6 and not ins) else None
    txt, rot = texto_capa(f)
    if sin_txt:
        txt = None
    if f['img'] in ILUSTRATIVA and not f['voz'].startswith(SIN_ROTULO_ILUS):
        rot = 'IMAGEN ILUSTRATIVA'
    if n in CAPA_FUEGO and f['img'] in ILUSTRATIVA:        # archivo + fuego compuesto = imagen sintética del suceso
        rot = 'RECREACIÓN'
    if f['img'] in H3D:
        rot = 'RECREACIÓN'
    # figura de la JTSB como cita breve: a partir de t_cita, el recurso sustituto (plan › SUSTITUTO)
    t_sus = 99
    if f.get('img2'):
        fk = dict(f, img=f['img2'], txt=f['txt2'])
        src2, sin2 = fuente_fila(fk, {}, n, 0.0, d - f['t_cita'])
        txt2, rot2 = texto_capa(fk)
        if f['img2'] in ILUSTRATIVA:
            rot2 = 'IMAGEN ILUSTRATIVA'
        if sin2:
            txt2 = None
        t_sus = f['t_cita']
    t_s3 = 99
    if f.get('img3'):
        fk3 = dict(f, img=f['img3'], txt=f['txt3'])
        src3, sin3 = fuente_fila(fk3, {}, n + 500, 0.0, d - f['t3'])
        txt3, rot3 = texto_capa(fk3)
        if f['img3'] in ILUSTRATIVA:
            rot3 = 'IMAGEN ILUSTRATIVA'
        if sin3:
            txt3 = None
        t_s3 = f['t3']
    # Decisión de Christian (28/12): sin subtítulos grabados en los largos; van en .srt aparte (SUBS=1 los vuelve a pintar)
    subs = E.subtitulos(f['voz'], f['clip'] if f.get('clip') else d) if os.environ.get('SUBS') == '1' else []
    nfr = int(round(d * FPS))
    # etalonado (biblia, 28/12): LUT del canal solo en material real; «día por noche» en el archivo de cabina de día
    tramos = [(0.0, min(t_sus, t_s3, d), f['img'])]
    if f.get('img2'):
        tramos.append((t_sus, min(t_s3, d), f['img2']))
    if f.get('img3'):
        tramos.append((t_s3, d, f['img3']))
    vf = []
    for a_, b_, k_ in tramos:
        en = f"between(t,{a_:.3f},{b_ + 0.05:.3f})"
        if k_ in DIA_POR_NOCHE:
            vf += [f"eq=brightness=-0.10:contrast=1.08:saturation=0.55:gamma=0.80:enable='{en}'",
                   f"colorbalance=rs=-0.06:gs=-0.02:bs=0.10:rm=-0.04:bm=0.06:rh=-0.03:bh=0.04:enable='{en}'",
                   f"vignette=angle=0.55:enable='{en}'"]
        if k_ in FOTOS or k_ in VIDEOS or k_ == 'PORT':
            vf.append(f"lut3d=file={LUT_CANAL}:enable='{en}'")
    filtro = ['-vf', ','.join(vf)] if vf else []
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-'] + filtro +
                          ['-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    t_base = pl['t_en_toma']; dt = pl['dur_toma']
    for k in range(nfr):
        t = k / FPS
        if t >= t_ins:
            ui = (t - t_ins) / 2.8; img = ins(ui, t - t_ins); tx, rt = None, ('RECREACIÓN' if INSERTOS[n] in ('D6',) else None)
        else:
            if t >= t_s3:
                ul = (t - t_s3) / max(1e-3, d - t_s3); img = src3(min(1, ul), t - t_s3); tx, rt = txt3, rot3
                img = efecto(n, img, t, d)
                img = E.pintar_capas(img, k / max(1, nfr - 1), t, d, tx, rt, subs)
                pr.stdin.write(E.acabado(img, n * 1000 + k).tobytes())
                continue
            if t >= t_sus:
                ul = (t - t_sus) / max(1e-3, min(t_s3, d) - t_sus); img = src2(min(1, ul), t - t_sus); tx, rt = txt2, rot2
                img = efecto(n, img, t, d)
                img = E.pintar_capas(img, k / max(1, nfr - 1), t, d, tx, rt, subs)
                pr.stdin.write(E.acabado(img, n * 1000 + k).tobytes())
                continue
            if f2 is not None and t >= d / 2:
                ul = (t - d / 2) / (d / 2); img = f2(ul, t - d / 2)
            else:
                ug = (t_base + t) / max(dt, 1e-3); img = fuente_(min(1, ug), t_base + t)
            tx, rt = txt, rot
            if n in RELOJ_GRANDE and t < T_RELOJ:
                tx = None
        img = efecto(n, img, t, d)
        img = E.pintar_capas(img, k / max(1, nfr - 1), t, d, tx, rt, subs)
        pr.stdin.write(E.acabado(img, n * 1000 + k).tobytes())
    pr.stdin.close(); pr.wait()
    return out


# ------------------------------------------------------------------ audio (banco + foley propio + música provisional por bloque)
SR = E.SR


def musica(total, F):
    n = int(SR * (total + 1)); t = np.arange(n) / SR; m = np.zeros(n)
    # inicio de cada bloque musical
    bloques = []
    for f in F:
        if f['nuevo']:
            mm = re.search(r'M(\d)', f['bloque']); bloques.append((f['t'], int(mm.group(1)) if mm else 2, f['bloque']))
    bloques.append((total + 1, 0, ''))
    rng = np.random.default_rng(3)
    for (t0, tema, nom), (t1, _, _) in zip(bloques, bloques[1:]):
        i0, i1 = int(t0 * SR), min(n, int(t1 * SR)); tt = t[i0:i1] - t0
        if tema == 1:
            x = 0.05 * np.sin(2 * np.pi * 55 * tt) + 0.025 * np.sin(2 * np.pi * 82.4 * tt) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.2 * tt))
        elif tema == 2:
            x = 0.022 * np.sin(2 * np.pi * 110 * tt) * np.sin(np.pi * 0.4 * tt) ** 2 + 0.03 * np.sin(2 * np.pi * 55 * tt)
            if 'VARIACI' in nom.upper() or 'variaci' in nom:
                x += 0.012 * np.sin(2 * np.pi * 116.5 * tt) * np.sin(np.pi * 0.25 * tt) ** 2
        elif tema == 3:
            x = 0.02 * np.sin(2 * np.pi * 146.8 * tt) * np.sin(np.pi * 0.8 * tt) ** 2 + 0.03 * np.sin(2 * np.pi * 73.4 * tt)
        elif tema == 4:
            x = sum(0.012 * np.sin(2 * np.pi * f0 * (1 + 0.003 * k) * tt) for k, f0 in enumerate((98, 98.6, 146.8, 155.6))) * (0.6 + 0.4 * np.sin(np.pi * 0.15 * tt) ** 2)
        elif tema == 5:
            x = np.zeros_like(tt)
            notas = (220, 261.6, 329.6, 293.7, 246.9, 196)
            for k in range(int(len(tt) / SR / 1.8) + 1):
                s0 = int(k * 1.8 * SR); f0 = notas[k % len(notas)]; L = min(len(tt) - s0, int(SR * 1.8))
                if L <= 0:
                    break
                tk = np.arange(L) / SR
                x[s0:s0 + L] += 0.03 * (np.sin(2 * np.pi * f0 * tk) + 0.3 * np.sin(2 * np.pi * 2 * f0 * tk)) * np.exp(-tk / 0.7)
            x += 0.02 * np.sin(2 * np.pi * 55 * tt)
        else:
            x = sum(0.014 * np.sin(2 * np.pi * f0 * tt) for f0 in (130.8, 164.8, 196, 261.6)) * (0.5 + 0.5 * np.sin(np.pi * 0.1 * tt) ** 2)
        fade = np.minimum(1, np.minimum(tt / 1.2, (tt[-1] - tt) / 0.15 + 1e-9))
        m[i0:i1] = x * fade
        # silencio de 0,5 s al empezar cada bloque (corte seco)
        m[i0:min(i1, i0 + int(0.5 * SR))] = 0
    # el negro y los silencios dramáticos: la música baja
    for f in F:
        if f['img'] == 'NEGRO' or f['voz'] in ('Silencio.', 'Nada.'):
            i0, i1 = int(f['t'] * SR), int((f['t'] + f['dur']) * SR); m[i0:i1] *= (0.0 if f['img'] == 'NEGRO' else 0.15)
    return m


def componer_audio(total, F):
    rng = np.random.default_rng(7); n = int(SR * (total + 1)); a = np.zeros(n)
    for f in F:
        for nombre, off, gdb in f['sfx']:
            if nombre.startswith('propio:'):
                x = E.sfx(nombre.split(':')[1], rng)
            else:
                x = E.leer_flac(os.path.join(E.BANCO, nombre))
                if nombre.startswith('ambiente/'):
                    m_ = int(min(len(x) / SR, f['dur'] + 4) * SR); x = x[:m_]
                    ft = np.minimum(1, np.minimum(np.arange(len(x)), len(x) - np.arange(len(x))) / (0.8 * SR)); x = x * ft
                if 'reloj' in nombre:
                    L = int(min(f['dur'], 3.5) * SR); x = x[:L] * np.minimum(1, np.arange(min(len(x), L))[::-1] / (0.3 * SR))
            extra = 0.0
            if nombre.startswith('ambiente/'):
                extra = -10.0                     # cama ≈ −28/−36 LUFS
            elif 'digital_radio' in nombre or nombre.startswith('riser/'):
                extra = -7.0; x = x[:int(2.5 * SR)] * np.minimum(1, np.arange(min(len(x), int(2.5 * SR)))[::-1] / (0.4 * SR))
            elif 'digital_alarma' in nombre or 'digital_glitch' in nombre:
                extra = -4.0
            x = x * 10 ** ((gdb + extra) / 20); s0 = int((f['t'] + off) * SR)
            if s0 < 0:
                x = x[-s0:]; s0 = 0
            e = min(n, s0 + len(x)); a[s0:e] += x[:e - s0]
    mus = musica(total, F)
    for f in F:                                   # v2.0: 1 s de silencio (sin música ni efectos) tras «mueren cinco»
        if f['voz'].startswith('En el Dash 8 mueren cinco'):
            i0 = int((f['t'] + f['clip']) * SR); i1 = int((f['t'] + f['dur']) * SR); a[i0:i1] = 0; mus[i0:i1] = 0
    for f in F:                                   # biblia: 1,5 s de silencio antes del choque (la voz sigue)
        if f['voz'].startswith('Un segundo después choca'):
            i1 = int(f['t'] * SR); i0 = max(0, i1 - int(1.5 * SR)); rampa = np.linspace(1, 0, min(int(0.15 * SR), i1 - i0))
            a[i0:i0 + len(rampa)] *= rampa; mus[i0:i0 + len(rampa)] *= rampa
            a[i0 + len(rampa):i1] = 0; mus[i0 + len(rampa):i1] = 0
    if PL.USAR_VOZ:
        # locución: cada fila con voz coloca su tramo del bloque en su segundo; nivel común por bloque
        voz = np.zeros(n); cache = {}
        for f in F:
            if not f.get('voz_bloque'):
                continue
            b = f['voz_bloque']
            if b not in cache:
                x = E.leer_flac(os.path.join(VOZ_DIR, f'{b}.mp3'))
                rms = np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2) + 1e-12)
                cache[b] = x * (0.12 / rms)          # misma sonoridad para todos los bloques
            x = cache[b][int(f['a0'] * SR):int(f['a1'] * SR)]
            fade = np.minimum(1, np.minimum(np.arange(len(x)), len(x) - np.arange(len(x))) / (0.012 * SR))
            s0 = int(f['t'] * SR); e = min(n, s0 + len(x)); voz[s0:e] += (x * fade)[:e - s0]
        # ducking: la música baja ≈ 12 dB y los efectos ≈ 4 dB mientras habla la voz (envolvente suavizada)
        def media(x, k):
            c = np.cumsum(np.concatenate([[0.0], x])); i = np.arange(len(x))
            lo = np.clip(i - k // 2, 0, len(x)); hi = np.clip(i + k // 2, 0, len(x))
            return (c[hi] - c[lo]) / np.maximum(1, hi - lo)
        env = media(np.abs(voz), int(0.25 * SR))
        act = media(np.clip(env / 0.02, 0, 1), int(0.3 * SR))
        out = voz + a * (1 - 0.55 * act) * 0.8 + mus * (1 - 0.75 * act) * 1.6
        out = out / max(1.0, np.abs(out).max() / 0.95)
    else:
        out = a + mus
        out = out / (np.abs(out).max() + 1e-9)
        out = np.tanh(out * 2.2) / np.tanh(2.2) * 0.89
    ruta = os.path.join(SAL, 'audio_v2.wav')
    with wave.open(ruta, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
    return ruta


if __name__ == '__main__':
    F, total, planos = construir()
    desde = int(sys.argv[sys.argv.index('--desde') + 1]) if '--desde' in sys.argv else 1
    hasta = int(sys.argv[sys.argv.index('--hasta') + 1]) if '--hasta' in sys.argv else len(F)
    # punto de arranque de cada uso de una secuencia de puerta (continúa donde lo dejó el uso anterior)
    pos = {}; args = []
    for idx, pl in enumerate(planos):
        f = pl['f']; prev = {}
        if f['img'].startswith('D') and not f['img'].startswith('DOC'):
            kp = clave_puerta(f)
            if pl['t_en_toma'] == 0:
                prev[kp] = pos.get(kp, 0.0)
                if kp in ('D3', 'D6'):
                    pos[kp] = pos.get(kp, 0.0) + pl['dur_toma']
            else:
                prev[kp] = pos.get(kp, 0.0) - pl['dur_toma'] if kp in ('D3', 'D6') else 0.0
        if desde <= f['n'] <= hasta:
            args.append((idx, pl, prev))
    with Pool(4) as pool:
        fs = pool.map(render_plano, args, chunksize=1)
    if '--solo-video' in sys.argv or desde != 1 or hasta != len(F):
        print('planos', len(fs)); sys.exit()
    lst = os.path.join(SAL, 'lista.txt'); open(lst, 'w').write(''.join(f"file '{x}'\n" for x in fs))
    mudo = os.path.join(SAL, 'mudo.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', mudo], check=True)
    au = componer_audio(total, F)
    final = os.path.join(SAL, 'sin_norm.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mudo, '-i', au, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-shortest', final], check=True)
    print('duración', round(total, 1), final)
