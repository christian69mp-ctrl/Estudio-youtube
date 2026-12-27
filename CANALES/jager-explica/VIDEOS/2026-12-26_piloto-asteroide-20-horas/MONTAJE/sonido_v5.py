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
DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'MATERIAL', 'sfx')
MAN = json.load(open(os.path.join(DIR, 'sfx.json')))
MIN_SEP, MAX_USOS = 90.0, 3
_cache = {}


def carga(fid):
    if fid not in _cache:
        w = wave.open(os.path.join(DIR, MAN[fid]['archivo'])); n, sw, ch, sr = w.getnframes(), w.getsampwidth(), w.getnchannels(), w.getframerate()
        b = np.frombuffer(w.readframes(n), np.uint8)
        if sw == 3: x = (b.reshape(-1, 3).astype(np.int32) @ np.array([1, 256, 65536])); x = np.where(x >= 2 ** 23, x - 2 ** 24, x) / 2 ** 23
        elif sw == 2: x = b.view(np.int16) / 32768.0
        else: x = b.view(np.int32) / 2 ** 31
        x = x.reshape(-1, ch).mean(1) if ch > 1 else x
        if sr != SR: x = np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x)
        _cache[fid] = x / max(1e-6, np.abs(x).max())
    return _cache[fid]


# familias y grupos de uso (nombres del banco)
G = {
    'whoosh': ['whoosh-fast-swipe-with-tick-0106', 'whoosh-fast-metal-whoosh-12015', 'whoosh-fast-cloth-swish-12013', 'whoosh-abrasive-sand-close-pass-3807', 'whoosh-air-swish-compact-01',
               'whoosh-dry-paper-air-flick-1027', 'whoosh-low-air-displacement-0126', 'whoosh-card-flip-with-soft-landing-1154', 'whoosh-paper-fan-transition-0120', 'whoosh-powder-puff-transition-0112',
               'whoosh-heavy-fabric-flyby-0146', 'whoosh-cave-rush-transition-0144', 'whoosh-fast-metal-whoosh-12016', 'whoosh-abrasive-sand-close-pass-15797'],
    'golpe': ['boom-hollow-cinematic-tom-hit-1178', 'boom-dramatic-reveal-01', 'boom-double-low-thump-0176', 'boom-flat-slap-with-low-body-1176', 'boom-muffled-impact-under-speech-1172',
              'boom-archive-latch-reverse-lead-and-hit-3729', 'boom-sub-bass-drop-0171'],
    'golpe_grande': ['boom-cinematic-impact-01', 'boom-sub-bass-drop-0171', 'boom-dramatic-reveal-01'],
    'reverse': ['whoosh-reverse-suction-14672', 'whoosh-reverse-cymbal-swell-0008', 'whoosh-abrasive-sand-sweep-into-vacuum-3837'],
    'riser': ['boom-glassy-tension-riser-12061', 'boom-glassy-tension-riser-12062', 'horror-ratcheting-tension-build-0030', 'whoosh-snare-wire-tension-riser-long-swell-14384', 'whoosh-accelerating-ratchet-clicks-riser-short-build-13342'],
    'drone': ['horror-dark-drone-11487', 'horror-dark-suspense-drone-7349', 'horror-tension-drone-12419', 'horror-tension-drone-12420'],
    'glitch': ['glitch-digital-glitch-transition-12037', 'glitch-digital-glitch-transition-12038', 'glitch-airlock-seal-0925'],
    'reloj': ['click-clock-ticking-7099', 'foley-clock-ticking-11404', 'foley-desk-clock-ticking-bed-0897'],
    'trueno': ['nature-distant-rolling-thunder-6244', 'nature-thunder-rumble-01'],
}
# foley motivado por la imagen: clave del plano → (archivos candidatos, modo, ganancia)
FOLEY = {
    'madrid_noche': (['nature-city-street-ambience-7332', 'foley-busy-city-traffic-car-horns-6103'], 'cama', 0.30),
    'atasco': (['foley-busy-city-traffic-car-horns-6103', 'foley-police-car-siren-11681'], 'cama', 0.32),
    'calle_vacia': (['nature-city-street-ambience-7332'], 'cama', 0.22),
    'cena': (['foley-busy-dining-hall-murmur-6258', 'foley-drinking-glasses-clinking-6224'], 'cama', 0.30),
    'taiga': (['nature-quiet-snowy-woods-0755'], 'cama', 0.35),
    'desierto': (['foley-desert-wind-12408', 'nature-desert-wind-0725'], 'cama', 0.35),
    '323213main Petersmeteorites': (['nature-desert-wind-0725', 'foley-desert-wind-12408'], 'cama', 0.30),
    'etretat': (['nature-ocean-waves-0711', 'nature-rough-ocean-waves-6246'], 'cama', 0.35),
    'agua': (['foley-fast-water-pour-into-a-glass-14637'], 'golpe', 0.55),
    'pasillo': (['foley-footsteps-and-door-in-a-corridor-14534'], 'cama', 0.45),
    'cristal_roto': (['foley-tempered-side-window-breaking-shatter-14889', 'foley-wine-glass-ringing-from-a-tap-16213'], 'golpe', 0.65),
    'sala_control': (['typewriter-office-typing-bed-0876', 'typewriter-call-center-keyboard-activity-3073'], 'cama', 0.30),
    'n:control_0': (['typewriter-call-center-keyboard-activity-3073', 'typewriter-office-typing-bed-0876'], 'cama', 0.28),
    'n:control_1': (['typewriter-office-typing-bed-0876', 'typewriter-call-center-keyboard-activity-3073'], 'cama', 0.28),
    'n:dartimp_3': (['reaction-crowd-cheering-and-clapping-together-14414'], 'cama', 0.40),
    'n:goldstone_0': (['fun-radar-location-pulse-1238', 'ding-neutral-ui-beep-0051'], 'golpe', 0.45),
    'n:goldstone_1': (['fun-radar-location-pulse-1238', 'ding-confirmation-double-beep-0052'], 'golpe', 0.45),
    'n:goldstone_2': (['ding-confirmation-double-beep-0052', 'fun-radar-location-pulse-1238'], 'golpe', 0.45),
    'n:observatorio_0': (['click-camera-shutter-0201', 'click-film-camera-shutter-6107'], 'golpe', 0.55),
    'med': (['ding-neutral-ui-beep-0051', 'ding-confirmation-double-beep-0052', 'stamp-calculator-key-light-14174'], 'golpe', 0.45),
    'telescopio': (['nature-night-crickets-11541'], 'cama', 0.25),
    'guadarrama': (['nature-night-crickets-11541'], 'cama', 0.22),
    'movil': (['ding-notification-pileup-1119', 'ding-low-error-beep-0053'], 'golpe', 0.60),
    'ficha': (['foley-page-turn-compact-01', 'foley-page-turn-full-01', 'stamp-calculator-key-light-14174'], 'golpe', 0.55),
    'tung': (['glitch-digital-glitch-transition-12037', 'ding-message-received-soft-rattle-1115'], 'golpe', 0.45),
    'tejados': (['nature-city-street-ambience-7332'], 'cama', 0.20),
    'madrid_dia': (['nature-city-street-ambience-7332', 'foley-busy-city-traffic-car-horns-6103'], 'cama', 0.20),
}


class Banco:
    def __init__(self): self.usos = {}; self.ev = []

    def libre(self, fid, t):
        u = self.usos.get(fid, [])
        return len(u) < MAX_USOS and all(abs(t - x) >= MIN_SEP for x in u)

    def pon(self, cands, t, gan, dur=None, fade=0.05, motivo=''):
        for fid in sorted(cands, key=lambda f: len(self.usos.get(f, []))):
            if fid in MAN and self.libre(fid, t):
                self.usos.setdefault(fid, []).append(t); self.ev.append((t, fid, gan, dur, fade, motivo)); return fid
        return None


def disenar(SEG, S, TOTAL, MAPU, ESC):
    """Dos pasadas: 1) momentos clave (bólidos, onda, capítulos, logo, golpes fuertes) eligen primero; 2) el resto. La regla de 90 s / 3 usos no depende del orden."""
    b = Banco(); cortes = len(SEG) - 1; con_sfx = set()
    for fase in (0, 1, 2):
        n_reg = 0; n_g = 0; ult_destello = -99
        for i, (t0, t1, k) in enumerate(SEG):
            txt, vis, op = S[k]; dur = t1 - t0
            if fase == 0:   # la onda expansiva es el sonido más grande del vídeo: elige antes que nadie
                if op.get('tiembla'): b.pon(['boom-cinematic-impact-01'] + G['golpe_grande'], t0 + 0.05, 1.0, motivo='onda expansiva (impacto)'); b.pon(G['trueno'], t0 + 0.3, 0.8, motivo='onda expansiva (retumbe)'); b.pon(['foley-wine-glass-ringing-from-a-tap-16213', 'foley-tempered-side-window-breaking-shatter-14889'], t0 + 1.4, 0.5, motivo='onda: cristales que vibran')
                continue
            if i > 0:
                puesto = None
                if fase == 1:
                    if vis[0] == 'cap':
                        b.pon(G['reverse'], max(0, t0 - 1.6), 0.45, motivo='tarjeta de capítulo (succión)'); puesto = b.pon(G['golpe'], t0, 0.8, motivo='tarjeta de capítulo')
                    elif txt == 'LOGO':
                        puesto = b.pon(['whoosh-powder-puff-transition-0112', 'whoosh-card-flip-with-soft-landing-1154'] + G['whoosh'], max(0, t0 - 0.1), 0.5, motivo='logo')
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
                        if n_reg % 3 == 0: puesto = b.pon(G['whoosh'], max(0, t0 - 0.12), 0.45, motivo='transición')
                if puesto: con_sfx.add(i)
            vs = vis[1] if vis[0] == 'multi' else [vis]
            for j, v in enumerate(vs):
                a, c = t0 + dur * j / len(vs), t0 + dur * (j + 1) / len(vs)
                if fase == 2:
                    clave = 'ficha' if v[0] == 'ficha' else (v[0] if v[0] in ('med', 'tung') else (v[1] if len(v) > 1 and isinstance(v[1], str) else None))
                    if clave in FOLEY:
                        cands, modo, gan = FOLEY[clave]
                        if modo == 'cama': b.pon(cands, a, gan, dur=c - a, fade=0.4, motivo='foley: ' + clave)
                        else: b.pon(cands, a + 0.15, gan, motivo='foley: ' + clave)
                    continue
                ub = None; uba = 0
                if v[0] == 'bol':
                    ra = MAPU.get(v[1], (v[1], 0, 1)); ubs = ESC[ra[0]]['ub']
                    if ra[1] <= ubs <= ra[2]: ub = (ubs - ra[1]) / (ra[2] - ra[1])
                    if ubs - ra[1] > 0.1: b.pon(['whoosh-falling-through-air-0145'] + G['riser'], a, 0.5, dur=(c - a) * (ub or 1), fade=0.1, motivo='bólido: aproximación')
                if v[0] == 'pen' and v[1] == 'impacto':
                    ra = (v[2], v[3]) if len(v) > 2 else (0, 1)
                    if ra[0] <= 0.55 <= ra[1]: ub = (0.55 - ra[0]) / (ra[1] - ra[0])
                    if 0.55 - ra[0] > 0.1: b.pon(G['reverse'] + G['riser'], a, 0.5, dur=(c - a) * (ub or 1), fade=0.1, motivo='bólido 3D: aproximación')
                if ub is not None:
                    tb = a + (c - a) * ub
                    if tb - ult_destello > 20:
                        b.pon(G['golpe_grande'], tb, 1.0, motivo='bólido: destello'); b.pon(G['trueno'], tb + 0.4, 0.6, motivo='bólido: retumbe')
                    else:
                        b.pon(G['reverse'] + ['whoosh-cave-rush-transition-0144', 'glitch-airlock-seal-0925'], max(0, tb - 0.6), 0.55, motivo='bólido: destello (la onda aún no ha llegado)')
                    ult_destello = tb
            if fase == 1:
                if op.get('acto') in (5, 7, 8): b.pon(G['drone'], t0, 0.28, dur=min(9.0, dur * 3), fade=1.0, motivo='inicio de tramo tenso (drone)')
            else:
                if op.get('tic') or vis[0] == 'cont': b.pon(G['reloj'], t0, 0.45, dur=min(3.0, dur), fade=0.2, motivo='cuenta atrás: reloj')
                if op.get('riser'): b.pon(G['riser'], t0, 0.45, dur=min(4.0, dur), fade=0.3, motivo='tensión')
                if op.get('alerta'): b.pon(['ding-low-error-beep-0053', 'ding-notification-pileup-1119'], t0 + 0.3, 0.6, motivo='alerta al móvil')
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


def auditoria(b, cortes, secos, ruta):
    fams = sorted({MAN[f]['familia'] for f in b.usos})
    L = ['# Auditoría de SFX · piloto asteroide v5', '', f'- Archivos distintos usados: **{len(b.usos)}** (banco: {len(MAN)}) · familias: **{len(fams)}** ({", ".join(fams)})',
         f'- Cortes: {cortes} · en seco: {secos} (**{100 * secos / max(1, cortes):.0f} %**) · eventos de sonido: {len(b.ev)}',
         f'- Regla 2 (≥ {MIN_SEP:.0f} s entre usos, ≤ {MAX_USOS} usos): ' + ('**CUMPLE**' if all(len(u) <= MAX_USOS and all(y - x >= MIN_SEP for x, y in zip(sorted(u), sorted(u)[1:])) for u in b.usos.values()) else '**NO CUMPLE**'),
         '- Origen: biblioteca de efectos de vidIQ (gratuita); condiciones de uso [PENDIENTE de confirmar]. Detalle en MATERIAL/sfx/sfx.json.', '',
         '| Archivo | Familia | Usos | Instantes (s) | Intervalo mínimo |', '|---|---|---|---|---|']
    for fid, u in sorted(b.usos.items(), key=lambda kv: kv[1][0]):
        u = sorted(u); im = min((y - x for x, y in zip(u, u[1:])), default=None)
        L.append(f'| {fid} | {MAN[fid]["familia"]} | {len(u)} | {", ".join(f"{x:.1f}" for x in u)} | {"—" if im is None else f"{im:.0f} s"} |')
    L += ['', '## Eventos en orden', '', '| t (s) | Archivo | Motivo |', '|---|---|---|'] + [f'| {t:.1f} | {fid} | {m} |' for t, fid, _, _, _, m in sorted(b.ev)]
    open(ruta, 'w').write('\n'.join(L) + '\n')
