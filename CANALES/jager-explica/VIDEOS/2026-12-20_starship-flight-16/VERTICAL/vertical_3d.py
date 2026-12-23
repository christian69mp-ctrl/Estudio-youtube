"""Starship 16 · vertical del RESULTADO rehecho en 3D (D-ESTUDIO-047). Misma voz (resultado.mp3), 0 créditos.
Cámara 3D real a 1080×1920 (no es un recorte): mundo de Starbase (starship.html) + escenas del largo (starship_largo.html).
Uso: python3 vertical_3d.py [render|montar]"""
import os, sys, json, subprocess
sys.path.insert(0, '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim3d'); sys.path.insert(0, '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim')
import acabado as A
from cuaderno import FB, subt_karaoke, pill, contador, CORAL, AMARILLO, BLANCO, NEGRO
from PIL import ImageDraw
AN = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim3d'
VID = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FR = os.path.join(AN, 'fotogramas', 'starship_vertical3d'); SAL = os.path.join(VID, 'VERTICAL', 'SALIDA_3D'); os.makedirs(SAL, exist_ok=True)
VOZ = os.path.join(VID, 'AUDIO', 'resultado.mp3')
PAL = [[w['text'] if isinstance(w, dict) else w[0], w['start'] if isinstance(w, dict) else w[1], w['end'] if isinstance(w, dict) else w[2]] for w in json.load(open(os.path.join(VID, 'AUDIO', 'palabras_resultado.json')))]
# Tramos sincronizados con la voz (segundos de resultado.mp3)
L = [dict(html='starship.html', escena='', desde=0, dur=13.8),                    # captura de la nave, despegue, captura del propulsor, al espacio
     dict(html='starship_largo.html', escena='orbita', desde=0.5, dur=5.7),        # 22,5 h en órbita, 24 satélites
     dict(html='starship_largo.html', escena='reentrada', desde=3.0, dur=2.1),     # «volvió a Starbase»
     dict(html='starship_largo.html', escena='captura_dia', desde=3.6, dur=2.2),   # «la torre la atrapó también»
     dict(html='starship_largo.html', escena='captura_dia', desde=0.4, dur=3.9),   # «en el vuelo anterior atraparon la nave…»
     dict(html='starship_largo.html', escena='escala', desde=2.0, dur=2.3),        # «han vuelto las dos partes»
     dict(html='starship_largo.html', escena='motores33', desde=1.5, dur=3.7),     # «lo que vuelve, se puede volver a usar»
     dict(html='starship.html', escena='', desde=0.2, dur=2.3)]                    # cierre en la captura
DUR = sum(x['dur'] for x in L)


def render():
    json.dump(L, open('/tmp/claude-0/s/559610332127/scratchpad/lista_vertical.json', 'w'))
    subprocess.run(['node', 'render_lista.js', '/tmp/claude-0/s/559610332127/scratchpad/lista_vertical.json', FR, '1080', '1920', '25'], check=True, cwd=AN)


CIFRAS = [(6.0, 9.4, '6,5 MIN', CORAL), (15.8, 17.6, '22,5 HORAS', AMARILLO), (17.8, 19.4, '24 SATÉLITES', AMARILLO), (24.0, 27.6, 'VUELO 15: SIN PROPULSOR', CORAL), (28.0, 30.0, 'VUELO 16: LAS DOS', AMARILLO)]


def overlay(img, t):
    d = ImageDraw.Draw(img)
    if t < 2.7:
        pill(img, 'ATRAPARON', 540, 260, FB(120), CORAL, BLANCO, rot=-2); pill(img, 'LA NAVE', 540, 430, FB(120), CORAL, BLANCO, rot=2)
    for a, b, s, col in CIFRAS:
        if a <= t < b: pill(img, s, 540, 300, FB(96 if len(s) < 12 else 70), col, NEGRO if col == AMARILLO else BLANCO, escala=min(1.0, 0.6 + (t - a) * 2))
    if t > DUR - 2.3:
        pill(img, 'JAGER EXPLICA', 540, 300, FB(100), AMARILLO, NEGRO)
    subt_karaoke(img, PAL, t, 1380, 1080, grande=104, peq=74)
    d.text((1080 - 190, 1920 - 70), 'Recreación', font=FB(30), fill=(255, 255, 255, 220))


def montar():
    ev = [(0.0, 'golpe'), (3.9, 'whoosh'), (3.9, 'rumor', 3.5), (8.8, 'golpe'), (13.8, 'whoosh'), (19.5, 'whoosh'), (21.6, 'whoosh'), (22.6, 'golpe'), (23.8, 'whoosh'),
          (27.7, 'whoosh'), (30.0, 'whoosh'), (30.0, 'rumor', 3.5), (33.7, 'golpe')] + [(a, 'tic') for a, *_ in CIFRAS]
    out = os.path.join(SAL, 'starship16_vertical_resultado_3D.mp4')
    A.componer(FR, overlay, VOZ, 0, DUR, ev, out)
    print('listo', out)


if __name__ == '__main__':
    {'render': render, 'montar': montar}[sys.argv[1] if len(sys.argv) > 1 else 'render']()
