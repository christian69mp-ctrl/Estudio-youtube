"""Aloha 243 · versión REFORZADA con material real (D-ESTUDIO-055): escenas_doc → SALIDA_DOC/aloha243_doc_final.mp4.
Los nombres en AFI de la línea de tiempo se pasan a grafía normal antes del control de alfabeto fonético."""
import os, sys
os.environ.setdefault('VERSION', 'doc')
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI); sys.path.insert(0, os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
import linea_tiempo as LT
LIMPIO = {'/əˈloʊhə/,': 'Aloha,', '/əˈloʊhə/': 'Aloha', '/əˈloʊhə/.': 'Aloha.', '/ɛf': 'F', 'eɪ': 'A', 'eɪ/': 'A', 'eɪ/,': 'A,', 'eɪ/.': 'A.'}
_orig = LT.Linea.__init__
def _init(self, fs):
    for f in fs:
        f['palabras'] = [[LIMPIO.get(w, w), s, e] for w, s, e in f['palabras']]
    _orig(self, fs)
LT.Linea.__init__ = _init
import montar_v2_comun as MV
import escenas_doc
if __name__ == '__main__':
    MV.ejecutar(AQUI, escenas_doc, 'aloha243', solo=(sys.argv[1] if len(sys.argv) > 1 else None))
