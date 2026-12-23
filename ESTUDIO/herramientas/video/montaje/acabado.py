"""Acabado de cine (Motor 2.0): LUT fijo por canal, reencuadre inteligente a vertical.

  python3 acabado.py lut codigo_mafia                 → datos/lut_codigo_mafia.cube
  python3 acabado.py aplicar entrada.mp4 salida.mp4   → etalonaje con el LUT del canal (audio intacto)
  python3 acabado.py vertical entrada.mp4 salida.mp4 [t0 t1] → 9:16 siguiendo el foco de la acción (no recorte fijo)
"""
import os, sys, subprocess, json
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
LUT = os.path.join(AQUI, 'datos', 'lut_codigo_mafia.cube')


def lut_codigo_mafia(ruta=LUT, n=33):
    """Código Mafia: contraste en S, sombras frías (azul petróleo), altas luces cálidas, saturación 0,92."""
    with open(ruta, 'w') as f:
        f.write('TITLE "Codigo Mafia"\nLUT_3D_SIZE %d\n' % n)
        for b in range(n):
            for g in range(n):
                for r in range(n):
                    c = np.array([r, g, b], float) / (n - 1)
                    lum = c @ [0.2126, 0.7152, 0.0722]
                    c = lum + (c - lum) * 0.92                                  # saturación
                    c = 0.5 + (c - 0.5) * 1.08                                  # contraste
                    c = c + 0.035 * np.sin(np.pi * (c - 0.5)) * 0                # (reservado)
                    s = np.clip(1 - lum / 0.45, 0, 1); h = np.clip((lum - 0.55) / 0.45, 0, 1)
                    c = c + s * np.array([-0.025, 0.01, 0.035]) + h * np.array([0.03, 0.012, -0.025])
                    c = np.clip(c, 0, 1)
                    f.write('%.5f %.5f %.5f\n' % tuple(c))
    return ruta


def aplicar(ent, sal, crf=19):
    if not os.path.exists(LUT):
        lut_codigo_mafia()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', ent, '-vf', f"lut3d='{LUT}'", '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(crf),
                    '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', sal], check=True)
    return sal


def _foco(ent, t0, t1, fps=6):
    """x del foco (0-1) muestreado a 6 fps: energía de bordes + movimiento entre fotogramas, por columnas."""
    w, h = 320, 180
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(t0), '-t', str(t1 - t0), '-i', ent, '-vf', f'fps={fps},scale={w}:{h},format=gray', '-f', 'rawvideo', '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
    xs = []; prev = None; col = np.arange(w)
    for f in fr:
        gx = np.abs(np.diff(f, axis=1, prepend=f[:, :1])); gy = np.abs(np.diff(f, axis=0, prepend=f[:1]))
        e = (gx + gy)[20:-40]                                  # sin la franja de subtítulos
        m = np.abs(f - prev)[20:-40] * 3 if prev is not None else 0
        p = (e + m).sum(axis=0) + 1e-3
        p = p ** 2
        xs.append(float((p * col).sum() / p.sum()) / w); prev = f
    xs = np.array(xs) if xs else np.array([0.5])
    # suavizado (media móvil ~1,5 s) y límites para que la ventana no salga del cuadro
    k = max(1, int(fps * 1.5)); xs = np.convolve(np.pad(xs, k, mode='edge'), np.ones(2 * k + 1) / (2 * k + 1), mode='same')[k:-k]
    return xs, fps


def vertical(ent, sal, t0=0.0, t1=None):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', ent], capture_output=True, text=True).stdout)
    t1 = t1 or dur
    xs, fps = _foco(ent, t0, t1)
    cw = 1080 * 9 / 16 * 1.0                                  # ancho de la ventana en el original 1920x1080 (607,5 px)
    half = cw / 2 / 1920
    xs = np.clip(xs, half, 1 - half)
    # comandos por tiempo (sendcmd) que mueven la ventana de recorte; interpolados a 30 fps para que no salte
    tt = np.arange(0, (len(xs)) / fps, 1 / 30)
    xi = np.interp(tt, np.arange(len(xs)) / fps, (xs - half) * 1920)
    with open(sal + '.cmd.txt', 'w') as f:
        for t, x in zip(tt, xi):
            f.write(f"{t:.4f} crop@c x {x:.1f};\n")
    json.dump([float(v) for v in xs], open(sal + '.foco.json', 'w'))
    fil = f"sendcmd=f='{sal}.cmd.txt',crop@c=608:1080:{xi[0]:.1f}:0,scale=1080:1920:flags=lanczos"
    open(sal + '.filtro.txt', 'w').write(fil)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t0), '-t', str(t1 - t0), '-i', ent, '-filter_script:v', sal + '.filtro.txt',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-b:a', '160k', sal], check=True)
    return sal


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'lut':
        print(lut_codigo_mafia())
    elif a[0] == 'aplicar':
        aplicar(a[1], a[2])
    elif a[0] == 'vertical':
        vertical(a[1], a[2], *(float(x) for x in a[3:5]))
