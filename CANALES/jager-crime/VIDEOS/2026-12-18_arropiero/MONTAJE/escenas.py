"""Escenas de «El Arropiero» (HistoriasProhibidas, estilo «El expediente», D-ESTILO-HP).

Hook «48 confesiones · 0 juicios», bucle abierto «¿Por qué nunca hubo juicio?», croquis de España con los lugares
que él señaló (se encienden uno a uno), cifra que baja 48 → 22 → 7–8. Sin detalles sexuales ni del método;
distingue siempre confesado / investigado / probado.
"""
import os, json
import estilo_hp as J

REC = 'RECREACIÓN · IMAGEN GENERADA'
AFINES = {'playa': ['costa', 'noche'], 'costa': ['playa', 'puerto'], 'barcelona': ['costa'], 'ibiza': ['costa', 'casa'], 'casa': ['ibiza'],
          'puerto': ['costa', 'andalucia'], 'andalucia': ['puerto', 'sevilla'], 'sevilla': ['andalucia'], 'viaje': ['carretera', 'tren'],
          'carretera': ['viaje'], 'tren': ['viaje'], 'interrogatorio': ['policia'], 'policia': ['interrogatorio'], 'archivo': ['maquina', 'mapa'],
          'maquina': ['archivo'], 'mapa': ['archivo'], 'prision': ['psiquiatrico'], 'psiquiatrico': ['prision'], 'justicia': ['archivo'],
          'memoria': ['vela'], 'vela': ['memoria'], 'noche': ['callejon', 'costa'], 'callejon': ['noche'], 'reloj': ['archivo'], 'pregunta': ['archivo']}
COMODIN = ['archivo', 'costa', 'noche']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    rv = os.path.join(vid, 'MATERIAL', 'revision.json')
    rv = json.load(open(rv)) if os.path.exists(rv) else {'descartes': [], 'retemas': {}}
    fuera = set(rv['descartes'])
    return [dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None)
            for x in cat if x['id'] not in fuera and not x.get('descartado')]


RITMO = [('Confesó cuarenta y ocho asesinatos', 1.3), ('Para entenderlo, hay que volver', 2.0), ('Si te interesan los casos', 2.2),
         ('Y aquí llegamos a la pregunta', 1.9), ('Manuel Delgado Villegas murió', 2.1)]


def ritmo(esc):
    m = dict(RITMO); act = 1.3
    for e in esc:
        act = m.get(e['en'], act); e.setdefault('plano', act)
    return esc


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, **k)
    esc = ritmo([
        E('Confesó cuarenta y ocho asesinatos', ['archivo', 'noche'], tr='negro'),
        E('Enero de 1971', ['puerto', 'andalucia']),
        E('Se llama Manuel Delgado Villegas', ['archivo']),
        E('Y cuando empieza a hablar', ['interrogatorio']),
        E('Dice que no es la primera', ['costa', 'noche']),
        E('Pero aquí empieza el problema', ['archivo', 'maquina']),
        E('Para entenderlo, hay que volver', ['playa', 'noche'], tr='proyector'),
        E('Si te interesan los casos', ['archivo', 'maquina']),
        E('Manuel Delgado Villegas había nacido', ['sevilla', 'andalucia'], tr='pagina'),
        E('El primer crimen', ['playa', 'costa']),
        E('Tras la detención', ['viaje', 'carretera']),
        E('Y el resultado es este', ['archivo', 'mapa']),
        E('Pero eso no es lo peor', ['ibiza'], tr='proyector'),
        E('Ibiza, verano de 1967', ['ibiza', 'casa']),
        E('Piénsalo un momento', ['prision']),
        E('Esa es la trampa', ['archivo']),
        E('Y aquí llegamos a la pregunta', ['justicia'], tr='negro'),
        E('Los médicos que lo examinaron', ['psiquiatrico']),
        E('Así que uno de los hombres', ['justicia', 'archivo']),
        E('Según algunas crónicas', ['prision', 'reloj']),
        E('Aquí la historia da un giro', ['memoria', 'vela'], tr='proyector'),
        E('Manuel Delgado Villegas murió', ['memoria'], tr='pagina'),
        E('Ordenemos el expediente', ['archivo', 'mapa']),
        E('Te prometí al principio', ['justicia', 'archivo']),
        E('Si conoces a alguien', ['costa']),
        E('Ahora dime tú', ['archivo']),
        E('Te dejo aquí otro expediente', ['noche', 'costa']),
    ])
    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    H, R = J.HUESO, J.LACRE_V
    resolver = t('Te prometí al principio') - t('Pero aquí empieza el problema')
    lugares = [(1.9, 41.25, 'GARRAF · 1964'), (1.43, 38.98, 'IBIZA · 1967'), (-6.23, 36.6, 'EL PUERTO DE STA. MARÍA · 1971')]
    ev = [
        V('hp_palabra', 'Confesó cuarenta y ocho asesinatos', hasta='Enero de 1971', p=dict(lineas=[('48 CONFESIONES', H), ('0 JUICIOS', R)], size=170, stagger=0.6)),
        V('hp_tecleado', 'Enero de 1971', dur=4.6, p=dict(lineas=['ENERO DE 1971', 'EL PUERTO DE SANTA MARÍA · CÁDIZ'])),
        V('hp_etiqueta', 'Se llama Manuel Delgado Villegas', dur=3.8, p=dict(texto='MANUEL DELGADO VILLEGAS · «EL ARROPIERO»')),
        V('hp_cifra', 'Habla de cuarenta y ocho muertes', dur=3.2, p=dict(n=48, pie='MUERTES CONFESADAS')),
        V('hp_margen', 'Pero aquí empieza el problema', hasta='Ahora dime tú', p=dict(texto='¿Por qué nunca hubo juicio?', respuesta='Para la ley, no se le podía juzgar.', resolver=resolver)),
        V('hp_suscribir', 'suscríbete a Historias Prohibidas', dur=3.4),
        V('hp_pestana', 'Manuel Delgado Villegas había nacido', dur=2.0, p=dict(parte='PARTE I', titulo='EL RASTRO')),
        V('hp_croquis', 'Tras la detención', hasta='Y el resultado es este',
          p=dict(modo='espana', titulo='LUGARES QUE SEÑALÓ (SELECCIÓN)', puntos=lugares, dur=4.0,
                 lados={'GARRAF · 1964': 'l', 'IBIZA · 1967': 'r', 'EL PUERTO DE STA. MARÍA · 1971': 'r'})),
        V('hp_consta', 'Y el resultado es este', hasta='Pero eso no es lo peor', p=dict(titulo='EXPEDIENTE · LA CIFRA',
          consta=['Confesadas: 48', 'Investigadas por la policía: unas 20', 'Atribuidas con seguridad: 7 u 8'])),
        V('hp_tecleado', 'Ibiza, verano de 1967', dur=4.2, p=dict(lineas=['IBIZA · VERANO DE 1967', 'MARGARET BOUDRIE · 21 AÑOS'])),
        V('hp_etiqueta', 'Según ha publicado elDiario.es', dur=4.4, p=dict(texto='SEGÚN ELDIARIO.ES: OTRO HOMBRE PASÓ POR LA CÁRCEL')),
        V('hp_pregunta', 'Esa es la trampa', hasta='Y aquí llegamos a la pregunta', p=dict(lineas=['¿TÚ LE', 'HABRÍAS CREÍDO?'], pie='DÉJALO EN LOS COMENTARIOS')),
        V('hp_pestana', 'Y aquí llegamos a la pregunta', dur=2.0, p=dict(parte='PARTE II', titulo='EL JUICIO QUE NO LLEGÓ')),
        V('hp_palabra', 'le diagnosticaron un trastorno mental grave', dur=3.0, p=dict(lineas=[('NO APTO', H), ('PARA SER JUZGADO', R)], size=130)),
        V('hp_palabra', 'No hubo sentencia', dur=2.2, p=dict(lineas=[('0 SENTENCIAS', R)], size=170)),
        V('hp_palabra', 'Nunca hubo, oficialmente, un culpable', dur=2.6, p=dict(lineas=[('NINGÚN CULPABLE', H), ('OFICIAL', R)], size=140)),
        V('hp_pestana', 'Manuel Delgado Villegas murió', dur=2.0, p=dict(parte='PARTE III', titulo='LO QUE QUEDA')),
        V('hp_tecleado', 'Manuel Delgado Villegas murió', off=2.1, dur=4.0, p=dict(lineas=['FEBRERO DE 1998', 'MURIÓ SIN JUICIO'])),
        V('hp_consta', 'Ordenemos el expediente', hasta='Te prometí al principio', p=dict(
            consta=['Detenido en 1971', '48 muertes confesadas', '7 u 8 atribuidas', 'Nunca juzgado (enfermo mental)'],
            no=['Cuántas mató de verdad', 'Cuántas confesiones eran ciertas', 'Qué pasó con otras familias'])),
        V('hp_pregunta', 'Ahora dime tú en los comentarios', hasta='Te dejo aquí otro expediente', p=dict(lineas=['¿DIJO LA VERDAD', 'O EXAGERÓ?'], pie='DÉJALO EN LOS COMENTARIOS')),
        V('hp_final', 'Te dejo aquí otro expediente', dur=20, p=dict(sub='OTRO EXPEDIENTE SIN CERRAR')),
    ]
    golpes = [t('ya no para'), t('No hubo sentencia')]
    cues = [(0, 'gancho'), (t('Para entenderlo, hay que volver'), 'misterio'), (t('Si te interesan los casos'), 'relato'), (t('Pero eso no es lo peor'), 'tension'),
            (t('Esa es la trampa'), 'misterio'), (t('Y aquí llegamos a la pregunta'), 'juicio'), (t('Aquí la historia da un giro'), 'duelo'),
            (t('Ordenemos el expediente'), 'juicio'), (t('Te prometí al principio'), 'revelacion'), (t('Te dejo aquí otro expediente'), 'final')]
    return esc, ev, cues, golpes
