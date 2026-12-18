"""Escenas, eventos y música de «Caso Redsys: 500.000 tarjetas» (serie «Operaciones» 1/3), anclados a la locución.

Reglas: gancho de negación en 2 s con el objeto de la miniatura (tarjeta), planos ≤ 1,3 s en el primer minuto, reenganche cada 60–90 s
(rótulos/candado), sin detalle técnico del ataque, sin logotipos de bancos ni de marcas de tarjetas, sin caras.
"""
import os, json
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_agua_codigo_mafia.png'))
REC = 'RECREACIÓN · IMAGEN GENERADA'
LLAMADAS = {}
CLAVES = []

AFINES = {'tarjeta': ['compra', 'movil', 'ordenador'], 'compra': ['tarjeta', 'ordenador', 'compras'], 'compras': ['compra', 'ciudad'],
          'ordenador': ['hacker', 'compra', 'datos'], 'hacker': ['datos', 'servidores', 'ordenador'], 'datos': ['servidores', 'hacker'],
          'servidores': ['datos', 'hacker'], 'movil': ['tarjeta', 'ordenador'], 'banco': ['dinero', 'oficina'], 'dinero': ['banco', 'tarjeta'],
          'ciudad': ['noche', 'compras'], 'noche': ['ciudad', 'ordenador'], 'papeles': ['oficina', 'justicia'], 'oficina': ['papeles', 'banco'],
          'internet': ['ordenador', 'datos'], 'justicia': ['papeles', 'oficina']}
COMODIN = ['tarjeta', 'compra', 'ordenador', 'hacker', 'datos', 'servidores', 'movil', 'ciudad', 'noche', 'banco', 'internet']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    ok = lambda x: os.path.exists(os.path.join(vid, 'MATERIAL', 'clips' if x['tipo'] == 'clip' else 'fotos', x['id'] + ('' if x['tipo'] == 'clip' else '.jpg')))
    return [dict(id=x['id'], temas=x['temas'], rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None) for x in cat if not x.get('vetado') and ok(x)]


RITMO = [('No te han robado', 1.2), ('Seguramente nunca has oído', 1.7), ('Vamos con las fechas', 1.8), ('Uno. Revisa los movimientos', 1.9)]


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
        E('No te han robado', ['tarjeta'], tr='flash'),
        E('Te han copiado el código', ['tarjeta', 'ordenador']),
        E('El número completo. La', ['tarjeta', 'compra']),
        E('Quinientas mil tarjetas, según', ['compras', 'ciudad']),
        E('Porque el ataque se detectó', ['hacker', 'datos']),
        E('Hoy te cuento qué pasó', ['ordenador', 'noche']),
        E('Esto es Código Mafia', ['servidores', 'noche']),
        # QUÉ ES REDSYS
        E('Seguramente nunca has oído', ['compra', 'ordenador']),
        E('Redsys es la empresa', ['tarjeta', 'compra']),
        E('No es un banco', ['banco', 'servidores']),
        E('Y ahora imagina que alguien', ['hacker', 'datos'], oscuro=0.4),
        # 30 DE NOVIEMBRE
        E('Treinta de noviembre de', ['compras', 'ciudad']),
        E('Ese día, según ha reconocido', ['hacker', 'servidores']),
        E('¿Qué datos? Según la', ['tarjeta']),
        E('Y aquí quiero pararme', ['compra', 'ordenador']),
        E('Una buena noticia, eso', ['tarjeta', 'movil']),
        E('Lo que no te voy a contar', ['hacker', 'noche'], oscuro=0.4),
        E('Si te interesan estas historias', ['ordenador', 'noche']),
        E('Porque lo más raro de este', ['datos', 'servidores']),
        # 14 DÍAS
        E('Vamos con las fechas', ['papeles', 'oficina']),
        E('Entre el primer día', ['movil', 'noche']),
        E('¿Por qué tanto tiempo', ['oficina', 'papeles']),
        E('Lo que sí sabemos es a quién', ['servidores', 'oficina']),
        E('A todos ellos. Menos', ['movil', 'tarjeta'], oscuro=0.4),
        E('Y luego está el número', ['datos', 'hacker']),
        # CIFRAS
        E('La cifra oficial: unas', ['tarjeta', 'compras']),
        E('Pero fuentes bancarias consultadas', ['banco', 'oficina']),
        E('¿Quién tiene razón? Hoy', ['papeles', 'datos']),
        E('Y otra cosa que hay que decir', ['tarjeta', 'compra']),
        E('Y aquí viene lo que de verdad', ['banco', 'ciudad']),
        # BANCOS
        E('Cada banco ha reaccionado', ['banco', 'oficina']),
        E('Según la información publicada, BBVA', ['tarjeta', 'banco']),
        E('CaixaBank mantiene operativas', ['servidores', 'banco']),
        E('Kutxabank ha optado por', ['tarjeta']),
        E('Tres bancos, tres estrategias', ['ciudad', 'banco']),
        E('¿Y hay algún buscador', ['ordenador', 'internet']),
        E('Así que vamos a lo práctico', ['movil', 'tarjeta']),
        # QUÉ HACER
        E('Uno. Revisa los movimientos', ['movil', 'ordenador']),
        E('Dos. Si tienes dudas', ['movil', 'banco']),
        E('Tres. Y este es el', ['movil'], oscuro=0.4),
        E('Porque cuando una noticia así', ['hacker', 'noche']),
        E('Ni Redsys ni tu banco', ['movil', 'tarjeta']),
        # CIERRE
        E('Recapitulemos. Un ataque', ['compras', 'ciudad']),
        E('Y esa es la pregunta', ['ordenador', 'noche']),
        E('Y si quieres ver cómo funciona', ['hacker', 'datos', 'servidores', 'ordenador', 'noche', 'ciudad'], oscuro=0.35),
    ]
    esc = ritmo(esc)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    r = lambda ancla, base: t(ancla, t(base)) - t(base)
    ev = [
        # GANCHO
        V('sello', 'No te han robado', dur=1.8, p=dict(texto='NO TE LA ROBARON', y=540, color=RED, rot=-5)),
        V('rotulo', 'Te han copiado el código', dur=2.2, p=dict(lineas=['TE COPIARON', ('EL CVV', YEL)], y=330, size=140, stagger=0.4)),
        V('lista', 'El número completo. La', hasta='Quinientas mil tarjetas, según',
          p=dict(titulo='LO QUE SE EXPUSO', items=[('Número completo', True), ('Fecha de caducidad', True), ('Código de seguridad (CVV)', True)],
                 tiempos=[r(x, 'El número completo. La') for x in ['El número', 'La fecha', 'Y esos tres']])),
        V('contador', 'Quinientas mil tarjetas, según', dur=2.6, p=dict(n=500000, sufijo='', pie='TARJETAS · SEGÚN REDSYS', size=230, y=250, dur=0.8)),
        V('cronologia', 'Porque el ataque se detectó', hasta='Hoy te cuento qué pasó',
          p=dict(items=[('30 NOV', 'se detecta el ataque'), ('14 DIC', 'se hace público')],
                 tiempos=[0.0, r('Y no se hizo público', 'Porque el ataque se detectó')])),
        V('candado', 'y qué tienes que hacer tú', p=dict(texto='QUÉ HACER ESTA NOCHE')),
        V('logo', 'Esto es Código Mafia', dur=2.4, off=-0.1, p=dict(ruta=LOGO)),
        # QUÉ ES REDSYS
        V('capitulo', 'Seguramente nunca has oído', dur=2.0, p=dict(num='CAPÍTULO 1', titulo='¿QUÉ ES REDSYS?')),
        V('flujo', 'No es un banco', hasta='Y ahora imagina que alguien',
          p=dict(titulo='POR DÓNDE PASA TU PAGO', nodos=[('TIENDA', 'empresa'), ('REDSYS', 'empresa'), ('TU BANCO', 'empresa')],
                 pasos=[(0, 1, 'PAGO', 0.4), (1, 2, 'PAGO', 1.2)])),
        V('rotulo', 'Y ahora imagina que alguien', dur=3.2, p=dict(lineas=['EL DÍA DE', ('MÁS COMPRAS DEL AÑO', YEL)], y=330, size=110, stagger=0.6)),
        # 30 NOV
        V('capitulo', 'Treinta de noviembre de', dur=2.0, p=dict(num='CAPÍTULO 2', titulo='30 DE NOVIEMBRE')),
        V('etiqueta', 'Ese día, según ha reconocido', dur=4.5, p=dict(texto='PASARELA DE COMERCIO ELECTRÓNICO · DATOS TECLEADOS A MANO', color=YEL)),
        V('sello', 'El CVV', dur=1.8, p=dict(texto='CVV EXPUESTO', y=540, color=RED, rot=-6)),
        V('ficha', 'Una buena noticia, eso', hasta='Lo que no te voy a contar',
          p=dict(titulo='LO QUE NO SE VIO AFECTADO', campos=[('PIN', 'no aparece en las informaciones'), ('Tienda física', 'al margen'), ('Bizum', 'al margen')],
                 sello='SEGÚN LA INFORMACIÓN PUBLICADA', stagger=1.4)),
        V('etiqueta', 'Lo que no te voy a contar', dur=4, p=dict(texto='SIN DETALLES TÉCNICOS DEL ATAQUE · NO SE HAN PUBLICADO')),
        V('rotulo', 'Porque lo más raro de este', dur=3.2, p=dict(lineas=['LO MÁS RARO', ('VINO DESPUÉS', RED)], y=330, size=130, stagger=0.6)),
        # 14 DÍAS
        V('capitulo', 'Vamos con las fechas', dur=2.0, p=dict(num='CAPÍTULO 3', titulo='LOS 14 DÍAS')),
        V('cronologia', 'Treinta de noviembre: Redsys', hasta='Entre el primer día',
          p=dict(items=[('30 NOV', 'Redsys detecta el ataque'), ('9 DIC', 'Visa y Mastercard avisan a los bancos'), ('14 DIC', 'se hace público')],
                 tiempos=[0.0, r('Nueve de diciembre', 'Treinta de noviembre: Redsys'), r('Catorce de diciembre', 'Treinta de noviembre: Redsys')])),
        V('numero', 'Entre el primer día', dur=2.6, p=dict(n='14 DÍAS', pie='SIN QUE TÚ LO SUPIERAS', size=300)),
        V('etiqueta', '¿Por qué tanto tiempo', dur=4.5, p=dict(texto='SIN EXPLICACIÓN OFICIAL DEL RETRASO', color=YEL)),
        V('lista', 'Lo que sí sabemos es a quién', hasta='A todos ellos. Menos',
          p=dict(titulo='A QUIÉN AVISÓ REDSYS', items=[('Infraestructuras críticas', True), ('Coordinación de ciberseguridad', True), ('Protección de Datos', True), ('Banco de España', True)],
                 tiempos=[r(x, 'Lo que sí sabemos es a quién') for x in ['al centro', 'a la oficina', 'a la Agencia', 'y al Banco']])),
        V('sello', 'A todos ellos. Menos', dur=2.2, p=dict(texto='¿Y A TI?', y=540, color=RED, rot=-5)),
        # CIFRAS
        V('capitulo', 'Y luego está el número', dur=2.0, p=dict(num='CAPÍTULO 4', titulo='¿500.000 O 3 MILLONES?')),
        V('evidencias', 'La cifra oficial: unas', hasta='Pero fuentes bancarias consultadas',
          p=dict(titulo='SEGÚN REDSYS', cols=3, items=[('500.000', 'tarjetas'), ('397.000', 'españolas'), ('103.000', 'extranjeras')],
                 tiempos=[0.0, r('trescientas noventa', 'La cifra oficial: unas'), r('Y ciento tres mil', 'La cifra oficial: unas')])),
        V('numero', 'Pero fuentes bancarias consultadas', dur=3.0, p=dict(n='2–3 MILLONES', pie='SEGÚN FUENTES BANCARIAS (EL CONFIDENCIAL)', size=230)),
        V('rotulo', '¿Quién tiene razón? Hoy', dur=3.4, p=dict(lineas=['NINGUNA CIFRA', ('ESTÁ CERRADA', YEL)], y=330, size=120, stagger=0.6)),
        V('etiqueta', 'Y otra cosa que hay que decir', dur=4.5, p=dict(texto='REDSYS: SIN FRAUDE DETECTADO, DE MOMENTO', color=YEL)),
        V('sello', 'Por ahora.', dur=1.6, p=dict(texto='POR AHORA', y=540, color=RED, rot=-5)),
        # BANCOS
        V('capitulo', 'Cada banco ha reaccionado', dur=2.0, p=dict(num='CAPÍTULO 5', titulo='BLOQUEAR, VIGILAR O RENOVAR')),
        V('evidencias', 'Según la información publicada, BBVA', hasta='Tres bancos, tres estrategias',
          p=dict(titulo='QUÉ HACE CADA BANCO', cols=3, items=[('BLOQUEAR', 'BBVA (algunas)'), ('VIGILAR', 'CaixaBank'), ('RENOVAR', 'Kutxabank (todas)')],
                 tiempos=[0.0, r('CaixaBank mantiene', 'Según la información publicada, BBVA'), r('Kutxabank ha optado', 'Según la información publicada, BBVA')])),
        V('rotulo', '¿Y hay algún buscador', dur=3.6, p=dict(lineas=['NO HAY LISTA PÚBLICA:', ('PREGUNTA A TU BANCO', YEL)], y=330, size=110, stagger=0.8)),
        # QUÉ HACER
        V('capitulo', 'Uno. Revisa los movimientos', dur=2.0, p=dict(num='CAPÍTULO 6', titulo='QUÉ HACER ESTA NOCHE')),
        V('lista', 'Uno. Revisa los movimientos', hasta='Porque cuando una noticia así',
          p=dict(titulo='QUÉ HACER', items=[('Revisa tus movimientos', True), ('Llama a TU banco (su número)', True), ('Desconfía de SMS y llamadas', True)],
                 tiempos=[r(x, 'Uno. Revisa los movimientos') for x in ['Uno.', 'Dos.', 'Tres.']])),
        V('sello', 'Ni Redsys ni tu banco', dur=2.6, p=dict(texto='NUNCA TE PEDIRÁN EL CVV', y=540, color=RED, rot=-4)),
        # CIERRE
        V('encuesta', 'Y esa es la pregunta', hasta='Y si quieres ver cómo funciona',
          p=dict(titulo='¿AVISARON A TIEMPO?', ops=[('A', 'Sí: primero había que investigar'), ('B', 'No: tenía que saberlo el primer día')])),
        V('pantalla_final', 'Y si quieres ver cómo funciona', dur=30),
    ]
    on = t('y qué tienes que hacer tú'); abre = t('Uno. Revisa los movimientos')
    for e in ev:
        if e['tipo'] == 'candado':
            e['p']['abre'] = abre - on; e['dur'] = abre - on + 4.0
    CAPS = ['REDSYS', '30 NOV', '14 DÍAS', 'CIFRAS', 'BANCOS', 'QUÉ HACER']
    caps = [e for e in ev if e['tipo'] == 'capitulo']
    for i, c in enumerate(caps):
        ev.append(dict(tipo='progreso', en=c['en'], dur=3.0, p=dict(caps=CAPS, actual=i)))

    musica = [
        ('No te han robado', 'gancho'), ('Esto es Código Mafia', 'sintonia'), ('Seguramente nunca has oído', 'relato'),
        ('Treinta de noviembre de', 'tension'), ('Vamos con las fechas', 'serio'), ('Y luego está el número', 'tension'),
        ('Cada banco ha reaccionado', 'relato'), ('Uno. Revisa los movimientos', 'suave'), ('Recapitulemos. Un ataque', 'relato'),
        ('Y si quieres ver cómo funciona', 'final'),
    ]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('No te han robado'), t('Por ahora.'), t('Ni Redsys ni tu banco')]
    return esc, ev, cues, golpes
