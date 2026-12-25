"""Control de subtítulos de HistoriasProhibidas (alerta de Muse, 25/12/2026): si una palabra del subtítulo trae
alfabeto fonético (p. ej. «/ˈKWɒNTəS/» de una pronunciación forzada en la voz), el render se PARA antes de empezar.
Uso: from subtitulos_hp import comprobar; comprobar(pal)   # pal = [(palabra, ini, fin), …]
"""
import re, sys

IPA = re.compile(r'[/\\ˈˌːˑɒəɘɜɞʃʒθðŋɛɔæʊɪʌɑɐɾʎɲχβɣʔʕɹɻɫɬɮʋɰʀʁħɦɥʍʝçɕʑʂʐɟɠɢʛʄɓɗʈɖʧʤ\[\]<>{}|]')


def comprobar(pal, origen=''):
    malas = [(w, round(s, 2)) for w, s, *_ in pal if IPA.search(str(w))]
    if malas:
        sys.exit(f'SUBTÍTULOS CON ALFABETO FONÉTICO {origen}: {malas[:10]} → corrige la línea de tiempo antes de renderizar.')
    return pal
