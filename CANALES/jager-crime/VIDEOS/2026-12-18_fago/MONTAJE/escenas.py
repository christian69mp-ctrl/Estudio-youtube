"""Escenas de «Fago» (HistoriasProhibidas, estilo «El expediente», D-ESTILO-HP).

Hook de negación «No fue un desconocido», bucle abierto «¿Por qué confesó?» (se resuelve al final),
croquis de España con Fago marcado (recurso nuevo respecto a Puerto Hurraco), hojas «lo que consta».
Condenado vivo que mantiene su inocencia: la condena se cuenta como hecho y su versión como versión.
"""
import os, json
import estilo_hp as J

REC = 'RECREACIÓN · IMAGEN GENERADA'
AFINES = {'montana': ['pirineo', 'invierno'], 'pirineo': ['montana', 'pueblo'], 'pueblo': ['pirineo', 'noche'], 'carretera': ['coche', 'noche', 'montana'],
          'coche': ['carretera'], 'noche': ['carretera', 'bosque'], 'bosque': ['forestal', 'noche'], 'forestal': ['bosque'], 'rio': ['montana'],
          'cristales': ['coche', 'carretera'], 'escopeta': ['noche'], 'invierno': ['montana'], 'reunion': ['pleno', 'documentos'], 'pleno': ['reunion'],
          'interrogatorio': ['justicia'], 'laboratorio': ['pruebas'], 'pruebas': ['laboratorio'], 'justicia': ['documentos'], 'documentos': ['archivo'],
          'archivo': ['documentos', 'maquina'], 'maquina': ['archivo'], 'prision': ['justicia'], 'memoria': ['vela'], 'vela': ['memoria']}
COMODIN = ['montana', 'pueblo', 'archivo']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    rv = os.path.join(vid, 'MATERIAL', 'revision.json')
    rv = json.load(open(rv)) if os.path.exists(rv) else {'descartes': [], 'retemas': {}}
    fuera = set(rv['descartes'])
    return [dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None)
            for x in cat if x['id'] not in fuera and not x.get('descartado')]


RITMO = [('No fue un desconocido', 1.3), ('Pero antes hay que entender', 2.0), ('Si te gustan los casos', 2.2), ('2 de febrero de 2007', 1.9),
         ('Diciembre de 2009', 2.1)]


def ritmo(esc):
    m = dict(RITMO); act = 1.3
    for e in esc:
        act = m.get(e['en'], act); e.setdefault('plano', act)
    return esc


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, **k)
    esc = ritmo([
        E('No fue un desconocido', ['carretera', 'noche'], tr='negro'),
        E('12 de enero de 2007', ['montana', 'invierno']),
        E('Se llama Miguel Grima', ['carretera', 'coche']),
        E('Al día siguiente', ['cristales', 'carretera']),
        E('Y junto al río', ['rio']),
        E('En un pueblo tan pequeño', ['pueblo', 'pirineo']),
        E('Tres semanas después', ['interrogatorio', 'justicia']),
        E('Al final de este expediente', ['laboratorio', 'pruebas']),
        E('Pero antes hay que entender', ['pueblo', 'noche'], tr='proyector'),
        E('Si te gustan los casos', ['archivo', 'maquina']),
        E('Fago es un pueblo del Pirineo', ['pirineo', 'pueblo'], tr='pagina'),
        E('Miguel Grima llega a la alcaldía', ['reunion', 'pleno']),
        E('Pero esa amistad se rompe', ['pueblo', 'montana']),
        E('Y aquí hay un dato', ['justicia', 'documentos']),
        E('Pero eso no es lo peor', ['bosque', 'carretera']),
        E('En la misma carretera', ['carretera', 'noche']),
        E('Y ahora te pregunto a ti', ['archivo']),
        E('2 de febrero de 2007', ['interrogatorio'], tr='negro'),
        E('Durante unas horas', ['documentos', 'archivo']),
        E('Pero dos días después', ['interrogatorio', 'justicia']),
        E('Aquí la historia da un giro', ['laboratorio'], tr='proyector'),
        E('En el coche del alcalde', ['coche', 'pruebas']),
        E('Guarda esas dos líneas', ['archivo']),
        E('Diciembre de 2009', ['justicia'], tr='pagina'),
        E('Además, se le prohíbe', ['pueblo', 'pirineo']),
        E('Mainar recurre', ['justicia', 'documentos']),
        E('Te prometí al principio', ['pruebas', 'archivo']),
        E('Mainar ha seguido defendiendo', ['prision']),
        E('Y en Fago se quedó', ['pueblo', 'memoria']),
        E('Si conoces a alguien', ['montana']),
        E('Ahora dime tú', ['archivo']),
        E('El próximo expediente', ['carretera', 'noche']),
    ])
    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    H, R = J.HUESO, J.LACRE_V
    resolver = t('Te prometí al principio') - t('Tres semanas después')
    ev = [
        V('hp_palabra', 'No fue un desconocido', hasta='12 de enero de 2007', p=dict(lineas=[('NO FUE UN', H), ('DESCONOCIDO', R)], size=190, stagger=0.3)),
        V('hp_tecleado', '12 de enero de 2007', dur=5.0, p=dict(lineas=['12 DE ENERO DE 2007', 'FAGO · PIRINEO DE HUESCA'])),
        V('hp_croquis', 'vuelve a casa el alcalde de Fago', hasta='Se llama Miguel Grima',
          p=dict(modo='espana', titulo='FAGO · HUESCA', puntos=[(-0.87, 42.73, 'FAGO')], dur=1.6)),
        V('hp_etiqueta', 'Se llama Miguel Grima', dur=3.4, p=dict(texto='MIGUEL GRIMA · ALCALDE DE FAGO')),
        V('hp_etiqueta', 'Le han disparado con una escopeta', dur=4.5, p=dict(texto='CONDENADO: UN VECINO DEL PUEBLO')),   # puerta 4: parte de la respuesta antes del 0:30
        V('hp_palabra', 'Nunca llega', dur=1.8, p=dict(lineas=[('NUNCA LLEGA', R)], size=170)),
        V('hp_palabra', 'el asesino está entre ellos', dur=2.4, p=dict(lineas=[('ESTÁ', H), ('ENTRE ELLOS', R)], size=160)),
        V('hp_margen', 'Tres semanas después', hasta='Ahora dime tú', p=dict(texto='¿Por qué confesó?', respuesta='Las pruebas pesaron más que la retractación.', resolver=resolver)),
        V('hp_palabra', 'para que el pueblo descansara', dur=2.6, p=dict(lineas=[('«PARA QUE EL PUEBLO', H), ('DESCANSARA»', R)], size=120)),
        V('hp_suscribir', 'suscríbete a Historias Prohibidas', dur=3.4),
        V('hp_pestana', 'Fago es un pueblo del Pirineo', dur=2.0, p=dict(parte='PARTE I', titulo='EL PUEBLO')),
        V('hp_etiqueta', 'Santiago Mainar, agente forestal', dur=3.8, p=dict(texto='SANTIAGO MAINAR · AGENTE FORESTAL · VECINO')),
        V('hp_palabra', 'Mainar y Grima acaban enfrentados', dur=2.4, p=dict(lineas=[('AMIGOS', H), ('RIVALES', R)], size=150)),
        V('hp_recorte', 'La sentencia que llegaría años después', hasta='Pero eso no es lo peor',
          p=dict(titular='«ARBITRARIO Y DESPÓTICO»: ASÍ VEÍA AL ALCALDE, SEGÚN LA SENTENCIA', fecha='AUDIENCIA PROVINCIAL DE HUESCA · 2009', giro=-2)),
        V('hp_pregunta', 'Y ahora te pregunto a ti', hasta='2 de febrero de 2007', p=dict(lineas=['¿NADIE SABÍA', 'LO QUE SE COCÍA?'], pie='DÉJALO EN LOS COMENTARIOS')),
        V('hp_pestana', '2 de febrero de 2007', dur=2.0, p=dict(parte='PARTE II', titulo='LA CONFESIÓN')),
        V('hp_tecleado', '2 de febrero de 2007', off=2.1, dur=4.0, p=dict(lineas=['2 DE FEBRERO DE 2007', 'DETENIDO: SANTIAGO MAINAR'])),
        V('hp_palabra', 'Mainar se autoinculpa', dur=2.2, p=dict(lineas=[('«FUI YO»', R)], size=190)),
        V('hp_palabra', 'Se declara inocente', dur=2.2, p=dict(lineas=[('«SOY INOCENTE»', H)], size=170)),
        V('hp_consta', 'los investigadores encontraron restos biológicos', hasta='Diciembre de 2009', p=dict(titulo='EXPEDIENTE · PRUEBAS DE LA CONDENA',
          consta=['Prueba 1: autoinculpación ante la Guardia Civil', 'Prueba 2: restos biológicos del acusado en el coche de la víctima'])),
        V('hp_pestana', 'Diciembre de 2009', dur=2.0, p=dict(parte='PARTE III', titulo='LA SENTENCIA')),
        V('hp_cifra', 'Santiago Mainar es condenado', dur=3.6, p=dict(n=20, sufijo=' AÑOS', pie='Y 9 MESES DE PRISIÓN', size=230)),
        V('hp_etiqueta', 'En 2010, el Tribunal Supremo', dur=4.0, p=dict(texto='2010 · EL SUPREMO CONFIRMA LA CONDENA')),
        V('hp_palabra', 'Esa es su versión', dur=2.6, p=dict(lineas=[('SU VERSIÓN: INOCENTE', H), ('LA SENTENCIA: FIRME', R)], size=110)),
        V('hp_pregunta', 'Ahora dime tú en los comentarios', hasta='El próximo expediente', p=dict(lineas=['LA CONFESIÓN:', '¿VERDAD O DESCANSO?'], pie='DÉJALO EN LOS COMENTARIOS')),
        V('hp_final', 'Mientras tanto, te dejo aquí', dur=20, p=dict(sub='48 CONFESIONES · 0 JUICIOS')),
    ]
    golpes = [t('Le han disparado con una escopeta'), t('Mainar se autoinculpa')]
    cues = [(0, 'gancho'), (t('Pero antes hay que entender'), 'misterio'), (t('Si te gustan los casos'), 'relato'), (t('Pero esa amistad se rompe'), 'tension'),
            (t('Y ahora te pregunto a ti'), 'misterio'), (t('2 de febrero de 2007'), 'tension'), (t('Aquí la historia da un giro'), 'revelacion'),
            (t('Diciembre de 2009'), 'juicio'), (t('Te prometí al principio'), 'revelacion'), (t('Y en Fago se quedó'), 'duelo'), (t('Mientras tanto, te dejo aquí'), 'final')]
    return esc, ev, cues, golpes
