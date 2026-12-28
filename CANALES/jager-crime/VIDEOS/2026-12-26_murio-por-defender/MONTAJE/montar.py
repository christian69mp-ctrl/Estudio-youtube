"""«Murió por defender a una desconocida» · PILOTO v4 CON VOZ REAL (Carmen; tiempos reales por frase). Antes: SIN VOZ (orden de Christian vía Operaciones, 26/12/2026).
Montaje completo con el guion visual (PILOTO_04), música, diseño sonoro, textos, subtítulos HP (guion en pantalla a
147 ppm) y logo del canal tras el gancho. Cuando Christian apruebe, se graba la voz y la línea de tiempo se recalcula.

Uso: python3 montar.py fotos t1 t2 … | reparto | video [t0 t1] | audio | final | hoja
Salida: SALIDA/murio_por_defender_PILOTO_SIN_VOZ.mp4
"""
import os, sys, json, math, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(AQUI)
HERR = os.path.join(VID, '../../../../ESTUDIO/herramientas/video/montaje')
sys.path[:0] = [HERR, AQUI, os.path.join(VID, 'PILOTO')]
import linea_tiempo as LT
import motor as M
import estilo_hp as S
import motor2_hp as M2
import guion as GU
import anim_mpd  # noqa: F401  (hp_mapa, hp_siluetas, hp_curva, hp_negro)

SAL = os.path.join(AQUI, 'SALIDA'); os.makedirs(SAL, exist_ok=True)
NOMBRE = 'murio_por_defender_PILOTO_v8'
SUBS_GRABADOS = False
CART, FINAL, LOGO_D, CRED, STING = 3.0, 20.0, 1.5, 4.0, 0.7   # v5: norma de marca (logo ~1,5 s · stinger 0,7 s)
BLO = ['0_gancho', '1_madrugada', '2_monopatin', '3_profesor', '4_mito38', '5_precio']
TJ = json.load(open(os.path.join(VID, 'AUDIO', 'voz', 'tiempos.json')))
# v7 · tramo «deber de socorro» (art. 195 CP): plano de cada frase nueva (tema, imagen fija o None)
TRAMO195 = {
    "Y hay algo que casi nadie sabe.": (['archivo'], None),
    "En España, ayudar no es solo un gesto. También es una obligación.": (['justicia'], None),
    "El artículo 195 del Código Penal castiga, con multa de tres a doce meses, a quien no socorre a una persona desamparada y en peligro manifiesto y grave, cuando puede hacerlo sin riesgo propio ni de terceros.": (['archivo'], None),
    "Y añade una segunda parte: quien no pueda socorrer tiene que pedir auxilio a otros, con urgencia.": (['gente'], None),
    "Fíjate en lo que dice. Y en lo que no dice.": (['archivo'], None),
    "La ley no te pide que seas un héroe.": (['gente'], None),
    "No te pide que te enfrentes a nadie, ni que arriesgues tu vida.": (['gente'], None),
    "Te pide lo que la alcaldesa destacó de José Vicente: no pasar de largo.": (None, ['pf6843880']),     # farolillo (leitmotiv «se quedó»)
    "Y a veces, para eso, basta con una llamada.": (None, ['pf7418800']),       # el teléfono, puente con «LLAMA AL 112»
}
H_, R_ = S.HUESO, S.LACRE_V
LOGO = os.path.join(AQUI, '3d', 'logo_raw')
FONDO_FINAL = os.path.join(AQUI, '3d', 'final_valencia')      # v5: calle de València de noche (pf973511), sin nieve (Operaciones, 27/12)


def _fondo_final(n=40):
    """Fotogramas de empuje lento sobre pf973511 para la pantalla final (se generan si faltan; no van a git)."""
    if os.path.isdir(FONDO_FINAL) and len(os.listdir(FONDO_FINAL)) >= n:
        return
    import glob
    os.makedirs(FONDO_FINAL, exist_ok=True)
    src = Image.open(glob.glob(os.path.join(VID, 'MATERIAL', 'fotos', 'pf973511.*'))[0]).convert('RGB')
    sw, sh = src.size; base = min(sw / 16, sh / 9)
    for i in range(n):
        z = 1.0 + 0.06 * i / (n - 1); cw, ch = 16 * base / z, 9 * base / z; x0, y0 = (sw - cw) / 2, (sh - ch) / 2
        src.resize((1920, 1080), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)).save(os.path.join(FONDO_FINAL, f'f_{i:05d}.jpg'), quality=90)


_fondo_final()


# ------------------------------------------------------------------ línea de tiempo REAL (locución de Carmen, AUDIO/voz/tiempos.json)
def linea():
    """Cartela → bloque de voz (tiempos reales por frase) → … ; logo tras el gancho; las marcas S quedan en el hueco real de la voz."""
    fs = []; t = 0.0; marcas = []; voz = []
    for bi, (acto, nota, frs) in enumerate(GU.G):
        c = next((f for f in frs if isinstance(f, tuple) and f[0] == 'C'), None)
        if c:
            marcas.append(('C', t, CART, c[1])); t += CART
        off = t; d = TJ[BLO[bi]]; voz.append((BLO[bi], off))
        F = d['frases']; k = 0; prev_fin = off
        while k < len(F):
            f = F[k]; txt = f['txt']; ini, fin = off + f['ini'], off + f['fin']
            pal = LT._palabras({'texto': txt}, ini, fin)
            if txt.endswith(':') and k + 1 < len(F) and F[k + 1]['txt'].startswith('No es el primero'):
                g = F[k + 1]; t2 = g['txt'][0].lower() + g['txt'][1:]
                pal += LT._palabras({'texto': t2}, off + g['ini'], off + g['fin']); txt = txt + ' ' + t2; fin = off + g['fin']; k += 1
            if f['pausa_previa'] not in (0, 0.0, 0.7) and fs:
                marcas.append(('S', prev_fin, ini - prev_fin, f['pausa_previa']))
            vi = None if txt in TRAMO195 else sum(1 for x in fs if x['vi'] is not None)     # índice del plan visual de la fase 3 (las frases nuevas no cuentan)
            fs.append({'p': len(fs), 'vi': vi, 'texto': txt, 'ini': round(ini, 3), 'fin': round(fin, 3), 'acto': acto, 'palabras': pal})
            prev_fin = fin; k += 1
        t = off + d['dur']
        if any(isinstance(f, tuple) and f[0] == 'L' for f in frs):
            marcas.append(('L', t, LOGO_D, LOGO_D)); t += LOGO_D
    L = LT.Linea(fs); L.marcas = marcas; L.voz = voz; L.total = t + FINAL + CRED
    return L


# ------------------------------------------------------------------ temas de fondo por frase (guion visual §4)
REGLAS = [
 (r'Se metió a defender', ['terraza'], ['pf2314410']), (r'no volvió a casa', ['farola'], None),
 (r'Valencia\. Madrugada', ['valencia'], ['pf973511']), (r'casi las tres', [], ['pf973511', 'pf3265968']),
 (r'camarera', ['bar', 'terraza'], None), (r'decide no seguir', ['sombra'], ['pf2754908']),
 (r'Interviene\. Y lo', ['calle_noche'], None), (r'No sobrevive|no sobrevive', ['farola'], None),
 (r'no es el primero|otros españoles', ['archivo'], None), (r'monopatín en la mano|Londres con un monopatín', ['monopatin'], ['px31215']),
 (r'Majadahonda', ['calle_noche'], None), (r'lo cambia todo|pide ayuda', ['camara'], None), (r'mal contado', ['prensa', 'archivo'], None),
 (r'Empecemos por Valencia', ['valencia'], ['pf973501']), (r'cara ni el nombre|Por respeto', ['archivo'], None),
 (r'policía y la prensa', ['prensa'], None), (r'caso abierto', ['justicia'], None),
 (r'Domingo, 6 de diciembre', ['valencia', 'calle_noche'], None), (r'Joaquín Costa', ['valencia'], ['pf973511']),
 (r'zonas de copas', ['terraza', 'bar'], ['pf791167']), (r'agresión sexual\.$', ['bar'], None),
 (r'No la conoce', ['sombra', 'calle_noche'], None), (r'intervino para mediar', ['policia'], None),
 (r'Ponerse en medio', ['calle_noche'], None), (r'Y lo apuñalan', ['calle_noche'], None),
 (r'prisión provisional, sin fianza', ['prision'], None), (r'investigados por homicidio|tribunal', ['justicia'], None),
 (r'ningún juicio', ['archivo'], None), (r'Ayuntamiento de València anuncia', ['valencia_dia'], ['pf973501']),
 (r'título póstumo\. De las', [], ['pf973501', 'pf3265966']), (r'no pasar de largo|por permanecer', ['calle_noche'], None),
 (r'^Se quedó', ['farola'], None), (r'Podía haberse ido|se habría ido', ['gente'], None), (r'Guarda esa idea', ['archivo'], None),
 (r'por qué él sí', ['ventanas'], None), (r'irse a Londres', ['londres'], ['pf2715']),
 (r'3 de junio de 2017', ['londres'], ['pf5762070']), (r'Ferrol', ['ferrol'], ['pf3178800']), (r'blanqueo', ['city'], None),
 (r'patinar', ['monopatin'], ['px8254']), (r'Borough Market', ['borough'], ['pf678706']),
 (r'atentado terrorista|cuchillos a la gente|ocho personas', ['londres_calle', 'policia_uk'], None),
 (r'atacando a alguien|relatos, a una mujer', ['londres_calle'], None), (r'nadie espera de un hombre|Se lanza|Con el monopatín', ['monopatin'], None),
 (r'Ignacio no sobrevive|su familia no sabe|7 de junio', ['homenaje', 'ventanas'], None), (r'Boletín Oficial', ['archivo'], None),
 (r'George Medal', ['londres'], None), (r'Las Rozas', ['archivo', 'prensa'], None), (r'héroe del monopatín', ['prensa'], None),
 (r'Valencia y Londres|Recapitulemos', ['archivo'], None), (r'Valencia, 2026', ['valencia'], None), (r'Londres, 2017', ['borough'], None),
 (r'misma decisión|en segundos', ['reloj'], None), (r'Ninguno', ['policia'], None),
 (r'no todos los que intervienen|también tiene un precio', ['hospital'], None),
 (r'Agosto de 2008', ['calle_noche'], None), (r'profesor\.$', ['aula'], None), (r'agrediendo a una mujer|Y se mete', [], ['pf89197', 'pf4316208']),
 (r'coma', ['hospital'], None), (r'España entera|país entero', ['tv'], None), (r'Ministerio de Igualdad', ['prensa'], None),
 (r'envía a prisión|libertad provisional', ['prision', 'justicia'], None), (r'se tuerce', ['archivo'], None),
 (r'juicio nunca|Nunca fue juzgado', ['justicia'], None), (r'Neira sobrevivió|hemorragia', ['hospital'], None),
 (r'no lo vamos a afirmar|Nadie ha demostrado', ['archivo'], None), (r'acabó en coma\.$', ['silla'], None),
 (r'Tres casos|Tres hombres', ['archivo'], None), (r'pregunta incómoda|qué hacían los demás|respuesta: nada', ['ventanas'], None),
 (r'Nueva York, marzo de 1964', ['nyc'], ['pf6507350']), (r'Queens', [], ['pf5226680']), (r'New York Times publica', ['prensa'], None),
 (r'Treinta y ocho vecinos|Treinta y ocho testigos', ['ventanas', 'nyc'], None), (r'psicología|Darley', ['aula'], None),
 (r'intercomunicador', ['intercom'], None), (r'únicos que lo oyen|más gente escuchando', ['gente'], None),
 (r'Cuanta más gente|lo haga otro', ['gente'], None), (r'oído mil veces', ['aula'], None), (r'aquí viene el giro', ['archivo'], None),
 (r'no era verdad', ['nyc'], None), (r'revisión publicada|Ni de que vieran', ['archivo'], None),
 (r'propio New York Times|exagerado enormemente', ['prensa'], None), (r'dos sombras|gritó al agresor', ['ventanas', 'nyc'], None),
 (r'gran símbolo', ['prensa'], None), (r'Fuera del laboratorio', ['gente'], None), (r'2019, un equipo', ['archivo'], None),
 (r'cámaras de seguridad|doscientos diecinueve', ['camara'], None), (r'Lancaster', ['amsterdam', 'ciudad_cabo'], ['pf1150319']),
 (r'Tres países|Ciudad del Cabo, que', ['ciudad_cabo'], ['pf800681']), (r'nueve de cada diez|Nueve de cada diez|todavía más sorprendente', ['gente'], None),
 (r'héroes de película', ['gente'], None), (r'aparta al agresor', ['calle_noche'], None),
 (r'más testigos hay|Justo lo contrario', ['gente'], None), (r'no eran una rareza|casi siempre hace alguien', ['valencia', 'borough'], None),
 (r'mide una cosa|No mide qué|observación', ['camara'], None), (r'parte que duele', ['silla'], None),
 (r'acaba bien|acabaron mal', ['prensa'], None), (r'tres terroristas armados', [], ['pf678706', 'pf3822975']),
 (r'siguen investigadas', ['valencia'], None), (r'a quien defendieron|no estuvo solo', [], ['pf973511', 'pf2590544']),
 (r'sigue abierta|qué pasó exactamente', ['archivo'], None), (r'recibirá en febrero', ['valencia_dia'], None),
 (r'su medalla y su calle', ['madrid', 'ferrol'], None), (r'Jesús Neira tuvo', ['tv'], None),
 (r'intervienen varias|Intervienen varias', ['gente'], None), (r'112', ['telefono'], None),
 (r'te pregunto a ti|Te habrías metido', ['terraza'], None), (r'siguiente expediente', ['calle_noche'], None),
]
DEF = {'GANCHO': ['calle_noche'], 'I · LA MADRUGADA': ['valencia', 'calle_noche'], 'II · EL MONOPATÍN': ['londres', 'borough'],
       'III · EL PROFESOR': ['calle_noche', 'archivo'], 'IV · EL MITO DE LOS 38': ['nyc', 'gente'], 'V · EL PRECIO': ['calle_noche']}
AFINES = {'terraza': ['bar', 'calle_noche'], 'bar': ['terraza'], 'farola': ['calle_noche'], 'calle_noche': ['farola'],
          'valencia': ['valencia_dia', 'calle_noche'], 'valencia_dia': ['valencia'], 'sombra': ['calle_noche'], 'monopatin': ['calle_noche', 'londres_calle'],
          'londres': ['borough', 'city'], 'borough': ['londres_calle'], 'londres_calle': ['borough'], 'city': ['londres'],
          'policia_uk': ['londres_calle'], 'policia': ['calle_noche'], 'homenaje': ['farola'], 'ferrol': ['madrid'], 'madrid': ['calle_noche'],
          'hospital': ['silla'], 'prision': ['justicia'], 'justicia': ['archivo', 'prision'], 'archivo': ['prensa'], 'prensa': ['archivo', 'tv'],
          'tv': ['prensa'], 'aula': ['archivo'], 'nyc': ['ventanas'], 'ventanas': ['nyc', 'calle_noche'], 'intercom': ['telefono'], 'telefono': ['intercom'],
          'gente': ['calle_noche', 'camara'], 'camara': ['gente', 'calle_noche'], 'amsterdam': [], 'ciudad_cabo': [],
          'reloj': ['calle_noche'], 'silla': ['archivo']}
COMODIN = ['calle_noche', 'archivo', 'farola']


def pool():
    import re  # noqa
    cat = json.load(open(os.path.join(VID, 'MATERIAL', 'catalogo.json'))); rv = json.load(open(os.path.join(VID, 'MATERIAL', 'revision.json')))
    return [dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), rec=None) for x in cat if x['id'] not in set(rv['descartes']) | FUERA]


def _plan_f3():
    """V y P2 del guion visual aprobado (PILOTO/fase3_4.py), leídos del fuente para no importar el montaje en bucle."""
    src = open(os.path.join(VID, 'PILOTO', 'fase3_4.py')).read()
    V = eval(src[src.index('V = {') + 4:src.index('\n}\n# ---- segundo') + 2])
    P2 = eval(src[src.index('P2 = {') + 5:src.index('\nLEITMOTIV')])
    return V, P2


def _ids(txt):
    """Imagen del plan: si es CC★ y no ha llegado de Drive, la alternativa «si no llega»; si no, los PX que nombra."""
    import re
    m = re.search(r'si no llega: (?:PX )?((?:pf|px)\d+)', txt)
    return [m.group(1)] if m else re.findall(r'\b((?:pf|px)\d+)', txt)


NIEVE = {'px63970', 'px63974', 'px90453', 'pf6895856'}   # v4: nieve; en València en diciembre induce a error → fuera (px63973 solo bajo la pantalla final)
FUERA = NIEVE | {'pf5226680', 'pf4684995'}   # + pf4684995: cara de un niño reconocible (Operaciones, v7)                  # + cartel «SUNNYSIDE»: el caso Genovese fue en Kew Gardens (barrio equivocado)
OVR = {7: ['pf3265966'], 8: ['pf2590544'], 96: ['cc18_kew_gardens'],   # 7-8: sin nieve · 96: Kew Gardens real (Commons n.º 18)
       23: ['cc03_canovas'], 35: ['cc06_policia_local_valencia'], 59: ['cc13_memorial_southwark']}   # v5: fotos de Commons que bajó Christian
CIUDADES = [(1.3, 'cc21_lancaster'), (3.3, 'pf1150319'), (5.35, 'pf800681')]   # frase 121: cada ciudad entra con su nombre (marcas de Whisper)
MAPA121 = 1.3
P2SKIP = {96, 144}        # 144: sin 2.º mazo seguido (v7)
# v6: HUECOS del cruce exacto Borriana × Joaquín Costa (Commons, CC BY-SA 4.0, Dorieo). Entran solos cuando el archivo está en MATERIAL/commons.
CRUCE = {4: 'cc_cruce_borriana_1', 23: 'cc_cruce_borriana_1', 143: 'cc_cruce_borriana_2'}
CRUCE_ALT = {4: ['pf789626']}            # mientras no llegue: calle nocturna (fuera la persiana con letrero LED, parecía un rótulo roto)
CRUCE_D = 5.0                              # 4-6 s con empuje lento


def _hay(nombre):
    return os.path.exists(os.path.join(VID, 'MATERIAL', 'commons', nombre + '.jpg'))
P2OVR = {40: ['pf400811']}                     # sustituye a px63974 (nieve)


def escenas(L):
    """Fase 3 (aprobada): cada frase abre con SU plano (V); las de más de 4,6 s llevan su 2.º plano (P2) a mitad de frase.
    Donde el plan es DOC/OSM/FICHA/GRAF/NE/NEGRO manda el evento y el fondo sale del tema de la frase (reglas v3)."""
    import re
    V, P2 = _plan_f3(); esc = []
    for fr in L.fs:
        if fr['vi'] is None:                                   # v7: frases del tramo del art. 195
            tm, im = TRAMO195[fr['texto']]; e = dict(t=fr['ini'], plano=3.2)
            if tm: e['tema'] = tm
            if im: e['img'] = im
            esc.append(e); continue
        i = fr['vi']; r = next(((tm, im) for pat, tm, im in REGLAS if re.search(pat, fr['texto'])), (DEF[fr['acto']], None))
        e = dict(t=fr['ini'] if i else 0.0, plano=3.2)
        if i in CRUCE and _hay(CRUCE[i]):
            esc.append(dict(t=fr['ini'] if i else 0.0, plano=CRUCE_D + 1, img=[CRUCE[i]], mov='in', hasta=fr['ini'] + CRUCE_D))
            continue
        ids = [x for x in (CRUCE_ALT.get(i) or OVR.get(i) or _ids(V[i][0])) if x not in FUERA]
        if len(ids) > 1:
            e['img'] = ids
        elif ids:
            e['img'] = ids; e['tema'] = r[0] or DEF[fr['acto']]
        else:
            if r[0]:
                e['tema'] = r[0]
            if r[1]:
                e['img'] = r[1]
        esc.append(e)
        if i == 121:
            esc += [dict(t=round(fr['ini'] + dt, 3), plano=9.0, img=[im]) for dt, im in CIUDADES]
            continue
        if i in P2 and i not in P2SKIP and fr['fin'] - fr['ini'] > 4.6:
            ids2 = [x for x in (P2OVR.get(i) or _ids(P2[i])) if x not in FUERA]
            if ids2:
                esc.append(dict(t=round((fr['ini'] + fr['fin']) / 2, 3), plano=3.2, img=ids2[:1], tema=r[0] or DEF[fr['acto']]))
    # huecos del cruce: la foto aguanta CRUCE_D s; lo que caía dentro se aparta y se retoma al acabar
    for c in [e for e in esc if e.get('hasta')]:
        dentro = [e for e in esc if c['t'] < e['t'] < c['hasta']]
        if dentro:
            esc = [e for e in esc if e not in dentro]
            esc.append(dict(dentro[-1], t=round(c['hasta'], 3)))
        c.pop('hasta')
    return sorted(esc, key=lambda e: e['t'])


# ------------------------------------------------------------------ rótulos (guion visual §4b)
def eventos(L):
    def T(frag, desde=0.0):
        for fr in L.fs:
            if fr['ini'] >= desde - 0.01 and frag in fr['texto']:
                return fr['ini'], fr['fin']
        raise KeyError(frag)
    ev = []

    def E(tipo, frag, dur=None, hasta=None, desde=0.0, off=0.0, **p):
        a, b = T(frag, desde)
        t1 = (T(hasta, a)[0] if hasta else (a + dur if dur else b + 0.25))
        ev.append(dict(tipo=tipo, t=a + off, dur=t1 - a - off, p=p))
    ME = lambda tipo, frag, plato, dur=None, hasta=None, desde=0.0, **p: ev.append(
        dict(tipo='hp_mesa', t=T(frag, desde)[0], dur=(T(hasta, T(frag, desde)[0])[0] - T(frag, desde)[0]) if hasta else (dur or 4.0),
             p=dict(tipo=tipo, p=p, plato=plato)))
    PAL = lambda frag, lineas, dur=2.4, size=150, desde=0.0, fondo=True: E('hp_palabra', frag, dur=dur, desde=desde, lineas=lineas, size=size, stagger=0.3, fondo=fondo)
    ETQ = lambda frag, texto, dur=3.6, desde=0.0: E('hp_etiqueta', frag, dur=dur, desde=desde, texto=texto)
    TEC = lambda frag, lineas, dur=4.4, desde=0.0: E('hp_tecleado', frag, dur=dur, desde=desde, lineas=lineas)
    RJ = json.load(open(os.path.join(VID, 'MATERIAL', 'documentos', 'rects.json'))); BJ = json.load(open(os.path.join(VID, 'MATERIAL', 'documentos', 'boe_rects.json')))
    HJ = json.load(open(os.path.join(VID, 'MATERIAL', 'documentos', 'h1.json')))

    def DOC(frag, pag, claves, fuente, hasta=None, dur=None, ancho=1900):
        if pag == 'boe':
            ruta = os.path.join(VID, 'MATERIAL', 'documentos', 'boe-1.png'); rs = [r for c in claves for r in BJ[c]]
        else:
            ruta = os.path.join(VID, 'MATERIAL', 'documentos', pag + '_full.png')
            rs = [[x * 2 for x in (h[1:] if c == 'h1' else h)] for c in claves for h in ([HJ[pag][-1]] if c == 'h1' else RJ[pag][c])]
        E('hp_documento', frag, dur=dur, hasta=hasta, ruta=ruta, rects=rs, fuente=fuente, ancho=ancho)
    NEG = lambda frag, texto, dur=2.0, desde=0.0, col=H_: E('hp_negro', frag, dur=dur, desde=desde, texto=texto, color=col)
    # ---- GANCHO
    DOC('Se metió a defender', 'val1', ['h1'], 'VALENCIA.ES · NOTA DEL AYUNTAMIENTO · 09/12/2026', hasta='Valencia. Madrugada', ancho=2400)
    PAL('Y no volvió a casa', [('NO VOLVIÓ A CASA', H_)], dur=2.2, size=150, fondo=False)      # v4: sobre la noticia real (no negro)
    E('hp_calle', 'Valencia. Madrugada', dur=2.9, base='valencia', zooms=[12, 13, 14, 15, 16, 17], zs=[12, 16.6], pin='VALÈNCIA', titulo='06 · 12 · 2026')
    TEC('casi las tres', ['03:00 · ZONA DE CÁNOVAS', 'VALÈNCIA'], dur=4.0)
    ETQ('camarera', 'SEGÚN LA INVESTIGACIÓN', dur=3.4)
    ME('hp_expediente', 'Se llama José Vicente', 'mesa_c', dur=2.6, rotulo='EXPEDIENTE · VALÈNCIA', lineas_previas=['NOMBRE: JOSÉ VICENTE', 'EDAD: 43 AÑOS', 'FOTO: SIN IMAGEN (POR RESPETO)'],
       frase='NO LA CONOCÍA', t_frase=0.4, t_subraya=1.0, atribucion='', lacre='06·12', t_lacre=1.6)
    PAL('No sobrevive', [('NO SOBREVIVE', H_)], dur=1.9, size=160, fondo=False)                 # v4: sobre la calle vacía (no negro)
    E('hp_mesa_carpetas', 'Y ahora viene lo que casi nadie', dur=5.6, carpetas=['VALÈNCIA · 2026', 'LONDRES · 2017', 'MAJADAHONDA · 2008'], titulo='NO ES EL PRIMERO')
    E('hp_mapa', 'Hay otros españoles', dur=3.4, vistas=[(-14, 34, 6, 52), (-20, 35.5, 20, 52.5)],
      pins=[(-0.3625, 39.4645, 'VALÈNCIA'), (-0.0877, 51.5055, 'LONDRES'), (-3.872, 40.473, 'MAJADAHONDA')], titulo='TRES ESPAÑOLES')
    PAL('Uno se enfrentó a tres terroristas', [('TRES TERRORISTAS', H_), ('UN MONOPATÍN', R_)], dur=2.8, size=130, fondo=False)
    E('hp_calle', 'Otro, un profesor', dur=3.6, base='majadahonda', zooms=[11, 12, 13], zs=[11.4, 13.2], pin='MAJADAHONDA', titulo='UN PROFESOR · 2008')   # v4: el lugar real (no Gran Vía)
    PAL('lo que pasa de verdad', [('¿QUÉ PASA DE VERDAD', H_), ('CUANDO ALGUIEN PIDE AYUDA?', R_)], dur=3.4, size=110)
    PAL('Porque casi todo', [('ESTÁ MAL CONTADO', R_)], dur=2.4, size=170)
    # LOGO (D-049) — 1,4 s en el hueco entre el gancho y la cartela I
    lg = next(m for m in L.marcas if m[0] == 'L')
    ev.append(dict(tipo='hp_video', t=lg[1], dur=lg[2], p=dict(carpeta=LOGO, fps=30, luz=1.0, nota='', grado=False)))
    # CARTELAS
    for (k, t0, d, n) in L.marcas:
        if k == 'C':
            ev.append(dict(tipo='hp_pestana', t=t0 + STING, dur=d - STING, p=dict(parte=f'CAPÍTULO {n}', titulo={'I': 'LA MADRUGADA', 'II': 'EL MONOPATÍN', 'III': 'EL PROFESOR', 'IV': 'EL MITO DE LOS 38', 'V': 'EL PRECIO'}[n])))
            ev.append(dict(tipo='hp_stinger', t=t0, dur=STING, p=dict(cap=n)))     # v5: stinger de logo, mismo diseño en cada capítulo
    # ---- I · LA MADRUGADA
    ME('hp_consta', 'Antes de seguir, una cosa', 'mesa_b', hasta='Lo que sabemos sale', consta=['Sin caras ni nombres de los investigados', 'Ningún dato de la mujer agredida', 'Solo hechos con fuente'], no=[])
    ETQ('Y es un caso abierto', 'CAUSA ABIERTA · TRES INVESTIGADOS · PRESUNCIÓN DE INOCENCIA', dur=5.6)
    TEC('Domingo, 6 de diciembre de 2026', ['DOMINGO, 6 DE DICIEMBRE DE 2026', 'HACIA LAS 03:00'], dur=4.6)
    E('hp_calle', 'En el cruce de las calles Borriana', dur=4.6, base='valencia', zooms=[12, 13, 14, 15, 16, 17], zs=[15.2, 17.4],
      pin='BORRIANA × JOAQUÍN COSTA', titulo='VALÈNCIA · 06·12·2026 · 03:00')
    ETQ('Según la investigación, una camarera está sufriendo una agresión sexual', 'SEGÚN LA INVESTIGACIÓN', dur=3.6)
    E('hp_cifra', 'José Vicente tiene 43 años', dur=3.0, n=43, pie='AÑOS · NO LA CONOCÍA')
    ME('hp_expediente', 'La policía lo resume', 'mesa_c', hasta='Mediar. Ponerse', rotulo='FUENTE POLICIAL · SEGÚN LA PRENSA',
       lineas_previas=['VALÈNCIA · 06·12·2026'], frase='«INTERVINO PARA MEDIAR»', t_frase=0.3, t_subraya=1.1, atribucion='Policía, según Telecinco y El Español', lacre='MEDIAR', t_lacre=2.0)
    PAL('Mediar. Ponerse en medio', [('PONERSE EN MEDIO.', H_), ('DECIR BASTA.', R_)], dur=3.2, size=130, fondo=False)
    E('hp_negro', 'Y lo apuñalan.', hasta='Dos días después', desde=T('Mediar.')[0], texto='Y LO APUÑALAN · NO SOBREVIVE', color=H_)   # negro 1 de 4
    TEC('Dos días después', ['08·12·2026', 'PRISIÓN PROVISIONAL SIN FIANZA'], dur=5.0)
    ME('hp_consta', 'Están investigados por homicidio', 'mesa_d', hasta='Insisto: investigados', consta=['Homicidio', 'Tentativas de homicidio o lesiones', 'Agresión sexual'], no=[], titulo='INVESTIGADOS POR')
    PAL('Insisto: investigados', [('INVESTIGADOS', H_), ('LO DECIDE UN TRIBUNAL', R_)], dur=3.6, size=120)
    DOC('El 9 de diciembre, el Ayuntamiento', 'val1', ['h1'], 'VALENCIA.ES · NOTA DEL AYUNTAMIENTO · 09/12/2026 · CAPTURA', hasta='A título póstumo. De las que', ancho=2400)
    ETQ('A título póstumo. De las que', 'DISTINCIÓN EXTRAORDINARIA DE LA POLICÍA LOCAL · A TÍTULO PÓSTUMO', dur=4.0)
    DOC('La alcaldesa lo explica así', 'val1', ['su gesto de no pasar de largo', 'sino de quedarse atendiendo a una persona que estaba sufriendo una agresión'], 'VALENCIA.ES · PALABRAS DE LA ALCALDESA · 09/12/2026', hasta='Se quedó.')
    PAL('Se quedó.', [('SE QUEDÓ', H_)], dur=1.6, size=170, fondo=False)               # v4: sobre el farolillo
    MG = lambda frag, dur, res=None: E('hp_margen', frag, dur=dur, texto='¿La mayoría se habría ido?', respuesta='No: en 9 de cada 10 conflictos alguien interviene.', **({'resolver': res} if res is not None else {}))
    MG('Y eso es lo que pensamos casi todos', 7.0)                 # aparece solo cuando se hace la pregunta (4 veces)
    MG('Si ellos se metieron', 5.0)
    MG('Fuera del laboratorio', 5.0)
    MG('En nueve de cada diez conflictos', 7.5, res=0.9)
    PAL('Antes, la pregunta', [('¿POR QUÉ', H_), ('ÉL SÍ?', R_)], dur=3.0, size=170)
    E('hp_mapa', 'Para entenderlo hay que irse a Londres', dur=3.8, vistas=[(-2, 38, 1, 41), (-11, 36, 4, 54)],
      pins=[(-0.3625, 39.4645, 'VALÈNCIA'), (-0.0877, 51.5055, 'LONDRES')], linea=True, titulo='NUEVE AÑOS ANTES')
    # ---- II · EL MONOPATÍN
    TEC('3 de junio de 2017', ['SÁBADO, 3 DE JUNIO DE 2017', 'LONDRES · HACIA LAS 22:00'], dur=4.4)
    ME('hp_expediente', 'Ignacio Echeverría tiene 39 años', 'mesa_b', hasta='Esa noche, hacia las diez', rotulo='EXPEDIENTE · LONDRES',
       lineas_previas=['NOMBRE: IGNACIO ECHEVERRÍA', 'NACIÓ EN FERROL · 39 AÑOS', 'ABOGADO · PREVENCIÓN DE BLANQUEO'], frase='FOTO: SIN IMAGEN', t_frase=1.2, t_subraya=2.0, atribucion='', lacre='FERROL', t_lacre=2.6)
    ETQ('Están cerca de Borough Market', 'BOROUGH MARKET · JUNTO AL PUENTE DE LONDRES', dur=3.8)
    PAL('No saben que, a pocos metros', [('UN ATENTADO', R_)], dur=2.4, size=170)
    E('hp_cifra', 'Esa noche, en el Puente de Londres', dur=3.6, n=8, pie='MUERTOS ESA NOCHE')
    ETQ('Según la mayoría de los relatos', 'A QUIÉN DEFENDÍA: UNA MUJER, SEGÚN LA MAYORÍA DE LOS RELATOS', dur=3.6)
    PAL('Se lanza contra ellos', [('SE LANZA', H_), ('CONTRA ELLOS', R_)], dur=2.0, size=170, fondo=False)
    PAL('Con el monopatín', [('CON EL MONOPATÍN', R_)], dur=2.2, size=150)
    NEG('Ignacio no sobrevive', 'IGNACIO NO SOBREVIVE', dur=2.0)
    TEC('Su muerte no se confirma', ['07·06·2017', 'CUATRO DÍAS DESPUÉS'], dur=4.2)
    DOC('El 10 de junio, el Boletín', 'boe', ['titulo'], 'BOE NÚM. 138 · 10/06/2017 · BOE-A-2017-6597', hasta='El decreto lo explica', ancho=1700)
    DOC('El decreto lo explica', 'boe', ['heroico', 'ejemplo'], 'BOE-A-2017-6597 · REAL DECRETO 593/2017', hasta='Un año después, Reino Unido', ancho=1500)
    TEC('Un año después, Reino Unido', ['GEORGE MEDAL · 2018', 'REINO UNIDO'], dur=5.0)
    ETQ('Y en 2025, Las Rozas', 'CALLE IGNACIO ECHEVERRÍA · LAS ROZAS (MADRID) · 2025', dur=4.0)
    ETQ('La prensa lo bautizó', '«EL HÉROE DEL MONOPATÍN»', dur=3.4)
    E('hp_cronologia', 'Recapitulemos', hasta='Pero no todos los que intervienen', titulo='RECAPITULEMOS', hitos=[
        dict(t=0.2, fecha='LONDRES · 2017', texto='Se mete. Gran Cruz\ny George Medal'),
        dict(t=2.4, fecha='VALÈNCIA · 2026', texto='Se mete. Distinción\npor actos heroicos')], cuenta=['NUEVE AÑOS'])
    E('hp_tachas', 'Dos hombres. Ninguno era policía', hasta='Y los dos decidieron', items=['POLICÍA', 'ARMA', 'CONOCÍA A LA VÍCTIMA'])
    PAL('Y los dos decidieron en segundos', [('EN SEGUNDOS', R_)], dur=2.2, size=170)
    PAL('Algunos sobreviven', [('LO QUE VIENE DESPUÉS', H_), ('TAMBIÉN TIENE UN PRECIO', R_)], dur=4.0, size=110)
    # ---- III · EL PROFESOR
    E('hp_calle', 'Agosto de 2008', dur=3.6, base='majadahonda', zooms=[11, 12, 13], zs=[11, 13.4], pin='MAJADAHONDA', titulo='AGOSTO DE 2008')
    ME('hp_expediente', 'Jesús Neira es profesor', 'mesa_c', dur=4.6, rotulo='EXPEDIENTE · MAJADAHONDA', lineas_previas=['NOMBRE: JESÚS NEIRA', 'PROFESIÓN: PROFESOR'],
       frase='DEFIENDE A UNA MUJER DE SU PAREJA', t_frase=1.4, t_subraya=2.4, atribucion='Legaltoday, agosto de 2008', lacre='2008', t_lacre=3.4)
    PAL('Recibe una paliza', [('EN COMA', H_)], dur=2.4, size=170, fondo=False)       # v4: sobre el estetoscopio
    ETQ('El Ministerio de Igualdad', 'EL MINISTERIO DE IGUALDAD SE PERSONA COMO ACUSACIÓN · LEGALTODAY, 12·08·2008', dur=4.0)
    TEC('El juez envía a prisión', ['14·08·2008', 'PRISIÓN PARA EL ACUSADO'], dur=3.8)
    PAL('Y aquí la historia se tuerce', [('Y AQUÍ', H_), ('SE TUERCE', R_)], dur=2.2, size=160, fondo=False)
    TEC('Tiempo después, el acusado sale', ['LIBERTAD PROVISIONAL'], dur=3.6)
    ME('hp_consta', 'Y el juicio nunca se celebra', 'mesa_d', hasta='Neira sobrevivió', consta=['El acusado muere en 2010'], no=['Juicio', 'Sentencia', 'Su nombre en este vídeo'])
    ME('hp_consta', 'Neira sobrevivió', 'mesa_c', hasta='Lo que sí sabemos es esto', consta=['Sobrevivió', 'Murió años después, a los 62, de una hemorragia cerebral'], no=['Relación con la agresión'])
    NEG('por meterse, acabó en coma', 'LO DEJÓ EN COMA', dur=2.8)
    E('hp_mesa_carpetas', 'Tres casos. Tres hombres', dur=3.6, carpetas=['VALÈNCIA · 2026', 'LONDRES · 2017', 'MAJADAHONDA · 2008'], titulo='TRES EXPEDIENTES')
    PAL('Si ellos se metieron', [('¿Y LOS DEMÁS?', R_)], dur=2.6, size=170)
    PAL('Porque llevamos sesenta años', [('SESENTA AÑOS', H_), ('LA MISMA RESPUESTA: NADA', R_)], dur=3.6, size=110)
    # ---- IV · EL MITO DE LOS 38
    TEC('Nueva York, marzo de 1964', ['MARZO DE 1964', 'NUEVA YORK'], dur=4.2)
    ETQ('Una mujer joven, Kitty Genovese', 'KEW GARDENS · QUEENS', dur=3.6)                # v5: el barrio real (foto de Commons)
    E('hp_cifra', 'Treinta y ocho vecinos lo vieron', dur=4.2, n=38, pie='TESTIGOS · «NINGUNO HIZO NADA»')
    ME('hp_expediente', 'En 1968, dos investigadores', 'mesa_b', hasta='En su experimento', rotulo='DARLEY Y LATANÉ · 1968', lineas_previas=['JOURNAL OF PERSONALITY AND', 'SOCIAL PSYCHOLOGY, 8(4)'],
       frase='EL EFECTO ESPECTADOR', t_frase=1.0, t_subraya=2.0, atribucion='Experimento de laboratorio', lacre='1968', t_lacre=3.0)
    E('hp_curva', 'La idea es sencilla', hasta='Lo has oído mil veces', sube=False, titulo='MÁS GENTE = MENOS AYUDA', eje_x='TESTIGOS', eje_y='AYUDA')
    NEG('Pero aquí viene el giro', 'EL GIRO', dur=3.2, col=R_)
    PAL('La historia de los treinta y ocho testigos', [('LOS 38 TESTIGOS', H_), ('NO ERA VERDAD', R_)], dur=3.4, size=140)
    ME('hp_consta', 'En 2007, una revisión', 'mesa_c', hasta='Y en 2016, el propio', titulo='AMERICAN PSYCHOLOGIST · 2007', consta=[], no=['38 testigos', 'Que vieran el crimen', 'Que no hicieran nada'])
    PAL('Y en 2016, el propio', [('«EXAGERÓ ENORMEMENTE»', H_), ('THE NEW YORK TIMES · 2016', R_)], dur=4.0, size=110, fondo=False)   # v4: sobre el periódico
    ETQ('Y uno de ellos le gritó', 'UN VECINO GRITÓ · EL AGRESOR HUYÓ LA PRIMERA VEZ', dur=4.0)
    PAL('El gran símbolo', [('«NADIE AYUDA»', H_), ('ESTABA MAL CONTADO', R_)], dur=3.2, size=130)
    ME('hp_expediente', 'En 2019, un equipo', 'mesa_c', hasta='Analizan doscientos', rotulo='PHILPOT Y OTROS · AMERICAN PSYCHOLOGIST', lineas_previas=['EN LÍNEA: 03·06·2019', 'VOL. 75(1) · 2020'],
       frase='CÁMARAS DE SEGURIDAD REALES', t_frase=1.0, t_subraya=2.2, atribucion='No encuestas, no laboratorio', lacre='2019', t_lacre=3.2)
    E('hp_cifra', 'Analizan doscientos diecinueve', dur=3.6, n=219, pie='CONFLICTOS REALES GRABADOS')
    E('hp_mapa', 'En tres ciudades: Lancaster', dur=MAPA121, vistas=[(-12, 48, 10, 57), (-35, -58, 45, 82)],
      pins=[(-2.80, 54.05, 'LANCASTER'), (4.90, 52.37, 'ÁMSTERDAM'), (18.42, -33.92, 'CIUDAD DEL CABO')], titulo='TRES CIUDADES · TRES PAÍSES')
    E('hp_siluetas', 'En nueve de cada diez conflictos', dur=5.0, n=10, k=9, pie='EN 9 DE CADA 10 CONFLICTOS, ALGUIEN INTERVIENE')
    E('hp_iconos', 'Hablamos de gente que se pone', dur=4.8, items=['APARTAR AL AGRESOR', 'PEDIR CALMA', 'CONSOLAR A LA VÍCTIMA'])
    E('hp_curva', 'Cuantos más testigos hay', dur=4.2, sube=True, titulo='MÁS TESTIGOS = MÁS AYUDA', eje_x='TESTIGOS', eje_y='ALGUIEN INTERVIENE')
    PAL('Hicieron lo que, según ese estudio', [('HICIERON LO QUE', H_), ('CASI SIEMPRE HACE ALGUIEN', R_)], dur=3.6, size=110)
    ME('hp_consta', 'Pero el estudio mide una cosa', 'mesa_b', hasta='Y ahí está la parte que duele', titulo='QUÉ MIDE EL ESTUDIO', consta=['Si alguien interviene'], no=['Qué le pasa al que interviene', 'Por qué pasa (es observacional)'])
    PAL('Y ahí está la parte que duele', [('LA PARTE QUE DUELE', H_)], dur=2.2, size=140, fondo=False)   # v4: sobre la cámara
    # ---- V · EL PRECIO
    PAL('Estos tres casos los conocemos', [('LOS CONOCEMOS', H_), ('PORQUE ACABARON MAL', R_)], dur=3.6, size=120)
    PAL('Alguien que, en el peor momento', [('NO ESTUVO SOLO', R_)], dur=3.0, size=170)
    E('hp_calle', 'Hoy, la causa de Valencia', dur=5.0, base='valencia', zooms=[12, 13, 14, 15, 16, 17], zs=[16.2, 17.3],   # v8 final: hueco del cruce = mapa OSM exacto
      pin='BORRIANA × JOAQUÍN COSTA', titulo='VALÈNCIA · HOY')
    ETQ('Hoy, la causa de Valencia', 'CAUSA ABIERTA · TRES INVESTIGADOS EN PRISIÓN PROVISIONAL', dur=5.0)
    DOC('José Vicente recibirá en febrero', 'val2', ['ha ratificado este viernes el reconocimiento institucional a título póstumo'], 'VALENCIA.ES · NOTA DEL AYUNTAMIENTO · 11/12/2026', hasta='Ignacio tiene su Gran Cruz')
    DOC('Ignacio tiene su Gran Cruz', 'boe', ['titulo'], 'BOE NÚM. 138 · 10/06/2017 · BOE-A-2017-6597', hasta='Y Jesús Neira tuvo', ancho=1500)
    # ---- v7 · tramo del art. 195 (cita literal del BOE en ficha, con la fuente a la vista)
    ME('hp_expediente', 'El artículo 195 del Código Penal', 'mesa_c', dur=7.5, rotulo='CÓDIGO PENAL · ARTÍCULO 195',
       lineas_previas=['BOE · TEXTO CONSOLIDADO', 'BOE-A-1995-25444'], frase='«SIN RIESGO PROPIO NI DE TERCEROS»', t_frase=1.2, t_subraya=2.6,
       atribucion='Art. 195.2: «demande con urgencia auxilio ajeno»', lacre='195', t_lacre=4.0)
    ME('hp_consta', 'La ley no te pide que seas', 'mesa_b', hasta='Te pide lo que la alcaldesa', titulo='CÓDIGO PENAL · ART. 195',
       consta=['Socorrer, si puedes hacerlo sin riesgo', 'Si no puedes, pedir auxilio con urgencia'], no=['Ser un héroe', 'Enfrentarte a nadie', 'Arriesgar tu vida'], cabeceras=('LO QUE PIDE', 'LO QUE NO PIDE'))
    PAL('Y añade una segunda parte', [('SI NO PUEDES SOCORRER,', H_), ('PIDE AUXILIO CON URGENCIA', R_)], dur=4.2, size=100, fondo=True)   # v8: fondo oscurecido (se leía mal)   # art. 195.2
    PAL('Te pide lo que la alcaldesa', [('NO PASAR DE LARGO', H_)], dur=2.6, size=150, fondo=False)
    E('hp_siluetas', 'Si alguna vez te toca', hasta='Llama al 112', n=10, k=4, grupo=True, pie='CASI NUNCA INTERVIENE UNA SOLA PERSONA')
    PAL('Llama al 112', [('LLAMA AL 112', H_), ('BUSCA A OTROS · NO TE QUEDES SOLO', H_)], dur=3.4, size=120)   # v4: lacre sobre madera no se leía
    E('hp_pregunta', 'Y ahora te pregunto a ti', hasta='El siguiente expediente', lineas=['¿TE HABRÍAS', 'METIDO?'], pie='SÍ O NO · EN LOS COMENTARIOS')
    for e in ev:          # las hojas «consta» van en 2D a pantalla completa (en la mesa se leen pequeñas)
        if e['tipo'] == 'hp_mesa' and e['p']['tipo'] == 'hp_consta':
            e['tipo'] = 'hp_consta'; e['p'] = e['p']['p']
    a, _ = T('El siguiente expediente')
    ev.append(dict(tipo='hp_final3d', t=a, dur=L.total - CRED - a, p=dict(carpeta=FONDO_FINAL, fps=15, sub='LA ESPAÑA MALDITA', luz=1.1)))
    ev.append(dict(tipo='hp_creditos', t=L.total - CRED, dur=CRED + 1.0, p=dict(lineas=[          # regla de créditos: tarjeta final de 4 s
        ('DOCUMENTOS', 'BOE-A-2017-6597 · Ayuntamiento de València (09/12 y 11/12/2026)'),
        ('MAPAS', '© OpenStreetMap contributors (ODbL) · Natural Earth'),
        ('FOTOGRAFÍAS Y CLIPS', 'Wikimedia Commons y Pixabay · autores y licencias en la descripción'),
        ('MÚSICA Y SONIDO', 'Originales del canal'),
        ('FUENTES DEL GUION', 'En la descripción del vídeo')])))
    return ev


CUES = [('Se metió a defender', 'gancho'), ('La historia de los treinta y ocho testigos', 'revelacion'), ('Y ahora te pregunto a ti', 'final')]
CLAVES = ['desconocida', 'apuñalan', 'sobrevive', 'primero', 'mal', 'investigadas', 'investigados', 'mediar', 'basta', 'quedó', 'póstumo', 'heroicos', 'monopatín',
          'terroristas', 'ocho', 'coma', 'nunca', 'vida', 'nada', 'treinta', 'ocho', 'verdad', 'errónea', 'enormemente', 'nueve', 'diez', 'diecinueve', 'contrario',
          'duele', 'solo', '112', 'metido', 'juzgado', 'abierta', 'giro']


def _kb(src, u, D, mov, foco=(0.5, 0.5), seed=0):
    sw, sh = src.size; q = min(max(u / max(D, 0.01), 0.0), 1.0); k = M.ease(q) * 0.5 + q * 0.5
    z = {'in': 1.03 + 0.06 * k, 'in2': 1.07 + 0.07 * k, 'out': 1.10 - 0.06 * k, 'det': 1.12 + 0.04 * k}.get(mov, 1.08)
    z = max(min(z, sw / M.W), 1.0); cw, ch = sw / z, sh / z; cx, cy = foco[0] * sw, foco[1] * sh
    if mov == 'izq':
        cx = sw * (0.54 - 0.08 * k)
    elif mov == 'der':
        cx = sw * (0.46 + 0.08 * k)
    elif mov == 'sube':
        cy = sh * (0.55 - 0.08 * k)
    x0 = min(max(cx - cw / 2, 0), sw - cw); y0 = min(max(cy - ch / 2, 0), sh - ch)
    return src.resize((M.W, M.H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


M.ken_burns = _kb


class MotorPiloto(M2.MotorHP2):
    PUNCH = []

    def _tr(self, i, j, img, e):          # guía épica: 90 % corte seco (los capítulos ya llevan su cartela)
        return 'corte'

    """MotorHP2 + subtítulos HP (Garamond hueso, palabra clave en lacre, 2-4 palabras, abajo) + silencios sin música."""
    SIN = {'hp_pestana', 'hp_video', 'hp_final3d', 'hp_negro', 'hp_cifra', 'hp_creditos', 'hp_stinger'}

    def frame(self, t):
        a = super().frame(t)
        if any(p <= t < p + 1.3 for p in self.PUNCH):        # punch-in del 12 % en la palabra clave
            im = Image.fromarray(a); z = 1.12; cw, ch = S.W / z, S.H / z
            a = np.asarray(im.resize((S.W, S.H), Image.BICUBIC, box=((S.W - cw) / 2, (S.H - ch) / 2, (S.W + cw) / 2, (S.H + ch) / 2)))
        fin = next((e for e in self.ev if e['tipo'] == 'hp_final3d' and e['t0'] <= t < e['t1']), None)
        if fin:                                                     # v5: logo grande en la tarjeta final (círculo de suscripción)
            k = M.ease(min(max((t - fin['t0'] - 0.3) / 0.6, 0.0), 1.0))
            if k > 0:
                im = Image.fromarray(a); lg = anim_mpd.logo_circ(392).copy(); lg.putalpha(lg.split()[3].point(lambda v: int(v * k)))
                im.paste(lg, (1334, 404), lg); a = np.asarray(im)
        # (sin marca de agua: la pone Christian desde YouTube Studio · corrección 27/12)
        if not SUBS_GRABADOS:      # decisión de Christian (28/12): sin subtítulos grabados; van en .srt aparte
            return a
        if any(e['t0'] <= t < e['t1'] for e in self.ev if e['tipo'] in self.SIN):
            return a
        act = None
        for i, tr in enumerate(self.trz):
            s, e = tr[0][1], tr[-1][2]; nxt = self.trz[i + 1][0][1] if i + 1 < len(self.trz) else e + 0.5
            if s <= t < min(e + 0.3, nxt):
                act = tr; break
        if not act:
            return a
        img = Image.fromarray(a); d = ImageDraw.Draw(img)
        k = M.ease_back((t - act[0][1]) / 0.14); ft = S.F(S.GAR, 70 * (0.88 + 0.12 * k))   # v6: 70 px
        ws = [w.strip(',.:;') for (w, s, e) in act]; tot = sum(S.tw(w + ' ', ft) for w in ws) - S.tw(' ', ft)
        x = (S.W - tot) / 2; y = S.H - 175
        if any(e['t0'] <= t < e['t1'] for e in self.ev if e['tipo'] == 'hp_etiqueta'):   # v5: nunca encima de la etiqueta de abajo
            y = S.H - 300
        for w in ws:
            col = S.LACRE_V if (M._norm(w) in self.claves or any(c.isdigit() for c in w)) else S.HUESO
            d.text((x + 3, y + 4), w, font=ft, fill=(0, 0, 0), stroke_width=3, stroke_fill=(0, 0, 0))     # v6: sombra fuerte
            d.text((x, y), w, font=ft, fill=col, stroke_width=4, stroke_fill=(12, 9, 8))
            x += S.tw(w + ' ', ft)
        return np.asarray(img)


def motor():
    L = linea()
    banco = S.BancoHP(os.path.join(VID, 'MATERIAL', 'fotos'), clips=os.path.join(VID, 'MATERIAL', 'clips'), extra=[os.path.join(VID, 'MATERIAL', 'commons')])
    mo = MotorPiloto(L, banco, escenas(L), eventos(L), claves=CLAVES, pool=pool(), duracion=L.total,
                     max_plano=3.6, hueco=45.0, max_usos=5, afines=AFINES, comodin=COMODIN)
    for e in mo.ev:
        if e['tipo'] == 'hp_final3d':
            e['t1'] = min(e['t1'], mo.dur - CRED)
        if e['tipo'] == 'hp_creditos':
            e['t1'] = mo.dur + 1.0
    # punch-ins: palabra clave cada 20-40 s, nunca encima de un rótulo central
    cen = [(e['t0'] - 0.3, e['t1'] + 0.3) for e in mo.ev if e['tipo'] in M.CENTRALES]
    ult = -99; pun = []
    for (w, s0, e0, _) in L.words:
        if M._norm(w) in mo.claves and s0 - ult >= 20 and not any(a <= s0 <= b for a, b in cen) and s0 < L.total - FINAL:
            pun.append(s0); ult = s0
    mo.PUNCH = pun
    cues = [(L.fs[0]['ini'] if c == 'Se metió a defender' else next(f['ini'] for f in L.fs if c in f['texto']), m) for c, m in CUES]
    TEMA = {'I': 'tension', 'II': 'relato', 'III': 'juicio', 'IV': 'misterio', 'V': 'duelo'}   # un tema distinto por capítulo
    cues = [c for c in cues if not any(m[0] == 'C' and m[1] - 0.05 <= c[0] <= m[1] + m[2] + 0.05 for m in L.marcas)]
    cues += [(m[1], 'nada') for m in L.marcas if m[0] in ('C', 'L')]            # corte seco de música en cada capítulo…
    cues += [(m[1] + 0.6, TEMA[m[3]]) for m in L.marcas if m[0] == 'C']        # …0,6 s de silencio, golpe y tema nuevo
    cues += [(m[1], 'nada') for m in L.marcas if m[0] == 'S']           # la música cae en cada silencio…
    cues += [(m[1] + m[2], next(mm for tt, mm in sorted(cues) if tt <= m[1])) for m in L.marcas if m[0] == 'S']   # …y vuelve
    return mo, sorted(cues)


def _trozo(args):
    i, t0, t1 = args
    mo, _ = motor(); return mo.render(os.path.join(SAL, f'parte_{i:02d}.mp4'), t0, t1, crf=21)


def pista_voz(mo, N):
    """Locución real: cada bloque (AUDIO/voz/<bloque>.wav, pausas de revelación ya impuestas) en su sitio de la línea."""
    import audio as A0
    v = np.zeros((N, 2), np.float32)
    for b, off in mo.L.voz:
        x = A0.leer(os.path.join(VID, 'AUDIO', 'voz', b + '.wav')); i = int(off * A0.SR); j = min(N, i + len(x))
        v[i:j] += x[:j - i]
    return v


def mezclar(mo):
    import audio_hp as AU, audio as A0
    mus = A0.leer(os.path.join(SAL, 'musica.wav')); fx = A0.leer(os.path.join(SAL, 'efectos.wav'))
    N = max(len(mus), len(fx)); mus = np.pad(mus, ((0, N - len(mus)), (0, 0))); fx = np.pad(fx, ((0, N - len(fx)), (0, 0)))
    voz = pista_voz(mo, N)
    env_ = A0.suavizar(A0.vad_linea(mo, N))[:, None]
    # v4: voz real delante (bloques a −22 LUFS → +4 dB); ducking de la música bajo la voz (−10 dB) y de los SFX (−3 dB)
    mix = voz * 1.58 + mus * (0.34 - 0.23 * env_) + fx * (0.72 - 0.22 * env_)
    ruta = os.path.join(SAL, 'mezcla_v4.wav'); A0.guardar(ruta, mix * 0.8)
    out = os.path.join(SAL, NOMBRE + '.mp4')
    # guía épica: −14 LUFS y pico ≤ −1 dBTP, loudnorm en dos pasadas (medida + corrección lineal)
    # −14 LUFS y pico ≤ −1 dBTP: ganancia medida + limitador (dos iteraciones, medido con ebur128 sobre el AAC final)
    def medir(f):
        r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
        I = float(r[r.rindex('I:'):].split()[1]); P = float(r[r.rindex('Peak:'):].split()[1]); return I, P
    g = 0.0
    for _ in range(5):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(SAL, 'video_mudo.mp4'), '-i', ruta,
                        '-af', f'volume={g:.2f}dB,alimiter=limit=0.62:attack=2:release=60:level=false,aresample=48000',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
        I, P = medir(out); print(f'ganancia {g:+.2f} dB → {I} LUFS, pico {P} dBTP')
        if abs(I + 14) <= 0.3 and P <= -1.0:
            break
        g += (-14 - I)
    srt(mo); print(out)


def srt(mo=None, L=None):
    """Subtítulos para subir a YouTube (decisión de Christian, 28/12: sin subtítulos grabados).
    Castellano; «València» con tilde abierta; ≤ 42 caracteres por línea; ≤ 2 líneas por bloque; cortes en puntuación;
    tiempos de la voz real (tiempos.json por frase, palabras repartidas dentro de la frase)."""
    import re, textwrap
    L = L or mo.L
    f = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round(t % 1 * 1000)) % 1000:03d}"
    fix = lambda x: re.sub(r'\bValencia\b', 'València', x)

    def lineas(txt):
        if len(txt) <= 42:
            return [txt]
        ws = txt.split(); mejor = None
        for k in range(1, len(ws)):
            a_, b_ = ' '.join(ws[:k]), ' '.join(ws[k:])
            if len(a_) <= 42 and len(b_) <= 42:
                pen = abs(len(a_) - len(b_)) - (12 if re.search(r'[,.:;?»]$', a_) else 0)
                if mejor is None or pen < mejor[0]:
                    mejor = (pen, [a_, b_])
        return mejor[1] if mejor else textwrap.wrap(txt, 42)[:2]

    bloques = []
    for fr in L.fs:
        ws = fr['palabras']; cur = []
        for j, w in enumerate(ws):
            cur.append(w); txt = ' '.join(x[0] for x in cur)
            fin_frase = j == len(ws) - 1
            sig = ' '.join(x[0] for x in cur + ws[j + 1:j + 2])
            corte = re.search(r'[,.:;?»]$', w[0]) and len(txt) >= 28
            if fin_frase or len(sig) > 84 or corte or (cur[-1][2] - cur[0][1]) > 5.5:
                bloques.append([cur[0][1], cur[-1][2], fix(txt)]); cur = []
    for k, bq in enumerate(bloques):
        nxt = bloques[k + 1][0] if k + 1 < len(bloques) else bq[1] + 2
        bq[1] = min(max(bq[1] + 0.25, bq[0] + 1.0), nxt - 0.04)
    out = []
    for k, (a_, b_, t) in enumerate(bloques):
        ls = lineas(t); assert len(ls) <= 2 and all(len(x) <= 42 for x in ls), t
        out.append(f"{k + 1}\n{f(a_)} --> {f(b_)}\n" + '\n'.join(ls) + '\n')
    ruta = os.path.join(VID, NOMBRE + '.srt'); open(ruta, 'w').write('\n'.join(out)); return ruta, len(out)


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'fotos':
        mo, _ = motor()
        for s in sys.argv[2:]:
            Image.fromarray(mo.frame(float(s))).save(os.path.join(SAL, f'foto_{float(s):07.2f}.jpg'), quality=85)
    elif cmd == 'reparto':
        mo, _ = motor()
        print(len(mo.planos), 'planos ·', len({p['img'] for p in mo.planos}), 'piezas distintas · dur', round(mo.dur, 1))
        print('\n'.join(mo.avisos[:20]) or 'sin avisos')
    elif cmd == 'video':
        mo, _ = motor()
        t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0; t1 = float(sys.argv[3]) if len(sys.argv) > 3 else mo.dur
        n = 8; paso = (t1 - t0) / n
        with Pool(4) as p:
            fs = p.map(_trozo, [(i, t0 + i * paso, t0 + (i + 1) * paso) for i in range(n)])
        lst = os.path.join(SAL, 'lista.txt'); open(lst, 'w').write(''.join(f"file '{f}'\n" for f in fs))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(SAL, 'video_mudo.mp4')], check=True)
        [os.remove(f) for f in fs]; print('ok', t0, t1)
    elif cmd == 'audio':
        import audio_hp as AU, audio as A0, re as _re
        import sfx_banco_hp as SB
        mo, cues = motor()
        A0.guardar(os.path.join(SAL, 'musica.wav'), AU.componer_musica(mo.dur, cues) * 0.9)
        ag = SB.Agenda(SB.Banco(os.path.join(AQUI, 'sfx')))
        P = ag.poner
        etq = 0
        for e in sorted(mo.ev, key=lambda e: e['t0']):            # foley motivado por lo que se ve
            t0, tp, D, p = e['t0'], e['tipo'], e['t1'] - e['t0'], e.get('p', {})
            if tp == 'hp_negro':
                if p.get('texto'):
                    P('riser', t0 - 1.1, 0.35, 'antes de revelación')
                    P('braam' if p.get('texto') in ('EL GIRO', 'LA PARTE QUE DUELE', 'LO DEJÓ EN COMA') else 'impacto', t0 + 0.15, 0.9, p['texto'])
            elif tp == 'hp_pestana':
                P('foley:papel', t0 + 0.15, 0.7, 'pestaña')          # v5: el golpe de entrada lo da el stinger de logo
            elif tp == 'hp_stinger':
                P(['foley:sello', 'impacto', 'braam', 'reverse', 'whoosh'][('I', 'II', 'III', 'IV', 'V').index(p['cap'])], t0 + 0.05, 0.7, f'stinger de logo {p["cap"]}')   # SFX distinto por capítulo
            elif tp == 'hp_video':
                P('reverse', t0 - 0.6, 0.45, 'logo'); P('foley:sello', t0 + 0.55, 1.1, 'sello del logo')
            elif tp == 'hp_palabra':
                P('impacto', t0, 0.6, 'texto grande')
            elif tp == 'hp_cifra':
                P('foley:teletipo', t0 + 0.1, 0.5, 'contador'); P('impacto', t0 + 0.9, 0.5, 'cifra')
            elif tp in ('hp_tecleado', 'hp_consta'):
                P('foley:maquina', t0 + 0.25, 0.8, 'tecleado')
            elif tp == 'hp_etiqueta':
                etq += 1
                if etq % 2:
                    P('foley:papel', t0, 0.6, 'ficha')
            elif tp == 'hp_mesa':
                P('foley:papel', t0, 0.8, 'expediente'); P('foley:sello', t0 + p.get('p', {}).get('t_lacre', 2.0), 0.9, 'lacre')
            elif tp == 'hp_documento':
                P('foley:papel', t0, 0.9, 'documento'); P('foley:pluma', t0 + 0.7, 0.9, 'subrayado')
            elif tp == 'hp_recorte':
                P('foley:papel', t0, 0.9, 'recorte')
            elif tp in ('hp_mapa', 'hp_calle'):
                P('whoosh', t0, 0.5, 'mapa'); P('foley:sello' if tp == 'hp_calle' else 'impacto', t0 + D * 0.55, 0.5, 'pin')
            elif tp == 'hp_mesa_carpetas':
                for j in range(len(p['carpetas'])):
                    P('foley:sello', t0 + 0.6 + j * 0.45, 0.6, 'carpeta')
            elif tp in ('hp_tachas', 'hp_curva', 'hp_cronologia', 'hp_margen'):
                P('foley:pluma', t0 + 0.3, 0.7, tp)
            elif tp == 'hp_iconos':
                P('foley:papel', t0 + 0.2, 0.6, 'tarjetas')
            elif tp == 'hp_siluetas':
                P('foley:cristal', t0 + 0.9, 0.5, 'siluetas')
            elif tp == 'hp_pregunta':
                P('braam', t0, 0.6, 'pregunta final')
            elif tp == 'hp_final3d':
                P('foley:papel', t0, 0.8, 'pantalla final')
        for x in mo.PUNCH:
            P('whoosh', x - 0.05, 0.3, 'punch-in')
        TEMAS = [(r'monopatín', 'foley:rueda'), (r'atentado terrorista', 'foley:sirena'), (r'\bcoma\b|hospital', 'foley:monitor'),
                 (r'prisión provisional|envía a prisión', 'foley:puerta'), (r'cámaras de seguridad', 'foley:obturador'), (r'en segundos', 'foley:reloj'),
                 (r'casi las tres|No sobrevive', 'foley:viento'), (r'intercomunicador', 'foley:obturador')]
        for fr in mo.L.fs:                                          # foley de la frase (lo que se nombra y se ve)
            for pat, fam in TEMAS:
                if _re.search(pat, fr['texto']):
                    P(fam, fr['ini'] + 0.2, 0.45, fr['texto'][:30])
        A0.guardar(os.path.join(SAL, 'efectos.wav'), ag.mezcla(mo.dur))
        tiempos = sorted(u[0] for us in ag.usos.values() for u in us)
        import bisect
        cortes = [p['t0'] for p in mo.planos[1:]]
        con = sum(1 for c in cortes if (lambda k: any(abs(tiempos[q] - c) < 0.15 for q in (k - 1, k) if 0 <= q < len(tiempos)))(bisect.bisect_left(tiempos, c)))
        mal = ag.auditoria(os.path.join(VID, 'PILOTO', 'AUDITORIA_SFX.md'), cortes=(len(cortes), con))
        ag.eventos_csv(os.path.join(VID, 'PILOTO', 'eventos_sfx_v4.csv'))
        print('SFX distintos', len(ag.usos), '· incumplimientos', mal, '· en seco por falta de variante', len(ag.saltados))
    elif cmd == 'srt':
        print(srt(L=linea()))
    elif cmd == 'final':
        mo, _ = motor(); mezclar(mo)
