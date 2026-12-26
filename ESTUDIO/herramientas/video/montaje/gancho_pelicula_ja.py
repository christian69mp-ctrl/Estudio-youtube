"""Render del gancho película de Aloha (0,35 → T_FIN del montaje) con los rótulos del motor; vídeo mudo con LUT."""
import os, sys, re, json, subprocess
os.environ['VERSION'] = '3d'
AQUI = os.environ.get('PROY', '/home/user/Estudio-youtube/CANALES/jager-aviacion/VIDEOS/2026-12-22_aloha-243-sin-techo/MONTAJE')
M = '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/montaje'
sys.path.insert(0, AQUI); sys.path.insert(0, M)
import linea_tiempo as LT
LIMPIO = {'/əˈloʊhə/,': 'Aloha,', '/əˈloʊhə/': 'Aloha', '/əˈloʊhə/.': 'Aloha.', '/ɛf': 'F', 'eɪ': 'A', 'eɪ/': 'A', 'eɪ/,': 'A,', 'eɪ/.': 'A.', '/dʒəˈsɪndə': 'Jacinda', 'ˈɑːdən/,': 'Ardern,', '/ˈkraɪstʃɜːtʃ/.': 'Christchurch.', '/ˈtʃɪpɪndeɪl/,': 'Chippindale,', '/ˈwaɪtaʊt/': 'whiteout', '/ˈwaɪtaʊt/.': 'whiteout.', '/ˈɔːklənd/': 'Auckland', '/ˌoʊvərˈdjuː/.': 'overdue.'}
_orig = LT.Linea.__init__
def _init(self, fs):   # Jager: nombres en AFI → grafía normal antes del control de alfabeto fonético
    for f in fs:
        f['palabras'] = [[LIMPIO.get(w, w), s, e] for w, s, e in f['palabras']]
    _orig(self, fs)
LT.Linea.__init__ = _init
import montar_v2_comun as MV
import importlib
escenas_3d = importlib.import_module(os.environ.get('ESC', 'escenas_3d'))
MO = MV.preparar_modulos(AQUI, escenas_3d)
mo, cues = MO.motor()
fin = float(sys.argv[1]); out = sys.argv[2]; ini = float(sys.argv[3]) if len(sys.argv) > 3 else 0.35
import tecnica_ja9 as G
from multiprocessing.pool import ThreadPool
def pre(a, b):
    evs = [e for e in mo.ev if e['tipo'] == 'ja9_globo' and e['t1'] > a and e['t0'] < b]
    with ThreadPool(4) as tp: tp.map(lambda e: G.preparar(e.get('p', {}), e['t1'] - e['t0'], procesos=1), evs)
if os.environ.get('FOTOS'):
    from PIL import Image
    pre(ini, fin)
    for s in os.environ['FOTOS'].split(','):
        Image.fromarray(mo.frame(float(s))).save(f'{out}_{float(s):05.2f}.jpg', quality=85)
    sys.exit()
pre(ini, fin)
mudo = out + '.mudo.mp4'; mo.render(mudo, ini, fin, crf=16)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mudo, '-vf', f'lut3d={MV.LUT}', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-an', out], check=True)
os.remove(mudo); print('OK', out)
