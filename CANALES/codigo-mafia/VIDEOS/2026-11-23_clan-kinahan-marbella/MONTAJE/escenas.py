"""Escenas de «Kinahan: el cártel irlandés de la Costa del Sol». Presunción de inocencia; sin la persona desaparecida."""
import os, json
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_agua_codigo_mafia.png'))
LLAMADAS = {}
CLAVES = []
DUBLIN = (-6.26, 53.35); MARBELLA = (-4.88, 36.51); DUBAI = (55.27, 25.20)

AFINES = {'dublin': ['irlanda', 'noche'], 'irlanda': ['dublin'], 'marbella': ['costa'], 'costa': ['marbella'], 'dubai': ['avion'], 'avion': ['dubai', 'aeropuerto'],
          'aeropuerto': ['avion'], 'boxeo': ['noche'], 'policia': ['noche'], 'carcel': ['policia'], 'dinero': ['marbella'], 'armas': ['policia'], 'noche': ['dublin'], 'madrid': ['policia']}
COMODIN = ['marbella', 'costa', 'dublin', 'noche', 'dubai']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    ok = lambda x: os.path.exists(os.path.join(vid, 'MATERIAL', 'clips' if x['tipo'] == 'clip' else 'fotos', x['id'] + ('' if x['tipo'] == 'clip' else '.jpg')))
    return [dict(id=x['id'], temas=x['temas'], rec=None) for x in cat if not x.get('vetado') and ok(x)]


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, **k)
    esc = [
        E('Cinco millones de dólares', ['dinero'], tr='flash', plano=1.2),
        E('Y durante años, su familia', ['marbella'], plano=1.3),
        E('Se llama Daniel Kinahan', ['dubai'], plano=1.4),
        E('Hoy te cuento cómo', ['costa', 'marbella'], plano=1.6),
        E('Esto es Código Mafia', ['marbella']),
        E('Empecemos por el principio', ['dublin', 'irlanda'], plano=1.7),
        E('En mayo de dos mil diez', ['policia', 'marbella'], plano=1.7),
        E('Parecía el final', ['carcel', 'madrid'], oscuro=0.35),
        E('Si te interesan estas historias', ['costa']),
        E('Y ahora, la guerra', ['dublin', 'noche']),
        E('Febrero de dos mil dieciséis', ['boxeo', 'dublin'], plano=1.5),
        E('Lo que vino después', ['noche', 'dublin'], oscuro=0.35),
        E('En dos mil veintidós, Estados', ['dinero'], plano=1.7),
        E('Ese mismo año, en la Costa', ['costa', 'dinero', 'policia']),
        E('Dubái. Daniel Kinahan', ['dubai'], plano=1.5),
        E('En agosto, extraditado', ['avion', 'irlanda'], plano=1.6),
        E('¿Y Marbella?', ['marbella', 'policia', 'armas'], plano=1.7),
        E('El jefe está en una cárcel', ['carcel', 'costa']),
        E('La pregunta para ti', ['marbella', 'costa']),
        E('Y si quieres ver otra mafia', ['marbella', 'costa', 'dublin', 'dubai', 'noche'], oscuro=0.35),
    ]
    for e in esc:
        e.setdefault('plano', 1.9)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    r = lambda ancla, base: t(ancla, t(base)) - t(base)
    ev = [
        V('numero', 'Cinco millones de dólares', dur=2.6, p=dict(n='5 M$', pie='RECOMPENSA DE EE. UU. (2022)', size=280)),
        V('rotulo', 'Y durante años, su familia', dur=2.4, p=dict(lineas=['SU BASE:', ('MARBELLA', YEL)], y=330, size=170, stagger=0.3)),
        V('nombre', 'Se llama Daniel Kinahan', dur=2.6, p=dict(nombre='DANIEL KINAHAN', cargo='detenido en Dubái (abril de 2026) · niega ser jefe criminal')),
        V('candado', 'por qué la historia no ha terminado', p=dict(texto='¿Y MARBELLA?')),
        V('logo', 'Esto es Código Mafia', dur=2.4, off=-0.1, p=dict(ruta=LOGO)),
        V('capitulo', 'Empecemos por el principio', dur=2.0, p=dict(num='CAPÍTULO 1', titulo='LA COSTA DEL SOL')),
        V('evidencias', 'En mayo de dos mil diez', hasta='Si te interesan estas historias',
          p=dict(titulo='OPERACIÓN SHOVEL · 2010', cols=3, items=[('+30', 'detenidos'), ('archivado', 'blanqueo'), ('1', 'pasaporte falso')], tiempos=[0.2, 3.5, 6.0])),
        V('capitulo', 'Y ahora, la guerra', dur=2.0, p=dict(num='CAPÍTULO 2', titulo='LA GUERRA')),
        V('numero', 'Lo que vino después', dur=3.0, p=dict(n='18', pie='MUERTOS EN LA GUERRA DE CLANES · SEGÚN LA PRENSA IRLANDESA', size=300)),
        V('etiqueta', 'Ese mismo año, en la Costa', dur=5, p=dict(texto='JOHNNY MORRISSEY · DETENIDO EN LA COSTA DEL SOL (2022)', color=YEL)),
        V('flujo', 'Dubái. Daniel Kinahan', hasta='¿Y Marbella?',
          p=dict(titulo='2026', nodos=[('DUBÁI · ABRIL', 'persona'), ('DUBLÍN · AGOSTO', 'empresa'), ('PRISIÓN · SIN JUICIO', 'empresa')],
                 pasos=[(0, 1, 'EXTRADITADO', r('En agosto, extraditado', 'Dubái. Daniel Kinahan')), (1, 2, 'ACUSADO', r('Allí está acusado', 'Dubái. Daniel Kinahan'))])),
        V('sello', '¿Y Marbella?', dur=2.0, p=dict(texto='¿Y MARBELLA?', y=540, color=RED, rot=-5)),
        V('evidencias', 'Según la prensa local, en noviembre', hasta='El jefe está en una cárcel',
          p=dict(titulo='COSTA DEL SOL · NOVIEMBRE 2026', cols=2, items=[('5', 'detenidos'), ('armas', 'de guerra')], tiempos=[1.5, 7.0])),
        V('etiqueta', 'Todos tienen derecho', dur=4, p=dict(texto='PRESUNCIÓN DE INOCENCIA · SIN JUICIO')),
        V('encuesta', 'La pregunta para ti', hasta='Y si quieres ver otra mafia',
          p=dict(titulo='¿SE ACABA SU RED EN ESPAÑA?', ops=[('A', 'Sí'), ('B', 'No')])),
        V('pantalla_final', 'Y si quieres ver otra mafia', dur=30),
    ]
    on = t('por qué la historia no ha terminado'); abre = t('¿Y Marbella?')
    for e in ev:
        if e['tipo'] == 'candado':
            e['p']['abre'] = abre - on; e['dur'] = abre - on + 4.0
    CAPS = ['LA COSTA DEL SOL', 'LA GUERRA']
    for i, c in enumerate([e for e in ev if e['tipo'] == 'capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], dur=3.0, p=dict(caps=CAPS, actual=i)))
    musica = [('Cinco millones de dólares', 'gancho'), ('Esto es Código Mafia', 'sintonia'), ('Empecemos por el principio', 'relato'),
              ('Y ahora, la guerra', 'tension'), ('Dubái. Daniel Kinahan', 'tension'), ('¿Y Marbella?', 'serio'),
              ('La pregunta para ti', 'serio'), ('Y si quieres ver otra mafia', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Cinco millones de dólares'), t('Dubái. Daniel Kinahan'), t('¿Y Marbella?')]
    return esc, ev, cues, golpes
