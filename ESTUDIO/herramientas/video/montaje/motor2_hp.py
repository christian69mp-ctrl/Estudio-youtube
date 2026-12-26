"""Motor 2.0 de HistoriasProhibidas para LARGOS enteros (D-ESTUDIO-042/043). Se importa después de estilo_hp y grafismo_hp.

Añade al MotorHP:
  - hp_video: reproduce una toma 3D (carpeta de fotogramas a 60 fps de hp3d/render.js) a pantalla completa, con la
    misma gradación sepia que el banco, desenfoque de movimiento (mezcla de dos fotogramas) y el aviso «RECREACIÓN».
  - Empuje de cámara en todo rótulo central que dure más de 4 s (ningún plano quieto > 4 s): zoom lento 1,00 → 1,06
    con deriva lateral, para que las hojas, recortes y preguntas no se queden congeladas.
Uso en montar.py:  import motor2_hp as M2;  mo = M2.MotorHP2(...mismos argumentos que MotorHP...)
"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance
import motor as M
import estilo_hp as S
import grafismo_hp as G  # noqa: F401  (registra hp_plano, hp_cronologia, hp_expediente, hp_parallax)

W, H = S.W, S.H
_LISTAS = {}


def _lista(carpeta):
    if carpeta not in _LISTAS:
        _LISTAS[carpeta] = sorted(os.path.join(carpeta, f) for f in os.listdir(carpeta) if f.endswith('.jpg'))
    return _LISTAS[carpeta]


def video(img, u, D, p):
    """p: carpeta (fotogramas f_00000.jpg a 60 fps), fps=60, nota."""
    fs = _lista(p['carpeta']); fps = p.get('fps', 60)
    i = min(int(u * fps), len(fs) - 1); j = min(i + 1, len(fs) - 1)
    a = Image.open(fs[i]).convert('RGB')
    if j != i:
        a = Image.blend(a, Image.open(fs[j]).convert('RGB'), 0.5)          # desenfoque de movimiento
    if a.size != (W, H):
        a = a.resize((W, H), Image.BICUBIC)
    a = ImageEnhance.Brightness(a).enhance(p.get('luz', 1.35))
    if p.get('grado', True):
        a = S.BancoHP._grado(a)                                            # grado=False: logo con su color
    d = ImageDraw.Draw(a)
    d.text((W - 60, H - 40), p.get('nota', 'RECREACIÓN · ESQUEMA, NO A ESCALA'), font=S.F(S.CPB, 24), fill=S.HUESO, anchor='rs')
    k = S.fade(u, D, 0.01, 0.25)
    return a if k >= 1 else Image.blend(img.convert('RGB'), a, k)


M.ANIM['hp_video'] = video
M.CENTRALES |= {'hp_video'}

QUIETOS = {'hp_consta', 'hp_recorte', 'hp_pregunta', 'hp_final', 'hp_palabra', 'hp_cifra', 'hp_croquis'}


class MotorHP2(S.MotorHP):
    def frame(self, t):
        a = super().frame(t)
        largo = [e for e in self.ev if e['tipo'] in QUIETOS and e['t0'] <= t < e['t1'] and e['t1'] - e['t0'] > 4.0]
        if not largo:
            return a
        e = largo[-1]; k = M.ease(min(1, (t - e['t0']) / (e['t1'] - e['t0'])))
        z = 1 + 0.06 * k; dx = 0.012 * math.sin(k * math.pi) * (1 if int(e['t0']) % 2 else -1)
        cw, ch = W / z, H / z
        x0 = (W - cw) / 2 + dx * W; y0 = (H - ch) / 2
        im = Image.fromarray(a).crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BICUBIC)
        return np.asarray(im)


# ------------------------------------------------------------------ MESA DEL EXPEDIENTE 3D (D-ESTUDIO-047, novedad 3D)
# Cualquier rótulo 2D (expediente, cronología, plano, hoja «lo que consta», pregunta…) se dibuja como antes y se incrusta
# con perspectiva real en la hoja de una mesa 3D renderizada (hp3d/mesas/*), con la luz de la lámpara de la escena
# (multiplicando por la luminancia de la hoja), desenfoque de profundidad fuera de la hoja y cámara siempre en movimiento.
import json as _json
from PIL import ImageFilter as _IF
MESAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hp3d', 'mesas')
_ESQ = {}


def _coef(dst, src):
    """Coeficientes de Image.transform(PERSPECTIVE) que llevan el cuadrilátero dst (salida) al rectángulo src (entrada)."""
    A = []; B = []
    for (x, y), (X, Y) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -X * x, -X * y], [0, 0, 0, x, y, 1, -Y * x, -Y * y]]; B += [X, Y]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def mesa(img, u, D, p):
    """p: tipo (rótulo 2D a incrustar), p (sus parámetros), plato ('mesa_a'…), fps=30."""
    pl = os.path.join(MESAS, p.get('plato', 'mesa_a'))
    if pl not in _ESQ:
        _ESQ[pl] = _json.load(open(os.path.join(pl, 'esquinas.json')))
    fs = _lista(pl); n = len(fs); k = int(u * p.get('fps', 30)) % (2 * n - 2)
    k = k if k < n else 2 * n - 2 - k
    plato = Image.open(fs[k]).convert('RGB')
    g = M.ANIM[p['tipo']](Image.new('RGB', (W, H), S.PAPEL), u, D, p.get('p', {})).convert('RGB')
    q = _ESQ[pl][k]
    warp = g.transform((W, H), Image.PERSPECTIVE, _coef(q, [(0, 0), (W, 0), (W, H), (0, H)]), Image.BICUBIC)
    mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).polygon([tuple(c) for c in q], fill=255)
    luz = np.asarray(plato.convert('L')).astype(np.float32) / 235.0                       # sombra y caída de la lámpara
    w = np.asarray(warp).astype(np.float32) * np.clip(luz, 0.35, 1.08)[..., None]
    fondo = S.BancoHP._grado(plato.filter(_IF.GaussianBlur(3.2)))                         # profundidad de campo
    out = Image.composite(Image.fromarray(np.clip(w, 0, 255).astype(np.uint8)), fondo, mask.filter(_IF.GaussianBlur(1.2)))
    a = S.fade(u, D, 0.01, 0.25)
    return out if a >= 1 else Image.blend(img.convert('RGB'), out, a)


M.ANIM['hp_mesa'] = mesa
M.CENTRALES |= {'hp_mesa'}


def final3d(img, u, D, p):
    """Pantalla final con FONDO 3D VIVO (diorama en movimiento, ida y vuelta) detrás de los huecos FIJOS de la pantalla
    final de YouTube: vídeo a la izquierda (140,340 · 960x540) y suscripción a la derecha. Los huecos no se mueven
    (no está en QUIETOS: sin empuje de cámara). p: carpeta (fotogramas), fps=15, sub."""
    fs = _lista(p['carpeta']); n = len(fs); k = int(u * p.get('fps', 15)) % (2 * n - 2); k = k if k < n else 2 * n - 2 - k
    a = Image.open(fs[k]).convert('RGB')
    if a.size != (W, H):
        a = a.resize((W, H), Image.BICUBIC)
    a = S.BancoHP._grado(ImageEnhance.Brightness(a).enhance(p.get('luz', 1.2)))
    a = Image.blend(a, Image.new('RGB', (W, H), S.CARBON), 0.45)
    L, d = S.capa(); al = int(255 * S.ease(S.cl(u / 0.8)))
    d.text((140, 160), 'SIGUIENTE EXPEDIENTE', font=S.F(S.GAR, 86), fill=S.HUESO + (al,))
    d.text((140, 270), p.get('sub', 'LA ESPAÑA MALDITA'), font=S.F(S.CPB, 40), fill=S.LACRE + (al,))
    d.rectangle([140, 340, 140 + 960, 340 + 540], fill=(0, 0, 0, int(al * 0.55)), outline=S.HUESO + (al,), width=5)
    d.ellipse([1330, 400, 1730, 800], fill=(0, 0, 0, int(al * 0.45)), outline=S.LACRE + (al,), width=6)
    d.text((1530, 860), 'SUSCRÍBETE', font=S.F(S.GAR, 62), fill=S.HUESO + (al,), anchor='mm')
    if p.get('nota'):
        d.text((W - 60, H - 40), p['nota'], font=S.F(S.CPB, 24), fill=S.HUESO + (al,), anchor='rs')
    out = S.pegar(a, L)
    kf = S.fade(u, D, 0.01, 0.4)
    return out if kf >= 1 else Image.blend(img.convert('RGB'), out, kf)


M.ANIM['hp_final3d'] = final3d
M.CENTRALES |= {'hp_final3d'}
