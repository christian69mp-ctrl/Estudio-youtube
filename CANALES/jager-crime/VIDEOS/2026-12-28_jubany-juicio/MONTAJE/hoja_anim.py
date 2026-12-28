"""Hoja de contactos de las 9 animaciones con acabado (3 fotogramas por pieza) → MONTAJE/hoja_animaciones.png"""
import sys, os, time
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anim_jubany as A
from acabado_papel import con_acabado
D = 5.0; T = [0.8, 2.4, 4.2]; tw, th = 480, 270
names = list(A.FUNCS); sh = Image.new('RGB', (tw * 3 + 160, th * len(names)), (12, 10, 9)); d = ImageDraw.Draw(sh)
t0 = time.time()
for r, n in enumerate(names):
    g = con_acabado(A.FUNCS[n], seed=r)
    d.text((8, r * th + th // 2), n, fill=(230, 200, 190))
    for c, u in enumerate(T):
        im = g(None, u, D, {}).resize((tw, th)); sh.paste(im, (160 + c * tw, r * th))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hoja_animaciones.png'); sh.save(out, optimize=True)
print(out, round(time.time() - t0, 1), 's')
