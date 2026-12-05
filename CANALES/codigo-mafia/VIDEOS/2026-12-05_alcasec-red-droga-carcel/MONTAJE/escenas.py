"""Escenas, eventos y música del vídeo de Alcasec, anclados a frases del guion."""
from motor import YEL, RED, WHT, GRN

REC = 'RECREACIÓN · IMAGEN GENERADA'
import os, json
LOGO = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../MARCA/marca_agua_codigo_mafia.png'))

LLAMADAS = {'droga': 'DROGA', 'hacker': 'HACKER', 'móvil': 'MÓVIL', 'contenedores': 'CONTENEDORES', 'cocaína': 'COCAÍNA',
            'identidad': 'SUPLANTACIÓN', 'préstamo': 'PRÉSTAMO A TU NOMBRE', 'fortuna': 'UNA FORTUNA', 'sobredosis': 'SOBREDOSIS',
            'folios': 'FOLIOS', 'intranet': 'INTRANET', 'narcotráfico': 'NARCOTRÁFICO', 'dosis': 'DOSIS DESCONOCIDA',
            'leyenda': 'LEYENDA', 'oficina': 'OFICINA', 'fuga': 'RIESGO DE FUGA', 'materia': 'MATERIA PRIMA',
            'datos': 'DATOS', 'visitas': 'VISITAS', 'emprender': 'EMPRENDER', 'falló': 'FALLO DEL SISTEMA'}

CLAVES = ['alcasec', 'droga', 'celda', 'madre', 'novia', 'móvil', 'puerto', 'contenedores', 'datos', 'hacker',
          'borraska', 'wayra', 'estremera', 'intoxicaciones', 'veintiocho', 'noventa', 'dieciocho', 'cárcel']


# Reparto anti-repetición (AP-006): cada imagen G se traduce a un tema y el motor elige del pool
# (clips y fotos de Pixabay en MATERIAL/ + imágenes G), sin repetir en planos seguidos y espaciando usos.
# Familias: cada G abre varios temas afines para que haya material suficiente sin salirse del sentido de la frase.
DIGITAL = ['hacker', 'datos', 'servidores']
TEMA_G = {'G1': ['carcel', 'vigilancia', 'celda'], 'G2': DIGITAL, 'G3': ['celda', 'carcel'], 'G4': ['puerto'],
          'G5': ['celda', 'carcel'], 'G6': DIGITAL, 'G7': DIGITAL + ['vigilancia'], 'G10': ['justicia', 'ciudad'],
          'G11': ['justicia', 'papeles'], 'G12': DIGITAL, 'G13': ['hospital', 'celda'], 'G14': ['papeles', 'celda'],
          'G15': ['movil', 'celda'], 'G16': ['policia', 'ciudad', 'carretera', 'vigilancia'], 'G17': ['puerto', 'vigilancia']}
FIJAS = {'G8', 'G9', 'G18'}        # comparación de la cámara acorazada, carné genérico y chiste de la «oficina»
TEMA_FIJAS = {'G8': DIGITAL, 'G9': ['papeles', 'policia'], 'G18': ['celda', 'movil']}
GANCHO = ['G1', 'px339863', 'pf6571362', 'G14', 'px238392', 'G15']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    p = [dict(id=x['id'], temas=x['temas'], rec=REC if x['tipo'] == 'ia' or x.get('sintetico') else None) for x in cat]
    return p + [dict(id=g, temas=TEMA_G[g][:1], rec=REC) for g in TEMA_G]


# Ritmo (segundos por plano): gancho rápido, revelaciones algo más rápidas, resto ágil.
# Las escenas con 'plano' explícito (mapas, cronologías, chistes) lo conservan.
RITMO = [('Un preso controla', 1.4), ('Bienvenido a Código Mafia', 2.3), ('se registraron veintiocho casos', 1.8),
         ('Según la investigación, en la celda de Alcasec', 2.3), ('Pero todavía falta lo más sorprendente', 1.8),
         ('Recapitulemos', 2.3)]


def ritmo(esc):
    marcas = dict(RITMO); actual = 2.3
    for e in esc:
        actual = marcas.get(e['en'], actual)
        e.setdefault('plano', actual)
    return esc


def a_tema(esc):
    for e in esc:
        imgs = [e['img']] if isinstance(e['img'], str) else list(e['img'])
        if e['en'] == 'Un preso controla':
            e['img'] = GANCHO; continue
        if all(i in FIJAS for i in imgs):
            e['tema'] = TEMA_FIJAS[imgs[0]]; continue
        e['tema'] = list(dict.fromkeys(t for i in imgs if i in TEMA_G for t in TEMA_G[i]))
        e.pop('img'); e.pop('rec', None); e.pop('foco', None)
    return esc


def construir(L):
    t = L.t
    E = lambda en, img, **k: dict(en=en, img=img, **k)
    esc = [
        # --- GANCHO
        E('Un preso controla', ['G1', 'G15', 'G14', 'G1'], mov='in', foco=(0.62, 0.62), rec=REC, plano=0.9, tr='flash'),
        E('Y ese preso es el hacker', 'G6', mov='in2', foco=(0.45, 0.4)),
        E('Cuatro de diciembre de 2026', 'G1', oscuro=0.5, plano=3.4),
        E('La Policía Nacional entra', 'G16', mov='der', rec=REC),
        E('No viene a traer', 'G5', mov='in'),
        E('Viene a detener a uno', 'G3', mov='in2'),
        E('Se llama José Luis', 'G2', oscuro=0.3, plano=3.4),
        E('El chaval que, con dieciocho', 'G6', mov='in'),
        E('El que, según lo publicado', 'G7', mov='in2'),
        E('Llevaba meses en prisión', 'G3', mov='out'),
        E('Y aun así, según la policía', 'G5', mov='in2'),
        E('Ese mismo día detuvieron', 'G16', oscuro=0.55, rec=REC, plano=3.4),
        E('Y según la policía, la droga no era', 'G4', mov='in'),
        E('Algo que afecta a un puerto', 'G17', mov='in2'),
        E('Hoy vas a ver cómo', ['G6', 'G3']),
        E('Bienvenido a Código Mafia', 'G5', mov='in'),
        E('Hoy hay un teclado', 'G2', mov='in2'),
        E('Y una celda', 'G3', mov='in'),
        E('Un aviso rápido', 'G10', oscuro=0.25),
        E('Y si te gustan estas historias', 'G1', mov='izq'),
        E('Y quédate, porque lo del puerto', 'G4', mov='in2'),
        # --- QUIÉN ES
        E('Para entender esta historia', 'G6', oscuro=0.2),
        E('José Luis Huertas es un chaval', ['G2', 'G6']),
        E('Durante un tiempo, su historia', ['G6', 'G2']),
        E('Pero hay una línea muy fina', 'G7'),
        E('Octubre de 2022', 'G7', oscuro=0.35, plano=3.4),
        E('Imagínate lo que significa', 'G6', mov='in2'),
        E('Es como si alguien se colara', 'G8', mov='in'),
        E('Y aquí viene la parte que lo hizo', 'G7', oscuro=0.3, plano=3.4),
        E('Y aquí conviene pararse', 'G2', mov='in'),
        E('Porque con tu nombre', 'G2', oscuro=0.5, plano=3.4),
        E('Y una base de datos con millones', 'G12', mov='in2'),
        E('Ese mismo año, según la prensa', 'G6', oscuro=0.4, plano=3.4),
        E('Y a partir de ahí empezó', 'G16', oscuro=0.5, rec=REC, plano=3.4),
        E('Y hasta una, según la prensa', 'G9', mov='in2', foco=(0.4, 0.5), rec='RECREACIÓN · CARNÉ GENÉRICO'),
        E('Hay gente que suspende', 'G9', mov='izq', rec='RECREACIÓN · CARNÉ GENÉRICO'),
        E('Ahora te pregunto a ti', 'G6', oscuro=0.45, plano=3.4),
        # --- BORRASKA
        E('Pero lo grande todavía', 'G10', mov='in'),
        E('Y según la acusación, detrás', 'G12', mov='in2'),
        E('Y entre los detenidos, junto', 'G11', mov='in'),
        E('Fíjate en la escena', 'G7'),
        E('El hacker que, según la investigación, se había', 'G6', mov='in2'),
        E('Y el exresponsable de la seguridad', 'G11', mov='out'),
        E('Pero no eran los únicos', 'G12', oscuro=0.3),
        E('La jueza María Tardón', 'G10', mov='izq'),
        E('Es decir: la preocupación', 'G12', mov='in2'),
        E('Martínez lo negó todo', ['G11', 'G10']),
        E('Alcasec, en cambio, se quedó dentro', 'G1', mov='in', rec=REC),
        E('Y un apunte, porque se confunde', ['G3', 'G5']),
        E('Y aquí es donde esta historia da', 'G5', mov='in2'),
        E('Y si has llegado hasta aquí', 'G3', mov='in'),
        # --- ESTREMERA
        E('En Estremera empezó a pasar', 'G5', mov='in2'),
        E('se registraron veintiocho casos', 'G13', mov='in'),
        E('Alguien estaba metiendo droga', ['G14', 'G5']),
        E('Folios. Cartas.', 'G14', mov='in2'),
        E('Y no voy a explicar', 'G14', oscuro=0.45),
        E('Según la investigación, en la celda de Alcasec', 'G15', mov='in2', foco=(0.42, 0.72)),
        E('Es como encerrar a un pirómano', 'G15', mov='out'),
        E('Y según la policía, desde esa celda', ['G3', 'G15']),
        E('Cuatro de diciembre de 2026. La Policía Nacional lanza', 'G16', oscuro=0.5, rec=REC, plano=3.4),
        E('Y en la lista hay nombres', 'G16', oscuro=0.6, plano=3.4),
        E('Y aquí hay que ser muy claros', 'G10', oscuro=0.2),
        # --- PUERTO
        E('Pero todavía falta lo más sorprendente', 'G4', mov='in'),
        E('Según la investigación, Alcasec no se habría', 'G4', oscuro=0.4, plano=3.4),
        E('Y algunos medios hablan también', 'G5'),
        E('Insisto', 'G17', mov='in2'),
        E('Un preso, sin salir de su celda', ['G3', 'G4']),
        E('Y para entender por qué eso preocupa', ['G17', 'G4']),
        E('Durante años, para eso necesitaban', ['G5', 'G17']),
        E('Que baste con alguien capaz', 'G2', mov='in2'),
        # --- RECAPITULACIÓN, HUMOR Y CIERRE
        E('Recapitulemos', 'G3', oscuro=0.55, plano=3.4),
        E('Hagamos aquí nuestro pequeño', 'G18', mov='in', plano=3.4),
        E('Pero, fuera de la broma', 'G13', mov='in', plano=3.4),
        E('Y hay otra pregunta', ['G15', 'G3']),
        E('Los teléfonos móviles en las cárceles', ['G15', 'G18']),
        E('Esas son preguntas', ['G5', 'G1']),
        E('Y una última reflexión', ['G6', 'G2']),
        E('Queda un caso judicial', 'G3', mov='in'),
        E('Volvamos al principio', 'G1', mov='out', rec=REC),
        E('Ahora queda lo más importante', 'G10', mov='in'),
        E('Pero una cosa ya está clara', 'G3', mov='in2'),
        E('Si esta historia te ha volado', 'G2', mov='in'),
        E('te dejo aquí la historia', 'G12', oscuro=0.3, plano=3.4),
    ]

    esc = ritmo(a_tema(esc))

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    puerto_on = t('Algo que afecta a un puerto')
    puerto_rev = t('Pero todavía falta lo más sorprendente')
    cro = t('Recapitulemos')
    ev = [
        # GANCHO
        V('rotulo', 'Un preso controla', hasta='Y ese preso', p=dict(lineas=['UN PRESO', ('UNA RED DE DROGA', YEL), 'DESDE LA CELDA'], y=300, stagger=0.75, size=130)),
        V('rotulo', 'el hacker más famoso', dur=2.2, p=dict(lineas=[('EL HACKER', YEL), 'MÁS FAMOSO DE ESPAÑA'], y=360, size=120, stagger=0.3)),
        V('mapa', 'Cuatro de diciembre de 2026', hasta='La Policía Nacional entra', p=dict(puntos=[(-3.1, 40.18, 'ESTREMERA')], titulo='04 / 12 / 2026', t_titulo=0.2, foco=(-3.1, 40.18), zoom=0.6, s=78)),
        V('sello', 'ya está dentro', dur=2.0, p=dict(texto='YA ESTABA DENTRO', y=540)),
        V('terminal', 'Se llama José Luis', hasta='El chaval que', p=dict(lineas=['> buscando interno...', '> nombre: José Luis Huertas', '!> alias: ALCASEC'], cps=40)),
        V('contador', 'con dieciocho años', dur=2.6, p=dict(n=18, sufijo=' AÑOS', size=240, y=300, dur=0.8)),
        V('contador', 'noventa por ciento', dur=3.4, p=dict(n=90, sufijo=' %', pie='DE LOS ESPAÑOLES', pie2='según lo publicado', size=300, y=170)),
        V('sello', 'Llevaba meses en prisión', dur=2.4, off=0.3, p=dict(texto='EN PRISIÓN', y=420, color=RED)),
        V('rotulo', 'Encerrado', dur=2.6, p=dict(lineas=['ENCERRADO.', 'VIGILADO.', ('SIN ORDENADOR.', YEL)], y=330, stagger=0.62, size=120)),
        V('sello', 'dirigía una red', dur=2.4, p=dict(texto='RED DE DROGA', y=540)),
        V('tarjetas', 'Ese mismo día detuvieron', hasta='Y según la policía, la droga no era',
          p=dict(items=[('SU MADRE', 'DETENIDA'), ('SU NOVIA', 'DETENIDA'), ('COLABORADOR TV', 'DETENIDO')],
                 tiempos=[t('a su madre') - t('Ese mismo día detuvieron'), t('a su novia') - t('Ese mismo día detuvieron'), t('a un colaborador') - t('Ese mismo día detuvieron')])),
        V('candado', 'Algo que afecta a un puerto', t1=None, p=dict(abre=puerto_rev - puerto_on + 0.6)),
        V('rotulo', 'miles de contenedores', dur=2.4, p=dict(lineas=[('MILES DE CONTENEDORES', YEL)], y=420, size=110)),
        V('rotulo', 'Te lo cuento en unos minutos', dur=2.0, p=dict(lineas=['TE LO CUENTO', ('EN UNOS MINUTOS', YEL)], y=380, size=100, stagger=0.25)),
        V('logo', 'Bienvenido a Código Mafia', dur=2.8, off=-0.15, p=dict(ruta=LOGO)),
        V('etiqueta', 'Un aviso rápido', hasta='Y si te gustan', p=dict(texto='CAUSA SECRETA · NADIE HA SIDO JUZGADO')),
        V('suscribir', 'suscríbete, que es gratis', dur=4.2),
        # QUIÉN ES
        V('capitulo', 'Para entender esta historia', dur=2.4, p=dict(num='CAPÍTULO 1', titulo='QUIÉN ES ALCASEC')),
        V('etiqueta', 'Octubre de 2022', dur=4, p=dict(texto='OCTUBRE 2022 · SEGÚN LO PUBLICADO', color=YEL)),
        V('cita', 'Y eso qué es', dur=1.5, p=dict(lineas=[('¿Y ESO QUÉ ES?', YEL)], y=440)),
        V('esquema', 'Pues una herramienta del Consejo', hasta='Imagínate lo que significa', p=dict(titulo='PUNTO NEUTRO JUDICIAL', pie='Consejo General del Poder Judicial', intruso=t('Datos que, en teoría') - t('Pues una herramienta del Consejo'))),
        V('sello', 'y encima dejara su firma', dur=2.4, p=dict(texto='FIRMADO: ALCASEC', y=540, color=YEL, rot=-5)),
        V('contador', 'noventa por ciento', desde=t('Y aquí viene la parte que lo hizo'), dur=2.8, p=dict(n=90, sufijo=' %', pie='DE LOS ESPAÑOLES', size=300, y=170)),
        V('cita', 'Nueve de cada diez', dur=1.8, p=dict(lineas=[('9 DE CADA 10', YEL)], y=420, size=150)),
        V('sello', 'también los tuyos', dur=2.2, p=dict(texto='TAMBIÉN LOS TUYOS', y=540)),
        V('iconos', 'Porque con tu nombre', hasta='Y una base de datos con millones', p=dict(stagger=0.5, sello=t('Se compran y se venden') - t('Porque con tu nombre'))),
        V('contador', 'treinta y siete mil', dur=3.4, p=dict(n=37000, pie='CLIENTES', pie2='Holaluz · según la prensa', size=260, y=220)),
        V('linea_det', 'Y a partir de ahí empezó', hasta='Y hasta una, según la prensa',
          p=dict(titulo='UNA RELACIÓN INTENSA CON LA POLICÍA', stagger=0.9,
                 hitos=[('2022', 'Punto Neutro Judicial'), ('+6', 'detenciones (según medios)'), ('CARNÉ', 'hecho por él (según la prensa)'), ('2025', 'Operación Borraska'), ('2026', 'Estremera')])),
        V('sfx', 'Sí, has oído bien', dur=0.5, p=dict(n='scratch')),
        V('sello', 'Un carné hecho por él', dur=2.4, p=dict(texto='HECHO POR ÉL', y=540, color=YEL)),
        V('sellos', 'suspende el examen práctico', dur=3.0, p=dict(items=[('SUSPENSO', 560, 330, -9), ('SUSPENSO', 1360, 520, 7), ('SUSPENSO', 900, 760, -3)], stagger=0.42, size=96)),
        V('sello', 'el examen es opcional', dur=1.6, p=dict(texto='EXAMEN: OPCIONAL', y=540, color=YEL, rot=4)),
        V('encuesta', 'Ahora te pregunto a ti', hasta='Pero lo grande todavía',
          p=dict(titulo='¿TÚ QUÉ OPINAS?', ops=[('A', 'Que trabaje para la policía o el Estado'), ('B', 'Hay líneas sin vuelta atrás')])),
        # BORRASKA
        V('capitulo', 'La operación se llamó Borraska', dur=2.4, p=dict(num='CAPÍTULO 2', titulo='OPERACIÓN BORRASKA')),
        V('etiqueta', 'Y según la acusación, detrás', dur=4, p=dict(texto='AUDIENCIA NACIONAL · MAYO 2025', color=YEL)),
        V('nombre', 'estaba Francisco Martínez', dur=5, p=dict(nombre='FRANCISCO MARTÍNEZ', cargo='Ex número dos de Interior')),
        V('sello', 'En la misma causa', dur=2.2, p=dict(texto='MISMA CAUSA', y=540)),
        V('nombre', 'conocido como Valyrio', dur=3.5, p=dict(nombre='VALYRIO', cargo='Youtuber · detenido en Andorra')),
        V('nombre', 'Adrián Molina', dur=3.5, p=dict(nombre='ADRIÁN MOLINA', cargo='Prisión provisional')),
        V('nombre', 'La jueza María Tardón', dur=4, p=dict(nombre='MARÍA TARDÓN', cargo='Jueza · Audiencia Nacional')),
        V('etiqueta', 'Martínez lo negó todo', dur=5, p=dict(texto='LO NIEGA · PRESUNCIÓN DE INOCENCIA', color=GRN)),
        V('sello', 'se quedó dentro', dur=2.2, p=dict(texto='SE QUEDA DENTRO', y=540)),
        V('cita', 'estar en prisión provisional no', dur=3.0, p=dict(lineas=['PRISIÓN PROVISIONAL', ('≠ CONDENADO', YEL)], y=380, size=110)),
        V('suscribir', 'todavía no estás suscrito', dur=4.2),
        # ESTREMERA
        V('capitulo', 'En Estremera empezó a pasar', dur=2.4, p=dict(num='CAPÍTULO 3', titulo='LO QUE PASABA EN ESTREMERA')),
        V('numero', 'Veintiocho En una prisión', dur=3.0, p=dict(n='28', pie='INTOXICACIONES')),
        V('etiqueta', 'Y no voy a explicar', dur=4, p=dict(texto='ESTO NO ES UN MANUAL', color=YEL)),
        V('rotulo', 'Por si se aburre', dur=1.8, p=dict(lineas=[('POR SI SE ABURRE', YEL)], y=420, size=120)),
        V('gameover', 'jugando al Candy Crush', dur=2.4, p=dict(texto='GAME OVER', pie='no era un juego')),
        V('sello', 'Un móvil En manos', dur=2.2, p=dict(texto='UN MÓVIL', y=430)),
        V('mapa', 'Cuatro de diciembre de 2026. La Policía Nacional lanza', hasta='Y en la lista hay nombres',
          p=dict(puntos=[(-3.7, 40.42, 'MADRID'), (-3.8, 43.46, 'CANTABRIA')], lineas=True, titulo='OPERACIÓN WAYRA', t_titulo=0.6, foco=(-3.7, 40.3), zoom=0.1, s=70, stagger=1.2)),
        V('cita', 'entre cinco y siete detenidos', dur=2.0, p=dict(lineas=[('5 – 7 DETENIDOS', YEL)], y=820, size=90)),
        V('tarjetas', 'Y en la lista hay nombres', hasta='Y aquí hay que ser muy claros',
          p=dict(items=[('SU MADRE', 'DETENIDA'), ('SU NOVIA', 'DETENIDA'), ('ANAS ANDALOUSSI', 'DETENIDO')],
                 tiempos=[t('Su madre', t('Y en la lista')) - t('Y en la lista hay nombres'), t('Su novia', t('Y en la lista')) - t('Y en la lista hay nombres'), t('Y Anas Andaloussi') - t('Y en la lista hay nombres')])),
        V('etiqueta', 'Y aquí hay que ser muy claros', dur=6, p=dict(texto='CAUSA SECRETA · NADIE HA SIDO JUZGADO')),
        # PUERTO
        V('capitulo', 'Pero todavía falta lo más sorprendente', dur=2.6, p=dict(num='CAPÍTULO 4', titulo='EL PUERTO')),
        V('acceso', 'habría hackeado la intranet', dur=5.5, p=dict(titulo='INTRANET · PUERTO ESPAÑOL')),
        V('etiqueta', 'Insisto', dur=4, p=dict(texto='SOSPECHA POLICIAL · CAUSA SECRETA', color=YEL)),
        V('cita', 'miles de contenedores', desde=puerto_rev + 20, dur=2.2, p=dict(lineas=[('MILES DE CONTENEDORES', YEL)], y=420)),
        V('rotulo', 'ya no haga falta comprar', dur=2.6, p=dict(lineas=['SIN COMPRAR', ('A NADIE', YEL)], y=380, size=120, stagger=0.3)),
        # RECAP, HUMOR, CIERRE
        V('cronologia', 'Recapitulemos', hasta='Hagamos aquí nuestro pequeño',
          p=dict(items=[('2022', 'Entra en el Punto Neutro Judicial'), ('+6', 'Detenciones y un carné casero'), ('2025', 'Borraska, junto al ex nº 2 de Interior'), ('2025', 'Prisión provisional en Estremera'), ('2026', 'Red de droga desde la celda (según la policía)')],
                 tiempos=[t(x, cro) - cro for x in ['Un chaval que con dieciocho', 'Que acumula detenciones', 'Que en 2025 cae', 'Que entra en prisión', 'Y que, según la policía']])),
        # «más capas que una cebolla»: sin rótulo, caería encima de la cronología
        V('lista', 'Hay gente que en prisión aprende', hasta='Si existiera un premio',
          p=dict(titulo='EN PRISIÓN SE PUEDE…', items=[('Aprender a leer', True), ('Sacar el graduado', True), ('Taller de carpintería', True), ('Montar otro negocio', False)],
                 tiempos=[t(x, t('Hay gente que en prisión')) - t('Hay gente que en prisión aprende') for x in ['aprende a leer', 'saca el graduado', 'taller de carpintería', 'decide que la cárcel']])),
        V('trofeo', 'Si existiera un premio', dur=3.8, p=dict(lineas=['PREMIO AL EMPRENDEDOR', ('MÁS INOPORTUNO', YEL)])),
        V('numero', 'Veintiocho intoxicaciones', dur=3.2, p=dict(n='28', pie='PERSONAS INTOXICADAS')),
        V('cita', 'Cómo llega un teléfono', dur=3.0, p=dict(lineas=['¿CÓMO LLEGA UN MÓVIL', ('A SU CELDA?', YEL)], y=380, size=110)),
        V('rotulo', 'ya no queda nada de leyenda', dur=2.4, p=dict(lineas=[('SIN LEYENDA', YEL)], y=420, size=130)),
        V('sello', 'volver a meterse en problemas', dur=2.4, p=dict(texto='DETENIDO OTRA VEZ', y=540)),
        V('suscribir', 'suscríbete ahora', dur=4.2),
        V('pantalla_final', 'te dejo aquí la historia', dur=40),
    ]
    for e in ev:
        if e['tipo'] == 'candado':
            e.pop('t1'); e['dur'] = puerto_rev - puerto_on + 3.5

    musica = [
        ('Un preso controla', 'gancho'), ('Bienvenido a Código Mafia', 'sintonia'), ('Hoy no hay capos', 'relato'),
        ('Para entender esta historia', 'relato'), ('Octubre de 2022', 'tension'), ('Ahora te pregunto a ti', 'suave'),
        ('Pero lo grande todavía', 'tension'), ('Y si has llegado hasta aquí', 'relato'), ('En Estremera empezó a pasar', 'carcel'),
        ('Veintiocho En una prisión', 'silencio_corto'), ('En una prisión. Donde', 'carcel'),
        ('Pero todavía falta lo más sorprendente', 'revelacion'), ('Recapitulemos', 'relato'),
        ('Hagamos aquí nuestro pequeño', 'humor'),
        ('Sí, has oído bien', 'humor'), ('Ahora te pregunto a ti', 'suave'),
        ('Es como encerrar a un pirómano', 'humor'), ('Los investigadores le acusan', 'carcel'), ('Pero, fuera de la broma', 'serio'),
        ('Volvamos al principio', 'gancho_suave'), ('Si esta historia te ha volado', 'final'),
    ]
    cues = []
    for en, m in musica:
        try:
            cues.append((t(en), m))
        except KeyError:
            if en == 'En una prisión. Donde':
                cues.append((t('Veintiocho En una prisión') + 0.9, m))
            else:
                raise
    golpes = [t('otro nombre: Alcasec') + 1.0 if False else t('Alcasec', t('otro nombre'))]
    return esc, ev, sorted(cues), golpes
