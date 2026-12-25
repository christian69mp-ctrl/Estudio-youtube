"""Jager Aviación · verticales (TikTok / Reels) recortados de un largo ya montado (18/12/2026).

A diferencia de montar_verticales.py (Erebus), no re-renderiza el montaje: corta del MP4 final (vídeo + mezcla).
PROTOCOLO_ENGANCHE §2 + orden viral de Jager (18/12):
  - segundo 0 = gancho a pantalla completa, texto grande rojo/blanco de 2–4 palabras por línea, voz desde el fotograma 1;
  - el plano ocupa casi todo el 9:16 (zoom al centro), con fondo del propio plano desenfocado, nunca cielo vacío;
  - subtítulos grandes palabra a palabra con la palabra activa resaltada;
  - cierre que anuncia el siguiente dato (serie).
Uso: python3 vertical_ja.py VIDEO_DIR spec.json NUM
"""
import os, sys, json, subprocess
from PIL import Image, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vertical as V

W, H, FPS = V.W, V.H, V.FPS
ROJO = (255, 60, 60); AMBAR = (255, 190, 60); HIELO = (150, 210, 255); BLANCO = (255, 255, 255)
FB = 'B612-Bold.ttf'
GANCHO = 1.8
CIERRE = 3.2
VW, VH = 1500, 844           # plano 16:9 ampliado; se ve el centro (1080 de ancho)
VY = 560


LIMPIO = {'/ˈiːzidʒɛt/': 'easyJet', '/ɛərˈbɔːltɪk/,': 'airBaltic,', '/ɛərˈbɔːltɪk/': 'airBaltic', '/præt': 'Pratt', 'ənd': '&', 'ˈwɪtni/,': 'Whitney,',
          'ˈwɪtni/': 'Whitney',
          # 25/12: nombres propios que la línea de tiempo guarda en AFI (salían así en los subtítulos de V11, V19, V27 y V29)
          '/dʒəˈsɪndə': 'Jacinda', 'ˈɑːdən/,': 'Ardern,', '/ˈlɪərdʒɛt/': 'Learjet', '/ˈɒstɪn/,': 'Austin,',
          '/ˈɡriːneɪkərz/,': 'Greenacres,', '/wɛst': 'West', 'pɑːm': 'Palm', 'biːtʃ/.': 'Beach.', '/ˈkwɒntəs/.': 'Qantas.',
          '/ˈkwɒntəs/': 'Qantas', '/əˈloʊhə/,': 'Aloha,', '/əˈloʊhə/': 'Aloha'}
AFI = set('/ˈˌəɪʊʃʒθðŋɛɔæɑɒʌːɜɡ')


def bloques(ws, maxc=18):
    out, cur = [], []
    for w in ws:
        if cur and (len(' '.join(x[0] for x in cur + [w])) > maxc or cur[-1][0][-1] in '.:?!'):
            out.append(cur); cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    return out


def fondo_de(fr):
    bg = fr.resize((int(1920 * 1920 / 1080), 1920), Image.BILINEAR)
    x0 = (bg.width - W) // 2
    bg = bg.crop((x0, 0, x0 + W, H)).filter(ImageFilter.GaussianBlur(26))
    return ImageEnhance.Brightness(bg).enhance(0.42).convert('RGBA')


def centro(fr, fx=None):
    g = fr.resize((VW, VH), Image.BILINEAR)
    x0 = (VW - W) // 2 if fx is None else int(min(max(fx * VW - W / 2, 0), VW - W))
    return g.crop((x0, 0, x0 + W, VH))


def leer(src, a, b):
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-ss', str(a), '-i', src, '-t', str(b - a), '-vf', f'fps={FPS},scale=1920:1080',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    n = 1920 * 1080 * 3
    while True:
        bts = p.stdout.read(n)
        if len(bts) < n:
            break
        yield Image.frombytes('RGB', (1920, 1080), bts)


def componer(vid, ep, num, src, palabras, sal):
    trozos = ep['trozos']
    offs, acc = [], 0.0
    for a, b in trozos:
        offs.append((acc, a, b)); acc += b - a
    dur = acc
    ws = []
    for acc0, a, b in offs:
        ws += [(LIMPIO.get(w, w), s - a + acc0, e - a + acc0) for w, s, e in palabras if s >= a - 0.05 and e <= b + 0.05]
    raros = [w for w, _, _ in ws if AFI & set(w)]
    if raros:
        raise SystemExit(f'Subtítulos con AFI sin traducir en LIMPIO: {raros}')
    una = ep.get('una_palabra', False)          # D-ESTUDIO-038: subtítulo de una palabra cada vez
    blq = [[w] for w in ws] if una else bloques(ws)
    F_SUB = V.fuente(FB, 112 if una else 76); F_TIT = V.fuente(FB, 66)
    # cortes de encuadre: cambio de imagen en cada frase y como mucho cada 2,4 s (D-ESTUDIO-038)
    cortes = [0.0]
    if ep.get('cortes', False):
        fin_frase = [w[2] for w in ws if w[0][-1:] in '.:?!,;']
        for tf in fin_frase + [dur]:
            while tf - cortes[-1] > 2.4:
                cortes.append(cortes[-1] + 2.4)
            if tf - cortes[-1] > 0.8:
                cortes.append(tf)
    ENC = [(1.0, 0.5), (1.22, 0.35), (1.12, 0.62), (1.3, 0.5)]
    foco_x = [None, None, None]   # [x suavizado, fotograma anterior reducido, foco relativo tras el encuadre]

    def foco(fr):
        """Foco de la acción (D-ESTUDIO-042 §6): energía de movimiento + bordes + saturación, por columnas, suavizado en el tiempo.
        Así el vertical sigue al avión, la pieza o el rótulo en vez de recortar fijo al centro."""
        import numpy as np
        g = np.asarray(fr.resize((192, 108), Image.BILINEAR)).astype(np.float32)
        gris = g.mean(axis=2)
        bord = np.abs(np.diff(gris, axis=1, prepend=gris[:, :1])) + np.abs(np.diff(gris, axis=0, prepend=gris[:1]))
        sat = g.max(axis=2) - g.min(axis=2)
        mov = np.abs(gris - foco_x[1]) if foco_x[1] is not None else np.zeros_like(gris)
        e = (bord * 0.6 + sat * 0.4 + mov * 2.0)
        e[:12] *= 0.2; e[-14:] *= 0.2                     # ignora rótulos fijos de los bordes (pie, HUD)
        col = e.sum(axis=0) + 1e-3
        x = float((col * np.arange(192)).sum() / col.sum()) * 10
        foco_x[1] = gris
        foco_x[0] = x if foco_x[0] is None else foco_x[0] * 0.93 + x * 0.07

    def encuadre(fr, t):
        """Cámara que viaja sin cortes (fórmula del 22/12): entre puntos clave (cada frase o 2,4 s) el zoom y el encuadre
        se interpolan con suavidad, así siempre hay movimiento y nunca un salto brusco."""
        if len(cortes) < 2:
            if foco_x[0] is not None:
                foco_x[2] = foco_x[0] / 1920
            return fr
        n = max(0, sum(1 for c in cortes if c <= t) - 1)
        t0 = cortes[n]; t1 = cortes[n + 1] if n + 1 < len(cortes) else t0 + 2.4
        k = min(1.0, max(0.0, (t - t0) / max(t1 - t0, 0.1)))
        k = k * k * (3 - 2 * k)
        za, ca = ENC[n % len(ENC)]; zb, cb = ENC[(n + 1) % len(ENC)]
        z = za + (zb - za) * k; cx = ca + (cb - ca) * k
        w_, h_ = int(1920 / z), int(1080 / z)
        x0 = int((1920 - w_) * cx); y0 = (1080 - h_) // 2
        if foco_x[0] is not None:        # reencuadre inteligente: centra la ventana en el foco de la acción
            x0 = int(min(max(foco_x[0] - w_ / 2, 0), 1920 - w_))
            foco_x[2] = (foco_x[0] - x0) / w_
        return fr.crop((x0, y0, x0 + w_, y0 + h_)).resize((1920, 1080), Image.BILINEAR)

    def subt(base, t):
        for bq in blq:
            if bq[0][1] - 0.05 <= t <= bq[-1][2] + 0.25:
                capas = [V.capa_texto(w[0].upper(), F_SUB, relleno=AMBAR if w[1] <= t <= w[2] + 0.05 else BLANCO, borde=7, sombra=9) for w in bq]
                tot = sum(c.width for c in capas) + 6 * (len(capas) - 1); x = W / 2 - tot / 2
                for c in capas:
                    V.pegar(base, c, x + c.width / 2, VY + VH + 190); x += c.width + 6
                return

    def titulo(base, t):
        for i, (s, col) in enumerate(((ep['titulo'][0], BLANCO), (ep['titulo'][1], AMBAR))):
            c = V.capa_texto(s, F_TIT, relleno=col, borde=6, sombra=9)
            q = V.prog(t, 0.1 * i, 0.4 + 0.1 * i)
            V.pegar(base, c, W / 2, 300 + i * 100, escala=0.9 + 0.1 * V.ease_out(q), alfa=q)

    def gancho(im, fr, t):
        k = V.prog(t, 0, GANCHO)
        esc = 1920 / 1080 * (1.0 + 0.07 * k)
        big = fr.resize((int(1920 * esc), int(1080 * esc)), Image.BILINEAR)
        x0 = (big.width - W) // 2; y0 = (big.height - H) // 2
        cov = ImageEnhance.Brightness(big.crop((x0, y0, x0 + W, y0 + H)).filter(ImageFilter.GaussianBlur(2))).enhance(0.45).convert('RGBA')
        sal_ = V.prog(t, GANCHO - 0.25, GANCHO)
        lineas = ep['gancho']
        for i, l in enumerate(lineas):
            rel = ROJO if i == len(lineas) - 1 else BLANCO
            tam = 150
            while tam > 70 and V.medir(l, V.fuente(FB, tam))[0] > 980:
                tam -= 4
            c = V.capa_texto(l, V.fuente(FB, tam), relleno=rel, borde=10, sombra=14)
            V.pegar(cov, c, W / 2, 820 + (i - (len(lineas) - 1) / 2) * 180, escala=1.0 + 0.05 * (1 - V.ease_out(V.prog(t, 0, 0.3))))
        if sal_ > 0:
            cov.putalpha(cov.getchannel('A').point(lambda v: int(v * (1 - sal_))))
        im.alpha_composite(cov)

    tmp = os.path.join(sal, 'tmp'); os.makedirs(tmp, exist_ok=True)
    mudo = os.path.join(tmp, f'{num}_mudo.mp4')
    w = V.Escritor(mudo, crf=26)
    i = 0; ultimo = None
    for (acc0, a, b) in offs:
        for fr in leer(src, a, b):
            t = i / FPS
            if ep.get('foco') == 'auto':
                foco(fr)
            fr = encuadre(fr, t)
            im = fondo_de(fr); im.alpha_composite(centro(fr, foco_x[2]).convert('RGBA'), (0, VY))
            titulo(im, t); subt(im, t)
            V.pegar(im, V.capa_texto('JAGER AVIACIÓN', V.fuente(FB, 34), relleno=HIELO), W / 2, 1780, alfa=0.85)
            if t < GANCHO:
                gancho(im, fr, t)
            w.frame(im); ultimo = fr; i += 1
    while i < int((dur + CIERRE) * FPS):
        t = i / FPS
        im = fondo_de(ultimo)
        k = V.prog(t, dur, dur + 0.4)
        im.alpha_composite(ImageEnhance.Brightness(centro(ultimo)).enhance(1 - 0.65 * k).convert('RGBA'), (0, VY))
        V.pegar(im, V.capa_texto('SIGUIENTE:', V.fuente(FB, 70), relleno=HIELO, borde=6, sombra=10), W / 2, 700,
                escala=V.back_out(V.prog(t, dur + 0.1, dur + 0.5)))
        for j, s in enumerate(ep['siguiente']):
            V.pegar(im, V.capa_texto(s, V.fuente(FB, 78), relleno=(AMBAR if j else BLANCO), borde=7, sombra=10), W / 2, 830 + j * 110,
                    escala=V.back_out(V.prog(t, dur + 0.3 + 0.15 * j, dur + 0.7 + 0.15 * j)))
        V.pegar(im, V.capa_texto('SÍGUENOS · JAGER AVIACIÓN', V.fuente(FB, 58), relleno=HIELO, borde=5, sombra=8), W / 2, 1180,
                alfa=V.prog(t, dur + 0.9, dur + 1.3))
        w.frame(im); i += 1
    w.cerrar()
    ins = []; fc = ''
    for k, (a, b) in enumerate(trozos):
        ins += ['-ss', str(a), '-t', str(b - a), '-i', src]
        fc += f'[{k}:a]afade=t=in:d=0.06,afade=t=out:st={b - a - 0.12}:d=0.12[a{k}];'
    fc += ''.join(f'[a{k}]' for k in range(len(trozos))) + f'concat=n={len(trozos)}:v=0:a=1,apad=pad_dur={CIERRE},' \
          f'afade=t=out:st={dur - 0.2}:d={CIERRE},loudnorm=I=-14:TP=-1.5:LRA=11[o]'
    aud = os.path.join(tmp, f'{num}.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + ins + ['-filter_complex', fc, '-map', '[o]', '-ar', '44100', aud], check=True)
    out = os.path.join(sal, f"aviacion_{num}_{ep['slug']}.mp4")
    mb = V.unir(mudo, aud, out)
    print(f'{num} ok · {mb:.1f} MB · {dur + CIERRE:.1f} s', flush=True)
    return out


if __name__ == '__main__':
    vid, spec, num = sys.argv[1], sys.argv[2], sys.argv[3]
    S = json.load(open(spec))
    ep = S['episodios'][num]
    src = os.environ.get('SRC') or os.path.join(vid, 'MONTAJE', 'SALIDA', S['mp4'])
    pal = [(p[0], p[1], p[2]) for f in json.load(open(os.path.join(vid, 'MONTAJE', 'linea_tiempo.json'))) for p in f['palabras']]
    sal = os.environ.get('SAL') or os.path.join(vid, 'VERTICAL', 'SALIDA'); os.makedirs(sal, exist_ok=True)
    componer(vid, ep, num, src, pal, sal)
