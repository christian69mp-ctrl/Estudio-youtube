"""Prueba del MOTOR 2 (tecnica_ja8) sobre el gancho de «Ruidos del avión» (23/12/2026, encargo de Muse).

No toca el vídeo entregado: lee la misma línea de tiempo y la misma mezcla de audio, sustituye las escenas del gancho
(0-21,4 s) por mapa real, esquema con la pieza, parallax 2.5D y cronología, y escribe en MONTAJE_V2/SALIDA.
Uso: python3 montar_v2.py   → SALIDA/gancho_v2.mp4 (empieza en 0,35 s: voz desde el primer fotograma) y gancho_antes.mp4
"""
import os, sys, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(VID, 'MONTAJE'))
import montar as MO                     # motor, línea y escenas del vídeo entregado
import tecnica_ja8                       # registra ja8_*
import estilo_ja as J

FIN = 21.37; SAL = os.path.join(AQUI, 'SALIDA'); os.makedirs(SAL, exist_ok=True)
LAS = (-115.152, 36.080); JFK = (-73.779, 40.640)


def eventos(L):
    t = L.t
    ev = [
        dict(tipo='ja8_mapa', en='Nada más despegar', off=-0.35, hasta='El comandante pensó',
             p=dict(cam=[(0, -96, 38.5, 58), (0.30, -101, 38, 44), (1, -115.15, 36.3, 7.5)], ruta=(LAS, JFK),
                    avion=[(0, 0), (0.30, 0), (1, 0.02)], esc_avion=1.7, ruta_prevista='RUTA PREVISTA',
                    puntos=[dict(lonlat=LAS, codigo='LAS', nombre='LAS VEGAS'), dict(lonlat=JFK, codigo='JFK', nombre='NUEVA YORK')],
                    hud=dict(alt=(0, 1500), alt_t=(0.32, 1.0), etiqueta_alt='AVISOS RETENIDOS HASTA 1.500 FT (NTSB)',
                             datos='17 JUN 2012 · JETBLUE 194 · AIRBUS A320'))),
        dict(tipo='ja8_esquema', en='El comandante pensó', hasta='La misma que',
             p=dict(pieza='ptu', sistemas=True, titulo='LA PIEZA EN LA QUE PENSÓ', cita='NTSB: «A LOUD SCREECHING SOUND»')),
        dict(tipo='ja8_parallax', en='La misma que', hasta='Ese día no era',
             p=dict(foto=os.path.join(AQUI, 'MATERIAL', 'pf2570438.jpg'), modo='tunel', vp=(0.5, 0.42), entra=(1.0, 1.24),
                    ondas=dict(pos=(0.5, 0.88), t0=t('ladrando') - t('La misma que') - 0.2, texto='BAJO EL SUELO'))),
        dict(tipo='ja8_cronologia', en='Ese día no era', hasta='Y casi todos',
             p=dict(titulo='EL PRINCIPIO DE UNA CADENA', fuente='CRONOLOGÍA · NTSB DCA12IA096',
                    hitos=[dict(t=0.25, arriba='17 JUN 2012 · DESPEGUE', titulo='LAS VEGAS', cifra=(149, 'PASAJEROS', 0), cuenta=2.6, color=J.CYAN),
                           dict(t=t('el tren') - t('Ese día no era'), arriba='TREN ARRIBA', titulo='SE ROMPE UN LATIGUILLO', color=J.RED),
                           dict(t=t('la hidráulica') - t('Ese día no era'), arriba='HIDRÁULICA', titulo='CAEN 2 DE 3 SISTEMAS', cifra=(2, 'DE 3', 0), cuenta=0.6),
                           dict(t=t('los flaps') - t('Ese día no era'), arriba='FLAPS', titulo='ATASCADOS EN POSICIÓN 1', color=J.MAG)])),
    ]
    return ev


def main():
    mo, _ = MO.motor()
    L = mo.L if hasattr(mo, 'L') else MO.linea()
    nuevos = eventos(L)
    import copy
    # fuera las escenas del gancho; se queda la palabra «¿UN PERRO?»
    mo2 = MO.J.MotorJA.__new__(MO.J.MotorJA)
    return mo, L, nuevos


if __name__ == '__main__':
    import escenas as ES
    L = MO.linea()
    esc, ev, cues, golpes = ES.construir(L)
    lim = L.t('Y casi todos')
    def t_ev(e):
        return L.t(e['en']) + e.get('off', 0.0)
    ev = [e for e in ev if t_ev(e) >= lim - 0.05 or e['tipo'] == 'vj_palabra'] + eventos(L)
    mat = os.path.join(VID, 'MATERIAL')
    banco = J.BancoJA(os.path.join(mat, 'fotos'), clips=os.path.join(mat, 'clips'))
    mo = J.MotorJA(L, banco, esc, ev, golpes=golpes, pool=ES.pool(VID), max_plano=2.0, hueco=90.0, max_usos=3,
                   afines=ES.AFINES, comodin=ES.COMODIN)
    if len(sys.argv) > 1 and sys.argv[1] == 'fotos':
        from PIL import Image
        for s in sys.argv[2:]:
            Image.fromarray(mo.frame(float(s))).save(os.path.join(SAL, f'foto_{float(s):05.2f}.jpg'), quality=88)
        sys.exit()
    mudo = os.path.join(SAL, 'gancho_v2_mudo.mp4')
    mo.render(mudo, 0.35, FIN, crf=18)
    mez = os.path.join(VID, 'MONTAJE', 'SALIDA', 'ruidos_montaje.mp4')   # audio YA normalizado (-14 LUFS); mezcla.wav no lo está
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mudo, '-ss', '0.35', '-t', f'{FIN - 0.35:.2f}', '-i', mez,
                    '-map', '0:v', '-map', '1:a:0', '-c:v', 'libx264', '-crf', '22', '-preset', 'slow', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '192k', '-af', f'afade=t=out:st={FIN - 0.85:.2f}:d=0.5',
                    '-shortest', os.path.join(SAL, 'gancho_v2.mp4')], check=True)
    ent = os.path.join(VID, 'MONTAJE', 'SALIDA', 'ruidos_montaje.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', ent, '-t', f'{FIN:.2f}', '-c:v', 'libx264', '-crf', '22', '-c:a', 'aac',
                    '-af', f'afade=t=out:st={FIN - 0.5:.2f}:d=0.5', os.path.join(SAL, 'gancho_antes.mp4')], check=True)
    os.remove(mudo)
    # comparativa sincronizada (el entregado desde 0,35 s, cuando arranca la voz)
    fb = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    lab = lambda t: f"drawtext=fontfile={fb}:text='{t}':x=(w-tw)/2:y=40:fontsize=40:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=12"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '0.35', '-i', ent, '-i', os.path.join(SAL, 'gancho_v2.mp4'), '-filter_complex',
                    f"[0:v]scale=960:540,{lab('ANTES')}[a];[1:v]scale=960:540,{lab('MOTOR 2')}[b];[a][b]hstack,pad=1920:1080:0:270:black[v]",
                    '-map', '[v]', '-map', '1:a', '-t', f'{FIN - 0.35:.2f}', '-c:v', 'libx264', '-crf', '22', '-c:a', 'aac',
                    os.path.join(SAL, 'comparativa_antes_despues.mp4')], check=True)
    print('ok')
