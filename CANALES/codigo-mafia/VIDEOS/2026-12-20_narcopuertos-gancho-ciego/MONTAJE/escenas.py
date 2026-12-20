"""Escenas de «Narcopuertos: 107 detenidos y el gancho ciego». Sin manual; presunción de inocencia; Spider como puente."""
import os, json
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_agua_codigo_mafia.png'))
REC = 'RECREACIÓN · IMAGEN GENERADA'
LLAMADAS = {}
CLAVES = []
BARCELONA = (2.17, 41.38); VALENCIA = (-0.33, 39.45); ALGECIRAS = (-5.45, 36.13)

AFINES = {'puerto': ['contenedores', 'grua', 'barco'], 'contenedores': ['puerto', 'grua'], 'grua': ['puerto', 'contenedores'], 'barco': ['mar', 'puerto'],
          'mar': ['barco'], 'estibador': ['puerto', 'contenedores'], 'fruta': ['contenedores'], 'cafe': ['contenedores'], 'barcelona': ['puerto'],
          'valencia': ['puerto'], 'algeciras': ['puerto', 'mar'], 'camaras': ['puerto', 'noche'], 'policia': ['noche'], 'noche': ['puerto'],
          'droga': ['policia'], 'juzgado': ['carcel'], 'carcel': ['juzgado'], 'dinero': ['estibador'], 'camion': ['contenedores']}
COMODIN = ['puerto', 'contenedores', 'grua', 'barco', 'estibador', 'noche', 'mar']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    ok = lambda x: os.path.exists(os.path.join(vid, 'MATERIAL', 'clips' if x['tipo'] == 'clip' else 'fotos', x['id'] + ('' if x['tipo'] == 'clip' else '.jpg')))
    return [dict(id=x['id'], temas=x['temas'], rec=None) for x in cat if not x.get('vetado') and ok(x)]


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, **k)
    esc = [
        E('No la escondían en', ['contenedores', 'barco'], tr='flash', plano=1.2),
        E('Una empresa cualquiera envía', ['fruta', 'cafe'], plano=1.2),
        E('Al llegar a Europa', ['puerto', 'grua'], plano=1.3),
        E('Se llama gancho ciego', ['contenedores'], oscuro=0.4, plano=1.4),
        E('Esta semana, España ha hecho', ['policia', 'puerto'], plano=1.4),
        E('Y más de veinte estibadores', ['estibador'], plano=1.5),
        E('Hoy te cuento cómo funciona', ['puerto', 'noche'], plano=1.6),
        E('Esto es Código Mafia', ['puerto', 'noche']),
        E('Empecemos por lo más importante', ['contenedores', 'fruta', 'cafe'], plano=1.8),
        E('Porque la droga llega mezclada', ['barco', 'mar'], plano=1.8),
        E('En el puerto, ese contenedor', ['contenedores', 'grua', 'camaras'], plano=1.8),
        E('No te voy a explicar', ['estibador', 'noche'], oscuro=0.4),
        E('Si te interesan estas historias', ['puerto', 'noche']),
        E('Y ahora, los tres puertos', ['puerto', 'barco']),
        E('Barcelona. Cincuenta y dos', ['barcelona', 'puerto'], plano=1.7),
        E('Es la parte más grande', ['droga', 'policia']),
        E('Y la investigación, según', ['noche', 'policia'], oscuro=0.4),
        E('Valencia. Treinta y siete', ['valencia', 'puerto']),
        E('Esa historia te la conté', ['estibador', 'dinero']),
        E('Y Algeciras. La Operación', ['algeciras', 'puerto', 'mar']),
        E('Tres puertos. Distintos cuerpos', ['puerto', 'grua', 'contenedores']),
        E('Y aquí viene el dato', ['estibador', 'puerto']),
        E('Por eso pagan tanto', ['dinero', 'estibador']),
        E('Todos los detenidos tienen', ['juzgado']),
        E('Y te dejo la pregunta', ['camaras', 'puerto', 'noche']),
        E('Y si quieres ver cuánto', ['puerto', 'grua', 'contenedores', 'barco', 'noche', 'estibador'], oscuro=0.35),
    ]
    for e in esc:
        e.setdefault('plano', 1.9)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    r = lambda ancla, base: t(ancla, t(base)) - t(base)
    ev = [
        V('sello', 'No la escondían en', dur=1.8, p=dict(texto='NO ERA SU BARCO', y=540, color=RED, rot=-5)),
        V('rotulo', 'La escondían en el contenedor', dur=2.4, p=dict(lineas=['ERA EL CONTENEDOR', ('DE OTRO', YEL)], y=330, size=130, stagger=0.4)),
        V('rotulo', 'Se llama gancho ciego', dur=3.0, p=dict(lineas=['«GANCHO', ('CIEGO»', YEL)], y=330, size=170, stagger=0.3)),
        V('etiqueta', 'según la fundación InsightCrime', dur=4, p=dict(texto='EL MÉTODO MÁS USADO, SEGÚN INSIGHTCRIME', color=YEL)),
        V('evidencias', 'Barcelona, Valencia y Algeciras', hasta='Hoy te cuento cómo funciona',
          p=dict(titulo='BALANCE · 18 DE DICIEMBRE', cols=3, items=[('107', 'detenidos'), ('+5.000 kg', 'cocaína'), ('+20', 'estibadores')],
                 tiempos=[r(x, 'Barcelona, Valencia y Algeciras') for x in ['Ciento siete', 'Más de cinco', 'Y más de veinte']])),
        V('candado', 'Y por qué todo depende', p=dict(texto='¿UNA SOLA PERSONA?')),
        V('logo', 'Esto es Código Mafia', dur=2.4, off=-0.1, p=dict(ruta=LOGO)),
        V('capitulo', 'Empecemos por lo más importante', dur=2.0, p=dict(num='CAPÍTULO 1', titulo='EL GANCHO CIEGO')),
        V('flujo', 'Necesita dos cosas', hasta='Porque la droga llega mezclada',
          p=dict(titulo='LO QUE NECESITA', nodos=[('EMPRESA HONRADA', 'empresa'), ('CONTENEDOR', 'empresa'), ('ALGUIEN DENTRO', 'persona')],
                 pasos=[(0, 1, 'SIN SABERLO', 0.3), (1, 2, 'EN DESTINO', r('Y alguien dentro', 'Necesita dos cosas'))])),
        V('sello', 'Y el exportador, muchas veces', dur=2.0, p=dict(texto='NO SABE NADA', y=540, color=RED, rot=-5)),
        V('etiqueta', 'No te voy a explicar', dur=4, p=dict(texto='SIN MANUAL: AQUÍ CONTAMOS CÓMO LOS PILLAN')),
        V('capitulo', 'Y ahora, los tres puertos', dur=2.0, p=dict(num='CAPÍTULO 2', titulo='TRES PUERTOS')),
        V('mapa3', 'Barcelona. Cincuenta y dos', hasta='Es la parte más grande',
          p=dict(cam=[(0, -1.6, 38.8, 19), (2.0, -1.6, 38.8, 18)], titulo='TRES PUERTOS', sub='balance del 18/12', titulo_der=True, titulo_y=820,
                 puntos=[(*BARCELONA, 'BARCELONA · 52', 0.2), (*VALENCIA, 'VALENCIA · 37', 0.7), (*ALGECIRAS, 'ALGECIRAS · 18', 1.2)])),
        V('evidencias', 'Es la parte más grande', hasta='Y la investigación, según',
          p=dict(titulo='BARCELONA', cols=3, items=[('52', 'detenidos'), ('~15', 'estibadores'), ('+5.000 kg', 'cocaína')], tiempos=[0.0, 0.4, 0.8])),
        V('etiqueta', 'Y la investigación, según', dur=5, p=dict(texto='EMPEZÓ CON UN ASESINATO: MONTGAT, 2024 · SEGÚN LA INFORMACIÓN PUBLICADA', color=YEL)),
        V('numero', 'se pagaban entre sesenta', dur=3.0, p=dict(n='60.000–90.000 €', pie='POR COLOCAR A ALGUIEN DENTRO · VALENCIA', size=190)),
        V('evidencias', 'Y Algeciras. La Operación', hasta='Tres puertos. Distintos cuerpos',
          p=dict(titulo='ALGECIRAS · OUROBOROS', cols=3, items=[('18', 'detenidos'), ('8', 'de la estiba'), ('~140 kg', 'cocaína')],
                 tiempos=[r(x, 'Y Algeciras. La Operación') for x in ['Dieciocho', 'Ocho de ellos', 'Unos ciento']])),
        V('rotulo', 'Entra porque alguien de dentro', dur=3.4, p=dict(lineas=['ALGUIEN DE DENTRO', ('ABRE LA PUERTA', RED)], y=330, size=120, stagger=0.6)),
        V('contador', 'En España hay unos ocho', dur=2.8, p=dict(n=8000, sufijo='', pie='ESTIBADORES EN ESPAÑA · LA INMENSA MAYORÍA, AJENOS A ESTO', size=210, y=250, dur=0.8)),
        V('sello', 'Le basta con uno', dur=2.2, p=dict(texto='LE BASTA CON UNO', y=540, color=RED, rot=-5)),
        V('etiqueta', 'Todos los detenidos tienen', dur=4, p=dict(texto='NADIE HA SIDO JUZGADO · PRESUNCIÓN DE INOCENCIA')),
        V('encuesta', 'Y te dejo la pregunta', hasta='Y si quieres ver cuánto',
          p=dict(titulo='¿SE PUEDE BLINDAR UN PUERTO?', ops=[('A', 'Sí, con más controles'), ('B', 'No, si alguien cobra')])),
        V('pantalla_final', 'Y si quieres ver cuánto', dur=30),
    ]
    on = t('Y por qué todo depende'); abre = t('Le basta con uno')
    for e in ev:
        if e['tipo'] == 'candado':
            e['p']['abre'] = abre - on; e['dur'] = abre - on + 4.0
    CAPS = ['GANCHO CIEGO', 'TRES PUERTOS']
    for i, c in enumerate([e for e in ev if e['tipo'] == 'capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], dur=3.0, p=dict(caps=CAPS, actual=i)))
    musica = [('No la escondían en', 'gancho'), ('Esto es Código Mafia', 'sintonia'), ('Empecemos por lo más importante', 'tension'),
              ('Y ahora, los tres puertos', 'relato'), ('Y aquí viene el dato', 'tension'), ('Todos los detenidos tienen', 'serio'),
              ('Y si quieres ver cuánto', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('No la escondían en'), t('Le basta con uno')]
    return esc, ev, cues, golpes
