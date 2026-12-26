"""MOTOR 2.0 · LARGO ENTERO (D-ESTUDIO-043) · Archivos Sagrados · 0 créditos.
Reconstruye un largo ya producido a partir de su línea de tiempo T (render.py), con la MISMA voz:
- cada bloque en movimiento; subplanos de 4-6 s con encuadres distintos (zoom, travelling);
- tarjetas -> tipografía cinética sobre fondo en movimiento (cifras que cuentan, líneas de tiempo que se dibujan, columnas que entran);
- entrada/salida de cada bloque con zoom-a-través o barrido (transición motivada, con whoosh en la mezcla);
- preguntas-gancho -> golpe en el templo 3D (rehook visual);
- subtítulo cinético palabra a palabra; LUT del canal en el acabado.
uso: python3 motor_largo.py PROYECTO idx0 idx1   (renderiza los segmentos [idx0, idx1) a segs/)
"""
import sys, os, json, ast, math, subprocess, re
sys.path.insert(0, '/tmp/claude-0/s/239389360154/scratchpad/motor2')
from fx import *
S = '/tmp/claude-0/s/239389360154/scratchpad'
P = sys.argv[1]; B = f'{S}/{P}'; OUT = f'{S}/m2l/{P}'; os.makedirs(f'{OUT}/segs', exist_ok=True)
src = open(f'{B}/render.py').read()
VAL = {}
for n in ast.parse(src).body:
    if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') in ('T', 'DUR'):
        VAL[n.targets[0].id] = ast.literal_eval(n.value)
T, DUR = VAL['T'], VAL['DUR']
CFG = json.load(open(f'{OUT}/cfg.json'))      # rehooks (idx -> carpeta 3D), etc.
REH = {int(k): v for k, v in CFG.get('rehook', {}).items()}
V3 = CFG.get('v3', False)
KEEP = set(CFG.get('keep_clips', []))
LIBS = [f'{OUT}/lib_{k}' for k in range(8) if os.path.isdir(f'{OUT}/lib_{k}')]
MAPS = {int(k): v for k, v in CFG.get('maps', {}).items()}
_MAPOBJ = {}
def map_obj(cfgm):
    key = json.dumps(cfgm, sort_keys=True)
    if key not in _MAPOBJ:
        _MAPOBJ[key] = OldMap('/tmp/claude-0/s/239389360154/scratchpad/motor2/data/land50.geojson', bbox=tuple(cfgm['bbox']),
                              places=[tuple(x) for x in cfgm['places']], route=[tuple(x) for x in cfgm['route']])
    return _MAPOBJ[key]
def lib_frame(i, si, k_abs):
    L = LIBS[(i * 3 + si) % len(LIBS)]; n = 450
    fi = (i * 97 + si * 41 + k_abs) % n
    if (i + si) % 2: fi = n - 1 - fi       # recorrido inverso para variar
    return Image.open(f'{L}/f{fi:04d}.jpg').convert('RGB')
# palabras (subtítulo cinético)
WORDS = []
wt = open(f'{S}/m2l/words_{P}.txt').read().split()
for i in range(0, len(wt) - 1, 2):
    try:
        a, b = wt[i].split('-'); WORDS.append((float(a), float(b), wt[i + 1]))
    except Exception:
        pass
import re as _re
_IPA=_re.compile(r"[/ˈˌɒəʃʒθðŋɪʊɛæɑɔʌɜɹɾʔː]")
if any(_IPA.search(w[2]) for w in WORDS): raise SystemExit('PARADO: subtítulo con alfabeto fonético o barra')

KEY = tuple(CFG.get('keywords', []))

def is_num(s):
    return re.fullmatch(r'[\d\.\s–\-·≈]+', s.strip()) is not None and any(c.isdigit() for c in s)

def countup(s, p):
    """'1260–1390' -> cuenta hacia el valor final en 0,8 s"""
    if p >= 1: return s
    def rep(m):
        v = int(m.group(0).replace('.', ''))
        return str(int(v - (v * 0.15 if v > 999 else v) * (1 - eout(p)))) if len(m.group(0)) < 5 else m.group(0)
    return re.sub(r'\d[\d\.]*', rep, s)

LD = LightDust(seed=11, n=160)
from PIL import ImageChops
_RAYS = None; _VIG = None; _BANDS = {}
def rays_img(level):
    global _RAYS
    if _RAYS is None:
        base = (np.clip(LD.rays, 0, 1)[..., None] * LD.col * 255)
        _RAYS = [Image.fromarray((base * (k / 10)).astype(np.uint8)) for k in range(11)]
    return _RAYS[max(0, min(10, int(round(level * 10))))]
def ld_fast(im, t, amt=0.3, dust=1.0):
    sh = int(60 + 50 * math.sin(t * 0.35)); k = amt * (0.8 + 0.2 * math.sin(t * 1.3))
    R = rays_img(k * 2.2).crop((sh, 0, sh + W, H)); im = ImageChops.screen(im, R)
    if dust > 0:
        lw, lh = W // 2, H // 2; L = Image.new('L', (lw, lh), 0); d = ImageDraw.Draw(L)
        xs = ((LD.px + LD.vx * t) % 1) * lw; ys = ((LD.py + LD.vy * t) % 1) * lh; tw = 0.55 + 0.45 * np.sin(LD.ph + t * 2.2)
        for x, y, s_, w_ in zip(xs, ys, LD.sz, tw):
            v = int(230 * w_ * dust); d.ellipse((x - s_ / 2, y - s_ / 2, x + s_ / 2, y + s_ / 2), fill=v)
        L = L.resize((W, H), Image.BILINEAR); im = ImageChops.screen(im, Image.merge('RGB', [L, L.point(lambda v: int(v * 0.93)), L.point(lambda v: int(v * 0.8))]))
    return im
def vig_img(im):
    global _VIG
    if _VIG is None:
        _VIG = Image.fromarray((np.clip(vignette_arr()[..., 0], 0, 1) * 255).astype(np.uint8)).convert('RGB')
    return ImageChops.multiply(im, _VIG)
def band(y0, y1, alpha):
    key = (int(y0), int(y1))
    if key not in _BANDS:
        m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rectangle((0, y0, W, y1), fill=255); _BANDS[key] = m.filter(ImageFilter.GaussianBlur(30))
    a = _BANDS[key].point(lambda v: int(v * alpha))
    lay = Image.new('RGBA', (W, H), (10, 7, 4, 0)); lay.putalpha(a); return lay
_clips = {}
def clip_frames(name):
    if name not in _clips:
        f = f'{B}/broll/{name}.mp4'
        L = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
        _clips[name] = (f, L)
    return _clips[name]

def read_clip(name, start, dur):
    f, L = clip_frames(name)
    start = start % max(0.1, L - dur - 0.1) if L > dur + 0.2 else 0
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{start:.2f}', '-stream_loop', '-1', '-i', f, '-t', str(dur + 0.2), '-vf',
           f'scale=2304:1296:force_original_aspect_ratio=increase,crop=2304:1296,fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.uint8).reshape(-1, 1296, 2304, 3)

MOVES = [((1.0, 1.10), (0.5, 0.5), (0.5, 0.5)), ((1.12, 1.0), (0.45, 0.5), (0.55, 0.5)), ((1.06, 1.16), (0.6, 0.45), (0.45, 0.55)),
         ((1.15, 1.05), (0.4, 0.55), (0.6, 0.45)), ((1.02, 1.12), (0.55, 0.6), (0.5, 0.4))]

def view(arr_or_im, z, cx, cy):
    im = arr_or_im if isinstance(arr_or_im, Image.Image) else Image.fromarray(arr_or_im)
    BW, BH = im.size; cw, ch = BW / z / 1.2, BH / z / 1.2
    x0 = clamp(cx * BW - cw / 2, 0, BW - cw); y0 = clamp(cy * BH - ch / 2, 0, BH - ch)
    return im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))

def subshots(d):
    n = max(1, int(round(d / 5.0)))
    return [(d * i / n, d * (i + 1) / n) for i in range(n)]

def lower(im, ov, p):
    if not ov or not ov.get('lower'): return im
    a, b = ov['lower']; d = ImageDraw.Draw(im); x = 80 - int(60 * (1 - eout(p / 0.4))); al = int(255 * eout(p / 0.4))
    f1 = font(FT, 46); f2 = font(FS, 40, False)
    w = max(d.textlength(a, font=f1), d.textlength(b, font=f2)) + 70
    band = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(band).rectangle((x - 30, H - 250, x + w, H - 120), fill=NEGRO + (int(200 * eout(p / 0.4)),))
    im.alpha_composite(band); d = ImageDraw.Draw(im)
    d.rectangle((x - 30, H - 250, x - 22, H - 120), fill=ORO + (al,))
    d.text((x, H - 240), a, font=f1, fill=PERG + (al,)); d.text((x, H - 180), b, font=f2, fill=AMBAR + (al,))
    return im

def subs(im, t):
    cur = [w for w in WORDS if w[0] <= t < w[1] + 0.2]
    if not cur: return im
    s, e, w = cur[-1]; p = eout((t - s) / 0.12); col = AMBAR if any(k in w.lower() for k in KEY) else PERG
    f = font(FT, int(58 * (0.88 + 0.12 * p))); d = ImageDraw.Draw(im); tw = d.textlength(w.upper(), font=f)
    band = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(band).rounded_rectangle(((W - tw) / 2 - 30, H - 100, (W + tw) / 2 + 30, H - 28), 14, fill=(10, 7, 4, 150))
    im.alpha_composite(band); d = ImageDraw.Draw(im)
    d.text(((W - tw) / 2 + 3, H - 94 + 3), w.upper(), font=f, fill=(0, 0, 0, 200)); d.text(((W - tw) / 2, H - 94), w.upper(), font=f, fill=col + (255,))
    return im

def card_text(im, c, p, label):
    lines = c.get('lines', []); size = int(c.get('size', 120) * 1.0); sub = c.get('sub')
    d = ImageDraw.Draw(im); f = font(FT, size); a = eout(p / 0.5)
    hh = len(lines) * (size + 24) + (80 if sub else 0); y0 = (H - hh) // 2 - 20
    im.alpha_composite(band(y0 - 50, y0 + hh + 40, 0.67 * a)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        pl = clamp((p - 0.12 * i) / 0.8)
        txt = countup(ln, pl) if is_num(ln) else ln
        track = lerp(28, 4, eout(pl / 0.9)) if not is_num(ln) else 4
        ws = [d.textlength(ch, font=f) for ch in txt]; tw = sum(ws) + track * (len(txt) - 1); x = (W - tw) / 2; y = y0 + i * (size + 24)
        sc = lerp(1.25, 1.0, eout(pl / 0.35))
        al = int(255 * eout(pl / 0.3))
        for ch, w_ in zip(txt, ws):
            d.text((x + 3, y + 4), ch, font=f, fill=(0, 0, 0, int(160 * al / 255))); d.text((x, y), ch, font=f, fill=PERG + (al,)); x += w_ + track
    if sub:
        sa = int(255 * eout((p - 0.5) / 0.5)); fs = font(FS, 48)
        for j, sl in enumerate(sub if isinstance(sub, list) else [sub]):
            sw = d.textlength(sl, font=fs); d.text(((W - sw) / 2, y0 + len(lines) * (size + 24) + 10 + j * 56), sl, font=fs, fill=AMBAR + (sa,))
    return im

def timeline_draw(im, c, p):
    d = ImageDraw.Draw(im); y = H // 2 + 40; pts = c['points']; xs = [x for x, _, _ in pts]
    x0, x1 = min(xs) - 200, max(xs) + 200; xe = lerp(x0, x1, eout(p / 1.2))
    d.line((x0, y, xe, y), fill=ORO + (255,), width=6)
    for k, (x, big, small) in enumerate(pts):
        q = clamp((p - 0.3 - 0.35 * k) / 0.4)
        if q <= 0 or x > xe: continue
        r = int(18 * eout(q)); d.ellipse((x - r, y - r, x + r, y + r), fill=(150, 30, 20, 255), outline=PERG + (255,), width=3)
        fb = font(FT, 64); tw = d.textlength(big, font=fb); d.text((x - tw / 2, y - 120), big, font=fb, fill=PERG + (int(255 * q),))
        fsm = font(FS, 40); sw = d.textlength(small, font=fsm); d.text((x - sw / 2, y + 40), small, font=fsm, fill=AMBAR + (int(255 * q),))
    return im

def two_draw(im, c, p):
    d = ImageDraw.Draw(im)
    for side, key in ((0, 'left'), (1, 'right')):
        if key not in c: continue
        head, items = c[key]; q = eout(clamp((p - 0.2 * side) / 0.5)); x = (140 if side == 0 else W // 2 + 60) + int((1 - q) * (-300 if side == 0 else 300))
        col = (40, 60, 30) if side == 0 else (70, 30, 20)
        box = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(box).rectangle((x - 30, 170, x + W // 2 - 140, H - 170), fill=(14, 11, 8, int(210 * q)))
        im.alpha_composite(box); d = ImageDraw.Draw(im)
        d.text((x, 200), head, font=font(FT, 54), fill=(ORO if side == 0 else AMBAR) + (int(255 * q),))
        for j, it in enumerate(items):
            qq = clamp((p - 0.6 - 0.35 * j - 0.2 * side) / 0.3)
            if qq <= 0: continue
            d.text((x, 300 + j * 80), '· ' + it, font=font(FS, 42), fill=PERG + (int(255 * qq),))
    return im

def tag_label(im, label, p):
    if not label: return im
    return tag(im, label, p, 0.15)

def backdrop_for(i):
    """fondo en movimiento para tarjetas: el clip más cercano (antes o después)"""
    for dj in range(1, 8):
        for j in (i - dj, i + dj):
            if 0 <= j < len(T) and T[j][1] == 'clip': return T[j][2]
    return None

def render_seg(i):
    t0, kind, content, label, ov = T[i]; t1 = T[i + 1][0] if i + 1 < len(T) else DUR; d = t1 - t0; N = int(round(d * FPS))
    out = f'{OUT}/segs/s{i:03d}.mp4'
    w = Writer(out); trans = i % 2   # 0 = zoom a través, 1 = barrido
    bd = backdrop_for(i) if kind in ('card', 'timeline', 'two') and i not in REH and not V3 else None
    use3d = V3 and i not in REH and i not in MAPS and not (kind == 'clip' and i in KEEP) and kind != 'clipimg'
    usemap = V3 and i in MAPS
    cache = {}; frames3d = REH.get(i)
    par = None
    if kind == 'clipimg': par = Parallax(f'{B}/{content}', thr=40)
    for k in range(N):
        tl = k / FPS; t = t0 + tl
        # subplano actual
        ss = subshots(d); si = max(j for j, (a, b) in enumerate(ss) if a <= tl + 1e-6); sa, sb = ss[si]; u = (tl - sa) / max(0.01, sb - sa)
        mv = MOVES[(i * 3 + si) % len(MOVES)]
        if usemap:
            mc = MAPS[i]
            if mc.get('frames3d'):
                _fl = sorted(os.listdir(mc['frames3d'])); a = Image.open(f"{mc['frames3d']}/{_fl[min(k, len(_fl) - 1)]}").convert('RGB')
            else: a = to_im(map_obj(mc).frame(t, t0, t0 + d, cam0=tuple(mc['cam0']), cam1=tuple(mc['cam1']), z=tuple(mc.get('z', [1.6, 1.4]))))
        elif use3d:
            a = lib_frame(i, si, k)
            if kind in ('card', 'timeline', 'two'): a = ImageEnhance.Brightness(a).enhance(0.62)
            a = ld_fast(a, t, 0.12, 0.5)
        elif frames3d:
            fr = f'{frames3d}/f{k:04d}.jpg'
            a = Image.open(fr).convert('RGB') if os.path.exists(fr) else Image.new('RGB', (W, H))
        elif kind == 'clip':
            key = ('c', si)
            if key not in cache: cache.clear(); cache[key] = read_clip(content, t0 * 0.37 + si * 3.1, sb - sa)
            arr = cache[key]; fi = min(len(arr) - 1, int(u * (sb - sa) * FPS))
            z = lerp(*mv[0], smooth(u)); cx = lerp(mv[1][0], mv[2][0], smooth(u)); cy = lerp(mv[1][1], mv[2][1], smooth(u))
            a = ld_fast(grade(view(arr[fi], z, cx, cy), 0.14, 0.9), t, 0.16, 0.6)
        elif kind == 'clipimg':
            a = ld_fast(to_im(par.frame(u, zb=(1.0, 1.05), zf=(1.02, 1.16), c0=mv[1], c1=mv[2])), t, 0.2, 0.8)
        else:
            if bd:
                key = ('b', si)
                if key not in cache: cache.clear(); cache[key] = read_clip(bd, 7 + i * 1.7 + si * 2.3, sb - sa)
                arr = cache[key]; fi = min(len(arr) - 1, int(u * (sb - sa) * FPS))
                z = lerp(*mv[0], smooth(u)); im0 = view(arr[fi], z, mv[1][0], mv[1][1]).resize((480, 270), Image.BILINEAR).filter(ImageFilter.GaussianBlur(2)).resize((W, H), Image.BILINEAR)
                a = ld_fast(ImageEnhance.Brightness(grade(im0, 0.2, 0.8)).enhance(0.55), t, 0.3, 1.0)
            else:
                a = ld_fast(Image.new('RGB', (W, H), (13, 11, 9)), t, 0.35, 1.0)
        # transiciones: entrada (0,25 s) y salida (0,2 s)
        ti = tl / 0.25; to = (d - tl) / 0.2
        if ti < 1 or to < 1:
            im_ = a
            if trans == 0:
                zz = 1 + 0.18 * (1 - eout(ti)) if ti < 1 else 1 + 0.10 * (1 - to)
                cw, ch = W / zz, H / zz; im_ = im_.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
                bl = 10 * (1 - ti) if ti < 1 else 6 * (1 - to)
                if bl > 0.5: im_ = im_.filter(ImageFilter.GaussianBlur(bl))
            else:
                sh = int(W * 0.25 * (1 - eout(ti))) if ti < 1 else -int(W * 0.12 * (1 - to))
                im_ = ImageChops_offset(im_, sh)
            a = im_
            if ti < 1: a = ImageEnhance.Brightness(a).enhance(0.4 + 0.6 * eout(ti))
        im = vig_img(a).convert('RGBA')
        # textos
        if frames3d:
            lines = content.get('lines', []) if isinstance(content, dict) else ((ov or {}).get('big') or [])
            im = title(im, lines, tl, 0.2, size=120, sub=(content.get('sub') or [None])[0] if isinstance(content, dict) and content.get('sub') else None)
            fr_ = font(FS, 30, False); dd = ImageDraw.Draw(im); s_ = CFG.get('recreacion', 'RECREACIÓN 3D')
            tw = dd.textlength(s_, font=fr_); dd.rectangle((W - tw - 56, 24, W - 24, 66), fill=(14, 11, 8, 170)); dd.text((W - tw - 40, 28), s_, font=fr_, fill=PERG + (230,))
        elif kind in ('card',):
            im = card_text(im, content, tl, label); im = tag_label(im, label, tl)
        elif kind == 'timeline':
            im = timeline_draw(im, content, tl); im = tag_label(im, label, tl)
        elif kind == 'two':
            im = two_draw(im, content, tl); im = tag_label(im, label, tl)
        else:
            if ov and ov.get('big'): im = title(im, ov['big'], tl, 0.1, size=110)
            im = lower(im, ov, tl - 0.3)
            lab = ('RECREACIÓN 3D' if use3d else (('MAPA · ' + label) if (usemap and label) else ('MAPA' if usemap else 'IMAGEN DE RECURSO'))) if kind == 'clip' else label
            im = tag_label(im, lab, tl)
        if use3d and not frames3d:
            fr_ = font(FS, 30, False); dd = ImageDraw.Draw(im); s_ = CFG.get('recreacion', 'RECREACIÓN 3D')
            tw = dd.textlength(s_, font=fr_); dd.rectangle((W - tw - 56, 24, W - 24, 66), fill=(14, 11, 8, 170)); dd.text((W - tw - 40, 28), s_, font=fr_, fill=PERG + (230,))
        im = subs(im, t)
        w.p.stdin.write(im.convert('RGB').tobytes())
    w.close(); return out

def ImageChops_offset(im, dx):
    from PIL import ImageChops
    o = ImageChops.offset(im, dx, 0)
    if dx != 0:
        o = o.filter(ImageFilter.BoxBlur(min(40, abs(dx) // 30 + 1)))
    return o

if __name__ == '__main__':
    a, b = int(sys.argv[2]), int(sys.argv[3])
    for i in range(a, min(b, len(T))):
        render_seg(i); print('seg', i, flush=True)
