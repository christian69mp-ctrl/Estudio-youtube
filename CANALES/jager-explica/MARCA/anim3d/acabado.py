"""Acabado «motor 2.0» de Jager Explica: grano, viñeteado, LUT del canal, desenfoque de movimiento, tipografía cinética,
karaoke, diseño de sonido sintetizado (whoosh, golpe, rumor) bajo la voz y normalización a -14 LUFS.
Uso como módulo: componer(frames_dir, overlay_fn, voz, t0, dur, sfx, salida, W, H)"""
import os, sys, math, subprocess, glob, wave
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'anim'))
from cuaderno import *
AQUI = os.path.dirname(os.path.abspath(__file__))
def lut_canal(path=os.path.join(AQUI, 'jager_explica.cube'), n=17):
    """LUT fijo del canal: cálido en altas, ligeramente frío en sombras, contraste suave (curva S) y saturación +8 %."""
    if os.path.exists(path): return path
    with open(path, 'w') as f:
        f.write('TITLE "Jager Explica"\nLUT_3D_SIZE %d\n' % n)
        for b in range(n):
            for g in range(n):
                for r in range(n):
                    c = np.array([r, g, b], float) / (n - 1); y = c @ [0.2126, 0.7152, 0.0722]
                    c = y + (c - y) * 1.08
                    c = c + 0.06 * (c - 0.5) * (1 - np.abs(2 * c - 1))   # curva S suave
                    c = c + y * np.array([0.025, 0.008, -0.02]) + (1 - y) * np.array([-0.01, 0.0, 0.015])
                    c = np.clip(c, 0, 1); f.write('%.5f %.5f %.5f\n' % tuple(c))
    return path
_grano = {}
def grano_vineta(img, seed):
    W, H = img.size; a = np.asarray(img.convert('RGB')).astype(np.float32)
    if (W, H) not in _grano:
        y, x = np.mgrid[0:H, 0:W]; d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2); _grano[(W, H)] = (1 - 0.22 * np.clip(d - 0.55, 0, 1) ** 1.5)[..., None]
    rng = np.random.default_rng(seed); n = rng.normal(0, 2.5, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1)[:H, :W]
    return Image.fromarray(np.clip(a * _grano[(W, H)] + n, 0, 255).astype(np.uint8))
SR = 48000
def sfx(dur, eventos):
    """eventos: lista de (t, tipo[, duración]) con tipo whoosh | golpe | rumor | tic."""
    out = np.zeros(int(dur * SR)); rng = np.random.default_rng(3)
    for ev in eventos:
        t, tipo = ev[0], ev[1]; i0 = int(t * SR)
        if tipo == 'whoosh':
            L = int(0.55 * SR); n = rng.normal(0, 1, L); tt = np.arange(L) / SR
            env = np.sin(np.pi * tt / 0.55) ** 2; f = np.cumsum(np.exp(-tt * 3)); s = np.convolve(n, np.ones(12) / 12, 'same') * env * 0.35
        elif tipo == 'golpe':
            L = int(0.9 * SR); tt = np.arange(L) / SR; s = (np.sin(2 * np.pi * (55 + 40 * np.exp(-tt * 20)) * tt) * np.exp(-tt * 6) * 0.9 + rng.normal(0, 1, L) * np.exp(-tt * 40) * 0.25)
        elif tipo == 'rumor':
            L = int(ev[2] * SR); tt = np.arange(L) / SR; n = rng.normal(0, 1, L)
            for _ in range(3): n = np.convolve(n, np.ones(40) / 40, 'same')
            s = n * 6 * np.minimum(1, tt / 0.4) * np.minimum(1, (ev[2] - tt) / 0.6)
        elif tipo == 'tic':
            L = int(0.04 * SR); tt = np.arange(L) / SR; s = np.sin(2 * np.pi * 2200 * tt) * np.exp(-tt * 120) * 0.25
        e = min(len(out), i0 + len(s)); out[i0:e] += s[:e - i0]
    return out
def escribir_wav(path, x):
    x = np.clip(x, -1, 1); w = wave.open(path, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()
def componer(frames_dir, overlay, voz, t0, dur, eventos, salida, fps=25, tmix=True, recorte=None):
    """recorte: función t -> centro x (0-1) para reencuadrar 16:9 a 9:16 siguiendo la acción."""
    tmp = salida + '.tmp'; os.makedirs(tmp, exist_ok=True)
    fs = sorted(glob.glob(os.path.join(frames_dir, '*.jpg')))[:int(dur * fps)]
    prev = None
    for i, f in enumerate(fs):
        cur = Image.open(f).convert('RGBA')
        img = Image.blend(prev, cur, 0.6) if (tmix and prev is not None) else cur.copy()   # desenfoque de movimiento solo en el 3D
        prev = cur
        if recorte:
            cw = int(img.height * 9 / 16); cx = int(recorte(i / fps) * img.width); x0 = max(0, min(img.width - cw, cx - cw // 2))
            img = img.crop((x0, 0, x0 + cw, img.height)).resize((1080, 1920), Image.LANCZOS)
        overlay(img, i / fps); grano_vineta(img, i).save(os.path.join(tmp, '%05d.jpg' % i), quality=93)
    sf = os.path.join(tmp, 'sfx.wav'); escribir_wav(sf, sfx(dur, eventos))
    vf = 'lut3d=' + lut_canal() + ',format=yuv420p'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', os.path.join(tmp, '%05d.jpg'), '-ss', str(t0), '-t', str(dur), '-i', voz, '-i', sf,
                    '-filter_complex', '[1:a]aresample=48000[v];[2:a]volume=0.55[s];[v][s]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]',
                    '-map', '0:v', '-map', '[a]', '-vf', vf, '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', salida], check=True)
    import shutil; shutil.rmtree(tmp)
