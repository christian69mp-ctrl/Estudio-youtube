"""Escenas de «Alcasec y el puerto (WAYRA)». Todo atribuido; causa secreta; presunción de inocencia. Sin manual."""
import os, json
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_agua_codigo_mafia.png'))
LLAMADAS = {}
CLAVES = []
MADRID = (-3.70, 40.42); BARCELONA = (2.17, 41.38); CANTABRIA = (-3.80, 43.46)

AFINES = {'celda': ['carcel', 'movil'], 'carcel': ['celda'], 'movil': ['celda', 'hacker'], 'hacker': ['datos', 'movil'], 'datos': ['hacker'],
          'puerto': ['contenedores', 'barcelona'], 'contenedores': ['puerto'], 'barcelona': ['puerto'], 'policia': ['noche'], 'noche': ['policia'],
          'justicia': ['carcel'], 'dinero': ['cripto'], 'cripto': ['dinero'], 'hospital': ['carcel']}
COMODIN = ['hacker', 'datos', 'puerto', 'contenedores', 'celda', 'noche']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    ok = lambda x: os.path.exists(os.path.join(vid, 'MATERIAL', 'clips' if x['tipo'] == 'clip' else 'fotos', x['id'] + ('' if x['tipo'] == 'clip' else '.jpg')))
    return [dict(id=x['id'], temas=x['temas'], rec=None) for x in cat if not x.get('vetado') and ok(x)]


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, **k)
    esc = [
        E('Un móvil. Una celda', ['movil', 'celda'], tr='flash', plano=1.1),
        E('Y, según la policía, la puerta', ['puerto', 'contenedores'], plano=1.2),
        E('José Luis Huertas, Alcasec', ['hacker', 'celda'], plano=1.3),
        E('La nota oficial no dice', ['puerto', 'barcelona'], plano=1.4),
        E('Hoy te cuento lo que', ['datos', 'puerto'], plano=1.6),
        E('Esto es Código Mafia', ['noche', 'puerto']),
        E('Si no viste el primer', ['hacker', 'datos'], plano=1.7),
        E('Estaba en prisión provisional', ['carcel', 'celda']),
        E('Todo empezó con veintiocho', ['hospital', 'carcel'], oscuro=0.35),
        E('Te dejo el primer vídeo', ['celda', 'movil']),
        E('Ahora, el puerto', ['puerto', 'contenedores'], plano=1.5),
        E('Según la nota del Ministerio', ['datos', 'movil'], plano=1.7),
        E('Varios medios añaden', ['datos', 'hacker'], plano=1.7),
        E('¿Por qué le interesa eso', ['contenedores', 'puerto'], plano=1.7),
        E('Aquí la idea era otra', ['hacker', 'datos']),
        E('Pero hay un dato clave', ['puerto', 'noche'], oscuro=0.35),
        E('Luego está el dinero', ['cripto', 'dinero'], plano=1.7),
        E('¿Y ahora qué?', ['justicia', 'carcel']),
        E('Pero el caso deja una pregunta', ['puerto', 'datos', 'contenedores']),
        E('La pregunta para ti', ['puerto', 'noche']),
        E('Y aquí tienes el primer vídeo', ['hacker', 'datos', 'puerto', 'celda', 'noche'], oscuro=0.35),
    ]
    for e in esc:
        e.setdefault('plano', 1.9)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    r = lambda ancla, base: t(ancla, t(base)) - t(base)
    ev = [
        V('rotulo', 'Un móvil. Una celda', dur=2.4, p=dict(lineas=['UN MÓVIL.', ('UNA CELDA.', YEL)], y=330, size=170, stagger=0.5)),
        V('sello', 'la puerta de entrada a un puerto', dur=2.0, p=dict(texto='Y UN PUERTO', y=540, color=RED, rot=-5)),
        V('nombre', 'José Luis Huertas, Alcasec', dur=2.6, p=dict(nombre='JOSÉ LUIS HUERTAS «ALCASEC»', cargo='en prisión provisional · causa secreta')),
        V('etiqueta', 'La nota oficial no dice', dur=5, p=dict(texto='NOTA OFICIAL: «UN PUERTO ESPAÑOL» · BARCELONA, SEGÚN FUENTES CITADAS POR EFE', color=YEL)),
        V('candado', 'por qué, según la investigación', p=dict(texto='¿POR QUÉ FALLÓ?')),
        V('logo', 'Esto es Código Mafia', dur=2.4, off=-0.1, p=dict(ruta=LOGO)),
        V('ficha', 'Si no viste el primer', hasta='siete detenidos en Madrid',
          p=dict(titulo='ALCASEC EN 10 SEGUNDOS', campos=[('2022', 'accede a un sistema del CGPJ'), ('Prisión', 'provisional, causa de venta de datos'),
                                                          ('Diciembre', 'Operación Wayra · 7 detenidos')], sello='VÍDEO 1 AL FINAL', stagger=1.4)),
        V('mapa3', 'siete detenidos en Madrid', hasta='Todo empezó con veintiocho',
          p=dict(cam=[(0, -2.6, 41.6, 11), (2.0, -2.6, 41.6, 10.4)], titulo='OPERACIÓN WAYRA', sub='7 detenidos', titulo_der=True, titulo_y=820,
                 puntos=[(*MADRID, 'MADRID', 0.2), (*CANTABRIA, 'CANTABRIA', 0.6)])),
        V('numero', 'Todo empezó con veintiocho', dur=2.8, p=dict(n='28', pie='PRESOS INTOXICADOS · ASÍ EMPEZÓ', size=300)),
        V('capitulo', 'Ahora, el puerto', dur=2.0, p=dict(num='CAPÍTULO 1', titulo='EL PUERTO')),
        V('flujo', 'Según la nota del Ministerio', hasta='Varios medios añaden',
          p=dict(titulo='SEGÚN LA POLICÍA', nodos=[('MÓVIL EN LA CELDA', 'persona'), ('INTRANET', 'empresa'), ('LOGÍSTICA', 'empresa')],
                 pasos=[(0, 1, 'ACCEDE', 0.3), (1, 2, 'MODIFICAR', r('ese acceso le permitía', 'Según la nota del Ministerio'))])),
        V('etiqueta', 'Varios medios añaden', dur=5, p=dict(texto='SERVIDOR EN EL EXTRANJERO · SEGÚN VARIOS MEDIOS', color=YEL)),
        V('etiqueta', '¿Por qué le interesa eso', dur=4, p=dict(texto='SIN MANUAL: AQUÍ CONTAMOS CÓMO LOS PILLAN')),
        V('rotulo', 'No comprar a un trabajador', dur=3.2, p=dict(lineas=['NO COMPRAR A NADIE.', ('ENTRAR EN EL SISTEMA', RED)], y=330, size=110, stagger=0.8)),
        V('sello', 'el plan se frustró antes', dur=2.4, p=dict(texto='EL PLAN FALLÓ', y=540, color=RED, rot=-5)),
        V('etiqueta', 'No consta que entrara', dur=4, p=dict(texto='NO CONSTA NINGÚN CARGAMENTO · SEGÚN EL INDEPENDIENTE')),
        V('capitulo', 'Luego está el dinero', dur=2.0, p=dict(num='CAPÍTULO 2', titulo='EL DINERO')),
        V('numero', 'cobrando una comisión', dur=2.8, p=dict(n='3 %', pie='COMISIÓN POR CAMBIAR EFECTIVO A CRIPTO · SEGÚN LO PUBLICADO', size=280)),
        V('ficha', '¿Y ahora qué?', hasta='Pero el caso deja una pregunta',
          p=dict(titulo='SITUACIÓN JUDICIAL', campos=[('Jueza', 'María Tardón · Audiencia Nacional'), ('Nueva pieza', 'narcotráfico y falsedad documental'),
                                                      ('Situación', 'prisión provisional · sin juicio')], sello='NO ES UNA SENTENCIA', stagger=1.4)),
        V('rotulo', '¿cuántos sistemas parecidos', dur=3.0, p=dict(lineas=['¿CUÁNTOS SISTEMAS', ('ESTÁN IGUAL?', YEL)], y=330, size=120, stagger=0.5)),
        V('encuesta', 'La pregunta para ti', hasta='Y aquí tienes el primer vídeo',
          p=dict(titulo='¿CAMBIAR CÓMO SE PROTEGEN LOS PUERTOS?', ops=[('A', 'Sí'), ('B', 'No')])),
        V('pantalla_final', 'Y aquí tienes el primer vídeo', dur=30),
    ]
    on = t('por qué, según la investigación'); abre = t('el plan se frustró antes')
    for e in ev:
        if e['tipo'] == 'candado':
            e['p']['abre'] = abre - on; e['dur'] = abre - on + 4.0
    CAPS = ['EL PUERTO', 'EL DINERO']
    for i, c in enumerate([e for e in ev if e['tipo'] == 'capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], dur=3.0, p=dict(caps=CAPS, actual=i)))
    musica = [('Un móvil. Una celda', 'gancho'), ('Esto es Código Mafia', 'sintonia'), ('Si no viste el primer', 'relato'),
              ('Ahora, el puerto', 'tension'), ('Pero hay un dato clave', 'serio'), ('Luego está el dinero', 'relato'),
              ('La pregunta para ti', 'serio'), ('Y aquí tienes el primer vídeo', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Un móvil. Una celda'), t('el plan se frustró antes')]
    return esc, ev, cues, golpes
