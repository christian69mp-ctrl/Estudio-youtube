"""Piezas comunes del motor 2.0 para los largos (D-ESTUDIO-047).
- arreglar(palabras, video_dir): corrige lo que Whisper transcribe mal en el karaoke (AUDIO/arreglos_karaoke.json).
- pantalla_final_3d(...): pantalla final con fondo 3D vivo (fotogramas del último tramo en ida y vuelta, con zoom lento),
  oscurecido, y los huecos de YouTube en el mismo sitio que la versión de papel (vídeo a la izquierda, suscripción a la derecha)."""
import os, json, glob
from PIL import Image, ImageDraw, ImageEnhance
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'anim'))
from cuaderno import FB


def arreglar(pal, video_dir):
    f = os.path.join(video_dir, 'AUDIO', 'arreglos_karaoke.json')
    a = json.load(open(f)) if os.path.exists(f) else {}
    out = []
    for w, s, e in pal:
        base = w.rstrip('.,;:!?»'); sig = w[len(base):]
        out.append([a.get(base, base) + sig, s, e])
    import re
    malas = [w for w, _, _ in out if re.search(r'[/ˈˌːɒəʃʒθðŋɪʊʌæɔɑɛɜɐʔ]', w)]
    if malas:   # control (alerta del 25/12): nada de alfabeto fonético en el karaoke
        raise SystemExit(f'Karaoke con caracteres fonéticos: {malas[:5]}. Corrige AUDIO/arreglos_karaoke.json')
    return out


_fondo = {}


def pantalla_final_3d(t, t_ini, carpeta, W=1920, H=1080, puente='', fps=25):
    if carpeta not in _fondo:
        _fondo[carpeta] = sorted(glob.glob(os.path.join(carpeta, '*.jpg')))
    fs = _fondo[carpeta]; n = len(fs)
    i = int((t - t_ini) * fps)                          # en ida y vuelta
    i = i % (2 * n - 2) if n > 1 else 0; i = i if i < n else 2 * n - 2 - i
    img = Image.open(fs[i]).convert('RGB')
    z = 1.12 + 0.18 * min(1.0, (t - t_ini) / 16)          # acercamiento continuo y barrido lateral: la cámara nunca se para
    cw, ch = W / z, H / z; u = ((t - t_ini) * 0.3) % 2; dx = (W - cw) * (u if u < 1 else 2 - u)   # barrido lineal de ida y vuelta (sin parones)
    img = img.resize((W, H), Image.BICUBIC, box=(dx, (H - ch) / 2, dx + cw, (H + ch) / 2))
    img = ImageEnhance.Brightness(img).enhance(0.62).convert('RGBA')
    d = ImageDraw.Draw(img)
    f = FB(90); d.text((220, 90), 'SIGUIENTE EXPERIMENTO', font=f, fill=(255, 255, 255))
    d.rectangle([220, 200, 220 + f.getlength('SIGUIENTE EXPERIMENTO'), 214], fill=(255, 212, 0))
    d.rounded_rectangle([220, 330, 1100, 825], 18, outline=(255, 255, 255), width=5)
    d.text((240, 845), puente, font=FB(48), fill=(255, 255, 255))
    d.ellipse([1350, 420, 1650, 720], outline=(255, 90, 78), width=6)
    d.text((1395, 740), 'suscríbete', font=FB(48), fill=(255, 90, 78))
    d.text((W - 230, H - 52), 'Recreación', font=FB(24), fill=(255, 255, 255, 220))
    return img.convert('RGB')
