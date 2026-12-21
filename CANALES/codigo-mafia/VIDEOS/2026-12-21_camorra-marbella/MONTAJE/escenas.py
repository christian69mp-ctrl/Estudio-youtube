"""Escenas de «La Camorra en Marbella». Sin nombre del detenido; presunción de inocencia; imágenes ilustrativas."""
import os, json
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_agua_codigo_mafia.png'))
LLAMADAS = {}
CLAVES = []
MADRID = (-3.70, 40.42); MARBELLA = (-4.88, 36.51); NAPOLES = (14.27, 40.85)

AFINES = {'marbella': ['costa', 'puerto'], 'costa': ['marbella', 'puerto'], 'puerto': ['marbella', 'costa'], 'restaurante': ['marbella'],
          'napoles': ['costa'], 'madrid': ['policia'], 'policia': ['madrid'], 'carcel': ['policia'], 'aeropuerto': ['marbella', 'costa']}
COMODIN = ['marbella', 'costa', 'puerto', 'restaurante', 'napoles', 'madrid']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    ok = lambda x: os.path.exists(os.path.join(vid, 'MATERIAL', 'clips' if x['tipo'] == 'clip' else 'fotos', x['id'] + ('' if x['tipo'] == 'clip' else '.jpg')))
    return [dict(id=x['id'], temas=x['temas'], rec=None) for x in cat if not x.get('vetado') and ok(x)]


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, **k)
    esc = [
        E('Veintitrés detenidos', ['policia'], tr='flash', plano=1.2),
        E('Y uno de ellos vivía', ['marbella'], plano=1.2),
        E('Tenía un restaurante', ['restaurante'], plano=1.3),
        E('Y, según la policía', ['napoles'], oscuro=0.4, plano=1.4),
        E('Lo detuvieron en Madrid', ['madrid', 'policia'], plano=1.4),
        E('Los otros veintidós', ['napoles'], plano=1.5),
        E('Hoy te cuento cómo', ['costa', 'marbella'], plano=1.6),
        E('Esto es Código Mafia', ['marbella']),
        E('Primero, quién es la Camorra', ['napoles'], plano=1.8),
        E('Cada clan controla', ['napoles'], oscuro=0.35, plano=1.8),
        E('Por eso, cuando cae', ['napoles', 'costa'], plano=1.8),
        E('Estaba en Marbella', ['marbella', 'puerto'], plano=1.6),
        E('Según la Policía Nacional, el detenido', ['madrid'], plano=1.8),
        E('Se le atribuyen dos delitos', ['policia', 'carcel'], oscuro=0.4),
        E('Si te interesan estas historias', ['marbella', 'costa']),
        E('Y ahora, lo que encontraron', ['policia', 'madrid']),
        E('Con una orden europea de investigación', ['madrid', 'marbella', 'restaurante'], plano=1.7),
        E('Un restaurante. A la vista', ['restaurante'], plano=1.6),
        E('La operación fue conjunta', ['policia', 'napoles']),
        E('Un juez de la Audiencia', ['carcel'], oscuro=0.35),
        E('Pero hay una pregunta', ['marbella', 'costa']),
        E('No es la primera vez', ['marbella', 'puerto']),
        E('La Costa del Sol tiene', ['aeropuerto', 'costa', 'puerto', 'restaurante'], plano=1.7),
        E('Hasta que alguien en Nápoles', ['napoles', 'policia']),
        E('La pregunta para ti', ['costa', 'marbella']),
        E('Y si quieres ver cómo cayó', ['marbella', 'costa', 'puerto', 'napoles', 'restaurante'], oscuro=0.35),
    ]
    for e in esc:
        e.setdefault('plano', 1.9)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    r = lambda ancla, base: t(ancla, t(base)) - t(base)
    ev = [
        V('numero', 'Veintitrés detenidos', dur=2.0, p=dict(n='23', pie='DETENIDOS', size=300)),
        V('rotulo', 'Tenía un restaurante', dur=2.6, p=dict(lineas=['TENÍA UN', ('RESTAURANTE', YEL)], y=330, size=140, stagger=0.4)),
        V('sello', 'dirigía un clan de la Camorra', dur=2.0, p=dict(texto='CAMORRA', y=540, color=RED, rot=-5)),
        V('evidencias', 'Lo detuvieron en Madrid', hasta='Hoy te cuento cómo',
          p=dict(titulo='LA OPERACIÓN', cols=2, items=[('1', 'en España'), ('22', 'en Italia')],
                 tiempos=[0.0, r('Los otros veintidós', 'Lo detuvieron en Madrid')])),
        V('candado', 'por qué la mafia de Nápoles', p=dict(texto='¿POR QUÉ MARBELLA?')),
        V('logo', 'Esto es Código Mafia', dur=2.4, off=-0.1, p=dict(ruta=LOGO)),
        V('capitulo', 'Primero, quién es la Camorra', dur=2.0, p=dict(num='CAPÍTULO 1', titulo='QUÉ ES LA CAMORRA')),
        V('flujo', 'Es una federación de clanes', hasta='Por eso, cuando cae',
          p=dict(titulo='LA CAMORRA', nodos=[('CLAN', 'persona'), ('TERRITORIO', 'empresa'), ('NEGOCIOS', 'empresa')],
                 pasos=[(0, 1, 'CONTROLA', r('Cada clan controla', 'Es una federación de clanes')), (1, 2, 'Y SU GENTE', r('sus negocios', 'Es una federación de clanes'))])),
        V('rotulo', 'Estaba en Marbella', dur=2.6, p=dict(lineas=['ESTABA EN', ('MARBELLA', YEL)], y=330, size=170, stagger=0.3)),
        V('mapa3', 'Según la Policía Nacional, el detenido', hasta='Se le atribuyen dos delitos',
          p=dict(cam=[(0, -3.0, 38.0, 17), (2.0, -3.0, 38.0, 16)], titulo='MARBELLA → MADRID', sub='según la Policía Nacional', titulo_der=True, titulo_y=400,
                 puntos=[(*MARBELLA, 'MARBELLA · VIVÍA', 0.2), (*MADRID, 'MADRID · DETENIDO', 0.8)])),
        V('ficha', 'Se le atribuyen dos delitos', hasta='Si te interesan estas historias',
          p=dict(titulo='LO QUE SE LE ATRIBUYE', campos=[('Delito 1', 'tráfico internacional de drogas'), ('Delito 2', 'pertenencia a organización criminal'), ('Juicio', 'ninguno todavía')], sello='NO ES UNA SENTENCIA', stagger=1.2)),
        V('capitulo', 'Y ahora, lo que encontraron', dur=2.0, p=dict(num='CAPÍTULO 2', titulo='LOS REGISTROS')),
        V('lista', 'los policías registraron tres lugares', hasta='Un restaurante. A la vista',
          p=dict(titulo='3 REGISTROS', items=[('Su vivienda en Madrid', True), ('Su casa en Marbella', True), ('Su restaurante', True)],
                 tiempos=[r(x, 'los policías registraron tres lugares') for x in ['La vivienda que usaba', 'Su domicilio habitual', 'Y el restaurante del']])),
        V('sello', 'Un restaurante. A la vista', dur=2.2, p=dict(texto='A LA VISTA DE TODOS', y=540, color=RED, rot=-5)),
        V('etiqueta', 'La operación fue conjunta', dur=5, p=dict(texto='POLICÍA NACIONAL + CARABINIERI DE CASTELLO DI CISTERNA', color=YEL)),
        V('etiqueta', 'Un juez de la Audiencia', dur=5, p=dict(texto='PRISIÓN HASTA SU ENTREGA A ITALIA · PRESUNCIÓN DE INOCENCIA')),
        V('rotulo', '¿Por qué Marbella?', dur=2.6, p=dict(lineas=['¿POR QUÉ', ('MARBELLA?', YEL)], y=330, size=170, stagger=0.3)),
        V('evidencias', 'No es la primera vez', hasta='La Costa del Sol tiene',
          p=dict(titulo='ENERO DE 2025 · MARBELLA', cols=3, items=[('1', 'jefe de clan'), ('1', 'su hijo'), ('1', 'su yerno')],
                 tiempos=[r(x, 'No es la primera vez') for x in ['un jefe de clan', 'su hijo', 'y su yerno']])),
        V('etiqueta', 'La Costa del Sol tiene', dur=6, p=dict(texto='LECTURA DEL CANAL, NO DATO OFICIAL', color=YEL)),
        V('encuesta', 'La pregunta para ti', hasta='Y si quieres ver cómo cayó',
          p=dict(titulo='¿REFUGIO DE LAS MAFIAS DE EUROPA?', ops=[('A', 'Sí'), ('B', 'No')])),
        V('pantalla_final', 'Y si quieres ver cómo cayó', dur=30),
    ]
    on = t('por qué la mafia de Nápoles'); abre = t('¿Por qué Marbella?')
    for e in ev:
        if e['tipo'] == 'candado':
            e['p']['abre'] = abre - on; e['dur'] = abre - on + 4.0
    CAPS = ['QUÉ ES LA CAMORRA', 'LOS REGISTROS']
    for i, c in enumerate([e for e in ev if e['tipo'] == 'capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], dur=3.0, p=dict(caps=CAPS, actual=i)))
    musica = [('Veintitrés detenidos', 'gancho'), ('Esto es Código Mafia', 'sintonia'), ('Primero, quién es la Camorra', 'relato'),
              ('Según la Policía Nacional, el detenido', 'tension'), ('Y ahora, lo que encontraron', 'relato'), ('Pero hay una pregunta', 'tension'),
              ('La pregunta para ti', 'serio'), ('Y si quieres ver cómo cayó', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Veintitrés detenidos'), t('Estaba en Marbella'), t('¿Por qué Marbella?')]
    return esc, ev, cues, golpes
