"""Escenas, eventos y música de «La mafia del combustible: Operación Vulchan» (CM-I019), anclados a la locución.

Reglas (D-ESTUDIO-013/014 y encargo de Christian): fondo del pool por temas; ninguna pieza en planos seguidos,
máx. 3 usos, ≥ 90 s entre usos; ningún plano > 2 s (montar.py); logo en «Bienvenido»; sin subtítulos incrustados.
Todo lo de Vulchan y del caso hidrocarburos es presunto: etiquetas legales en pantalla cuando la voz lo dice.
"""
import os, json
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_agua_codigo_mafia.png'))
REC = 'RECREACIÓN · IMAGEN GENERADA'

LLAMADAS = {'iva': 'IVA', 'papeles': 'PAPELES', 'fantasma': 'EMPRESA FANTASMA', 'facturas': 'FACTURAS FALSAS',
            'aval': 'AVAL', 'carrusel': 'CARRUSEL', 'tiovivo': 'TIOVIVO', 'trampa': 'TRAMPA', 'blanqueó': 'BLANQUEO'}
CLAVES = []

TARRAGONA = (1.25, 41.12); MALTA_LL = (3.0, 36.2); BULGARIA_LL = (3.2, 43.4)   # Malta/Bulgaria se dibujan en el borde E del mapa

AFINES = {'gasolinera': ['combustible', 'coche'], 'combustible': ['gasolinera', 'refineria'], 'refineria': ['deposito', 'combustible'],
          'deposito': ['refineria', 'puerto', 'cisterna'], 'cisterna': ['camiones', 'deposito'], 'camiones': ['cisterna', 'carretera'],
          'barco': ['puerto'], 'puerto': ['barco', 'deposito'], 'papeles': ['hacienda', 'oficina'], 'hacienda': ['papeles', 'inspector'],
          'inspector': ['hacienda', 'papeles'], 'oficina': ['fantasma', 'papeles'], 'fantasma': ['oficina'], 'dinero': ['banco', 'lujo'],
          'banco': ['dinero'], 'lujo': ['dinero'], 'policia': ['inspector', 'noche'], 'justicia': ['prision', 'papeles'], 'prision': ['justicia'],
          'europa': ['ciudad'], 'carrusel': ['europa'], 'electronica': ['papeles'], 'tarragona': ['ciudad', 'refineria'],
          'malta': ['europa', 'ciudad'], 'bulgaria': ['europa', 'ciudad'], 'cena': ['bar'], 'bar': ['cena', 'noche'],
          'autobus': ['carretera', 'camiones'], 'coche': ['carretera', 'gasolinera'], 'carretera': ['coche', 'camiones'],
          'hospital': ['ciudad'], 'trato': ['papeles', 'dinero'], 'tique': ['papeles', 'gasolinera'], 'nave': ['oficina', 'camiones']}
COMODIN = ['noche', 'ciudad', 'carretera', 'refineria', 'deposito', 'camiones', 'cisterna', 'gasolinera', 'puerto', 'barco', 'dinero']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    return [dict(id=x['id'], temas=x['temas'], rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None) for x in cat]


RITMO = [('Piensa en la última vez', 1.4), ('Bienvenido a Código Mafia', 1.9), ('Vamos al caso concreto', 1.8),
         ('Y si hay un caso de este tipo', 1.8), ('Así que la pregunta es obvia', 1.9)]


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
        E('Piensa en la última vez', ['gasolinera', 'combustible'], tr='flash'),
        E('De esos noventa euros', ['tique', 'gasolinera', 'dinero']),
        E('Ahora imagina que alguien', ['barco', 'cisterna', 'camiones']),
        E('Uno de diciembre de 2026', ['policia', 'noche']),
        E('Según la investigación, la red se habría quedado', ['dinero', 'refineria']),
        E('Ciento cincuenta y tres millones. Sin pistolas', ['papeles', 'oficina']),
        E('Hoy te explico', ['gasolinera', 'hacienda', 'refineria']),
        E('Bienvenido a Código Mafia', ['noche', 'gasolinera', 'ciudad']),
        # CAP 1
        E('Empecemos por entender', ['gasolinera']),
        E('El IVA es un impuesto curioso', ['hacienda', 'papeles']),
        E('Y ahí está la tentación', ['dinero', 'banco']),
        E('Con el combustible, además', ['refineria', 'cisterna', 'camiones']),
        E('Por eso se habla de la mafia', ['noche', 'refineria']),
        # CAP 2
        E('Te lo explico sin entrar', ['papeles']),
        E('El combustible que llega a España', ['deposito', 'puerto', 'barco']),
        E('Y aquí entran en escena', ['oficina', 'fantasma', 'trato']),
        E('Y cuando Hacienda llama a la puerta', ['fantasma', 'oficina']),
        E('Es como el amigo que en la cena', ['cena', 'bar']),
        E('Y la cosa no acaba ahí', ['papeles', 'electronica']),
        E('El resultado es un combustible', ['gasolinera', 'combustible']),
        # CAP 3 VULCHAN
        E('Vamos al caso concreto', ['policia', 'noche']),
        E('Según la Agencia Tributaria y el Ministerio', ['barco', 'deposito', 'puerto']),
        E('Entre 2021 y 2024', ['dinero']),
        E('Para que te hagas una idea', ['gasolinera', 'coche']),
        E('La investigación la llevó', ['policia', 'inspector', 'europa']),
        E('El uno de diciembre llegó el golpe', ['policia', 'noche']),
        E('entre ellas Tarragona', ['tarragona']),
        E('Y aquí viene la parte que más duele', ['lujo', 'dinero']),
        E('Porque a este tipo de redes', ['dinero', 'banco']),
        E('Además, se investiga si parte', ['lujo', 'banco']),
        E('Y aquí hay que ser claros', ['justicia', 'papeles']),
        # CAP 4
        E('Lo inquietante es que Vulchan', ['refineria', 'noche']),
        E('La propia nota oficial', ['papeles', 'inspector']),
        E('Seiscientos cincuenta y dos millones. Y eso', ['dinero']),
        E('Y no siempre acaba en titulares', ['justicia', 'prision']),
        E('En febrero de 2025', ['hacienda', 'inspector']),
        E('Fíjate en el patrón', ['refineria', 'deposito', 'noche']),
        # CAP 5 CASO HIDROCARBUROS
        E('Y si hay un caso de este tipo', ['justicia', 'ciudad']),
        E('Lo investiga el juez Santiago Pedraz', ['justicia', 'madrid']),
        E('Según la investigación, Aldama', ['papeles', 'dinero']),
        E('Y cómo habría funcionado', ['oficina', 'fantasma', 'papeles']),
        E('En junio de 2026', ['justicia', 'prision']),
        E('Sí, has oído bien', ['policia']),
        E('El juez investiga además', ['banco', 'electronica', 'europa']),
        E('Y la causa sigue viva', ['justicia', 'ciudad']),
        E('Así que aquí tenemos dos versiones', ['justicia', 'papeles']),
        # CAP 6 EUROPA
        E('Y si esto te parece grande', ['europa']),
        E('Hay una versión de este fraude', ['carrusel']),
        E('El caso más grande que ha investigado', ['electronica', 'europa']),
        E('La red habría usado', ['europa', 'ciudad', 'oficina']),
        E('Según Europol, este tipo de fraude', ['europa', 'dinero']),
        E('Cincuenta mil millones. Que se dice pronto', ['hospital', 'carretera', 'autobus']),
        # CAP 7 GRIFO
        E('Así que la pregunta es obvia', ['deposito', 'refineria']),
        E('Porque el sistema estaba pensado', ['deposito', 'cisterna']),
        E('Así que Hacienda copió', ['hacienda', 'papeles', 'banco']),
        E('Es decir: primero pagas', ['bar', 'noche']),
        E('Y por qué el ciento diez', ['banco', 'papeles']),
        E('Para las empresas honradas', ['oficina', 'fantasma']),
        E('Acabará esto con la mafia', ['refineria', 'noche']),
        # CAP 8
        E('Puede que pienses que esto no va contigo', ['gasolinera', 'coche']),
        E('Primero, porque ese dinero es tuyo', ['hospital', 'dinero']),
        E('Segundo, porque este fraude', ['gasolinera']),
        E('Y no solo a las gasolineras', ['camiones', 'autobus', 'cisterna']),
        E('Ojo, y esto es importante', ['gasolinera', 'combustible']),
        E('Y tercero, porque esto nos dice', ['oficina', 'papeles', 'electronica']),
        # CIERRE
        E('Recapitulemos', ['refineria', 'deposito', 'noche'], oscuro=0.45),
        E('La próxima vez que llenes', ['gasolinera', 'tique']),
        E('Ahora te toca a ti', ['gasolinera', 'noche']),
        E('Y si quieres ver hasta dónde', ['dinero', 'lujo', 'noche', 'refineria', 'deposito', 'carretera', 'camiones', 'puerto', 'barco'], oscuro=0.35),
    ]
    esc = ritmo(esc)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    rec = t('Recapitulemos')
    ev = [
        # GANCHO
        V('contador', 'Noventa euros, por ejemplo', dur=2.4, p=dict(n=90, sufijo=' €', pie='UN DEPÓSITO', size=230, y=250, dur=0.6)),
        V('contador', 'unos quince no son gasolina', dur=2.6, p=dict(n=15, sufijo=' €', pie='SON IVA', pie2='ejemplo con IVA del 21 %', size=260, y=220, dur=0.5)),
        V('mapa2', 'Uno de diciembre de 2026', hasta='Según la investigación, la red se habría quedado',
          p=dict(puntos=[(*TARRAGONA, 'TARRAGONA')], externos=[(0, 28, 'BULGARIA'), (0, -38, 'MALTA')], largo=520, titulo='01/12/2026 · 350 AGENTES',
                 t_titulo=0.2, foco=(-1.0, 40.6), zoom=1.5, cam=3.0, s=62, t_puntos=2.0, stagger=2.2)),
        V('numero', 'ciento cincuenta y tres millones de euros de IVA', dur=3.0, p=dict(n='153 M€', pie='DE IVA · SEGÚN LA INVESTIGACIÓN')),
        V('rotulo', 'Sin pistolas, sin lanchas', dur=3.2, p=dict(lineas=['SIN PISTOLAS.', 'SIN LANCHAS.', ('SOLO PAPELES.', YEL)], y=300, size=120, stagger=0.7)),
        V('avance', 'Hoy te explico', hasta='Bienvenido a Código Mafia',
          p=dict(titulo='EN ESTE VÍDEO', items=['El truco del IVA (sin manual)', '153 M€: la Operación Vulchan', 'Un capitán de la Guardia Civil, investigado', 'Cómo Hacienda cierra el grifo'], stagger=0.9)),
        V('candado', 'cerrarle el grifo', t1=None, p=dict(texto='EL GRIFO')),
        V('logo', 'Bienvenido a Código Mafia', dur=2.8, off=-0.15, p=dict(ruta=LOGO)),
        V('suscribir', 'suscríbete, que cada semana', dur=4.2),
        # CAP 1
        V('capitulo', 'Empecemos por entender', dur=2.4, p=dict(num='CAPÍTULO 1', titulo='EL DINERO QUE NO ES DE NADIE')),
        V('flujo', 'Lo pagas tú, pero no se lo das', hasta='Y ahí está la tentación',
          p=dict(titulo='ASÍ DEBERÍA IR EL IVA', nodos=[('TÚ', 'persona'), ('EMPRESA', 'empresa'), ('HACIENDA', 'edificio')],
                 pasos=[(0, 1, 'IVA', t('Se lo das a la empresa') - t('Lo pagas tú, pero no se lo das')),
                        (1, 2, 'IVA', t('tiene que ingresarlo después') - t('Lo pagas tú, pero no se lo das'))])),
        V('sello', 'el dinero desaparece con ella', dur=2.2, p=dict(texto='DESAPARECE', y=540)),
        V('rotulo', 'Por eso se habla de la mafia', dur=2.8, p=dict(lineas=['LA MAFIA', ('DEL COMBUSTIBLE', YEL)], y=330, size=130, stagger=0.35)),
        # CAP 2
        V('capitulo', 'Te lo explico sin entrar', dur=2.4, p=dict(num='CAPÍTULO 2', titulo='EL TRUCO')),
        V('etiqueta', 'porque esto no es un manual', dur=4, p=dict(texto='ESTO NO ES UN MANUAL', color=YEL)),
        V('rotulo', 'llamados depósitos fiscales', dur=2.6, p=dict(lineas=['DEPÓSITO', ('FISCAL', YEL)], y=340, size=140, stagger=0.3)),
        V('flujo', 'Y aquí entran en escena', hasta='Es como el amigo que en la cena',
          p=dict(titulo='EL TRUCO (ESQUEMA, SIN DETALLES)', nodos=[('DEPÓSITO', 'edificio'), ('FANTASMA', 'fantasma'), ('CLIENTE', 'surtidor'), ('HACIENDA', 'edificio')],
                 pasos=[(0, 1, 'LITROS', t('compran el combustible a la salida') - t('Y aquí entran en escena')),
                        (2, 1, 'IVA', t('Lo cobran a sus clientes') - t('Y aquí entran en escena'))],
                 fantasma=(1, t('ya no hay nadie') - t('Y aquí entran en escena')),
                 vacio=(3, t('nunca lo ingresan') - t('Y aquí entran en escena'), '0 €'))),
        V('cita', 'que yo pago la cuenta', dur=2.4, p=dict(lineas=[('«YO PAGO LA CUENTA»', YEL)], y=420)),
        V('sello', 'usaban facturas falsas', dur=2.4, p=dict(texto='FACTURAS FALSAS', y=540, color=RED, rot=-4)),
        # CAP 3
        V('capitulo', 'Vamos al caso concreto', dur=2.4, p=dict(num='CAPÍTULO 3', titulo='OPERACIÓN VULCHAN')),
        V('linea_det', 'Según la Agencia Tributaria y el Ministerio', hasta='Para que te hagas una idea',
          p=dict(titulo='CÓMO HABRÍA FUNCIONADO (SEGÚN LA INVESTIGACIÓN)', stagger=1.1,
                 hitos=[('2021', 'combustible importado'), ('DEPÓSITO', 'un único depósito fiscal'), ('VENTA', 'sociedades intermediarias'), ('IVA', 'sin ingresar'), ('2024', '+153 M€')])),
        V('contador', 'casi diez millones de depósitos', dur=3.0, p=dict(n=10, sufijo=' MILLONES', pie='DE DEPÓSITOS LLENOS', size=200, y=250, dur=0.6)),
        V('etiqueta', 'La investigación la llevó', dur=5, p=dict(texto='UCO · AGENCIA TRIBUTARIA · EUROPOL · EUROJUST', color=YEL)),
        V('mapa2', 'Diecisiete registros en domicilios', hasta='Y aquí viene la parte que más duele',
          p=dict(puntos=[(*TARRAGONA, 'TARRAGONA')], titulo='17 REGISTROS · 7 PROVINCIAS', t_titulo=0.2, foco=TARRAGONA, zoom=2.4, cam=2.2, s=62, t_puntos=1.0)),
        V('contador', 'Diecinueve detenidos', dur=2.6, p=dict(n=19, sufijo=' DETENIDOS', pie='ESPAÑA · BULGARIA · MALTA', size=200, y=250, dur=0.5)),
        V('lista', 'Los investigadores bloquearon', hasta='Porque a este tipo de redes',
          p=dict(titulo='BLOQUEADOS', items=[('22 inmuebles', True), ('294 productos bancarios', True), ('62 vehículos', True)],
                 tiempos=[t(x, t('Los investigadores bloquearon')) - t('Los investigadores bloquearon') for x in ['veintidós inmuebles', 'doscientos noventa y cuatro', 'sesenta y dos vehículos']])),
        V('etiqueta', 'Y aquí hay que ser claros', dur=6, p=dict(texto='SIN JUICIO · PRESUNCIÓN DE INOCENCIA')),
        # CAP 4
        V('capitulo', 'Lo inquietante es que Vulchan', dur=2.4, p=dict(num='CAPÍTULO 4', titulo='NO ES LA PRIMERA VEZ')),
        V('rotulo', 'Bellamy, Aboal, Quíone y Drake', dur=3.0, p=dict(lineas=['BELLAMY · ABOAL', ('QUÍONE · DRAKE', YEL)], y=340, size=110, stagger=0.4)),
        V('numero', 'más de seiscientos cincuenta y dos millones', dur=3.0, p=dict(n='652 M€', pie='FRAUDE DETECTADO EN EL SECTOR · INTERIOR')),
        V('contador', 'condenas de hasta diecinueve años', dur=2.6, p=dict(n=19, sufijo=' AÑOS', pie='OPERACIÓN DRAKE', size=230, y=230, dur=0.5)),
        V('sello', 'Diecinueve años. Por papeles', dur=2.2, p=dict(texto='POR PAPELES', y=540, color=YEL, rot=-5)),
        V('contador', 'ciento ochenta y cuatro millones', dur=2.6, p=dict(n=184, sufijo=' M€', pie='FEBRERO 2025', size=230, y=230, dur=0.6)),
        V('rotulo', 'Cae una red, aparece otra', dur=2.6, p=dict(lineas=['CAE UNA RED.', ('APARECE OTRA.', YEL)], y=340, size=120, stagger=0.4)),
        # CAP 5
        V('capitulo', 'Y si hay un caso de este tipo', dur=2.4, p=dict(num='CAPÍTULO 5', titulo='EL CASO HIDROCARBUROS')),
        V('mapa2', 'Lo investiga el juez Santiago Pedraz', dur=3.2, p=dict(puntos=[(-3.70, 40.42, 'AUDIENCIA NACIONAL')], titulo='MADRID', t_titulo=0.2, foco=(-3.7, 40.42), zoom=1.8, cam=2.0, s=62, t_puntos=0.8)),
        V('nombre', 'el empresario Víctor de Aldama', dur=4, p=dict(nombre='VÍCTOR DE ALDAMA', cargo='Investigado · presunción de inocencia')),
        V('numero', 'más de doscientos millones de euros', dur=3.0, p=dict(n='+200 M€', pie='SEGÚN LA INVESTIGACIÓN')),
        V('etiqueta', 'Presuntos, insisto', dur=4, p=dict(texto='INVESTIGADOS, NO CONDENADOS')),
        V('contador', 'ciento cuarenta y ocho millones', dur=2.6, p=dict(n=148, sufijo=' M€', pie='2018–2021 · PROPUESTA DE JUICIO', size=220, y=240, dur=0.6)),
        V('sello', 'hay un capitán de la Guardia Civil', dur=2.4, p=dict(texto='UN CAPITÁN DE LA GUARDIA CIVIL', y=540, rot=-3)),
        V('nombre', 'Claudio Rivas declaró', dur=4, p=dict(nombre='CLAUDIO RIVAS', cargo='Declaró como investigado · niega irregularidades')),
        V('cita', 'A veces aparece gente muy conocida', dur=2.4, p=dict(lineas=['GENTE MUY CONOCIDA', ('EN LA FOTO', YEL)], y=380, size=110)),
        # CAP 6
        V('capitulo', 'Y si esto te parece grande', dur=2.4, p=dict(num='CAPÍTULO 6', titulo='EL CARRUSEL EUROPEO')),
        V('carrusel', 'Hay una versión de este fraude', hasta='El caso más grande que ha investigado',
          p=dict(titulo='FRAUDE CARRUSEL (ESQUEMA)', paises=['A', 'B', 'C', 'D', 'E', 'F'], ficha='IVA')),
        V('numero', 'dos mil doscientos millones', dur=3.0, p=dict(n='2.200 M€', pie='CASO ADMIRAL · ESTIMACIÓN DE LA FISCALÍA EUROPEA')),
        V('lista', 'La red habría usado', hasta='Según Europol, este tipo',
          p=dict(titulo='CASO ADMIRAL', items=[('~9.000 empresas', True), ('+600 personas', True), ('+30 países', True)],
                 tiempos=[t(x, t('La red habría usado')) - t('La red habría usado') for x in ['nueve mil empresas', 'seiscientas personas', 'treinta países']])),
        V('numero', 'cincuenta mil millones de euros al año', dur=3.2, p=dict(n='50.000 M€', pie='AL AÑO EN LA UE · SEGÚN EUROPOL')),
        # CAP 7
        V('capitulo', 'Así que la pregunta es obvia', dur=2.4, p=dict(num='CAPÍTULO 7', titulo='CÓMO SE CIERRA EL GRIFO')),
        V('etiqueta', 'Desde el uno de febrero de 2026', dur=5, p=dict(texto='DESDE EL 01/02/2026 · ORDEN HAC/1497/2025', color=YEL)),
        V('contador', 'el ciento diez por ciento del impuesto', dur=2.6, p=dict(n=110, sufijo=' %', pie='AVAL MÍNIMO', size=260, y=220, dur=0.6)),
        V('rotulo', 'primero pagas, y luego', dur=2.6, p=dict(lineas=['PRIMERO PAGAS.', ('LUEGO TE LO LLEVAS.', YEL)], y=340, size=110, stagger=0.4)),
        V('sello', 'que desaparecer deje de salir gratis', dur=2.4, p=dict(texto='DESAPARECER YA NO SALE GRATIS', y=540, rot=-3)),
        # CAP 8
        V('capitulo', 'Puede que pienses que esto no va contigo', dur=2.4, p=dict(num='CAPÍTULO 8', titulo='POR QUÉ TE IMPORTA')),
        V('rotulo', 'el honrado parece caro', dur=2.6, p=dict(lineas=['EL HONRADO', ('PARECE CARO', YEL)], y=340, size=120, stagger=0.35)),
        V('cita', 'es el precio imposible', dur=2.6, p=dict(lineas=['NO ES EL PRECIO BAJO:', ('ES EL PRECIO IMPOSIBLE', YEL)], y=360, size=95)),
        V('rotulo', 'A veces lleva una sociedad limitada', dur=3.2, p=dict(lineas=['SOCIEDAD LIMITADA', 'ADMINISTRADOR DE PAJA', ('PROGRAMA DE FACTURAS', YEL)], y=300, size=95, stagger=0.6)),
        # CIERRE
        V('cronologia', 'Recapitulemos', hasta='La próxima vez que llenes',
          p=dict(items=[('153 M€', 'IVA del combustible (presunto)'), ('19', 'detenidos en 3 países'), ('22 · 294 · 62', 'inmuebles, productos bancarios, coches'),
                        ('DRAKE', 'condenas de hasta 19 años'), ('+200 M€', 'caso hidrocarburos (investigado)')],
                 tiempos=[t(x, rec) - rec for x in ['se habría quedado con ciento', 'Diecinueve detenidos en', 'Veintidós inmuebles', 'de Drake al caso', 'hidrocarburos, que demuestran']])),
        V('sello', 'Esos quince euros de IVA son de todos', dur=2.6, p=dict(texto='15 € DE TODOS', y=540, color=YEL, rot=-4)),
        V('encuesta', 'Ahora te toca a ti', hasta='Y si quieres ver hasta dónde',
          p=dict(titulo='¿DÓNDE REPOSTAS?', ops=[('A', 'Siempre en la más barata'), ('B', 'Desconfío si es demasiado bueno')])),
        V('suscribir', 'Suscríbete, que el próximo caso', dur=4.2),
        V('pantalla_final', 'te dejo aquí la historia', dur=40),
    ]

    # bucle abierto: el candado «EL GRIFO» se queda desde el gancho hasta que se resuelve en el capítulo 7
    on = t('cerrarle el grifo'); abre = t('Así que Hacienda copió')
    for e in ev:
        if e['tipo'] == 'candado':
            e.pop('t1', None); e['p']['abre'] = abre - on; e['dur'] = abre - on + 4.0
    # barra de capítulos: aparece 4,5 s con cada capítulo
    CAPS = ['IVA', 'TRUCO', 'VULCHAN', 'HISTORIA', 'HIDROCARBUROS', 'EUROPA', 'GRIFO', 'TÚ']
    caps = [e for e in ev if e['tipo'] == 'capitulo']
    for i, c in enumerate(caps):
        ev.append(dict(tipo='progreso', en=c['en'], dur=4.5, p=dict(caps=CAPS, actual=i)))

    musica = [
        ('Piensa en la última vez', 'gancho'), ('Bienvenido a Código Mafia', 'sintonia'), ('Empecemos por entender', 'relato'),
        ('Es como el amigo que en la cena', 'humor'), ('Y la cosa no acaba ahí', 'tension'), ('Vamos al caso concreto', 'tension'),
        ('Y aquí hay que ser claros', 'suave'), ('Lo inquietante es que Vulchan', 'relato'), ('Y si hay un caso de este tipo', 'tension'),
        ('Sí, has oído bien', 'revelacion'), ('Así que aquí tenemos dos versiones', 'suave'), ('Y si esto te parece grande', 'relato'),
        ('Así que la pregunta es obvia', 'relato'), ('Es decir: primero pagas', 'humor'), ('Puede que pienses que esto no va contigo', 'serio'),
        ('Recapitulemos', 'relato'), ('La próxima vez que llenes', 'gancho_suave'), ('Ahora te toca a ti', 'final'),
    ]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Solo con papeles'), t('Diecinueve años. Por papeles'), t('Sí, has oído bien')]
    return esc, ev, cues, golpes
