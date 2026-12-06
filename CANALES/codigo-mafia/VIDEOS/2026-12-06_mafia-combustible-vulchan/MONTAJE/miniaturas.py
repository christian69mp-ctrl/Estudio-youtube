"""Miniaturas (prueba A/B, D-ESTUDIO-012; formatos rotados según D-MINI v2). Fondos de Pixabay; texto por código."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); D = os.path.dirname(AQUI) + '/'
sys.path.insert(0, os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
from miniatura_texto import hacer

# A — formato 1 (objeto + «ASÍ…»): manguera de surtidor
hacer(D + 'MATERIAL/fotos/pf10409792.jpg', D + 'MINIATURAS/mini_A_asi_desaparece.jpg', 'ASÍ DESAPARECE', 'EL IVA', 'izq',
      zoom=1.1, ax=0.7, ay=0.5, s1=120, s2=260, y=150, ancho=600, a1=600, solape=20)
# B — formato 3 (cifra): refinería de noche
hacer(D + 'MATERIAL/fotos/pf4668541.jpg', D + 'MINIATURAS/mini_B_153_millones.jpg', '153', 'MILLONES', 'izq',
      zoom=1.05, ax=0.6, ay=0.5, s1=340, s2=170, y=80, ancho=560, c1=(255, 210, 0), c2=(255, 255, 255), solape=50)
# C — formato 2 (frase): impresora de tiques
hacer(D + 'MATERIAL/fotos/pf5610295.jpg', D + 'MINIATURAS/mini_C_mira_tu_tique.jpg', 'MIRA', 'TU TIQUE', 'der',
      zoom=1.1, ax=0.3, ay=0.5, s1=170, s2=230, y=160, ancho=560)
