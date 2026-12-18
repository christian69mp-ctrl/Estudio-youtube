"""Escenas, eventos y música de «Operación Lágrima: cocaína en cebollas falsas» (serie «Operaciones» 2/3).

Reglas: «NO ERAN CEBOLLAS» en 2 s con la cebolla en pantalla (promesa de la miniatura), reenganche cada 60–90 s, sin explicar cómo
se fabrican las cebollas falsas, origen del envío no publicado (no se muestra ningún país), Barajas = una fuente (etiqueta).
"""
import os, json
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_agua_codigo_mafia.png'))
REC = 'RECREACIÓN · IMAGEN GENERADA'
LLAMADAS = {}
CLAVES = []

BARCELONA = (2.17, 41.38); TARRAGONA = (1.25, 41.12); VALENCIA = (-0.38, 39.47); MADRID = (-3.70, 40.42)

AFINES = {'cebollas': ['contenedores', 'almacen'], 'contenedores': ['puerto', 'cebollas', 'grua'], 'puerto': ['contenedores', 'grua', 'barco'],
          'grua': ['puerto', 'contenedores'], 'barco': ['puerto'], 'barcelona': ['puerto'], 'camion': ['carretera', 'camiones'],
          'camiones': ['camion', 'carretera'], 'carretera': ['camion', 'noche'], 'almacen': ['cebollas', 'noche'], 'policia': ['noche', 'droga'],
          'droga': ['policia', 'contenedores'], 'noche': ['policia', 'carretera'], 'aeropuerto': ['noche'], 'justicia': ['prision'],
          'prision': ['justicia']}
COMODIN = ['cebollas', 'contenedores', 'puerto', 'camion', 'carretera', 'noche', 'almacen', 'grua']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    ok = lambda x: os.path.exists(os.path.join(vid, 'MATERIAL', 'clips' if x['tipo'] == 'clip' else 'fotos', x['id'] + ('' if x['tipo'] == 'clip' else '.jpg')))
    return [dict(id=x['id'], temas=x['temas'], rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None) for x in cat if not x.get('vetado') and ok(x)]


RITMO = [('No eran cebollas', 1.2), ('Imagínate el puerto', 1.6), ('Según la información publicada, la', 1.8)]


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
        E('No eran cebollas', ['cebollas'], tr='flash'),
        E('Bueno. La mayoría sí', ['cebollas', 'contenedores']),
        E('Pero entre ellas, mezcladas', ['cebollas'], oscuro=0.4),
        E('Cien kilos. Seis detenidos', ['policia', 'droga']),
        E('La policía la llamó', ['cebollas', 'noche']),
        E('Esto es Código Mafia', ['puerto', 'noche']),
        E('Imagínate el puerto de Barcelona', ['barcelona', 'puerto', 'contenedores']),
        E('Un contenedor de cebollas', ['contenedores', 'cebollas']),
        E('Y ese es exactamente el problema', ['cebollas'], oscuro=0.4),
        E('Aquí te voy a dar mi', ['contenedores', 'grua']),
        E('Las organizaciones del narco buscan', ['contenedores', 'camion']),
        E('No es la primera vez', ['puerto', 'droga']),
        E('Y no, no te voy a explicar', ['cebollas', 'noche'], oscuro=0.4),
        E('Si te gustan estas historias', ['puerto', 'noche']),
        E('Pero llegar al puerto', ['camion', 'carretera']),
        E('Según la información publicada, la', ['puerto', 'barcelona']),
        E('Desde ahí, en camión', ['camion', 'carretera', 'camiones']),
        E('Uno de los detenidos, siempre', ['camion', 'noche']),
        E('Y en Valencia, la droga', ['almacen'], oscuro=0.4),
        E('Más de trescientos kilómetros', ['carretera', 'camiones']),
        E('Esta no fue una redada', ['policia', 'noche']),
        E('Y en ella trabajaron juntos', ['policia', 'puerto']),
        E('Tres cuerpos, casi un año', ['policia', 'noche']),
        E('Y cuando por fin se movieron', ['policia', 'noche']),
        E('Dos registros en la provincia', ['almacen', 'policia']),
        E('¿Qué encontraron? Unos cien', ['droga', 'policia']),
        E('Seis detenidos, por tráfico', ['justicia', 'policia']),
        E('Tres de ellos han ingresado', ['prision', 'justicia']),
        E('Y su detención, según publica', ['aeropuerto']),
        E('Te lo digo así, con', ['aeropuerto', 'noche']),
        E('Todos ellos tienen derecho', ['justicia']),
        E('Y ahora, lo que falta', ['contenedores', 'noche']),
        E('¿De dónde venían las cebollas', ['cebollas', 'barco']),
        E('¿Era el primer envío', ['contenedores', 'grua']),
        E('Cien kilos es mucho', ['droga', 'puerto']),
        E('Recapitulemos. Veinte toneladas', ['cebollas', 'camion']),
        E('Y aquí hay dos bandos', ['puerto', 'contenedores']),
        E('Y si quieres ver qué pasa', ['puerto', 'grua', 'contenedores', 'barco', 'noche', 'camion'], oscuro=0.35),
    ]
    esc = ritmo(esc)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    r = lambda ancla, base: t(ancla, t(base)) - t(base)
    ev = [
        V('sello', 'No eran cebollas', dur=1.8, p=dict(texto='NO ERAN CEBOLLAS', y=540, color=RED, rot=-5)),
        V('numero', 'Bueno. La mayoría sí', dur=2.6, p=dict(n='20 TONELADAS', pie='DE CEBOLLAS DE VERDAD', size=175)),
        V('etiqueta', 'Y dentro, según la investigación', dur=3.5, p=dict(texto='SEGÚN LA INVESTIGACIÓN', color=YEL)),
        V('evidencias', 'Cien kilos. Seis detenidos', hasta='La policía la llamó',
          p=dict(titulo='OPERACIÓN LÁGRIMA', cols=3, items=[('~100 kg', 'cocaína'), ('6', 'detenidos'), ('1', 'en el aeropuerto')],
                 tiempos=[0.0, r('Seis detenidos', 'Cien kilos. Seis detenidos'), r('Y un presunto jefe', 'Cien kilos. Seis detenidos')])),
        V('candado', 'Y ya entiendes por qué', p=dict(texto='¿CUÁNTO NO ENCONTRARON?')),
        V('logo', 'Esto es Código Mafia', dur=2.4, off=-0.1, p=dict(ruta=LOGO)),
        V('capitulo', 'Imagínate el puerto de Barcelona', dur=2.0, p=dict(num='CAPÍTULO 1', titulo='UN CONTENEDOR CUALQUIERA')),
        V('rotulo', 'Y ese es exactamente el problema', dur=3.6, p=dict(lineas=['20 TONELADAS…', ('¿CUÁLES SON FALSAS?', YEL)], y=330, size=120, stagger=0.7)),
        V('capitulo', 'Aquí te voy a dar mi', dur=2.0, p=dict(num='CAPÍTULO 2', titulo='¿POR QUÉ CEBOLLAS?')),
        V('etiqueta', 'Aquí te voy a dar mi', dur=4.5, p=dict(texto='INTERPRETACIÓN DEL CANAL, NO DE LA POLICÍA', color=YEL)),
        V('lista', 'Las organizaciones del narco buscan', hasta='No es la primera vez',
          p=dict(titulo='LA CARGA PERFECTA', items=[('Barata', True), ('Voluminosa', True), ('Que nadie quiera revisar', True)],
                 tiempos=[r(x, 'Las organizaciones del narco buscan') for x in ['baratas', 'voluminosas', 'y que nadie']])),
        V('rotulo', 'Lo nuevo aquí es el disfraz', dur=3.8, p=dict(lineas=['NO LA ESCONDIERON EN LA MERCANCÍA:', ('ERA LA MERCANCÍA', YEL)], y=330, size=95, stagger=0.9)),
        V('etiqueta', 'Y no, no te voy a explicar', dur=4, p=dict(texto='SIN MANUAL: AQUÍ CONTAMOS CÓMO LOS PILLAN')),
        V('capitulo', 'Según la información publicada, la', dur=2.0, p=dict(num='CAPÍTULO 3', titulo='LA RUTA')),
        V('mapa3', 'Desde ahí, en camión', hasta='Uno de los detenidos, siempre',
          p=dict(cam=[(0, 0.6, 40.4, 6.5), (2.0, 0.6, 40.4, 6.0)], titulo='LA RUTA', sub='según la investigación', titulo_der=True, titulo_y=820,
                 puntos=[(*BARCELONA, 'BARCELONA', 0.2), (*TARRAGONA, 'TARRAGONA', 0.8), (*VALENCIA, 'VALENCIA', 1.4)])),
        V('sello', 'Y en Valencia, la droga', dur=2.0, p=dict(texto='GUARDADA EN UNA NAVE', y=540, color=RED, rot=-5)),
        V('numero', 'Más de trescientos kilómetros', dur=2.6, p=dict(n='+300 km', pie='CON «UN CAMIÓN DE CEBOLLAS»', size=240)),
        V('capitulo', 'Esta no fue una redada', dur=2.0, p=dict(num='CAPÍTULO 4', titulo='LA INVESTIGACIÓN')),
        V('lista', 'Y en ella trabajaron juntos', hasta='Tres cuerpos, casi un año',
          p=dict(titulo='TRES CUERPOS', items=[('Policía Nacional', True), ('Guardia Civil', True), ('Vigilancia Aduanera (AEAT)', True)],
                 tiempos=[r(x, 'Y en ella trabajaron juntos') for x in ['la Policía', 'la Guardia', 'y Vigilancia']])),
        V('rotulo', 'Tres cuerpos, casi un año', dur=3.6, p=dict(lineas=['NO BUSCABAN UN ALIJO:', ('BUSCABAN LA ORGANIZACIÓN', YEL)], y=330, size=100, stagger=0.9)),
        V('capitulo', 'Dos registros en la provincia', dur=2.0, p=dict(num='CAPÍTULO 5', titulo='EL FINAL')),
        V('evidencias', '¿Qué encontraron? Unos cien', hasta='Seis detenidos, por tráfico',
          p=dict(titulo='DOS REGISTROS EN VALENCIA', cols=4, items=[('~100 kg', 'cocaína'), ('1', 'arma de fuego'), ('2', 'vehículos'), ('+', 'dispositivos')],
                 tiempos=[r(x, '¿Qué encontraron? Unos cien') for x in ['Unos cien', 'Un arma', 'Dos vehículos', 'Y varios']])),
        V('evidencias', 'Seis detenidos, por tráfico', hasta='Y su detención, según publica',
          p=dict(titulo='DETENIDOS', cols=2, items=[('6', 'detenidos'), ('3', 'en prisión')],
                 tiempos=[0.0, r('Tres de ellos', 'Seis detenidos, por tráfico')])),
        V('nombre', 'Y su detención, según publica', dur=5.0, p=dict(nombre='MADRID-BARAJAS', cargo='Detención del presunto jefe · según publica la prensa (una sola fuente)')),
        V('etiqueta', 'Todos ellos tienen derecho', dur=4, p=dict(texto='NADIE HA SIDO JUZGADO · PRESUNCIÓN DE INOCENCIA')),
        V('capitulo', 'Y ahora, lo que falta', dur=2.0, p=dict(num='CAPÍTULO 6', titulo='LO QUE NO SABEMOS')),
        V('lista', '¿De dónde venían las cebollas', hasta='Cien kilos es mucho',
          p=dict(titulo='SIN RESPUESTA', items=[('¿De dónde venían?', False), ('¿Era el primer envío?', False), ('¿Cuántos pasaron antes?', False)],
                 tiempos=[0.0, r('¿Era el primer', '¿De dónde venían las cebollas'), r('¿Cuántos pasaron', '¿De dónde venían las cebollas')])),
        V('rotulo', 'Por eso la pregunta importante', dur=3.6, p=dict(lineas=['NO ES CUÁNTO ENCONTRARON:', ('ES CUÁNTO NO ENCONTRARON', RED)], y=330, size=95, stagger=0.9)),
        V('encuesta', 'Y aquí hay dos bandos', hasta='Y si quieres ver qué pasa',
          p=dict(titulo='¿TÚ QUÉ CREES?', ops=[('A', 'Con escáneres ya no cuela'), ('B', 'Por cada carga que pillan, pasan diez')])),
        V('pantalla_final', 'Y si quieres ver qué pasa', dur=30),
    ]
    on = t('Y ya entiendes por qué'); abre = t('Por eso la pregunta importante')
    for e in ev:
        if e['tipo'] == 'candado':
            e['p']['abre'] = abre - on; e['dur'] = abre - on + 4.0
    CAPS = ['EL PUERTO', '¿POR QUÉ?', 'LA RUTA', 'INVESTIGACIÓN', 'EL FINAL', 'LO QUE FALTA']
    caps = [e for e in ev if e['tipo'] == 'capitulo']
    for i, c in enumerate(caps):
        ev.append(dict(tipo='progreso', en=c['en'], dur=3.0, p=dict(caps=CAPS, actual=i)))

    musica = [
        ('No eran cebollas', 'gancho'), ('Esto es Código Mafia', 'sintonia'), ('Imagínate el puerto de Barcelona', 'relato'),
        ('Según la información publicada, la', 'tension'), ('Esta no fue una redada', 'relato'), ('Dos registros en la provincia', 'tension'),
        ('Todos ellos tienen derecho', 'serio'), ('Y ahora, lo que falta', 'suave'), ('Y si quieres ver qué pasa', 'final'),
    ]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('No eran cebollas'), t('Y en Valencia, la droga'), t('Tres de ellos han ingresado')]
    return esc, ev, cues, golpes
