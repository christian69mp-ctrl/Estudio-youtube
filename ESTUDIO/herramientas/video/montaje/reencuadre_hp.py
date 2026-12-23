"""Reencuadre inteligente 16:9 → 9:16 (D-ESTUDIO-042 §6): la ventana vertical sigue el foco de la acción, no el centro.

Foco por fotograma = centro de masa horizontal de (movimiento × 2 + bordes/texto × 0,5 + rojo lacre × 8),
medido en una versión reducida; después se suaviza (media móvil centrada + límite de velocidad) para que la cámara
virtual no tiemble, y se recorta a 1080x1920 con fondo propio si hace falta.
Uso: python3 reencuadre_hp.py entrada.mp4 salida.mp4 [--desde s] [--hasta s]
"""
import sys, subprocess, json
import numpy as np


def leer_reducido(src, t0, t1, w=192, h=108, fps=10):
    cmd = ['ffmpeg', '-loglevel', 'error', '-ss', str(t0), '-to', str(t1), '-i', src, '-vf', f'fps={fps},scale={w}:{h}',
           '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.float32)


def focos(fr):
    g = fr.mean(-1)
    mov = np.zeros_like(g); mov[1:] = np.abs(np.diff(g, axis=0))
    bor = np.abs(np.diff(g, axis=2, prepend=g[:, :, :1])) + np.abs(np.diff(g, axis=1, prepend=g[:, :1, :]))
    rojo = np.clip(fr[..., 0] - np.maximum(fr[..., 1], fr[..., 2]) - 40, 0, None)
    peso = mov * 2 + bor * 0.5 + rojo * 8
    col = peso.sum(1) + 1e-3                                       # por columnas
    xs = np.arange(col.shape[1])
    return (col * xs).sum(1) / col.sum(1) / col.shape[1]          # 0-1


def suavizar(f, fps=10, ventana=1.2, vmax=0.12):
    k = max(1, int(ventana * fps))
    pad = np.pad(f, (k, k), mode='edge')
    m = np.convolve(pad, np.ones(2 * k + 1) / (2 * k + 1), mode='same')[k:-k]
    out = [m[0]]
    for v in m[1:]:                                                # límite de velocidad de la cámara virtual
        out.append(out[-1] + np.clip(v - out[-1], -vmax / fps, vmax / fps))
    return np.array(out)


def reencuadrar(src, dst, t0=0, t1=None):
    if t1 is None:
        t1 = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                                  capture_output=True, text=True).stdout)
    f = suavizar(focos(leer_reducido(src, t0, t1)))
    # ventana 9:16 de la altura completa (607 px de ancho sobre 1080), centrada en el foco y sin salirse
    cw = 1080 * 9 / 16
    cx = np.clip(f * 1920, cw / 2, 1920 - cw / 2) - cw / 2
    # expresión de recorte por tramos de 0,1 s para ffmpeg (sendcmd sería más fino; esto basta y es robusto)
    pts = ';'.join(f'{i / 10:.1f} crop x {x:.0f};' for i, x in enumerate(cx)).rstrip(';')
    cmds = '\n'.join(f'{i / 10:.1f} crop x {x:.0f};' for i, x in enumerate(cx))
    open(dst + '.cmd', 'w').write(cmds)
    vf = f"sendcmd=f='{dst}.cmd',crop={cw:.0f}:1080:{cx[0]:.0f}:0,scale=1080:1920:flags=lanczos"
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(t0), '-to', str(t1), '-i', src, '-vf', vf,
                    '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', dst], check=True)
    import os; os.remove(dst + '.cmd')
    return dst


if __name__ == '__main__':
    a = sys.argv[1:]
    op = lambda k: float(a[a.index(k) + 1]) if k in a else None
    print(reencuadrar(a[0], a[1], op('--desde') or 0, op('--hasta')))
