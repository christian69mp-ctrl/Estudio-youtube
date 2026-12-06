"""Escenas (fondos) y animaciones de «Air New Zealand 901, monte Erebus», ancladas a la locución.

Estilo «expediente de vuelo» de Jager Aviación (estilo_ja.py, D-ESTUDIO-020). Reglas: D-ESTUDIO-013/014/015/019:
fondo del pool por temas, ninguna pieza en planos seguidos, máx. 3 usos, ≥ 90 s entre usos, planos ≤ 2 s;
primer minuto y medio con el ritmo más alto y el mejor material; sin silencios ni pantallas paradas.
Material sintético o de otro lugar con datos del suceso → rótulo de recreación / imagen ilustrativa.
"""
import os, json
import estilo_ja as J

REC = 'RECREACIÓN · IMAGEN GENERADA'

AFINES = {'antartida': ['hielo', 'montana', 'blanco'], 'hielo': ['antartida', 'mar'], 'montana': ['antartida', 'volcan'],
          'volcan': ['montana', 'antartida'], 'blanco': ['antartida', 'cielo_gris'], 'cielo_gris': ['nubes', 'blanco'],
          'nubes': ['vuelo', 'cielo_gris', 'aereo'], 'vuelo': ['avion', 'nubes'], 'avion': ['vuelo', 'aeropuerto'],
          'aereo': ['antartida', 'hielo', 'nubes'], 'ventanilla': ['vuelo', 'nubes'], 'cabina': ['instrumentos', 'vuelo'],
          'instrumentos': ['cabina'], 'aeropuerto': ['avion', 'despegue'], 'despegue': ['aeropuerto', 'avion'],
          'ordenador': ['oficina', 'documentos'], 'oficina': ['ordenador', 'noche'], 'noche': ['oficina', 'aeropuerto'],
          'mapa': ['documentos'], 'documentos': ['mapa', 'justicia'], 'justicia': ['documentos', 'londres'],
          'londres': ['justicia'], 'nueva_zelanda': ['aeropuerto', 'mar'], 'oceano': ['mar', 'nubes'], 'mar': ['oceano', 'hielo'],
          'camara_fotos': ['ventanilla'], 'memoria': ['cierre', 'antartida'], 'cierre': ['antartida', 'memoria']}
COMODIN = ['antartida', 'hielo', 'nubes', 'aereo', 'avion', 'blanco']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    rv = os.path.join(vid, 'MATERIAL', 'revision.json')     # revisión en hoja de contactos (descartes y temas corregidos)
    rv = json.load(open(rv)) if os.path.exists(rv) else {'descartes': [], 'retemas': {}}
    fuera = set(rv['descartes'])
    return [dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None)
            for x in cat if x['id'] not in fuera and not x.get('descartado')]


# ritmo: 1,4 s en el gancho, 1,8 s en revelaciones, 2,0 s (máx. del motor) en el resto
RITMO = [('Veintiocho de noviembre', 1.4), ('Esta es la historia', 1.6), ('Era un vuelo turístico', 1.7),
         ('Si te gustan los casos', 1.9), ('La madrugada del vuelo', 1.8), ('Piénsalo un segundo', 1.9),
         ('Después de horas sobre', 1.9), ('La respuesta tiene nombre', 1.8), ('Unos seis segundos antes', 1.5),
         ('Pero el verdadero choque', 1.9), ('El juez se llamaba', 1.8), ('Así que, volviendo', 1.9)]


def ritmo(esc):
    m = dict(RITMO); act = 1.9
    for e in esc:
        act = m.get(e['en'], act); e.setdefault('plano', act)
    return esc


CAPS = ['LINEA', 'NOCHE', 'HIELO', 'BLANC', 'VERED', 'MAHON', 'RAZON']
RUTA_TUR = [J.AUCKLAND, (172.0, -50.0), (170.5, -66.0), J.NORTE]


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, **k)
    esc = ritmo([
        # GANCHO (0:00–0:30): el mejor material, cortes de 1,4 s
        E('Veintiocho de noviembre', ['antartida', 'aereo'], tr='blanco'),
        E('Los pilotos creen tener delante', ['hielo', 'aereo']),
        E('Delante hay un volcán', ['volcan', 'montana']),
        E('Y no lo ven', ['blanco', 'nubes']),
        E('No lo ven porque esa misma madrugada', ['ordenador', 'noche']),
        E('Esta es la historia', ['avion', 'nubes']),
        E('Al final de este vídeo', ['documentos', 'justicia']),
        E('Pero primero, lo más desconcertante', ['cabina', 'instrumentos']),
        E('Porque este vuelo no iba', ['ventanilla', 'nubes']),
        E('Era un vuelo turístico', ['despegue', 'aeropuerto', 'nueva_zelanda']),
        E('Ver el continente más remoto', ['ventanilla', 'antartida']),
        E('Y en la cabina viajaba', ['cabina', 'instrumentos']),
        E('Si te gustan los casos', ['avion', 'nubes']),
        # CAP 1
        E('Air New Zealand ofrecía', ['avion', 'aeropuerto'], tr='nubes'),
        E('Al mando, el capitán', ['cabina']),
        E('Ahora, detengámonos en el mapa', ['mapa']),
        E('Este es el estrecho de McMurdo', ['hielo', 'mar', 'aereo']),
        E('En esa misma isla', ['antartida', 'hielo']),
        E('El 9 de noviembre', ['documentos', 'mapa']),
        E('Y esa ruta tenía una historia', ['ordenador']),
        E('La víspera del vuelo', ['mapa', 'noche']),
        E('Lo que no podía saber', ['noche', 'avion']),
        # CAP 2
        E('La madrugada del vuelo', ['oficina', 'noche', 'ordenador'], tr='horizonte'),
        E('Ese cambio movió', ['mapa']),
        E('Visto desde una oficina', ['oficina', 'cabina']),
        E('Piénsalo un segundo', ['ordenador', 'aeropuerto']),
        E('Así que aquella mañana', ['avion', 'nubes']),
        E('Pero hay algo que hay que entender', ['instrumentos', 'cabina']),
        E('Y en estos vuelos funcionaba', ['cabina', 'vuelo']),
        E('El sistema no se equivocó', ['avion', 'nubes']),
        # CAP 3
        E('Después de horas sobre', ['oceano', 'nubes'], tr='nubes'),
        E('Los pasajeros habían pagado', ['nubes', 'ventanilla']),
        E('Así que Collins pidió bajar', ['nubes', 'vuelo']),
        E('Allí abajo, la visibilidad', ['antartida', 'cielo_gris', 'hielo']),
        E('Los pilotos creían estar', ['hielo', 'aereo']),
        E('Para ellos era el momento', ['ventanilla', 'camara_fotos', 'antartida']),
        E('Y aquí viene la pregunta', ['montana', 'blanco']),
        E('Antes de contestarte', ['antartida', 'nubes']),
        # CAP 4
        E('La respuesta tiene nombre', ['blanco', 'cielo_gris'], tr='blanco'),
        E('Desde la cabina del vuelo 901', ['blanco', 'montana']),
        E('Y aquí está la clave', ['blanco', 'antartida']),
        E('Las cámaras de los pasajeros', ['camara_fotos']),
        E('Unos seis segundos antes', ['cabina', 'instrumentos']),
        E('Según las transcripciones', ['cabina', 'documentos']),
        E('Ya no hubo tiempo', ['blanco', 'montana'], tr='blanco'),
        E('Hoy ni siquiera existe', ['documentos']),
        E('Pero el verdadero choque', ['antartida', 'memoria']),
        # CAP 5
        E('La recuperación, en el hielo', ['antartida', 'hielo'], tr='nubes'),
        E('La dirigió Ron', ['documentos']),
        E('Para muchas familias', ['memoria', 'nueva_zelanda']),
        E('Uno de los que no se lo creyó', ['cabina', 'documentos']),
        E('Una Comisión Real es', ['justicia']),
        # CAP 6
        E('El juez se llamaba', ['justicia'], tr='horizonte'),
        E('Mahon reconstruyó', ['mapa', 'documentos']),
        E('Los pilotos quedaban exculpados', ['cabina', 'avion']),
        E('Pero el juez no se quedó ahí', ['justicia', 'documentos']),
        E('Es decir: no solo acusaba', ['oficina', 'documentos']),
        E('La frase tuvo consecuencias', ['justicia', 'oficina']),
        # CAP 7
        E('El caso llegó hasta', ['londres'], tr='nubes'),
        E('Anuló la parte', ['justicia']),
        E('Pero hay un detalle', ['documentos', 'justicia']),
        E('Los pilotos no fueron perfectos', ['nubes', 'blanco', 'antartida']),
        E('Y el vuelo 901 dejó huella', ['cabina', 'instrumentos']),
        E('Hoy, un avión que vuela', ['avion', 'nubes']),
        # CIERRE
        E('Cuarenta años después', ['memoria', 'nueva_zelanda'], tr='blanco'),
        E('Y queda la lección', ['cierre', 'antartida']),
        E('Si quieres ver qué pasa', ['avion', 'nubes']),
    ])

    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    ev = [
        # GANCHO
        V('ja_telemetria', 'Veintiocho de noviembre', dur=6.0, p=dict(campos=[('VUELO', 'TE901'), ('A BORDO', '257')], fecha='28 NOV 1979 · 12:50 NZST')),
        V('ja_carta', 'Delante hay un volcán', hasta='Y no lo ven',
          p=dict(cams=[(0, 167.17, -77.53, 300), (2.2, 167.17, -77.53, 900)], capas=[('isla', J.ROSS, 0), ('volcan', J.EREBUS, ('MONTE EREBUS', '3.794 m'), 0.2)])),
        V('ja_carta', 'No lo ven porque esa misma madrugada', hasta='Esta es la historia',
          p=dict(cams=[(0, 166.6, -77.5, 650)], capas=[('costa', J.VICTORIA, 0), ('isla', J.ROSS, 0), ('volcan', J.EREBUS, None, 0),
                                                         ('ruta', J.RUTA_REUNION, J.CYAN, 0.0, 0.8, None, False), ('ruta', J.RUTA_CARGADA, J.MAG, 1.4, 2.4, None, True)])),
        V('ja_dos_informes', 'Un accidente con dos investigaciones', hasta='Al final de este vídeo',
          p=dict(a=('INFORME · 1980', 'PILOTOS'), b=('COMISIÓN REAL · 1981', 'AEROLÍNEA'))),
        V('cajanegra', 'Al final de este vídeo', dur=60),       # se alarga hasta que se abre (abajo)
        V('ja_rotulo', 'aquel avión no tenía ningún fallo', dur=2.8, p=dict(lineas=['NINGÚN FALLO', ('ESE FUE EL PROBLEMA', J.CYAN)], y=360, size=130, stagger=0.9)),
        V('ja_carta', 'Era un vuelo turístico', hasta='Ver el continente más remoto',
          p=dict(cams=[(0, 173, -45, 70), (6, 170, -62, 26)], titulo='AUCKLAND · ANTÁRTIDA · CHRISTCHURCH',
                 capas=[('costa', J.NZ_N, 0), ('costa', J.NZ_S, 0), ('costa', J.ANT, 1.5), ('punto', J.AUCKLAND, 'AUCKLAND', J.CYAN, 0.2),
                        ('punto', J.CHRISTCHURCH, 'CHRISTCHURCH', J.CYAN, 0.6), ('ruta', RUTA_TUR + [J.EREBUS], J.MAG, 0.8, 5.5, None, False),
                        ('avion', RUTA_TUR + [J.EREBUS], 0.8, 5.5)])),
        V('ja_telemetria', 'Y en la cabina viajaba', dur=5.0, p=dict(campos=[('NAV', 'INERCIAL'), ('RUTA', 'CARGADA')], visor=True)),
        V('ja_rotulo', 'El problema es que le habían dicho otro sitio', dur=2.6, p=dict(lineas=[('OTRO SITIO', J.MAG)], y=400, size=170)),
        V('ja_suscribir', 'suscríbete', dur=4.0),
        # CAP 1
        V('ja_capitulo', 'Air New Zealand ofrecía', dur=2.4, p=dict(titulo='LA LÍNEA EN EL MAPA', sub='PUNTO DE RUTA 1 · LINEA')),
        V('ja_ficha_avion', 'Aquel miércoles, el avión era', hasta='Al mando, el capitán',
          p=dict(titulo='McDONNELL DOUGLAS DC-10-30', filas=[('MATRÍCULA', 'ZK-NZP'), ('A BORDO', '237 + 20'), ('VUELO', 'TE901')])),
        V('ja_etiqueta', 'Al mando, el capitán', dur=3.4, p=dict(texto='CAPITÁN JIM COLLINS · PRIMER OFICIAL GREG CASSIN', color=J.CYAN)),
        V('ja_etiqueta', 'un comentarista', dur=3.4, p=dict(texto='COMENTARISTA A BORDO: PETER MULGREW')),
        V('ja_carta', 'Ahora, detengámonos en el mapa', hasta='El 9 de noviembre',
          p=dict(cams=[(0, 168, -70, 40), (3, 166.8, -77.5, 260), (9, 166.7, -77.55, 620)], titulo='ESTRECHO DE McMURDO · ISLA DE ROSS',
                 capas=[('costa', J.ANT, 0), ('costa', J.VICTORIA, 0), ('isla', J.ROSS, 0), ('texto', (330, 600), 'ESTRECHO DE McMURDO', J.ICE, 4.5, 32),
                        ('volcan', J.EREBUS, ('MONTE EREBUS', 'volcán activo'), 6.5), ('base', J.MCMURDO, 'McMURDO · SCOTT BASE', 9.0)])),
        V('ja_carta', 'El 9 de noviembre', hasta='La víspera del vuelo',
          p=dict(cams=[(0, 166.6, -77.5, 650)], capas=[('costa', J.VICTORIA, 0), ('isla', J.ROSS, 0), ('volcan', J.EREBUS, ('EREBUS',), 0),
                                                         ('base', J.MCMURDO, 'McMURDO', 0), ('ruta', J.RUTA_REUNION, J.CYAN, 1.5, 4.0, 'RUTA DE LA REUNIÓN\n9 NOV 1979', False, (-400, -40)),
                                                         ('cota', (165.3, -77.53), J.EREBUS, '≈ 40 km', 6.5)])),
        V('ja_etiqueta', 'alguien había tecleado mal una coordenada', dur=4.0, p=dict(texto='ERROR DE TECLEO AL INFORMATIZAR LA RUTA')),
        V('ja_rotulo', 'esa línea ya no iba a ser verdad', dur=3.0, p=dict(lineas=['ESA LÍNEA', ('YA NO ERA VERDAD', J.MAG)], y=360, size=130, stagger=0.5)),
        # CAP 2
        V('ja_capitulo', 'La madrugada del vuelo', dur=2.4, p=dict(titulo='LA MADRUGADA', sub='PUNTO DE RUTA 2 · NOCHE')),
        V('ja_carta', 'Ese cambio movió', hasta='Visto desde una oficina',
          p=dict(cams=[(0, 166.6, -77.5, 650)], capas=[('costa', J.VICTORIA, 0), ('isla', J.ROSS, 0), ('volcan', J.EREBUS, ('MONTE EREBUS',), 0),
                                                         ('ruta', J.RUTA_REUNION, J.CYAN, 0, 0.3, 'RUTA DE LA REUNIÓN', False, (-400, -40)),
                                                         ('ruta', J.RUTA_CARGADA, J.MAG, 1.0, 3.2, 'RUTA CARGADA\n28 NOV · MADRUGADA', True),
                                                         ('cota', (165.3, -77.53), J.EREBUS, '+40 km', 3.4)])),
        V('ja_etiqueta', 'Y a la tripulación no se le avisó', dur=4.0, p=dict(texto='LA TRIPULACIÓN NO FUE INFORMADA', color=J.RED)),
        V('ja_reloj', 'Piénsalo un segundo', hasta='Así que aquella mañana'),
        V('ja_dos_rutas', 'Así que aquella mañana', hasta='Pero hay algo que hay que entender'),
        V('ja_inercial', 'El DC-10 llevaba navegación inercial', hasta='Y en estos vuelos funcionaba'),
        V('ja_rotulo', 'hacia el sitio equivocado', dur=2.8, p=dict(lineas=['PRECISIÓN IMPECABLE', ('HACIA EL SITIO EQUIVOCADO', J.MAG)], y=360, size=120, stagger=0.6)),
        # CAP 3
        V('ja_capitulo', 'Después de horas sobre', dur=2.4, p=dict(titulo='SOBRE EL HIELO', sub='PUNTO DE RUTA 3 · HIELO')),
        V('ja_espiral', 'Así que Collins pidió bajar', hasta='Allí abajo, la visibilidad'),
        V('ja_altimetro', 'Allí abajo, la visibilidad', hasta='Los pilotos creían estar', p=dict(a=3000, b=450, unidad='M', paso=500, escala=0.14)),
        V('ja_carta', 'Los pilotos creían estar', hasta='Para ellos era el momento',
          p=dict(cams=[(0, 167.2, -77.3, 700), (6, 167.35, -77.42, 1100)], capas=[('costa', J.VICTORIA, 0), ('isla', J.ROSS, 0),
                 ('volcan', J.EREBUS, ('MONTE EREBUS',), 0), ('ruta', J.RUTA_CARGADA, J.MAG, 0, 0.1, None, True),
                 ('avion', [J.NORTE, J.IMPACTO], 0.2, 6.5)])),
        V('ja_pregunta', '¿cómo es posible que nadie', dur=3.0, p=dict(texto='¿POR QUÉ NO LA VIERON?')),
        # CAP 4
        V('ja_capitulo', 'La respuesta tiene nombre', dur=2.4, p=dict(titulo='BLANCO SOBRE BLANCO', sub='PUNTO DE RUTA 4 · BLANC')),
        V('ja_whiteout', 'Cuando el cielo está cubierto', hasta='Desde la cabina del vuelo 901'),
        V('ja_pov', 'Desde la cabina del vuelo 901', hasta='Y aquí está la clave'),
        V('ja_etiqueta', 'Esas fotos fueron decisivas', dur=4.5, p=dict(texto='FOTOS DE LOS PASAJEROS: AIRE DESPEJADO BAJO LAS NUBES', color=J.CYAN)),
        V('ja_telemetria', 'Unos seis segundos antes', dur=6.5, p=dict(campos=[('ALTITUD', '≈ 450 M')], cuenta=('ALERTA DE TERRENO', 6))),
        V('ja_radioalt', 'Detengámonos un momento en esa alarma', hasta='Según las transcripciones'),
        V('ja_cifra', 'Murieron las 257', dur=3.2, p=dict(n=257, pie='PERSONAS A BORDO · NINGÚN SUPERVIVIENTE')),
        V('ja_etiqueta', 'Hoy ni siquiera existe', dur=4.5, p=dict(texto='CINTA ORIGINAL PERDIDA · 3 TRANSCRIPCIONES DISTINTAS')),
        # CAP 5
        V('ja_capitulo', 'La recuperación, en el hielo', dur=2.4, p=dict(titulo='EL PRIMER VEREDICTO', sub='PUNTO DE RUTA 5 · VERED')),
        V('ja_informe', 'Y su conclusión fue clara', hasta='Error del piloto. Caso cerrado',
          p=dict(cabecera='INFORME DE INVESTIGACIÓN · 1980', filas=['Aeronave: DC-10-30 · ZK-NZP', 'Fecha: 28/11/1979', 'Lugar: monte Erebus, isla de Ross'],
                 conclusion=['ERROR DEL PILOTO'], nota='Paráfrasis de la conclusión · ver fuentes en la descripción')),
        V('ja_etiqueta', 'Uno de los que no se lo creyó', dur=4.0, p=dict(texto='GORDON VETTE · PILOTO', color=J.CYAN)),
        V('ja_rotulo', 'crear una Comisión Real', dur=3.0, p=dict(lineas=['COMISIÓN REAL', ('SEGUNDA INVESTIGACIÓN', J.CYAN)], y=360, size=130, stagger=0.5)),
        # CAP 6
        V('ja_capitulo', 'El juez se llamaba', dur=2.4, p=dict(titulo='EL JUEZ', sub='PUNTO DE RUTA 6 · MAHON')),
        V('ja_etiqueta', 'Peter Mahon', dur=3.5, p=dict(texto='JUEZ PETER MAHON · COMISIÓN REAL', color=J.CYAN)),
        V('ja_dos_rutas', 'Mahon reconstruyó', hasta='Para Mahon, la causa'),
        V('ja_informe', 'Para Mahon, la causa', hasta='Pero el juez no se quedó ahí',
          p=dict(cabecera='COMISIÓN REAL · 1981', filas=['Juez: Peter Mahon'], conclusion=['CAMBIO DE RUTA', 'SIN AVISAR A LA TRIPULACIÓN'], t_conc=0.6,
                 nota='Causa «única, dominante y efectiva» · los pilotos, exculpados')),
        V('ja_cita', 'Lo llamó', dur=4.5, p=dict(lineas=['UNA LETANÍA ORQUESTADA', 'DE MENTIRAS'], autor='Juez Peter Mahon · Comisión Real, 1981')),
        # CAP 7
        V('ja_capitulo', 'El caso llegó hasta', dur=2.4, p=dict(titulo='¿QUIÉN TENÍA RAZÓN?', sub='PUNTO DE RUTA 7 · RAZON')),
        V('ja_etiqueta', 'el 20 de octubre de 1983', dur=4.0, p=dict(texto='CONSEJO PRIVADO · LONDRES · 20/10/1983', color=J.CYAN)),
        V('ja_balanza', 'Anuló la parte', hasta='Así que, volviendo',
          p=dict(izq='CONSPIRACIÓN', der='CAUSA:\nCAMBIO DE RUTA SIN AVISO', cae='izq', titulo='CONSEJO PRIVADO · 1983')),
        V('ja_carta', 'Los pilotos no fueron perfectos', hasta='Y el vuelo 901 dejó huella',
          p=dict(cams=[(0, 166.6, -77.5, 650)], capas=[('costa', J.VICTORIA, 0), ('isla', J.ROSS, 0), ('volcan', J.EREBUS, ('EREBUS',), 0),
                 ('ruta', J.RUTA_REUNION, J.CYAN, 0, 0.6, 'LO QUE LES ENSEÑARON', False, (-420, 40)), ('ruta', J.RUTA_CARGADA, J.MAG, 3.0, 4.5, 'LO QUE LLEVABA EL AVIÓN', True, (60, -120)),
                 ('texto', (1180, 860), '+ DESCENSO BAJO LAS NUBES  + WHITEOUT', J.AMB, 7.0, 34)])),
        V('ja_rotulo', 'Hoy, un avión que vuela', dur=3.2, p=dict(lineas=['HOY, EL AVISO', ('LLEGA MUCHO ANTES', J.CYAN)], y=360, size=130, stagger=0.5)),
        # CIERRE
        V('ja_etiqueta', 'Cuarenta años después', dur=5.0, p=dict(texto='28/11/2019 · DISCULPA OFICIAL DEL GOBIERNO DE NUEVA ZELANDA', color=J.CYAN)),
        V('ja_rotulo', 'Aquel día, ninguna máquina falló', dur=3.4, p=dict(lineas=['NINGUNA MÁQUINA FALLÓ', ('FALTÓ UNA INFORMACIÓN', J.AMB)], y=360, size=120, stagger=0.8)),
        V('ja_final', 'Si quieres ver qué pasa', dur=40, p=dict(destino='JAPAN AIRLINES 123 · 1985')),
    ]

    # caja negra: desde el bucle abierto hasta que el juez da la respuesta (frase de Mahon)
    on = t('Al final de este vídeo'); abre = t('Lo llamó')
    for e in ev:
        if e['tipo'] == 'cajanegra':
            e['p'] = dict(abre=abre - on, texto=('¿QUIÉN TENÍA', 'RAZÓN?'), resuelto=('CAJA', 'ABIERTA')); e['dur'] = abre - on + 5.0
    # barra de progreso de vuelo: 4,5 s con cada capítulo
    for i, c in enumerate([e for e in ev if e['tipo'] == 'ja_capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], off=2.4, dur=4.5, p=dict(caps=CAPS, actual=i)))

    musica = [('Veintiocho de noviembre', 'gancho'), ('Esta es la historia', 'misterio'), ('Era un vuelo turístico', 'vuelo'),
              ('Air New Zealand ofrecía', 'relato'), ('Ahora, detengámonos en el mapa', 'tecnico'), ('Lo que no podía saber', 'tension'),
              ('La madrugada del vuelo', 'tension'), ('El DC-10 llevaba navegación', 'tecnico'), ('Después de horas sobre', 'vuelo'),
              ('Y aquí viene la pregunta', 'tension'), ('La respuesta tiene nombre', 'tecnico'), ('Unos seis segundos antes', 'alarma'),
              ('Ya no hubo tiempo', 'silencio_corto'), ('Hoy ni siquiera existe', 'duelo'), ('La recuperación, en el hielo', 'relato'),
              ('El juez se llamaba', 'juicio'), ('Lo llamó', 'revelacion'), ('El caso llegó hasta', 'juicio'),
              ('Los pilotos no fueron perfectos', 'resolucion'), ('Cuarenta años después', 'duelo'), ('Si quieres ver qué pasa', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Delante hay un volcán'), t('Y nadie se lo dijo'), t('Ya no hubo tiempo')]
    return esc, ev, cues, golpes
