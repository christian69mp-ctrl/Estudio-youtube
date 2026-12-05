"""Miniaturas (prueba A/B, D-ESTUDIO-012; formatos rotados según D-MINI v2). Fondos de Pixabay; texto por código."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); D = os.path.dirname(AQUI) + '/'
sys.path.insert(0, os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
from miniatura_texto import hacer

# A — formato 3 (cifra): bolas de madera del bombo + «500 DÉCIMOS»
hacer(D + 'MATERIAL/fotos/pf174132.jpg', D + 'MINIATURAS/mini_A_500_decimos.jpg', '500', 'DÉCIMOS', 'izq',
      zoom=1.05, ax=0.7, ay=0.6, s1=340, s2=190, y=80, ancho=560, c1=(255, 210, 0), c2=(255, 255, 255), solape=50)
# B — formato 1 (objeto + «ASÍ…»): billetes tendidos
hacer(D + 'MINIATURAS/fondo_tendedero.jpg', D + 'MINIATURAS/mini_B_asi_lavan.jpg', 'ASÍ LAVAN', 'EL DINERO', 'izq',
      zoom=1.1, ax=0.6, ay=0.4, s1=150, s2=200, y=170, ancho=560)
# C — formato 2 (frase): montón de euros + «SUERTE COMPRADA»
hacer(D + 'MATERIAL/fotos/pf7850299.jpg', D + 'MINIATURAS/mini_C_suerte_comprada.jpg', 'SUERTE', 'COMPRADA', 'der',
      zoom=1.1, ax=0.3, ay=0.6, s1=170, s2=220, y=170, ancho=560)
