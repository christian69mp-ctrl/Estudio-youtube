"""PRUEBA «película de animación 3D» · Camorra 0:00–0:23 (guion: ../GUION_VISUAL_PRUEBA_PELICULA.md).
Uso: python3 prueba_pelicula.py  → SALIDA_M2/prueba_pelicula_gancho.mp4"""
import os, sys, math, random, subprocess, json
AQUI = os.path.dirname(os.path.abspath(__file__))
M3D = os.path.abspath(os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje/3d'))
sys.path.insert(0, M3D)
import escenas3d as E
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(AQUI, 'prueba_pelicula'); os.makedirs(OUT, exist_ok=True)
FIG = 2.3; CAR = 2.4
NAP = (14.25, 40.85); MAD = (-3.70, 40.42); MARB = (-4.88, 36.51)


def cam(keys, fov=38):
    return [dict(t=t, pos=list(p), look=list(l), fov=fov) for t, p, l in keys]


def png_texto(ruta, txt, w=400, h=300, fondo=(245, 240, 228), col=(30, 30, 30), tam=70):
    im = Image.new('RGB', (w, h), fondo); d = ImageDraw.Draw(im)
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf', tam)
    d.text((w / 2, h / 2), txt, font=f, fill=col, anchor='mm'); im.save(ruta)


def pulsos(P, centro, n, t0, t1, seed, dispersion=0.35):
    rng = random.Random(seed); out = []
    for k in range(n):
        lo = centro[0] + rng.uniform(-dispersion, dispersion); la = centro[1] + rng.uniform(-dispersion, dispersion) * 0.7
        x, z = P.xz(lo, la); tt = t0 + (t1 - t0) * k / max(1, n - 1)
        out.append(dict(tipo='pulso', pos=[x, 6, z], t=tt, radio=30))
        out.append(dict(tipo='cilindro', r=[2.2, 0.6], h=16, pos=[x, 10, z], col=0xff2a2a, emis=2.5, emis_col=0xff2a2a, aparece=tt))
    return out


def grande(spec, k=7):
    for o in spec['objetos']:
        if o['tipo'] == 'etiqueta':
            o['size'] = [v * k for v in o['size']]; o['pos'][1] += 28
        if o['tipo'] == 'pulso':
            o['radio'] = max(o.get('radio', 6), 30)
    return spec


def lonlat(P, lo, la, h):
    x, z = P.xz(lo, la); return [x, h, z]


def esc1():   # 0.0–4.2 · 23 detenidos → Marbella
    spec, P = E.mapa3d(os.path.join(OUT, 's1'), 'MEDITERRANEO', puertos=[('MADRID', *MAD, 0.45), ('MARBELLA', *MARB, 2.75)], cam=[(0, (3, 30, 900), (3, 40))], escala=10)
    grande(spec); spec['objetos'] += pulsos(P, NAP, 22, 0.45, 1.7, 1) + pulsos(P, MAD, 1, 0.45, 0.45, 3, 0)
    spec['cam'] = cam([(0.0, lonlat(P, 5, 30.5, 1000), lonlat(P, 5, 39.8, 0)), (1.9, lonlat(P, 4.5, 31.5, 900), lonlat(P, 4.5, 39.8, 0)),
                       (4.2, lonlat(P, -4.9, 35.0, 120), lonlat(P, *MARB, 0))], fov=55)
    spec['niebla'] = [1600, 4200]; spec['amb'] = 0.6
    return spec, 4.2


def esc2():   # 4.2–9.2 · restaurante, se sienta, el clan detrás
    d = os.path.join(OUT, 's2'); spec = E.diorama_terraza(d, cam=[(0, (0, 30, 100), (0, 8, 0))])
    png_texto(os.path.join(d, 'riservato.png'), 'RISERVATO')
    hx, hz = 10, 58
    spec['objetos'] += [
        dict(tipo='cilindro', r=[6.5, 6.5], h=0.8, pos=[hx, 9, hz], col=0xf4f1ea, rug=0.9), dict(tipo='cilindro', r=[0.6, 0.6], h=9, pos=[hx, 4.5, hz], col=0x222222),
        dict(tipo='caja', size=[3.6, 2.6, 0.3], pos=[hx - 1, 10.8, hz + 1], rot=[0, 0.4, 0], img='riservato.png', emis=0.5, emis_col=0xffffff, col=0xffffff),
        dict(tipo='cilindro', r=[0.6, 0.45], h=1.2, pos=[hx + 2.5, 10, hz - 1.5], col=0xf8f8f8, rug=0.3),
        dict(tipo='caja', size=[5, 6, 5], pos=[hx + 10, 3, hz], col=0x3a2a1c),
        dict(tipo='luz', pos=[hx, 16, hz], col=0xffc078, i=260, dist=40),
        dict(tipo='figura', escala=FIG, pos=[-70, 0, 74], col=0x15181e, pose='andar', poses=[[0, 'andar'], [1.45, 'sentado']],
             kf=[dict(t=0, pos=[-70, 0, 74], rot=math.pi / 2), dict(t=1.35, pos=[hx + 11, 0, hz], rot=math.pi / 2), dict(t=1.5, pos=[hx + 11, -1.2, hz], rot=-math.pi / 2)]),
    ]
    for k, (x, z) in enumerate([(42, 40), (48, 52), (46, 66), (40, 78)]):
        spec['objetos'].append(dict(tipo='figura', escala=FIG, pos=[x, 0, z], rot=-math.pi / 2, col=0x0d0f13, piel=0x6d625a, aparece=1.75 + k * 0.12))
    spec['objetos'].append(dict(tipo='luz', pos=[60, 26, 60], col=0xff9a50, i=420, dist=70))
    spec['cam'] = cam([(0.0, (-75, 22, 118), (-55, 10, 72)), (1.4, (0, 20, 112), (hx + 8, 9, hz)), (1.65, (6, 20, 104), (hx + 10, 10, hz)),
                       (5.0, (58, 30, 4), (hx + 14, 9, hz + 6))], fov=40)
    spec['amb'] = 0.22
    return spec, 5.0


def esc3():   # 9.2–13.1 · Madrid de noche: coche sin rotular con luz azul, detenido
    d = os.path.join(OUT, 's3'); os.makedirs(d, exist_ok=True); objs = []
    objs += [dict(tipo='caja', size=[500, 1, 260], pos=[0, -0.5, 0], col=0x3a3c40, rug=0.95),
             dict(tipo='caja', size=[500, 0.6, 46], pos=[0, 0.05, 0], col=0x1d1f23, rug=0.6, met=0.2)]
    for k in range(-8, 9):
        objs.append(dict(tipo='caja', size=[7, 0.2, 1.2], pos=[k * 26, 0.4, 0], col=0xcfcfcf))
    rng = random.Random(9)
    for lado in (-1, 1):
        for k in range(9):
            E.ventanas_png(os.path.join(d, f'v{lado}_{k}.png'), cols=5, filas=7, seed=k + (lado + 1) * 10, encendidas=0.5)
            hgt = rng.uniform(70, 110); x = -200 + k * 50
            objs.append(dict(tipo='caja', size=[44, hgt, 40], pos=[x, hgt / 2, lado * 62], img=f'v{lado}_{k}.png', emis=0.35, emis_col=0xffffff, col=0xb9b2a6))
        for k in range(7):
            x = -180 + k * 60
            objs += [dict(tipo='cilindro', r=[0.5, 0.5], h=30, pos=[x, 15, lado * 30], col=0x2a2a2a),
                     dict(tipo='luz', pos=[x, 30, lado * 28], col=0xffc070, i=380, dist=70, bombilla=1.0)]
    objs.append(dict(tipo='coche', escala=CAR, pos=[-170, 0, -4], sirena=True, col=0x23272d,
                     kf=[dict(t=0, pos=[-170, 0, -4], rot=0), dict(t=1.7, pos=[-28, 0, -4], rot=0)]))
    objs.append(dict(tipo='figura', escala=FIG, pos=[18, 0, 14], rot=-math.pi / 2, pose='esposado', col=0x15181e))
    objs.append(dict(tipo='polvo', caja=[400, 80, 200], n=500, tam=0.4, centro=[0, 30, 0]))
    spec = dict(w=1920, h=1080, fondo='#04060a', niebla=[160, 520], amb=0.2, luz=0.25, luz_col=0x8899cc, luz_pos=[100, 300, 150],
                cam=cam([(0.0, (-120, 120, 8), (-40, 0, 0)), (1.7, (-45, 34, 26), (-5, 8, 0)), (3.9, (34, 10, 30), (6, 15, 8))], fov=42), objetos=objs)
    return spec, 3.9


def esc4():   # 13.1–15.9 · vuelo a Nápoles: 22 detenidos
    spec, P = E.mapa3d(os.path.join(OUT, 's4'), 'MEDITERRANEO', puertos=[('NÁPOLES', *NAP, 0.35)], cam=[(0, (3, 30, 900), (3, 40))], escala=10,
                       rutas=[dict(puntos=[MAD, (2, 40.5), (8, 40.8), NAP], t=0.1, dur=1.6, alto=8, radio=1.4)])
    grande(spec); spec['objetos'] += pulsos(P, NAP, 22, 0.4, 1.8, 2)
    spec['cam'] = cam([(0.0, lonlat(P, -3, 35.5, 320), lonlat(P, *MAD, 0)), (1.6, lonlat(P, 7, 35.0, 300), lonlat(P, 9, 40.5, 0)),
                       (2.8, lonlat(P, 14.25, 38.6, 140), lonlat(P, *NAP, 0))])
    spec['niebla'] = [900, 3000]; spec['amb'] = 0.6
    return spec, 2.8


def esc5():   # 15.9–23.2 · tres carpetas: cómo llegaron / qué se le atribuye / por qué Marbella
    d = os.path.join(OUT, 's5')
    spec = E.mesa3d(d, cam=[(0, (0, 80, 60), (0, 0, 0))], hojas=(('CÓMO LLEGARON', None), ('LOS DELITOS', None), ('POR QUÉ MARBELLA', None)))
    hs = [o for o in spec['objetos'] if o['tipo'] == 'plano' and o['img'].startswith('hoja')]
    p = [h['pos'] for h in hs]
    vista = lambda q, a=34, dz=26: (q[0], a, q[2] + dz)
    spec['cam'] = cam([(0.0, (p[0][0] - 30, 60, p[0][2] + 50), p[0]), (0.9, vista(p[0]), p[0]), (2.0, vista(p[0], 30), p[0]),
                       (2.5, vista(p[1]), p[1]), (3.3, vista(p[1], 30), p[1]), (3.8, vista(p[2]), p[2]), (5.6, vista(p[2], 28), p[2]),
                       (7.3, (p[2][0] + 20, 75, p[2][2] + 70), (p[1][0], 0, p[1][2]))], fov=36)
    return spec, 7.3


ESC = [('s1', esc1), ('s2', esc2), ('s3', esc3), ('s4', esc4), ('s5', esc5)]


def main():
    clips = []
    for nom, f in ESC:
        mp4 = os.path.join(OUT, nom + '.mp4')
        if not os.path.exists(mp4) or os.environ.get('REHACER') in ('1', nom):
            spec, dur = f(); E.render(spec, os.path.join(OUT, nom), mp4, dur)
        clips.append(mp4)
    lst = os.path.join(OUT, 'lista.txt'); open(lst, 'w').write(''.join(f"file '{c}'\n" for c in clips))
    crudo = os.path.join(OUT, 'crudo.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', crudo], check=True)
    FN = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'; LUT = os.path.abspath(os.path.join(M3D, '..', 'datos', 'lut_codigo_mafia.cube'))
    def tx(t, a, b, y, s=74, c='white', x='(w-tw)/2'):
        return f"drawtext=fontfile={FN}:text='{t}':fontsize={s}:fontcolor={c}:borderw=6:bordercolor=black@0.85:x={x}:y={y}:enable='between(t,{a},{b})'"
    vf = ','.join([
        f"lut3d={LUT}", "eq=gamma=1.08:saturation=1.06", "noise=alls=6:allf=t",
        f"drawtext=fontfile={FN}:text='%{{eif\\:min(23\\,max(1\\,floor((t-0.35)*22)))\\:d}}':fontsize=230:fontcolor=0xFFCD00:borderw=8:bordercolor=black:x=(w-tw)/2:y=300:enable='between(t,0.35,1.95)'",
        tx('DETENIDOS', 0.5, 1.95, 560, 80),
        tx('CLAN · CAMORRA', 6.9, 9.15, 120, 80, '0xFFCD00'), tx('según la policía', 6.9, 9.15, 215, 46),
        tx('MADRID · DE NOCHE', 9.9, 13.05, 120, 80, '0xFFCD00'),
        tx('22 DETENIDOS EN ITALIA', 13.5, 15.85, 120, 80, '0xFFCD00'),
        f"drawtext=fontfile={FN}:text='RECREACIÓN 3D':fontsize=30:fontcolor=white@0.85:x=w-tw-40:y=h-60:enable='between(t,4.2,13.1)'",
    ])
    fuente = os.path.join(AQUI, 'SALIDA_M2', 'camorra_marbella_v4_2_MOTOR2_AUDIO_OK.mp4')
    sal = os.path.join(AQUI, 'SALIDA_M2', 'prueba_pelicula_gancho.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', crudo, '-ss', '0', '-t', '23.2', '-i', fuente, '-filter_complex', f'[0:v]{vf}[v]',
                    '-map', '[v]', '-map', '1:a', '-t', '23.2', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                    '-movflags', '+faststart', sal], check=True)
    print(sal)


if __name__ == '__main__':
    main()
