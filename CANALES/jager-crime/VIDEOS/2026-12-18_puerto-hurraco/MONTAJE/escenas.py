"""Escenas de «Puerto Hurraco» (HistoriasProhibidas, estilo «El expediente», D-ESTILO-HP).

Fondos: material de Pixabay curado por tramos (MATERIAL/catalogo.json), gradación sepia del canal.
Encima: rótulo tecleado, pestañas de archivo, nota en el margen (bucle abierto «¿Quién cargó las escopetas?»,
se resuelve al final), croquis a tinta, hojas «lo que consta / no consta» y recorte recreado (titular real de
Servimedia, 1994). Reglas: D-ESTUDIO-013/014/019, PROTOCOLO_ENGANCHE (hook de negación en 0–2 s).
Nada de caras de particulares, sangre ni imágenes que puedan tomarse por víctimas o autores reales.
"""
import os, json
import estilo_hp as J

REC = 'RECREACIÓN · IMAGEN GENERADA'
AFINES = {'pueblo': ['calle', 'atardecer', 'casa'], 'calle': ['pueblo', 'callejon'], 'callejon': ['calle', 'noche'], 'atardecer': ['campo', 'pueblo'],
          'campo': ['tierra', 'dehesa', 'atardecer'], 'tierra': ['campo', 'linde'], 'linde': ['tierra'], 'dehesa': ['campo'],
          'escopeta': ['noche'], 'noche': ['sierra', 'callejon'], 'sierra': ['noche', 'busqueda'], 'busqueda': ['sierra', 'linterna'],
          'linterna': ['busqueda'], 'fuego': ['incendio', 'humo'], 'incendio': ['fuego', 'ruinas'], 'humo': ['fuego'], 'ruinas': ['casa', 'incendio'],
          'vela': ['memoria'], 'memoria': ['vela', 'cementerio', 'archivo'], 'cementerio': ['memoria'], 'cuchillo': ['noche'],
          'justicia': ['documentos'], 'documentos': ['archivo', 'justicia'], 'archivo': ['documentos', 'maquina'], 'maquina': ['archivo'],
          'prision': ['justicia'], 'psiquiatrico': ['prision'], 'carretera': ['campo', 'noche'], 'television': ['prensa'],
          'prensa': ['periodico', 'television'], 'periodico': ['prensa', 'archivo'], 'reloj': ['archivo'], 'casa': ['puerta', 'pueblo'],
          'puerta': ['casa'], 'policia': ['carretera', 'noche'], 'amanecer': ['niebla', 'campo'], 'niebla': ['amanecer'], 'manos': ['memoria']}
COMODIN = ['archivo', 'pueblo', 'campo']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    rv = os.path.join(vid, 'MATERIAL', 'revision.json')
    rv = json.load(open(rv)) if os.path.exists(rv) else {'descartes': [], 'retemas': {}}
    fuera = set(rv['descartes'])
    return [dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None)
            for x in cat if x['id'] not in fuera and not x.get('descartado')]


RITMO = [('Nos vamos de caza', 1.3), ('Pero para entender cómo', 2.0), ('Si estas historias', 2.2), ('Y ahora llega el hecho', 1.8),
         ('Volvemos a la noche', 2.0), ('Y ahora, lo que te prometí', 1.8), ('Emilio Izquierdo muere', 2.2), ('Al principio te pregunté', 1.8)]


def ritmo(esc):
    m = dict(RITMO); act = 1.3
    for e in esc:
        act = m.get(e['en'], act); e.setdefault('plano', act)
    return esc


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, **k)
    esc = ritmo([
        # BLOQUE 1 · aquella tarde
        E('Nos vamos de caza', ['escopeta', 'callejon'], tr='negro'),
        E('Domingo, 26 de agosto', ['pueblo', 'atardecer']),
        E('Y entonces, de un callejón', ['callejon', 'escopeta']),
        E('En pocos minutos', ['noche', 'vela']),
        E('Los dos hombres no eran forasteros', ['pueblo', 'calle']),
        E('Empezó treinta años antes', ['tierra', 'incendio']),
        E('Durante tres décadas', ['television', 'periodico']),
        E('Al final de este expediente', ['justicia', 'archivo']),
        E('Volvamos a la plaza', ['pueblo', 'calle']),
        E('Esa tarde, según contarían', ['carretera', 'campo']),
        E('Ya sabes que no era verdad', ['escopeta']),
        E('Disparan contra quienes', ['callejon', 'noche']),
        E('Uno de los heridos', ['memoria', 'manos']),
        E('Cuando llega una patrulla', ['policia', 'noche']),
        E('En Puerto Hurraco se quedan', ['vela', 'memoria']),
        E('Pero para entender cómo', ['archivo', 'documentos'], tr='proyector'),
        # BLOQUE 2 · la tierra y el fuego
        E('Si estas historias', ['archivo', 'maquina']),
        E('Puerto Hurraco, años cincuenta', ['campo', 'tierra'], tr='pagina'),
        E('Según las crónicas del caso', ['tierra', 'linde']),
        E('Hay quien añade algo más', ['archivo', 'memoria']),
        E('Lo que sí consta', ['cuchillo', 'prision']),
        E('Así que guarda este dato', ['archivo']),
        E('Y a partir de ahí', ['pueblo']),
        E('Ahora quiero que imagines', ['pueblo', 'calle', 'puerta']),
        E('Y ahora llega el hecho', ['fuego', 'humo'], tr='negro'),
        E('18 de octubre de 1984', ['incendio', 'fuego']),
        E('La investigación se cierra', ['ruinas', 'incendio']),
        E('En aquella casa vivían', ['casa', 'puerta']),
        E('Pero no se fueron del todo', ['carretera', 'campo']),
        E('Años después, Jerónimo', ['cuchillo', 'noche']),
        E('Y ahora te pregunto a ti', ['archivo']),
        # BLOQUE 3 · la sierra y la sentencia
        E('Volvemos a la noche', ['sierra', 'noche'], tr='negro'),
        E('Y a la mañana siguiente', ['amanecer', 'niebla']),
        E('Fíjate en ese detalle', ['policia', 'carretera']),
        E('Y aquí la historia da un giro', ['television'], tr='proyector'),
        E('En 1990, España estrena', ['television', 'prensa']),
        E('La respuesta que se dio', ['pueblo', 'ruinas']),
        E('La versión que recorrió', ['periodico', 'prensa']),
        E('Guarda esa frase', ['justicia']),
        E('Enero de 1994', ['justicia'], tr='pagina'),
        E('La defensa intenta demostrar', ['justicia', 'documentos']),
        E('Las condenas suman', ['prision']),
        E('Y ahora, lo que te prometí', ['archivo']),
        E('La sentencia condena', ['justicia', 'prision']),
        E('Acabaron internadas', ['psiquiatrico']),
        E('Es decir: la historia', ['periodico', 'television']),
        E('Influyeron en sus hermanos', ['casa', 'memoria']),
        E('Si conoces a alguien', ['archivo']),
        E('Pero el expediente aún guarda', ['vela'], tr='proyector'),
        # BLOQUE 4 · lo que queda
        E('Emilio Izquierdo muere', ['prision'], tr='negro'),
        E('Antonio se queda solo', ['prision', 'reloj']),
        E('Con él se cierra', ['cementerio']),
        E('Porque en la aldea se quedaron', ['pueblo', 'memoria']),
        E('Durante años, el nombre', ['television', 'pueblo']),
        E('Ordenemos el expediente', ['archivo', 'documentos'], tr='pagina'),
        E('Al principio te pregunté', ['escopeta', 'archivo']),
        E('Y quizá eso es lo más', ['pueblo', 'atardecer']),
        E('Ahora dime tú', ['archivo']),
        E('El próximo expediente', ['carretera', 'sierra']),
    ])

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    H, R = J.HUESO, J.LACRE_V
    resolver = t('Al principio te pregunté') - t('Al final de este expediente')
    ev = [
        # ---------------- GANCHO
        V('hp_palabra', 'Nos vamos de caza', hasta='Domingo, 26 de agosto', p=dict(lineas=[('NO IBAN', H), ('DE CAZA', R)], size=210, stagger=0.35)),
        V('hp_tecleado', 'Domingo, 26 de agosto', dur=5.5, p=dict(lineas=['26 DE AGOSTO DE 1990', 'PUERTO HURRACO · BADAJOZ', 'AL ATARDECER'])),
        V('hp_cifra', 'En pocos minutos', dur=3.4, p=dict(n=9, pie='MUERTOS · 12 HERIDOS')),
        V('hp_palabra', 'Empezó treinta años antes', dur=3.2, p=dict(lineas=[('LA TIERRA · EL CUCHILLO', H), ('EL FUEGO', R)], size=120, stagger=0.5)),
        V('hp_margen', 'Al final de este expediente', hasta='Ahora dime tú', p=dict(texto='¿Quién cargó las escopetas?', respuesta='Los que dispararon.', resolver=resolver)),
        V('hp_etiqueta', 'Los hermanos se llaman Emilio', dur=4.0, p=dict(texto='EMILIO Y ANTONIO IZQUIERDO')),
        V('hp_etiqueta', 'Monterrubio de la Serena, diciendo', dur=3.6, p=dict(texto='SALEN DE MONTERRUBIO DE LA SERENA')),
        V('hp_palabra', 'Ya sabes que no era verdad', dur=1.8, p=dict(lineas=[('NO ERA VERDAD', R)], size=170)),
        V('hp_etiqueta', 'La mayoría de las víctimas', dur=3.6, p=dict(texto='LA MAYORÍA: FAMILIA CABANILLAS')),
        V('hp_etiqueta', 'Uno de los heridos', dur=4.2, p=dict(texto='UN HERIDO QUEDÓ PARAPLÉJICO (SEGÚN LA PRENSA)')),
        V('hp_etiqueta', 'Cuando llega una patrulla', dur=3.6, p=dict(texto='LA GUARDIA CIVIL TAMBIÉN RECIBE DISPAROS')),
        # ---------------- BLOQUE 2
        V('hp_suscribir', 'suscríbete a Historias Prohibidas', dur=3.4),
        V('hp_pestana', 'Puerto Hurraco, años cincuenta', dur=2.0, p=dict(parte='PARTE I', titulo='LA TIERRA')),
        V('hp_croquis', 'Las familias Izquierdo y Cabanillas tienen', hasta='Según las crónicas del caso', p=dict(modo='fincas', titulo='CROQUIS · DOS FINCAS, UNA LINDE', dur=2.6)),
        V('hp_etiqueta', 'Según algunas versiones', dur=4.0, p=dict(texto='VERSIÓN NO PROBADA: UN NOVIAZGO ROTO')),
        V('hp_tecleado', 'Lo que sí consta', dur=4.6, p=dict(lineas=['1961', 'JERÓNIMO IZQUIERDO MATA A AMADEO CABANILLAS'])),
        V('hp_palabra', 'La causaron los Izquierdo', dur=2.2, p=dict(lineas=[('LA PRIMERA MUERTE', H), ('FUE DE UN CABANILLAS', R)], size=120)),
        V('hp_palabra', 'Pero eso no es lo peor', dur=2.0, p=dict(lineas=[('Y EMPEZÓ CON HUMO', R)], size=140)),
        V('hp_pestana', 'Y ahora llega el hecho', dur=2.0, p=dict(parte='PARTE II', titulo='EL FUEGO')),
        V('hp_tecleado', '18 de octubre de 1984', dur=4.4, p=dict(lineas=['18 DE OCTUBRE DE 1984', 'ARDE LA CASA DE LOS IZQUIERDO'])),
        V('hp_consta', 'La investigación se cierra', hasta='En aquella casa vivían',
          p=dict(consta=['Un incendio', 'Una muerte: la madre de los Izquierdo', 'Una investigación cerrada'], no=['Un culpable'])),
        V('hp_etiqueta', 'En aquella casa vivían', dur=4.4, p=dict(texto='EMILIO · ANTONIO · LUCIANA · ÁNGELA')),
        V('hp_pregunta', 'Y ahora te pregunto a ti', hasta='Volvemos a la noche', p=dict(lineas=['¿SE PODÍA', 'HABER EVITADO?'], pie='DÉJALO EN LOS COMENTARIOS')),
        # ---------------- BLOQUE 3
        V('hp_pestana', 'Volvemos a la noche', dur=2.0, p=dict(parte='PARTE III', titulo='LA SIERRA')),
        V('hp_palabra', 'Están dormidos en el campo', dur=2.0, p=dict(lineas=[('DORMIDOS', H)], size=180, fondo=False)),
        V('hp_croquis', 'Los guardias no los llevan', hasta='Y aquí la historia da un giro',
          p=dict(modo='ruta', titulo='DE LA SIERRA AL JUZGADO', puntos=[(430, 640, 'PUERTO HURRACO'), (960, 330, 'LA SIERRA'), (1490, 640, 'CASTUERA')], dur=2.8)),
        V('hp_palabra', 'La respuesta que se dio', dur=2.8, p=dict(lineas=[('«LA ESPAÑA NEGRA»', H)], size=150)),
        V('hp_palabra', 'Que ellas, en el fondo', dur=2.8, p=dict(lineas=[('«ELLAS CARGARON', H), ('LAS ESCOPETAS»', R)], size=130)),
        V('hp_pestana', 'Enero de 1994', dur=2.0, p=dict(parte='PARTE IV', titulo='LA SENTENCIA')),
        V('hp_tecleado', 'Se juzga a Emilio', dur=4.2, p=dict(lineas=['ENERO DE 1994', 'AUDIENCIA PROVINCIAL DE BADAJOZ'])),
        V('hp_recorte', 'El titular de aquellos días', hasta='Las condenas suman',
          p=dict(titular='LOS HERMANOS IZQUIERDO NO ESTÁN LOCOS E IRÁN A LA CÁRCEL', fecha='ENERO DE 1994 · TITULAR DE SERVIMEDIA', giro=-3)),
        V('hp_palabra', 'Las condenas suman', dur=2.4, p=dict(lineas=[('CIENTOS DE AÑOS', H), ('DE PRISIÓN', R)], size=130)),
        V('hp_consta', 'La sentencia condena a los dos', hasta='Es decir: la historia',
          p=dict(consta=['Condenados: Emilio y Antonio Izquierdo, los que dispararon'], no=['Condena de las hermanas como autoras'])),
        V('hp_etiqueta', 'Acabaron internadas', dur=4.4, p=dict(texto='LUCIANA Y ÁNGELA · PSIQUIÁTRICO DE MÉRIDA')),
        V('hp_palabra', 'un mito de la', dur=2.8, p=dict(lineas=[('¿UN MITO?', R)], size=170)),
        V('hp_palabra', 'Pero es posible no es una prueba', dur=2.6, p=dict(lineas=[('«ES POSIBLE»', H), ('NO ES UNA PRUEBA', R)], size=130)),
        # ---------------- BLOQUE 4
        V('hp_pestana', 'Emilio Izquierdo muere', dur=2.0, p=dict(parte='PARTE V', titulo='LO QUE QUEDA')),
        V('hp_tecleado', 'por causas naturales', dur=4.0, p=dict(lineas=['13 DE DICIEMBRE DE 2006', 'PRISIÓN DE BADAJOZ'])),
        V('hp_tecleado', 'En abril de 2010', dur=3.6, p=dict(lineas=['ABRIL DE 2010'])),
        V('hp_consta', 'Ordenemos el expediente por última vez', hasta='Al principio te pregunté', p=dict(
            consta=['26/08/1990: 9 muertos y 12 heridos', 'Autores: Emilio y Antonio Izquierdo', 'Condenados en 1994', 'Antes: 1961 y el incendio de 1984'],
            no=['Quién provocó el incendio', 'Si las hermanas los empujaron', 'Si alguien pudo pararlo'])),
        V('hp_pregunta', 'Ahora dime tú en los comentarios', hasta='El próximo expediente', p=dict(lineas=['LAS HERMANAS:', '¿CULPA O MITO?'], pie='DÉJALO EN LOS COMENTARIOS')),
        V('hp_final', 'Mientras tanto, te dejo aquí', dur=20, p=dict(sub='LA ESPAÑA MALDITA')),
    ]
    golpes = [t('salen dos hombres con escopetas'), t('Muere en el incendio')]
    cues = [(0, 'gancho'), (t('Pero para entender cómo'), 'misterio'), (t('Si estas historias'), 'relato'), (t('Y ahora llega el hecho'), 'tension'),
            (t('Y ahora te pregunto a ti'), 'misterio'), (t('Volvemos a la noche'), 'tension'), (t('Y aquí la historia da un giro'), 'misterio'),
            (t('Enero de 1994'), 'juicio'), (t('Y ahora, lo que te prometí'), 'revelacion'), (t('Emilio Izquierdo muere'), 'duelo'),
            (t('Ordenemos el expediente'), 'juicio'), (t('Al principio te pregunté'), 'revelacion'), (t('Mientras tanto, te dejo aquí'), 'final')]
    return esc, ev, cues, golpes
