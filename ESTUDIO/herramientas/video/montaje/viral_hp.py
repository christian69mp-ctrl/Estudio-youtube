"""Vertical «puerta viral» de HistoriasProhibidas (orden Muse 22/12/2026).

Fórmula: hook de ≤10 palabras con la voz desde el primer instante y el objeto/conflicto enorme en el primer fotograma;
un solo mundo con 0-3 cortes (planos largos, nativos 9:16, empuje lento); todo lo que se dice se ve (sellos con el
dato exacto, sincronizados a la palabra); subtítulo de una palabra grande y centrado (D-ESTUDIO-038); sin música:
solo la voz, un tono de sala y golpes sordos bajo los sellos. Voz reutilizada de la locución ya verificada del largo.

Uso: python3 viral_hp.py config.json [t …]   (con tiempos: solo fotogramas de prueba)
config: {"voz": locucion.wav, "linea": linea_tiempo.json, "desfase": 0.35 (s de la locución dentro del montaje),
         "tramos": [[a, b], …] en tiempo de montaje, "pausas": [s antes de cada tramo],
         "planos": [{"clip": carpeta de fotogramas, "hasta": s de salida, "vel": 1.0, "zoom": [1.0, 1.12]}],
         "sellos": [{"desde": s, "hasta": s, "lineas": [["TEXTO", "h|r"]], "y": 300, "golpe": true}],
         "etiqueta": "PUERTO HURRACO · 1984", "clave": [...], "cierre": [["¿QUIÉN", "h"], ["LA QUEMÓ?", "r"]],
         "salida": mp4}
Los tiempos de sellos y planos van en segundos del vertical.
"""
import os, sys, json, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fuentes')
f = lambda n, s: ImageFont.truetype(os.path.join(FD, n), s)
ELI = f('SpecialElite-Regular.ttf', 46)
HUESO = (240, 230, 210); LACRE = (200, 40, 34); OSCURO = (18, 15, 13)
COL = {'h': HUESO, 'r': LACRE}
W, H, FPS = 1080, 1920, 30


def palabras(cfg):
    """Palabras del vertical: cada tramo del largo se encadena tras su pausa."""
    lin = [p for fr in json.load(open(cfg['linea'])) for p in fr['palabras']]
    out, cursor, cortes = [], 0.0, []
    for (a, b), pausa in zip(cfg['tramos'], cfg.get('pausas', [0] * len(cfg['tramos']))):
        cursor += pausa
        cortes.append((cursor, a, b))
        out += [(w.strip(), s - a + cursor, e - a + cursor) for w, s, e in lin if s >= a - 0.01 and e <= b + 0.01]
        cursor += b - a
    return out, cortes, cursor


def audio(cfg, cortes, dur, sal):
    import audio_hp as A
    voz = A.leer(cfg['voz'])
    if voz.ndim == 1:
        voz = np.stack([voz, voz], 1)
    n = int((dur + 0.1) * A.SR)
    y = np.zeros((n, 2))
    d = cfg.get('desfase', 0.35)
    for t, a, b in cortes:
        i0, i1 = int((a - d) * A.SR), int((b - d) * A.SR)
        seg = voz[i0:i1].copy()
        k = int(0.012 * A.SR); seg[:k] *= np.linspace(0, 1, k)[:, None]; seg[-k:] *= np.linspace(1, 0, k)[:, None]
        j = int(t * A.SR); y[j:j + len(seg)] += seg[:n - j]
    sala = A.filtro(A.R.normal(0, 1, (n, 2)), 60, 900, 0.004)          # tono de sala, sin música
    y += sala
    for s in cfg['sellos']:
        if s.get('golpe'):
            g = A.golpe_sordo(0.55); j = int(s['desde'] * A.SR); y[j:j + len(g)] += g[:n - j]
    y /= max(1.0, np.abs(y).max() / 0.95)
    A.guardar(sal, y)


def cargar_plano(p):
    fs = sorted(x for x in os.listdir(p['clip']) if x.endswith('.jpg'))
    return [os.path.join(p['clip'], x) for x in fs]


def imagen_plano(p, lista, tl, dur):
    fps_src = 15
    x = p.get('inicio', 0) + tl * fps_src * p.get('vel', 1.0)     # fotograma fraccional: fundido entre vecinos
    i = min(int(x), len(lista) - 1); j = min(i + 1, len(lista) - 1)
    im = Image.open(lista[i]).convert('RGB')
    if j != i and x - int(x) > 0.05:
        im = Image.blend(im, Image.open(lista[j]).convert('RGB'), x - int(x))
    z0, z1 = p.get('zoom', [1.0, 1.1]); z = z0 + (z1 - z0) * min(1, tl / max(dur, 0.1))
    sw, sh = im.size
    ch = sh / z; cw = ch * 9 / 16
    cx = sw * p.get('cx', 0.5); cy = sh / 2
    caja = (int(max(0, cx - cw / 2)), int(cy - ch / 2), int(min(sw, cx + cw / 2)), int(cy + ch / 2))
    im = im.crop(caja).resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(p.get('sat', 0.75))
    im = ImageEnhance.Brightness(im).enhance(p.get('luz', 0.8))
    return im


VIGN = None


def vineta():
    global VIGN
    if VIGN is None:
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        VIGN = Image.fromarray((np.clip((r - 0.55) * 1.3, 0, 0.85) * 255).astype(np.uint8))
    return VIGN


def texto_ajustado(d, txt, tam, ancho):
    ft = f('EBGaramond-ExtraBold.ttf', tam)
    while d.textlength(txt, font=ft) > ancho:
        ft = f('EBGaramond-ExtraBold.ttf', ft.size - 6)
    return ft


def frame(cfg, planos, pal, t, dur_voz):
    # plano activo
    t0 = 0.0
    for p, lista in planos:
        if t < p['hasta'] or p is planos[-1][0]:
            im = imagen_plano(p, lista, t - t0, p['hasta'] - t0); break
        t0 = p['hasta']
    negro = Image.new('RGB', (W, H), (0, 0, 0))
    im = Image.composite(negro, im, vineta())
    d = ImageDraw.Draw(im, 'RGBA')
    # etiqueta del caso
    d.text((W / 2, 120), cfg['etiqueta'], font=ELI, fill=HUESO + (230,), anchor='ma')
    d.line([(W / 2 - 220, 185), (W / 2 + 220, 185)], fill=LACRE + (220,), width=4)
    # sellos (todo lo que se dice se ve)
    for s in cfg['sellos']:
        if s['desde'] <= t < s['hasta']:
            k = min(1, (t - s['desde']) / 0.12)
            esc = 1 + 0.25 * (1 - k)                                   # entra con golpe
            y = s.get('y', 330)
            for txt, c in s['lineas']:
                tam = int(s.get('tam', 150) * esc)
                ft = texto_ajustado(d, txt, tam, W - 90)
                d.text((W / 2 + 5, y + 6), txt, font=ft, fill=(0, 0, 0, int(200 * k)), anchor='ma')
                d.text((W / 2, y), txt, font=ft, fill=COL[c] + (int(255 * k),), anchor='ma')
                y += ft.size + 18
    # subtítulo de una palabra
    if t < dur_voz:
        for w, s, e in pal:
            if s - 0.03 <= t < max(e, s + 0.18):
                limpio = w.lower().strip('.,;:«»"¿?¡!')
                ft = texto_ajustado(d, w, 140, W - 120)
                col = LACRE if limpio in cfg.get('clave', []) else HUESO
                d.text((W / 2 + 4, 1440 + 5), w, font=ft, fill=(0, 0, 0), anchor='ma')
                d.text((W / 2, 1440), w, font=ft, fill=col, anchor='ma')
                break
    else:                                                               # cierre en bucle
        k = min(1, (t - dur_voz) / 0.3)
        d.rectangle([0, 0, W, H], fill=OSCURO + (int(215 * k),))
        y = 640
        for txt, c in cfg['cierre']:
            ft = texto_ajustado(d, txt, 150, W - 100)
            d.text((W / 2, y), txt, font=ft, fill=COL[c] + (int(255 * k),), anchor='ma'); y += ft.size + 30
        d.text((W / 2, y + 60), 'La historia completa, en el canal', font=ELI, fill=HUESO + (int(255 * k),), anchor='ma')
        d.text((W / 2, y + 130), 'Sigue el canal: hay más expedientes', font=ELI, fill=LACRE + (int(255 * k),), anchor='ma')
    return im


def main():
    cfg = json.load(open(sys.argv[1]))
    pal, cortes, dur_voz = palabras(cfg)
    from subtitulos_hp import comprobar; comprobar(pal, cfg.get('salida', ''))   # para si hay alfabeto fonético
    planos = [(p, cargar_plano(p)) for p in cfg['planos']]
    total = dur_voz + cfg.get('cola', 2.6)
    if len(sys.argv) > 2:
        for t in sys.argv[2:]:
            frame(cfg, planos, pal, float(t), dur_voz).save(cfg['salida'].replace('.mp4', f'_t{t}.jpg'), quality=88)
        return
    import audio_hp as A
    os.makedirs(os.path.dirname(cfg['salida']), exist_ok=True)
    wav = cfg['salida'].replace('.mp4', '.wav')
    audio(cfg, cortes, total, wav)
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-i', wav, '-c:v', 'libx264', '-preset', 'medium', '-crf', '19',
                          '-pix_fmt', 'yuv420p', '-af', A.AF_LIMITE, '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart',
                          cfg['salida']], stdin=subprocess.PIPE)
    for i in range(int(total * FPS)):
        p.stdin.write(frame(cfg, planos, pal, i / FPS, dur_voz).tobytes())
    p.stdin.close(); p.wait()
    os.remove(wav)
    print(cfg['salida'], round(total, 1), 's')


if __name__ == '__main__':
    main()
