"""Escenas, eventos y música de «Los falsos policías del AK-47» (CM-I021), anclados a la locución.

Reglas: D-ESTUDIO-013/014/015/019 y AP-008 (curva de Alcasec): primeros 90 s con el mejor material y planos ≤ 1,4 s,
bienvenida en una frase (logo), suscripción tras la primera respuesta (~3:40), candado con la pregunta de las armas
hasta el final. Ninguna pieza en planos seguidos, máx. 3 usos, ≥ 90 s entre usos, ningún plano > 2 s.
Novedad respecto a Sito: «evidencias» (mesa de pruebas numerada) y mapa3 del Estrecho con la ruta Ceuta → Málaga.
"""
import os, json
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_agua_codigo_mafia.png'))
REC = 'RECREACIÓN · IMAGEN GENERADA'
LLAMADAS = {'vuelco': 'VUELCO', 'disfraz': 'DISFRAZ'}
CLAVES = []

CEUTA = (-5.316, 35.889); ALGECIRAS = (-5.454, 36.131); MALAGA = (-4.421, 36.721); MARBELLA = (-4.883, 36.510)
COIN = (-4.757, 36.659); VELEZ = (-4.100, 36.784); FRIGILIANA = (-3.894, 36.791); LALINEA = (-5.347, 36.168)
AZUL = (120, 170, 210); GRIS = (195, 195, 205)

AFINES = {'policia': ['luces', 'noche', 'chaleco'], 'luces': ['policia', 'noche'], 'chaleco': ['policia', 'luces'], 'radio': ['policia', 'chaleco'],
          'armas': ['noche', 'almacen'], 'ceuta': ['estrecho', 'mar', 'calle'], 'estrecho': ['ferry', 'mar', 'ceuta'], 'ferry': ['estrecho', 'puerto'],
          'malaga': ['marbella', 'pueblo', 'apartamento'], 'marbella': ['malaga', 'autovia'], 'pueblo': ['malaga'], 'autovia': ['noche', 'furgoneta'],
          'furgoneta': ['autovia', 'noche'], 'retrovisor': ['autovia', 'luces'], 'encapuchado': ['calle', 'noche'], 'calle': ['noche', 'encapuchado'],
          'drones': ['noche'], 'almacen': ['fardos', 'noche'], 'fardos': ['almacen', 'hachis'], 'hachis': ['fardos', 'almacen'],
          'laboratorio': ['justicia'], 'apartamento': ['noche', 'malaga'], 'lancha': ['mar', 'noche'], 'detencion': ['policia', 'justicia'],
          'algeciras': ['puerto', 'estrecho'], 'prision': ['justicia', 'detencion'], 'justicia': ['prision', 'papeles'], 'puerto': ['mar', 'algeciras'],
          'mar': ['estrecho', 'lancha'], 'dinero': ['furgoneta'], 'noche': ['calle', 'luces'], 'playa': ['mar'], 'faro': ['mar']}
COMODIN = ['noche', 'policia', 'luces', 'mar', 'calle', 'autovia', 'puerto', 'estrecho']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    ok = lambda x: os.path.exists(os.path.join(vid, 'MATERIAL', 'clips' if x['tipo'] == 'clip' else 'fotos', x['id'] + ('' if x['tipo'] == 'clip' else '.jpg')))
    return [dict(id=x['id'], temas=x['temas'], rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None) for x in cat if not x.get('vetado') and ok(x)]


RITMO = [('Chalecos de policía', 1.25), ('Ceuta. Marzo de 2026', 1.6), ('En el mundo del narcotráfico', 1.9), ('Volvamos a la operación', 1.8)]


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
        # GANCHO (0:00–0:45): el mejor material
        E('Chalecos de policía', ['luces', 'chaleco', 'policia', 'radio'], tr='flash'),
        E('Todo eso aparece en unos registros', ['apartamento', 'malaga', 'noche']),
        E('¿Para qué querría una banda', ['encapuchado', 'calle', 'estrecho']),
        E('Porque todo empezó con un asesinato', ['calle', 'ceuta', 'noche']),
        E('Diez detenidos', ['detencion', 'prision', 'fardos']),
        E('Y según la investigación, esta banda', ['luces', 'furgoneta', 'noche']),
        E('Esto es Código Mafia', ['noche', 'estrecho']),
        # CAP 1 CEUTA
        E('Ceuta. Marzo de 2026', ['ceuta', 'calle', 'encapuchado']),
        E('La víctima tenía treinta años', ['algeciras', 'estrecho']),
        E('Un asesinato así', ['calle', 'noche']),
        E('Porque los investigadores empiezan', ['policia', 'laboratorio']),
        E('La respuesta les llevó a cruzar', ['ferry', 'estrecho', 'mar']),
        E('Ceuta y Algeciras están separadas', ['estrecho', 'ferry']),
        E('Pero antes de llegar a Málaga', ['malaga', 'noche']),
        # CAP 2 VUELCO
        E('En el mundo del narcotráfico', ['fardos', 'almacen', 'noche']),
        E('Un vuelco es, sencillamente', ['fardos', 'dinero']),
        E('¿Y por qué alguien haría', ['policia', 'noche']),
        E('Ese es el negocio', ['armas', 'noche']),
        E('Y aquí es donde entra el disfraz', ['chaleco', 'luces']),
        E('Porque si quieres que alguien pare', ['retrovisor', 'autovia', 'luces']),
        E('No vamos a entrar en detalles', ['autovia', 'furgoneta', 'marbella']),
        E('Así que ya tienes la respuesta', ['chaleco', 'policia']),
        E('Y piensa en lo que eso significa', ['retrovisor', 'luces', 'autovia']),
        E('Ahora queda la otra pregunta', ['armas', 'laboratorio']),
        # CAP 3 ARSENAL
        E('Volvamos a la operación', ['policia', 'apartamento']),
        E('Luego están las armas', ['armas']),
        E('Y hablando de hachís', ['hachis', 'fardos', 'almacen']),
        E('Pero lo más inquietante', ['noche', 'furgoneta']),
        E('Según la investigación, la banda preparaba', ['furgoneta', 'autovia', 'noche']),
        E('Es decir: secuestrar', ['encapuchado', 'noche']),
        E('Y ahora te pregunto a ti', ['armas', 'noche']),
        # CAP 4 CÓMO LOS ENCONTRARON
        E('Ahora, la segunda pregunta', ['policia', 'luces']),
        E('Según la información publicada, los presuntos', ['apartamento', 'malaga']),
        E('Las detenciones se produjeron', ['pueblo', 'malaga', 'detencion']),
        E('En total, diez detenidos', ['detencion', 'policia']),
        E('Nueve de ellos han ingresado', ['prision', 'justicia']),
        E('La lista de delitos', ['justicia', 'prision']),
        E('Pero falta la pregunta', ['laboratorio', 'armas']),
        # CAP 5 ESTRECHO
        E('Ceuta es una ciudad española', ['ceuta', 'estrecho']),
        E('Al otro lado del agua', ['algeciras', 'marbella', 'malaga']),
        E('Es una zona clave', ['estrecho', 'mar', 'lancha']),
        E('Eso convierte a esta franja', ['lancha', 'noche', 'mar']),
        E('Y aquí está lo que más preocupa', ['dinero', 'armas']),
        E('Es un círculo vicioso', ['armas', 'noche']),
        E('Febrero de 2026. La Línea', ['algeciras', 'armas', 'dinero']),
        E('Marzo de 2026. Algeciras', ['armas', 'almacen', 'puerto']),
        E('Y la tendencia viene de lejos', ['armas', 'periodico']),
        E('Así que cuando aparece un AK-47', ['armas', 'malaga']),
        E('Y las bandas de vuelcos son parte', ['drones', 'noche', 'marbella']),
        # CAP 6 UNIFORME
        E('Pero hay algo de este caso', ['chaleco', 'policia']),
        E('Cuando una banda se hace pasar', ['luces', 'retrovisor']),
        E('Y pone en peligro a los agentes', ['policia', 'noche']),
        E('Por eso este tipo de operaciones', ['detencion', 'policia']),
        E('Y ahora sí, la respuesta', ['laboratorio', 'justicia']),
        # CIERRE
        E('Así que ya sabes por qué', ['chaleco', 'luces', 'noche'], oscuro=0.4),
        E('Un asesinato en Ceuta. Un AK-47', ['ceuta', 'armas', 'laboratorio']),
        E('Y si quieres ver cómo la policía', ['noche', 'mar', 'estrecho', 'luces', 'puerto', 'calle', 'autovia', 'faro'], oscuro=0.35),
    ]
    esc = ritmo(esc)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    r = lambda ancla, base: t(ancla, t(base)) - t(base)
    ev = [
        # GANCHO
        V('evidencias', 'Chalecos de policía', hasta='Todo eso aparece en unos registros',
          p=dict(items=[('CHALECOS', ''), ('UNIFORMES', ''), ('LUCES', ''), ('RADIOS', ''), ('AK-47', '')], cols=5,
                 tiempos=[r(x, 'Chalecos de policía') for x in ['Chalecos', 'Uniformes', 'Luces', 'Equipos', 'Y un fusil']])),
        V('rotulo', 'Y ninguno de los que vivían', dur=2.4, p=dict(lineas=['NINGUNO', ('ERA POLICÍA', RED)], y=330, size=150, stagger=0.4)),
        V('mapa3', 'Porque todo empezó con un asesinato', hasta='Diez detenidos',
          p=dict(cam=[(0, -3.7, 40.2, 15), (2.2, -4.9, 36.3, 3.2)], titulo='DE CEUTA A MÁLAGA',
                 textos=[(-5.5, 35.4, 'MARRUECOS', 0.8, 40, GRIS), (-4.4, 37.3, 'ANDALUCÍA', 0.8, 40, GRIS)],
                 puntos=[(*CEUTA, 'CEUTA', 1.6), (*MALAGA, 'MÁLAGA', 2.8)],
                 rutas=[dict(a=CEUTA, b=MALAGA, t=2.2, dur=1.6, curva=0.2)])),
        V('candado', 'Al final del vídeo te cuento', p=dict(texto='¿LAS ARMAS?')),
        V('contador', 'Diez detenidos', dur=1.6, p=dict(n=10, sufijo=' DETENIDOS', size=200, y=250, dur=0.4)),
        V('numero', 'Más de tres mil kilos de hachís', dur=2.0, p=dict(n='+3.000 KG', pie='DE HACHÍS', size=360)),
        V('sello', 'La robaba', dur=2.2, p=dict(texto='LA ROBABA', y=540, color=RED, rot=-6)),
        V('logo', 'Esto es Código Mafia', dur=2.4, off=-0.1, p=dict(ruta=LOGO)),
        # CAP 1
        V('capitulo', 'Ceuta. Marzo de 2026', dur=2.0, p=dict(num='CAPÍTULO 1', titulo='CEUTA, MARZO')),
        V('nombre', 'La víctima tenía treinta años', dur=3.6, p=dict(nombre='VÍCTIMA, 30 AÑOS', cargo='Ceutí con domicilio en Algeciras')),
        V('mapa3', 'Ceuta y Algeciras están separadas', hasta='Pero antes de llegar a Málaga',
          p=dict(cam=[(0, -5.0, 36.3, 3.5), (2.0, -5.4, 36.0, 1.2)], titulo='EL ESTRECHO',
                 puntos=[(*CEUTA, 'CEUTA', 0.6), (*ALGECIRAS, 'ALGECIRAS', 1.4)],
                 rutas=[dict(a=CEUTA, b=ALGECIRAS, t=1.0, dur=1.4, curva=0.15, col=YEL, etiqueta='~1 H DE FERRI')])),
        # CAP 2
        V('capitulo', 'En el mundo del narcotráfico', dur=2.0, p=dict(num='CAPÍTULO 2', titulo='EL VUELCO')),
        V('rotulo', 'Un vuelco es, sencillamente', dur=3.4, p=dict(lineas=['VUELCO =', ('ROBAR DROGA', YEL), 'A OTROS NARCOS'], y=280, size=120, stagger=0.6)),
        V('cita', '¿«Agente, me han robado', dur=3.0, p=dict(lineas=['«AGENTE, ME HAN ROBADO', ('MIS TRES TONELADAS»', YEL)], y=380, size=90)),
        V('etiqueta', 'según las fuentes policiales que citaba', dur=5, p=dict(texto='FUENTES POLICIALES · EL DEBATE, ENERO 2026', color=YEL)),
        V('flujo', 'Y aquí es donde entra el disfraz', hasta='No vamos a entrar en detalles',
          p=dict(titulo='EL VUELCO (ESQUEMA, SIN DETALLES)', nodos=[('BANDA A', 'empresa'), ('CARGA', 'surtidor'), ('FALSA POLICÍA', 'fantasma')],
                 pasos=[(0, 1, 'DROGA', 1.0), (2, 1, 'ALTO', r('pare su coche', 'Y aquí es donde entra el disfraz'))])),
        V('etiqueta', 'esto no es un manual', dur=3.5, p=dict(texto='ESTO NO ES UN MANUAL', color=YEL)),
        V('numero', 'trescientos mil euros', dur=2.6, p=dict(n='300.000 €', pie='CASO ANTERIOR · MARBELLA', size=300)),
        V('sello', 'el uniforme es la llave', dur=2.4, p=dict(texto='LA LLAVE', y=540, color=YEL, rot=-5)),
        # CAP 3
        V('capitulo', 'Volvamos a la operación', dur=2.0, p=dict(num='CAPÍTULO 3', titulo='EL ARSENAL')),
        V('evidencias', 'Chalecos. Uniformes. Luces estroboscópicas', hasta='Un AK-47, para que te hagas',
          p=dict(titulo='LO QUE ENCONTRARON', items=[('CHALECOS', 'y uniformes policiales'), ('LUCES', 'estroboscópicas'), ('RADIOS', 'equipos de transmisión'),
                                                      ('FARDOS FALSOS', 'droga simulada'), ('SUBFUSIL', 'y armas cortas y largas'), ('AK-47', 'fusil de asalto')],
                 tiempos=[r(x, 'Chalecos. Uniformes. Luces estroboscópicas') for x in ['Chalecos', 'Luces', 'Equipos', 'fardos', 'Un subfusil', 'Un fusil']])),
        V('rotulo', 'es un arma de guerra', dur=2.8, p=dict(lineas=['ARMA DE GUERRA', ('DISEÑADA PARA EJÉRCITOS', YEL)], y=330, size=110, stagger=0.5)),
        V('contador', 'Algunas informaciones concretan', dur=2.6, p=dict(n=3170, sufijo=' KG', pie='DE HACHÍS', size=230, y=230, dur=0.8)),
        V('etiqueta', 'Según la investigación, la banda preparaba', dur=6, p=dict(texto='SEGÚN LA INVESTIGACIÓN · PRESUNCIÓN DE INOCENCIA')),
        V('rotulo', 'Es decir: secuestrar', dur=3.0, p=dict(lineas=['SECUESTRAR', ('PARA ROBAR A SU BANDA', RED)], y=330, size=120, stagger=0.5)),
        V('encuesta', 'Y ahora te pregunto a ti', hasta='Ahora, la segunda pregunta',
          p=dict(titulo='ARMAS DE GUERRA EN MANOS DEL NARCO…', ops=[('A', 'La gente no es consciente'), ('B', 'Solo nos enteramos con muertos')])),
        # CAP 4
        V('capitulo', 'Ahora, la segunda pregunta', dur=2.0, p=dict(num='CAPÍTULO 4', titulo='CÓMO LOS ENCONTRARON')),
        V('mapa3', 'Según la información publicada, los presuntos', hasta='En total, diez detenidos',
          p=dict(cam=[(0, -4.6, 36.5, 2.6), (2.5, -4.35, 36.72, 1.3)], titulo='EL ESCONDITE',
                 textos=[(-4.6, 36.35, 'MAR MEDITERRÁNEO', 0.3, 36, AZUL)],
                 puntos=[(*MALAGA, 'MÁLAGA', 0.6), (*COIN, 'COÍN', r('Coín', 'Según la información publicada, los presuntos'), True),
                         (*VELEZ, 'VÉLEZ-MÁLAGA', r('Vélez-Málaga', 'Según la información publicada, los presuntos')),
                         (*FRIGILIANA, 'FRIGILIANA', r('Frigiliana', 'Según la información publicada, los presuntos'))])),
        V('contador', 'En total, diez detenidos', dur=2.2, p=dict(n=10, sufijo=' DETENIDOS', size=220, y=240, dur=0.5)),
        V('contador', 'Nueve de ellos han ingresado', dur=2.2, p=dict(n=9, sufijo=' EN PRISIÓN', size=220, y=240, dur=0.5)),
        V('lista', 'La lista de delitos', hasta='Pero falta la pregunta',
          p=dict(titulo='LO QUE SE LES ATRIBUYE', items=[('Homicidio', True), ('Organización criminal', True), ('Robo con violencia', True),
                                                        ('Detención ilegal', True), ('Tráfico de drogas', True), ('Armas de guerra', True)],
                 tiempos=[r(x, 'La lista de delitos') for x in ['homicidio', 'pertenencia', 'robo con', 'detención', 'tráfico', 'tenencia']])),
        # CAP 5
        V('capitulo', 'Ceuta es una ciudad española', dur=2.0, p=dict(num='CAPÍTULO 5', titulo='EL ESTRECHO')),
        V('mapa3', 'Al otro lado del agua', hasta='Eso convierte a esta franja',
          p=dict(cam=[(0, -5.4, 36.0, 1.4), (3.0, -4.7, 36.3, 3.4)], titulo='14 KM ENTRE DOS CONTINENTES',
                 textos=[(-5.6, 35.55, 'ÁFRICA', 0.5, 44, GRIS), (-5.0, 36.9, 'EUROPA', 0.5, 44, GRIS)],
                 puntos=[(*CEUTA, 'CEUTA', 0.3), (*ALGECIRAS, 'ALGECIRAS', 0.6), (*MARBELLA, 'MARBELLA', r('Marbella', 'Al otro lado del agua')),
                         (*MALAGA, 'MÁLAGA', r('Málaga, la Axarquía', 'Al otro lado del agua'))])),
        V('rotulo', 'Es un círculo vicioso', dur=3.6, p=dict(lineas=['MÁS ROBOS → MÁS VENGANZAS', ('MÁS VENGANZAS → MÁS ARMAS', YEL)], y=330, size=90, stagger=1.0)),
        V('mapa3', 'Febrero de 2026. La Línea', hasta='Diecinueve kalashnikov',
          p=dict(cam=[(0, -5.0, 36.4, 2.6), (2.5, -5.2, 36.3, 1.6)], titulo='2026: ARMAS EN EL ESTRECHO',
                 puntos=[(*LALINEA, 'LA LÍNEA · ODÍN', 0.3), (*ALGECIRAS, 'ALGECIRAS · 19 AK-47', r('Marzo de 2026. Algeciras', 'Febrero de 2026. La Línea'), True),
                         (*MARBELLA, 'MARBELLA · +1.000 KG COCA', r('en Marbella', 'Febrero de 2026. La Línea'))])),
        V('numero', 'Diecinueve kalashnikov', dur=2.6, p=dict(n='19', pie='AK-47 EN UN SOLO ALMACÉN', color=RED, size=440)),
        V('rotulo', 'han pasado de unas pocas', dur=3.2, p=dict(lineas=['ARMAS DE GUERRA INCAUTADAS', ('DE UNAS POCAS A +100 AL AÑO', YEL)], y=330, size=90, stagger=0.8)),
        V('etiqueta', 'Y según la prensa andaluza', dur=4.5, p=dict(texto='«AUMENTO NOTABLE» · GUARDIA CIVIL, SEGÚN LA PRENSA', color=YEL)),
        # CAP 6
        V('capitulo', 'Pero hay algo de este caso', dur=2.0, p=dict(num='CAPÍTULO 6', titulo='EL UNIFORME')),
        V('cita', 'unas luces azules significan', dur=3.0, p=dict(lineas=['¿UNAS LUCES AZULES', ('SIGNIFICAN LO QUE SIGNIFICAN?', YEL)], y=380, size=90)),
        V('ficha', 'Y ahora sí, la respuesta', hasta='Así que ya sabes por qué',
          p=dict(titulo='¿LAS ARMAS DEL CRIMEN?', campos=[('Investigadores', 'podrían estar vinculadas'), ('Confirmación', 'pendiente del laboratorio'),
                                                          ('Juicio', 'sin celebrar')], sello='SIN CONFIRMAR', stagger=1.4)),
        # CIERRE
        V('cronologia', 'Un asesinato en Ceuta. Un AK-47', hasta='Y si quieres ver cómo la policía',
          p=dict(items=[('MARZO', 'asesinato en Ceuta'), ('DICIEMBRE', '10 detenidos en Málaga'), ('?', 'el laboratorio dirá')],
                 tiempos=[0.2, r('Un AK-47', 'Un asesinato en Ceuta. Un AK-47'), r('Y una pregunta', 'Un asesinato en Ceuta. Un AK-47')])),
        V('pantalla_final', 'te dejo aquí el caso', dur=30),
    ]

    # candado: se abre cuando se responde (cap. 6)
    on = t('Al final del vídeo te cuento'); abre = t('Y ahora sí, la respuesta')
    for e in ev:
        if e['tipo'] == 'candado':
            e['p']['abre'] = abre - on; e['dur'] = abre - on + 4.0
    CAPS = ['CEUTA', 'VUELCO', 'ARSENAL', 'ESCONDITE', 'ESTRECHO', 'UNIFORME']
    caps = [e for e in ev if e['tipo'] == 'capitulo']
    for i, c in enumerate(caps):
        ev.append(dict(tipo='progreso', en=c['en'], dur=3.0, p=dict(caps=CAPS, actual=i)))

    musica = [
        ('Chalecos de policía', 'gancho'), ('Esto es Código Mafia', 'sintonia'), ('Ceuta. Marzo de 2026', 'tension'),
        ('En el mundo del narcotráfico', 'relato'), ('¿Y por qué alguien haría', 'humor'), ('Ese es el negocio', 'tension'),
        ('Volvamos a la operación', 'tension'), ('Es decir: secuestrar', 'revelacion'), ('Y ahora te pregunto a ti', 'suave'),
        ('Ahora, la segunda pregunta', 'tension'), ('Ceuta es una ciudad española', 'relato'), ('Febrero de 2026. La Línea', 'tension'),
        ('Pero hay algo de este caso', 'serio'), ('Y ahora sí, la respuesta', 'revelacion'), ('Así que ya sabes por qué', 'relato'),
        ('Y si quieres ver cómo la policía', 'final'),
    ]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Y un fusil de asalto'), t('La robaba'), t('Diecinueve kalashnikov')]
    return esc, ev, cues, golpes
