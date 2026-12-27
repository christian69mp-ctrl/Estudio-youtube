"""Auditoría de marcas legibles (navieras, logos) en el material de puerto de Alcasec 2.
OCR (RapidOCR) sobre 1 fotograma por segundo a 1920×1080, es decir, lo que verá el espectador.
Marca como «MARCA» cualquier texto que coincida con una naviera o empresa conocida y como «TEXTO» cualquier otro texto legible
(se revisa a ojo). Escribe AUDITORIA_MARCAS.md y marcas.json (tramos que hay que excluir).
Uso: python3 auditoria_marcas.py
"""
import os, re, json, glob, subprocess
import numpy as np
from rapidocr_onnxruntime import RapidOCR

AQUI = os.path.dirname(os.path.abspath(__file__))
PATRONES = ['PUERTO', 'GRUAS', 'BARCO', 'CAMION', 'CONT', 'ESTIBADOR', 'LANCHA', 'BARCELONA', 'PUERTO2', 'PUERTO_N']
FOTOS = ['BCN_PUERTO', 'BCN_PUERTO2', 'PUERTO_NOCHE_F']
MARCAS = ['MAERSK', 'MSC', 'CMA', 'CGM', 'APL', 'COSCO', 'EVERGREEN', 'HAPAG', 'LLOYD', 'ONE', 'ZIM', 'YANG', 'MING', 'HMM', 'HYUNDAI', 'OOCL', 'CHINA',
          'TRITON', 'TEXTAINER', 'SEACO', 'CAI', 'HAMBURG', 'SUD', 'NYK', 'MOL', 'UASC', 'WAN', 'HAI', 'CRONOS', 'TAL', 'FLORENS', 'BEACON', 'SEALAND',
          'HANJIN', 'KLINE', 'PIL', 'ARKAS', 'GRIMALDI', 'BALEARIA', 'TRASMED', 'DHL', 'FEDEX', 'UPS', 'SCHENKER', 'KUEHNE', 'NAGEL']
ocr = RapidOCR()


def fotogramas(ruta):
    if ruta.endswith('.jpg'):
        from PIL import Image
        im = Image.open(ruta).convert('RGB'); im.thumbnail((1920, 1080)); yield 0.0, np.asarray(im); return
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', ruta], capture_output=True, text=True).stdout or 0)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', ruta, '-vf', 'fps=1,scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    t = 0
    while True:
        b = p.stdout.read(1920 * 1080 * 3)
        if len(b) < 1920 * 1080 * 3: break
        yield float(t), np.frombuffer(b, np.uint8).reshape(1080, 1920, 3); t += 1
    p.wait()


def main():
    rutas = sorted(f for f in glob.glob(os.path.join(AQUI, 'clips', '*.mp4')) if any(os.path.basename(f).startswith(x + '_') for x in PATRONES))
    rutas += sorted(f for f in glob.glob(os.path.join(AQUI, 'fotos', '*.jpg')) if any(os.path.basename(f).startswith(x + '_') for x in FOTOS))
    res = {}
    for r in rutas:
        hall = []
        for t, fr in fotogramas(r):
            out, _ = ocr(fr)
            for box, txt, conf in (out or []):
                txt_n = re.sub(r'[^A-Z0-9]', '', txt.upper())
                if float(conf) < 0.6 or len(txt_n) < 2: continue
                tipo = 'MARCA' if any(m == txt_n or (len(m) >= 4 and m in txt_n) for m in MARCAS) else 'TEXTO'
                h = max(p[1] for p in box) - min(p[1] for p in box)
                hall.append(dict(t=t, texto=txt, tipo=tipo, conf=round(float(conf), 2), alto_px=int(h)))
        res[os.path.basename(r)] = hall
        print(os.path.basename(r), sum(1 for h in hall if h['tipo'] == 'MARCA'), 'marcas', len(hall), 'textos', flush=True)
    json.dump(res, open(os.path.join(AQUI, 'marcas.json'), 'w'), ensure_ascii=False, indent=1)
    L = ['# Auditoría de marcas legibles · material de puerto de Alcasec 2', '',
         'OCR a 1 fotograma por segundo, a 1920×1080 (el tamaño al que lo verá el espectador). «MARCA» = naviera o empresa conocida; «TEXTO» = otro texto legible, revisado a ojo.', '',
         '| Archivo | Veredicto | Marcas (segundo · texto) | Otros textos |', '|---|---|---|---|']
    for k, h in res.items():
        m = [x for x in h if x['tipo'] == 'MARCA']; o = [x for x in h if x['tipo'] == 'TEXTO']
        ver = 'EXCLUIR tramos' if m else ('revisar textos' if o else 'limpio')
        L.append(f"| {k} | {ver} | {' · '.join(f'{x['t']:.0f}s {x['texto']}' for x in m[:8])} | {' · '.join(f'{x['t']:.0f}s {x['texto']}' for x in o[:6])} |")
    open(os.path.join(AQUI, 'AUDITORIA_MARCAS.md'), 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
