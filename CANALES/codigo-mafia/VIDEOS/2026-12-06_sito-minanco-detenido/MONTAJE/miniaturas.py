"""Miniaturas (prueba A/B, D-ESTUDIO-012; formatos rotados según D-MINI v2, distintos de Vulchan). Fondos de Pixabay; texto por código."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); D = os.path.dirname(AQUI) + '/'
sys.path.insert(0, os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
from miniatura_texto import hacer

# A — formato 3 (cifra + detención): luz de policía
hacer(D + 'MATERIAL/fotos/pf4694846.jpg', D + 'MINIATURAS/mini_A_5_toneladas.jpg', '5', 'TONELADAS', 'izq',
      zoom=1.05, ax=0.6, ay=0.5, s1=360, s2=160, y=90, ancho=560, c1=(255, 210, 0), c2=(255, 255, 255), solape=50)
# B — formato 2 (frase): hombre mayor de espaldas, paseando
hacer(D + 'MATERIAL/clips/px282995/' + sorted(os.listdir(D + 'MATERIAL/clips/px282995'))[60], D + 'MINIATURAS/mini_B_jubilado.jpg', '¿JUBI-', 'LADO?', 'izq',
      zoom=1.35, ax=0.15, ay=0.6, s1=230, s2=230, y=150, ancho=560)
# C — cifra + frase: manos en barrotes
hacer(D + 'MATERIAL/fotos/pf840062.jpg', D + 'MINIATURAS/mini_C_17_anos.jpg', '17 AÑOS', 'Y EN LA CALLE', 'izq',
      zoom=1.05, ax=0.6, ay=0.5, s1=230, s2=150, y=150, ancho=580, c1=(255, 210, 0), c2=(255, 255, 255))
