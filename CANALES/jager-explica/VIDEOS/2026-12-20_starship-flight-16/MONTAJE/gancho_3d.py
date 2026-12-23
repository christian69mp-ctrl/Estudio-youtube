"""Starship 16 · gancho con el motor 2.0 (3D real con three.js + acabado). 15,9 s en 16:9, 3 variantes de 0–3 s y reencuadre vertical.
Uso: python3 gancho_3d.py"""
import os, sys, json, math, subprocess
sys.path.insert(0, '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim3d'); sys.path.insert(0, '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim')
from acabado import *
from cuaderno import *
VID = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SAL = os.path.join(VID, 'MONTAJE', 'SALIDA'); A3 = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim3d'
VOZ = os.path.join(VID, 'AUDIO', 'resultado.mp3'); W, H = 1920, 1080
PAL = json.load(open(os.path.join(VID, 'AUDIO', 'palabras_resultado.json')))
def pop(t, t0, d=0.35): u = (t - t0) / d; return 0 if u < 0 else (1.25 - 0.25 * min(1, (u - 1) / 0.6) if u >= 1 else 0.3 + 0.95 * ease(u))
def overlay(img, t, variante='A'):
    d = ImageDraw.Draw(img)
    pill(img, 'RECREACIÓN', 1760, 990, FB(30), BLANCO, NEGRO)
    if t < 2.6:
        if variante == 'C': contador(img, min(22.5, 22.5 * ease(t / 1.6)), '{:.1f}', W / 2, 60, FB(84), col=AMARILLO, coma=True, sufijo=' h EN EL ESPACIO')
        if t > 1.9: pill(img, '¡ATRAPADA!', W / 2, 230 if variante == 'C' else 80, FB(120), CORAL, BLANCO, rot=-3, escala=pop(t, 1.9))
    elif t < 3.9: pill(img, 'STARSHIP · VUELO 16', W / 2 - 300 * (1 - ease((t - 2.6) / 0.4)), 90, FB(84), AMARILLO, rot=-2)
    elif t < 7.4:
        pill(img, 'LUNES 21/12 · TEXAS', W / 2, 70, FB(76), AMARILLO, rot=-2)
        if t > 5.6:
            s = 389 * ease((t - 5.6) / 1.7); contador(img, 0, 'T+ {}:{:02d}'.format(int(s // 60), int(s % 60)), W / 2, 190, FB(110), col=CORAL)
    elif t < 9.6:
        contador(img, 0, 'T+ 6:29', W / 2, 70, FB(96), col=CORAL)
        if t > 8.95: pill(img, 'PROPULSOR ATRAPADO', W / 2, 200, FB(96), VERDE, BLANCO, rot=2, escala=pop(t, 8.95))
    elif t < 11.7: pill(img, '4ª CAPTURA DE UN PROPULSOR', W / 2, 80, FB(76), TINTA, BLANCO, rot=-1.5)
    else:
        contador(img, 22.5 * ease((t - 12.2) / 3.0), '{:.1f}', W / 2, 80, FB(120), col=AMARILLO, coma=True, sufijo=' HORAS')
    subt_karaoke(img, PAL, t, 900, W, grande=96, peq=70)
def overlay_v(img, t):
    Wv = 1080; pill(img, 'RECREACIÓN', 930, 1800, FB(30), BLANCO, NEGRO)
    if t < 2.6:
        if t > 1.9: pill(img, '¡ATRAPADA!', Wv / 2, 260, FB(120), CORAL, BLANCO, rot=-3, escala=pop(t, 1.9))
    elif t < 3.9: pill(img, 'STARSHIP · VUELO 16', Wv / 2, 260, FB(70), AMARILLO, rot=-2)
    elif t < 7.4:
        pill(img, 'LUNES · TEXAS', Wv / 2, 240, FB(80), AMARILLO, rot=-2)
        if t > 5.6: s = 389 * ease((t - 5.6) / 1.7); contador(img, 0, 'T+ {}:{:02d}'.format(int(s // 60), int(s % 60)), Wv / 2, 380, FB(110), col=CORAL)
    elif t < 9.6:
        contador(img, 0, 'T+ 6:29', Wv / 2, 240, FB(110), col=CORAL)
        if t > 8.95: pill(img, 'PROPULSOR', Wv / 2, 400, FB(96), VERDE, BLANCO, rot=2, escala=pop(t, 8.95))
    elif t < 11.7: pill(img, '4ª CAPTURA', Wv / 2, 260, FB(96), TINTA, BLANCO, rot=-1.5)
    else: contador(img, 22.5 * ease((t - 12.2) / 3.0), '{:.1f}', Wv / 2, 240, FB(130), col=AMARILLO, coma=True, sufijo=' h')
    subt_karaoke(img, PAL, t, 1450, Wv, grande=92, peq=64)
def foco(t):   # centro de la acción (fracción del ancho): la nave/propulsor está a la derecha de la torre
    return 0.55 if t < 11.7 else 0.5
EV = [(1.95, 'golpe'), (2.55, 'whoosh'), (3.85, 'whoosh'), (3.9, 'rumor', 3.5), (7.35, 'whoosh'), (8.95, 'golpe'), (9.55, 'whoosh'), (11.65, 'whoosh')]
if __name__ == '__main__':
    componer(os.path.join(A3, 'fotogramas', 'gancho'), lambda im, t: overlay(im, t, 'A'), VOZ, 0, 15.9, EV, os.path.join(SAL, 'starship_gancho_DESPUES_3d_16x9.mp4'))
    for v in 'ABC':
        fd = os.path.join(A3, 'fotogramas', 'gancho' if v == 'A' else 'gancho_' + v)
        componer(fd, lambda im, t, v=v: overlay(im, t, v), VOZ, 0, 3.0, [e for e in EV if e[0] < 3], os.path.join(SAL, f'starship_gancho_0-3s_variante_{v}.mp4'))
    componer(os.path.join(A3, 'fotogramas', 'gancho'), overlay_v, VOZ, 0, 15.9, EV, os.path.join(SAL, 'starship_gancho_DESPUES_3d_9x16_reencuadre.mp4'), recorte=foco)
    print('listo')
