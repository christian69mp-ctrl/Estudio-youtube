"""Piloto asteroide · v5 · diseño sonoro con la REGLA DE VARIEDAD SONORA (GUIA_EDICION_EPICA.md, 27/12/2026).
- Banco real de efectos (MATERIAL/sfx, biblioteca de vidIQ): ≥ 40 archivos y ≥ 6 familias.
- Un mismo archivo: nunca antes de 90 s desde su uso anterior y como máximo 3 veces en el vídeo.
- Al menos el 50 % de los cortes van en seco (sin efecto); el silencio antes de una revelación es un recurso.
- Foley ligado a lo que se ve (cristal, pasos, teclado, agua, viento, mar, radar, obturador, reloj…).
- Auditoría: archivo → usos → instantes → intervalo mínimo.
"""
import json, os, wave
import numpy as np

SR = 48000
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', '..'))
BANCO = os.path.join(RAIZ, 'ESTUDIO', 'SFX_BANCO')
import csv, re, subprocess
MAN = {}
for _r in csv.DictReader(open(os.path.join(BANCO, 'MANIFIESTO.csv'))):
    _n = os.path.basename(_r['archivo']).rsplit('.', 1)[0]; MAN[_n] = dict(familia=_r['familia'], archivo=_r['archivo'], dur=float(_r['duracion_s']), licencia=_r['licencia'])
MIN_SEP, MAX_USOS = 90.0, 3
_cache = {}


def carga(fid):
    """FLAC del banco → float mono 48 kHz (niveles calibrados del banco: one-shots ≈ −16 LUFS, ambientes ≈ −28 LUFS)."""
    if fid not in _cache:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(BANCO, MAN[fid]['archivo']), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
        _cache[fid] = np.frombuffer(raw, np.float32).astype(np.float64)
    return _cache[fid]


def grupo(*bases):
    """Todos los archivos del banco cuyo nombre empieza por alguno de los descriptores dados (sin riser_ruido: suena a estática)."""
    return sorted(n for n in MAN if any(re.sub(r'_\d+$', '', n) == b for b in bases))


# familias y grupos de uso (nombres del banco)
G = {
    'whoosh': grupo('whoosh_aire', 'whoosh_rapido', 'whoosh_doppler', 'whoosh_grave'),
    'golpe': grupo('impacto_seco', 'impacto_tambor', 'impacto_metal'),
    'golpe_grande': grupo('impacto_cine', 'braam_cine'),
    'reverse': grupo('whoosh_succion_reverse', 'whoosh_aspiracion'),
    'riser': grupo('riser_tonal', 'riser_shepard', 'riser_tension'),
    'drone': grupo('drone_tenso', 'drone_agudo'),
    'glitch': grupo('digital_glitch'),
    'reloj': grupo('foley_reloj', 'foley_latido'),
    'trueno': grupo('impacto_distorsion'),   # v7: nunca un ambiente de 20 s como retumbe (era el ruido de 0:31 y 10:59)
}
CIUDAD, VIENTO, CAMPO = grupo('ambiente_ciudad_noche'), grupo('ambiente_viento'), grupo('ambiente_campo_noche')
FOLEY = {   # clave del plano → (archivos, modo, ganancia). Sin equivalente en el banco (agua, mar, aplausos, restaurante): se dejan en seco.
    'madrid_noche': (CIUDAD, 'cama', 1.3), 'atasco': (CIUDAD, 'cama', 1.4), 'calle_vacia': (CIUDAD, 'cama', 1.0), 'tejados': (CIUDAD, 'cama', 0.9), 'madrid_dia': (CIUDAD, 'cama', 0.9),
    'taiga': (VIENTO, 'cama', 1.4), 'desierto': (VIENTO, 'cama', 1.4), '323213main Petersmeteorites': (VIENTO, 'cama', 1.2), 'etretat': (VIENTO, 'cama', 1.2),
    'telescopio': (CAMPO, 'cama', 1.2), 'guadarrama': (CAMPO, 'cama', 1.1),
    'pasillo': (grupo('foley_pasos'), 'golpe', 0.8), 'cristal_roto': (grupo('foley_cristal'), 'golpe', 0.9),
    'sala_control': (grupo('foley_maquina_escribir', 'digital_teletipo'), 'golpe', 0.6), 'n:control_0': (grupo('digital_teletipo', 'foley_maquina_escribir'), 'golpe', 0.6),
    'n:control_1': (grupo('foley_maquina_escribir', 'digital_teletipo'), 'golpe', 0.6),
    'n:goldstone_0': (grupo('digital_escaneo', 'digital_bip'), 'golpe', 0.7), 'n:goldstone_1': (grupo('digital_escaneo', 'digital_bip'), 'golpe', 0.7), 'n:goldstone_2': (grupo('digital_bip', 'digital_escaneo'), 'golpe', 0.7),
    'n:observatorio_0': (grupo('foley_obturador'), 'golpe', 0.8), 'med': (grupo('digital_bip'), 'golpe', 0.7), 'movil': (grupo('digital_alarma'), 'golpe', 0.8),
    'ficha': (grupo('foley_papel_hoja', 'foley_sello'), 'golpe', 0.8), 'tung': (grupo('digital_escaneo'), 'golpe', 0.7),
    'ret': (grupo('digital_bip'), 'golpe', 0.7), 'med3': (grupo('digital_bip'), 'golpe', 0.7), 'elip': (grupo('digital_escaneo'), 'golpe', 0.6), 'nube:nace': (grupo('digital_escaneo'), 'golpe', 0.7), 'nube:encoge': (grupo('whoosh_succion_reverse'), 'golpe', 0.7),
    'comp:cono': (grupo('whoosh_grave', 'whoosh_doppler'), 'golpe', 0.7), 'comp:detalle': (grupo('drone_agudo'), 'cama', 0.5),
}


class Banco:
    def __init__(self): self.usos = {}; self.ev = []

    def libre(self, fid, t):
        u = self.usos.get(fid, [])
        return len(u) < MAX_USOS and all(abs(t - x) >= MIN_SEP for x in u)

    def pon(self, cands, t, gan, dur=None, fade=0.05, motivo='', fin=None):
        """fin: si se da, el sonido TERMINA en ese instante (succiones inversas y risers se alinean por el final)."""
        for fid in sorted(cands, key=lambda f: (len(self.usos.get(f, [])), sum(map(ord, f)) % 7)):
            if fin is not None: t = max(0.0, fin - min(MAN.get(fid, {}).get('dur', 1.0), dur or 99))
            if fid in MAN and self.libre(fid, t):
                if MAN[fid]['familia'] == 'ambiente': dur, fade, gan = min(dur or 6.0, 12.0), max(fade, 0.8), min(gan, 1.4)   # ambientes: siempre cama, nunca protagonistas
                self.usos.setdefault(fid, []).append(t); self.ev.append((t, fid, gan, dur, fade, motivo)); return fid
        return None


def disenar(SEG, S, TOTAL, MAPU, ESC):
    """Dos pasadas: 1) momentos clave (bólidos, onda, capítulos, logo, golpes fuertes) eligen primero; 2) el resto. La regla de 90 s / 3 usos no depende del orden."""
    b = Banco(); cortes = len(SEG) - 1; con_sfx = set(); sting = set(); n_cap = 0
    for fase in (0, 1, 2):
        n_reg = 0; n_g = 0; ult_destello = -99
        for i, (t0, t1, k) in enumerate(SEG):
            txt, vis, op = S[k]; dur = t1 - t0
            if fase == 0:   # la onda expansiva es el sonido más grande del vídeo: elige antes que nadie
                if op.get('tiembla'): b.pon(grupo('braam_cine') + G['golpe_grande'], t0 + 0.05, 1.0, motivo='onda expansiva (impacto)'); b.pon(G['trueno'], t0 + 0.3, 0.8, motivo='onda expansiva (retumbe)'); b.pon(grupo('foley_cristal'), t0 + 1.4, 0.8, motivo='onda: cristales que vibran')
                continue
            if i > 0:
                puesto = None
                if fase == 1:
                    if vis[0] == 'cap':   # stinger de logo: mismo diseño, SFX distinto en cada capítulo (no se repite ningún archivo entre stingers)
                        n_cap += 1; b.pon(G['reverse'], t0, 0.8, motivo='tarjeta de capítulo (succión)', fin=t0)
                        w_ = b.pon([f for f in G['whoosh'] if f not in sting], t0, 0.8, motivo=f'stinger de logo {n_cap}: giro'); sting.add(w_)
                        puesto = b.pon([f for f in G['golpe'] if f not in sting], t0 + 0.6, 0.9, motivo=f'stinger de logo {n_cap}: asiento'); sting.add(puesto)
                    elif txt == 'LOGO':
                        puesto = b.pon(grupo('whoosh_doppler') + G['whoosh'], max(0, t0 - 0.1), 0.8, motivo='logo')
                        b.pon(G['golpe'], t0 + 0.8, 0.7, motivo='logo')
                    elif op.get('g') == 2:
                        puesto = b.pon(G['golpe_grande'] + G['golpe'], t0, 0.95, motivo='golpe fuerte')
                else:
                    if vis[0] == 'cap' or txt == 'LOGO' or op.get('g') == 2: pass
                    elif op.get('g'):
                        n_g += 1
                        if n_g % 2 == 1: puesto = b.pon(G['golpe'] + G['glitch'], t0, 0.75, motivo='golpe')
                    elif not op.get('s'):
                        n_reg += 1
                        if n_reg % 3 == 0: puesto = b.pon(G['whoosh'], max(0, t0 - 0.12), 0.7, motivo='transición')
                if puesto: con_sfx.add(i)
            vs = vis[1] if vis[0] == 'multi' else [vis]
            for j, v in enumerate(vs):
                a, c = t0 + dur * j / len(vs), t0 + dur * (j + 1) / len(vs)
                if fase == 2:
                    clave = 'ficha' if v[0] == 'ficha' else (v[0] + ':' + v[1] if v[0] in ('comp', 'nube') else v[0] if v[0] in ('med', 'tung', 'ret', 'med3', 'elip') else (v[1] if len(v) > 1 and isinstance(v[1], str) else None))
                    if clave in FOLEY:
                        cands, modo, gan = FOLEY[clave]
                        if modo == 'cama': b.pon(cands, a, gan, dur=c - a, fade=0.4, motivo='foley: ' + clave)
                        else: b.pon(cands, a + 0.15, gan, motivo='foley: ' + clave)
                    continue
                ub = None; uba = 0
                if v[0] == 'bol':
                    ra = MAPU.get(v[1], (v[1], 0, 1)); ubs = ESC[ra[0]]['ub']
                    if ra[1] <= ubs <= ra[2]: ub = (ubs - ra[1]) / (ra[2] - ra[1])
                    if ubs - ra[1] > 0.1: b.pon(G['riser'], a, 0.9, dur=(c - a) * (ub or 1), fade=0.1, motivo='bólido: aproximación', fin=a + (c - a) * (ub or 1))
                if v[0] == 'pen' and v[1] == 'impacto':
                    ra = (v[2], v[3]) if len(v) > 2 else (0, 1)
                    if ra[0] <= 0.55 <= ra[1]: ub = (0.55 - ra[0]) / (ra[1] - ra[0])
                    if 0.55 - ra[0] > 0.1: b.pon(G['riser'] + G['reverse'], a, 0.9, dur=(c - a) * (ub or 1), fade=0.1, motivo='bólido 3D: aproximación', fin=a + (c - a) * (ub or 1))
                if ub is not None:
                    tb = a + (c - a) * ub
                    if tb - ult_destello > 20:
                        b.pon(G['golpe_grande'], tb, 1.0, motivo='bólido: destello'); b.pon(G['trueno'], tb + 0.4, 0.6, motivo='bólido: retumbe')
                    else:
                        b.pon(G['reverse'], tb, 0.8, motivo='bólido: destello (la onda aún no ha llegado)', fin=tb)
                    ult_destello = tb
            if fase == 1:
                if op.get('acto') in (5, 7, 8): b.pon(G['drone'], t0, 0.6, dur=min(9.0, dur * 3), fade=1.0, motivo='inicio de tramo tenso (drone)')
            else:
                if op.get('tic') or vis[0] == 'cont': b.pon(G['reloj'], t0, 0.7, dur=min(3.0, dur), fade=0.2, motivo='cuenta atrás: reloj')
                if op.get('riser'): b.pon(G['riser'], t0, 0.8, dur=min(4.0, dur), fade=0.3, motivo='tensión', fin=t0 + min(4.0, dur))
                if op.get('alerta'): b.pon(grupo('digital_alarma'), t0 + 0.3, 0.8, motivo='alerta al móvil')
        if fase == 1:   # tarjeta final con el logo grande
            tf = TOTAL - 18; b.pon([f for f in grupo('whoosh_doppler', 'whoosh_grave') if f not in sting], max(0, tf - 0.1), 0.8, motivo='tarjeta final: logo')
            b.pon([f for f in G['golpe_grande'] if f not in sting], tf + 0.9, 0.8, motivo='tarjeta final: asiento del logo')
    return b, cortes, cortes - len(con_sfx)


def mezcla(b, n):
    out = np.zeros(n)
    for t, fid, gan, dur, fade, _ in b.ev:
        x = carga(fid)
        if dur: x = x[:int(dur * SR)]
        L = len(x); f = max(1, int(fade * SR))
        env = np.minimum(1, np.minimum(np.arange(L) / f, (L - np.arange(L)) / f)) if dur else np.minimum(1, (L - np.arange(L)) / int(0.02 * SR))
        i0 = int(t * SR); e = min(n, i0 + L)
        if e > i0: out[i0:e] += x[:e - i0] * env[:e - i0] * gan
    return out


def eventos_csv(b, ruta):
    with open(ruta, 'w') as f:
        f.write('t_segundos,archivo\n')
        for t, fid, *_ in sorted(b.ev): f.write(f'{t:.2f},{MAN[fid]["archivo"]}\n')


def auditoria(b, cortes, secos, ruta):
    fams = sorted({MAN[f]['familia'] for f in b.usos})
    L = ['# Auditoría de SFX · piloto asteroide v5', '', f'- Archivos distintos usados: **{len(b.usos)}** (banco: {len(MAN)}) · familias: **{len(fams)}** ({", ".join(fams)})',
         f'- Cortes: {cortes} · en seco: {secos} (**{100 * secos / max(1, cortes):.0f} %**) · eventos de sonido: {len(b.ev)}',
         f'- Regla 2 (≥ {MIN_SEP:.0f} s entre usos, ≤ {MAX_USOS} usos): ' + ('**CUMPLE**' if all(len(u) <= MAX_USOS and all(y - x >= MIN_SEP for x, y in zip(sorted(u), sorted(u)[1:])) for u in b.usos.values()) else '**NO CUMPLE**'),
         '- Origen: banco compartido ESTUDIO/SFX_BANCO (síntesis propia, licencia propia, apta para uso comercial sin atribución).', '',
         '| Archivo | Familia | Usos | Instantes (s) | Intervalo mínimo |', '|---|---|---|---|---|']
    for fid, u in sorted(b.usos.items(), key=lambda kv: kv[1][0]):
        u = sorted(u); im = min((y - x for x, y in zip(u, u[1:])), default=None)
        L.append(f'| {fid} | {MAN[fid]["familia"]} | {len(u)} | {", ".join(f"{x:.1f}" for x in u)} | {"—" if im is None else f"{im:.0f} s"} |')
    L += ['', '## Eventos en orden', '', '| t (s) | Archivo | Motivo |', '|---|---|---|'] + [f'| {t:.1f} | {fid} | {m} |' for t, fid, _, _, _, m in sorted(b.ev)]
    open(ruta, 'w').write('\n'.join(L) + '\n')
