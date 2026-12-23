"""Escenas de «Narcolanchas contra la Guardia Civil en el Guadalquivir». Presunción de inocencia; sin manual."""
import os, json
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_agua_codigo_mafia.png'))
LLAMADAS = {}
CLAVES = []
AZNALCAZAR = (-6.27, 37.30); LEBRIJA = (-6.07, 36.92); DESEMB = (-6.36, 36.79); BARBATE = (-5.92, 36.19)

AFINES = {'rio': ['marismas', 'lancha'], 'marismas': ['rio'], 'lancha': ['rio', 'mar'], 'mar': ['lancha'], 'helicoptero': ['noche'],
          'policia': ['noche'], 'noche': ['policia', 'rio'], 'justicia': ['prision'], 'prision': ['justicia'], 'puerto': ['mar']}
COMODIN = ['rio', 'lancha', 'marismas', 'mar', 'noche']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    ok = lambda x: os.path.exists(os.path.join(vid, 'MATERIAL', 'clips' if x['tipo'] == 'clip' else 'fotos', x['id'] + ('' if x['tipo'] == 'clip' else '.jpg')))
    return [dict(id=x['id'], temas=x['temas'], rec=None) for x in cat if not x.get('vetado') and ok(x)]


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, **k)
    esc = [
        E('Disparos contra la Guardia Civil', ['noche', 'policia'], tr='flash', plano=1.1),
        E('En un río. En España', ['rio'], plano=1.2),
        E('Enero de dos mil veintiséis', ['marismas', 'rio'], plano=1.4),
        E('Cuando los agentes se identificaron', ['lancha', 'noche'], oscuro=0.35, plano=1.3),
        E('Y no fue el último choque', ['lancha', 'rio'], plano=1.5),
        E('Esto es Código Mafia', ['rio']),
        E('Primero, el tiroteo', ['policia', 'noche'], plano=1.6),
        E('Intervinieron el Grupo', ['helicoptero', 'policia'], plano=1.5),
        E('Resultado: cuatro detenidos', ['lancha', 'justicia'], plano=1.7),
        E('Si te interesan estas historias', ['rio', 'marismas']),
        E('Porque lo que vino después', ['lancha', 'mar'], plano=1.4),
        E('Veintidós de octubre', ['rio', 'lancha'], plano=1.5),
        E('Y un mes después', ['noche', 'rio']),
        E('Madrugada del veintiséis', ['noche', 'lancha', 'rio'], plano=1.5),
        E('La lancha se lleva la peor parte', ['mar', 'lancha'], plano=1.6),
        E('Los cuatro fueron detenidos', ['justicia', 'prision']),
        E('¿Por qué preocupa tanto?', ['puerto', 'mar'], oscuro=0.35),
        E('Tres enfrentamientos en un año', ['rio', 'lancha', 'noche']),
        E('La pregunta para ti', ['rio', 'marismas']),
        E('Y si quieres ver cómo entra', ['rio', 'lancha', 'mar', 'puerto', 'noche'], oscuro=0.35),
    ]
    for e in esc:
        e.setdefault('plano', 1.9)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    r = lambda ancla, base: t(ancla, t(base)) - t(base)
    ev = [
        V('rotulo', 'Disparos contra la Guardia Civil', dur=2.4, p=dict(lineas=['DISPAROS CONTRA', ('LA GUARDIA CIVIL', RED)], y=330, size=130, stagger=0.4)),
        V('sello', 'En un río. En España', dur=1.8, p=dict(texto='EN UN RÍO', y=540, color=RED, rot=-5)),
        V('mapa3', 'Enero de dos mil veintiséis', hasta='Y no fue el último choque',
          p=dict(cam=[(0, -6.1, 37.0, 2.6), (2.0, -6.1, 37.0, 2.4)], titulo='GUADALQUIVIR', sub='enero de 2026', titulo_der=True, titulo_y=820,
                 puntos=[(*AZNALCAZAR, 'AZNALCÁZAR · DISPAROS', 0.3)])),
        V('candado', 'el detalle más increíble', p=dict(texto='¿QUIÉN LOS SALVÓ?')),
        V('logo', 'Esto es Código Mafia', dur=2.4, off=-0.1, p=dict(ruta=LOGO)),
        V('capitulo', 'Primero, el tiroteo', dur=2.0, p=dict(num='CAPÍTULO 1', titulo='LOS DISPAROS')),
        V('evidencias', 'Resultado: cuatro detenidos', hasta='Si te interesan estas historias',
          p=dict(titulo='ENERO · AZNALCÁZAR', cols=3, items=[('4', 'detenidos'), ('2', 'lanchas'), ('3', 'agentes, lesiones leves')],
                 tiempos=[0.2, r('y dos lanchas', 'Resultado: cuatro detenidos'), r('Tres agentes', 'Resultado: cuatro detenidos')])),
        V('rotulo', 'ya no disparaban', dur=2.6, p=dict(lineas=['YA NO DISPARABAN.', ('EMBESTÍAN.', RED)], y=330, size=130, stagger=0.6)),
        V('capitulo', 'Veintidós de octubre', dur=2.0, p=dict(num='CAPÍTULO 2', titulo='LAS EMBESTIDAS')),
        V('numero', 'Hay agentes heridos y cinco', dur=2.6, p=dict(n='5', pie='DETENIDOS · 22 DE OCTUBRE', size=300)),
        V('mapa3', 'Madrugada del veintiséis', hasta='La lancha se lleva la peor parte',
          p=dict(cam=[(0, -6.2, 36.95, 2.2), (2.0, -6.2, 36.95, 2.0)], titulo='DOS EMBESTIDAS', sub='octubre y noviembre de 2026', titulo_der=True, titulo_y=820,
                 puntos=[(*LEBRIJA, 'NOV · LEBRIJA', 0.3), (*DESEMB, 'OCT · DESEMBOCADURA', 0.8)])),
        V('sello', 'tuvieron que rescatarlos', dur=2.4, p=dict(texto='LOS SALVARON ELLOS', y=540, color=RED, rot=-5)),
        V('lista', 'Los cuatro fueron detenidos', hasta='¿Por qué preocupa tanto?',
          p=dict(titulo='DE QUÉ SE LES ACUSA', items=[('Contrabando', True), ('Sustancias inflamables', True), ('Daños y desobediencia', True), ('PIRATERÍA', True)],
                 tiempos=[r(x, 'Los cuatro fueron detenidos') for x in ['contrabando', 'transporte de sustancias', 'daños', 'piratería']])),
        V('etiqueta', '¿Por qué preocupa tanto?', dur=6, p=dict(texto='BARBATE, FEBRERO DE 2024: DOS GUARDIAS CIVILES MUERTOS', color=YEL)),
        V('evidencias', 'Tres enfrentamientos en un año', hasta='La pregunta para ti',
          p=dict(titulo='2026 · GUADALQUIVIR', cols=3, items=[('ENERO', 'disparos'), ('OCTUBRE', 'embestida'), ('NOVIEMBRE', 'embestida')], tiempos=[0.2, 0.8, 1.4])),
        V('etiqueta', 'Y nadie ha sido juzgado', dur=4, p=dict(texto='SIN JUICIO · PRESUNCIÓN DE INOCENCIA')),
        V('encuesta', 'La pregunta para ti', hasta='Y si quieres ver cómo entra',
          p=dict(titulo='¿MÁS MEDIOS CONTRA LAS NARCOLANCHAS?', ops=[('A', 'Sí'), ('B', 'No')])),
        V('pantalla_final', 'Y si quieres ver cómo entra', dur=30),
    ]
    on = t('el detalle más increíble'); abre = t('tuvieron que rescatarlos')
    for e in ev:
        if e['tipo'] == 'candado':
            e['p']['abre'] = abre - on; e['dur'] = abre - on + 4.0
    CAPS = ['LOS DISPAROS', 'LAS EMBESTIDAS']
    for i, c in enumerate([e for e in ev if e['tipo'] == 'capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], dur=3.0, p=dict(caps=CAPS, actual=i)))
    musica = [('Disparos contra la Guardia Civil', 'gancho'), ('Esto es Código Mafia', 'sintonia'), ('Primero, el tiroteo', 'tension'),
              ('Veintidós de octubre', 'tension'), ('¿Por qué preocupa tanto?', 'serio'), ('La pregunta para ti', 'serio'),
              ('Y si quieres ver cómo entra', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Disparos contra la Guardia Civil'), t('ya no disparaban'), t('tuvieron que rescatarlos')]
    return esc, ev, cues, golpes
