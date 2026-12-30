"""CREDITOS_IMAGEN.txt de Shapira a partir de lo que de verdad usa el plan (LoC/CMA en cc0/meta.json, Commons en commons/meta.json)."""
import json, render as R, montar as M, plan2 as P2
S = '/tmp/claude-0/s/239389360154/scratchpad/shap'
V = '/home/user/Estudio-youtube/CANALES/archivos-sagrados/VIDEOS/2026-12-28_pergamino-shapira/CREDITOS_IMAGEN.txt'
cc = json.load(open(f'{S}/cc0/meta.json')); cm = json.load(open(f'{S}/commons/meta.json'))
usadas = []
for c in M.CAPS:
    for p in R.expandir(c):
        img = P2.PLX_SRC[p['img'][4:]] if p['img'].startswith('PLX:') else p['img']   # paralaje: se acredita la foto de origen
        if img not in usadas: usadas.append(img)
    for f in R.FONDO_DOC.values():   # fotos desenfocadas detrás de las fichas
        if f not in usadas: usadas.append(f)
L = ['CRÉDITOS DE IMAGEN · «El pergamino de MOISÉS que nadie creyó (y ha desaparecido)» · Archivos Sagrados', '', 'DOCUMENTOS, GRABADOS, PINTURAS Y FOTOGRAFÍAS (Wikimedia Commons)']
vistos = set()
for f in usadas:
    if f in cm and cm[f]['archivo'] not in vistos:
        m = cm[f]; vistos.add(m['archivo']); L.append(f"- {m['autor']} · «{m['archivo']}» · {m['licencia']} · {m['url']}")
L += ['', 'LIBRARY OF CONGRESS (sin restricciones conocidas de publicación) Y CLEVELAND MUSEUM OF ART (CC0)']
for f in usadas:
    if f in cc and cc[f]['url'] not in vistos:
        m = cc[f]; vistos.add(m['url']); L.append(f"- {m['titulo']} ({m['fecha'][:4]}) · {m['credito']} · {m['url']}")
L += ['', 'HECHO POR ARCHIVOS SAGRADOS',
      '- Relieve 3D del mar Muerto, Wadi Mujib, Dibón y Qumrán con elevación real: Terrain Tiles (AWS / Mapzen, datos SRTM y otras fuentes abiertas), con exageración vertical.',
      '- Mapas (costas de Natural Earth, dominio público), tarjetas, cartelas, fichas, líneas de tiempo y música propia.',
      '- Paralaje 2,5D sobre 7 fotos y pinturas reales (máscara dibujada a mano; el fondo se rellena desenfocado).',
      '- Rotulados «RECREACIÓN 3D»: las 15 tiras sobre la mesa, su desaparición, una tira con regla, la mesa vacía, el calco y la rotura de la estela (Blender; texturas y cielos CC0 de Poly Haven). La inscripción de la estela son trazos abstractos, no el texto moabita.',
      '- Rotulados «RECREACIÓN» o «RECONSTRUCCIÓN»: cuero, rollo genérico y margen. Ninguno reproduce un original.',
      '', 'VOZ', '- Voz sintética: ElevenLabs («Rodrigo», eleven_v4).', '',
      'FUENTES DEL GUION',
      '- Wikipedia (en): «Shapira Scroll», «Moses Wilhelm Shapira», «Mesha Stele», «Dead Sea Scrolls».',
      '- Universidad de Potsdam, nota de prensa del 18/03/2021 (Idan Dershowitz).',
      '- I. Dershowitz, «The Valediction of Moses» (ZAW 133, 2021; Mohr Siebeck, 2021).',
      '- R. Hendel y M. Richelle, «The Shapira Scrolls: The Case for Forgery», Biblical Archaeology Review (2021).',
      '- C. Rollston (blog, 2021). S. Guil, PEQ 149 (2017). J. Allegro, «The Shapira Affair» (1965).']
open(V, 'w').write('\n'.join(L) + '\n'); print(len(L), 'líneas')
