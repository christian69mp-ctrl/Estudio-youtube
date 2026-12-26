"""Piloto Puerto Hurraco · documento 3: nuevo orden de la VOZ EXISTENTE (sin créditos) con silencios antes de las revelaciones.
Cada tramo = (ini, fin) en la locución original (MONTAJE/linea_tiempo.json, s del montaje v1). Salida: piloto_linea.json con t nuevo.
"""
import json, os
AQ = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(AQ, '..', 'MONTAJE', 'linea_tiempo.json')))
F = [(round(f['palabras'][0][1], 2), round(f['palabras'][-1][2], 2), ' '.join(w for w, s, e in f['palabras'])) for f in L]
# (desde, hasta) en s originales, pausa ANTES (s), acto, nota
ORDEN = [
    (21.60, 24.30, 0.0, 'GANCHO', 'gancho 0-2 s: la cifra (voz repetida a propósito)'),
    (0.30, 4.10, 0.5, 'GANCHO', '«Nos vamos de caza» · contradicción'),
    (4.90, 21.05, 0.3, 'GANCHO', 'la escena en presente'),
    (24.70, 29.00, 0.6, 'GANCHO', 'heridos y las niñas (silencio antes)'),
    (29.40, 47.55, 0.4, 'GANCHO', 'no eran forasteros → 30 años antes'),
    (48.05, 57.70, 0.8, 'GANCHO', 'LA PROMESA: la versión que señalaba a dos mujeres (silencio antes)'),
    (58.20, 67.45, 0.3, 'GANCHO', 'promesa explícita: qué dijo el tribunal'),
    (68.00, 103.60, 0.5, 'I · LA TARDE', 'giro ~1:30: «la primera pieza del expediente»'),
    (104.00, 145.55, 0.4, 'I · LA TARDE', 'el herido, la Guardia Civil, la huida; «la primera página no es de 1990»'),
    (154.85, 165.90, 0.6, 'I · LA TARDE', 'bucle: «la primera víctima no murió en 1990» (se quita el «suscríbete» de 146 s)'),
    (167.20, 208.65, 0.6, 'II · LA PRIMERA PÁGINA', 'años 50-60, la linde, el noviazgo (versión)'),
    (209.20, 231.90, 0.8, 'II · LA PRIMERA PÁGINA', 'REVELACIÓN: la primera muerte la causaron los Izquierdo (silencio antes)'),
    (232.25, 266.90, 0.4, 'II · LA PRIMERA PÁGINA', 'el pueblo partido; convivir con el enemigo'),
    (267.40, 298.60, 0.8, 'II · LA PRIMERA PÁGINA', 'EL INCENDIO de 1984 (silencio antes)'),
    (298.95, 328.75, 0.4, 'II · LA PRIMERA PÁGINA', 'los cuatro hermanos; el ataque de Jerónimo'),
    (329.25, 346.35, 0.5, 'II · LA PRIMERA PÁGINA', 'pregunta a la audiencia'),
    (347.10, 386.98, 0.6, 'III · LA DETENCIÓN', 'la huida, dormidos en el campo, Castuera, el linchamiento'),
    (386.95, 455.75, 0.9, 'III · LA TELEVISIÓN', 'SEGUNDO GANCHO (mitad): la segunda historia, la televisión y el mito (silencio antes)'),
    (456.15, 488.70, 0.6, 'IV · EL JUICIO', 'enero de 1994; «no están locos e irán a la cárcel»'),
    (489.35, 538.60, 1.0, 'IV · EL JUICIO', 'CLÍMAX: la sentencia condena a los que dispararon, no a las hermanas (silencio de 1 s)'),
    (544.15, 569.70, 0.6, 'V · LA ÚLTIMA PÁGINA', 'Emilio 2006, Antonio 2010 (se quita «mándale este vídeo» de 539 s)'),
    (570.10, 610.50, 0.5, 'V · LA ÚLTIMA PÁGINA', 'las víctimas y el pueblo'),
    (611.00, 652.45, 0.6, 'CIERRE', 'lo que consta / lo que no consta'),
    (653.00, 682.40, 0.8, 'CIERRE', 'la respuesta del tribunal (silencio antes)'),
    (682.95, 702.35, 0.3, 'CIERRE', 'pregunta + puente al siguiente expediente → pantalla final 20 s'),
]
CARTELA = 2.4                                    # cartela de capítulo (sin voz, con diseño sonoro) al empezar cada acto I-V
out = []; t = 0.0; previo = None
for a, b, pz, acto, nota in ORDEN:
    num = acto.split(' ')[0]
    if num in ('I', 'II', 'III', 'IV', 'V') and num != previo:
        out.append(dict(acto=acto, nota='CARTELA de capítulo: ' + acto, src=None, t0=round(t, 2), t1=round(t + CARTELA, 2), frases=[]))
        t += CARTELA
    previo = num if num in ('I', 'II', 'III', 'IV', 'V') else previo
    t += pz
    frs = [f for f in F if f[0] >= a - 0.01 and f[1] <= b + 0.01]
    out.append(dict(acto=acto, nota=nota, src=[a, b], t0=round(t, 2), t1=round(t + (b - a), 2), frases=[dict(t=round(t + f[0] - a, 2), d=round(f[1] - f[0], 2), texto=f[2]) for f in frs]))
    t += b - a
json.dump(dict(tramos=out, voz_fin=round(t, 2), pantalla_final=20.0, total=round(t + 20, 2)), open(os.path.join(AQ, 'piloto_linea.json'), 'w'), ensure_ascii=False, indent=1)
print('voz', round(t, 1), 's · total con pantalla final', round(t + 20, 1), 's =', f"{int((t+20)//60)}:{int((t+20)%60):02d}")
for o in out: print(f"{int(o['t0']//60)}:{o['t0']%60:05.2f}  {o['acto']:24} {o['nota']}")
