"""Escenas v2 de «Air New Zealand 901, monte Erebus» (D-MONTAJE-JA-2, tras AP-JA-001).

Cada frase que describe algo concreto del suceso se cuenta con una escena animada por código hecha a medida
(vuelo_ja.py + estilo_ja.py). Pixabay solo cuando enseña lo que se dice (hielo antártico, nubes, máquina de
escribir, mazo, Londres, Auckland, cámaras, velas). Transición de capítulo con el piloto del canal (tr='logo'),
bienvenida con la pancarta. Reglas de D-ESTUDIO-013/014/015/019 y retención de PROTOCOLOS §13–14.
"""
import os, json
import estilo_ja as J
import vuelo_ja as V

REC = 'RECREACIÓN · IMAGEN GENERADA'

AFINES = {'antartida': ['hielo', 'blanco'], 'hielo': ['antartida'], 'blanco': ['antartida', 'cielo_gris'], 'cielo_gris': ['nubes', 'blanco'],
          'nubes': ['cielo_gris', 'vuelo'], 'vuelo': ['avion', 'nubes'], 'avion': ['vuelo', 'nubes'], 'ventanilla': ['nubes', 'vuelo'],
          'cabina': ['instrumentos'], 'instrumentos': ['cabina'], 'documentos': ['justicia'], 'justicia': ['documentos'],
          'londres': ['justicia'], 'nueva_zelanda': ['aeropuerto'], 'aeropuerto': ['nueva_zelanda', 'avion'], 'camara_fotos': ['documentos'],
          'memoria': ['antartida'], 'volcan': ['antartida'], 'mapa': ['documentos'], 'oceano': ['nubes'], 'montana': ['antartida']}
COMODIN = ['antartida', 'hielo', 'nubes']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    rv = os.path.join(vid, 'MATERIAL', 'revision.json')
    rv = json.load(open(rv)) if os.path.exists(rv) else {'descartes': [], 'retemas': {}}
    fuera = set(rv['descartes'])
    return [dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None)
            for x in cat if x['id'] not in fuera and not x.get('descartado')]


RITMO = [('Veintiocho de noviembre', 1.4), ('Esta es la historia', 1.5), ('Si te gustan los casos', 1.8), ('La madrugada del vuelo', 1.7),
         ('Después de horas sobre', 1.8), ('La respuesta tiene nombre', 1.7), ('Unos seis segundos antes', 1.4),
         ('Pero el verdadero choque', 1.8), ('El juez se llamaba', 1.7), ('Así que, volviendo', 1.8)]


def ritmo(esc):
    m = dict(RITMO); act = 1.8
    for e in esc:
        act = m.get(e['en'], act); e.setdefault('plano', act)
    return esc


CAPS = ['LINEA', 'NOCHE', 'HIELO', 'BLANC', 'VERED', 'MAHON', 'RAZON']
RUTA_TUR = [J.AUCKLAND, (172.0, -50.0), (170.5, -66.0), J.NORTE]
TERM = ['PUNTO 1 · AUCKLAND', 'PUNTO 2 · OCÉANO AUSTRAL', 'PUNTO 3 · COSTA ANTÁRTICA', 'PUNTO 4 · HACIA McMURDO',
        'PUNTO FINAL · ESTRECHO, ≈40 km AL OESTE DEL EREBUS']
NUEVO = 'PUNTO FINAL · SOBRE EL MONTE EREBUS'


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, **k)
    # fondos (solo se ven entre escenas animadas): material que enseña lo que se dice
    esc = ritmo([
        E('Veintiocho de noviembre', ['antartida'], tr='blanco'),
        E('Esta es la historia', ['avion', 'nubes']),
        E('Al final de este vídeo', ['documentos', 'justicia']),
        E('Pero primero, lo más desconcertante', ['cabina', 'instrumentos']),
        E('Era un vuelo turístico', ['nueva_zelanda', 'aeropuerto']),
        E('Ver el continente más remoto', ['antartida', 'ventanilla']),
        E('Si te gustan los casos', ['nubes', 'avion']),
        E('Air New Zealand ofrecía', ['avion', 'nubes'], tr='logo'),
        E('Ahora, detengámonos en el mapa', ['mapa']),
        E('Lo que no podía saber', ['nubes']),
        E('La madrugada del vuelo', ['documentos'], tr='logo'),
        E('Y en estos vuelos funcionaba', ['avion', 'nubes']),
        E('Después de horas sobre', ['oceano', 'nubes'], tr='logo'),
        E('Para ellos era el momento', ['camara_fotos', 'antartida']),
        E('Antes de contestarte', ['antartida', 'blanco']),
        E('La respuesta tiene nombre', ['blanco', 'antartida'], tr='logo'),
        E('Las cámaras de los pasajeros', ['camara_fotos']),
        E('Hoy ni siquiera existe', ['documentos']),
        E('Pero el verdadero choque', ['memoria', 'antartida']),
        E('La recuperación, en el hielo', ['antartida', 'hielo'], tr='logo'),
        E('La dirigió Ron', ['documentos']),
        E('Para muchas familias', ['memoria']),
        E('Uno de los que no se lo creyó', ['cabina', 'documentos']),
        E('Y no fue el único', ['justicia']),
        E('El juez se llamaba', ['justicia'], tr='logo'),
        E('Pero el juez no se quedó ahí', ['justicia', 'documentos']),
        E('La frase tuvo consecuencias', ['documentos', 'justicia']),
        E('El caso llegó hasta', ['londres'], tr='logo'),
        E('Y el vuelo 901 dejó huella', ['cabina', 'instrumentos']),
        E('Cuarenta años después', ['memoria', 'nueva_zelanda'], tr='blanco'),
        E('Y queda la lección', ['antartida', 'nubes']),
        E('Si quieres ver qué pasa', ['avion', 'nubes']),
    ])

    V_ = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    B = lambda en, hasta, **p: V_('vj_vuelo', en, hasta=hasta, p=p)
    ev = [
        # ================= GANCHO (0:00–0:31), plano a plano
        B('Veintiocho de noviembre', 'Los pilotos creen tener delante', modo='bajo_nubes', avion=(-0.15, 0.56, 0.55, 0.52), esc=1.0, fi=0.01,
          etiquetas=[(1.8, 'DC-10 · 257 A BORDO', (0.06, 0.70), J.CYAN), (4.2, 'ALTITUD ≈ 450 m · ANTÁRTIDA', (0.06, 0.78), J.AMB)]),
        V_('ja_telemetria', 'Veintiocho de noviembre', dur=3.0, p=dict(fecha='28 NOV 1979 · 12:50 NZST', visor=True)),
        V_('vj_pov', 'Los pilotos creen tener delante', hasta='Y no lo ven', p=dict(whiteout=(0.85, 0.85), monte=(1.0, 1.0), revelar=None)),
        V_('vj_palabra', 'Plana.', dur=0.9, p=dict(texto='PLANA', size=200)),
        V_('vj_palabra', 'Segura.', dur=0.9, p=dict(texto='SEGURA', size=200)),
        V_('vj_pov', 'Delante hay un volcán', hasta='No por la niebla', p=dict(whiteout=(0.85, 0.85), monte=(1.0, 1.0), revelar=0.2)),
        V_('vj_palabra', 'Y no lo ven', dur=1.4, p=dict(texto='NO LO VEN', color=J.RED, size=210)),
        V_('vj_ventanilla', 'No por la niebla', hasta='No lo ven porque esa misma madrugada', p=dict(flashes=[1.6, 2.6, 3.4], whiteout=0.15)),
        V_('ja_etiqueta', 'las fotos de los propios pasajeros', dur=3.0, p=dict(texto='FOTOS DE LOS PASAJEROS: AIRE LIMPIO', color=J.CYAN)),
        V_('vj_terminal', 'No lo ven porque esa misma madrugada', hasta='Y nadie se lo dijo', p=dict(lineas=TERM, cambio=(4, NUEVO, 2.6), titulo='MADRUGADA · RUTA TE901')),
        V_('vj_palabra', 'Y nadie se lo dijo', dur=1.6, p=dict(texto='NADIE SE LO DIJO', color=J.RED, size=170)),
        B('Esta es la historia', 'Un accidente con dos investigaciones', modo='nubes_arriba', avion=(-0.25, 0.44, 0.55, 0.42), esc=1.0, inclin=0,
          etiquetas=[(0.4, 'VUELO 901 · AIR NEW ZEALAND', (0.06, 0.10), J.CYAN)]),
        V_('ja_dos_informes', 'Un accidente con dos investigaciones', hasta='Al final de este vídeo',
           p=dict(a=('INFORME · 1980', 'PILOTOS'), b=('COMISIÓN REAL · 1981', 'AEROLÍNEA'))),
        V_('cajanegra', 'Al final de este vídeo', dur=60),
        V_('ja_rotulo', 'una letanía orquestada de mentiras', dur=3.0, p=dict(lineas=['«UNA LETANÍA ORQUESTADA', ('DE MENTIRAS»', J.AMB)], y=340, size=120, stagger=0.4)),
        V_('vj_cabina', 'Pero primero, lo más desconcertante', hasta='Porque este vuelo no iba', p=dict(alt=(1500, 1500), fuera_wo=0.5)),
        V_('ja_rotulo', 'Los motores funcionaban', dur=2.6, p=dict(lineas=[('MOTORES ✓', J.CYAN), ('INSTRUMENTOS ✓', J.CYAN), ('NAVEGACIÓN ✓', J.CYAN)], y=330, size=96, stagger=0.55, fondo=False)),
        V_('ja_rotulo', 'ese fue el problema', dur=2.2, p=dict(lineas=[('ESE FUE EL PROBLEMA', J.AMB)], y=420, size=130)),
        B('Porque este vuelo no iba', 'Era un vuelo turístico', modo='nubes_arriba', avion=(0.1, 0.45, 0.6, 0.45), esc=0.8),
        V_('ja_carta', 'Era un vuelo turístico', hasta='Ver el continente más remoto',
           p=dict(cams=[(0, 173, -45, 70), (6, 170, -62, 26)], titulo='AUCKLAND · ANTÁRTIDA · CHRISTCHURCH',
                  capas=[('costa', J.NZ_N, 0), ('costa', J.NZ_S, 0), ('costa', J.ANT, 1.5), ('punto', J.AUCKLAND, 'AUCKLAND', J.CYAN, 0.2),
                         ('punto', J.CHRISTCHURCH, 'CHRISTCHURCH', J.CYAN, 0.6), ('ruta', RUTA_TUR + [J.EREBUS], J.MAG, 0.8, 5.5, None, False),
                         ('avion', RUTA_TUR + [J.EREBUS], 0.8, 5.5)])),
        V_('vj_ventanilla', 'Ver el continente más remoto', hasta='Y en la cabina viajaba', p=dict(flashes=[1.2], whiteout=0.0)),
        V_('vj_cabina', 'Y en la cabina viajaba', hasta='El problema es que le habían dicho', p=dict(alt=(31000, 31000), fuera_wo=0.2)),
        V_('ja_etiqueta', 'un sistema de navegación', dur=4.0, p=dict(texto='NAVEGACIÓN INERCIAL · RUTA CARGADA', color=J.MAG)),
        V_('vj_palabra', 'El problema es que le habían dicho otro sitio', dur=2.4, p=dict(texto='OTRO SITIO', color=J.MAG, size=200)),
        V_('vj_bienvenida', 'Si te gustan los casos', dur=4.6),
        V_('ja_suscribir', 'suscríbete', dur=3.6),
        # ================= CAP 1 · LA LÍNEA EN EL MAPA
        V_('ja_capitulo', 'Air New Zealand ofrecía', off=0.4, dur=2.2, p=dict(titulo='LA LÍNEA EN EL MAPA', sub='PUNTO DE RUTA 1 · LINEA')),
        V_('ja_ficha_avion', 'Aquel miércoles, el avión era', hasta='Al mando, el capitán',
           p=dict(titulo='McDONNELL DOUGLAS DC-10-30', filas=[('MATRÍCULA', 'ZK-NZP'), ('A BORDO', '237 + 20'), ('VUELO', 'TE901')])),
        V_('vj_cabina', 'Al mando, el capitán', hasta='Ahora, detengámonos en el mapa', p=dict(alt=(31000, 31000), fuera_wo=0.2)),
        V_('ja_etiqueta', 'Al mando, el capitán', dur=3.2, p=dict(texto='CAPITÁN JIM COLLINS · PRIMER OFICIAL GREG CASSIN', color=J.CYAN)),
        V_('ja_etiqueta', 'un comentarista', dur=3.4, p=dict(texto='COMENTARISTA A BORDO: PETER MULGREW')),
        V_('ja_carta', 'Ahora, detengámonos en el mapa', hasta='El 9 de noviembre',
           p=dict(cams=[(0, 168, -70, 40), (3, 166.8, -77.5, 260), (9, 166.7, -77.55, 620)], titulo='ESTRECHO DE McMURDO · ISLA DE ROSS',
                  capas=[('costa', J.ANT, 0), ('costa', J.VICTORIA, 0), ('isla', J.ROSS, 0), ('texto', (330, 600), 'ESTRECHO DE McMURDO', J.ICE, 4.5, 32),
                         ('volcan', J.EREBUS, ('MONTE EREBUS', 'volcán activo'), 6.5), ('base', J.MCMURDO, 'McMURDO · SCOTT BASE', 9.0)])),
        V_('ja_carta', 'El 9 de noviembre', hasta='Y esa ruta tenía una historia',
           p=dict(cams=[(0, 166.6, -77.5, 650)], capas=[('costa', J.VICTORIA, 0), ('isla', J.ROSS, 0), ('volcan', J.EREBUS, ('EREBUS',), 0),
                  ('base', J.MCMURDO, 'McMURDO', 0), ('ruta', J.RUTA_REUNION, J.CYAN, 1.5, 4.0, 'RUTA DE LA REUNIÓN\n9 NOV 1979', False, (-400, -40)),
                  ('cota', (165.3, -77.53), J.EREBUS, '≈ 40 km', 6.5)])),
        V_('vj_terminal', 'Y esa ruta tenía una historia', hasta='La víspera del vuelo', p=dict(lineas=TERM[:4] + ['PUNTO FINAL · COORDENADA MAL TECLEADA → ESTRECHO'], titulo='1978 · RUTA INFORMATIZADA')),
        V_('vj_mapa_casa', 'La víspera del vuelo', hasta='Lo que no podía saber'),
        V_('vj_mapa_casa', 'Lo que no podía saber', hasta='La madrugada del vuelo', p=dict(tachar=1.6)),
        # ================= CAP 2 · LA MADRUGADA
        V_('ja_capitulo', 'La madrugada del vuelo', off=0.4, dur=2.2, p=dict(titulo='LA MADRUGADA', sub='PUNTO DE RUTA 2 · NOCHE')),
        V_('vj_terminal', 'en la sección de navegación', hasta='Ese cambio movió', p=dict(lineas=TERM, cambio=(4, NUEVO, 3.0), titulo='MADRUGADA DEL 28 NOV · RUTA TE901')),
        V_('ja_carta', 'Ese cambio movió', hasta='Visto desde una oficina',
           p=dict(cams=[(0, 166.6, -77.5, 650)], capas=[('costa', J.VICTORIA, 0), ('isla', J.ROSS, 0), ('volcan', J.EREBUS, ('MONTE EREBUS',), 0),
                  ('ruta', J.RUTA_REUNION, J.CYAN, 0, 0.3, 'RUTA DE LA REUNIÓN', False, (-400, -40)),
                  ('ruta', J.RUTA_CARGADA, J.MAG, 1.0, 3.2, 'RUTA CARGADA\n28 NOV · MADRUGADA', True), ('cota', (165.3, -77.53), J.EREBUS, '+40 km', 3.4)])),
        V_('ja_dos_rutas', 'Visto desde una oficina', hasta='Piénsalo un segundo'),
        V_('vj_palabra', 'Y a la tripulación no se le avisó', dur=2.2, p=dict(texto='NADIE AVISÓ A LA CABINA', color=J.RED, size=150)),
        V_('ja_reloj', 'Piénsalo un segundo', hasta='Así que aquella mañana'),
        V_('ja_dos_rutas', 'Así que aquella mañana', hasta='Pero hay algo que hay que entender'),
        V_('ja_inercial', 'Pero hay algo que hay que entender', hasta='Y en estos vuelos funcionaba'),
        B('Y en estos vuelos funcionaba', 'Después de horas sobre', modo='nubes_arriba', avion=(0.05, 0.46, 0.65, 0.46), esc=0.85,
          etiquetas=[(0.5, 'PILOTO AUTOMÁTICO · NAV', (0.06, 0.10), J.MAG)]),
        V_('vj_palabra', 'hacia el sitio equivocado', dur=2.2, p=dict(texto='EL SITIO EQUIVOCADO', color=J.MAG, size=160)),
        # ================= CAP 3 · SOBRE EL HIELO
        V_('ja_capitulo', 'Después de horas sobre', off=0.4, dur=2.2, p=dict(titulo='SOBRE EL HIELO', sub='PUNTO DE RUTA 3 · HIELO')),
        B('el avión llegó a la Antártida', 'Los pasajeros habían pagado', modo='oceano', avion=(0.0, 0.45, 0.7, 0.42), esc=0.8,
          etiquetas=[(0.3, 'OCÉANO AUSTRAL · HORAS DE VUELO', (0.06, 0.10), J.CYAN)]),
        B('Pero el tiempo no acompañaba', 'Los pasajeros habían pagado', modo='nubes_arriba', avion=(0.2, 0.40, 0.6, 0.40), esc=0.85,
          etiquetas=[(0.3, 'TECHO DE NUBES SOBRE McMURDO', (0.06, 0.10), J.AMB)]),
        V_('vj_ventanilla', 'Los pasajeros habían pagado', hasta='Así que Collins pidió bajar', p=dict(flashes=[], whiteout=0.6)),
        V_('ja_espiral', 'Así que Collins pidió bajar', hasta='Allí abajo, la visibilidad'),
        B('Allí abajo, la visibilidad', 'Los pilotos creían estar', modo='bajo_nubes', avion=(0.1, 0.55, 0.6, 0.55), esc=0.8,
          etiquetas=[(0.6, 'BAJO LAS NUBES · BUENA VISIBILIDAD', (0.06, 0.10), J.CYAN), (3.4, 'ALTITUD ≈ 450 m', (0.06, 0.18), J.AMB)]),
        V_('ja_carta', 'Los pilotos creían estar', hasta='Para ellos era el momento',
           p=dict(cams=[(0, 167.2, -77.3, 700), (6, 167.35, -77.42, 1100)], capas=[('costa', J.VICTORIA, 0), ('isla', J.ROSS, 0),
                  ('volcan', J.EREBUS, ('MONTE EREBUS',), 0), ('ruta', J.RUTA_CARGADA, J.MAG, 0, 0.1, None, True), ('avion', [J.NORTE, J.IMPACTO], 0.2, 6.5)])),
        V_('vj_ventanilla', 'Por las ventanillas, los pasajeros hacían fotos', hasta='Para ellos era el momento', p=dict(flashes=[0.8, 1.6], whiteout=0.3)),
        V_('vj_pov', 'Y en la cabina, una tripulación', hasta='Y aquí viene la pregunta', p=dict(whiteout=(0.75, 0.85), monte=(0.9, 1.0), texto='LO QUE VEÍAN: HIELO PLANO')),
        V_('vj_pov', 'Y aquí viene la pregunta', hasta='¿cómo es posible que nadie', p=dict(whiteout=(0.85, 0.85), monte=(1.0, 1.05), revelar=1.5)),
        V_('ja_pregunta', '¿cómo es posible que nadie', dur=3.0, p=dict(texto='¿POR QUÉ NO LA VIERON?')),
        V_('ja_rotulo', 'Antes de contestarte', dur=5.5, p=dict(lineas=['¿TE FIARÍAS DEL SISTEMA', ('O DE LA VENTANA?', J.CYAN), ('👇 COMENTARIOS', J.AMB)], y=300, size=100, stagger=0.8)),
        # ================= CAP 4 · BLANCO SOBRE BLANCO
        V_('ja_capitulo', 'La respuesta tiene nombre', off=0.4, dur=2.2, p=dict(titulo='BLANCO SOBRE BLANCO', sub='PUNTO DE RUTA 4 · BLANC')),
        V_('vj_palabra', 'Y no es niebla', dur=1.6, p=dict(texto='WHITEOUT', color=J.CYAN, size=220)),
        V_('ja_whiteout', 'Cuando el cielo está cubierto', hasta='Desde la cabina del vuelo 901'),
        V_('vj_pov', 'Desde la cabina del vuelo 901', hasta='Y aquí está la clave', p=dict(whiteout=(0.0, 0.92), monte=(1.0, 1.0), texto='LA LADERA SE CONFUNDE CON EL HORIZONTE')),
        V_('vj_pov', 'Y aquí está la clave', hasta='Las cámaras de los pasajeros', p=dict(whiteout=(0.92, 0.92), monte=(1.0, 1.0), texto='LO QUE ESPERABAN: HIELO PLANO', revelar=2.5)),
        V_('ja_etiqueta', 'Esas fotos fueron decisivas', dur=4.5, p=dict(texto='FOTOS: AIRE DESPEJADO BAJO LAS NUBES', color=J.CYAN)),
        V_('vj_cabina', 'Unos seis segundos antes', hasta='Detengámonos un momento en esa alarma', p=dict(alt=(1500, 1480), alarma=0.6, fuera_wo=0.95)),
        V_('ja_telemetria', 'Unos seis segundos antes', dur=6.0, p=dict(campos=[], cuenta=('ALERTA DE TERRENO', 6), visor=False)),
        V_('ja_radioalt', 'Detengámonos un momento en esa alarma', hasta='Según las transcripciones'),
        V_('vj_cabina', 'Según las transcripciones', hasta='Ya no hubo tiempo',
           p=dict(alt=(1500, 1450), alarma=0.0, fuera_wo=0.95, cantos=[(t('quinientos pies') - t('Según las transcripciones'), '500 PIES'),
                  (t('cuatrocientos') - t('Según las transcripciones'), '400 PIES'), (t('potencia para remontar') - t('Según las transcripciones'), 'POTENCIA')])),
        V_('ja_cifra', 'Murieron las 257', dur=3.6, p=dict(n=257, pie='PERSONAS A BORDO · NINGÚN SUPERVIVIENTE')),
        V_('vj_terminal', 'Hoy ni siquiera existe', hasta='Pero el verdadero choque',
           p=dict(lineas=['GRABADORA DE CABINA · VUELO 901', 'CINTA ORIGINAL ........ NO LOCALIZADA', 'TRANSCRIPCIÓN A ...... DISPONIBLE',
                          'TRANSCRIPCIÓN B ...... DISPONIBLE', 'TRANSCRIPCIÓN C ...... DISPONIBLE', '3 VERSIONES CON DIFERENCIAS'], titulo='ARCHIVO')),
        V_('vj_palabra', 'Cuando llegó la hora de decidir', dur=2.4, p=dict(texto='¿DE QUIÉN FUE LA CULPA?', color=J.AMB, size=150)),
        # ================= CAP 5 · EL PRIMER VEREDICTO
        V_('ja_capitulo', 'La recuperación, en el hielo', off=0.4, dur=2.2, p=dict(titulo='EL PRIMER VEREDICTO', sub='PUNTO DE RUTA 5 · VERED')),
        V_('ja_etiqueta', 'Se la llamó Operación', dur=4.0, p=dict(texto='OPERACIÓN OVERDUE · RECUPERACIÓN EN EL HIELO', color=J.CYAN)),
        V_('ja_etiqueta', 'La dirigió Ron', dur=4.0, p=dict(texto='RON CHIPPINDALE · INSPECTOR JEFE DE ACCIDENTES AÉREOS', color=J.CYAN)),
        V_('ja_informe', 'Su informe se publicó', hasta='Error del piloto. Caso cerrado',
           p=dict(cabecera='INFORME DE INVESTIGACIÓN · 1980', filas=['Aeronave: DC-10-30 · ZK-NZP', 'Fecha: 28/11/1979', 'Lugar: monte Erebus, isla de Ross'],
                  conclusion=['ERROR DEL PILOTO'], nota='Paráfrasis de la conclusión · ver fuentes en la descripción')),
        V_('vj_palabra', 'Error del piloto. Caso cerrado', dur=2.0, p=dict(texto='CASO CERRADO', color=J.RED, size=200)),
        V_('ja_dos_rutas', '¿Cómo que no estaban seguros', hasta='Uno de los que no se lo creyó'),
        V_('ja_etiqueta', 'Uno de los que no se lo creyó', dur=4.0, p=dict(texto='GORDON VETTE · PILOTO', color=J.CYAN)),
        V_('ja_rotulo', 'crear una Comisión Real', dur=3.0, p=dict(lineas=['COMISIÓN REAL', ('SEGUNDA INVESTIGACIÓN', J.CYAN)], y=360, size=130, stagger=0.5)),
        V_('ja_rotulo', 'Una Comisión Real es', dur=7.5, p=dict(lineas=[('PÚBLICA', J.CYAN), ('INDEPENDIENTE', J.CYAN), ('PUEDE LLAMAR A DECLARAR', J.AMB)], y=300, size=110, stagger=1.6)),
        V_('vj_palabra', 'a la propia aerolínea', dur=2.0, p=dict(texto='LA AEROLÍNEA, A DECLARAR', color=J.AMB, size=140)),
        # ================= CAP 6 · EL JUEZ
        V_('ja_capitulo', 'El juez se llamaba', off=0.4, dur=2.2, p=dict(titulo='EL JUEZ', sub='PUNTO DE RUTA 6 · MAHON')),
        V_('ja_etiqueta', 'Peter Mahon', dur=3.5, p=dict(texto='JUEZ PETER MAHON · COMISIÓN REAL', color=J.CYAN)),
        V_('ja_dos_rutas', 'Mahon reconstruyó', hasta='Para Mahon, la causa'),
        V_('ja_informe', 'Para Mahon, la causa', hasta='Los pilotos quedaban exculpados',
           p=dict(cabecera='COMISIÓN REAL · 1981', filas=['Juez: Peter Mahon'], conclusion=['CAMBIO DE RUTA', 'SIN AVISAR A LA TRIPULACIÓN'], t_conc=0.6,
                  nota='Causa «única, dominante y efectiva»')),
        V_('vj_palabra', 'Los pilotos quedaban exculpados', dur=2.2, p=dict(texto='PILOTOS EXCULPADOS', color=J.CYAN, size=170)),
        V_('vj_palabra', 'no era una simple serie de errores', dur=2.0, p=dict(texto='NO ERAN ERRORES', color=J.AMB, size=170)),
        V_('ja_cita', 'Lo llamó', dur=4.5, p=dict(lineas=['UNA LETANÍA ORQUESTADA', 'DE MENTIRAS'], autor='Juez Peter Mahon · Comisión Real, 1981')),
        V_('vj_palabra', 'para ocultarlo', dur=2.0, p=dict(texto='PARA OCULTARLO', color=J.RED, size=180)),
        V_('ja_rotulo', 'La frase tuvo consecuencias', dur=4.4, p=dict(lineas=['CAMBIOS EN LA DIRECCIÓN', ('LA AEROLÍNEA RECURRE', J.AMB)], y=360, size=110, stagger=1.4)),
        # ================= CAP 7 · ¿QUIÉN TENÍA RAZÓN?
        V_('ja_capitulo', 'El caso llegó hasta', off=0.4, dur=2.2, p=dict(titulo='¿QUIÉN TENÍA RAZÓN?', sub='PUNTO DE RUTA 7 · RAZON')),
        V_('ja_etiqueta', 'el 20 de octubre de 1983', dur=4.0, p=dict(texto='CONSEJO PRIVADO · LONDRES · 20/10/1983', color=J.CYAN)),
        V_('ja_balanza', 'Anuló la parte', hasta='Así que, volviendo',
           p=dict(izq='CONSPIRACIÓN', der='CAUSA:\nCAMBIO DE RUTA SIN AVISO', cae='izq', titulo='CONSEJO PRIVADO · 1983')),
        V_('ja_carta', 'Los pilotos no fueron perfectos', hasta='Y el vuelo 901 dejó huella',
           p=dict(cams=[(0, 166.6, -77.5, 650)], capas=[('costa', J.VICTORIA, 0), ('isla', J.ROSS, 0), ('volcan', J.EREBUS, ('EREBUS',), 0),
                  ('ruta', J.RUTA_REUNION, J.CYAN, 0, 0.6, 'LO QUE LES ENSEÑARON', False, (-420, 40)), ('ruta', J.RUTA_CARGADA, J.MAG, 3.0, 4.5, 'LO QUE LLEVABA EL AVIÓN', True, (60, -120)),
                  ('texto', (1180, 860), '+ DESCENSO BAJO LAS NUBES  + WHITEOUT', J.AMB, 7.0, 34)])),
        V_('vj_cabina', 'Y el vuelo 901 dejó huella', hasta='Hoy, un avión que vuela', p=dict(alt=(5000, 5000), fuera_wo=0.3)),
        V_('ja_rotulo', 'cualquier cambio en los datos', dur=3.6, p=dict(lineas=[('1 · CAMBIOS DE RUTA → A LA CABINA', J.CYAN)], y=420, size=84)),
        V_('ja_rotulo', 'La segunda', dur=3.4, p=dict(lineas=[('2 · WHITEOUT: TRAMPA PARA EL OJO', J.CYAN)], y=420, size=84)),
        V_('ja_rotulo', 'Y la tercera', dur=4.0, p=dict(lineas=[('3 · ALERTAS QUE MIRAN HACIA DELANTE', J.CYAN)], y=420, size=84)),
        B('Hoy, un avión que vuela', 'Cuarenta años después', modo='bajo_nubes', avion=(0.05, 0.55, 0.45, 0.50), monte=(1.4, 1.05), whiteout=(0.5, 0.7), esc=0.75, inclin=4,
          etiquetas=[(0.5, 'HOY: ALERTA DE TERRENO MUCHO ANTES', (0.06, 0.10), J.CYAN)]),
        # ================= CIERRE
        V_('ja_etiqueta', 'Cuarenta años después', dur=5.0, p=dict(texto='28/11/2019 · DISCULPA OFICIAL DEL GOBIERNO DE NUEVA ZELANDA', color=J.CYAN)),
        B('Y queda la lección', 'Si quieres ver qué pasa', modo='nubes_arriba', avion=(-0.2, 0.45, 1.2, 0.40), esc=0.8),
        V_('ja_rotulo', 'Aquel día, ninguna máquina falló', dur=3.4, p=dict(lineas=['NINGUNA MÁQUINA FALLÓ', ('FALTÓ UNA INFORMACIÓN', J.AMB)], y=360, size=120, stagger=0.8)),
        V_('ja_final', 'Si quieres ver qué pasa', dur=40, p=dict(destino='JAPAN AIRLINES 123 · 1985')),
    ]

    on = t('Al final de este vídeo'); abre = t('Lo llamó')
    for e in ev:
        if e['tipo'] == 'cajanegra':
            e['p'] = dict(abre=abre - on, texto=('¿QUIÉN TENÍA', 'RAZÓN?'), resuelto=('CAJA', 'ABIERTA')); e['dur'] = abre - on + 5.0
    for i, c in enumerate([e for e in ev if e['tipo'] == 'ja_capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], off=2.6, dur=4.5, p=dict(caps=CAPS, actual=i)))

    musica = [('Veintiocho de noviembre', 'gancho'), ('Esta es la historia', 'misterio'), ('Era un vuelo turístico', 'vuelo'),
              ('Air New Zealand ofrecía', 'relato'), ('Ahora, detengámonos en el mapa', 'tecnico'), ('Lo que no podía saber', 'tension'),
              ('La madrugada del vuelo', 'tension'), ('El DC-10 llevaba navegación', 'tecnico'), ('Después de horas sobre', 'vuelo'),
              ('Y aquí viene la pregunta', 'tension'), ('La respuesta tiene nombre', 'tecnico'), ('Unos seis segundos antes', 'alarma'),
              ('Ya no hubo tiempo', 'silencio_corto'), ('Hoy ni siquiera existe', 'duelo'), ('La recuperación, en el hielo', 'relato'),
              ('El juez se llamaba', 'juicio'), ('Lo llamó', 'revelacion'), ('El caso llegó hasta', 'juicio'),
              ('Los pilotos no fueron perfectos', 'resolucion'), ('Cuarenta años después', 'duelo'), ('Si quieres ver qué pasa', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Delante hay un volcán'), t('Y no lo ven'), t('Y nadie se lo dijo'), t('Ya no hubo tiempo'), t('Error del piloto. Caso cerrado')]
    golpes += [t(e['en']) for e in ev if e['tipo'] == 'vj_palabra' and e['en'] not in ('Y no lo ven', 'Y nadie se lo dijo', 'Error del piloto. Caso cerrado')]
    return esc, ev, cues, sorted(set(golpes))
