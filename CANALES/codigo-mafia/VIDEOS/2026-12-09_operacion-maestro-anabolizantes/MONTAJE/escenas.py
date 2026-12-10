"""Escenas, eventos y música de «Operación Maestro» (CM-I022), anclados a la locución.

Reglas: D-ESTUDIO-013/014/015/019 y AP-008: gancho con el mejor material, bienvenida en una frase (logo), suscripción tras la
primera respuesta (~2:56), candado «¿ES LEGAL?» abierto hasta el capítulo final (cómo protegerte). Ninguna pieza en planos
seguidos, máx. 3 usos, ≥ 90 s entre usos, ningún plano > 2 s. Sin dosis, sin fabricación. Presunción de inocencia.
"""
import os, json
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_agua_codigo_mafia.png'))
REC = 'RECREACIÓN · IMAGEN GENERADA'
LLAMADAS = {'retatrutida': 'RETATRUTIDA', 'Distafarma': 'DISTAFARMA'}
CLAVES = []

MELILLA = (-2.938, 35.292); MALAGA = (-4.421, 36.721); SEVILLA = (-5.984, 37.389); MALLORCA = (2.65, 39.57); ALBACETE = (-1.856, 38.994)
AZUL = (120, 170, 210); GRIS = (195, 195, 205)

AFINES = {'laboratorio': ['pastillas', 'jeringuilla'], 'pastillas': ['laboratorio', 'farmacia'], 'farmacia': ['pastillas', 'medico'],
          'jeringuilla': ['pastillas', 'laboratorio'], 'gimnasio': ['pastillas'], 'internet': ['movil', 'paquete'], 'movil': ['internet'],
          'paquete': ['almacen', 'internet'], 'almacen': ['paquete'], 'cosmeticos': ['internet', 'paquete'], 'medico': ['corazon', 'farmacia'],
          'corazon': ['medico'], 'bascula': ['gimnasio'], 'melilla': ['puerto', 'mar'], 'sevilla': ['malaga'], 'malaga': ['sevilla'],
          'policia': ['justicia', 'noche'], 'justicia': ['policia', 'papeles'], 'europa': ['policia'], 'dinero': ['internet'],
          'prision': ['justicia'], 'noche': ['policia'], 'puerto': ['mar'], 'periodico': ['papeles'], 'papeles': ['justicia']}
COMODIN = ['pastillas', 'laboratorio', 'internet', 'farmacia', 'gimnasio', 'paquete', 'noche', 'policia', 'medico', 'cosmeticos', 'mar', 'sevilla', 'melilla', 'almacen', 'jeringuilla']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    ok = lambda x: os.path.exists(os.path.join(vid, 'MATERIAL', 'clips' if x['tipo'] == 'clip' else 'fotos', x['id'] + ('' if x['tipo'] == 'clip' else '.jpg')))
    return [dict(id=x['id'], temas=x['temas'], rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None) for x in cat if not x.get('vetado') and ok(x)]


RITMO = [('Un joven muere', 1.25), ('Melilla. Lejos de Málaga', 1.7), ('Pero antes, la pregunta incómoda', 1.9), ('La Agencia Española de Medicamentos y Productos', 1.7)]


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
        E('Un joven muere', ['pastillas', 'noche', 'laboratorio'], tr='flash'),
        E('¿Cómo acaba algo así', ['internet', 'movil', 'paquete']),
        E('A dos de los detenidos', ['policia', 'laboratorio', 'pastillas']),
        E('Y no solo anabolizantes', ['jeringuilla', 'bascula']),
        E('Todo empezó con una tienda online', ['cosmeticos', 'internet']),
        E('Esto es Código Mafia', ['laboratorio', 'noche']),
        # CAP 1
        E('Melilla. Lejos de Málaga', ['melilla', 'puerto']),
        E('Allí, la Policía Judicial', ['cosmeticos', 'internet']),
        E('En principio, no hay nada ilegal', ['cosmeticos', 'paquete']),
        E('Ese hilo les lleva', ['mar', 'malaga']),
        E('Y ahí la operación cambia', ['laboratorio', 'policia']),
        E('La operación se bautizó', ['policia', 'justicia']),
        # CAP 2
        E('¿Pero qué se fabricaba', ['laboratorio']),
        E('Anabolizantes, que son sustancias', ['gimnasio', 'jeringuilla', 'pastillas']),
        E('Y había algo más llamativo', ['jeringuilla', 'bascula']),
        E('La retatrutida es un fármaco', ['bascula', 'farmacia', 'medico']),
        E('En total, más de trescientos', ['pastillas', 'jeringuilla']),
        E('Además de los dos laboratorios', ['almacen', 'paquete']),
        E('Así que ya sabes qué había', ['cosmeticos', 'laboratorio']),
        # CAP 3
        E('Pero antes, la pregunta incómoda', ['gimnasio', 'internet']),
        E('Piensa en quién puede estar', ['gimnasio', 'bascula']),
        E('Y ahí es donde entra internet', ['internet', 'movil']),
        E('La Agencia Española de Medicamentos, junto', ['farmacia', 'europa']),
        E('Y aquí está el problema', ['pastillas', 'laboratorio']),
        E('Y ahora te pregunto a ti', ['movil', 'internet']),
        # CAP 4
        E('Si piensas que esto es algo raro', ['europa', 'policia']),
        E('Cada año, Europol coordina', ['policia', 'pastillas', 'europa']),
        E('España participó', ['policia', 'almacen']),
        E('¿Y qué es lo que más preocupa', ['jeringuilla', 'bascula']),
        E('Y luego está la salud', ['medico', 'corazon']),
        E('Y señalan algo más', ['medico', 'gimnasio']),
        E('Es decir: no hablamos de algo', ['gimnasio']),
        E('Y en este caso, según la Guardia Civil', ['noche', 'justicia']),
        # CAP 5
        E('Hay una parte de esta historia', ['noche', 'justicia']),
        E('No sabemos su nombre', ['noche', 'papeles']),
        E('Pero este dato cambia', ['justicia', 'pastillas']),
        E('Todo esto tiene que demostrarse', ['justicia', 'prision']),
        # CAP 6
        E('Pero ¿cómo se llega', ['melilla', 'malaga', 'sevilla']),
        E('En total, ocho detenidos', ['policia', 'justicia']),
        E('Dos laboratorios clandestinos desmantelados', ['laboratorio', 'almacen']),
        E('Y todo empezó con algo tan', ['cosmeticos', 'internet']),
        E('Ese es un patrón', ['papeles', 'paquete', 'policia']),
        # CAP 7
        E('La Agencia Española de Medicamentos y Productos', ['farmacia']),
        E('Primero: en España', ['farmacia', 'internet']),
        E('Segundo: una farmacia online', ['internet', 'movil', 'farmacia']),
        E('Tercero: según la AEMPS', ['pastillas', 'laboratorio']),
        E('Y cuarto: si ves una web', ['internet', 'movil']),
        E('Es decir: si un producto', ['bascula', 'gimnasio', 'pastillas']),
        # CIERRE
        E('Melilla. Dos laboratorios clandestinos', ['cosmeticos', 'laboratorio', 'noche'], oscuro=0.4),
        E('La próxima vez que veas', ['movil', 'internet', 'pastillas']),
        E('Y si quieres ver otra red', ['noche', 'laboratorio', 'pastillas', 'farmacia', 'internet', 'almacen', 'paquete', 'gimnasio'], oscuro=0.35),
    ]
    esc = ritmo(esc)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    r = lambda ancla, base: t(ancla, t(base)) - t(base)
    ev = [
        # GANCHO
        V('sello', 'Un joven muere', dur=2.0, p=dict(texto='UNA MUERTE', y=540, color=RED, rot=-5)),
        V('rotulo', 'Y ese laboratorio se escondía', dur=2.8, p=dict(lineas=['DETRÁS DE', ('UNA TIENDA DE COSMÉTICOS', YEL)], y=330, size=110, stagger=0.5)),
        V('candado', 'Y al final te enseño', p=dict(texto='¿ES LEGAL?')),
        V('etiqueta', 'A dos de los detenidos', dur=4, p=dict(texto='HOMICIDIO ATRIBUIDO A 2 DETENIDOS · SEGÚN LA GUARDIA CIVIL', color=YEL)),
        V('contador', 'más de trescientos treinta y dos mil', dur=2.4, p=dict(n=332000, sufijo='', pie='COMPRIMIDOS', size=200, y=250, dur=0.8)),
        V('numero', 'unos tres millones de euros', dur=2.0, p=dict(n='3 M€', pie='EN SUSTANCIAS', size=380)),
        V('sello', 'ni siquiera está autorizado', dur=2.2, p=dict(texto='NO AUTORIZADO', y=540, color=RED, rot=-6)),
        V('logo', 'Esto es Código Mafia', dur=2.4, off=-0.1, p=dict(ruta=LOGO)),
        # CAP 1
        V('capitulo', 'Melilla. Lejos de Málaga', dur=2.0, p=dict(num='CAPÍTULO 1', titulo='UNA TIENDA EN MELILLA')),
        V('mapa3', 'Ese hilo les lleva', hasta='Y ahí la operación cambia',
          p=dict(cam=[(0, -3.2, 35.6, 4.5), (2.0, -4.2, 36.4, 4.0)], titulo='DE MELILLA A MÁLAGA',
                 textos=[(-3.5, 35.1, 'MARRUECOS', 0.3, 40, GRIS), (-3.6, 36.1, 'MAR DE ALBORÁN', 0.3, 34, AZUL)],
                 puntos=[(*MELILLA, 'MELILLA', 0.3), (*MALAGA, 'MÁLAGA · LABORATORIO', 1.6)],
                 rutas=[dict(a=MELILLA, b=MALAGA, t=0.8, dur=1.6, curva=-0.2)])),
        V('contador', 'ramificaciones en once provincias', dur=2.4, p=dict(n=11, sufijo=' PROVINCIAS', size=200, y=250, dur=0.5)),
        V('mapa2', 'La operación se bautizó', hasta='¿Pero qué se fabricaba',
          p=dict(puntos=[(*MELILLA, 'MELILLA'), (*MALAGA, 'MÁLAGA'), (*SEVILLA, 'SEVILLA'), (*ALBACETE, 'ALBACETE'), (*MALLORCA, 'MALLORCA')],
                 titulo='OPERACIÓN MAESTRO', t_titulo=0.2, foco=(-2.0, 37.6), zoom=1.1, cam=1.6, s=62, t_puntos=0.8, stagger=0.7, rutas=[(0, 1), (0, 2), (0, 3), (0, 4)])),
        # CAP 2
        V('capitulo', '¿Pero qué se fabricaba', dur=2.0, p=dict(num='CAPÍTULO 2', titulo='QUÉ SALÍA DE LOS LABORATORIOS')),
        V('evidencias', 'Según la Guardia Civil, la organización fabricaba', hasta='Y había algo más llamativo',
          p=dict(titulo='LO QUE FABRICABAN', items=[('ANABOLIZANTES', 'para ganar músculo'), ('DOPANTES', ''), ('HORMONAS', ''),
                                                     ('PÉPTIDOS', ''), ('POTENCIADORES', 'sexuales'), ('CON RECETA', 'medicamentos')],
                 tiempos=[r(x, 'Según la Guardia Civil, la organización fabricaba') for x in ['Anabolizantes', 'Productos dopantes', 'Hormonas', 'Péptidos', 'Potenciadores', 'Y medicamentos']])),
        V('nombre', 'productos etiquetados como retatrutida', dur=4.5, p=dict(nombre='RETATRUTIDA', cargo='Experimental para la obesidad · no autorizada')),
        V('evidencias', 'En total, más de trescientos', hasta='Además de los dos laboratorios',
          p=dict(titulo='INCAUTADO', cols=3, items=[('332.000', 'comprimidos'), ('7,5 L', 'hormona del crecimiento'), ('3 M€', 'valor estimado')],
                 tiempos=[r(x, 'En total, más de trescientos') for x in ['En total', 'Siete litros', 'Y un valor']])),
        V('flujo', 'Además de los dos laboratorios', hasta='Así que ya sabes qué había',
          p=dict(titulo='LA ESTRUCTURA (SEGÚN LA INVESTIGACIÓN)', nodos=[('LABORATORIO', 'edificio'), ('ALMACÉN', 'empresa'), ('COMPRADOR', 'persona')],
                 pasos=[(0, 1, 'PRODUCCIÓN', 1.2), (1, 2, 'ENVÍO', r('almacén', 'Además de los dos laboratorios'))])),
        # CAP 3
        V('capitulo', 'Pero antes, la pregunta incómoda', dur=2.0, p=dict(num='CAPÍTULO 3', titulo='¿QUIÉN COMPRA?')),
        V('lista', 'Piensa en quién puede estar', hasta='Y ahí es donde entra internet',
          p=dict(titulo='QUIÉN LO BUSCA', items=[('Ganar músculo rápido', True), ('Perder peso sin médico', True), ('Saltarse la receta', True)],
                 tiempos=[r(x, 'Piensa en quién puede estar') for x in ['Alguien que quiere ganar', 'Alguien que quiere perder', 'Alguien que no quiere']])),
        V('etiqueta', 'La Agencia Española de Medicamentos, junto', dur=5, p=dict(texto='AEMPS + EMA: SUBE LA VENTA ILEGAL DE ADELGAZANTES ONLINE', color=YEL)),
        V('rotulo', 'no sabes qué lleva dentro', dur=2.6, p=dict(lineas=['NO SABES', ('QUÉ LLEVA DENTRO', RED)], y=330, size=140, stagger=0.4)),
        V('encuesta', 'Y ahora te pregunto a ti', hasta='Si piensas que esto es algo raro',
          p=dict(titulo='¿TE HAN OFRECIDO ALGO ASÍ?', ops=[('A', 'Sí, en redes o anuncios'), ('B', 'Nunca')])),
        # CAP 4
        V('capitulo', 'Si piensas que esto es algo raro', dur=2.0, p=dict(num='CAPÍTULO 4', titulo='NO ES UN CASO AISLADO')),
        V('mapa3', 'Cada año, Europol coordina', hasta='España participó',
          p=dict(capa='atlantico', cam=[(0, -5, 45, 40), (2.5, 2, 47, 30)], titulo='SHIELD · EUROPOL', sub='abril–noviembre 2025', titulo_der=True, titulo_y=800,
                 puntos=[(4.89, 52.37, 'EUROPOL · LA HAYA', 0.6), (-3.70, 40.42, 'ESPAÑA', 1.4)])),
        V('contador', 'tres mil trescientas cincuenta y cuatro', dur=2.4, p=dict(n=3354, sufijo=' DETENIDOS', pie='EN EUROPA · SHIELD', size=190, y=250, dur=0.8)),
        V('numero', 'más de tres millones de pastillas', dur=2.2, p=dict(n='+3 M', pie='PASTILLAS CONFISCADAS', size=380)),
        V('nombre', 'productos falsificados a base de semaglutida', dur=4.5, p=dict(nombre='SEMAGLUTIDA FALSA', cargo='Vendida como «quemador de grasa», según Europol')),
        V('lista', 'Y luego está la salud', hasta='Y señalan algo más',
          p=dict(titulo='LO QUE PREOCUPA A LOS MÉDICOS', items=[('Riesgo cardiovascular en jóvenes', True), ('Arterias que envejecen antes', True), ('Problemas del corazón y trombos', True)],
                 tiempos=[r(x, 'Y luego está la salud') for x in ['a largo plazo', 'arterias', 'problemas en el']])),
        V('etiqueta', 'Y señalan algo más', dur=4, p=dict(texto='SOCIEDAD ESPAÑOLA DE MÉDICOS GENERALES Y DE FAMILIA (SEMG)')),
        # CAP 5
        V('capitulo', 'Hay una parte de esta historia', dur=2.0, p=dict(num='CAPÍTULO 5', titulo='UNA MUERTE')),
        V('ficha', 'Según la Guardia Civil, un joven murió', hasta='Pero este dato cambia',
          p=dict(titulo='LO QUE SE SABE', campos=[('Víctima', 'un joven'), ('Nombre / edad', 'no se han hecho públicos'), ('Producto', 'no se ha dicho'),
                                                  ('Atribución', 'homicidio a 2 detenidos')], sello='SEGÚN LA GUARDIA CIVIL', stagger=1.2)),
        V('etiqueta', 'Todo esto tiene que demostrarse', dur=4, p=dict(texto='PRESUNCIÓN DE INOCENCIA')),
        # CAP 6
        V('capitulo', 'Pero ¿cómo se llega', dur=2.0, p=dict(num='CAPÍTULO 6', titulo='CÓMO CAYERON')),
        V('evidencias', 'En total, ocho detenidos', hasta='Y todo empezó con algo tan',
          p=dict(titulo='OPERACIÓN MAESTRO', items=[('8', 'detenidos'), ('37', 'investigados'), ('11', 'provincias'), ('2', 'laboratorios'), ('2', 'centros logísticos'), ('332.000', 'comprimidos')],
                 tiempos=[r(x, 'En total, ocho detenidos') for x in ['ocho', 'Treinta', 'Actuaciones', 'Dos laboratorios', 'Dos centros', 'Más de']])),
        V('rotulo', 'Caen por un detalle', dur=2.8, p=dict(lineas=['NO CAEN POR UN GOLPE.', ('CAEN POR UN DETALLE.', YEL)], y=330, size=110, stagger=0.6)),
        # CAP 7
        V('capitulo', 'La Agencia Española de Medicamentos y Productos', dur=2.0, p=dict(num='CAPÍTULO 7', titulo='CÓMO PROTEGERTE')),
        V('lista', 'Primero: en España', hasta='Es decir: si un producto',
          p=dict(titulo='SEGÚN LA AEMPS', items=[('Con receta: no se vende online', True), ('Logo común de la UE', True), ('Aparece en Distafarma', True), ('Si dudas, avisa a la AEMPS', True)],
                 tiempos=[r(x, 'Primero: en España') for x in ['Primero', 'Segundo', 'Y tiene que aparecer', 'Y cuarto']])),
        V('rotulo', 'Es decir: si un producto', dur=4.0, p=dict(lineas=['DEMASIADO BUENO,', 'DEMASIADO BARATO…', ('NO ES LO QUE DICE', RED)], y=290, size=110, stagger=0.9)),
        # CIERRE
        V('cronologia', 'Melilla. Dos laboratorios clandestinos', hasta='La próxima vez que veas',
          p=dict(items=[('MELILLA', 'una tienda online de cremas'), ('MÁLAGA · SEVILLA', 'dos laboratorios clandestinos'), ('UNA MUERTE', 'homicidio atribuido a 2 detenidos')],
                 tiempos=[0.0, 0.4, r('Y una muerte', 'Melilla. Dos laboratorios clandestinos')])),
        V('pantalla_final', 'te dejo aquí la mafia del combustible', dur=30),
    ]
    on = t('Y al final te enseño'); abre = t('La Agencia Española de Medicamentos y Productos')
    for e in ev:
        if e['tipo'] == 'candado':
            e['p']['abre'] = abre - on; e['dur'] = abre - on + 4.0
    CAPS = ['MELILLA', 'LABORATORIOS', 'QUIÉN COMPRA', 'EUROPA', 'UNA MUERTE', 'CÓMO CAYERON', 'PROTÉGETE']
    caps = [e for e in ev if e['tipo'] == 'capitulo']
    for i, c in enumerate(caps):
        ev.append(dict(tipo='progreso', en=c['en'], dur=3.0, p=dict(caps=CAPS, actual=i)))

    musica = [
        ('Un joven muere', 'gancho'), ('Esto es Código Mafia', 'sintonia'), ('Melilla. Lejos de Málaga', 'relato'),
        ('Y ahí la operación cambia', 'tension'), ('¿Pero qué se fabricaba', 'relato'), ('Pero antes, la pregunta incómoda', 'relato'),
        ('Y ahora te pregunto a ti', 'suave'), ('Si piensas que esto es algo raro', 'tension'), ('Y luego está la salud', 'serio'),
        ('Hay una parte de esta historia', 'suave'), ('Pero ¿cómo se llega', 'tension'), ('La Agencia Española de Medicamentos y Productos', 'relato'),
        ('Es decir: si un producto', 'humor'), ('Melilla. Dos laboratorios clandestinos', 'relato'), ('Y si quieres ver otra red', 'final'),
    ]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Un joven muere'), t('ni siquiera está autorizado'), t('alguien pagó el precio más alto')]
    return esc, ev, cues, golpes
