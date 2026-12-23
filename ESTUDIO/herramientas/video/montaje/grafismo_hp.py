"""Grafismo animado de HistoriasProhibidas (orden de Muse 23/12/2026: montajes mejores hechos con código, 0 créditos).

Cuatro piezas nuevas que se registran en el motor como animaciones centrales (pantalla completa):
  hp_plano       plano del lugar dibujado a tinta que se traza solo; marcas en lacre que caen con onda; ruta discontinua
                 con punta que avanza; empuje de cámara hacia el foco. Siempre con la nota «ESQUEMA · NO A ESCALA».
  hp_cronologia  línea de tiempo que se traza; cada hito entra a su hora y el contador cuenta el tiempo transcurrido
                 entre hitos (+8 AÑOS, +3 DÍAS…); el hito activo en lacre.
  hp_expediente  carpeta de archivo que se abre; la frase clave se teclea y una pluma la subraya en lacre; al final
                 se lacra con un sello de CERA (no de caucho: los sellos de caucho son de Código Mafia, D-ESTILO-HP).
  hp_parallax    foto libre en 2,5D: fondo, plano medio y primer término se mueven a distinta velocidad, con polvo
                 en suspensión entre capas; gradación sepia y aviso «IMAGEN DE ARCHIVO · NO ES EL LUGAR DEL CASO».
Nada de caras de víctimas: las fotos son de lugares o paisajes, y el plano es un esquema.
Uso: import grafismo_hp (después de estilo_hp) y V('hp_plano', 'frase', dur=…, p=dict(...)) en escenas.py.
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance
import motor as M
import estilo_hp as S
from estilo_hp import W, H, F, GAR, GARB, ELI, CPB, TINTA, LACRE, LACRE_V, PAPEL, PAPEL2, HUESO, CARBON, GRIS, cl, ease, ease_back, fade, capa, pegar, textura_papel, _trazo

_FOTO = {}


def _camara(L, u, D, z0=1.0, z1=1.08, foco=(0.5, 0.5)):
    """Empuje lento hacia el foco sobre una capa ya dibujada."""
    k = ease(cl(u / max(D, 0.1)))
    z = z0 + (z1 - z0) * k
    if abs(z - 1) < 1e-3:
        return L
    cw, ch = W / z, H / z
    x0 = cl(foco[0] * W - cw / 2, 0, W - cw); y0 = cl(foco[1] * H - ch / 2, 0, H - ch)
    return L.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BICUBIC)


def _pin(d, x, y, k, nombre, lado='r', size=40):
    """Marca en lacre que cae con onda expansiva."""
    if k <= 0:
        return
    caida = (1 - ease_back(cl(k / 0.35))) * -60
    r = 15
    if k > 0.2:                                            # onda
        ko = cl((k - 0.2) / 0.5)
        ro = 18 + 40 * ko
        d.ellipse([x - ro, y - ro, x + ro, y + ro], outline=LACRE_V + (int(200 * (1 - ko)),), width=4)
    yy = y + caida
    d.ellipse([x - r, yy - r, x + r, yy + r], fill=LACRE_V + (255,), outline=TINTA + (255,), width=3)
    if nombre and k > 0.3:
        a = int(255 * cl((k - 0.3) / 0.3))
        ft = F(ELI, size)
        if lado == 'r':
            d.text((x + 32, y), nombre, font=ft, fill=TINTA + (a,), anchor='lm')
        elif lado == 'l':
            d.text((x - 32, y), nombre, font=ft, fill=TINTA + (a,), anchor='rm')
        elif lado == 'b':
            d.text((x, y + 52), nombre, font=ft, fill=TINTA + (a,), anchor='ma')
        else:
            d.text((x, y - 52), nombre, font=ft, fill=TINTA + (a,), anchor='md')


def _flecha(d, pts, k, col, w=7):
    """Ruta discontinua que avanza con punta de flecha."""
    if k <= 0:
        return
    _trazo(d, pts, k, col, w, punteado=True)
    seg = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    tot = sum(math.dist(a, b) for a, b in seg); falta = tot * k
    for a, b in seg:
        Ls = math.dist(a, b)
        if falta <= Ls:
            f = falta / Ls; x = a[0] + (b[0] - a[0]) * f; y = a[1] + (b[1] - a[1]) * f
            ang = math.atan2(b[1] - a[1], b[0] - a[0])
            p1 = (x + 26 * math.cos(ang), y + 26 * math.sin(ang))
            p2 = (x + 22 * math.cos(ang + 2.5), y + 22 * math.sin(ang + 2.5))
            p3 = (x + 22 * math.cos(ang - 2.5), y + 22 * math.sin(ang - 2.5))
            d.polygon([p1, p2, p3], fill=col + (255,))
            return
        falta -= Ls


def plano(img, u, D, p):
    """p: titulo, elementos=[{tipo: 'contorno'|'camino'|'casa'|'zona'|'pin'|'ruta'|'texto', pts|xy, nombre, t (0-1 inicio), lado}],
    foco=(fx, fy), zoom=(z0, z1), dur (s de trazado), nota."""
    L, d = capa(); a = fade(u, D, 0.01, 0.35)
    hoja = textura_papel(W, H, PAPEL, 53).convert('RGBA'); L.paste(hoja, (0, 0), hoja)
    td = p.get('dur', 3.0); k = cl(u / td)
    # cuadrícula tenue de plano
    for x in range(0, W, 120):
        d.line([(x, 0), (x, H)], fill=TINTA + (18,), width=1)
    for y in range(0, H, 120):
        d.line([(0, y), (W, y)], fill=TINTA + (18,), width=1)
    for e in p['elementos']:
        ke = cl((k - e.get('t', 0)) / e.get('d', 0.35))
        if ke <= 0:
            continue
        tp = e['tipo']
        if tp in ('contorno', 'camino'):
            _trazo(d, e['pts'], ease(ke), TINTA, 6 if tp == 'contorno' else 4, punteado=(tp == 'camino'))
        elif tp == 'zona':
            pts = e['pts']; _trazo(d, pts + [pts[0]], ease(ke), TINTA, 4)
            if ke > 0.7:
                for i in range(0, 40):                       # rayado de zona
                    x0 = min(q[0] for q in pts); x1 = max(q[0] for q in pts); y0 = min(q[1] for q in pts); y1 = max(q[1] for q in pts)
                    xx = x0 + (x1 - x0 + (y1 - y0)) * i / 40
                    d.line([(xx, y0), (xx - (y1 - y0), y1)], fill=TINTA + (40,), width=2)
            if e.get('nombre') and ke > 0.6:
                cx = sum(q[0] for q in pts) / len(pts); cy = sum(q[1] for q in pts) / len(pts)
                d.text((cx, cy), e['nombre'], font=F(ELI, e.get('size', 44)), fill=TINTA + (int(255 * cl((ke - 0.6) / 0.3)),), anchor='mm')
        elif tp == 'casa':
            x, y, w_, h_ = e['xy']; kk = ease(ke)
            _trazo(d, [(x, y + h_), (x, y), (x + w_, y), (x + w_, y + h_), (x, y + h_)], kk, TINTA, 5)
            if kk > 0.8:
                d.rectangle([x + 6, y + 6, x + w_ - 6, y + h_ - 6], fill=TINTA + (30,))
                if e.get('nombre'):
                    d.text((x + w_ / 2, y + h_ + 14), e['nombre'], font=F(ELI, e.get('size', 34)), fill=TINTA + (255,), anchor='ma')
        elif tp == 'pin':
            _pin(d, e['xy'][0], e['xy'][1], ke, e.get('nombre'), e.get('lado', 'r'), e.get('size', 40))
        elif tp == 'ruta':
            _flecha(d, e['pts'], ease(ke), LACRE_V)
        elif tp == 'texto':
            d.text(e['xy'], e['nombre'], font=F(ELI, e.get('size', 40)), fill=(LACRE if e.get('lacre') else TINTA) + (int(255 * ke),), anchor='mm')
    # rosa de los vientos mínima
    nx, ny = W - 120, H - 300
    d.line([(nx, ny + 50), (nx, ny - 50)], fill=TINTA + (200,), width=4)
    d.polygon([(nx, ny - 64), (nx - 12, ny - 40), (nx + 12, ny - 40)], fill=TINTA + (200,))
    d.text((nx, ny - 70), 'N', font=F(CPB, 30), fill=TINTA + (220,), anchor='md')
    L = _camara(L, u, D, *p.get('zoom', (1.0, 1.06)), foco=p.get('foco', (0.5, 0.5)))
    d = ImageDraw.Draw(L)
    if p.get('titulo'):
        tira = textura_papel(min(W - 140, int(F(CPB, 40).getlength(p['titulo'])) + 60), 74, HUESO, 9).convert('RGBA')
        L.paste(tira, (70, 60), tira); d.text((100, 97), p['titulo'], font=F(CPB, 40), fill=TINTA + (255,), anchor='lm')
    d.text((W - 70, H - 46), p.get('nota', 'ESQUEMA · NO A ESCALA'), font=F(CPB, 24), fill=TINTA + (200,), anchor='rs')
    return pegar(img, L, a)


def cronologia(img, u, D, p):
    """p: hitos=[{t: s en que entra, fecha, texto}], cuenta=[str entre hitos] (len = hitos-1), titulo."""
    L, d = capa(); a = fade(u, D, 0.01, 0.35)
    hoja = textura_papel(W, H, PAPEL, 61).convert('RGBA'); L.paste(hoja, (0, 0), hoja)
    hitos = p['hitos']; n = len(hitos)
    x0, x1, y = 330, W - 330, H * 0.56
    xs = [x0 + (x1 - x0) * i / max(n - 1, 1) for i in range(n)]
    # la línea se traza hasta el último hito que ha entrado
    activos = [i for i, h in enumerate(hitos) if u >= h['t']]
    ia = activos[-1] if activos else -1
    if ia >= 0:
        kprev = cl((u - hitos[ia]['t']) / 0.6)
        xfin = xs[ia] if ia == 0 else xs[ia - 1] + (xs[ia] - xs[ia - 1]) * ease(kprev)
        d.line([(x0, y), (max(xfin, x0), y)], fill=TINTA + (255,), width=6)
    for i, h in enumerate(hitos):
        if u < h['t']:
            continue
        kk = cl((u - h['t']) / 0.45)
        act = (i == ia)
        col = LACRE_V if act else TINTA
        r = 18 + (8 if act else 0) * ease_back(kk)
        d.ellipse([xs[i] - r, y - r, xs[i] + r, y + r], fill=col + (255,), outline=TINTA + (255,), width=3)
        al = int(255 * kk)
        arriba = i % 2 == 0
        d.line([(xs[i], y - (r + 6) if arriba else y + r + 6), (xs[i], y - 70 if arriba else y + 70)], fill=TINTA + (al,), width=3)
        fy = y - 92 if arriba else y + 92
        d.text((xs[i], fy), h['fecha'], font=F(GAR, 64 if act else 54), fill=col + (al,), anchor='md' if arriba else 'ma')
        ty = fy - 78 if arriba else fy + 80
        lns = h['texto'].split('\n')
        for j, linea in enumerate(lns if not arriba else lns[::-1]):
            d.text((xs[i], ty + (j * 44 if not arriba else -j * 44)), linea, font=F(ELI, 38), fill=TINTA + (al,), anchor='md' if arriba else 'ma')
    # contadores entre hitos («+8 AÑOS»): cuentan hacia arriba al trazarse el tramo
    for i, c in enumerate(p.get('cuenta', [])):
        if i + 1 < n and u >= hitos[i + 1]['t']:
            kk = cl((u - hitos[i + 1]['t']) / 0.7)
            num = ''.join(ch for ch in c if ch.isdigit())
            txt = c.replace(num, str(max(1, round(int(num) * ease(kk))))) if num else c
            xm = (xs[i] + xs[i + 1]) / 2
            d.rounded_rectangle([xm - 110, y - 30, xm + 110, y + 30], 10, fill=HUESO + (255,), outline=LACRE + (255,), width=3)
            d.text((xm, y), txt, font=F(CPB, 34), fill=LACRE + (255,), anchor='mm')
    if p.get('titulo'):
        d.text((W / 2, 120), p['titulo'], font=F(CPB, 44), fill=TINTA + (255,), anchor='mm')
        d.line([(W / 2 - 260, 160), (W / 2 + 260, 160)], fill=LACRE + (255,), width=4)
    L = _camara(L, u, D, 1.0, p.get('zoom', 1.04), (0.5, 0.55))
    return pegar(img, L, a)


def _lacre(tam, texto, seed=5):
    """Sello de CERA de lacre (redondo, borde irregular y relieve), no de caucho."""
    r = np.random.default_rng(seed)
    S_ = tam; L = Image.new('RGBA', (S_, S_), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    pts = []
    for i in range(48):
        ang = 2 * math.pi * i / 48; rr = S_ * 0.46 * (1 + r.normal(0, 0.035))
        pts.append((S_ / 2 + rr * math.cos(ang), S_ / 2 + rr * math.sin(ang)))
    d.polygon(pts, fill=(128, 22, 22, 255))
    d.ellipse([S_ * 0.16, S_ * 0.16, S_ * 0.84, S_ * 0.84], fill=(150, 28, 28, 255), outline=(100, 16, 16, 255), width=6)
    d.text((S_ / 2, S_ / 2), texto, font=F(GAR, int(S_ * 0.28)), fill=(105, 16, 16, 255), anchor='mm')
    d.text((S_ / 2 - 3, S_ / 2 - 3), texto, font=F(GAR, int(S_ * 0.28)), fill=(185, 60, 50, 255), anchor='mm')
    brillo = Image.new('RGBA', (S_, S_), (0, 0, 0, 0)); db = ImageDraw.Draw(brillo)
    db.ellipse([S_ * 0.25, S_ * 0.2, S_ * 0.5, S_ * 0.38], fill=(255, 220, 200, 70))
    L.alpha_composite(brillo.filter(ImageFilter.GaussianBlur(S_ * 0.04)))
    return L


def expediente(img, u, D, p):
    """p: rotulo (pestaña), lineas_previas=[str] (texto tecleado de contexto), frase (la clave), t_frase (s), t_subraya (s),
    atribucion (quién lo dice), lacre (texto del sello de cera) y t_lacre (s)."""
    L, d = capa(); a = fade(u, D, 0.01, 0.35)
    fondo = Image.new('RGBA', (W, H), CARBON + (255,)); L.paste(fondo, (0, 0))
    ka = ease(cl(u / 0.7))                                     # la carpeta se abre
    cx, cy, cw, ch = 260, 110, 1400, 880
    tapa_w = int(cw * (1 - ka) * 0.5)
    carpeta = textura_papel(cw, ch, (196, 168, 120), 23).convert('RGBA'); L.paste(carpeta, (cx, cy), carpeta)
    hoja = textura_papel(cw - 120, ch - 90, PAPEL, 29).convert('RGBA'); L.paste(hoja, (cx + 60, cy + 50), hoja)
    d = ImageDraw.Draw(L)
    # pestaña
    tw_ = F(CPB, 34).getlength(p.get('rotulo', 'EXPEDIENTE'))
    d.rounded_rectangle([cx + 60, cy - 50, cx + 120 + tw_, cy + 10], 12, fill=(196, 168, 120, 255))
    d.text((cx + 90, cy - 22), p.get('rotulo', 'EXPEDIENTE'), font=F(CPB, 34), fill=TINTA + (255,), anchor='lm')
    y = cy + 120
    for ln in p.get('lineas_previas', []):
        d.text((cx + 130, y), ln, font=F(CPB, 36), fill=TINTA + (200,), anchor='lm'); y += 62
    y += 70
    # la frase clave, tecleada
    tf = p.get('t_frase', 0.6); frase = p['frase']
    ft = S.ajustar(frase, GAR, p.get('size_frase', 110), cw - 260)
    vis = frase[:max(0, int((u - tf) * 26))] if u >= tf else ''
    lineas = S._partir(frase, ft, cw - 260)
    yy = y; pos = 0; cajas = []
    for ln in lineas:
        tramo = vis[pos:pos + len(ln)]; pos += len(ln) + 1
        d.text((cx + 130, yy), tramo, font=ft, fill=TINTA + (255,), anchor='la')
        cajas.append((cx + 130, yy + ft.size * 1.05, cx + 130 + ft.getlength(ln)))
        yy += int(ft.size * 1.25)
    # subrayado a pluma en lacre, línea a línea
    ts = p.get('t_subraya')
    if ts is not None and u >= ts:
        ks = cl((u - ts) / 1.0) * len(cajas)
        for i, (x0, yl, x1) in enumerate(cajas):
            f = cl(ks - i)
            if f > 0:
                pts = [(x0 + (x1 - x0) * j / 30, yl + 4 * math.sin(j * 0.9 + i)) for j in range(int(30 * f) + 1)]
                if len(pts) > 1:
                    d.line(pts, fill=LACRE_V + (235,), width=9, joint='curve')
    if p.get('atribucion') and u >= tf + len(frase) / 26:
        d.text((cx + 130, yy + 30), p['atribucion'], font=F(ELI, 38), fill=TINTA + (210,), anchor='la')
    # tapa que se abre hacia la izquierda
    if tapa_w > 4:
        tapa = textura_papel(cw, ch, (186, 156, 108), 31).convert('RGBA').resize((max(tapa_w * 2, 8), ch))
        L.paste(tapa, (cx, cy), tapa)
    # anotación a pluma en lacre (la corrección del expediente)
    tn = p.get('t_nota')
    if tn is not None and u >= tn and p.get('nota'):
        txt = p['nota'][:max(1, int((u - tn) * 22))]
        capa_n = Image.new('RGBA', (W, 260), (0, 0, 0, 0)); dn = ImageDraw.Draw(capa_n)
        dn.text((cx + cw / 2, 130), txt, font=S.ajustar(p['nota'], GAR, 118, cw - 160), fill=LACRE_V + (245,), anchor='mm')
        capa_n = capa_n.rotate(-4, resample=Image.BICUBIC)
        L.alpha_composite(capa_n, (0, int(cy + ch - 360)))
    # sello de cera
    tl = p.get('t_lacre')
    if tl is not None and u >= tl:
        kl = cl((u - tl) / 0.35)
        s = 1.6 - 0.6 * ease_back(kl)
        sello = _lacre(240, p.get('lacre', 'HP')).rotate(-12, resample=Image.BICUBIC)
        sz = int(240 * s); sello = sello.resize((sz, sz), Image.BICUBIC)
        sello.putalpha(sello.getchannel('A').point(lambda v: int(v * min(1, kl * 2))))
        L.alpha_composite(sello, (cx + cw - 150 - sz // 2, cy + 170 - sz // 2))
        if kl < 1:                                         # leve sacudida al lacrar
            dx = int(6 * math.sin(u * 90) * (1 - kl))
            L = L.transform(L.size, Image.AFFINE, (1, 0, dx, 0, 1, 0))
    L = _camara(L, u, D, 1.0, p.get('zoom', 1.05), p.get('foco', (0.5, 0.5)))
    return pegar(img, L, a)


def _foto(ruta):
    if ruta not in _FOTO:
        im = Image.open(ruta).convert('RGB')
        s = max(W * 1.3 / im.width, H * 1.3 / im.height)
        im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        _FOTO[ruta] = S.BancoHP._grado(im)
    return _FOTO[ruta]


def parallax(img, u, D, p):
    """p: foto (ruta), horizonte (0-1: dónde empieza el primer término), dir (1 | -1), aviso."""
    k = u / max(D, 0.1); sgn = p.get('dir', 1)
    base = _foto(p['foto']); bw, bh = base.size
    hz = p.get('horizonte', 0.62)

    def vista(desp, zoom):
        z = zoom; cw, ch = W * 1.0 / z * (bw / (W * 1.3)) * 1.3 / 1.3, H / z
        cw = bw / 1.3 / z; ch = bh / 1.3 / z
        cx = bw / 2 + desp * bw; cy = bh / 2
        return base.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, H), Image.BICUBIC)

    fondo = vista(sgn * 0.03 * k, 1.04 + 0.03 * k).filter(ImageFilter.GaussianBlur(1.2))
    medio = vista(sgn * 0.06 * k, 1.06 + 0.05 * k)
    frente = vista(sgn * 0.12 * k, 1.10 + 0.09 * k)
    yy = np.linspace(0, 1, H)[:, None]
    m_medio = np.clip((yy - (hz - 0.35)) / 0.12, 0, 1) * np.ones((1, W))
    m_frente = np.clip((yy - hz) / 0.10, 0, 1) * np.ones((1, W))
    out = Image.composite(medio, fondo, Image.fromarray((m_medio * 255).astype(np.uint8)))
    # polvo en suspensión entre plano medio y primer término
    pol = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dp = ImageDraw.Draw(pol)
    r = np.random.default_rng(p.get('seed', 7))
    for _ in range(70):
        x = (r.uniform(0, W) + sgn * 140 * k * r.uniform(0.5, 1.5)) % W; y = (r.uniform(0, H) - 30 * k) % H; s = r.uniform(1.5, 4)
        dp.ellipse([x - s, y - s, x + s, y + s], fill=(250, 235, 205, int(r.uniform(40, 120))))
    out = out.convert('RGBA'); out.alpha_composite(pol.filter(ImageFilter.GaussianBlur(1)))
    out = Image.composite(frente.convert('RGBA'), out, Image.fromarray((m_frente * 255).astype(np.uint8))).convert('RGB')
    d = ImageDraw.Draw(out)
    d.text((W - 60, H - 40), p.get('aviso', 'IMAGEN DE ARCHIVO · NO ES EL LUGAR DEL CASO'), font=F(CPB, 22), fill=HUESO + (170,), anchor='rs')
    a = fade(u, D, 0.01, 0.3)
    if a < 1:
        out = Image.blend(img.convert('RGB'), out, a)
    return out


M.ANIM.update(hp_plano=plano, hp_cronologia=cronologia, hp_expediente=expediente, hp_parallax=parallax)
M.CENTRALES |= {'hp_plano', 'hp_cronologia', 'hp_expediente', 'hp_parallax'}
