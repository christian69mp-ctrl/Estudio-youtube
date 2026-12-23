"""Aloha 243 · v3 (D-ESTUDIO-043): las escenas de la v2 (escenas_v2) más cámara viva en todo el largo, música y efectos
recompuestos, mezcla a -14 LUFS, LUT y recorte de 0,35 s. → SALIDA_V3/aloha243_v3_final.mp4 (v1 y v2 intactas)."""
import os, sys
os.environ.setdefault('VERSION', 'v3')
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI); sys.path.insert(0, os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
import montar_v2_comun as MV
import escenas_v2
if __name__ == '__main__':
    MV.ejecutar(AQUI, escenas_v2, 'aloha243', solo=(sys.argv[1] if len(sys.argv) > 1 else None))
