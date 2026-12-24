"""Learjet 60 · versión 3D real (D-ESTUDIO-047): escenas_3d (mundo learjet3d.html + globo), música y efectos recompuestos,
-14 LUFS, LUT y recorte de 0,35 s → SALIDA_3D/learjet60_3d_final.mp4. Las versiones anteriores quedan intactas."""
import os, sys
os.environ.setdefault('VERSION', '3d')
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI); sys.path.insert(0, os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
import montar_v2_comun as MV
import escenas_3d
if __name__ == '__main__':
    MV.ejecutar(AQUI, escenas_3d, 'learjet60', solo=(sys.argv[1] if len(sys.argv) > 1 else None))
