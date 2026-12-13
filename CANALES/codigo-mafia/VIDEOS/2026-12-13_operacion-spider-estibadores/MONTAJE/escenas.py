"""Escenas, eventos y música de «Operación Spider» (CM-I024), anclados a la locución.

Reglas: D-ESTUDIO-013/014/015/019 y AP-008: gancho en escena con el mejor material, planos ≤ 1,3 s en el primer minuto y medio,
bienvenida en una frase (logo), suscripción tras la primera respuesta (cap. 3), candado «¿QUIÉN CONTROLA LOS PUERTOS?» abierto
hasta el capítulo final. Ninguna pieza en planos seguidos, máx. 3 usos, ≥ 90 s entre usos, ningún plano > 2 s.
Sin manual (no se enseña cómo se saca droga de un contenedor). Prisión provisional: presunción de inocencia.
"""
import os, json
from motor import YEL, RED, WHT, GRN

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/marca_agua_codigo_mafia.png'))
REC = 'RECREACIÓN · IMAGEN GENERADA'
LLAMADAS = {}
CLAVES = []

VALENCIA = (-0.33, 39.45); BARCELONA = (2.17, 41.38); ALGECIRAS = (-5.45, 36.13); OVIEDO = (-5.84, 43.36); IBIZA = (1.43, 38.91)
AZUL = (120, 170, 210); GRIS = (195, 195, 205)

AFINES = {'puerto': ['contenedores', 'grua', 'barco'], 'contenedores': ['puerto', 'grua', 'camion'], 'grua': ['puerto', 'contenedores'],
          'barco': ['mar', 'puerto'], 'mar': ['barco', 'noche'], 'estibador': ['puerto', 'contenedores'], 'camion': ['contenedores', 'noche'],
          'oficina': ['papeles', 'corrupcion'], 'papeles': ['oficina', 'juzgado'], 'policia': ['noche', 'detenido'], 'detenido': ['policia', 'carcel'],
          'dinero': ['corrupcion', 'papeles'], 'droga': ['contenedores', 'policia'], 'juzgado': ['papeles', 'carcel'], 'carcel': ['juzgado', 'detenido'],
          'escucha': ['oficina', 'papeles'], 'camaras': ['puerto', 'noche'], 'valencia': ['puerto'], 'barcelona': ['puerto'], 'trufas': ['dinero'],
          'regalos': ['dinero', 'corrupcion'], 'corrupcion': ['dinero', 'oficina'], 'noche': ['puerto', 'policia']}
COMODIN = ['puerto', 'contenedores', 'grua', 'barco', 'estibador', 'noche', 'oficina', 'papeles', 'dinero', 'camion', 'mar', 'policia', 'camaras', 'corrupcion']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    ok = lambda x: os.path.exists(os.path.join(vid, 'MATERIAL', 'clips' if x['tipo'] == 'clip' else 'fotos', x['id'] + ('' if x['tipo'] == 'clip' else '.jpg')))
    return [dict(id=x['id'], temas=x['temas'], rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None) for x in cat if not x.get('vetado') and ok(x)]


RITMO = [('Nueve de diciembre. Agentes', 1.25), ('Uno de esos clanes', 1.7), ('Imagina el problema del narco', 1.8),
         ('Barcelona. Esa misma semana', 1.5), ('Te prometí mi respuesta', 1.9)]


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
        E('Nueve de diciembre. Agentes', ['policia', 'oficina', 'puerto'], tr='flash'),
        E('No buscan cocaína', ['papeles', 'oficina']),
        E('Porque, según la investigación, en esas', ['contenedores', 'puerto']),
        E('Un puesto de trabajo', ['estibador']),
        E('Sesenta mil euros. Ese', ['dinero', 'estibador']),
        E('¿Quién paga eso', ['dinero', 'corrupcion']),
        E('¿Y quién lo cobraba', ['oficina', 'puerto']),
        E('Y ese hombre era, además', ['barco', 'contenedores', 'grua']),
        E('Esa misma semana, en Barcelona', ['barcelona', 'droga']),
        E('Y hay un detalle de esta historia', ['estibador', 'detenido']),
        E('Así que la pregunta de este vídeo', ['puerto', 'noche', 'grua']),
        E('Esto es Código Mafia', ['puerto', 'noche']),
        # CAP 1
        E('Para entender esas oficinas', ['puerto', 'grua']),
        E('Septiembre de 2025', ['policia', 'noche']),
        E('Ochenta y un detenidos. Más', ['droga', 'policia']),
        E('Pero lo llamativo no es', ['estibador', 'camion', 'policia']),
        E('Según los informes de la investigación', ['puerto', 'contenedores']),
        E('Y por encima de ellos', ['dinero', 'barco']),
        E('Uno de esos clanes', ['estibador', 'puerto']),
        E('Los investigadores le atribuyen', ['papeles', 'trufas', 'regalos']),
        E('Ochenta y un detenidos. Parecía', ['policia', 'noche']),
        E('Pero los investigadores se quedaron', ['estibador', 'oficina']),
        # CAP 2
        E('Imagina el problema del narco', ['contenedores', 'barco']),
        E('Su cocaína ya ha llegado', ['contenedores', 'camaras', 'puerto']),
        E('Porque buena parte de la cocaína', ['barco', 'mar', 'contenedores']),
        E('Entonces, ¿quién puede moverse', ['camaras', 'grua']),
        E('La gente que trabaja allí', ['estibador']),
        E('No vamos a entrar en cómo', ['estibador', 'contenedores']),
        E('Ahora, el detalle que explica', ['dinero', 'estibador']),
        E('¿Ves el negocio', ['dinero', 'corrupcion']),
        E('Te lo pregunto ya', ['estibador', 'puerto']),
        E('Pero para vender una plaza', ['oficina', 'papeles']),
        # CAP 3
        E('Volvemos al nueve de diciembre', ['policia', 'oficina']),
        E('Es una parte nueva', ['policia', 'noche']),
        E('El objetivo está en el Centro', ['oficina', 'puerto']),
        E('Lo que investiga el juez', ['papeles', 'oficina']),
        E('Y aquí vuelven los sesenta', ['dinero']),
        E('En una conversación intervenida que publicó', ['escucha', 'dinero']),
        E('En otra, un sindicalista', ['escucha', 'corrupcion']),
        E('Y según la policía, un antiguo', ['oficina', 'corrupcion']),
        E('Insisto: son indicios', ['juzgado', 'papeles']),
        E('Pero los delitos que se investigan', ['juzgado', 'papeles']),
        E('Si quieres saber hasta dónde', ['oficina', 'noche']),
        # CAP 4
        E('Once de diciembre. Trece', ['juzgado']),
        E('Nueve salen en libertad', ['juzgado', 'papeles']),
        E('Cuatro van a prisión provisional', ['carcel', 'detenido']),
        E('El gerente del Centro Portuario', ['oficina', 'carcel']),
        E('Y Gustavo Ferrer', ['barco', 'contenedores', 'grua']),
        E('Ojo, porque esto es importante', ['juzgado', 'papeles']),
        E('Pero piensa en lo que significa', ['puerto', 'carcel']),
        E('Y no fue la única detención', ['policia', 'mar']),
        E('Hasta aquí, Valencia', ['valencia', 'puerto']),
        # CAP 5
        E('Barcelona. Esa misma semana', ['barcelona', 'puerto']),
        E('La Guardia Civil, los Mossos', ['policia', 'noche']),
        E('Cinco organizaciones desmanteladas', ['droga', 'policia']),
        E('¿Y quién había dentro', ['estibador', 'camion']),
        E('Según Aduanas, unos quince', ['estibador', 'detenido']),
        E('Dos puertos. La misma semana', ['contenedores', 'puerto']),
        E('Ya no parece casualidad', ['grua', 'noche']),
        E('Pero si el narco ya no', ['contenedores', 'camaras']),
        # CAP 6
        E('Te prometí mi respuesta', ['puerto', 'grua']),
        E('Los puertos de España no', ['policia', 'droga', 'carcel']),
        E('Pero la operación Spider enseña', ['estibador', 'puerto']),
        E('¿Te acuerdas del estibador', ['estibador', 'oficina']),
        E('Ahora, la otra cara', ['estibador', 'puerto', 'contenedores']),
        E('Así que te devuelvo la pregunta', ['puerto', 'grua']),
        E('Y si quieres ver cómo un policía', ['puerto', 'noche', 'contenedores', 'grua', 'barco', 'mar', 'estibador'], oscuro=0.35),
    ]
    esc = ritmo(esc)

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    r = lambda ancla, base: t(ancla, t(base)) - t(base)
    ev = [
        # GANCHO
        V('sello', 'No buscan cocaína', dur=1.8, p=dict(texto='BUSCAN PAPELES', y=540, color=YEL, rot=-5)),
        V('rotulo', 'Un puesto de trabajo', dur=2.0, p=dict(lineas=['ALGO MÁS VALIOSO:', ('UN PUESTO DE TRABAJO', YEL)], y=330, size=110, stagger=0.3)),
        V('numero', 'Sesenta mil euros. Ese', dur=2.4, p=dict(n='60.000 €', pie='POR UNA PLAZA DE ESTIBADOR', size=330)),
        V('etiqueta', 'Ese es el precio que aparece', dur=4, p=dict(texto='SEGÚN UNA CONVERSACIÓN INTERVENIDA · INVESTIGACIÓN EN CURSO', color=YEL)),
        V('sello', 'entra en prisión provisional', dur=2.0, p=dict(texto='PRISIÓN PROVISIONAL', y=540, color=RED, rot=-6)),
        V('nombre', 'Y ese hombre era, además', dur=4.5, p=dict(nombre='VICEPRESIDENTE DE CSP SPAIN', cargo='Filial de Cosco · presidía el Centro Portuario de Empleo')),
        V('numero', 'cinco toneladas de cocaína', dur=2.0, p=dict(n='5.000 kg', pie='PUERTO DE BARCELONA', size=330)),
        V('rotulo', 'Un hombre al que la policía', dur=4.5, p=dict(lineas=['DETENIDO EN 2020.', 'DETENIDO EN 2022.', ('SEGUÍA TRABAJANDO DENTRO.', RED)], y=290, size=100, stagger=1.2)),
        V('candado', 'Al final te doy mi respuesta', p=dict(texto='¿QUIÉN CONTROLA LOS PUERTOS?')),
        V('logo', 'Esto es Código Mafia', dur=2.4, off=-0.1, p=dict(ruta=LOGO)),
        # CAP 1
        V('capitulo', 'Para entender esas oficinas', dur=2.0, p=dict(num='CAPÍTULO 1', titulo='LA ARAÑA')),
        V('etiqueta', 'Septiembre de 2025', dur=4, p=dict(texto='OPERACIÓN SPIDER · FASE 1 · SEPTIEMBRE 2025 · POLICÍA NACIONAL', color=YEL)),
        V('evidencias', 'Ochenta y un detenidos. Más', hasta='Según los informes de la investigación',
          p=dict(titulo='SPIDER · FASE 1', cols=5, items=[('81', 'detenidos'), ('4,5 t', 'cocaína'), ('17', 'portuarios'), ('9', 'camioneros'), ('1', 'guardia civil')],
                 tiempos=[r(x, 'Ochenta y un detenidos. Más') for x in ['Ochenta', 'Más de cuatro', 'Diecisiete', 'Nueve camioneros', 'Y un guardia civil']])),
        V('flujo', 'Según los informes de la investigación', hasta='Uno de esos clanes',
          p=dict(titulo='SEGÚN LA INVESTIGACIÓN', nodos=[('CLAN 1', 'persona'), ('CÁRTEL', 'empresa'), ('CLAN 2', 'persona')],
                 pasos=[(1, 0, 'DINERO', r('Y por encima de ellos', 'Según los informes de la investigación') + 0.8),
                        (1, 2, 'DINERO', r('Los que ponían el dinero', 'Según los informes de la investigación'))])),
        V('etiqueta', 'lo que los investigadores llaman el cártel', dur=4, p=dict(texto='«CÁRTEL DE LOS BALCANES», SEGÚN LOS INVESTIGADORES')),
        V('ficha', 'Uno de esos clanes, siempre', hasta='Ochenta y un detenidos. Parecía',
          p=dict(titulo='JEFE DE UN CLAN (SEGÚN LA INVESTIGACIÓN)', campos=[('Oficio', 'estibador'), ('Detenido', 'en 2020 y en 2022'), ('Empresas', 'a nombre de testaferros'),
                                                                          ('Terrenos', 'trufas en Castellón'), ('Regalos', 'a altos cargos del puerto')],
                 sello='PRESUNTO', stagger=1.4)),
        V('rotulo', 'Pero los investigadores se quedaron', dur=3.6, p=dict(lineas=['¿CÓMO ENTRARON', ('A TRABAJAR DENTRO?', YEL)], y=330, size=120, stagger=0.5)),
        # CAP 2
        V('capitulo', 'Imagina el problema del narco', dur=2.0, p=dict(num='CAPÍTULO 2', titulo='¿POR QUÉ UN ESTIBADOR?')),
        V('mapa3', 'Y la agencia europea de drogas', hasta='Entonces, ¿quién puede moverse',
          p=dict(cam=[(0, -2.5, 39.5, 12), (2.0, -1.8, 39.2, 10)], titulo='TOP 10 DE EUROPA EN COCAÍNA INCAUTADA', sub='según la agencia europea de drogas (EUDA)', titulo_der=True, titulo_y=800,
                 puntos=[(*VALENCIA, 'VALENCIA', 0.4), (*BARCELONA, 'BARCELONA', 0.9), (*ALGECIRAS, 'ALGECIRAS', 1.4)])),
        V('sello', 'una llave que se puede comprar', dur=2.0, p=dict(texto='SE PUEDE COMPRAR', y=540, color=RED, rot=-5)),
        V('evidencias', 'Ahora, el detalle que explica', hasta='Para el narco, meter',
          p=dict(titulo='LAS CUENTAS', cols=3, items=[('4.000–8.000 €', 'brutos al mes'), ('60.000 €', 'la plaza'), ('1–2 años', 'de sueldo')],
                 tiempos=[r(x, 'Ahora, el detalle que explica') for x in ['Un estibador puede', 'sesenta mil', 'la plaza se paga']])),
        V('etiqueta', 'según la consultora Randstad', dur=3.5, p=dict(texto='SUELDO: DATOS DE RANDSTAD (CITADOS POR INFOBAE)')),
        V('rotulo', 'no es un gasto', dur=2.6, p=dict(lineas=['NO ES UN GASTO.', ('ES UNA INVERSIÓN.', YEL)], y=330, size=120, stagger=0.5)),
        V('encuesta', 'Te lo pregunto ya', hasta='Pero para vender una plaza',
          p=dict(titulo='¿SE PUEDE EVITAR?', ops=[('A', 'Sí, con más controles'), ('B', 'No: siempre hay un precio')])),
        # CAP 3
        V('capitulo', 'Volvemos al nueve de diciembre', dur=2.0, p=dict(num='CAPÍTULO 3', titulo='¿QUIÉN VENDÍA LAS PLAZAS?')),
        V('mapa3', 'Es una parte nueva', hasta='El objetivo está en el Centro',
          p=dict(cam=[(0, -3.0, 40.0, 11), (2.0, -2.5, 40.0, 10)], titulo='SPIDER · FASE 2', sub='33 detenidos · causa secreta', titulo_der=True, titulo_y=800,
                 puntos=[(*VALENCIA, 'VALENCIA', 0.5), (*OVIEDO, 'OVIEDO', 1.0), (*ALGECIRAS, 'ALGECIRAS', 1.5)])),
        V('nombre', 'El objetivo está en el Centro', dur=5, p=dict(nombre='CENTRO PORTUARIO DE EMPLEO', cargo='Por aquí se contrata a los estibadores de Valencia')),
        V('lista', 'Lo que investiga el juez', hasta='Y aquí vuelven los sesenta',
          p=dict(titulo='LO QUE INVESTIGA EL JUEZ', items=[('Selección manipulada', True), ('Documentos falsificados', True), ('Pagos', True)],
                 tiempos=[r(x, 'Lo que investiga el juez') for x in ['si se manipuló', 'Con documentos', 'Y con pagos']])),
        V('numero', 'Y aquí vuelven los sesenta', dur=2.2, p=dict(n='60.000 €', pie='¿EL PRECIO DE UNA PLAZA?', size=330)),
        V('etiqueta', 'En una conversación intervenida que publicó', dur=5, p=dict(texto='CONVERSACIÓN INTERVENIDA · PUBLICADA POR ELDIARIO.ES', color=YEL)),
        V('etiqueta', 'Insisto: son indicios', dur=4, p=dict(texto='CAUSA SECRETA · NADIE HA SIDO JUZGADO · PRESUNCIÓN DE INOCENCIA')),
        V('lista', 'Pero los delitos que se investigan', hasta='Si quieres saber hasta dónde',
          p=dict(titulo='DELITOS QUE SE INVESTIGAN', items=[('Organización criminal', True), ('Corrupción entre particulares', True), ('Falsedad documental', True)],
                 tiempos=[r(x, 'Pero los delitos que se investigan') for x in ['organización criminal', 'corrupción entre', 'falsedad documental']])),
        # CAP 4
        V('capitulo', 'Once de diciembre. Trece', dur=2.0, p=dict(num='CAPÍTULO 4', titulo='¿HASTA DÓNDE LLEGABA?')),
        V('evidencias', 'Nueve salen en libertad', hasta='El gerente del Centro Portuario',
          p=dict(titulo='ANTE EL JUEZ · 11 DE DICIEMBRE', cols=3, items=[('13', 'ante el juez'), ('9', 'en libertad'), ('4', 'prisión sin fianza')],
                 tiempos=[0.0, 0.4, r('Cuatro van a prisión', 'Nueve salen en libertad')])),
        V('lista', 'El gerente del Centro Portuario', hasta='Y Gustavo Ferrer',
          p=dict(titulo='EN PRISIÓN PROVISIONAL', items=[('Gerente del Centro de Empleo', True), ('Miembro del comité de empresa', True), ('Responsable sindical en Levante', True)],
                 tiempos=[r(x, 'El gerente del Centro Portuario') for x in ['El gerente', 'Un miembro', 'El responsable']])),
        V('nombre', 'Y Gustavo Ferrer', dur=6.5, p=dict(nombre='GUSTAVO FERRER', cargo='Presidía el Centro Portuario de Empleo · vicepresidente de CSP Spain (Cosco)')),
        V('etiqueta', 'Ojo, porque esto es importante', dur=4, p=dict(texto='PRISIÓN PROVISIONAL · NO CONDENADO', color=YEL)),
        V('ficha', 'Y la empresa dijo el domingo', hasta='Pero piensa en lo que significa',
          p=dict(titulo='COMUNICADO DE CSP SPAIN · 13 DE DICIEMBRE', campos=[('Lo investigado', 'su papel en el Centro de Empleo'), ('En la empresa', 'suspendido temporalmente'),
                                                                           ('Centro de Empleo', 'pide su sustitución'), ('Justicia', 'dice que colabora')],
                 sello='SEGÚN LA EMPRESA', stagger=1.6)),
        V('rotulo', 'Pero piensa en lo que significa', dur=4.0, p=dict(lineas=['QUIEN PRESIDÍA LA CONTRATACIÓN,', ('EN PRISIÓN PROVISIONAL', RED)], y=330, size=100, stagger=0.8)),
        V('etiqueta', 'Su organización niega', dur=5, p=dict(texto='SU SINDICATO NIEGA CUALQUIER PARTICIPACIÓN')),
        # CAP 5
        V('capitulo', 'Barcelona. Esa misma semana', dur=2.0, p=dict(num='CAPÍTULO 5', titulo='¿Y BARCELONA?')),
        V('etiqueta', 'La Guardia Civil, los Mossos', dur=4, p=dict(texto='GUARDIA CIVIL · MOSSOS D\'ESQUADRA · VIGILANCIA ADUANERA', color=YEL)),
        V('evidencias', 'Cinco organizaciones desmanteladas', hasta='¿Y quién había dentro',
          p=dict(titulo='PUERTO DE BARCELONA', cols=4, items=[('5', 'organizaciones'), ('52', 'detenidos'), ('~5.000 kg', 'cocaína'), ('~300 M€', 'según EFE')],
                 tiempos=[r(x, 'Cinco organizaciones desmanteladas') for x in ['Cinco', 'Cincuenta', 'Unos cinco mil', 'Según EFE']])),
        V('contador', 'unos quince estibadores', dur=2.6, p=dict(n=15, sufijo=' ESTIBADORES', pie='IMPLICADOS, SEGÚN ADUANAS · 8 DETENIDOS', size=170, y=250, dur=0.6)),
        V('mapa3', 'Dos puertos. La misma semana', hasta='Ya no parece casualidad',
          p=dict(cam=[(0, 0.5, 40.4, 7), (1.6, 0.9, 40.4, 6)], titulo='DOS PUERTOS · LA MISMA SEMANA',
                 puntos=[(*VALENCIA, 'VALENCIA', 0.3), (*BARCELONA, 'BARCELONA', 0.8)])),
        V('rotulo', 'Ya no parece casualidad', dur=3.0, p=dict(lineas=['NO ES CASUALIDAD.', ('ES UN MÉTODO.', YEL)], y=330, size=130, stagger=0.7)),
        # CAP 6
        V('capitulo', 'Te prometí mi respuesta', dur=2.0, p=dict(num='CAPÍTULO 6', titulo='¿QUIÉN CONTROLA LOS PUERTOS?')),
        V('rotulo', 'El narco ha entendido', dur=4.2, p=dict(lineas=['NO CONTROLA EL PUERTO.', ('CONTROLA QUIÉN ENTRA.', YEL)], y=330, size=120, stagger=1.2)),
        V('rotulo', '¿Te acuerdas del estibador', dur=3.6, p=dict(lineas=['DETENIDO EN 2020 Y 2022…', ('Y SEGUÍA DENTRO', RED)], y=330, size=110, stagger=1.0)),
        V('contador', 'Hay unos ocho mil estibadores', dur=3.0, p=dict(n=8000, sufijo='', pie='ESTIBADORES EN ESPAÑA · LA INMENSA MAYORÍA, AJENOS A ESTO', size=200, y=250, dur=0.8)),
        V('encuesta', 'Así que te devuelvo la pregunta', hasta='Y si quieres ver cómo un policía',
          p=dict(titulo='SI PUDIERAS CAMBIAR UNA COSA…', ops=[('A', 'Cambiar cómo se elige quién entra'), ('B', 'Nada: siempre habrá un precio')])),
        V('pantalla_final', 'Y si quieres ver cómo un policía', dur=30),
    ]
    on = t('Al final te doy mi respuesta'); abre = t('Te prometí mi respuesta')
    for e in ev:
        if e['tipo'] == 'candado':
            e['p']['abre'] = abre - on; e['dur'] = abre - on + 4.0
    CAPS = ['LA ARAÑA', 'EL ESTIBADOR', 'LAS PLAZAS', 'EL VICEPRESIDENTE', 'BARCELONA', 'EL DEBATE']
    caps = [e for e in ev if e['tipo'] == 'capitulo']
    for i, c in enumerate(caps):
        ev.append(dict(tipo='progreso', en=c['en'], dur=3.0, p=dict(caps=CAPS, actual=i)))

    musica = [
        ('Nueve de diciembre. Agentes', 'gancho'), ('Esto es Código Mafia', 'sintonia'), ('Para entender esas oficinas', 'relato'),
        ('Uno de esos clanes', 'tension'), ('Imagina el problema del narco', 'relato'), ('Te lo pregunto ya', 'suave'),
        ('Volvemos al nueve de diciembre', 'tension'), ('Once de diciembre. Trece', 'serio'), ('Ojo, porque esto es importante', 'suave'),
        ('Barcelona. Esa misma semana', 'tension'), ('Te prometí mi respuesta', 'relato'), ('Ahora, la otra cara', 'suave'),
        ('Y si quieres ver cómo un policía', 'final'),
    ]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Un puesto de trabajo'), t('entra en prisión provisional'), t('Cuatro van a prisión provisional')]
    return esc, ev, cues, golpes
