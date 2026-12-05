"""Línea de tiempo palabra a palabra a partir del texto de locución.

Fuentes de tiempo, por prioridad:
  1. Alineación de ElevenLabs (JSON con characters / character_start_times_seconds / character_end_times_seconds).
  2. Tiempos medidos de frases (lista de (inicio, fin)) para las primeras frases (p. ej. una muestra de voz).
  3. Estimación por caracteres (ritmo calibrado con la muestra de «Santiago»).
"""
import json, re

CPS = 16.0          # caracteres por segundo de habla pura (calibrado con la muestra)
PAUSA_FRASE = 0.45
PAUSA_PARRAFO = 0.75


def frases(texto):
    out = []
    for p, par in enumerate([x.strip() for x in texto.split('\n\n') if x.strip()]):
        for s in re.split(r'(?<=[.!?…])\s+', par):
            if s.strip():
                out.append({'p': p, 'texto': s.strip()})
    return out


def _palabras(fr, ini, fin):
    ws = fr['texto'].split()
    pesos = [len(w) + 2 for w in ws]
    tot = sum(pesos); t = ini; res = []
    for w, pz in zip(ws, pesos):
        d = (fin - ini) * pz / tot
        res.append([w, round(t, 3), round(t + d, 3)]); t += d
    return res


def construir(texto, medidos=None, alineacion=None, inicio=0.35):
    fs = frases(texto)
    if alineacion:
        return _desde_alineacion(fs, alineacion, inicio)
    t = inicio; medidos = medidos or []
    for i, fr in enumerate(fs):
        if i < len(medidos):
            ini, fin = medidos[i][0] + inicio, medidos[i][1] + inicio
        else:
            if i == len(medidos) and medidos:
                t = medidos[-1][1] + inicio + PAUSA_FRASE
            ini = t; fin = ini + len(fr['texto']) / CPS
        fr['ini'], fr['fin'] = round(ini, 3), round(fin, 3)
        fr['palabras'] = _palabras(fr, ini, fin)
        nxt_par = i + 1 < len(fs) and fs[i + 1]['p'] != fr['p']
        t = fin + (PAUSA_PARRAFO if nxt_par else PAUSA_FRASE)
    return fs


def _desde_alineacion(fs, al, inicio):
    chars = al['characters']; st = al['character_start_times_seconds']; en = al['character_end_times_seconds']
    flat = ''.join(chars); pos = 0
    for fr in fs:
        res = []
        for w in fr['texto'].split():
            k = flat.find(w, pos)
            if k < 0:
                k = pos
            e = min(k + len(w) - 1, len(en) - 1)
            res.append([w, round(st[k] + inicio, 3), round(en[e] + inicio, 3)]); pos = k + len(w)
        fr['palabras'] = res; fr['ini'] = res[0][1]; fr['fin'] = res[-1][2]
    return fs


class Linea:
    def __init__(self, fs):
        self.fs = fs
        self.words = [(w, s, e, i) for i, f in enumerate(fs) for (w, s, e) in f['palabras']]
        self.fin = fs[-1]['fin']

    @staticmethod
    def _norm(s):
        return re.sub(r'[^\wáéíóúñü ]', '', s.lower())

    def t(self, ancla, desde=0.0):
        """Tiempo de inicio de la primera aparición de `ancla` (texto) a partir de `desde`."""
        objetivo = self._norm(ancla).split()
        n = len(objetivo)
        for k in range(len(self.words) - n + 1):
            if self.words[k][1] < desde - 0.01:
                continue
            if [self._norm(self.words[k + j][0]) for j in range(n)] == objetivo:
                return self.words[k][1]
        raise KeyError(f'Ancla no encontrada: {ancla!r} (desde {desde:.1f}s)')

    def guardar(self, ruta):
        json.dump(self.fs, open(ruta, 'w'), ensure_ascii=False, indent=1)
