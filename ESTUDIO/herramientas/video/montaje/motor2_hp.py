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
    a = S.BancoHP._grado(a)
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
