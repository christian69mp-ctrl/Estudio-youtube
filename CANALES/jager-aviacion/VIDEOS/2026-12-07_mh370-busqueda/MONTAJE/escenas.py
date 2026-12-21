"""Escenas de «MH370: el avión que siguió volando 7 horas» (Jager Aviación, 21/12/2026).

Puertas de la corrección de Jager del 21/12:
- gancho en el segundo 0 (la etiqueta del radar que se apaga);
- pago parcial antes del 0:30;
- una animación por frase, ninguna pantalla quieta más de 3–4 s;
- segundo gancho en el satélite.
Avión genérico (777 sin librea real); mapas y arcos son esquemas rotulados. No se nombra a los pilotos.
"""
import os, json
import estilo_ja as J
import vuelo_ja as V

REC = 'RECREACIÓN · IMAGEN GENERADA'
AFINES = {'oceano': ['barco', 'fondo'], 'barco': ['oceano'], 'fondo': ['oceano'], 'avion': ['oceano', 'aeropuerto'],
          'aeropuerto': ['avion', 'control'], 'cabina': ['control', 'avion'], 'control': ['radar', 'cabina'], 'radar': ['control'],
          'satelite': ['oceano'], 'playa': ['oceano'], 'recuerdo': ['oceano', 'playa'], 'informe': ['control']}
COMODIN = ['oceano', 'avion']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    rv = os.path.join(vid, 'MATERIAL', 'revision.json')
    rv = json.load(open(rv)) if os.path.exists(rv) else {'descartes': [], 'retemas': {}}
    fuera = set(rv['descartes'])
    return [dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None)
            for x in cat if x['id'] not in fuera and not x.get('descartado')]


CAPS = ['FRASE', 'GIRO', 'ARCOS', 'FONDO', 'INFOR']


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, plano=k.pop('plano', 1.7), **k)
    esc = [
        E('Este punto es un Boeing', ['radar', 'control'], plano=1.4, tr='blanco'),
        E('Pero no se estrelló esa noche', ['avion', 'oceano']),
        E('Y el seis de diciembre, un barco', ['barco', 'oceano']),
        E('Si te gustan los casos', ['avion', 'oceano']),
        E('Ocho de marzo de dos mil catorce', ['aeropuerto', 'avion'], tr='logo'),
        E('Cuarenta minutos después', ['cabina', 'control']),
        E('El radar militar de Malasia', ['radar', 'control'], tr='logo'),
        E('Años después, la investigación', ['informe', 'cabina']),
        E('Y esta es la parte que convierte', ['satelite', 'oceano'], tr='logo'),
        E('Aunque al principio se buscó', ['barco', 'oceano'], tr='logo'),
        E('El problema es que una línea', ['fondo', 'oceano']),
        E('Pero entre una búsqueda y otra', ['playa', 'oceano']),
        E('En julio de dos mil dieciocho, el equipo', ['informe'], tr='logo'),
        E('Por eso se sigue buscando', ['barco', 'oceano']),
        E('Y si aparece, lo importante', ['cabina', 'avion']),
        E('Repasemos lo que sabemos', ['recuerdo', 'oceano']),
    ]
    V_ = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    B = lambda en, hasta, **p: V_('vj_vuelo', en, hasta=hasta, p=dict(sprite=p.pop('sprite', 'b777'), **p))
    ev = [
        # ================= GANCHO (0:00–1:20)
        V_('jm_radar', 'Este punto es un Boeing', off=-0.4, hasta='Dos minutos antes', p=dict(modo='civil', apaga=3.6, hora='01:21')),
        V_('vj_palabra', 'Y en este segundo', dur=2.0, p=dict(texto='DEJA DE DECIR QUIÉN ES', color=J.RED, size=140, y=820)),
        V_('vj_cabina', 'Dos minutos antes', hasta='Pero no se estrelló', p=dict(alt=(35000, 35000), fuera_wo=0.0)),
        V_('ja_etiqueta', 'Dos minutos antes', dur=4.0, p=dict(texto='01:19 · «GOOD NIGHT, MALAYSIAN THREE SEVEN ZERO»', color=J.CYAN)),
        B('Pero no se estrelló esa noche', 'Y lo sabemos por un testigo', modo='noche', avion=(-0.1, 0.45, 0.7, 0.42), esc=0.9,
          etiquetas=[(0.4, 'SIGUIÓ VOLANDO', (0.06, 0.10), J.AMB)]),
        V_('ja_cifra', 'Casi siete horas más', dur=3.0, p=dict(n=7, sufijo=' HORAS', pie='MÁS DE VUELO, SIN NADIE QUE LO VIERA', size=230)),
        V_('jm_pulsos', 'Y lo sabemos por un testigo', hasta='Con esos saludos', p=dict(sin_posicion=True)),
        V_('jm_mapa', 'Con esos saludos', hasta='Y el seis de diciembre', p=dict(fase='arcos', n=7)),
        V_('vj_palabra', 'Doce años después', dur=2.2, p=dict(texto='12 AÑOS · SIN APARECER', color=J.AMB, size=150)),
        V_('ja_telemetria', 'Y el seis de diciembre', dur=3.2, p=dict(fecha='6 DIC 2026 · LA BÚSQUEDA VUELVE A EMPEZAR', visor=True)),
        V_('ja_rotulo', 'lo que vio el radar', dur=4.0, p=dict(lineas=[('EL RADAR', J.CYAN), ('EL SATÉLITE', J.AMB), ('EL MAR', J.WHT)], y=300, size=120, stagger=0.8)),
        V_('cajanegra', 'Porque cuando un radar', dur=60),
        V_('jm_mapa', 'Porque cuando un radar', hasta='Si te gustan los casos', p=dict(fase='giro')),
        V_('vj_bienvenida', 'Si te gustan los casos', dur=4.6),
        V_('ja_suscribir', 'suscríbete', dur=3.4),
        # ================= CAP 1 · BUENAS NOCHES
        V_('ja_capitulo', 'Ocho de marzo de dos mil catorce', off=0.3, dur=2.2, p=dict(titulo='BUENAS NOCHES', sub='PUNTO DE RUTA 1 · FRASE')),
        V_('ja_ficha_avion', 'El vuelo eme hache', hasta='Cuarenta minutos después',
           p=dict(sprite='b777', titulo='VUELO MH370 · BOEING 777', filas=[('RUTA', 'KUALA LUMPUR → PEKÍN'), ('SALIDA', '00:42 · 8 MAR 2014'),
                                                                          ('A BORDO', '227 PASAJEROS + 12 TRIPULANTES'), ('COMBUSTIBLE', '≈ 7 H 30 MIN')])),
        V_('jm_mapa', 'Cuarenta minutos después', hasta='Nunca llamaron a Ho Chi Minh', p=dict(fase='ruta')),
        V_('ja_etiqueta', 'El control de Kuala Lumpur pide', dur=4.5, p=dict(texto='01:19 · «GOOD NIGHT, MALAYSIAN THREE SEVEN ZERO»', color=J.CYAN)),
        V_('jm_radar', 'Nunca llamaron a Ho Chi Minh', hasta='Pero esa noche había otro radar', p=dict(modo='civil', apaga=1.6, hora='01:21')),
        V_('ja_rotulo', 'Si lo apagó alguien', dur=3.6, p=dict(lineas=['¿APAGADO O AVERIADO?', ('SIN RESPUESTA', J.AMB)], y=340, size=110, stagger=0.8)),
        # ================= CAP 2 · EL GIRO
        V_('ja_capitulo', 'Pero esa noche había otro radar', off=0.3, dur=2.2, p=dict(titulo='EL GIRO', sub='PUNTO DE RUTA 2 · GIRO')),
        V_('jm_radar', 'El radar militar de Malasia', hasta='El último eco es', p=dict(modo='militar', giro=True, hora='01:30')),
        V_('jm_mapa', 'El último eco es', hasta='Según explicó después', p=dict(fase='giro')),
        V_('vj_palabra', 'nadie envió un caza', dur=2.2, p=dict(texto='NADIE ENVIÓ UN CAZA', color=J.RED, size=150)),
        V_('jm_radar', 'Según explicó después', hasta='Años después, la investigación', p=dict(modo='militar', hora='02:22')),
        V_('ja_etiqueta', 'Según explicó después', dur=4.0, p=dict(texto='CLASIFICADO COMO AVIÓN COMERCIAL «NO HOSTIL»', color=J.AMB)),
        V_('ja_informe', 'Años después, la investigación', hasta='A las dos y veintidós, el eme',
           p=dict(cabecera='INFORME DE SEGURIDAD · 2018', filas=['Giro de vuelta', 'Probablemente en manual'], conclusion=['ALGUIEN LLEVABA', 'LOS MANDOS'],
                  nota='Quién y por qué: no demostrado')),
        V_('ja_rotulo', 'Y aquí no lo vamos a inventar', dur=2.6, p=dict(lineas=[('SIN TEORÍAS', J.AMB)], y=960, size=80, fondo=False)),
        V_('vj_cabina', 'A las dos y veintidós, el eme', hasta='Y esta es la parte que convierte', p=dict(alt=(35000, 35000), fuera_wo=0.0)),
        V_('ja_rotulo', 'si no fuera por una pequeña antena', dur=3.0, p=dict(lineas=[('UNA PEQUEÑA ANTENA', J.CYAN)], y=420, size=120)),
        # ================= CAP 3 · EL SATÉLITE (2.º gancho)
        V_('ja_capitulo', 'Y esta es la parte que convierte', off=0.3, dur=2.2, p=dict(titulo='EL SATÉLITE QUE LO ESCUCHÓ', sub='PUNTO DE RUTA 3 · ARCOS')),
        V_('jm_pulsos', 'El avión llevaba una unidad', hasta='Ese saludo no lleva', p=dict()),
        V_('jm_pulsos', 'Ese saludo no lleva', hasta='Pero imagina que estás', p=dict(sin_posicion=True)),
        V_('jm_faro', 'Pero imagina que estás', hasta='Eso hicieron los investigadores'),
        V_('jm_mapa', 'Eso hicieron los investigadores', hasta='Y había una segunda pista', p=dict(fase='arcos', n=7)),
        V_('jm_doppler', 'Y había una segunda pista', hasta='El último saludo, incompleto', p=dict(sur=True)),
        V_('jm_mapa', 'El último saludo, incompleto', hasta='Aunque al principio se buscó', p=dict(fase='arcos', n=7, sur=True)),
        V_('ja_telemetria', 'El último saludo, incompleto', dur=3.2, p=dict(fecha='08:19 · ÚLTIMO SALUDO · 7.º ARCO', visor=True)),
        V_('vj_palabra', 'Y entonces empezó la búsqueda', dur=2.2, p=dict(texto='LA BÚSQUEDA MÁS GRANDE', color=J.CYAN, size=140)),
        # ================= CAP 4 · EL FONDO Y LO QUE TRAJO EL MAR
        V_('ja_capitulo', 'Aunque al principio se buscó', off=0.3, dur=2.2, p=dict(titulo='BUSCAR EN EL FONDO', sub='PUNTO DE RUTA 4 · FONDO')),
        V_('jm_mapa', 'Los primeros días, barcos', hasta='El problema es que una línea', p=dict(fase='busqueda')),
        V_('jm_fondo', 'El problema es que una línea', hasta='En dos mil dieciocho, la empresa', p=dict(titulo='120.000 KM² · NADA')),
        V_('jm_superficies', 'Casi lo mismo que Andalucía', dur=5.0, p=dict(items=[('2014–2017 · AUSTRALIA', 120000, J.CYAN)], nota='≈ ANDALUCÍA + CATALUÑA')),
        V_('jm_fondo', 'En dos mil dieciocho, la empresa', hasta='¿Cómo puede esconderse', p=dict(titulo='2018 · SOLO COBRA SI LO ENCUENTRA')),
        V_('jm_fondo', '¿Cómo puede esconderse', hasta='Pero entre una búsqueda', p=dict(avion=True, titulo='UN AVIÓN DE 63 m · UNA LÍNEA DE MILES DE KM')),
        V_('jm_mapa', 'En julio de dos mil quince, en una playa', hasta='Después llegaron más trozos', p=dict(fase='restos', cams=[(0, 56, -20, 60), (4, 60, -20, 30)])),
        V_('ja_etiqueta', 'apareció un flaperón', dur=4.0, p=dict(texto='FLAPERÓN · ALA DERECHA · CONFIRMADO DEL MH370', color=J.CYAN)),
        V_('jm_mapa', 'Después llegaron más trozos', hasta='Cuéntamelo en los comentarios', p=dict(fase='restos')),
        V_('ja_rotulo', 'Menos de treinta piezas', dur=3.2, p=dict(lineas=[('< 30 PIEZAS', J.AMB), ('NINGÚN CUERPO', J.WHT)], y=330, size=120, stagger=0.7)),
        V_('ja_rotulo', 'Cuéntamelo en los comentarios', dur=6.0, p=dict(lineas=['¿APARECERÁ ALGÚN DÍA?', ('EN LOS COMENTARIOS', J.AMB)], y=320, size=110, stagger=1.0)),
        # ================= CAP 5 · SIN RESPUESTA Y OTRA VEZ AL MAR
        V_('ja_capitulo', 'En julio de dos mil dieciocho, el equipo', off=0.3, dur=2.2, p=dict(titulo='SIN RESPUESTA', sub='PUNTO DE RUTA 5 · INFOR')),
        V_('ja_cita', 'Y su conclusión fue esta', hasta='No encontraron ninguna avería',
           p=dict(lineas=['«NO SE PUEDE DETERMINAR', 'LA CAUSA REAL»'], autor='Equipo de investigación de Malasia · 2018', size=100)),
        V_('ja_informe', 'No encontraron ninguna avería', hasta='Por eso se sigue buscando',
           p=dict(cabecera='INFORME 2018 · 495 PÁGINAS', filas=['Avería que lo explique', 'No identificada', 'Pilotos y pasajeros', 'Nada anormal',
                                                           'Intervención de un tercero', 'No descartada'], conclusion=['NO ES UN', 'INFORME FINAL'])),
        V_('jm_superficies', 'Por eso se sigue buscando', hasta='Lo que no se ha hecho público', p=dict(nota='70 MILLONES $ · SOLO SI LO ENCUENTRA')),
        V_('ja_rotulo', 'Lo que no se ha hecho público', dur=4.0, p=dict(lineas=['¿POR QUÉ ESA ZONA?', ('NO SE HA EXPLICADO', J.AMB)], y=340, size=110, stagger=0.8)),
        V_('jm_grabadoras', 'Y si aparece, lo importante', hasta='ya ha cambiado la aviación'),
        V_('jm_mapa', 'ya ha cambiado la aviación', hasta='Repasemos lo que sabemos', p=dict(fase='arcos', n=7, titulo='DESDE 2018: POSICIÓN CADA 15 MIN')),
        # ================= CIERRE
        V_('jp_fichas', 'Repasemos lo que sabemos', hasta='Doce años después, las familias',
           p=dict(items=[('01:19', 'LA DESPEDIDA', J.CYAN), ('01:21', 'TRANSPONDEDOR EN SILENCIO', J.AMB), ('02:22', 'ÚLTIMO RADAR', J.AMB),
                         ('08:19', 'ÚLTIMO SALUDO AL SATÉLITE', J.RED), ('2015', 'EL FLAPERÓN', J.WHT)], paso=1.2, titulo='LO QUE SABEMOS')),
        V_('jm_mapa', 'Doce años después, las familias', hasta='Y si quieres ver otro avión', p=dict(fase='arcos', n=7, titulo='FALTA EL LUGAR EXACTO')),
        V_('ja_final', 'Y si quieres ver otro avión', dur=40, p=dict(destino='HELIOS 522')),
    ]
    on = t('Porque cuando un radar'); abre = t('Y si aparece, lo importante')
    for e in ev:
        if e['tipo'] == 'cajanegra':
            e['p'] = dict(abre=abre - on, texto=('¿DÓNDE', 'ESTÁ?'), resuelto=('SI APARECE:', 'LAS GRABADORAS')); e['dur'] = abre - on + 5.0
    for i, c in enumerate([e for e in ev if e['tipo'] == 'ja_capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], off=2.4, dur=4.5, p=dict(caps=CAPS, actual=i)))
    musica = [('Este punto es un Boeing', 'gancho'), ('Pero no se estrelló', 'misterio'), ('Ocho de marzo de dos mil catorce', 'relato'),
              ('Nunca llamaron a Ho Chi Minh', 'tension'), ('El radar militar de Malasia', 'tension'), ('Y esta es la parte que convierte', 'tecnico'),
              ('Aunque al principio se buscó', 'misterio'), ('Pero entre una búsqueda', 'revelacion'), ('En julio de dos mil dieciocho, el equipo', 'duelo'),
              ('Por eso se sigue buscando', 'tension'), ('Repasemos lo que sabemos', 'resolucion'), ('Y si quieres ver otro avión', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Este punto es un Boeing') + 0.05, t('Y en este segundo'), t('nadie envió un caza'), t('El último saludo, incompleto'), t('apareció un flaperón')]
    golpes += [t(e['en']) for e in ev if e['tipo'] == 'vj_palabra']
    return esc, ev, cues, sorted(set(golpes))
