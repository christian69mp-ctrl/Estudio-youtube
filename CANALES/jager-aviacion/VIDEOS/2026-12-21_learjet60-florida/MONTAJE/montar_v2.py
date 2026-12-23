"""Learjet 60 · MOTOR 2.0: python3 montar_v2.py [fotos t ...] → SALIDA_V2/learjet60_v2_final.mp4 (v1 intacta en SALIDA/)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI); sys.path.insert(0, os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
import montar_v2_comun as MV
import escenas_v2
if __name__ == '__main__':
    MV.ejecutar(AQUI, escenas_v2, 'learjet60', solo=(sys.argv[1] if len(sys.argv) > 1 else None))
