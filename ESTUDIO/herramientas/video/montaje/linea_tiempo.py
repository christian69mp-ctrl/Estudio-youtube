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
        import re as _re
        _malas = [w for (w, *_r) in self.words if _re.search(r"[/ˈˌɒəʃʒθðŋɪʊæɑɔɛʌɜɐ]", str(w))]
        if _malas:   # alerta 25/12: nombres propios en alfabeto fonético en los subtítulos
            raise SystemExit(f'PARADO: la línea de tiempo trae alfabeto fonético o «/»: {_malas[:5]}')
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


# ---------------------------------------------------------------- alineación con audio real (sin API)
def silencios(audio, db=-38, minimo=0.16):
    import subprocess
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', audio, '-af', f'silencedetect=n={db}dB:d={minimo}', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    s = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
    e = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    return list(zip(s, e[:len(s)]))


def duracion(audio):
    import subprocess
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', audio],
                                capture_output=True, text=True).stdout)


def _alinear(frs, dur, sil):
    """Asigna a cada frontera entre frases un silencio, minimizando el error de duración relativa (DP)."""
    import math
    sil = [x for x in sil if x[0] > 0.3 and x[1] < dur - 0.2]
    n = len(frs); m = len(sil)
    chars = [len(f['texto']) for f in frs]
    habla = dur - sum(e - s for s, e in sil)
    rate = sum(chars) / max(habla, 1)
    ini0 = 0.0
    INF = 1e18
    # dp[i][j]: frontera i (tras la frase i) en el silencio j
    dp = [[INF] * m for _ in range(n - 1)]; bk = [[-1] * m for _ in range(n - 1)]

    def coste(i, a, b, largo):
        d = max(b - a, 0.2); esp = chars[i] / rate
        return math.log(d / esp) ** 2 - 0.25 * min(largo, 0.8)
    for j in range(m):
        dp[0][j] = coste(0, ini0, sil[j][0], sil[j][1] - sil[j][0])
    for i in range(1, n - 1):
        for j in range(i, m):
            best = INF; arg = -1
            for k in range(i - 1, j):
                if dp[i - 1][k] >= INF:
                    continue
                c = dp[i - 1][k] + coste(i, sil[k][1], sil[j][0], sil[j][1] - sil[j][0])
                if c < best:
                    best, arg = c, k
            dp[i][j] = best; bk[i][j] = arg
    if n == 1:
        return [(ini0, dur)]
    # última frase
    best = INF; arg = -1
    for j in range(m):
        if dp[n - 2][j] < INF:
            c = dp[n - 2][j] + coste(n - 1, sil[j][1], dur, 0)
            if c < best:
                best, arg = c, j
    js = [arg]
    for i in range(n - 2, 0, -1):
        js.append(bk[i][js[-1]])
    js = js[::-1]
    spans = []; a = ini0
    for i in range(n):
        b = sil[js[i]][0] if i < n - 1 else dur
        spans.append((a, b)); a = sil[js[i]][1] if i < n - 1 else dur
    return spans


def construir_desde_audio(bloques_txt, audios, hueco=0.35, inicio=0.35):
    """bloques_txt: textos con etiquetas [tag]; audios: mp3 por bloque. Devuelve frases con tiempos absolutos
    (se asume que la locución final es la concatenación de los bloques con `hueco` s entre ellos, empezando en `inicio`)."""
    todas = []; off = inicio; p_base = 0
    for txt, au in zip(bloques_txt, audios):
        limpio = re.sub(r'\[[^\]]+\]\s*', '', txt)
        frs = frases(limpio)
        for f in frs:
            f['p'] += p_base
        p_base = frs[-1]['p'] + 1
        dur = duracion(au)
        spans = _alinear(frs, dur, silencios(au))
        for f, (a, b) in zip(frs, spans):
            f['ini'], f['fin'] = round(a + off, 3), round(b + off, 3)
            f['palabras'] = _palabras(f, f['ini'], f['fin'])
        todas += frs; off += dur + hueco
    return todas


# ---------------------------------------------------------------- alineación exacta con transcripción (Whisper)
def _n(w):
    return re.sub(r'[^\wáéíóúñü]', '', w.lower())


def construir_desde_whisper(bloques_txt, audios, palabras, hueco=0.35, inicio=0.35):
    """Como construir_desde_audio, pero con tiempos palabra a palabra de una transcripción
    (palabras: {bloque: [(palabra, ini, fin), ...]} con tiempos relativos a cada audio).
    Las palabras del guion que la transcripción no reconoce igual (cifras, nombres) se interpolan entre vecinas."""
    import difflib
    todas = []; off = inicio; p_base = 0
    for b, (txt, au) in enumerate(zip(bloques_txt, audios), 1):
        frs = frases(re.sub(r'\[[^\]]+\]\s*', '', txt))
        for f in frs:
            f['p'] += p_base
        p_base = frs[-1]['p'] + 1
        ws = [w for f in frs for w in f['texto'].split()]
        tr = palabras[str(b)] if str(b) in palabras else palabras[b]
        sm = difflib.SequenceMatcher(None, [_n(w) for w in ws], [_n(x[0]) for x in tr], autojunk=False)
        t = [None] * len(ws)
        for a, c, n in sm.get_matching_blocks():
            for k in range(n):
                t[a + k] = (tr[c + k][1], tr[c + k][2])
        dur = duracion(au)
        # interpolación de huecos
        k = 0
        while k < len(ws):
            if t[k] is None:
                j = k
                while j < len(ws) and t[j] is None:
                    j += 1
                a0 = t[k - 1][1] if k > 0 else 0.0
                b0 = t[j][0] if j < len(ws) else dur
                pesos = [len(w) + 2 for w in ws[k:j]]; tot = sum(pesos); x = a0
                for q, pz in zip(range(k, j), pesos):
                    d = (b0 - a0) * pz / tot; t[q] = (x, x + d); x += d
                k = j
            k += 1
        q = 0
        for f in frs:
            n = len(f['texto'].split())
            f['palabras'] = [[w, round(s + off, 3), round(e + off, 3)] for w, (s, e) in zip(f['texto'].split(), t[q:q + n])]
            f['ini'] = f['palabras'][0][1]; f['fin'] = f['palabras'][-1][2]; q += n
        todas += frs; off += dur + hueco
    return todas
