"""Escenas, eventos y música del vídeo «Los narcos y la Lotería de Navidad», anclados a frases de la locución.

Reglas (D-ESTUDIO-013/014 + encargo de Christian 05/12/2026):
- Todo el fondo sale del pool (MATERIAL/catalogo.json) por temas: ninguna pieza en planos seguidos,
  máximo 3 usos y al menos 90 s entre usos (lo aplica el motor; `montar.py reparto` lo comprueba).
- Ningún plano de más de 2 s (max_plano en montar.py).
- Logo en «Bienvenido a Código Mafia». Sin subtítulos incrustados.
"""
import os, json
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_agua_codigo_mafia.png'))
REC = 'RECREACIÓN · IMAGEN GENERADA'

LLAMADAS = {'efectivo': 'EFECTIVO', 'blanquear': 'BLANQUEAR', 'lavandería': 'LAVANDERÍA', 'coartada': 'COARTADA',
            'huella': 'HUELLA', 'contabilidad': 'CONTABILIDAD', 'testigo': 'TESTIGO', 'propina': 'PROPINA',
            'rastro': 'RASTRO', 'lavadora': 'LAVADORA', 'pastelería': 'PASTELERÍA', 'escuchas': 'ESCUCHAS'}
CLAVES = []

# Mapa (lon, lat)
BANEZA = (-5.90, 42.30); ASTORGA = (-6.06, 42.46); ALGECIRAS = (-5.45, 36.13); GRANADA = (-3.60, 37.18)
BILBAO = (-2.93, 43.26); MALLORCA = (2.90, 39.60); CEUTA = (-5.31, 35.89)


# Si un tema se agota, el motor tira primero de sus afines y después de los comodines, antes de relajar las reglas
AFINES = {'loteria': ['suerte', 'navidad'], 'suerte': ['loteria'], 'navidad': ['celebracion', 'loteria'], 'celebracion': ['navidad'],
          'dinero': ['trato', 'banco', 'lavadora'], 'trato': ['dinero', 'papeles'], 'banco': ['dinero', 'hacienda'],
          'hacienda': ['inspector', 'papeles', 'banco'], 'inspector': ['hacienda', 'papeles'], 'papeles': ['hacienda', 'inspector'],
          'policia': ['aduanas', 'noche'], 'aduanas': ['policia'], 'justicia': ['prision', 'papeles'], 'prision': ['justicia'],
          'pueblo': ['leon', 'ciudad'], 'leon': ['pueblo'], 'chalet': ['construccion'], 'construccion': ['chalet'],
          'ceuta': ['frontera', 'algeciras'], 'frontera': ['ceuta'], 'tunel': ['frontera', 'noche'], 'escuchas': ['movil'],
          'movil': ['escuchas'], 'mallorca': ['ciudad'], 'bilbao': ['ciudad'], 'granada': ['ciudad'], 'algeciras': ['ciudad'],
          'lituania': ['banco', 'ciudad'], 'lavadora': ['dinero'], 'pasteleria': ['ciudad'], 'marihuana': ['policia']}
COMODIN = ['noche', 'ciudad', 'madrid', 'espana']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    return [dict(id=x['id'], temas=x['temas'], rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None) for x in cat]


# Ritmo (s por plano; el máximo absoluto de 2 s lo impone el motor)
RITMO = [('Tres de diciembre de 2026', 1.3), ('Bienvenido a Código Mafia', 1.9), ('Empezamos en el sur', 1.8),
         ('Y ahora, el caso más reciente', 1.7), ('Si lo piensas, el truco', 1.9)]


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
        # --- GANCHO
        E('Tres de diciembre de 2026', ['pueblo', 'leon', 'noche'], tr='flash'),
        E('Más de sesenta agentes', ['policia', 'aduanas', 'noche']),
        E('Buscan marihuana', ['marihuana']),
        E('Pero en uno de los registros', ['policia', 'inspector', 'noche']),
        E('Escondidos en una vivienda', ['loteria']),
        E('Quinientos A dos semanas', ['loteria', 'navidad']),
        E('Y ahora viene lo curioso', ['pueblo', 'leon']),
        E('a este mismo pueblo le tocó', ['celebracion', 'loteria', 'navidad']),
        E('Un año después, la policía', ['policia', 'marihuana']),
        E('Insisto: lo sospechan', ['justicia', 'papeles']),
        E('Pero la sospecha tiene sentido', ['dinero', 'trato']),
        E('Quieren comprar el premio de otro', ['loteria', 'trato']),
        E('Hoy te explico', ['loteria', 'hacienda', 'inspector']),
        E('Bienvenido a Código Mafia', ['navidad', 'noche', 'ciudad', 'madrid']),
        # --- CAP 1
        E('Empecemos por el problema', ['dinero']),
        E('La droga se paga en efectivo', ['dinero']),
        E('No puedes comprarte una casa', ['chalet']),
        E('No puedes ingresar', ['banco']),
        E('Y si un día Hacienda', ['hacienda', 'chalet']),
        E('Así que el narco necesita', ['papeles', 'dinero']),
        E('Eso es blanquear', ['lavadora', 'dinero']),
        E('Hay muchas formas', ['construccion', 'banco', 'papeles']),
        E('Que te toque la lotería', ['loteria']),
        # --- CAP 2
        E('Piénsalo un momento', ['loteria', 'suerte']),
        E('El problema es que la lotería no toca', ['suerte']),
        E('Y aquí entra el truco', ['trato']),
        E('Te lo explico sin entrar', ['trato', 'dinero', 'banco']),
        E('De repente, ese dinero', ['papeles', 'banco']),
        E('El narco pierde dinero', ['lavadora', 'dinero']),
        E('Es como pagar a un desconocido', ['trato', 'noche']),
        E('Visto desde fuera', ['hacienda', 'inspector']),
        # --- CAP 3
        E('Desde el año 2013', ['hacienda']),
        E('Un décimo del Gordo', ['loteria', 'dinero']),
        E('Pero lo importante no es el impuesto', ['inspector', 'hacienda']),
        E('Un premio grande no se cobra', ['banco']),
        E('Es decir: cada premio importante', ['inspector', 'papeles']),
        E('Y ahora ponte en la piel', ['inspector']),
        E('La suerte existe', ['suerte']),
        E('Y eso es exactamente lo que ha pasado', ['justicia']),
        # --- CAP 4
        E('Empezamos en el sur', ['algeciras']),
        E('Una pareja fue condenada', ['construccion', 'dinero']),
        E('En octubre de 2024', ['justicia', 'prision']),
        E('Segundo caso. Granada', ['granada']),
        E('Según la justicia, este agente', ['pasteleria', 'policia']),
        E('Fue condenado. Y en mayo', ['justicia', 'prision']),
        E('Y no es el único agente', ['bilbao', 'noche']),
        E('La Ertzaintza detiene', ['policia', 'noche']),
        E('Y el entonces consejero', ['loteria', 'papeles']),
        E('En 2025, la Audiencia de Bizkaia', ['justicia', 'prision']),
        E('Siguiente caso, y este es el más', ['mallorca']),
        E('Aquí hay que ir con cuidado', ['justicia', 'papeles']),
        E('Los protagonistas son', ['loteria', 'dinero', 'trato']),
        E('Con ese dinero, siempre según', ['chalet']),
        E('La acusación habla también', ['lituania', 'banco']),
        E('Y hay más. En una sentencia de 2019', ['justicia', 'papeles']),
        E('Fíjate en el patrón', ['inspector', 'justicia']),
        # --- CAP 5 CEUTA
        E('Y ahora, el caso más reciente', ['ceuta', 'frontera']),
        E('Veintidós de diciembre de 2025', ['celebracion', 'navidad', 'loteria']),
        E('Pero unos meses después', ['escuchas', 'movil', 'noche']),
        E('La de los narcotúneles', ['tunel', 'frontera', 'ceuta']),
        E('En esas conversaciones', ['escuchas', 'movil']),
        E('Y la UDEF', ['inspector', 'policia']),
        E('Lo que sospechan los investigadores', ['trato', 'dinero']),
        E('La causa está en la Audiencia', ['justicia', 'ceuta']),
        E('Aquí también hay que ser claros', ['ceuta', 'celebracion', 'navidad']),
        # --- CAP 6
        E('Si lo piensas, el truco', ['trato', 'noche']),
        E('Un testigo. Para siempre', ['noche']),
        E('Y si algún día la policía', ['policia', 'inspector']),
        E('Además, el dinero no desaparece', ['dinero']),
        E('Y luego está el detalle', ['suerte', 'loteria']),
        E('Recapitulemos lo que hemos visto', ['justicia', 'papeles', 'inspector'], oscuro=0.45),
        E('Cinco historias distintas', ['inspector', 'noche']),
        # --- CAP 7 LA BAÑEZA
        E('Volvamos al principio. A La Bañeza', ['pueblo', 'leon']),
        E('Lo que sabemos, según la policía', ['marihuana', 'policia']),
        E('Y más de quinientos décimos de Navidad escondidos', ['loteria']),
        E('Lo que no sabemos', ['justicia', 'papeles']),
        E('Y por favor, no confundamos', ['celebracion', 'pueblo', 'navidad']),
        # --- CIERRE
        E('Así que este año, cuando compres', ['navidad', 'loteria']),
        E('Una lavadora que', ['lavadora']),
        E('Porque el dinero sucio', ['dinero', 'noche']),
        E('Ahora te toca a ti', ['pueblo', 'navidad', 'loteria']),
        E('Y si quieres ver qué pasa', ['policia', 'dinero', 'noche'], oscuro=0.35),
    ]
    esc = ritmo(esc)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    bz2 = t('Volvamos al principio. A La Bañeza')
    cro = t('Recapitulemos lo que hemos visto')
    ev = [
        # GANCHO
        V('mapa', 'Tres de diciembre de 2026', hasta='Más de sesenta agentes',
          p=dict(puntos=[(*BANEZA, 'LA BAÑEZA')], titulo='03 / 12 / 2026', t_titulo=0.2, foco=BANEZA, zoom=0.6, s=78)),
        V('contador', 'Más de sesenta agentes', dur=2.4, p=dict(n=60, sufijo=' AGENTES', size=200, y=300, dur=0.7)),
        V('contador', 'mil setecientas plantas', dur=2.2, p=dict(n=1700, sufijo=' PLANTAS', size=170, y=300, dur=0.8)),
        V('contador', 'veinticinco kilos', dur=2.2, p=dict(n=25, sufijo=' KG', pie='LISTOS PARA VENDER', size=220, y=260, dur=0.6)),
        V('etiqueta', 'Pero en uno de los registros', dur=3, p=dict(texto='OPERACIÓN «RONALDO» · LA BAÑEZA (LEÓN)', color=YEL)),
        V('numero', 'más de quinientos décimos', dur=3.0, p=dict(n='500', pie='DÉCIMOS DE NAVIDAD')),
        V('sello', 'A dos semanas del sorteo', dur=2.0, p=dict(texto='A 2 SEMANAS DEL SORTEO', y=540)),
        V('contador', 'Casi cuatrocientos setenta millones', dur=3.2, p=dict(n=470, sufijo=' M€', pie='EL GORDO 2025', pie2='en La Bañeza', size=230, y=230, dur=0.8)),
        V('etiqueta', 'Insisto: lo sospechan', dur=5, p=dict(texto='EN INVESTIGACIÓN · PRESUNCIÓN DE INOCENCIA')),
        V('rotulo', 'Quieren comprar el premio de otro', dur=2.6, p=dict(lineas=['COMPRAR', ('EL PREMIO DE OTRO', YEL)], y=340, size=120, stagger=0.3)),
        V('logo', 'Bienvenido a Código Mafia', dur=2.8, off=-0.15, p=dict(ruta=LOGO)),
        V('suscribir', 'suscríbete, que cada semana', dur=4.2),
        # CAP 1
        V('capitulo', 'Empecemos por el problema', dur=2.4, p=dict(num='CAPÍTULO 1', titulo='DEMASIADO DINERO')),
        V('cita', 'de ahorrar mucho', dur=2.0, p=dict(lineas=[('«DE AHORRAR MUCHO»', YEL)], y=420)),
        V('sello', 'reponedor hace seis años', dur=2.0, p=dict(texto='¿REPONEDOR?', y=540, color=YEL, rot=-6)),
        V('rotulo', 'Eso es blanquear', dur=3.0, p=dict(lineas=['BLANQUEAR:', ('SUCIO → LIMPIO', YEL)], y=340, size=120, stagger=0.4)),
        V('rotulo', 'Que te toque la lotería', dur=2.6, p=dict(lineas=['QUE TE TOQUE', ('LA LOTERÍA', YEL)], y=330, size=130, stagger=0.35)),
        # CAP 2
        V('capitulo', 'Piénsalo un momento', dur=2.4, p=dict(num='CAPÍTULO 2', titulo='EL TRUCO DEL DÉCIMO')),
        V('lista', 'Es legal. Lo paga el Estado', hasta='El problema es que la lotería no toca',
          p=dict(titulo='LA EXCUSA PERFECTA', items=[('Es legal', True), ('Lo paga el Estado', True), ('Queda por escrito', True)],
                 tiempos=[t(x, t('Piénsalo un momento')) - t('Es legal. Lo paga el Estado') for x in ['Es legal', 'Lo paga el Estado', 'Queda por escrito']])),
        V('etiqueta', 'Te lo explico sin entrar', dur=4, p=dict(texto='ESTO NO ES UN MANUAL', color=YEL)),
        V('tarjetas', 'Alguien gana un premio', hasta='De repente, ese dinero',
          p=dict(items=[('GANADOR', 'VENDE'), ('COMPRADOR', 'PAGA'), ('BANCO', 'LIMPIO')],
                 tiempos=[t(x, t('Alguien gana un premio')) - t('Alguien gana un premio') for x in ['Alguien gana un premio', 'Un comprador le ofrece', 'Y el comprador cobra']])),
        V('cita', 'me tocó la lotería', dur=2.2, p=dict(lineas=[('«ME TOCÓ LA LOTERÍA»', YEL)], y=420)),
        V('sello', 'es el precio de la lavandería', dur=2.4, p=dict(texto='PRECIO DE LA LAVANDERÍA', y=540)),
        V('cita', 'Contado así, la verdad, suena regular', dur=2.0, p=dict(lineas=['SUENA', ('REGULAR', YEL)], y=400, size=120)),
        V('sello', 'Agencia Tributaria', dur=2.2, p=dict(texto='AGENCIA TRIBUTARIA', y=540, color=YEL, rot=-4)),
        # CAP 3
        V('capitulo', 'Desde el año 2013', dur=2.4, p=dict(num='CAPÍTULO 3', titulo='LO QUE VE HACIENDA')),
        V('contador', 'veinte por ciento', dur=2.4, p=dict(n=20, sufijo=' %', pie='GRAVAMEN ESPECIAL', size=260, y=220, dur=0.6)),
        V('contador', 'los primeros cuarenta mil euros', dur=2.6, p=dict(n=40000, sufijo=' €', pie='EXENTOS', size=200, y=250, dur=0.8)),
        V('contador', 'Un décimo del Gordo son', dur=2.4, p=dict(n=400000, sufijo=' €', pie='UN DÉCIMO DEL GORDO', size=180, y=250, dur=0.8)),
        V('contador', 'Hacienda se queda setenta y dos mil', dur=2.4, p=dict(n=72000, sufijo=' €', pie='PARA HACIENDA', size=200, y=250, dur=0.6)),
        V('contador', 'El ganador cobra trescientos veintiocho mil', dur=2.6, p=dict(n=328000, sufijo=' €', pie='COBRA EL GANADOR', size=180, y=250, dur=0.7)),
        V('etiqueta', 'Un premio grande no se cobra', dur=4, p=dict(texto='PREMIOS GRANDES: POR BANCO, CON NOMBRE Y DNI', color=YEL)),
        V('sello', 'cada premio importante deja huella', dur=2.2, p=dict(texto='DEJA HUELLA', y=540)),
        V('rotulo', 'Y empieza a parecer contabilidad', dur=2.6, p=dict(lineas=['NO ES SUERTE.', ('ES CONTABILIDAD.', YEL)], y=340, size=110, stagger=0.4)),
        # CAP 4
        V('capitulo', 'Empezamos en el sur', dur=2.4, p=dict(num='CAPÍTULO 4', titulo='LOS CASOS')),
        V('mapa', 'En Algeciras, Cádiz', dur=3.2, p=dict(puntos=[(*ALGECIRAS, 'ALGECIRAS')], titulo='CASO 1', t_titulo=0.2, foco=ALGECIRAS, zoom=0.6, s=78)),
        V('contador', 'casi ciento cinco mil euros', dur=2.6, p=dict(n=105000, sufijo=' €', pie='EN PREMIOS DE LOTERÍA', size=190, y=250, dur=0.7)),
        V('sello', 'tres años y tres meses de prisión', dur=2.4, p=dict(texto='CONDENADOS', y=540, color=RED)),
        V('mapa', 'Segundo caso. Granada', dur=3.0, p=dict(puntos=[(*GRANADA, 'GRANADA')], titulo='CASO 2', t_titulo=0.2, foco=GRANADA, zoom=0.6, s=78)),
        V('contador', 'unos doscientos mil euros', dur=2.6, p=dict(n=200000, sufijo=' €', pie='DOS PREMIOS DECLARADOS', size=190, y=250, dur=0.7)),
        V('sello', 'confirmó su expulsión', dur=2.4, p=dict(texto='EXPULSADO', y=540, color=RED)),
        V('trofeo', 'Un guardia civil, una pastelería', dur=3.2, p=dict(lineas=['GUARDIA CIVIL', ('+ PASTELERÍA + LOTERÍA', YEL)])),
        V('mapa', 'Bilbao, septiembre de 2022', dur=3.0, p=dict(puntos=[(*BILBAO, 'BILBAO')], titulo='SEPT. 2022', t_titulo=0.2, foco=BILBAO, zoom=0.6, s=78)),
        V('contador', 'cincuenta y cuatro kilos de cocaína', dur=2.6, p=dict(n=54, sufijo=' KG', pie='DE COCAÍNA EN SU CASA', size=240, y=230, dur=0.6)),
        V('cita', 'boletos de lotería ya premiados', dur=2.6, p=dict(lineas=['BOLETOS', ('YA PREMIADOS', YEL)], y=380, size=120)),
        V('sello', 'seis años y medio de prisión', dur=2.4, p=dict(texto='6 AÑOS Y MEDIO', y=540, color=RED)),
        V('etiqueta', 'Eso sí, en lo publicado sobre la sentencia', dur=5, p=dict(texto='LA SENTENCIA PUBLICADA NO MENCIONA LA LOTERÍA')),
        V('mapa', 'Siguiente caso, y este es el más', dur=3.0, p=dict(puntos=[(*MALLORCA, 'MALLORCA')], titulo='CASO 4', t_titulo=0.2, foco=MALLORCA, zoom=0.6, s=78)),
        V('etiqueta', 'Aquí hay que ir con cuidado', dur=6, p=dict(texto='ACUSACIÓN DE LA FISCALÍA · PENDIENTE DE JUICIO')),
        V('nombre', 'conocido como El Charly', dur=4, p=dict(nombre='«EL CHARLY» Y «LA TAMARA»', cargo='Según la acusación · pendiente de juicio')),
        V('contador', 'doscientos cincuenta mil euros, con ayuda', dur=2.6, p=dict(n=250000, sufijo=' €', pie='CUPÓN DE LA ONCE', size=190, y=250, dur=0.7)),
        V('etiqueta', 'transferencias a una cuenta en Lituania', dur=3.5, p=dict(texto='15 TRANSFERENCIAS A LITUANIA · SEGÚN LA FISCALÍA', color=YEL)),
        V('contador', 'cinco años de cárcel para cada uno', dur=2.6, p=dict(n=5, sufijo=' AÑOS', pie='PIDE LA FISCALÍA', pie2='para cada uno de los 8 acusados', size=230, y=230, dur=0.5)),
        V('contador', 'ciento ochenta mil euros', dur=2.6, p=dict(n=180000, sufijo=' €', pie='TRIBUNAL SUPREMO · 2019', size=190, y=250, dur=0.7)),
        V('rotulo', 'acabó siendo una prueba más', dur=2.6, p=dict(lineas=['DE COARTADA', ('A PRUEBA', YEL)], y=340, size=130, stagger=0.4)),
        # CAP 5 CEUTA
        V('capitulo', 'Y ahora, el caso más reciente', dur=2.4, p=dict(num='CAPÍTULO 5', titulo='CEUTA')),
        V('suscribir', 'Y el que mejor explica', dur=4.0),
        V('mapa', 'Veintidós de diciembre de 2025', dur=3.0, p=dict(puntos=[(*CEUTA, 'CEUTA')], titulo='22 / 12 / 2025', t_titulo=0.2, foco=CEUTA, zoom=0.6, s=78)),
        V('numero', 'el veinticinco mil cuatrocientos doce', dur=3.2, p=dict(n='25.412', pie='QUINTO PREMIO · 6.000 € POR DÉCIMO')),
        V('etiqueta', 'En las escuchas de una investigación', dur=4.5, p=dict(texto='CAUSA DE LOS NARCOTÚNELES · AUDIENCIA NACIONAL', color=YEL)),
        V('contador', 'se habría pagado a unos seis mil seiscientos', dur=2.6, p=dict(n=6600, sufijo=' €', pie='POR UN DÉCIMO DE 6.000 €', size=210, y=240, dur=0.6)),
        V('sello', 'Seiscientos euros de propina', dur=2.4, p=dict(texto='+600 € DE PROPINA', y=540, color=YEL, rot=-5)),
        V('etiqueta', 'Aquí también hay que ser claros', dur=6, p=dict(texto='CAUSA ABIERTA · NADIE HA SIDO JUZGADO')),
        # CAP 6
        V('capitulo', 'Si lo piensas, el truco', dur=2.4, p=dict(num='CAPÍTULO 6', titulo='UNA MALA IDEA')),
        V('sello', 'Un testigo. Para siempre', dur=2.4, p=dict(texto='UN TESTIGO', y=540)),
        V('cita', 'no le toca ni el reintegro', dur=2.0, p=dict(lineas=['NI EL', ('REINTEGRO', YEL)], y=400, size=130)),
        V('trofeo', 'Si existiera un premio a la suerte', dur=3.8, p=dict(lineas=['PREMIO A LA SUERTE', ('MÁS SOSPECHOSA', YEL)])),
        V('cronologia', 'Recapitulemos lo que hemos visto', hasta='Cinco historias distintas',
          p=dict(items=[('CÁDIZ', 'Algeciras: premios y un hotel'), ('GRANADA', 'Guardia civil y pastelería'), ('BILBAO', 'Ertzaina con 54 kg'),
                        ('MALLORCA', 'Cupón de la ONCE (juicio pendiente)'), ('CEUTA', 'Décimos con propina (en investigación)')],
                 tiempos=[t(x, cro) - cro for x in ['En Algeciras, unos premios', 'En Granada, un guardia', 'En Bilbao, un ertzaina', 'En Mallorca, un cupón', 'Y en Ceuta, décimos']])),
        V('rotulo', 'acabó señalándolo', dur=2.4, p=dict(lineas=['EL PREMIO', ('LO SEÑALÓ', YEL)], y=340, size=130, stagger=0.35)),
        # CAP 7
        V('capitulo', 'Volvamos al principio. A La Bañeza', dur=2.4, p=dict(num='CAPÍTULO 7', titulo='LA BAÑEZA')),
        V('mapa', 'Lo que sabemos, según la policía', hasta='Dos detenidos',
          p=dict(puntos=[(*BANEZA, 'LA BAÑEZA')], titulo='OPERACIÓN RONALDO', t_titulo=0.4, foco=BANEZA, zoom=0.6, s=78)),
        V('numero', 'Y más de quinientos décimos de Navidad escondidos', dur=3.0, p=dict(n='500', pie='DÉCIMOS · ¿PARA QUÉ?')),
        V('etiqueta', 'Lo que no sabemos', dur=6, p=dict(texto='EN INVESTIGACIÓN · PRESUNCIÓN DE INOCENCIA')),
        V('sello', 'no tiene absolutamente nada que ver', dur=2.6, p=dict(texto='SIN NINGUNA RELACIÓN', y=540, color=GRN, rot=-3)),
        # CIERRE
        V('rotulo', 'es una lavadora', dur=2.4, p=dict(lineas=['UNA', ('LAVADORA', YEL)], y=360, size=150, stagger=0.3)),
        V('rotulo', 'Pero siempre deja rastro', dur=2.6, p=dict(lineas=['SIEMPRE', ('DEJA RASTRO', YEL)], y=340, size=140, stagger=0.35)),
        V('encuesta', 'Ahora te toca a ti', hasta='Y si quieres ver qué pasa',
          p=dict(titulo='¿COMPRARÍAS EN LA BAÑEZA?', ops=[('A', 'Sí, la suerte sigue allí'), ('B', 'Ya gastó toda su suerte')])),
        V('suscribir', 'Suscríbete, que el próximo caso', dur=4.2),
        V('pantalla_final', 'te dejo aquí esa historia', dur=40),
    ]

    musica = [
        ('Tres de diciembre de 2026', 'gancho'), ('Bienvenido a Código Mafia', 'sintonia'), ('Empecemos por el problema', 'relato'),
        ('No puedes comprarte una casa', 'humor'), ('Así que el narco necesita', 'relato'), ('Piénsalo un momento', 'relato'),
        ('Es como pagar a un desconocido', 'humor'), ('Visto desde fuera', 'tension'), ('Y ahora ponte en la piel', 'tension'),
        ('Empezamos en el sur', 'relato'), ('Fue condenado. Y en mayo', 'humor'), ('La Ertzaintza detiene', 'tension'),
        ('Siguiente caso, y este es el más', 'relato'), ('Fíjate en el patrón', 'tension'), ('Y ahora, el caso más reciente', 'relato'),
        ('Pero unos meses después', 'revelacion'), ('Aquí también hay que ser claros', 'suave'), ('Si lo piensas, el truco', 'relato'),
        ('Y luego está el detalle', 'humor'), ('Recapitulemos lo que hemos visto', 'relato'), ('Volvamos al principio. A La Bañeza', 'serio'),
        ('Así que este año, cuando compres', 'gancho_suave'), ('Ahora te toca a ti', 'final'),
    ]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Quinientos A dos semanas'), t('Que te toque la lotería'), t('Seiscientos euros de propina')]
    return esc, ev, cues, golpes
