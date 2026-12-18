"""Escenas, eventos y música de «Operación Nemiña: lo delató la luz del móvil» (serie «Operaciones» 3/3).

Continuación del vídeo de Sito (09/12). Reglas: «LO DELATÓ LA LUZ DEL MÓVIL» en 2 s sobre agua de noche, reenganche cada 60–90 s,
sin diálogos ni dramatizaciones de la huida (solo lo publicado), sin caras, «número 2» y cifras discrepantes etiquetados, presunción de inocencia.
"""
import os, json
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_agua_codigo_mafia.png'))
REC = 'RECREACIÓN · IMAGEN GENERADA'
LLAMADAS = {}
CLAVES = []

AGUARDA = (-8.87, 41.90); CAMBADOS = (-8.81, 42.51); VIGO = (-8.72, 42.24)

AFINES = {'rio': ['noche', 'mar', 'ria'], 'noche': ['rio', 'mar'], 'movil': ['noche', 'rio'], 'astillero': ['puerto', 'lancha', 'barco'],
          'lancha': ['astillero', 'mar', 'barco'], 'puerto': ['astillero', 'barco', 'ria'], 'barco': ['puerto', 'mar'], 'mar': ['ria', 'barco', 'atlantico'],
          'ria': ['mar', 'pueblo', 'puerto'], 'pueblo': ['ria'], 'atlantico': ['mar'], 'prision': ['justicia'], 'justicia': ['prision'],
          'dinero': ['justicia'], 'policia': ['noche']}
COMODIN = ['ria', 'mar', 'noche', 'puerto', 'barco', 'rio', 'astillero', 'pueblo', 'atlantico']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    ok = lambda x: os.path.exists(os.path.join(vid, 'MATERIAL', 'clips' if x['tipo'] == 'clip' else 'fotos', x['id'] + ('' if x['tipo'] == 'clip' else '.jpg')))
    return [dict(id=x['id'], temas=x['temas'], rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None) for x in cat if not x.get('vetado') and ok(x)]


RITMO = [('Lo delató la luz', 1.2), ('Madrugada del cinco al', 1.6), ('El nueve de diciembre, cuando', 1.8)]


def ritmo(esc):
    m = dict(RITMO); actual = 1.9
    for e in esc:
        actual = m.get(e['en'], actual)
        e.setdefault('plano', actual)
    return esc


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, **k)
    esc = [
        E('Lo delató la luz', ['rio', 'movil'], tr='flash'),
        E('Madrugada, en A Guarda', ['rio', 'astillero']),
        E('Pero en la oscuridad', ['rio', 'movil'], oscuro=0.4),
        E('Ese hombre, según la información', ['ria', 'pueblo']),
        E('Y lo que había en ese', ['lancha', 'astillero']),
        E('Hace unos días te conté', ['ria', 'noche']),
        E('Esto es Código Mafia', ['mar', 'noche']),
        E('Madrugada del cinco al', ['noche', 'rio']),
        E('Según las crónicas publicadas, los', ['lancha', 'mar']),
        E('Agentes de la Policía Nacional', ['astillero', 'policia', 'noche']),
        E('No sabemos qué pensaba', ['rio', 'noche'], oscuro=0.4),
        E('Décadas de historia en', ['ria', 'pueblo']),
        E('Pero la pregunta no es', ['lancha', 'astillero']),
        E('Las crónicas hablan de unas', ['lancha', 'barco']),
        E('Para que te hagas una idea', ['astillero', 'puerto']),
        E('Según la información publicada, la investigación', ['ria', 'mar']),
        E('Ojo con esas dos frases', ['justicia']),
        E('Si quieres seguir este caso', ['ria', 'noche']),
        E('Porque esta operación tiene', ['mar', 'atlantico']),
        E('El nueve de diciembre, cuando', ['justicia', 'pueblo']),
        E('La operación se llama Nemiña', ['rio', 'ria']),
        E('Y no se quedó en el astillero', ['policia', 'noche']),
        E('Si no viste aquel vídeo', ['ria', 'pueblo', 'barco']),
        E('Y aquí viene la segunda', ['justicia', 'noche']),
        E('En la segunda fase de la', ['justicia']),
        E('¿Qué decidió? Prisión provisional', ['prision']),
        E('Las cifras exactas de esa', ['justicia', 'prision']),
        E('Y entre los detenidos, según', ['pueblo', 'ria'], oscuro=0.4),
        E('Te lo digo con todas', ['justicia']),
        E('Y aquí está la parte', ['mar', 'atlantico']),
        E('Separemos lo probado de', ['justicia']),
        E('Lo que hay es lo que sostiene', ['lancha', 'astillero', 'mar']),
        E('Y lo que hay también es', ['rio', 'noche'], oscuro=0.4),
        E('Quedan tres cosas', ['justicia', 'prision']),
        E('Todos los detenidos tienen', ['justicia']),
        E('Recapitulemos. Un astillero', ['astillero', 'rio', 'noche']),
        E('Y aquí hay dos bandos', ['ria', 'pueblo']),
        E('Y si quieres ver el vídeo', ['ria', 'mar', 'puerto', 'barco', 'noche', 'pueblo'], oscuro=0.35),
    ]
    esc = ritmo(esc)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    r = lambda ancla, base: t(ancla, t(base)) - t(base)
    ev = [
        V('rotulo', 'Lo delató la luz', dur=2.4, p=dict(lineas=['LO DELATÓ', ('LA LUZ DEL MÓVIL', YEL)], y=330, size=130, stagger=0.4)),
        V('etiqueta', 'Madrugada, en A Guarda', dur=3.5, p=dict(texto='A GUARDA (PONTEVEDRA) · MADRUGADA DEL 5 AL 6 DE DICIEMBRE', color=YEL)),
        V('etiqueta', 'Ese hombre, según la información', dur=4, p=dict(texto='SEGÚN LA INFORMACIÓN PUBLICADA')),
        V('numero', 'Y lo que había en ese', dur=2.6, p=dict(n='+5 TONELADAS', pie='DE COCAÍNA EN UNA NARCOLANCHA', size=210)),
        V('candado', 'Y es mucho', p=dict(texto='NO ERA SOLO ÉL')),
        V('logo', 'Esto es Código Mafia', dur=2.4, off=-0.1, p=dict(ruta=LOGO)),
        V('capitulo', 'Madrugada del cinco al', dur=2.0, p=dict(num='CAPÍTULO 1', titulo='LA NOCHE DEL ASTILLERO')),
        V('mapa3', 'Según las crónicas publicadas, los', hasta='Agentes de la Policía Nacional',
          p=dict(cam=[(0, -8.80, 42.2, 1.6), (2.0, -8.82, 42.1, 1.3)], titulo='A GUARDA', sub='desembocadura del Miño · frontera con Portugal', titulo_der=True, titulo_y=820,
                 puntos=[(*AGUARDA, 'A GUARDA', 0.3), (*CAMBADOS, 'CAMBADOS', 0.9)])),
        V('etiqueta', 'según ha podido saber Europa', dur=4, p=dict(texto='SEGÚN EUROPA PRESS', color=YEL)),
        V('etiqueta', 'No sabemos qué pensaba', dur=4, p=dict(texto='SIN DIÁLOGOS INVENTADOS · SOLO LO PUBLICADO')),
        V('sello', 'Décadas de historia en', dur=2.2, p=dict(texto='UN TELÉFONO', y=540, color=RED, rot=-4)),
        V('capitulo', 'Las crónicas hablan de unas', dur=2.0, p=dict(num='CAPÍTULO 2', titulo='5.581 KILOS')),
        V('contador', 'Algunas concretan la cifra', dur=3.0, p=dict(n=5581, sufijo=' KG', pie='DE COCAÍNA · SEGÚN LAS CRÓNICAS', size=230, y=250, dur=0.9)),
        V('rotulo', 'Para que te hagas una idea', dur=3.4, p=dict(lineas=['≈ EL PESO DE', ('4 COCHES MEDIANOS', YEL)], y=330, size=120, stagger=0.6)),
        V('ficha', 'Según la información publicada, la investigación', hasta='Si quieres seguir este caso',
          p=dict(titulo='LO QUE DICE LA INVESTIGACIÓN', campos=[('La organización', '«la más activa de Galicia»'), ('Dosis intervenidas', '200 millones'),
                                                                  ('Juicio', 'ninguno todavía')], sello='NO ES UNA SENTENCIA', stagger=1.4)),
        V('capitulo', 'El nueve de diciembre, cuando', dur=2.0, p=dict(num='CAPÍTULO 3', titulo='LO QUE SABEMOS DESDE EL DÍA 9')),
        V('nombre', 'La operación se llama Nemiña', dur=2.2, p=dict(nombre='OPERACIÓN NEMIÑA', cargo='Policía Nacional · Vigilancia Aduanera · Juzgado de Cambados')),
        V('numero', 'Y no se quedó en el astillero', dur=2.6, p=dict(n='≈ 30', pie='DETENIDOS EN TODAS LAS FASES', size=300)),
        V('ficha', 'Si no viste aquel vídeo', hasta='Y aquí viene la segunda',
          p=dict(titulo='SITO MIÑANCO EN 1 FRASE', campos=[('Origen', 'contrabando de tabaco, Cambados'), ('Prisión', '+20 años en distintos periodos'),
                                                             ('Condena', '17 años, recurrida')], sello='VÍDEO COMPLETO AL FINAL', stagger=1.2)),
        V('capitulo', 'Y aquí viene la segunda', dur=2.0, p=dict(num='CAPÍTULO 4', titulo='LA SEGUNDA FASE')),
        V('evidencias', 'En la segunda fase de la', hasta='Las cifras exactas de esa',
          p=dict(titulo='SEGUNDA FASE · JUZGADO DE CAMBADOS', cols=2, items=[('10', 'ante la jueza'), ('5', 'prisión provisional')],
                 tiempos=[0.0, r('Prisión provisional', 'En la segunda fase de la')])),
        V('etiqueta', 'Las cifras exactas de esa', dur=5, p=dict(texto='LOS MEDIOS NO COINCIDEN EN EL TOTAL DE ESTA FASE', color=YEL)),
        V('etiqueta', 'Y entre los detenidos, según', dur=5, p=dict(texto='«NÚMERO DOS»: LO ATRIBUYEN LOS MEDIOS, NO UNA SENTENCIA')),
        V('rotulo', 'Y aquí está la parte', dur=3.4, p=dict(lineas=['¿UN GOLPE AISLADO?', ('SEGÚN LA INVESTIGACIÓN, NO', YEL)], y=330, size=105, stagger=0.7)),
        V('capitulo', 'Separemos lo probado de', dur=2.0, p=dict(num='CAPÍTULO 5', titulo='LO PROBADO Y LO QUE NO')),
        V('sello', 'Probado, hoy, no hay', dur=2.0, p=dict(texto='SIN JUICIO', y=540, color=RED, rot=-5)),
        V('lista', 'Quedan tres cosas', hasta='Todos los detenidos tienen',
          p=dict(titulo='LO QUE FALTA', items=[('Causa bajo secreto', False), ('Recurso de la Operación Mito', False), ('Juicio de Nemiña', False)],
                 tiempos=[r(x, 'Quedan tres cosas') for x in ['Una:', 'Dos:', 'Y tres:']])),
        V('etiqueta', 'Todos los detenidos tienen', dur=4, p=dict(texto='PRESUNCIÓN DE INOCENCIA')),
        V('encuesta', 'Y aquí hay dos bandos', hasta='Y si quieres ver el vídeo',
          p=dict(titulo='¿CON CUÁL VAS?', ops=[('A', 'A su edad, ya es historia'), ('B', 'El sistema nunca le paró')])),
        V('pantalla_final', 'Y si quieres ver el vídeo', dur=30),
    ]
    on = t('Y es mucho'); abre = t('Y aquí viene la segunda')
    for e in ev:
        if e['tipo'] == 'candado':
            e['p']['abre'] = abre - on; e['dur'] = abre - on + 4.0
    CAPS = ['EL ASTILLERO', '5.581 KG', 'DESDE EL DÍA 9', '2.ª FASE', 'LO PROBADO']
    caps = [e for e in ev if e['tipo'] == 'capitulo']
    for i, c in enumerate(caps):
        ev.append(dict(tipo='progreso', en=c['en'], dur=3.0, p=dict(caps=CAPS, actual=i)))

    musica = [
        ('Lo delató la luz', 'gancho'), ('Esto es Código Mafia', 'sintonia'), ('Madrugada del cinco al', 'tension'),
        ('Las crónicas hablan de unas', 'relato'), ('El nueve de diciembre, cuando', 'relato'), ('Y aquí viene la segunda', 'tension'),
        ('Separemos lo probado de', 'serio'), ('Recapitulemos. Un astillero', 'suave'), ('Y si quieres ver el vídeo', 'final'),
    ]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Lo delató la luz'), t('Décadas de historia en'), t('¿Qué decidió? Prisión provisional')]
    return esc, ev, cues, golpes
