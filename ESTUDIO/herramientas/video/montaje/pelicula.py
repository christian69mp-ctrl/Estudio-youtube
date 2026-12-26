"""Utilidades del estilo «película 3D» (D-PELICULA-3D, 26/12/2026).
- cam(keys, fov): cámara por keyframes.
- render_escenas(OUT, ESC): renderiza cada escena (caché; REHACER=nombre o 1).
- montar_gancho(...): concatena clips, aplica LUT, grano y rótulos, y lleva el audio de la mezcla original.
- empalmar(...): sustituye en el vídeo final [0, k1] por el gancho, recompone la tarjeta del logo con el LOGO ORIGINAL y copia el resto.
"""
import os, sys, glob, subprocess, math
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '3d')); sys.path.insert(0, AQUI)
import escenas3d as E
from PIL import Image, ImageDraw, ImageFont
FN = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
LUT = os.path.join(AQUI, 'datos', 'lut_codigo_mafia.cube')


def cam(keys, fov=38):
    return [dict(t=t, pos=list(p), look=list(l), fov=fov) for t, p, l in keys]


def png_texto(ruta, txt, w=400, h=300, fondo=(245, 240, 228), col=(30, 30, 30), tam=70):
    im = Image.new('RGB', (w, h), fondo); d = ImageDraw.Draw(im)
    d.text((w / 2, h / 2), txt, font=ImageFont.truetype(FN, tam), fill=col, anchor='mm'); im.save(ruta)


def render_escenas(OUT, ESC):
    os.makedirs(OUT, exist_ok=True); clips = []
    for nom, f in ESC:
        mp4 = os.path.join(OUT, nom + '.mp4')
        if not os.path.exists(mp4) or os.environ.get('REHACER') in ('1', nom):
            spec, dur = f(); os.makedirs(os.path.join(OUT, nom), exist_ok=True); E.render(spec, os.path.join(OUT, nom), mp4, dur)
        clips.append(mp4)
    return clips


def tx(t, a, b, y, s=74, c='white', x='(w-tw)/2'):
    t = t.replace(':', '\\:').replace(',', '\\,')
    return f"drawtext=fontfile={FN}:text='{t}':fontsize={s}:fontcolor={c}:borderw=6:bordercolor=black@0.85:x={x}:y={y}:enable='between(t,{a},{b})'"


def contador(n, a, b, y=300, s=230, vel=None, suf=''):
    vel = vel or max(10, n / 1.2)
    return (f"drawtext=fontfile={FN}:text='%{{eif\\:min({n}\\,max(1\\,floor((t-{a})*{vel})))\\:d}}{suf}':fontsize={s}:fontcolor=0xFFCD00:"
            f"borderw=8:bordercolor=black:x=(w-tw)/2:y={y}:enable='between(t,{a},{b})'")


def recreacion(a, b):
    return f"drawtext=fontfile={FN}:text='RECREACIÓN 3D':fontsize=30:fontcolor=white@0.85:x=w-tw-40:y=h-60:enable='between(t,{a},{b})'"


def montar_gancho(OUT, clips, rotulos, fuente_audio, dur, sal):
    lst = os.path.join(OUT, 'lista.txt'); open(lst, 'w').write(''.join(f"file '{c}'\n" for c in clips))
    crudo = os.path.join(OUT, 'crudo.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', crudo], check=True)
    vf = ','.join([f"lut3d={LUT}", "eq=gamma=1.10:saturation=1.06", "noise=alls=6:allf=t"] + rotulos)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', crudo, '-t', str(dur), '-i', fuente_audio, '-filter_complex', f'[0:v]{vf}[v]',
                    '-map', '[v]', '-map', '1:a', '-t', str(dur), '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', sal], check=True)
    return sal


def empalmar(final, gancho, k1, logo_t0, k2, logo_png, sal, D=2.4, fondo_gancho=False):
    """final: vídeo completo; gancho: MP4 película (dura ≥ k1); k1, k2: fotogramas clave del final que rodean la tarjeta del logo."""
    import motor
    T = sal + '.tmp'; os.makedirs(T + '/f', exist_ok=True); os.makedirs(T + '/fin', exist_ok=True)
    for f in glob.glob(T + '/f/*') + glob.glob(T + '/fin/*'): os.remove(f)
    run = lambda *a: subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
    run('-i', gancho, '-an', '-vf', f'tpad=stop_mode=clone:stop_duration=1,trim=0:{k1},setpts=PTS-STARTPTS', '-r', '30', '-c:v', 'libx264', '-crf', '18',
        '-preset', 'medium', '-pix_fmt', 'yuv420p', '-profile:v', 'high', T + '/a.mp4')
    fin_logo = logo_t0 + D
    run('-i', final, '-vf', f"select='gte(t,{fin_logo + 0.02})*lt(t,{k2})'", '-vsync', '0', T + '/fin/%04d.png')
    if fondo_gancho:   # fondo del logo = último fotograma del gancho, oscurecido (si el plano siguiente del final ya trae rótulos)
        src = fondo_gancho if isinstance(fondo_gancho, str) else gancho   # mejor el «crudo.mp4» sin rótulos
        run('-sseof', '-0.1', '-i', src, '-frames:v', '1', '-vf', f'lut3d={LUT},eq=gamma=1.10:saturation=1.06:brightness=-0.10' if src != gancho else 'eq=brightness=-0.12', T + '/bg.png')
    else:
        run('-i', final, '-vf', f"select='gte(t,{fin_logo + 0.05})'", '-vsync', '0', '-frames:v', '1', T + '/bg.png')
    bg = Image.open(T + '/bg.png').convert('RGB'); fin = sorted(glob.glob(T + '/fin/*.png')); p = dict(ruta=logo_png); j = 0
    n = round((k2 - k1) * 30)
    for i in range(n):
        t = k1 + i / 30; u = t - logo_t0
        if u <= D:
            im = motor.logo(bg.copy(), u, D, p)
        else:
            im = Image.open(fin[min(j, len(fin) - 1)]); j += 1
        im.convert('RGB').save(f'{T}/f/{i:04d}.png')
    run('-framerate', '30', '-i', T + '/f/%04d.png', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-profile:v', 'high', T + '/b.mp4')
    run('-ss', str(k2), '-i', final, '-map', '0:v', '-c', 'copy', T + '/c.mp4')
    open(T + '/l.txt', 'w').write(''.join(f"file '{T}/{x}.mp4'\n" for x in 'abc'))
    run('-f', 'concat', '-safe', '0', '-i', T + '/l.txt', '-i', final, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', sal)
    return sal
