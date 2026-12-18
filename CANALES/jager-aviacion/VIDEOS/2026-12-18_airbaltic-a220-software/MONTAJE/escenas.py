"""Escenas de «airBaltic A220: los pilotos NO apagaron los motores» (Jager Aviación, 18/12/2026).

D-MONTAJE-JA-2/3 + orden viral de Jager (18/12): gancho de negación en el fotograma 0. El mecanismo se cuenta con animación propia:
indicadores N1, pseudocódigo rotulado como ilustrativo, redundancia. Avión genérico (bimotor verde sin logotipos) rotulado como recreación.
"""
import os, json
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja as T

REC = 'RECREACIÓN · IMAGEN GENERADA'
AFINES = {'aterrizaje': ['pista', 'avion'], 'avion': ['vuelo', 'aterrizaje'], 'motor': ['avion'], 'cabina': ['avion'], 'copenhague': ['aeropuerto'],
          'riga': ['aeropuerto'], 'codigo': ['documentos'], 'pista': ['aterrizaje', 'remolque'], 'remolque': ['pista', 'aeropuerto'],
          'vuelo': ['nubes', 'avion'], 'nubes': ['vuelo', 'descenso'], 'descenso': ['nubes', 'vuelo'], 'aeropuerto': ['pista'],
          'documentos': ['codigo'], 'pasajeros': ['avion']}
COMODIN = ['nubes', 'avion', 'vuelo']
RIGA = (24.10, 56.92); CPH = (12.65, 55.62)


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    rv = os.path.join(vid, 'MATERIAL', 'revision.json')
    rv = json.load(open(rv)) if os.path.exists(rv) else {'descartes': [], 'retemas': {}}
    fuera = set(rv['descartes'])
    return [dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None)
            for x in cat if x['id'] not in fuera and not x.get('descartado')]


CAPS = ['RUTIN', 'TRAMP', 'TOMA', 'ERROR', 'RESPU']


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, plano=k.pop('plano', 1.7), **k)
    esc = [
        E('Los pilotos NO apagaron', ['aterrizaje', 'motor'], plano=1.4, tr='blanco'),
        E('Esto pasó el once de julio', ['documentos', 'codigo']),
        E('Porque el problema no fue', ['codigo']),
        E('Al final de este vídeo', ['motor', 'avion']),
        E('Si te gusta entender', ['cabina', 'nubes']),
        E('El avión es un Airbus', ['avion', 'vuelo'], tr='logo'),
        E('El A dos veinte es un avión', ['motor', 'cabina']),
        E('Durante el descenso hacia Copenhague', ['descenso', 'nubes'], tr='logo'),
        E('Ahora te pregunto', ['cabina', 'pasajeros']),
        E('Pero lo más tenso viene ahora', ['aterrizaje', 'pista'], tr='logo'),
        E('Al final, el avión llega', ['remolque', 'aeropuerto']),
        E('Desde fuera, parecía', ['pista', 'aterrizaje']),
        E('Y ahora la pregunta que importa', ['motor'], tr='logo'),
        E('Si conoces a alguien', ['codigo', 'pasajeros']),
        E('La solución llegó', ['documentos', 'codigo'], tr='logo'),
        E('Porque aquel día, en Copenhague', ['aterrizaje', 'cabina']),
        E('En el canal tienes otra historia', ['nubes', 'avion']),
    ]
    V_ = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    B = lambda en, hasta, **p: V_('vj_vuelo', en, hasta=hasta, p=dict(sprite=p.pop('sprite', 'a220'), **p))
    ev = [
        # ================= GANCHO
        V_('jt_n1', 'Los pilotos NO apagaron', hasta='Y lo más inquietante', p=dict(fase='toma', t0=0.15)),
        V_('vj_palabra', 'Los pilotos NO apagaron', dur=2.4, p=dict(texto='LOS PILOTOS NO APAGARON LOS MOTORES', color=J.RED, size=120, y=900)),
        V_('vj_palabra', 'Lo hizo el software', dur=1.8, p=dict(texto='LO HIZO EL SOFTWARE', color=J.AMB, size=150, y=900)),
        V_('ja_etiqueta', 'Un avión con noventa y una', dur=3.5, p=dict(texto='COPENHAGUE · 91 PERSONAS A BORDO', color=J.CYAN)),
        V_('jt_codigo', 'Y lo más inquietante', hasta='Esto pasó el once de julio'),
        V_('ja_rotulo', 'Y no lo avisó con claridad', dur=2.4, p=dict(lineas=[('SIN AVISO CLARO', J.RED)], y=880, size=110, fondo=False)),
        V_('ja_telemetria', 'Esto pasó el once de julio', dur=3.2, p=dict(fecha='11 JUL 2021 · RIGA → COPENHAGUE', visor=True)),
        V_('ja_informe', 'Pero hasta este mes de diciembre', hasta='Porque el problema no fue',
           p=dict(cabecera='INFORME FINAL · TSB CANADÁ · 16/12/2026', filas=['Aeronave: Airbus A220-300', 'Operador: airBaltic', 'Lugar: Copenhague'],
                  conclusion=['ERROR DE SOFTWARE', 'EN LOS DOS MOTORES'], nota='Resumen del canal · fuentes en la descripción')),
        V_('ja_rotulo', 'Porque el problema no fue', dur=2.6, p=dict(lineas=[('NO FUE UNA PIEZA ROTA', J.WHT)], y=380, size=120)),
        V_('ja_rotulo', 'Fue una idea equivocada', dur=3.2, p=dict(lineas=[('FUE UNA IDEA EN EL CÓDIGO', J.RED)], y=380, size=120)),
        V_('ja_rotulo', 'Una idea que pasó todas', dur=3.2, p=dict(lineas=[('Y PASÓ LA CERTIFICACIÓN', J.AMB)], y=380, size=120)),
        V_('cajanegra', 'Al final de este vídeo', dur=60),
        V_('jt_redundancia', 'Al final de este vídeo', hasta='Si te gusta entender', p=dict(titulo='DOS MOTORES · ¿UNO SOLO?')),
        V_('vj_bienvenida', 'Si te gusta entender', dur=4.6),
        V_('ja_suscribir', 'suscríbete al canal', dur=3.4),
        B('Ahora vamos al principio', 'El avión es un Airbus', modo='nubes_arriba', avion=(-0.3, 0.45, 1.1, 0.42), esc=0.85),
        # ================= CAP 1 · UN VUELO RUTINARIO
        V_('ja_capitulo', 'El avión es un Airbus', off=0.3, dur=2.2, p=dict(titulo='UN VUELO RUTINARIO', sub='PUNTO DE RUTA 1 · RUTIN')),
        V_('ja_ficha_avion', 'Un bimotor moderno', hasta='Sale de Riga',
           p=dict(sprite='a220', titulo='AIRBUS A220-300', filas=[('OPERADOR', 'airBaltic'), ('A BORDO', '86 + 5'), ('MOTORES', 'P&W PW1500G')])),
        V_('ja_carta', 'Sale de Riga', hasta='El A dos veinte es un avión',
           p=dict(cams=[(0, 18.4, 56.3, 120), (5, 17.5, 56.1, 140)], titulo='RIGA → COPENHAGUE · 11 JUL 2021',
                  capas=[('punto', RIGA, 'RIGA', J.CYAN, 0.2), ('punto', CPH, 'COPENHAGUE', J.CYAN, 0.6), ('texto', (860, 420), 'MAR BÁLTICO', J.ICE, 0.4, 34),
                         ('ruta', [RIGA, (18.5, 56.6), CPH], J.MAG, 0.8, 4.5, None, False), ('avion', [RIGA, (18.5, 56.6), CPH], 0.8, 4.5)])),
        V_('ja_rotulo', 'Cada uno tiene su propio ordenador', dur=4.0, p=dict(lineas=[('CADA MOTOR,', J.WHT), ('SU PROPIO ORDENADOR', J.CYAN)], y=330, size=120, stagger=0.6)),
        V_('jt_n1', 'Y una de las cosas que vigila', hasta='Es una buena idea', p=dict(fase='descenso')),
        V_('ja_rotulo', 'Un motor que da toda su potencia', dur=3.6, p=dict(lineas=[('EMPUJE SIN CONTROL', J.RED), ('= FUERA DE PISTA', J.AMB)], y=300, size=110, stagger=0.8)),
        V_('ja_rotulo', 'Así que el software tiene una protección', dur=4.4, p=dict(lineas=[('SI NO OBEDECE:', J.WHT), ('LO MARCA', J.AMB), ('Y LO APAGA', J.RED)], y=260, size=110, stagger=1.0)),
        V_('ja_rotulo', 'El problema fue cómo decidía', dur=3.0, p=dict(lineas=[('¿CÓMO DECIDÍA', J.WHT), ('QUE NO OBEDECÍA?', J.AMB)], y=330, size=120, stagger=0.6)),
        # ================= CAP 2 · LA TRAMPA EN EL DESCENSO
        V_('ja_capitulo', 'Durante el descenso hacia Copenhague', off=0.3, dur=2.2, p=dict(titulo='LA TRAMPA EN EL DESCENSO', sub='PUNTO DE RUTA 2 · TRAMP')),
        B('El sistema de empuje automático', 'En ese momento, los motores empiezan', modo='nubes_arriba', avion=(0.0, 0.40, 0.8, 0.55), esc=0.9, inclin=4,
          etiquetas=[(0.3, 'DESCENSO · EMPUJE AUTOMÁTICO AÑADE POTENCIA', (0.06, 0.10), J.CYAN), (3.0, 'PALANCAS A RALENTÍ', (0.06, 0.18), J.AMB)]),
        V_('jt_n1', 'En ese momento, los motores empiezan', hasta='El software no lo sabía', p=dict(fase='descenso')),
        V_('ja_rotulo', 'Es física, no es un fallo', dur=2.6, p=dict(lineas=[('ES FÍSICA, NO UN FALLO', J.CYAN)], y=900, size=90, fondo=False)),
        V_('jt_codigo', 'El software no lo sabía', hasta='Y aquí llega lo peor'),
        V_('vj_palabra', 'Los dos a la vez', dur=1.8, p=dict(texto='LOS DOS A LA VEZ', color=J.RED, size=170)),
        V_('jt_codigo', 'Y aquí llega lo peor', hasta='Es decir: en el aire', p=dict(malo=8)),
        V_('vj_palabra', 'Es decir: en el aire', dur=4.8, p=dict(texto='LA ORDEN YA ESTABA DENTRO', color=J.RED, size=140)),
        V_('vj_cabina', '¿Y los pilotos?', hasta='Ahora te pregunto', p=dict(alt=(3000, 2000), alarma=3.0, alarma_txt='AVISO · MOTOR DCHO', fuera_wo=0.3)),
        V_('ja_etiqueta', 'El motor izquierdo no les mostró', dur=3.0, p=dict(texto='MOTOR IZQUIERDO · NINGÚN AVISO', color=J.AMB)),
        V_('ja_rotulo', 'Ahora te pregunto', dur=7.0, p=dict(lineas=['¿ÚLTIMA PALABRA:', ('PILOTO U ORDENADOR?', J.CYAN), ('EN LOS COMENTARIOS', J.AMB)], y=280, size=100, stagger=1.2)),
        # ================= CAP 3 · EL ATERRIZAJE
        V_('ja_capitulo', 'Pero lo más tenso viene ahora', off=0.2, dur=2.2, p=dict(titulo='EL ATERRIZAJE', sub='PUNTO DE RUTA 3 · TOMA')),
        B('El A dos veinte toca tierra', 'Se apagan los dos motores', modo='despegue', avion=(0.0, 0.50, 0.6, 0.62), esc=0.9, inclin=2, vel=1300,
          etiquetas=[(0.3, 'COPENHAGUE · TOMA DE TIERRA', (0.06, 0.10), J.CYAN), (2.5, 'PESO SOBRE LAS RUEDAS', (0.06, 0.18), J.AMB)]),
        V_('jt_n1', 'Se apagan los dos motores', hasta='El avión sigue rodando', p=dict(fase='toma', t0=0.2)),
        B('El avión sigue rodando', 'No hay heridos', modo='despegue', avion=(0.2, 0.62, 0.7, 0.62), esc=0.9, vel=500,
          etiquetas=[(0.3, 'SIN EMPUJE · ENERGÍA DE EMERGENCIA', (0.06, 0.10), J.RED), (3.0, 'FUERA DE PISTA · CALLE DE RODAJE', (0.06, 0.18), J.AMB)]),
        V_('ja_rotulo', 'No hay heridos', dur=3.2, p=dict(lineas=[('SIN HERIDOS', J.CYAN), ('91 PERSONAS, BIEN', J.WHT)], y=330, size=120, stagger=0.8)),
        V_('ja_etiqueta', 'Al final, el avión llega', dur=3.5, p=dict(texto='A LA PUERTA, REMOLCADO', color=J.CYAN)),
        V_('ja_rotulo', 'Pero sin motores', dur=4.4, p=dict(lineas=[('SOLO LOS FRENOS', J.AMB), ('PISTA CORTA O MOJADA = MENOS MARGEN', J.RED)], y=330, size=100, stagger=1.2)),
        V_('ja_informe', 'Por eso, mientras se buscaba', hasta='Y ahora la pregunta que importa',
           p=dict(cabecera='AIRBUS · PROCEDIMIENTO PROVISIONAL', filas=['Arrancar el motor auxiliar antes de aterrizar', 'Elegir la pista más larga'],
                  conclusion=['MENOS RIESGO DE', 'SALIRSE DE PISTA'], nota='Mientras llegaba la corrección del software')),
        # ================= CAP 4 · DOS MOTORES, UN SOLO ERROR
        V_('ja_capitulo', 'Y ahora la pregunta que importa', off=0.2, dur=2.2, p=dict(titulo='DOS MOTORES, UN SOLO ERROR', sub='PUNTO DE RUTA 4 · ERROR')),
        V_('jt_redundancia', 'Un bimotor tiene dos motores', hasta='Según el informe, las normas'),
        V_('ja_rotulo', 'Según el informe, las normas', dur=6.0, p=dict(lineas=[('CERTIFICACIÓN:', J.WHT), ('«MOTORES INDEPENDIENTES»', J.AMB), ('PRUEBAS SIN EFECTO DE LA ALTITUD', J.RED)],
                                                                         y=260, size=100, stagger=1.6)),
        V_('ja_dos_informes', 'La Junta de Canadá dice algo más', hasta='Si conoces a alguien',
           p=dict(a=('PIEZAS FÍSICAS', 'MÁS RIGOR'), b=('SOFTWARE', 'MENOS RIGOR'))),
        V_('ja_etiqueta', 'Si conoces a alguien', dur=5.0, p=dict(texto='MÁNDASELO A QUIEN CREE QUE LA TECNOLOGÍA NUNCA FALLA', color=J.CYAN)),
        # ================= CAP 5 · LA RESPUESTA
        V_('ja_capitulo', 'La solución llegó', off=0.2, dur=2.2, p=dict(titulo='LA RESPUESTA', sub='PUNTO DE RUTA 5 · RESPU')),
        V_('ja_informe', 'En enero de dos mil veintitrés', hasta='Y la Junta de Canadá ha ido',
           p=dict(cabecera='FAA · DIRECTIVA DE AERONAVEGABILIDAD', filas=['En vigor: 31/01/2023', 'Motores PW1500G del A220'], conclusion=['SOFTWARE CORREGIDO'])),
        V_('ja_informe', 'Y la Junta de Canadá ha ido', hasta='Esa es la respuesta',
           p=dict(cabecera='TSB · RECOMENDACIÓN A26-01', filas=['Guía para evaluar fallos de sistemas automáticos', 'Qué información necesitan los pilotos'],
                  conclusion=['QUE EL PILOTO SEPA', 'QUÉ VA A HACER EL ORDENADOR'])),
        V_('jt_n1', 'Porque aquel día, en Copenhague', hasta='En el canal tienes otra historia', p=dict(fase='toma', t0=1.5)),
        V_('vj_palabra', 'Porque aquel día, en Copenhague', dur=3.6, p=dict(texto='EL SOFTWARE DECIDIÓ POR EL PILOTO', color=J.RED, size=110, y=900)),
        V_('jt_codigo', 'Porque el problema no fue', hasta='Al final de este vídeo'),
        B('El A dos veinte es un avión', 'Y una de las cosas que vigila', modo='nubes_arriba', avion=(-0.1, 0.46, 0.7, 0.44), esc=1.0,
          etiquetas=[(0.4, 'MOTORES CON ORDENADOR PROPIO', (0.06, 0.10), J.CYAN)]),
        V_('vj_cabina', 'Es una buena idea', hasta='Durante el descenso hacia Copenhague', p=dict(alt=(31000, 31000), fuera_wo=0.2)),
        V_('vj_cabina', 'Ahora te pregunto', hasta='Pero lo más tenso viene ahora', p=dict(alt=(2000, 1500), fuera_wo=0.2)),
        B('No hay heridos', 'Desde fuera, parecía', modo='despegue', avion=(0.45, 0.62, 0.55, 0.62), esc=0.9, vel=120),
        V_('jt_redundancia', 'Según el informe, las normas', hasta='La Junta de Canadá dice algo más', p=dict(titulo='CERTIFICACIÓN: «INDEPENDIENTES»')),
        V_('vj_cabina', 'Esa es la respuesta', hasta='En el canal tienes otra historia', p=dict(alt=(3000, 3000), fuera_wo=0.1)),
        V_('ja_final', 'En el canal tienes otra historia', dur=40, p=dict(destino='AIR NEW ZEALAND 901 · EREBUS')),
    ]
    on = t('Al final de este vídeo'); abre = t('Y ahora la pregunta que importa')
    for e in ev:
        if e['tipo'] == 'cajanegra':
            e['p'] = dict(abre=abre - on, texto=('¿DOS MOTORES', 'O UNO?'), resuelto=('CAJA', 'ABIERTA')); e['dur'] = abre - on + 5.0
    for i, c in enumerate([e for e in ev if e['tipo'] == 'ja_capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], off=2.4, dur=4.5, p=dict(caps=CAPS, actual=i)))
    musica = [('Los pilotos NO apagaron', 'gancho'), ('Esto pasó el once de julio', 'misterio'), ('El avión es un Airbus', 'vuelo'),
              ('Durante el descenso hacia Copenhague', 'tecnico'), ('Y aquí llega lo peor', 'tension'), ('Ahora te pregunto', 'relato'),
              ('Pero lo más tenso viene ahora', 'alarma'), ('No hay heridos', 'resolucion'), ('Y ahora la pregunta que importa', 'revelacion'),
              ('La solución llegó', 'resolucion'), ('En el canal tienes otra historia', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Los pilotos NO apagaron') + 0.05, t('Se apagan los dos motores'), t('Los dos a la vez')]
    golpes += [t(e['en']) for e in ev if e['tipo'] == 'vj_palabra']
    return esc, ev, cues, sorted(set(golpes))
