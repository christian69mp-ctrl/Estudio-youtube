"""Escenas de «Portabales: el testigo que empezó la Nécora» (Motor 2.0).
Acusaciones siempre atribuidas; sin caras reales (siluetas); el documento solo muestra la frase citada con su fuente.
GANCHO=1|2|3 elige la versión del gancho (0-3,8 s): 1 tipografía + celda, 2 mapa 3D, 3 tablero 3D.
"""
import os, json
import motor as M
import motor_v2 as V2
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_cm_v2.png'))
LLAMADAS = {}
CLAVES = ['portabales', 'nécora', 'garzón', 'carta', 'testigo', 'supremo', 'montaje', 'marioneta']
GANCHO = int(os.environ.get('GANCHO', 2))

AFINES = {'carcel': ['celda'], 'celda': ['carcel'], 'papeles': ['justicia'], 'justicia': ['juzgado', 'papeles'], 'juzgado': ['justicia'],
          'ria': ['lancha', 'mar'], 'lancha': ['ria', 'noche'], 'noche': ['policia'], 'policia': ['noche'], 'mar': ['atlantico', 'ria'],
          'atlantico': ['mar'], 'periodico': ['papeles'], 'pueblo': ['ria']}
COMODIN = ['ria', 'mar', 'noche', 'papeles']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    ok = lambda x: os.path.exists(os.path.join(vid, 'MATERIAL', 'clips' if x['tipo'] == 'clip' else 'fotos', x['id'] + ('' if x['tipo'] == 'clip' else '.jpg')))
    return [dict(id=x['id'], temas=x['temas'], rec=None) for x in cat if not x.get('vetado') and ok(x)]


def construir(L):
    t = L.t
    tiene = lambda ancla: _tiene(L, ancla)
    E = lambda en, tema, **k: dict(en=en, tema=tema, **k)
    G = {1: E('Una carta desde prisión', ['celda', 'carcel'], tr='flash', plano=1.2),
         2: dict(en='Una carta desde prisión', img=['3d_mapa_entrada'], tr='flash', plano=9.0),
         3: dict(en='Una carta desde prisión', img=['3d_tablero'], tr='flash', plano=9.0)}[GANCHO]
    esc = [
        G,
        E('Agosto de mil novecientos', ['papeles', 'celda'], plano=1.4),
        E('Un preso, Ricardo Portabales', ['celda', 'carcel'], plano=1.5),
        dict(en='Según las crónicas del caso', img=['3d_mapa_entrada'], plano=9.0, tr='zoom'),
        E('Por eso, el doce de junio', ['policia', 'noche'], plano=1.5),
        dict(en='Detenciones en las rías', img=['3d_mapa_rias'], plano=9.0, tr='whip'),
        E('Los apellidos que todo', ['papeles', 'periodico'], plano=1.5),
        dict(en='Y Portabales se convierte', img=['3d_tablero'], plano=12.0, tr='zoom'),
        E('Esto es Código Mafia', ['ria']),
        E('Primero, el juicio', ['juzgado', 'justicia'], plano=1.6),
        E('La sentencia absuelve', ['justicia', 'juzgado'], plano=1.6),
        E('Hay condenas, pero', ['carcel', 'justicia'], plano=1.6),
        E('Y en mil novecientos noventa y seis', ['juzgado', 'papeles'], plano=1.6),
        E('Y sobre el testigo', ['papeles']),
    ]
    if tiene('Cada semana, un caso real'):
        esc += [
            E('Cada semana, un caso real', ['ria', 'mar']),
            E('Y ahora, lo que dijo después', ['noche', 'ria'], plano=1.4),
            E('Marzo de dos mil diecisiete', ['periodico', 'papeles'], plano=1.5),
            E('Habla de manipulación', ['papeles', 'justicia'], plano=1.6),
            dict(en='Y en dos mil dieciocho', img=['3d_tablero'], plano=12.0, tr='zoom'),
            E('Pero no consta', ['justicia', 'juzgado'], plano=1.6),
            E('¿Y su familia?', ['pueblo', 'ria'], plano=1.7),
            E('Así que hay dos versiones', ['ria', 'mar'], plano=1.8),
            E('¿Tú cuál crees?', ['ria']),
            E('Y si quieres ver cómo cayeron', ['ria', 'lancha', 'noche'], oscuro=0.35),
        ]
    for e in esc:
        e.setdefault('plano', 1.9)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    r = lambda ancla, base: t(ancla, t(base)) - t(base)
    gancho_ev = {1: V('rotulo', 'Una carta desde prisión', dur=3.4, p=dict(lineas=['UNA CARTA', 'DESDE PRISIÓN', ('LOS LLEVÓ A JUICIO', RED)], y=250, size=140, stagger=0.55)),
                 2: V('rotulo', 'Una carta desde prisión', dur=3.4, p=dict(lineas=['UNA CARTA', 'DESDE PRISIÓN', ('LOS LLEVÓ A JUICIO', RED)], y=250, size=140, stagger=0.55)),
                 3: V('etiqueta', 'Una carta desde prisión', dur=3.4, p=dict(texto='EL TESTIGO QUE EMPEZÓ LA NÉCORA', color=YEL))}[GANCHO]
    ev = [
        gancho_ev,
        V('cifra', 'Agosto de mil novecientos', dur=2.6, p=dict(n=1989, desde=1975, sep=False, pie='AGOSTO', pie2='una carta desde la cárcel', dur=1.2, size=300)),
        V('nombre', 'Un preso, Ricardo Portabales', dur=3.0, off=0.3, p=dict(nombre='RICARDO PORTABALES', cargo='preso · escribe la carta')),
        V('etiqueta', 'Según las crónicas del caso', dur=6.0, p=dict(texto='SEGÚN LAS CRÓNICAS DEL CASO', color=YEL)),
        V('cifra', 'Por eso, el doce de junio', dur=2.6, p=dict(n=1990, desde=1989, sep=False, pie='12 DE JUNIO', dur=0.8, size=300)),
        V('sello', 'lanza la Operación Nécora', dur=2.2, p=dict(texto='OPERACIÓN NÉCORA', y=540, color=RED, rot=-5, size=120)),
        V('etiqueta', 'Detenciones en las rías', dur=5.5, p=dict(texto='DETENCIONES EN LAS RÍAS · 1990', color=YEL)),
        V('rotulo', 'Los apellidos que todo', dur=3.6, p=dict(lineas=['POR FIN,', ('EN UN SUMARIO', YEL)], y=360, size=140, stagger=0.5)),
        V('cifra', 'Pero veintisiete años después', dur=3.0, p=dict(n=27, sufijo=' AÑOS', pie='DESPUÉS', pie2='el mismo testigo', dur=1.0, size=320)),
        V('logo', 'Esto es Código Mafia', dur=2.4, off=-0.1, p=dict(ruta=LOGO)),
        V('capitulo', 'Primero, el juicio', dur=1.4, p=dict(num='CAPÍTULO 1', titulo='EL JUICIO')),
        V('cifra', 'Mil novecientos noventa y cuatro', dur=3.3, p=dict(n=1994, desde=1990, sep=False, pie='AUDIENCIA NACIONAL', dur=1.0, size=300)),
        V('sello', 'La sentencia absuelve', dur=2.6, off=0.6, p=dict(texto='ABSUELTOS', y=540, color=RED, rot=-6)),
        V('etiqueta', 'Hay condenas, pero', dur=3.4, p=dict(texto='HUBO CONDENAS · MENOS DE LAS QUE PROMETÍA EL SUMARIO', color=YEL)),
        V('cifra', 'Y en mil novecientos noventa y seis', dur=3.6, p=dict(n=1996, desde=1994, sep=False, pie='TRIBUNAL SUPREMO', pie2='rebaja penas', dur=0.8, size=300)),
        V('documento', 'Y sobre el testigo', dur=t('una condena') - t('Y sobre el testigo') + 1.6,
          p=dict(tipo='SENTENCIA', ref='Tribunal Supremo · diciembre de 1996', frase='«...no puede ser el único pilar para una condena»',
                 fuente='cita recogida por El Progreso (2019)', t_lec=r('no puede ser', 'Y sobre el testigo'), dur_lec=2.4, renglones=8, pos_frase=4)),
    ]
    if tiene('Cada semana, un caso real'):
        ev += [
            V('suscribir', 'Cada semana, un caso real', dur=4.0, p={}),
            V('rotulo', 'Y ahora, lo que dijo después', dur=2.2, p=dict(lineas=[('LO QUE DIJO', YEL), 'DESPUÉS'], y=360, size=150, stagger=0.4)),
            V('cifra', 'Marzo de dos mil diecisiete', dur=2.6, p=dict(n=2017, desde=1996, sep=False, pie='TELECINCO · MARZO', dur=0.9, size=300)),
            V('cita', 'No fui un narco', hasta='Habla de manipulación', p=dict(lineas=['«NO FUI UN NARCO,', ('SINO UNA MARIONETA', YEL), ('DEL PODER...', YEL), 'PREGUNTEN A GARZÓN»'], y=260, size=110)),
            V('etiqueta', 'No fui un narco', dur=5.0, p=dict(texto='RICARDO PORTABALES · TELECINCO, 15/03/2017', color=YEL)),
            V('etiqueta', 'Y en dos mil dieciocho', dur=7.0, p=dict(texto='2018 · DENUNCIA CONTRA EL EXJUEZ Y EL FISCAL · SEGÚN EL CORREO GALLEGO', color=YEL)),
            V('sello', 'Pero no consta', dur=2.6, p=dict(texto='SIN RESULTADO CONOCIDO', y=540, color=RED, rot=-5, size=100)),
            V('etiqueta', 'Su fundación sigue', dur=4.5, p=dict(texto='FUNDACIÓN GARZÓN: «UN PUNTO DE INFLEXIÓN»', color=YEL)),
            V('etiqueta', '¿Y su familia?', dur=8.0, p=dict(texto='EL ESPAÑOL, 2018 · «SIN PROTECCIÓN Y SIN DINERO»', color=YEL)),
            V('rotulo', 'Así que hay dos versiones', dur=4.6, p=dict(lineas=['LA DE LOS TRIBUNALES', ('LA DEL HOMBRE QUE LO EMPEZÓ', YEL)], y=340, size=110, stagger=1.6)),
            V('encuesta', '¿Tú cuál crees?', hasta='Y si quieres ver cómo cayeron', p=dict(titulo='¿A QUIÉN CREES?', ops=[('A', 'A los tribunales'), ('B', 'A Portabales')])),
            V('pantalla_final', 'Y si quieres ver cómo cayeron', dur=30),
        ]
    if os.environ.get('MOTOR1'):          # «antes»: el mismo guion con el motor anterior (sin 3D ni animaciones nuevas)
        for e in esc:
            if e.get('img') and str(e['img'][0]).startswith('3d_'):
                e.pop('img'); e['tema'] = ['ria', 'mar']; e['plano'] = 1.9
        for e in ev:
            if e['tipo'] == 'cifra':
                e['tipo'] = 'numero'; e['p'] = dict(n=str(e['p']['n']) + e['p'].get('sufijo', ''), pie=e['p'].get('pie'), size=300)
            elif e['tipo'] == 'documento':
                e['tipo'] = 'cita'; e['p'] = dict(lineas=['«NO PUEDE SER EL ÚNICO', ('PILAR PARA UNA CONDENA»', YEL)], y=360, size=100)
    musica = [('Una carta desde prisión', 'gancho'), ('Esto es Código Mafia', 'sintonia'), ('Primero, el juicio', 'tension')]
    golpes = [t('Una carta desde prisión'), t('lanza la Operación Nécora'), t('Pero veintisiete años después'), t('La sentencia absuelve') + 0.6]
    if tiene('Cada semana, un caso real'):
        musica += [('Y ahora, lo que dijo después', 'serio'), ('¿Tú cuál crees?', 'serio'), ('Y si quieres ver cómo cayeron', 'final')]
        golpes += [t('No fui un narco'), t('Pero no consta')]
    cues = sorted((t(en), m) for en, m in musica)
    return esc, ev, cues, golpes


def _tiene(L, ancla):
    try:
        L.t(ancla); return True
    except Exception:
        return False
