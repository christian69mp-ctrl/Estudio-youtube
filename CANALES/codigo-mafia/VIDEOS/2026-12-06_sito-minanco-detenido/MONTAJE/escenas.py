"""Escenas, eventos y música de «Sito Miñanco, detenido otra vez» (CM-I020), anclados a la locución.

Reglas (D-ESTUDIO-013/014/015 y encargo de Christian): fondo del pool por temas; ninguna pieza en planos seguidos,
máx. 3 usos, ≥ 90 s entre usos; ningún plano > 2 s (montar.py); logo en «Bienvenido»; sin subtítulos incrustados.
Mejoras respecto a Vulchan: mapa con costa real (mapa3) con zoom a las rías y ruta atlántica, ficha policial animada,
dos bucles abiertos con candado, más rótulos de cifras. Operación del 06/12 abierta: presunción de inocencia en pantalla.
"""
import os, json
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_agua_codigo_mafia.png'))
REC = 'RECREACIÓN · IMAGEN GENERADA'

LLAMADAS = {'tabaco': 'TABACO', 'cocaína': 'COCAÍNA', 'recurrir': 'RECURSO', 'semilibertad': 'SEMILIBERTAD', 'secuestro': 'SECUESTRO'}
CLAVES = []

A_GUARDA = (-8.874, 41.902); CAMBADOS = (-8.814, 42.514); RIBEIRA = (-8.991, 42.555); ALGECIRAS = (-5.454, 36.131)
MADRID = (-3.70, 40.42); CARTAGENA_IND = (-75.5, 10.4)
AZUL = (120, 170, 210); GRIS = (195, 195, 205)

AFINES = {'ria': ['mar', 'puerto', 'barco'], 'mar': ['ria', 'atlantico', 'barco'], 'atlantico': ['mar', 'carguero'], 'barco': ['puerto', 'mar', 'ria'],
          'puerto': ['barco', 'pueblo'], 'pueblo': ['puerto', 'ria'], 'lancha': ['mar', 'noche'], 'astillero': ['puerto', 'barco'],
          'rio': ['frontera', 'ria'], 'frontera': ['rio'], 'aduanas': ['patrullera', 'mar', 'policia'], 'patrullera': ['aduanas', 'mar'],
          'helicoptero': ['aduanas', 'policia'], 'policia': ['noche', 'detencion'], 'detencion': ['policia', 'justicia'],
          'tabaco': ['cajas', 'noche'], 'cajas': ['tabaco', 'puerto'], 'playa': ['noche', 'mar'], 'carguero': ['puerto', 'atlantico'],
          'prision': ['justicia', 'detencion'], 'justicia': ['prision', 'papeles'], 'parking': ['algeciras', 'noche'],
          'algeciras': ['parking', 'puerto'], 'chalet': ['dinero'], 'dinero': ['chalet', 'papeles'], 'periodico': ['papeles', 'libro'],
          'libro': ['periodico', 'television'], 'television': ['libro'], 'jubilado': ['nietos', 'pueblo', 'puerto'], 'nietos': ['jubilado'],
          'papeles': ['justicia', 'periodico'], 'faro': ['mar', 'noche'], 'lluvia': ['noche', 'pueblo'], 'madrid': ['justicia'],
          'cambados': ['pueblo', 'ria'], 'aguarda': ['rio', 'puerto'], 'ribeira': ['puerto', 'ria'], 'noche': ['policia', 'mar']}
COMODIN = ['mar', 'ria', 'noche', 'puerto', 'barco', 'faro', 'lluvia', 'atlantico', 'pueblo']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    return [dict(id=x['id'], temas=x['temas'], rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None) for x in cat if not x.get('vetado') and os.path.exists(os.path.join(vid, 'MATERIAL', 'clips' if x['tipo'] == 'clip' else 'fotos', x['id'] + ('' if x['tipo'] == 'clip' else '.jpg')))]


RITMO = [('Tiene setenta y un años', 1.3), ('Bienvenido a Código Mafia', 1.9), ('Veintitrés de septiembre', 1.8),
         ('Doce de junio de 1990', 1.8), ('Llegados a este punto', 1.9), ('Recapitulemos', 1.6)]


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
        # GANCHO
        E('Tiene setenta y un años', ['noche', 'policia'], tr='flash'),
        E('Seis de diciembre de 2026', ['astillero', 'aguarda', 'rio']),
        E('Más de cinco toneladas', ['policia', 'noche']),
        E('Y el hombre detenido en ese astillero', ['ria', 'cambados', 'pueblo']),
        E('Y aquí viene lo que no cuadra', ['justicia', 'prision']),
        E('Te lo explico en unos minutos', ['parking', 'algeciras']),
        E('Bienvenido a Código Mafia', ['noche', 'ria', 'faro']),
        # CAP 1
        E('Empecemos por lo que sabemos', ['policia', 'noche']),
        E('La han llevado a cabo', ['aduanas', 'patrullera', 'helicoptero', 'policia']),
        E('Hubo cinco registros', ['aguarda', 'ribeira', 'cambados']),
        E('Cómo llegó esa droga', ['astillero', 'noche', 'papeles']),
        E('Y fíjate en quién participa', ['patrullera', 'aduanas', 'helicoptero', 'mar']),
        E('La cifra de cocaína todavía baila', ['carguero', 'cajas', 'puerto']),
        E('Y una cosa más', ['justicia', 'papeles']),
        # CAP 2
        E('Veintitrés de septiembre de 2026', ['justicia', 'madrid']),
        E('¿Y qué decía esa sentencia?', ['carguero', 'atlantico', 'justicia']),
        E('Cuatrocientos veinte millones. Para', ['dinero']),
        E('La Fiscalía Antidroga pedía', ['justicia', 'papeles']),
        E('Entonces, ¿por qué no estaba en prisión?', ['prision']),
        E('En España, cuando un tribunal', ['justicia', 'papeles']),
        E('Es decir: un hombre condenado', ['pueblo', 'jubilado', 'ria']),
        E('Así que ya tienes la respuesta', ['pueblo', 'puerto', 'tabaco']),
        # CAP 3
        E('Sito Miñanco nació en Cambados', ['cambados', 'pueblo', 'ria']),
        E('Primero fue el tabaco', ['tabaco', 'playa', 'noche', 'cajas']),
        E('En 1983 llegó su primera detención', ['prision', 'detencion']),
        E('Y aquí está la clave', ['prision', 'noche']),
        E('Al salir, el negocio cambió', ['lancha', 'mar']),
        E('Y con el cambio llegó otra escala', ['atlantico', 'carguero', 'lancha']),
        E('Esa historia es la que contó', ['libro', 'television']),
        E('Y ahora, una pregunta para ti', ['television', 'libro', 'noche']),
        E('Pero antes de llegar a ese aparcamiento', ['ria', 'pueblo']),
        # CAP 4
        E('Doce de junio de 1990', ['policia', 'noche', 'ria']),
        E('Fue un golpe histórico', ['justicia', 'ria']),
        E('Y aun así, para mucha gente', ['ria', 'faro']),
        E('Veinticinco años después', ['libro']),
        E('¿Y sabes qué pasó?', ['libro', 'periodico']),
        E('Y aquí viene la coincidencia', ['policia', 'algeciras']),
        E('Porque, mientras la leyenda', ['television', 'parking']),
        # CAP 5
        E('Diciembre de 2016', ['periodico', 'parking']),
        E('Según ese reportaje', ['prision', 'algeciras']),
        E('La imagen es potente', ['parking', 'algeciras']),
        E('Pero los investigadores', ['policia', 'noche']),
        E('Desde 2016, la policía', ['policia', 'papeles', 'madrid']),
        E('Según la investigación, mientras vivía', ['chalet', 'algeciras']),
        E('Y aquí va el detalle', ['justicia', 'prision']),
        E('Es decir: según la Audiencia Nacional', ['parking', 'dinero']),
        E('Desde aquella detención de 2018', ['justicia', 'papeles']),
        # CAP 6
        E('Llegados a este punto', ['ria', 'faro', 'noche']),
        E('La primera: en el mundo', ['puerto', 'lancha']),
        E('La segunda: el negocio', ['dinero', 'chalet']),
        E('Y la tercera, quizá', ['television', 'libro', 'periodico']),
        E('Hay gente que a los setenta', ['jubilado', 'nietos', 'puerto']),
        E('Si existiera un récord', ['jubilado', 'pueblo']),
        # CAP 7
        E('Bueno. ¿Y qué va a pasar', ['justicia', 'cambados']),
        E('Lo segundo: habrá que ver', ['justicia', 'prision']),
        E('Y lo tercero: falta saber', ['astillero', 'aguarda', 'carguero']),
        E('Y hay otra cosa que conviene recordar', ['justicia', 'papeles']),
        E('Lo que sí sabemos es que el narcotráfico', ['ria', 'noche', 'mar']),
        # CIERRE
        E('Recapitulemos', ['ria', 'noche', 'faro'], oscuro=0.45),
        E('Insisto una última vez', ['justicia']),
        E('Pero una cosa está clara', ['mar', 'faro', 'lluvia']),
        E('Y si quieres ver cómo empezó todo', ['ria', 'noche', 'mar', 'faro', 'barco', 'puerto', 'pueblo', 'lluvia'], oscuro=0.35),
    ]
    esc = ritmo(esc)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    r = lambda ancla, base: t(ancla, t(base)) - t(base)        # tiempo relativo de una palabra dentro de un evento
    rec = t('Recapitulemos')
    reg = t('Hubo cinco registros')
    ev = [
        # GANCHO
        V('contador', 'Tiene setenta y un años', dur=1.9, p=dict(n=71, sufijo=' AÑOS', size=240, y=250, dur=0.5)),
        V('contador', 'Una condena de diecisiete', dur=2.0, p=dict(n=17, sufijo=' AÑOS', pie='DE CONDENA', size=240, y=230, dur=0.5)),
        V('sello', 'le ha vuelto a detener', dur=1.8, p=dict(texto='DETENIDO', y=540, color=RED, rot=-6)),
        V('mapa3', 'Seis de diciembre de 2026', hasta='Más de cinco toneladas',
          p=dict(cam=[(0, -3.7, 40.2, 17), (3.0, -8.75, 42.2, 2.6)], titulo='06/12/2026 · A GUARDA', sub='Astillero · desembocadura del Miño',
                 textos=[(-9.45, 42.05, 'OCÉANO ATLÁNTICO', 1.2, 40, AZUL), (-8.35, 41.82, 'PORTUGAL', 2.6, 40, GRIS), (-8.1, 42.2, 'GALICIA', 2.6, 46, GRIS)],
                 puntos=[(*A_GUARDA, 'A GUARDA', 3.0)])),
        V('numero', 'Más de cinco toneladas', dur=2.6, p=dict(n='+5 T', pie='DE COCAÍNA · SEGÚN EFE')),
        V('contador', 'otros trece detenidos', dur=2.0, p=dict(n=13, sufijo=' DETENIDOS MÁS', size=170, y=260, dur=0.5)),
        V('ficha', 'Y el hombre detenido en ese astillero', hasta='Y aquí viene lo que no cuadra',
          p=dict(titulo='EXPEDIENTE', campos=[('Nombre', 'José Ramón Prado Bugallo'), ('Alias', 'Sito Miñanco'), ('Nacido', 'Cambados, 1955'),
                                              ('Inspiró', 'la serie «Fariña»')], sello='DETENIDO 06/12/2026', stagger=0.9)),
        V('contador', 'Hace solo dos meses y medio', dur=2.6, p=dict(n=17, sufijo=' AÑOS', pie='CONDENA · 23/09/2026', size=230, y=230, dur=0.5)),
        V('rotulo', '¿qué hacía Sito Miñanco en la calle?', dur=2.6, p=dict(lineas=['¿QUÉ HACÍA', ('EN LA CALLE?', YEL)], y=330, size=140, stagger=0.3)),
        V('candado', 'en la calle?', p=dict(texto='EN LA CALLE')),
        V('candado', 'un aparcamiento de Algeciras', p=dict(texto='EL PARKING', y=166)),
        V('avance', 'Porque esa historia explica', hasta='Bienvenido a Código Mafia',
          p=dict(titulo='EN ESTE VÍDEO', items=['Por qué estaba libre', 'Del tabaco a la coca', 'La Galicia de «Fariña»', 'El rey de la coca, en un parking'], stagger=0.7)),
        V('logo', 'Bienvenido a Código Mafia', dur=2.8, off=-0.15, p=dict(ruta=LOGO)),
        V('suscribir', 'suscríbete, que cada semana', dur=4.2),
        # CAP 1
        V('capitulo', 'Empecemos por lo que sabemos', dur=2.4, p=dict(num='CAPÍTULO 1', titulo='LO QUE HA PASADO')),
        V('etiqueta', 'La han llevado a cabo', dur=6, p=dict(texto='POLICÍA NACIONAL · VIGILANCIA ADUANERA · GRECO · UDYCO', color=YEL)),
        V('mapa3', 'Hubo cinco registros', hasta='Cómo llegó esa droga',
          p=dict(cam=[(0, -8.6, 42.0, 5.0), (2.5, -8.8, 42.25, 2.3)], titulo='5 REGISTROS', titulo_y=40,
                 textos=[(-9.45, 42.05, 'OCÉANO ATLÁNTICO', 0.3, 40, AZUL), (-8.35, 41.82, 'PORTUGAL', 0.3, 40, GRIS), (-8.1, 42.2, 'GALICIA', 0.3, 46, GRIS)],
                 puntos=[(*A_GUARDA, 'A GUARDA', r('En A Guarda', 'Hubo cinco registros')),
                         (*RIBEIRA, 'RIBEIRA', r('En Ribeira', 'Hubo cinco registros'), True),
                         (*CAMBADOS, 'CAMBADOS', r('Y en Cambados', 'Hubo cinco registros'))],
                 zonas=[(-8.88, 42.53, 7, '', r('ría de Arousa', 'Hubo cinco registros'))])),
        V('etiqueta', 'La causa está bajo secreto de sumario', dur=4.5, p=dict(texto='SECRETO DE SUMARIO · JUZGADO DE CAMBADOS')),
        V('cita', 'Algunos medios publican', dur=4.6, p=dict(lineas=['¿CONEXIÓN CON EL ESTE DE EUROPA?', ('LÍNEA DE INVESTIGACIÓN, NO UN HECHO', YEL)], y=360, size=80)),
        V('rotulo', 'depende de la Agencia Tributaria', dur=3.4, p=dict(lineas=['VIGILANCIA ADUANERA', ('= HACIENDA', YEL), 'PATRULLERAS · HELICÓPTEROS · AVIONES'], y=290, size=96, stagger=0.6)),
        V('contador', 'cinco toneladas son cinco mil kilos', dur=2.6, p=dict(n=5000, sufijo=' KG', pie='5 TONELADAS', size=230, y=230, dur=0.8)),
        V('etiqueta', 'se acogió a su derecho a no declarar', dur=4, p=dict(texto='08/12 · NO DECLARA ANTE LA JUEZA · SEGÚN LA PRENSA', color=YEL)),
        V('etiqueta', 'Todos tienen derecho a la presunción', dur=5, p=dict(texto='PRESUNCIÓN DE INOCENCIA · OPERACIÓN ABIERTA')),
        # CAP 2
        V('capitulo', 'Veintitrés de septiembre de 2026', dur=2.4, p=dict(num='CAPÍTULO 2', titulo='¿CÓMO ESTABA EN LA CALLE?')),
        V('etiqueta', 'en la llamada Operación Mito', dur=4, p=dict(texto='AUDIENCIA NACIONAL · OPERACIÓN MITO · 23/09/2026', color=YEL)),
        V('contador', 'casi cuatro toneladas', dur=2.4, p=dict(n=4, sufijo=' TONELADAS', pie='2017 · SEGÚN LA SENTENCIA', size=200, y=250, dur=0.4)),
        V('lista', 'Le condenó a diecisiete años', hasta='Cuatrocientos veinte millones. Para',
          p=dict(titulo='17 AÑOS DE PRISIÓN', items=[('12 años · narcotráfico', True), ('5 años · blanqueo', True), ('+420 M€ en multas', True)],
                 tiempos=[r(x, 'Le condenó a diecisiete años') for x in ['doce por narcotráfico', 'cinco por blanqueo', 'Y a pagar multas']])),
        V('numero', 'Cuatrocientos veinte millones. Para', dur=3.0, p=dict(n='420 M€', pie='EN MULTAS')),
        V('numero', 'treinta y un años y medio', dur=2.6, p=dict(n='31,5', pie='AÑOS QUE PEDÍA LA FISCALÍA', color=YEL)),
        V('sello', 'esa sentencia no es firme', dur=2.4, p=dict(texto='NO ES FIRME', y=540, color=RED, rot=-5)),
        V('linea_det', 'En España, cuando un tribunal', hasta='Es decir: un hombre condenado',
          p=dict(titulo='¿CUÁNDO ES FIRME?', stagger=1.4,
                 hitos=[('SENTENCIA', 'Audiencia Nacional'), ('APELACIÓN', 'primer recurso'), ('SUPREMO', 'último recurso'), ('FIRME', 'solo entonces')])),
        V('rotulo', 'Es decir: un hombre condenado', dur=3.6, p=dict(lineas=['CONDENADO A 17 AÑOS…', ('PERO NO DEL TODO', YEL)], y=330, size=120, stagger=0.9)),
        V('etiqueta', 'tendrá que demostrarse', dur=3.6, p=dict(texto='PENDIENTE DE DEMOSTRAR')),
        # CAP 3
        V('capitulo', 'Sito Miñanco nació en Cambados', dur=2.4, p=dict(num='CAPÍTULO 3', titulo='DEL TABACO A LA COCA')),
        V('mapa3', 'En una Galicia donde el mar', dur=5.0,
          p=dict(cam=[(0, -8.3, 42.6, 6.0), (2.5, -8.85, 42.5, 1.6)], titulo='CAMBADOS · RÍA DE AROUSA',
                 textos=[(-9.3, 42.35, 'OCÉANO ATLÁNTICO', 0.3, 40, AZUL)], puntos=[(*CAMBADOS, 'CAMBADOS', 1.0)], zonas=[(-8.88, 42.53, 7, '', 2.2)])),
        V('rotulo', 'Primero fue el tabaco', dur=2.6, p=dict(lineas=['PRIMERO,', ('EL TABACO', YEL)], y=330, size=140, stagger=0.4)),
        V('numero', 'En 1983 llegó su primera detención', dur=3.0, p=dict(n='1983', pie='PRIMERA DETENCIÓN · TABACO', color=YEL)),
        V('etiqueta', 'en la cárcel de Carabanchel', dur=4, p=dict(texto='CÁRCEL DE CARABANCHEL · MADRID')),
        V('etiqueta', 'Según lo que se ha publicado durante años', dur=6, p=dict(texto='SEGÚN SE HA PUBLICADO', color=YEL)),
        V('rotulo', 'Del tabaco a la cocaína', dur=2.6, p=dict(lineas=['TABACO', ('→ COCAÍNA', RED)], y=330, size=150, stagger=0.5)),
        V('mapa3', 'Y con el cambio llegó otra escala', hasta='Esa historia es la que contó',
          p=dict(capa='atlantico', cam=[(0, -30, 34, 60), (3.0, -40, 30, 110)], titulo='LA PUERTA DE EUROPA', titulo_der=True, titulo_y=800,
                 textos=[(-42, 22, 'OCÉANO ATLÁNTICO', 0.3, 52, AZUL)],
                 puntos=[(*CARTAGENA_IND, 'SUDAMÉRICA', 2.0), (-8.8, 42.5, 'GALICIA', 0.6)],
                 rutas=[dict(a=CARTAGENA_IND, b=(-8.9, 42.4), t=r('toneladas de droga', 'Y con el cambio llegó otra escala'), dur=2.8, curva=-0.15)])),
        V('nombre', 'Esa historia es la que contó', dur=4.5, p=dict(nombre='NACHO CARRETERO', cargo='Periodista · autor de «Fariña» (2015)')),
        V('encuesta', 'Y ahora, una pregunta para ti', hasta='Pero antes de llegar a ese aparcamiento',
          p=dict(titulo='SERIES COMO «FARIÑA»…', ops=[('A', 'Ayudan a entender el narcotráfico'), ('B', 'Convierten a los narcos en ídolos')])),
        # CAP 4
        V('capitulo', 'Doce de junio de 1990', dur=2.4, p=dict(num='CAPÍTULO 4', titulo='LA GALICIA DE «FARIÑA»')),
        V('etiqueta', 'El juez Baltasar Garzón', dur=5, p=dict(texto='OPERACIÓN NÉCORA · 12/06/1990 · JUEZ GARZÓN', color=YEL)),
        V('sello', 'habló de decepción', dur=2.2, p=dict(texto='DECEPCIÓN', y=540, color=RED, rot=-4)),
        V('rotulo', 'El mensaje era claro', dur=4.0, p=dict(lineas=['LO QUE PASABA EN LAS RÍAS', ('YA NO SE QUEDABA EN LAS RÍAS', YEL)], y=330, size=90, stagger=1.0)),
        V('numero', 'en 2015, Nacho Carretero', dur=2.6, p=dict(n='2015', pie='SE PUBLICA «FARIÑA»', color=YEL)),
        V('sello', 'el secuestro cautelar del libro', dur=2.4, p=dict(texto='LIBRO SECUESTRADO', y=540, color=RED, rot=-5)),
        V('rotulo', 'el libro voló de las librerías', dur=2.8, p=dict(lineas=['LAS VENTAS', ('SE DISPARAN', YEL)], y=330, size=140, stagger=0.4)),
        V('linea_det', 'Y aquí viene la coincidencia', hasta='Porque, mientras la leyenda',
          p=dict(titulo='FEBRERO DE 2018', stagger=1.6, hitos=[('05/02', 'Sito, detenido en Algeciras'), ('21/02', '«Fariña», secuestrado')])),
        # CAP 5
        V('capitulo', 'Diciembre de 2016', dur=2.4, p=dict(num='CAPÍTULO 5', titulo='EL REY DE LA COCA, EN UN PARKING')),
        V('cita', 'un titular que lo resume todo', dur=5.2, p=dict(lineas=['«DE REY DE LA COCA EN GALICIA', ('A VIGILANTE DE PARKING EN ALGECIRAS»', YEL), 'EL ESPAÑOL · 2016'], y=330, size=72)),
        V('contador', 'unos veinticuatro años en prisión', dur=2.6, p=dict(n=24, sufijo=' AÑOS', pie='EN PRISIÓN · SEGÚN EL ESPAÑOL', size=230, y=230, dur=0.6)),
        V('mapa3', 'Y desde mediados de 2015', dur=6.0,
          p=dict(cam=[(0, -8.0, 42.0, 9), (2.5, -6.0, 39.3, 21)], titulo='~1.000 KM AL SUR', titulo_der=True, titulo_y=470,
                 puntos=[(*CAMBADOS, 'CAMBADOS', 0.4), (*ALGECIRAS, 'ALGECIRAS', 1.6)],
                 rutas=[dict(a=CAMBADOS, b=ALGECIRAS, t=1.0, dur=2.2, curva=0.12, col=YEL)])),
        V('sello', 'régimen de semilibertad', dur=2.2, p=dict(texto='SEMILIBERTAD', y=540, color=YEL, rot=-4)),
        V('rotulo', 'Pero los investigadores', dur=3.0, p=dict(lineas=['PERO LOS INVESTIGADORES', ('NO LO VEÍAN IGUAL', RED)], y=330, size=110, stagger=0.9)),
        V('mapa2', 'Y el cinco de febrero de 2018', hasta='Según la investigación, mientras vivía',
          p=dict(puntos=[(*ALGECIRAS, 'ALGECIRAS'), (-8.4, 42.6, 'GALICIA'), (*MADRID, 'MADRID')], titulo='05/02/2018 · OPERACIÓN MITO',
                 t_titulo=0.2, foco=(-5.5, 39.5), zoom=1.15, cam=2.0, s=62, t_puntos=0.6, stagger=1.2, rutas=[(0, 1), (0, 2)])),
        V('numero', 'condena anterior de dieciséis años', dur=3.2, p=dict(n='16 años y 10 meses', size=170, pie='LA CONDENA QUE CUMPLÍA')),
        V('sello', 'Solo había cambiado de oficina', dur=2.4, p=dict(texto='SOLO CAMBIÓ DE OFICINA', y=540, color=RED, rot=-4)),
        V('contador', 'pasaron más de ocho años', dur=2.6, p=dict(n=8, sufijo=' AÑOS', pie='DE LA DETENCIÓN A LA SENTENCIA', size=230, y=230, dur=0.5)),
        # CAP 6
        V('capitulo', 'Llegados a este punto', dur=2.4, p=dict(num='CAPÍTULO 6', titulo='¿POR QUÉ VUELVEN?')),
        V('lista', 'La primera: en el mundo', hasta='Hay gente que a los setenta',
          p=dict(titulo='TRES CLAVES', items=[('Un nombre que vale mucho', True), ('Un negocio enormemente rentable', True), ('La leyenda', True)],
                 tiempos=[r(x, 'La primera: en el mundo') for x in ['La primera', 'La segunda', 'Y la tercera']])),
        V('rotulo', 'Hay gente que a los setenta', dur=3.4, p=dict(lineas=['PETANCA · PASEO · NIETOS', ('… O TONELADAS DE COCAÍNA', YEL)], y=330, size=96, stagger=1.3)),
        V('sello', 'la jubilación más movida', dur=2.6, p=dict(texto='¿JUBILADO?', y=540, color=YEL, rot=-6)),
        # CAP 7
        V('capitulo', 'Bueno. ¿Y qué va a pasar', dur=2.4, p=dict(num='CAPÍTULO 7', titulo='Y AHORA, ¿QUÉ?')),
        V('lista', 'Lo primero: la jueza', hasta='Y hay otra cosa que conviene recordar',
          p=dict(titulo='LO QUE FALTA', items=[('La jueza de Cambados decide', True), ('El recurso de Mito', True), ('Droga, origen, astillero', True)],
                 tiempos=[r(x, 'Lo primero: la jueza') for x in ['Lo primero', 'Lo segundo', 'Y lo tercero']])),
        V('etiqueta', 'te lo dejo en el comentario fijado', dur=4, p=dict(texto='ACTUALIZACIÓN → COMENTARIO FIJADO', color=YEL)),
        V('rotulo', 'La Operación Mito tardó más de ocho años', dur=3.4, p=dict(lineas=['MITO: 8 AÑOS', ('NÉCORA: 4 AÑOS', YEL)], y=330, size=120, stagger=0.9)),
        # CIERRE
        V('cronologia', 'Recapitulemos', hasta='Insisto una última vez',
          p=dict(items=[('1983', 'primera detención, por tabaco'), ('+20 AÑOS', 'en prisión, en distintos periodos'), ('2016', 'vigilante de parking en Algeciras'),
                        ('17 AÑOS', 'condena de Mito, no firme'), ('06/12/2026', 'detenido de nuevo en un astillero')],
                 tiempos=[t(x, rec) - rec for x in ['Un contrabandista de tabaco', 'Más de veinte años', 'Un vigilante de parking', 'Una condena de diecisiete', 'una nueva detención']])),
        V('etiqueta', 'Insisto una última vez', dur=6, p=dict(texto='PRESUNCIÓN DE INOCENCIA')),
        V('rotulo', 'Y la realidad, simplemente, sigue rodando', dur=3.0, p=dict(lineas=['LA REALIDAD', ('SIGUE RODANDO', YEL)], y=330, size=140, stagger=0.4)),
        V('suscribir', 'Suscríbete, que el próximo caso', dur=4.2),
        V('pantalla_final', 'te dejo aquí la operación', dur=40),
    ]

    # bucles abiertos: «EN LA CALLE» hasta el capítulo 2; «EL PARKING» hasta el capítulo 5
    abre = {'EN LA CALLE': t('Así que ya tienes la respuesta'), 'EL PARKING': t('Diciembre de 2016')}
    for e in ev:
        if e['tipo'] == 'candado':
            on = t(e['en']); e['p']['abre'] = abre[e['p']['texto']] - on; e['dur'] = abre[e['p']['texto']] - on + 4.0
    CAPS = ['HOY', 'LIBRE', 'TABACO', 'FARIÑA', 'PARKING', 'POR QUÉ', 'Y AHORA']
    caps = [e for e in ev if e['tipo'] == 'capitulo']
    for i, c in enumerate(caps):
        ev.append(dict(tipo='progreso', en=c['en'], dur=4.5, p=dict(caps=CAPS, actual=i)))

    musica = [
        ('Tiene setenta y un años', 'gancho'), ('Bienvenido a Código Mafia', 'sintonia'), ('Empecemos por lo que sabemos', 'tension'),
        ('Y una cosa más', 'suave'), ('Veintitrés de septiembre de 2026', 'relato'), ('Es decir: un hombre condenado', 'humor'),
        ('Sito Miñanco nació en Cambados', 'relato'), ('Y aquí está la clave', 'tension'), ('Y ahora, una pregunta para ti', 'suave'),
        ('Doce de junio de 1990', 'tension'), ('¿Y sabes qué pasó?', 'humor'), ('Y aquí viene la coincidencia', 'revelacion'),
        ('Diciembre de 2016', 'relato'), ('Pero los investigadores', 'tension'), ('Es decir: según la Audiencia Nacional', 'humor'),
        ('Llegados a este punto', 'serio'), ('Hay gente que a los setenta', 'humor'), ('Bueno. ¿Y qué va a pasar', 'relato'),
        ('Recapitulemos', 'relato'), ('Pero una cosa está clara', 'gancho_suave'), ('Y si quieres ver cómo empezó todo', 'final'),
    ]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('le ha vuelto a detener'), t('esa sentencia no es firme'), t('Solo había cambiado de oficina')]
    return esc, ev, cues, golpes


H_TIT = 40
