"""Montaje del vídeo PCC / Clínica Las Américas (guion v3, D-ESTUDIO-072/073/074).
Sigue la FASE 3 (plano a plano, por número de frase de origen) sobre los tiempos de la voz v6 (frases_tiempos_v6.json, AUDIO/voz_v6.wav).
Uso:
  python3 montar_pcc.py curar            # hojas de contacto por categoría (para la curación de marcas)
  python3 montar_pcc.py filas [k0 k1]    # renderiza los planos (FILAS/r_XXX.mp4) en paralelo
  python3 montar_pcc.py hoja             # hoja de contactos de control (un fotograma cada 3 s)
  python3 montar_pcc.py audio            # música por capítulo + SFX de la fase 4 (retimados a v3) + voz con ducking
  python3 montar_pcc.py final            # concatena + LUT + grano + audio a −14 LUFS (dos pasadas)
  python3 montar_pcc.py srt              # subtítulos .srt desde el guion v3
"""
import os, sys, json, math, subprocess, zlib, random, functools
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_v, '1')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from multiprocessing import Pool

AQUI = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import pcc_graf as G
W, H, FPS = 1920, 1080, 30
R3 = json.load(open(os.path.join(VID, 'frases_tiempos_v6.json')))
M = os.path.join(VID, 'MATERIAL'); CL = os.path.join(M, 'clips')
FIL = os.path.join(AQUI, 'FILAS'); os.makedirs(FIL, exist_ok=True)
SAL = os.path.join(AQUI, 'SALIDA'); os.makedirs(SAL, exist_ok=True)
EXCL = json.load(open(os.path.join(M, 'excluir.json'))) if os.path.exists(os.path.join(M, 'excluir.json')) else {}
HERR = G.HERR
LUT = os.path.join(HERR, 'datos', 'lut_codigo_mafia.cube')
VOZ_FIN = R3[-1]['t'] + R3[-1]['d'] + 0.9
FINAL_DUR = 12.0

# ------------------------------------------------------------------ material
AP_ALC = {'100344', '8851', '143683', '142506', '142527', '356489', '20837', '126336', '28237', '397781', '20466', '49346', '12411', '218979', '202987',
          '187666', '203363', '7315', '169445', '133501', '174007', '187588', '3816', '216314', '380829', '385123', '129250', '360536', '360823', '23544', '32052'}


@functools.lru_cache(maxsize=1)
def pools():
    p = {}
    ap = set(json.load(open(os.path.join(M, 'aprobados.json'))))
    for f in sorted(os.listdir(CL)):
        if not (f.endswith('.mp4') or f.endswith('.jpg')) or f.startswith('_tmp') or EXCL.get(f) == 'todo': continue
        base, ident = f.rsplit('.', 1)[0].rsplit('_', 1)
        if f.startswith('TACTICO_A'): continue                        # sombras de Alcasec: no encajan
        if ident.startswith('A') and ident[1:] not in AP_ALC: continue          # de Alcasec, solo los que se usaron en la v15 (revisados)
        if not (ident.startswith('A') or ident.startswith('FC') or f.rsplit('.', 1)[0] in ap): continue   # lista blanca
        if os.path.getsize(os.path.realpath(os.path.join(CL, f))) < 50000: continue
        p.setdefault(base, []).append(f)
    return p


@functools.lru_cache(maxsize=512)
def dur_clip(f):
    try: return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(CL, f)], capture_output=True, text=True).stdout)
    except Exception: return 0.0


ALIAS = {'SANTACRUZ': ['SELVA'], 'AMBERES': ['PUERTO'], 'LISBOA': ['PUERTO'], 'ESPANA_PUERTO': ['PUERTO'], 'COCHES': ['SUV_NOCHE'], 'PISTA': ['SELVA'],
         'FUTBOL': ['PRISION'], 'CALLE_VACIA': ['SAOPAULO'], 'ATASCO': ['SAOPAULO'], 'LINTERNA': ['PASILLO_HOSP'], 'ESPOSAS': ['POLICIA_N'],
         'AVION': ['PUERTO'], 'COCA': ['DOCUMENTOS'], 'ARMAS': ['TACTICO'], 'MOVIL': ['DOCUMENTOS'], 'AUTOBUS': ['POLICIA_N'], 'POLICIA_N': ['CLINICA_N']}


ASIG = {}


def asignar():
    """Reparte los clips en orden de aparición: el menos usado recientemente de la categoría (o alias); como mucho 2 usos en 120 s."""
    pl = pools(); ult = {}; usos = {}
    for sg in segmentos():
        for j, (s, nj) in enumerate(planos_de(sg['o'], max(1, round((sg['b'] - sg['a']) * FPS)))):
            if s['t'] != 'c' or s.get('file'): continue
            cands = list(pl.get(s['cat']) or [])
            for a in ALIAS.get(s['cat'], []): cands += pl.get(a, [])
            if not cands: continue
            t = sg['a']
            ok = [f for f in cands if sum(1 for x in usos.get(f, []) if t - x < 120) < 2] or cands
            f = min(ok, key=lambda f: (ult.get(f, -999), zlib.crc32(f.encode())))
            ASIG[(sg['k'], j)] = f; ult[f] = t; usos.setdefault(f, []).append(t)
    return ASIG


def elegir(cat, k, sub=0):
    if (k, sub) in ASIG: return ASIG[(k, sub)]
    """Clip de la categoría para la frase k (determinista, rota para no repetir seguido)."""
    pl = pools(); lst = pl.get(cat) or []
    if not lst:
        for a in ALIAS.get(cat, []):
            if pl.get(a): lst = pl[a]; break
    if not lst: return None
    i = (zlib.crc32(cat.encode()) + k * 7 + sub * 3) % len(lst)
    return lst[i]


def frames_foto(f, n, seed, mov='push'):
    im = Image.open(os.path.join(CL, f)).convert('RGB'); rng = random.Random(seed)
    r = max(W * 1.2 / im.width, H * 1.2 / im.height); im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    dx, dy = rng.uniform(-1, 1), rng.uniform(-0.6, 0.6)
    for k in range(n):
        u = k / max(1, n - 1); z = 1.0 + (0.08 * u if mov != 'out' else 0.08 * (1 - u))
        w2, h2 = W * 1.0 / z * (im.width / (W * 1.2)), H * 1.0 / z * (im.height / (H * 1.2))
        w2, h2 = im.width / 1.2 / z, im.height / 1.2 / z
        cx = im.width / 2 + dx * 70 * (u - .5); cy = im.height / 2 + dy * 40 * (u - .5)
        yield np.asarray(im.crop((int(cx - w2 / 2), int(cy - h2 / 2), int(cx + w2 / 2), int(cy + h2 / 2))).resize((W, H), Image.BILINEAR))


def frames_clip(f, n, seed, mov='push'):
    if f.endswith('.jpg'):
        yield from frames_foto(f, n, seed, mov); return
    p = os.path.join(CL, f); d = dur_clip(f); rng = random.Random(seed)
    malos = EXCL.get(f, []) if isinstance(EXCL.get(f), list) else []
    L = n / FPS; cand = [rng.uniform(0, max(0, d - L - 0.2))] + [max(0, d - L - 0.2) * j / 10 for j in range(11)]
    off = next((s for s in cand if all(s + L <= a - 0.2 or s >= b + 0.2 for a, b in malos)), cand[0])
    v = 0.07 / max(1, n)
    zexp = {'push': f"1+{v:.6f}*on", 'out': f"1.08-{v:.6f}*on", 'punch': f"if(lt(on,4),1+0.05*on,1.2-{v:.6f}*(on-4))", 'quieto': '1'}.get(mov, f"1+{v:.6f}*on")
    vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
          f"zoompan=z='{zexp}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}")
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{off:.2f}', '-stream_loop', '-1', '-i', p, '-frames:v', str(n), '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    pr = subprocess.Popen(cmd, stdout=subprocess.PIPE); last = None
    for _ in range(n):
        b = pr.stdout.read(W * H * 3)
        if len(b) < W * H * 3: b = last if last is not None else bytes(W * H * 3)
        last = b; yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    pr.stdout.close(); pr.wait()


LUT_CM = os.path.abspath(os.path.join(VID, '../../../../ESTUDIO/herramientas/acabado/luts/codigo-mafia.cube'))


@functools.lru_cache(maxsize=1)
def tabla_lut():
    """LUT del canal (biblia cinematográfica) como tabla 64³ uint8 para aplicarla plano a plano SOLO al material real."""
    v = [l.split() for l in open(LUT_CM) if l.strip() and l.strip()[0] in '0123456789.-']
    n = round(len(v) ** (1 / 3)); c = np.array(v, np.float32).reshape(n, n, n, 3)   # [b][g][r]
    x = np.linspace(0, n - 1, 64); i0 = np.floor(x).astype(int); i1 = np.minimum(i0 + 1, n - 1); f = (x - i0)
    def interp(c, ax):
        a = np.take(c, i0, axis=ax); b = np.take(c, i1, axis=ax); sh = [1, 1, 1, 1]; sh[ax] = 64
        return a + (b - a) * f.reshape(sh)
    c = interp(interp(interp(c, 0), 1), 2)                     # 64x64x64x3 indexado [b][g][r]
    return np.clip(c * 255, 0, 255).astype(np.uint8).reshape(-1, 3)


def aplicar_lut(a, k=0.90, hal=0.22):
    a8 = np.clip(a, 0, 255).astype(np.uint8); q = (a8 >> 2).astype(np.int32)
    out = tabla_lut()[(q[..., 2] << 12) | (q[..., 1] << 6) | q[..., 0]].astype(np.float32) * k + a8.astype(np.float32) * (1 - k)
    # halation: altas luces a 1/4 -> tinte cálido -> desenfoque -> «screen»
    pe = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).resize((W // 4, H // 4), Image.BILINEAR)
    b = np.asarray(pe).astype(np.float32) / 255; L = b.mean(axis=2, keepdims=True)
    gl = np.clip((L - 0.72) / 0.28, 0, 1) * b * np.array([1.0, 0.55, 0.30])
    gl = np.asarray(Image.fromarray((gl * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255
    o = out / 255; o = 1 - (1 - o) * (1 - gl * hal)
    return np.clip(o * 255, 0, 255).astype(np.uint8)


@functools.lru_cache(maxsize=1)
def mascara_vineta(fuerza=0.30):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((x + 0.5) / W * 2 - 1) ** 2 + ((y + 0.5) / H * 2 - 1) ** 2) / np.sqrt(2)
    t = np.clip((r - 0.30) / 0.70, 0, 1)
    return (1 - fuerza * (t * t * (3 - 2 * t)))[..., None]


def grade(fr, g):
    a = fr.astype(np.float32)
    m = float(a[::8, ::8].mean())
    if m < 40: a *= min(2.0, 52 / max(8, m))
    if g == 'n':      # noche: frío, sombras azules
        a = a * np.array([0.78, 0.92, 1.12]) + np.array([0, 4, 14])
    elif g == 'e':    # expediente: cálido, contraste suave
        a = a * np.array([1.08, 0.98, 0.84]) + np.array([8, 4, 0])
    if g == 'x': return Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8))
    a = (a - 128) * 1.08 + 124
    return Image.fromarray(aplicar_lut(a))


# ------------------------------------------------------------------ gráficos propios del montaje
def tres_cifras(u, k_vis, filas=(('MINISTRO DE GOBIERNO', '32', 'venidos de Brasil'), ('FISCAL DEL CASO', '≈26', 'según las cámaras'), ('COMANDANTE DE LA POLICÍA', '+30', 'participantes'))):
    img = G.fondo_noche().copy(); d = ImageDraw.Draw(img)
    for j, (quien, cifra, nota) in enumerate(filas):
        if j >= k_vis: break
        x = 330 + j * 630; t = G.ease(G.seg(u, 0, 0.3)) if j == k_vis - 1 else 1
        d.rectangle((x - 270, 220, x + 270, 720), outline=(70, 80, 100), width=3)
        G.txt_sombra(img, (x, 260), quien, G.font(G.FI, 32), G.GR, 4, 'ma')
        G.txt_sombra(img, (x, 330 + int((1 - t) * 40)), cifra, G.font(G.FA, 220), G.AM if j == k_vis - 1 else G.BL, 8, 'ma')
        G.txt_sombra(img, (x, 620), nota, G.font(G.FI, 34), G.BL, 4, 'ma')
    return img


def tres_contadores(u, items, fuente):
    img = G.fondo_expediente().copy()
    for j, (n, rot) in enumerate(items):
        x = 330 + j * 630; v = int(n * G.ease(G.seg(u, 0.1 * j, 0.5 + 0.1 * j)))
        G.txt_sombra(img, (x, 280), str(v), G.font(G.FA, 240), G.AM, 8, 'ma'); G.txt_sombra(img, (x, 560), rot, G.font(G.FA, 60), G.BL, 6, 'ma')
    ImageDraw.Draw(img).text((W // 2, 720), fuente, font=G.font(G.FIR, 30), fill=G.GR, anchor='ma')
    return img


def horquilla(u):
    img = G.fondo_noche().copy(); d = ImageDraw.Draw(img); t = G.ease(G.seg(u, 0, 0.4))
    x0, x1, y = 460, 1460, 470
    d.rectangle((x0, y - 6, x0 + (x1 - x0) * t, y + 6), fill=G.AM)
    G.txt_sombra(img, (x0, y - 190), '26', G.font(G.FA, 160), G.BL, 6, 'ma'); G.txt_sombra(img, (x1, y - 190), '32', G.font(G.FA, 160), G.BL, 6, 'ma')
    G.txt_sombra(img, (W // 2, y + 60), 'SEGÚN QUIÉN LO CUENTE', G.font(G.FA, 60), G.AM, 6, 'ma')
    return img


def galeria(u):
    img = G.fondo_noche().copy(); d = ImageDraw.Draw(img)
    for j in range(6):
        c, r = j % 3, j // 3; x, y = 420 + c * 380, 250 + r * 300
        if G.seg(u, j * 0.08, j * 0.08 + 0.1) <= 0: continue
        d.rectangle((x - 160, y - 110, x + 160, y + 110), fill=(18, 18, 22), outline=(60, 60, 70), width=3)
        d.polygon([(x - 26, y - 34), (x - 26, y + 34), (x + 36, y)], fill=(230, 230, 230))
    G.txt_sombra(img, (W // 2, 70), 'VÍDEOS EN LOS MÓVILES DE LOS DETENIDOS', G.font(G.FA, 60), G.AM, 6, 'ma')
    return G.recreacion(img)


def sintonias(u):
    img = G.fondo_expediente().copy(); d = ImageDraw.Draw(img)
    cajas = [('SINTONIA FINANCEIRA', 'finanzas'), ('SINTONIA DO CADASTRO', 'registro de miembros'), ('SINTONIA DOS GRAVATAS', 'abogados'), ('SINTONIA GERAL FINAL', 'la cúpula')]
    G.txt_sombra(img, (W // 2, 90), '«SINTONIAS»: LOS DEPARTAMENTOS DEL PCC', G.font(G.FA, 66), G.AM, 6, 'ma')
    for j, (a, b) in enumerate(cajas):
        t = G.seg(u, 0.12 * j, 0.12 * j + 0.15)
        if t <= 0: continue
        x = 300 + (j % 2) * 700; y = 300 + (j // 2) * 250
        d.rectangle((x, y, x + 620, y + 190), fill=(232, 226, 210), outline=(60, 55, 45), width=3)
        d.text((x + 30, y + 40), a, font=G.font(G.FA, 50), fill=(20, 20, 20)); d.text((x + 30, y + 115), b, font=G.font(G.FI, 34), fill=(90, 70, 50))
    d.text((W // 2, 840), 'Fuente: documentación del PCC citada por la prensa y la Wikipedia en inglés', font=G.font(G.FIR, 26), fill=G.GR, anchor='ma')
    return img


def ficha_unica(u, nombre, sub, sello_txt):
    img = G.fondo_expediente().copy()
    G._ficha(img, W // 2, 430, nombre, sub, foco=True)
    return G.sello(img, u, sello_txt, G.ROJO, W // 2 + 210, 560, -10, 70)


def G_ilus(img, u): return G.ilustrativo(img)


FOCO_RED = {15: '¿PARA QUIÉN?', 16: 'ENGRI', 46: 'MARSET', 'N2': 'ADE', 67: 'ADE', 68: 'PCC', 69: 'MARSET', 70: 'MARSET',
            93: 'ENGRI', 181: 'ADE', 182: 'ENGRI', 183: 'ENGRI', 208: 'ENGRI', 209: 'ENGRI', 210: 'ENGRI'}


def empuje(img, o, u):
    """Cámara en los gráficos: en el tablero, empuje hacia la ficha que importa (1 -> 1,18); en el resto, acercamiento lento (1 -> 1,05)."""
    if o in FOCO_RED and FOCO_RED[o] in G.NODOS:
        fx, fy = G.NODOS[FOCO_RED[o]][:2]; z = 1 + 0.18 * G.ease_io(u)
    else:
        fx, fy = W / 2, H / 2; z = 1 + 0.05 * u
    w2, h2 = W / z, H / z; x0 = min(max(fx - w2 / 2, 0), W - w2); y0 = min(max(fy - h2 / 2, 0), H - h2)
    return img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + w2, y0 + h2))


@functools.lru_cache(maxsize=1)
def _mapa_panel():
    return G.mapa(1, (-63.5, -17.5, 16), (-63.5, -17.5, 16), pins=[('CLÍNICA', G.ROJO)], etiquetas=[('BOLIVIA', -65.5, -14.5, G.GR), ('BRASIL', -58.5, -14.0, G.GR)])


def monitor(u):
    """Gancho: «reconstrucción con datos» en 4 cuadros de pantalla de control. Solo datos de fuentes: lugar, hora aproximada,
    nº de atacantes según el ministro y custodia. Nada de posiciones inventadas ni cámaras falsas."""
    img = G.fondo_noche().copy(); d = ImageDraw.Draw(img)
    pw, ph, gx, y0 = 900, 430, 40, 150; xs = [(W - 2 * pw - gx) // 2, (W - 2 * pw - gx) // 2 + pw + gx]; ys = [y0, y0 + ph + gx]
    d.rectangle((0, 0, W, 104), fill=(0, 0, 0)); d.rectangle((0, 100, W, 104), fill=G.ROJO)
    d.text((60, 26), 'RECONSTRUCCIÓN CON DATOS · 07/12/2026', font=G.font(G.FA, 52), fill=G.BL)
    rot = ['LUGAR', 'HORA (LAS FUENTES NO COINCIDEN)', 'ATACANTES (SEGÚN EL MINISTRO)', 'CUSTODIA']
    for j in range(4):
        x, y = xs[j % 2], ys[j // 2]; a = G.ease(G.seg(u, j * 0.12, j * 0.12 + 0.2))
        if a <= 0: d.rectangle((x, y, x + pw, y + ph), outline=(50, 60, 80), width=2); continue
        if j == 0:
            m = _mapa_panel().resize((pw, int(pw * H / W))); img.paste(m.crop((0, (m.height - ph) // 2, pw, (m.height - ph) // 2 + ph)), (x, y))
            ImageDraw.Draw(img).text((x + 30, y + ph - 70), 'Clínica Las Américas · Santa Cruz', font=G.font(G.FI, 34), fill=G.BL)
        elif j == 1:
            mm = 28 + int(4 * u); d.text((x + pw // 2, y + ph // 2 - 10), f'≈ 02:{mm:02d}', font=G.font(G.FMONO, 150), fill=G.AM, anchor='mm')
            d.text((x + pw // 2, y + ph - 60), 'madrugada · ≈02:30 según Latin Times', font=G.font(G.FI, 30), fill=G.GR, anchor='mm')
        elif j == 2:
            n = int(32 * G.ease(G.seg(u, 0.36, 0.75))); d.text((x + pw // 2, y + ph // 2 - 10), f'{n}', font=G.font(G.FA, 220), fill=G.ROJO, anchor='mm')
            d.text((x + pw // 2, y + ph - 60), 'hombres armados · Marco Antonio Oviedo (AFP)', font=G.font(G.FI, 30), fill=G.GR, anchor='mm')
        else:
            d.text((x + pw // 2, y + ph // 2 - 10), '7', font=G.font(G.FA, 220), fill=(120, 170, 255), anchor='mm')
            d.text((x + pw // 2, y + ph - 60), 'policías · según el ministro', font=G.font(G.FI, 30), fill=G.GR, anchor='mm')
        d = ImageDraw.Draw(img); d.rectangle((x, y, x + pw, y + ph), outline=(90, 110, 140), width=3)
        d.rectangle((x, y, x + 12 + G.ancho(rot[j], G.font(G.FI, 26)) + 24, y + 44), fill=(0, 0, 0)); d.text((x + 16, y + 8), rot[j], font=G.font(G.FI, 26), fill=G.AM)
    return img


def sobre_noche(fn): return lambda u: fn(G.fondo_noche().copy(), u)
def sobre_exp(fn): return lambda u: fn(G.fondo_expediente().copy(), u)


def fondo_negro(u): return Image.new('RGB', (W, H), (0, 0, 0))


# ------------------------------------------------------------------ plan plano a plano (clave = frase de origen)
def C(cat, g='n', mov='push', R=False, ov=None, ilus=False, file=None): return dict(t='c', cat=cat, g=g, mov=mov, R=R, ov=ov or [], ilus=ilus, file=file)
def Gx(fn, ov=None, R=False): return dict(t='g', fn=fn, ov=ov or [], R=R)
# v11 (D-ESTUDIO-087): planos 3D de cine ya acabados (LUT, «RECREACIÓN», viñeta y grano incluidos en MONTAJE/3D/out)
D3DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '3D', 'out')
def D3(file, ov=None, ini=0.0, nf=None): return dict(t='3d', file=file, ov=ov or [], ini=ini, nf=nf, ns=True)
def frames_3d(f, n, ini=0.0):
    p = os.path.join(D3DIR, f); d = dur_clip_abs(p); disp = max(0.1, d - ini)
    fac = max(1.0, (n / FPS) / disp)            # si la frase es más larga que el plano, se ralentiza (nunca se congela)
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{ini:.2f}', '-i', p, '-vf', f'setpts={fac:.4f}*PTS,fps={FPS},scale={W}:{H}', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    pr = subprocess.Popen(cmd, stdout=subprocess.PIPE); last = None
    for _ in range(n):
        b = pr.stdout.read(W * H * 3)
        if len(b) < W * H * 3: b = last if last is not None else bytes(W * H * 3)
        last = b; yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    pr.stdout.close(); pr.wait()
def dur_clip_abs(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip() or 3.0)
def chip(cifra, texto, fuente=None, y=690): return lambda img, u: G.chip_dato(img, u, cifra, texto, fuente, y=y)
def sel(t, col=G.ROJO): return lambda img, u: G.sello(img, u, t, col)
def tit(t, sub=None, y=380, size=150, color=G.BL): return lambda img, u: G.titular(img, u, t, sub, y, color, size)
def cita(t, a): return lambda img, u: G.cita(img, u, t, a)
MAPA_SA = (-60, -18, 42); MAPA_BO = (-62, -18, 20); MAPA_SP = (-48.5, -22.5, 10)

PLAN = {
    0: [C('CLINICA_N', R=True, ov=[lambda i, u: G.ultima_hora(i, u, 'Asalto armado a una clínica de Santa Cruz (Bolivia)')])],
    1: [dict(C('PASILLO_HOSP', g='x', R=True, mov='push', file='PASILLO_HOSP_FCA4.jpg'), nf=12), D3('E1_clinica.mp4', ini=1.0)],   # v11: 1.er fotograma = miniatura A4; luego E1
    2: [C('PASILLO_HOSP', R=True)], 3: [C('HABITACION_HOSP', R=True, ov=[lambda i, u: G.chip_dato(i, u, None, '«EL PABLO ESCOBAR DE GOIÁS»', 'Apodo que le da la prensa (Infobae, 11/12/2026)', y=860)])],
    4: [Gx(lambda u: G.calendario(G.fondo_noche().copy(), u, '07', 'DICIEMBRE', '2026', 'LUNES'), ov=[lambda i, u: G.chip_dato(i, 1, None, '«EL PABLO ESCOBAR DE GOIÁS»', 'Apodo que le da la prensa (Infobae, 11/12/2026)', y=860) if u < 0.55 else i])],
    5: [C('PASILLO_HOSP', R=True, ov=[chip('02:30', 'de la madrugada', 'Hora según las cámaras de la clínica (Latin Times)')])],
    6: [Gx(lambda u: G.mapa(u, MAPA_SA, MAPA_BO, pins=[('SANTA CRUZ', G.ROJO)], etiquetas=[('BOLIVIA', -64.5, -13.5, G.BL), ('BRASIL', -53, -12, G.GR)]))],
    7: [Gx(lambda u: G.mapa(u, MAPA_BO, (-63.2, -17.8, 12), pins=[('CLÍNICA', G.ROJO)]), ov=[chip(None, 'Clínica Las Américas · Santa Cruz de la Sierra')])],
    8: [Gx(monitor)], 9: [C('TACTICO', R=True, mov='punch')], 10: [C('ARMAS', R=True)], 11: [D3('E4_habitacion.mp4')],
    12: [C('ESPOSAS', R=True)], 13: [C('POLICIA_N', file='POLICIA_N_340967.mp4', ov=[chip('7', 'policías custodiaban al detenido', 'Ministro Oviedo (La Razón, Unitel)')])], 14: [C('LINTERNA', R=True, mov='punch', ov=[tit('¿QUIÉN ES ESTE HOMBRE?', 'para que vengan 30 a por él', size=120)])],
    15: [Gx(lambda u: G.red(u, ['CLÍNICA', '¿PARA QUIÉN?'], [], tapada=['¿PARA QUIÉN?'], nueva='¿PARA QUIÉN?'))],
    16: [Gx(lambda u: G.red(u, ['CLÍNICA', 'ENGRI'], [('CLÍNICA', 'ENGRI')], tapada=['ENGRI'], nueva='ENGRI'))],
    17: [C('PRISION', g='e', ov=[tit('NACIÓ DENTRO DE UNA CÁRCEL', size=110, y=420)])],
    18: [C('PASILLO_HOSP', R=True, ov=[lambda i, u: G.capitulo(i, u, 1, 'LA NOCHE DEL ASALTO')])], 19: [C('PASILLO_HOSP', R=True)],
    20: [Gx(lambda u: G.siete_contra_30(G.fondo_noche().copy(), u, policias=0), ov=[tit('¿CUÁNTOS ERAN?', y=110, size=90, color=G.AM)])],
    21: [Gx(lambda u: tres_cifras(u, 0), ov=[tit('DEPENDE DE A QUIÉN PREGUNTES', y=420, size=100)])],
    22: [Gx(lambda u: tres_cifras(u, 1), ov=[chip(None, 'Marco Antonio Oviedo, ministro de Gobierno', 'AFP (France 24, Unitel), 08/12/2026')])],
    23: [C('POLICIA_N', ov=[cita('Un comando narcoterrorista', 'Marco Antonio Oviedo, ministro de Gobierno de Bolivia')])],
    24: [Gx(lambda u: tres_cifras(u, 2))], 25: [Gx(lambda u: tres_cifras(u, 3))], 26: [Gx(lambda u: tres_cifras(1, 3), ov=[tit('¿CUÁNTOS ERAN?', y=70, size=90, color=G.AM), chip(None, 'Ministro: 32 · Fiscalía: ≈26 · Policía: +30', 'Declaraciones recogidas por AFP, Infobae y Correo del Sur')])],
    27: [D3('E1_clinica.mp4', ini=0.2, ov=[lambda i, u: G.capitulo(i, u, 1, 'LA NOCHE DEL ASALTO')])], 28: [Gx(lambda u: G.siete_contra_30(G.fondo_noche().copy(), u))],
    29: [C('POLICIA_N', ov=[sel('AVISO PREVIO', G.AM)])],
    30: [C('ESPOSAS', R=True), C('DOCUMENTOS', g='e', ov=[sel('INDICIOS', G.AM)])],
    31: [Gx(lambda u: G.siete_contra_30(G.fondo_noche().copy(), 1, policias=2 + int(5 * G.ease(G.seg(u, 0.3, 0.8)))), ov=[chip(None, 'La custodia pasó de 2 a 7 policías', 'Ministro Oviedo (La Razón, Unitel)', y=880)])],
    32: [C('POLICIA_N')], 33: [C('PASILLO_HOSP', R=True, ov=[tit('7 CONTRA 30', size=130, color=G.AM)])],
    34: [C('PASILLO_HOSP', R=True, ov=[chip(None, 'Usaron a trabajadores de la clínica como escudo', 'Según la Fiscalía, citada por la prensa')])],
    35: [D3('E3_pasillo.mp4', ov=[sel('NO LLEGAN')])],
    36: [Gx(lambda u: G.siete_contra_30(G.fondo_noche().copy(), 1, retenidos=3), ov=[chip('3', 'policías retenidos en la huida, según la Fiscalía', 'Fiscalía departamental (Infobae) · el ministro lo negó', y=880)])],
    37: [C('TACTICO', R=True)],
    38: [C('PASILLO_HOSP', R=True, ov=[chip('2', 'heridos: personal de seguridad', 'Según la clínica (AFP)')])], 39: [C('PASILLO_HOSP', R=True)],
    40: [D3('E4_habitacion.mp4', ini=1.6, ov=[chip(None, 'Ningún muerto', 'Gobierno y clínica (AFP)')])],
    41: [C('POLICIA_N'), C('ARMAS', R=True)],
    42: [C('POLICIA_N', ov=[cita('Debo decir que esto ha ingresado a otro nivel.', 'Marco Antonio Oviedo, ministro de Gobierno')])],
    43: [C('PASILLO_HOSP', R=True, mov='out')], 44: [C('PASILLO_HOSP', R=True, mov='push')],
    45: [Gx(lambda u: G.mapa(u, MAPA_BO, MAPA_BO, rutas=[(['GOIÁS', 'SANTA CRUZ'], G.ROJO, 0.1, 0.8)], etiquetas=[('BRASIL', -53, -12, G.GR), ('BOLIVIA', -64.5, -13.5, G.GR)]))],
    46: [Gx(lambda u: G.red(u, ['CLÍNICA', 'ENGRI', 'MARSET'], [('CLÍNICA', 'ENGRI')], tapada=['ENGRI', 'MARSET'], nueva='MARSET'), ov=[chip(None, 'Engri: prófugo desde 2017 · Marset: «de los narcos más notorios de Sudamérica»', 'Policía Federal de Brasil · DEA', y=880)])],
    47: [Gx(lambda u: ficha_unica(u, 'ENGRI', 'Engri Junior de Almeida Maia · 38 años · brasileño', 'ACUSADO'))], 48: [Gx(lambda u: ficha_unica(1, 'ENGRI', 'Engri Junior de Almeida Maia · 38 años · brasileño', 'ACUSADO'))],
    49: [Gx(lambda u: ficha_unica(1, 'ENGRI', 'Engri Junior de Almeida Maia · 38 años · brasileño', 'ACUSADO'))],
    50: [C('DOCUMENTOS', g='e', ov=[tit('«EL PABLO ESCOBAR DE GOIÁS»', size=110)])], 51: [C('MOVIL', R=True, ov=[sel('APODO DE PRENSA', G.AM)])],
    52: [Gx(lambda u: G.mapa(u, MAPA_SA, (-50, -16, 14), pins=[('GOIÂNIA', G.AM)], etiquetas=[('BRASIL', -53, -10, G.GR)]))],
    53: [C('DOCUMENTOS', g='e', ov=[chip('2', 'órdenes de captura por tráfico internacional de drogas', 'Policía Federal de Brasil')])],
    54: [Gx(lambda u: G.linea_tiempo(G.fondo_expediente().copy(), u, [('2017', 'Fuga de la cárcel de\nAparecida de Goiânia'), ('2021', 'Entra en Bolivia'), ('OCT 2026', 'Capturado'), ('07 DIC', 'El asalto')], foco=0)), C('PRISION', g='e')],
    55: [Gx(lambda u: G.mapa(u, MAPA_BO, MAPA_BO, rutas=[(['GOIÁS', 'SANTA CRUZ'], G.AM, 0.1, 0.8)], pins=[('SANTA CRUZ', G.AM)]))],
    56: [C('DOCUMENTOS', g='e', ov=[tit('IDENTIDADES FALSAS', size=120)])],
    57: [Gx(lambda u: G.linea_tiempo(G.fondo_expediente().copy(), 1, [('2017', 'Fuga de la cárcel de\nAparecida de Goiânia'), ('2021', 'Entra en Bolivia'), ('OCT 2026', 'Capturado'), ('07 DIC', 'El asalto')], foco=1))],
    58: [Gx(lambda u: G.linea_tiempo(G.fondo_expediente().copy(), 1, [('2017', 'Fuga de la cárcel de\nAparecida de Goiânia'), ('2021', 'Entra en Bolivia'), ('OCT 2026', 'Capturado'), ('07 DIC', 'El asalto')], foco=2))],
    59: [C('PISTA', R=True)], 60: [C('HABITACION_HOSP', R=True, mov='punch')], 61: [C('HABITACION_HOSP', R=True)],
    62: [Gx(lambda u: G.mapa(u, MAPA_BO, (-63.2, -17.8, 8), pins=[('SANTA CRUZ', G.ROJO)], etiquetas=[('BAJO CUSTODIA', -63.2, -19.5, G.AM)]))],
    63: [Gx(lambda u: G.contador(G.fondo_expediente().copy(), u, 0, 40, 'ASESINATOS QUE LE ATRIBUYE EL MINISTRO', 'Marco Antonio Oviedo (AFP) · son acusaciones'))],
    64: [Gx(lambda u: G.sello(G.contador(G.fondo_expediente().copy(), 1, 0, 40, 'ASESINATOS QUE LE ATRIBUYE EL MINISTRO'), u, 'ACUSACIÓN'))],
    65: [C('POLICIA_N', file='POLICIA_N_340967.mp4')],
    'N1': [Gx(lambda u: G.red(u, ['ENGRI', '¿PARA QUIÉN?'], [('ENGRI', '¿PARA QUIÉN?')], tapada=['¿PARA QUIÉN?'], nueva='¿PARA QUIÉN?', titulo='PREGUNTA ABIERTA'))],
    72: [C('TACTICO', R=True, ov=[lambda i, u: G.capitulo(i, u, 2, 'EL ENSAYO')])], 73: [C('ESPOSAS', R=True)], 74: [C('MOVIL', R=True)],
    75: [Gx(galeria)], 76: [C('TACTICO', R=True)], 77: [C('TACTICO', R=True, ilus=True)],
    78: [C('PASILLO_HOSP', R=True, ov=[sel('PLANIFICADO', G.AM)])], 79: [C('PASILLO_HOSP', R=True)],
    80: [Gx(lambda u: tres_contadores(u, [(14, 'ARMAS LARGAS'), (11, 'VEHÍCULOS'), (19, 'CHALECOS')], 'Policía boliviana (Infobae, 11/12/2026)'))],
    81: [C('TACTICO', R=True, ov=[chip('3', 'miembros del PCC entre los detenidos', 'Según el comandante de la Policía boliviana')])], 82: [C('TACTICO', R=True, ov=[chip(None, 'Y un exmilitar brasileño')])],
    83: [C('POLICIA_N')], 84: [C('DOCUMENTOS', g='e', ov=[sel('EMERGENCIA')])],
    85: [Gx(lambda u: G.calendario(G.fondo_noche().copy(), u, '08', 'DICIEMBRE', '2026', 'MARTES'))],
    86: [C('AVION'), Gx(lambda u: G.mapa(u, MAPA_BO, MAPA_BO, rutas=[(['SANTA CRUZ', 'GOIÂNIA'], G.AM, 0.1, 0.8)], pins=[('GOIÂNIA', G.AM)]))],
    87: [C('PRISION', g='e')],
    88: [C('DOCUMENTOS', g='e', ov=[cita('Las estructuras que combatimos son más grandes de lo que inicialmente estaba previsto', 'Marco Antonio Oviedo, ministro de Gobierno')])],
    98: [Gx(lambda u: G.mapa(u, MAPA_BO, MAPA_SA, pins=[('SÃO PAULO', G.AM)]))],
    99: [C('PRISION', g='e', ov=[lambda i, u: G.capitulo(i, u, 3, 'NACIDA EN UNA CELDA')])],
    100: [Gx(lambda u: G.mapa(u, MAPA_SA, MAPA_SP, pins=[('SÃO PAULO', G.AM)], titulo='SÃO PAULO · 1992'))],
    101: [C('PRISION', g='e', R=True)], 102: [C('PRISION', g='e', R=True)],
    103: [Gx(lambda u: G.contador(Image.new('RGB', (W, H), (0, 0, 0)), u, 0, 111, 'PRESOS MUERTOS', 'Masacre de Carandiru · 2 de octubre de 1992', G.BL))],
    104: [Gx(lambda u: G.contador(Image.new('RGB', (W, H), (0, 0, 0)), 1, 0, 111, 'PRESOS MUERTOS', 'Masacre de Carandiru · 2 de octubre de 1992', G.BL))],
    105: [C('PRISION', g='e')],
    106: [Gx(lambda u: G.linea_tiempo(G.fondo_expediente().copy(), u, [('1992', 'Carandiru'), ('31/08/1993', 'Prisión de Taubaté')], foco=1)), C('FUTBOL', g='e', R=True)],
    107: [C('FUTBOL', g='e', R=True, ov=[tit('«COMANDO CAPITAL»', size=130)])], 108: [C('FUTBOL', g='e', R=True)],
    109: [Gx(sobre_exp(lambda i, u: G.titular(i, u, 'PRIMEIRO COMANDO\nDA CAPITAL', None, 300, G.BL, 150)))],
    110: [Gx(sobre_exp(lambda i, u: G.titular(i, u, 'PCC', None, 330, G.AM, 300)))],
    111: [Gx(sobre_exp(lambda i, u: G.titular(i, u, 'PAZ, JUSTICIA\nY LIBERTAD', 'Su lema', 300, G.BL, 140)))],
    112: [Gx(sobre_exp(G.abecedario))], 113: [Gx(sobre_exp(G.abecedario))], 114: [Gx(sobre_exp(lambda i, u: G.abecedario(i, 1)))],
    115: [C('DOCUMENTOS', g='e', ov=[tit('FUNCIONA COMO UNA EMPRESA', size=110)])], 116: [C('SAOPAULO')],
    117: [C('DOCUMENTOS', g='e', ov=[chip(None, 'Cuota mensual de los miembros')])], 118: [C('PRISION', g='e', ov=[chip(None, 'Abogados · familias de presos · envíos a las celdas')])],
    119: [Gx(sintonias)], 120: [Gx(sintonias)], 121: [Gx(sintonias)], 122: [Gx(sintonias)], 123: [Gx(lambda u: sintonias(1))],
    124: [C('DOCUMENTOS', g='e', ov=[sel('ESTATUTO', G.AM)])], 125: [C('DOCUMENTOS', g='e')], 126: [C('PRISION', g='e', R=True)],
    127: [C('DOCUMENTOS', g='e')], 128: [C('PRISION', g='e')],
    130: [Gx(lambda u: G.mapa(u, MAPA_SP, MAPA_SP, ola=[(-48.6 + 2.6 * math.cos(j * 2.4) * (j % 7) / 7, -22.2 + 1.2 * math.sin(j * 2.4) * (j % 5) / 5) for j in range(29)], titulo='2001 · 29 CÁRCELES A LA VEZ'), ov=[lambda i, u: G.capitulo(i, u, 4, 'MAYO DE 2006')])],
    131: [Gx(lambda u: ficha_unica(u, 'MARCOLA', 'Marcos Willians Herbas Camacho · al mando desde 2002', 'CONDENADO'))],
    132: [Gx(lambda u: ficha_unica(1, 'MARCOLA', 'Marcos Willians Herbas Camacho · al mando desde 2002', 'CONDENADO'))],
    133: [C('PRISION', g='e', R=True, ov=[chip(None, 'Condenas que suman más de 200 años')])],
    134: [Gx(lambda u: G.calendario(G.fondo_expediente().copy(), u, '11', 'MAYO', '2006', 'JUEVES'))],
    135: [C('AUTOBUS'), Gx(lambda u: G.mapa(u, MAPA_SP, MAPA_SP, rutas=[(['SÃO PAULO', 'P. VENCESLAU'], G.AM, 0.1, 0.7)], pins=[('P. VENCESLAU', G.AM)]), ov=[chip('765', 'presos trasladados a más de 600 km', 'CNN Brasil / Jovem Pan')])],
    136: [Gx(lambda u: G.mapa(1, MAPA_SP, MAPA_SP, rutas=[(['SÃO PAULO', 'P. VENCESLAU'], G.AM, 0, 0)], pins=[('P. VENCESLAU', G.AM)], titulo='LA CÚPULA DEL PCC'))],
    137: [Gx(lambda u: ficha_unica(1, 'MARCOLA', 'Trasladado el 11 de mayo de 2006', 'TRASLADADO'))],
    138: [C('MOVIL', R=True)], 139: [C('MOVIL', R=True, ov=[tit('«SALVE GERAL»', 'Una orden general', size=140)])], 140: [C('MOVIL', R=True)],
    141: [Gx(lambda u: G.mapa(u, MAPA_SP, MAPA_SP, ola=[(-48.6 + 3.0 * math.cos(j * 2.4) * ((j * 3) % 11) / 11, -22.2 + 1.5 * math.sin(j * 2.4) * ((j * 5) % 9) / 9) for j in range(74)]), ov=[chip('74', 'cárceles amotinadas en dos días', 'Prensa brasileña (CNN Brasil, Jovem Pan)')])],
    142: [Gx(lambda u: G.mapa(1, MAPA_SP, MAPA_SP), ov=[chip('+50 %', 'de los presos del estado estaban en esas cárceles', 'Prensa brasileña')])],
    143: [C('POLICIA_N')], 144: [C('POLICIA_N', ov=[chip(None, 'Comisarías')])], 145: [C('POLICIA_N', ov=[chip(None, 'Bases de policía')])], 146: [C('POLICIA_N', ov=[chip(None, 'Agentes fuera de servicio')])],
    147: [C('AUTOBUS', R=True, ov=[chip(None, 'Decenas de autobuses quemados')])],
    148: [C('SAOPAULO')], 149: [C('CALLE_VACIA'), C('ATASCO')], 150: [dict(C('ATASCO'), ns=True, ov=[tit('11 MILLONES DE PERSONAS', 'paralizadas por una orden que salió de una cárcel', size=120), lambda i, u: G.chip_dato(i, max(0.0, (u - 0.25) / 0.75), '564', 'muertos (civiles y agentes) en 10 días · mayo de 2006', 'Recuento del LAV-Uerj, 12-21/05/2006 (Exame, Agência Brasil)', y=860)])],
    151: [Gx(fondo_negro)],
    152: [Gx(lambda u: G.barra_division(Image.new('RGB', (W, H), (0, 0, 0)), u, 564, 59, 'agentes del Estado', 505, 'civiles', 'Recuento del LAV-Uerj, 12-21/05/2006 (Exame, Agência Brasil)'))],
    153: [Gx(lambda u: G.barra_division(Image.new('RGB', (W, H), (0, 0, 0)), 1, 564, 59, 'agentes del Estado', 505, 'civiles', 'Recuento del LAV-Uerj, 12-21/05/2006 (Exame, Agência Brasil)'))],
    154: [Gx(lambda u: G.barra_division(Image.new('RGB', (W, H), (0, 0, 0)), 1, 564, 59, 'agentes del Estado', 505, 'civiles', 'Recuento del LAV-Uerj, 12-21/05/2006 (Exame, Agência Brasil)'))],
    155: [Gx(lambda u: G.barra_division(Image.new('RGB', (W, H), (0, 0, 0)), 1, 564, 59, 'agentes del Estado', 505, 'civiles', 'No todas las causó el PCC'))],
    156: [C('DOCUMENTOS', g='e', ov=[chip('122', 'muertes con indicios de participación policial', 'Clínica de Derechos Humanos de Harvard y Justiça Global')])],
    157: [C('DOCUMENTOS', g='e', ov=[chip(None, 'La mayoría, sin culpable', 'Prensa brasileña (CNN Brasil, 2026)')])],
    158: [C('SAOPAULO'), C('PRISION', g='e')], 159: [C('POLICIA_N')],
    160: [C('PUERTO', ov=[lambda i, u: G.capitulo(i, u, 5, 'LA LLAVE DE BRASIL')])],
    161: [Gx(lambda u: G.rejilla(G.fondo_noche().copy(), u, 40, 60, '40.000 MIEMBROS', '60.000 COLABORADORES', 'The Economist, 2023 · cada silueta = 1.000'))],
    162: [Gx(lambda u: G.rejilla(G.fondo_noche().copy(), 1, 40, 60, '40.000 MIEMBROS', '60.000 COLABORADORES', 'The Economist, 2023 · cada silueta = 1.000'))],
    163: [Gx(lambda u: G.contador(G.fondo_expediente().copy(), u, 0, 4900, 'MILLONES DE REALES AL AÑO', 'Autoridades de São Paulo (UOL, 2023)'))],
    164: [Gx(lambda u: G.contador(G.fondo_expediente().copy(), u, 0, 870, 'MILLONES DE DÓLARES', 'Conversión aproximada'))],
    165: [C('COCA')], 166: [C('COCA')],
    167: [Gx(lambda u: G.mapa(u, MAPA_SA, MAPA_SA, etiquetas=[('BRASIL', -52, -10, G.BL)]))],
    168: [C('PUERTO')],
    169: [Gx(lambda u: G.mapa(u, MAPA_SA, MAPA_SA, etiquetas=[('BOLIVIA', -64.5, -16.5, G.AM), ('PERÚ', -75, -9.5, G.AM), ('COLOMBIA', -73.5, 4, G.AM), ('BRASIL', -52, -10, G.BL)]))],
    170: [Gx(lambda u: G.mapa(u, MAPA_SA, MAPA_BO, etiquetas=[('BOLIVIA', -64.5, -16.5, G.AM)]))],
    171: [C('PUERTO')],
    172: [C('PUERTO', ov=[cita('Ningún grupo, ni la Ndrangheta ni los clanes balcánicos, puede sacar cocaína de Brasil sin el PCC', 'Portavoz de Europol, citado por The Conversation')])],
    173: [C('PUERTO', ov=[chip(None, 'Ni la mafia calabresa')])], 174: [C('PUERTO')], 175: [C('PUERTO', ov=[sel('LA PUERTA DE SALIDA', G.AM)])],
    176: [Gx(lambda u: G.mapa(u, MAPA_SA, MAPA_BO), ov=[lambda i, u: G.capitulo(i, u, 6, 'POR QUÉ BOLIVIA')])],
    177: [Gx(lambda u: G.mapa(u, MAPA_BO, MAPA_BO, etiquetas=[('BOLIVIA', -64.5, -16.5, G.AM)]))],
    178: [Gx(lambda u: G.mapa(u, MAPA_BO, MAPA_BO, frontera=([(-69.5, -11), (-65.4, -9.8), (-61.5, -13.5), (-60.2, -15.1), (-58.2, -16.3), (-57.7, -19.0)], 0.1, 0.8), etiquetas=[('+3.000 KM DE FRONTERA', -60.5, -14.2, G.AM)])), C('SELVA')],
    179: [Gx(lambda u: G.mapa(u, MAPA_BO, (-61, -16.5, 14), etiquetas=[('BOLIVIA', -64.5, -16.5, G.AM), ('BRASIL', -56.5, -13.5, G.BL)]), ov=[chip(None, 'Droga a cambio de coches robados', 'Investigadores de crimen organizado (GI-TOC)')])],
    180: [C('PISTA')],
    'N3': [Gx(lambda u: G.oscurecer(G.red(1, ['CLÍNICA', 'ENGRI', 'ADE', 'PCC', 'MARSET'], list(G.ARISTAS)[:4], tapada=['ENGRI', 'ADE', 'MARSET']), 0.65), ov=[lambda i, u: G.con_logo(i, min(1, u * 3), 300), chip(None, 'Suscríbete: aquí contamos el mecanismo')])],
    'N4b': [C('HABITACION_HOSP', R=True, ov=[tit('¿RESCATARLO O CALLARLO?', size=110, color=G.AM)])],
    'N4': [Gx(lambda u: G.siete_contra_30(G.fondo_noche().copy(), 1, mirar='cama'), ov=[tit('¿RESCATARLO O CALLARLO?', 'Te leo en los comentarios', y=820, size=90, color=G.AM)])],
    'N2': [Gx(lambda u: G.red(u, ['ENGRI', 'PCC', 'ADE'], [('ENGRI', 'ADE')], nueva='ADE', titulo='LA PIEZA QUE FALTABA'), ov=[chip(None, 'Según el MP de Goiás: fundador de Amigos do Estado, aliada del PCC', 'Ministerio Público de Goiás (O Hoje, Mais Goiás)', y=880)])],
    67: [Gx(lambda u: G.red(u, ['ENGRI', 'ADE', 'PCC'], [('ENGRI', 'ADE'), ('ADE', 'PCC')], foco=['ADE'], titulo='MINISTERIO PÚBLICO DE GOIÁS'))],
    68: [Gx(lambda u: G.red(1, ['ENGRI', 'ADE', 'PCC'], [('ENGRI', 'ADE'), ('ADE', 'PCC')], foco=['PCC']))],
    69: [Gx(lambda u: G.red(u, ['ENGRI', 'ADE', 'PCC', 'MARSET'], [('ENGRI', 'ADE'), ('ADE', 'PCC'), ('ADE', 'MARSET')], nueva='MARSET', titulo='SEGÚN LA POLICÍA BOLIVIANA'))],
    70: [Gx(lambda u: G.red(1, ['ENGRI', 'ADE', 'PCC', 'MARSET'], [('ENGRI', 'ADE'), ('ADE', 'PCC'), ('ADE', 'MARSET')], foco=['MARSET']))],
    71: [Gx(lambda u: G.mapa(u, MAPA_BO, MAPA_SA, pins=[('SANTA CRUZ', G.ROJO)]))],
    181: [Gx(lambda u: G.red(1, ['CLÍNICA', 'ENGRI', 'ADE', 'PCC', 'MARSET'], list(G.ARISTAS)[:4], foco=['ADE']))],
    182: [Gx(lambda u: G.red(1, ['CLÍNICA', 'ENGRI', 'ADE', 'PCC', 'MARSET'], list(G.ARISTAS)[:4], foco=['ENGRI']))],
    183: [Gx(lambda u: G.sello(G.red(1, ['CLÍNICA', 'ENGRI', 'ADE', 'PCC', 'MARSET'], list(G.ARISTAS)[:4], foco=['ENGRI']), u, 'UNA PIEZA', G.AM))],
    184: [Gx(lambda u: G.mapa(u, MAPA_SA, MAPA_BO, pins=[('SANTA CRUZ', G.AM)]))],
    185: [Gx(lambda u: ficha_unica(u, 'MARSET', 'Sebastián Marset · narcotraficante uruguayo', 'ESCONDIDO EN BOLIVIA'))],
    186: [Gx(lambda u: G.calendario(G.fondo_noche().copy(), u, '13', 'MARZO', '2026', 'CAPTURADO'))],
    187: [Gx(lambda u: G.mapa(u, MAPA_BO, (-63.2, -17.8, 8), pins=[('SANTA CRUZ', G.ROJO)]))], 188: [Gx(lambda u: G.mapa(1, MAPA_BO, (-63.2, -17.8, 8), pins=[('SANTA CRUZ', G.ROJO)], titulo='LA MISMA CIUDAD'))],
    189: [C('AVION'), Gx(lambda u: G.mapa(u, (-65, 8, 70), (-65, 8, 70), rutas=[(['SANTA CRUZ', 'VIRGINIA'], G.AM, 0.05, 0.6)], pins=[('VIRGINIA', G.AM)]), ov=[chip(None, 'Llevado a EE. UU., acusado de blanqueo', 'DEA y Fiscalía federal (EDVA)')])],
    190: [Gx(lambda u: G.calendario(G.fondo_noche().copy(), u, '07', 'DICIEMBRE', '2026', 'EL ASALTO')), C('PASILLO_HOSP', R=True)],
    191: [Gx(lambda u: G.mapa(u, (-45, -15, 40), (-20, 15, 80)), ov=[lambda i, u: G.capitulo(i, u, 7, 'DESTINO: EUROPA')])],
    192: [Gx(lambda u: G.mapa(u, (-20, 15, 80), (-20, 15, 80), pins=[('SANTOS', G.AM)], etiquetas=[('BRASIL', -52, -10, G.GR), ('EUROPA', 12, 50, G.GR), ('OCÉANO ATLÁNTICO', -32, 12, G.GR), ('ÁFRICA', 18, 8, G.GR)]))],
    193: [C('PUERTO', ov=[chip(None, 'Puerto de Santos (São Paulo)')])],
    194: [Gx(lambda u: G.mapa(u, (-20, 15, 80), (-20, 15, 80), rutas=[(['SANTOS', 'AMBERES'], G.AM, 0.05, 0.7)], pins=[('SANTOS', G.AM), ('AMBERES', G.AM)], etiquetas=[('PUERTO DE SANTOS', -44.5, -27.5, G.AM), ('OCÉANO ATLÁNTICO', -32, 12, G.GR), ('EUROPA', 12, 50, G.GR)]), ov=[chip(None, 'Uno de los principales puntos de salida hacia la UE', 'Europol')])],
    195: [Gx(lambda u: G.mapa(u, (-20, 15, 80), (0, 45, 28), rutas=[(['SANTOS', 'AMBERES'], G.AM, 0, 0)], pins=[('AMBERES', G.AM)], etiquetas=[('PUERTO DE AMBERES (BÉLGICA)', 4.4, 49.6, G.AM)]))],
    196: [Gx(lambda u: G.mapa(u, (0, 45, 28), (-20, 15, 80), rutas=[(['SANTOS', 'AMBERES'], (120, 120, 120), 0, 0)], etiquetas=[('BRASIL', -52, -10, G.GR), ('EUROPA', 12, 50, G.GR), ('OCÉANO ATLÁNTICO', -32, 12, G.GR), ('ÁFRICA', 18, 8, G.GR)]))],
    197: [Gx(lambda u: G.mapa(u, (-20, 15, 80), (-15, 30, 50), rutas=[(['SANTOS', 'LISBOA'], G.ROJO, 0.05, 0.5), (['SANTOS', 'ESPAÑA'], G.ROJO, 0.4, 0.9)], pins=[('LISBOA', G.ROJO), ('ESPAÑA', G.ROJO), ('SANTOS', G.AM)], etiquetas=[('OCÉANO ATLÁNTICO', -30, 38, G.GR)]), ov=[chip(None, 'Rutas desplazadas hacia Portugal y España', 'InSight Crime')])],
    198: [C('LISBOA', ov=[chip(None, 'Decenas de miembros del PCC identificados en Portugal', 'Fiscales brasileños (prensa portuguesa)')])],
    199: [Gx(lambda u: G.balanza(G.fondo_expediente().copy(), u, 'TRÁFICO ✖', 'DINERO ✔', 'Policía antidroga portuguesa, según la prensa'))], 200: [Gx(lambda u: G.balanza(G.fondo_expediente().copy(), 1, 'TRÁFICO ✖', 'DINERO ✔', 'Policía antidroga portuguesa, según la prensa'))],
    201: [Gx(lambda u: G.mapa(u, (0, 45, 28), (0, 45, 28), ola=[(-8 + j * 3.1 % 30, 38 + (j * 7) % 15) for j in range(9)]), ov=[chip(None, 'Intenta montar células en varios países europeos', 'Europol, informe 2026 (Observador) · ubicaciones ilustrativas')])],
    202: [C('PRISION', g='e'), Gx(lambda u: G.mapa(u, (-46.6, -23.5, 10), (-20, 15, 80)))],
    89: [Gx(lambda u: G.calendario(G.fondo_noche().copy(), u, '09', 'DICIEMBRE', '2026', 'DOS DÍAS DESPUÉS'))],
    90: [Gx(sobre_noche(lambda i, u: G.sello(G.titular(i, 1, '¿RESCATE?', None, 300, G.BL, 200), G.seg(u, 0.35, 1), '¿ELIMINARLE?', G.ROJO, W // 2, 640)), ov=[chip(None, 'Hipótesis del Gobierno boliviano', 'Ministro Oviedo, 09/12/2026 (La Razón, Unitel)')])],
    91: [C('HABITACION_HOSP', R=True)], 92: [C('HABITACION_HOSP', R=True)],
    93: [Gx(lambda u: G.red(1, ['CLÍNICA', 'ENGRI', 'ADE', 'PCC', 'MARSET'], list(G.ARISTAS)[:4], foco=['ENGRI'], titulo='NOMBRES · RUTAS · QUIÉN PAGA'), ov=[chip(None, 'Según la policía boliviana: su grupo daba seguridad a cargamentos', 'Comandante de la Policía (Infobae, 21/12/2026)', y=880)])],
    94: [C('DOCUMENTOS', g='e', R=True)],
    95: [D3('E4_habitacion.mp4', ini=1.2, ov=[sel('HIPÓTESIS', G.AM)])], 96: [C('HABITACION_HOSP', R=True, ov=[sel('NO PROBADA')])],
    97: [Gx(lambda u: G.siete_contra_30(G.fondo_noche().copy(), 1, mirar='cama'), ov=[chip('10/12', 'La Policía halla una silla de ruedas en una vagoneta: el plan era sacarlo en ella', 'Cmdte. Álvarez (Correo del Sur)', y=880)])],
    203: [D3('E3_pasillo.mp4', ini=0.6)], 204: [D3('E1_clinica.mp4', ini=1.6, ov=[tit('¿QUIÉN MANDA A 30 HOMBRES?', size=110)])],
    205: [Gx(lambda u: G.red(u, ['CLÍNICA', 'ENGRI', 'ADE', 'PCC', 'MARSET'], list(G.ARISTAS)[:4]))],
    206: [Gx(lambda u: G.red(1, ['CLÍNICA', 'ENGRI', 'ADE', 'PCC', 'MARSET'], list(G.ARISTAS)[:4], titulo='LA LÓGICA DE UNA RED'))],
    207: [Gx(lambda u: G.mapa(u, MAPA_SA, (-56, -16.5, 26), pins=[('GOIÂNIA', G.AM), ('SANTA CRUZ', G.ROJO)], etiquetas=[('GOIÁS (BRASIL)', -49.6, -13.6, G.AM), ('BOLIVIA', -64.5, -13.5, G.GR)]), ov=[chip(None, 'Amigos do Estado: facción de Goiás (Brasil)', 'Aliada del PCC y de la red de Marset, según las autoridades')])],
    208: [C('PUERTO', ov=[sel('RUTAS · CONTACTOS · SEGURIDAD', G.AM)])],
    209: [Gx(lambda u: G.sello(G.red(1, ['CLÍNICA', 'ENGRI', 'ADE', 'PCC', 'MARSET'], list(G.ARISTAS)[:4], foco=['ENGRI']), u, 'RECUPERAR', G.AM))],
    210: [Gx(lambda u: G.sello(G.red(1, ['CLÍNICA', 'ENGRI', 'ADE', 'PCC', 'MARSET'], list(G.ARISTAS)[:4], foco=['ENGRI']), u, '¿O CALLAR? · HIPÓTESIS', G.ROJO)), C('HABITACION_HOSP', R=True)],
    211: [Gx(lambda u: G.linea_tiempo(G.fondo_expediente().copy(), u, [('1993', 'Nace en una celda'), ('2006', 'Para São Paulo'), ('2026', 'Asalto en Bolivia')], foco=2))],
    212: [C('MOVIL', R=True, ov=[tit('LA CÁRCEL COMO OFICINA', size=110)])],
    213: [C('PRISION', g='e', ov=[sel('PRESO EN BRASIL', G.AM)])],
    214: [Gx(lambda u: G.siete_contra_30(G.fondo_noche().copy(), 1), ov=[chip('23', 'capturados de los más de 30', 'Comandante de la Policía boliviana (Infobae, 21/12/2026)', y=880)])],
    215: [C('PRISION', g='e', ov=[chip('8', 'en prisión preventiva, a la espera de juicio', 'Fiscalía de Santa Cruz (Infobae)')])],
    216: [D3('E3_pasillo.mp4', ini=1.4)], 217: [C('PUERTO', ov=[tit('EL NEGOCIO, NO.', size=140, color=G.AM)])],
    218: [C('POLICIA_N', ov=[tit('7 CONTRA 30', size=130, color=G.AM)])], 219: [Gx(lambda u: G.siete_contra_30(G.fondo_noche().copy(), 1, fade=u * 0.8))],
    220: [Gx(lambda u: G.mapa(u, (-15, 30, 50), (-3.7, 40.4, 14), etiquetas=[('?', -3.7, 40.4, G.ROJO)]))],
    221: [Gx(lambda u: G.mapa(1, (-15, 30, 50), (-3.7, 40.4, 14), etiquetas=[('?', -3.7, 40.4, G.ROJO)]), ov=[tit('TE LEO EN LOS COMENTARIOS', size=90, y=780, color=G.AM)])],
    222: [C('PUERTO', mov='out')],
}
CAPS = {27, 72, 99, 130, 160, 176, 191}   # stinger del logo al principio de cada capítulo (0,7 s)


# ------------------------------------------------------------------ segmentos
def segmentos():
    sg = []
    for k, x in enumerate(R3):
        a = 0.0 if k == 0 else x['t'] - 0.08
        b = (R3[k + 1]['t'] - 0.08) if k + 1 < len(R3) else VOZ_FIN
        sg.append(dict(k=k, o=x['origen'], a=a, b=b))
    return sg


def planos_de(o, n):
    """Lista de (spec, n_frames). Si la frase dura > 4,6 s y solo tiene un plano, se parte en dos (el segundo también motivado)."""
    specs = PLAN.get(o) or [C('PASILLO_HOSP', R=True)]
    if len(specs) == 1 and n > 4.6 * FPS and not specs[0].get('ns'):
        s = specs[0]; s2 = dict(s); s2['ov'] = [] if s['t'] == 'c' else s['ov']; s2['sub'] = 1
        specs = [s, s2] if s['t'] == 'c' else [s]
    fijos = sum(min(s.get('nf') or 0, n) for s in specs); libres = [s for s in specs if not s.get('nf')]
    m = len(libres); out = []; rest = n - fijos; quedan = rest; i = 0
    for s in specs:
        if s.get('nf'): out.append((s, min(s['nf'], n))); continue
        i += 1; nj = quedan if i == m else rest // m; out.append((s, nj)); quedan -= nj
    return out


def render_fila(k):
    sg = segmentos()[k]; o = sg['o']; n = max(1, round((sg['b'] - sg['a']) * FPS)); out = os.path.join(FIL, f'r_{k:03d}.mp4')
    if os.path.exists(out) and os.path.getsize(out) > 1000: return out
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out + '.tmp.mp4'], stdin=subprocess.PIPE)
    k_frame = 0; logo_n = int(1.5 * FPS) if o == 'N4b' else 0
    for j, (s, nj) in enumerate(planos_de(o, n)):
        if s['t'] == 'c':
            f = s.get('file') or elegir(s['cat'], k, j)
            src = frames_clip(f, nj, zlib.crc32(f'{k}{j}'.encode()), s['mov']) if f else (np.zeros((H, W, 3), np.uint8) for _ in range(nj))
        elif s['t'] == '3d':
            src = frames_3d(s['file'], nj, s.get('ini', 0.0))
        for q in range(nj):
            u = q / max(1, nj - 1)
            img = grade(next(src), s['g']) if s['t'] == 'c' else (Image.fromarray(next(src)) if s['t'] == '3d' else empuje(s['fn'](u), o, u))
            if img.size != (W, H): img = img.resize((W, H))
            stg = o in CAPS and k_frame < int(0.7 * FPS)
            if not stg:
                for ov in s['ov']: img = ov(img, u)
            if s['t'] == 'c' or s.get('R') or s.get('ilus'): img = G.recreacion(img)   # todo el material de archivo, rótulo fijo y legible
            # stinger del logo al empezar capítulo y tarjeta del logo tras la apuesta
            if stg: img = G.con_logo(img, min(1, k_frame / 6), 360)
            if logo_n and k_frame >= n - logo_n: img = G.con_logo(img, min(1, (k_frame - (n - logo_n)) / 8), 520)
            if o == 60 and j == 0 and q < 2: img = Image.new('RGB', (W, H), (255, 245, 230))   # fogonazo de 2 fotogramas, sin sangre
            a_ = np.asarray(img.convert('RGB'))
            if s['t'] != '3d': a_ = (a_.astype(np.float32) * mascara_vineta()).astype(np.uint8)   # el 3D ya trae su viñeta
            enc.stdin.write(a_.tobytes()); k_frame += 1
    enc.stdin.close(); enc.wait(); os.replace(out + '.tmp.mp4', out)
    return out


def render_final():
    out = os.path.join(FIL, 'r_final.mp4')
    if os.path.exists(out): return out
    f = elegir('PUERTO', 999) or elegir('PASILLO_HOSP', 999); n = int(FINAL_DUR * FPS)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for q, fr in enumerate(frames_clip(f, n, 7, 'push')):
        img = G.pantalla_final(grade(fr, 'n'), q / n)
        enc.stdin.write(img.tobytes())
    enc.stdin.close(); enc.wait(); return out


def filas(rango=None):
    ks = list(range(len(R3)))
    if rango: ks = [k for k in ks if rango[0] <= k <= rango[1]]
    asignar()
    with Pool(3) as p:
        for r in p.imap_unordered(render_fila, ks): print(os.path.basename(r), flush=True)
    if not rango: render_final()


def hoja():
    """Hoja de contactos: un fotograma cada 3 s del vídeo montado (o de las filas)."""
    lst = [os.path.join(FIL, f'r_{k:03d}.mp4') for k in range(len(R3)) if os.path.exists(os.path.join(FIL, f'r_{k:03d}.mp4'))]
    open(os.path.join(FIL, 'lista_hoja.txt'), 'w').write(''.join(f"file '{p}'\n" for p in lst))
    crudo = os.path.join(FIL, 'crudo_hoja.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(FIL, 'lista_hoja.txt'), '-c', 'copy', crudo], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', crudo, '-vf', 'fps=1/3,scale=320:-1,tile=6x6', os.path.join(SAL, 'hoja_%02d.jpg')], check=True)
    print('hojas en', SAL)


def curar():
    """Hojas de contacto por categoría: 3 fotogramas por clip (inicio, mitad, final) para revisar marcas e insignias."""
    out = os.path.join(SAL, 'curacion'); os.makedirs(out, exist_ok=True)
    for cat, lst in sorted(pools().items()):
        filas_ = []
        for f in lst:
            d = dur_clip(f); ims = []
            for t in (0.5, d / 2, max(0.5, d - 1)):
                b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', os.path.join(CL, f), '-frames:v', '1', '-vf', 'scale=320:180', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
                ims.append(Image.frombytes('RGB', (320, 180), b) if len(b) == 320 * 180 * 3 else Image.new('RGB', (320, 180)))
            row = Image.new('RGB', (960 + 300, 180), (0, 0, 0)); [row.paste(im, (i * 320, 0)) for i, im in enumerate(ims)]
            ImageDraw.Draw(row).text((970, 70), f, fill=(255, 255, 0)); filas_.append(row)
        sheet = Image.new('RGB', (1260, 180 * len(filas_))); [sheet.paste(r, (0, i * 180)) for i, r in enumerate(filas_)]
        sheet.save(os.path.join(out, f'{cat}.jpg'), quality=80)
    print('curación en', out)


def srt():
    def ts(t):
        t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
        return f"{h:02d}:{m:02d}:{int(s):02d},{min(999, int(round((s - int(s)) * 1000))):03d}"
    def partir(tx):
        if len(tx) <= 42: return tx
        ws = tx.split(); best = None
        for i in range(1, len(ws)):
            a, b = ' '.join(ws[:i]), ' '.join(ws[i:])
            if best is None or max(len(a), len(b)) < best[0]: best = (max(len(a), len(b)), a + '\n' + b)
        return best[1]
    bloques = []
    for x in R3:
        ws = x['voz'].split(); trozos = []; cur = []
        for w_ in ws:
            cur.append(w_)
            if len(' '.join(cur)) > 70: trozos.append(cur[:-1]); cur = [w_]
        trozos.append(cur); tot = sum(len(' '.join(c)) for c in trozos if c); t = x['t']
        for c in trozos:
            if not c: continue
            d = x['d'] * len(' '.join(c)) / max(1, tot); bloques.append((t, t + d, partir(' '.join(c)))); t += d
    out = os.path.join(VID, 'SUBTITULOS_v6.srt')
    with open(out, 'w') as fh:
        for i, (a, b, tx) in enumerate(bloques):
            fh.write(f"{i + 1}\n{ts(a)} --> {ts(b + 0.15)}\n{tx}\n\n")
    print(out, len(bloques), 'bloques')


# ------------------------------------------------------------------ audio y final
def audio():
    sys.path.insert(0, HERR)
    import audio as A, sfx_banco as SB, wave, csv
    sys.argv = [sys.argv[0]]
    import fase4 as F4
    def sec_ext(orig):
        def sec(m, n, t0):
            if m == 'tension_b': return A.dron(n, t0, 0.9) + A.pad(n, t0, 0.7, oct=-1) + A.pulsos(n, t0, 96, 0.9, oct=0) + A.ticks(n, t0, 96, 0.6, 4) + A.pizz(n, t0, 96, 0.5)
            if m == 'tension_c': return A.dron(n, t0) + A.piano(n, t0, 0.8) + A.latido(n, t0, 88, 0.7) + A.ostinato(n, t0, 88, 0.7, patron=(0, 3, 5, 3, 0, 7, 5, 3))
            if m == 'revelacion_b':
                y = A.dron(n, t0, 1.2) + A.metal(n, t0, 8.0, 1.0) + A.ostinato(n, t0, 100, 1.0, patron=(0, 0, 7, 5, 3, 5, 7, 10)) + A.latido(n, t0, 100, 0.8) + A.pad(n, t0, 1.1, oct=1)
                A.poner(y, 0, A.bombo(2.0, 62, 26, 0.9), 1.0); return y
            if m.endswith('_var'): return sec(m[:-4], n, t0) * 0.85 + A.ticks(n, t0, 90, 0.5, 2) + A.pizz(n, t0, 90, 0.35)
            return orig(m, n, t0)
        return sec
    A.seccion = sec_ext(A.seccion)
    R2 = json.load(open(os.path.join(VID, 'frases_tiempos.json')))
    t3 = {x['origen']: x['t'] for x in R3}
    def a_v3(t):   # tiempo v2 → v3, por la frase de origen que lo contiene
        o = max((i for i, x in enumerate(R2) if x['t'] <= t + 0.3), default=0)
        return t3.get(o, None) if o in t3 else None, o
    dur = VOZ_FIN + FINAL_DUR; SR = A.SR; N = int(dur * SR)
    res, usados, cortes, pl = F4.planificar()
    # música: temas por capítulo según el orden v3 (por frase de origen)
    temas = [(1, 'gancho'), (26, 'tension'), (43, 'revelacion'), (47, 'relato'), ('N1', 'tension_b'), (98, 'carcel'), (116, 'gancho_suave'),
             (130, 'revelacion_b'), (160, 'tension_c'), (176, 'gancho_suave_var'), ('N2', 'revelacion'), (191, 'tension'), (89, 'suave'), (203, 'final')]
    cues = [(max(0, t3[o] - 0.25), m) for o, m in temas]
    for o in (43, 217): cues.append((t3[o] - 0.8, 'silencio_corto')); cues.append((t3[o] + 0.05, [m for oo, m in sorted(temas, key=lambda z: t3[z[0]]) if t3[oo] <= t3[o]][-1]))
    cues.append((VOZ_FIN, 'final'))
    mus = A.componer_musica(dur, sorted(cues)) * 0.55
    fx = np.zeros((N, 2)); ev = []
    for t, n_, an in usados:
        o = max((i for i, x in enumerate(R2) if x['t'] <= t + 0.3), default=0)
        if o not in t3: continue
        tt = t3[o] + (t - R2[o]['t']); ev.append((tt, n_))
        snd = SB.sonido(n_); A.poner(fx, max(0, tt), snd * 0.5, 0.9, pan=((zlib.crc32(n_.encode()) % 5) - 2) * 0.08)
    # stinger de cada capítulo: SFX distinto cada vez
    for fam, o in zip(('glitch', 'impacto', 'succion', 'whoosh', 'braam', 'obturador', 'riser'), sorted(CAPS, key=lambda z: t3[z])):
        n_ = pl.elige(fam, t3[o])
        if n_: A.poner(fx, t3[o], SB.sonido(n_) * 0.5, 1.0); ev.append((t3[o], n_))
    # golpe seco en cada paso del tablero de la red (Operaciones, 28/12)
    for o in sorted((o for o in FOCO_RED if o in t3), key=lambda z: t3[z]):
        if any(abs(t3[o] - t) < 0.3 for t, _ in ev): continue
        n_ = pl.elige('impacto', t3[o])
        if n_: A.poner(fx, t3[o], SB.sonido(n_) * 0.55, 1.0); ev.append((t3[o], n_))
    fams0 = ['whoosh', 'impacto', 'glitch', 'succion', 'obturador', 'riser', 'clic', 'papel']
    for j, x in enumerate([x for x in R3 if x['t'] < 30][1:]):
        if any(abs(x['t'] - t) < 0.3 for t, _ in ev): continue
        n_ = pl.elige(fams0[j % len(fams0)], x['t'] - 0.05)
        if n_: A.poner(fx, max(0, x['t'] - 0.05), SB.sonido(n_) * 0.45, 0.9); ev.append((x['t'] - 0.05, n_))
    with open(os.path.join(AQUI, 'eventos_sfx_v3.csv'), 'w', newline='') as fh:
        w_ = csv.writer(fh); w_.writerow(['t_segundos', 'archivo', 'familia'])
        for t, n_ in sorted(ev): w_.writerow([f'{t:.2f}', n_[6:] if n_.startswith('BANCO/') else f'MONTAJE/SFX/{n_}.wav', '' if n_.startswith('BANCO/') else SB.familia_de(n_)])
    with wave.open(os.path.join(VID, 'AUDIO', 'voz_v6.wav')) as wf:
        vz = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768; vsr = wf.getframerate()
    if vsr != SR: vz = np.interp(np.arange(int(len(vz) * SR / vsr)) * vsr / SR, np.arange(len(vz)), vz)
    voz = np.zeros(N); voz[:min(N, len(vz))] = vz[:N]
    win = int(0.05 * SR); env = np.sqrt(np.convolve(voz ** 2, np.ones(win) / win, mode='same')); act = (env > 0.02).astype(np.float32)
    sub = act[::48]; sm = np.empty_like(sub); s = 0.0; r = SR / 48; a1 = math.exp(-1 / (0.06 * r)); a2 = math.exp(-1 / (0.4 * r))
    for j, v in enumerate(sub): s = (a1 * s + (1 - a1) * v) if v > s else (a2 * s + (1 - a2) * v); sm[j] = s
    sm = np.repeat(sm, 48)[:N]; sm = np.pad(sm, (0, max(0, N - len(sm))), mode='edge')
    g_mus = 10 ** (-10 * sm / 20); g_fx = 10 ** (-4 * sm / 20)
    mus = mus / max(1e-6, np.abs(mus).max()) * 0.55; fx = fx / max(1e-6, np.abs(fx).max()) * 0.6
    mix = mus * g_mus[:, None] * 1.1 + fx * g_fx[:, None] * 0.75 + np.stack([voz, voz], -1)
    mix = mix / max(1e-6, np.abs(mix).max()) * 0.89
    A.guardar(os.path.join(SAL, 'mezcla.wav'), mix)
    au = subprocess.run([sys.executable, os.path.abspath(os.path.join(VID, '../../../../ESTUDIO/scripts/auditoria_sfx.py')), os.path.join(AQUI, 'eventos_sfx_v3.csv')], capture_output=True, text=True)
    print('mezcla', round(dur, 1), 's · SFX', len(ev), '· auditoría', au.returncode, au.stdout.strip().splitlines()[-1:])


def final(nombre='pcc_bolivia_v11.mp4'):
    lst = os.path.join(FIL, 'lista.txt')
    open(lst, 'w').write(''.join(f"file '{os.path.join(FIL, f'r_{k:03d}.mp4')}'\n" for k in range(len(R3))) + f"file '{os.path.join(FIL, 'r_final.mp4')}'\n")
    crudo = os.path.join(FIL, 'crudo.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', crudo], check=True)
    pre = os.path.join(FIL, 'pre.mp4')
    # el 3D ya trae su grano: el del máster se salta esos tramos (evita el doble grano)
    tramos = []; f0 = 0
    for sg in segmentos():
        n = max(1, round((sg['b'] - sg['a']) * FPS)); g = f0
        for s_, nj in planos_de(sg['o'], n):
            if s_['t'] == '3d': tramos.append((g / FPS, (g + nj) / FPS))
            g += nj
        f0 += n
    sin3d = ('noise=alls=6:allf=t+u:enable=' + "'not(" + '+'.join(f'between(t,{a:.3f},{b:.3f})' for a, b in tramos) + ")'") if tramos else 'noise=alls=6:allf=t+u'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', crudo, '-i', os.path.join(SAL, 'mezcla.wav'),
                    '-vf', sin3d,
                    '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', '-ar', '48000', '-shortest', pre], check=True)
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', pre, '-vn', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    js = json.loads(m[m.rindex('{'):m.rindex('}') + 1])
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,"
          "alimiter=limit=0.70:level=false:attack=0.5:release=50")
    sal = os.path.join(SAL, nombre)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-map', '0:v', '-map', '0:a', '-c:v', 'copy', '-af', af, '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', sal], check=True)
    os.remove(pre); os.remove(crudo)
    m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', sal, '-vn', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j2 = json.loads(m2[m2.rindex('{'):m2.rindex('}') + 1]); print(sal, 'LUFS', j2['input_i'], 'TP', j2['input_tp'])


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'filas': filas((int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else None)
    elif c == 'hoja': hoja()
    elif c == 'curar': curar()
    elif c == 'audio': audio()
    elif c == 'final': final()
    elif c == 'srt': srt()
