"""Escenas de «easyJet EZY8083: los flaps NO bajaron» (Jager Aviación, 18/12/2026).

D-MONTAJE-JA-2/3 + orden viral de Jager (18/12): gancho de negación a pantalla completa en el segundo 0, una escena animada
por frase concreta, ningún gráfico quieto más de 3–4 s. Avión genérico (bimotor naranja sin logotipos, rotulado como recreación).
No se usa el vídeo de los controladores (sin acceso ni derechos): la trayectoria es un esquema.
"""
import os, json
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja as T

REC = 'RECREACIÓN · IMAGEN GENERADA'
AFINES = {'aterrizaje': ['pista', 'avion'], 'avion': ['vuelo', 'aproximacion'], 'aproximacion': ['avion', 'aterrizaje'], 'pista': ['aterrizaje'],
          'ala': ['ventanilla', 'flaps'], 'flaps': ['ala'], 'ventanilla': ['ala', 'nubes'], 'bomberos': ['pista'], 'mallorca': ['nubes'],
          'cabina': ['control'], 'control': ['cabina', 'pista'], 'despegue': ['avion', 'pista'], 'nubes': ['vuelo'], 'vuelo': ['nubes', 'avion'],
          'pasajeros': ['ventanilla']}
COMODIN = ['nubes', 'avion', 'vuelo']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    rv = os.path.join(vid, 'MATERIAL', 'revision.json')
    rv = json.load(open(rv)) if os.path.exists(rv) else {'descartes': [], 'retemas': {}}
    fuera = set(rv['descartes'])
    return [dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None)
            for x in cat if x['id'] not in fuera and not x.get('descartado')]


CAPS = ['AVISO', 'ALAS', 'ESPER', 'PISTA', 'BARAJ']


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, plano=k.pop('plano', 1.7), **k)
    esc = [
        E('Los flaps NO bajaron', ['aproximacion', 'avion'], plano=1.4, tr='blanco'),
        E('Fue el martes quince', ['mallorca', 'avion'], plano=1.5),
        E('Lo que pasó en los minutos siguientes', ['control']),
        E('Al final de este vídeo', ['aterrizaje', 'pista']),
        E('Pero primero hay que entender', ['ala', 'ventanilla']),
        E('Si te gusta entender', ['cabina', 'nubes']),
        E('Un ala de avión comercial', ['vuelo', 'nubes'], tr='logo'),
        E('Por eso el ala cambia', ['ala', 'flaps']),
        E('Y aquí está la clave', ['aterrizaje', 'pista']),
        E('Volvamos a la cabina', ['cabina', 'aproximacion'], tr='logo'),
        E('Desde dentro, los pasajeros', ['pasajeros', 'ventanilla']),
        E('Los pilotos piden esperas', ['mallorca', 'nubes']),
        E('Mientras el avión da vueltas', ['cabina']),
        E('Abajo, los controladores avisan', ['pista', 'aterrizaje']),
        E('Y ahora te pregunto', ['pasajeros', 'cabina']),
        E('Pero lo más raro', ['pista', 'aterrizaje'], tr='logo'),
        E('Lo que sí sabemos', ['cabina', 'pista']),
        E('A las diez y veintiocho', ['aterrizaje', 'pista']),
        E('El que no salió a su hora', ['despegue', 'avion']),
        E('Ahora, la otra mitad', ['despegue', 'avion'], tr='logo'),
        E('En Palma, el sistema avisó', ['aterrizaje', 'pista']),
        E('Si conoces a alguien', ['pasajeros', 'ventanilla']),
        E('La historia completa del vuelo', ['nubes', 'avion']),
    ]
    V_ = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    B = lambda en, hasta, **p: V_('vj_vuelo', en, hasta=hasta, p=dict(sprite=p.pop('sprite', 'a319'), **p))
    ev = [
        # ================= GANCHO (0:00–0:30): conflicto en el fotograma 0, sin bienvenida
        B('Los flaps NO bajaron', 'Y los pilotos tomaron', modo='oceano', avion=(0.05, 0.42, 0.55, 0.55), esc=1.15, inclin=-3, fi=0.01,
          etiquetas=[(2.4, 'APROXIMACIÓN A PALMA · 15 DIC', (0.06, 0.10), J.CYAN)]),
        V_('vj_palabra', 'Los flaps NO bajaron', dur=2.2, p=dict(texto='LOS FLAPS NO BAJARON', color=J.RED, size=170)),
        V_('ja_rotulo', 'Y aun así, tenía que aterrizar', dur=2.2, p=dict(lineas=[('Y TENÍA QUE ATERRIZAR', J.AMB)], y=420, size=120)),
        V_('jt_pistas', 'Y los pilotos tomaron', hasta='Fue el martes quince', p=dict(fase='oferta')),
        V_('vj_palabra', 'y eligieron la otra', dur=1.6, p=dict(texto='Y ELIGIERON LA OTRA', color=J.AMB, size=160)),
        V_('ja_telemetria', 'Fue el martes quince', dur=3.0, p=dict(fecha='15 DIC 2026 · ≈10:15 · LONDRES → PALMA', visor=True)),
        B('Un Airbus A tres', 'Y en la cabina, justo antes', modo='oceano', avion=(-0.1, 0.45, 0.6, 0.48), esc=1.0,
          etiquetas=[(0.3, 'AIRBUS A319 · EZY8083', (0.06, 0.10), J.CYAN)]),
        V_('vj_cabina', 'Y en la cabina, justo antes', hasta='Los flaps, las superficies', p=dict(alt=(2500, 2400), alarma=0.8, fuera_wo=0.1, alarma_txt='AVISO · FLAPS')),
        V_('ja_etiqueta', 'Y en la cabina, justo antes', dur=3.5, p=dict(texto='AVISO · CONFIGURACIÓN DE FLAPS', color=J.RED)),
        V_('jt_ala', 'Los flaps, las superficies', hasta='Lo que pasó en los minutos siguientes',
           p=dict(etapas=[(0, 0), (0.4, 1)], bloqueado=2.6, aviso='LOS FLAPS NO SALEN')),
        V_('ja_rotulo', 'Tiene que llegar a la pista', dur=2.8, p=dict(lineas=[('MÁS RÁPIDO', J.RED), ('MÁS PISTA PARA FRENAR', J.AMB)], y=330, size=110, stagger=0.7)),
        V_('jt_mallorca', 'Lo que pasó en los minutos siguientes', hasta='Al final de este vídeo', p=dict(fase='llegada')),
        V_('ja_etiqueta', 'Lo que pasó en los minutos siguientes', dur=3.4, p=dict(texto='TRAYECTORIA: ESQUEMA, NO LA RECONSTRUCCIÓN OFICIAL', color=J.AMB)),
        V_('cajanegra', 'Al final de este vídeo', dur=60),
        V_('ja_dos_informes', 'Al final de este vídeo', hasta='Pero primero hay que entender',
           p=dict(a=('PALMA · 2026', 'UN SUSTO'), b=('BARAJAS · 2008', '154 MUERTOS'))),
        V_('jt_ala', 'Pero primero hay que entender', hasta='Si te gusta entender', p=dict(etapas=[(0, 0), (0.8, 2), (2.6, 4)], titulo='LAS PIEZAS QUE NO SALIERON')),
        V_('vj_bienvenida', 'Si te gusta entender', dur=4.6),
        V_('ja_suscribir', 'suscríbete al canal', dur=3.4),
        V_('jt_pistas', 'En unos minutos vamos', hasta='Un ala de avión comercial', p=dict(fase='oferta')),
        # ================= CAP 1 · UN ALA QUE CAMBIA DE FORMA
        V_('ja_capitulo', 'Un ala de avión comercial', off=0.4, dur=2.2, p=dict(titulo='UN ALA QUE CAMBIA DE FORMA', sub='PUNTO DE RUTA 1 · ALAS')),
        B('A diez mil metros', 'Pero esa misma ala', modo='nubes_arriba', avion=(-0.2, 0.42, 0.9, 0.40), esc=0.9,
          etiquetas=[(0.3, 'CRUCERO · ≈10.000 m · ALA LIMPIA', (0.06, 0.10), J.CYAN)]),
        V_('jt_curva', 'Pero esa misma ala', hasta='Por eso el ala cambia'),
        V_('jt_ala', 'Por eso el ala cambia', hasta='En los Airbus de esta familia', p=dict(etapas=[(0, 0), (3.0, 3), (5.5, 4)], titulo='FLAPS DETRÁS · SLATS DELANTE')),
        V_('jt_ala', 'En los Airbus de esta familia', hasta='Y aquí está la clave',
           p=dict(etapas=[(0, 0), (1.6, 1), (2.4, 2), (3.2, 3), (4.0, 4)], titulo='0 · 1 · 2 · 3 · MÁXIMO')),
        V_('jt_ala', 'Y aquí está la clave', hasta='Más velocidad significa', p=dict(etapas=[(0, 0)], bloqueado=1.0, aviso='ALA DE CRUCERO')),
        V_('ja_rotulo', 'Más velocidad significa', dur=5.6, p=dict(lineas=[('+ ENERGÍA', J.AMB), ('+ METROS RODANDO', J.AMB), ('+ CALOR EN LOS FRENOS', J.RED), ('− MARGEN', J.RED)],
                                                                 y=220, size=105, stagger=1.0)),
        B('Cuánto más rápido exactamente', 'Volvamos a la cabina', modo='despegue', avion=(-0.2, 0.40, 1.1, 0.55), esc=0.8, inclin=-4, vel=1500,
          etiquetas=[(0.4, 'MÁS RÁPIDO DE LO NORMAL', (0.06, 0.10), J.RED)]),
        # ================= CAP 2 · ESPERAS SOBRE CAPDEPERA
        V_('ja_capitulo', 'Volvamos a la cabina', off=0.3, dur=2.2, p=dict(titulo='ESPERAS SOBRE CAPDEPERA', sub='PUNTO DE RUTA 2 · ESPER')),
        V_('vj_cabina', 'Aparece el aviso de configuración', hasta='Se llama motor y al aire', p=dict(alt=(1800, 1700), alarma=0.3, fuera_wo=0.0, alarma_txt='AVISO · FLAPS')),
        V_('jt_mallorca', 'Se llama motor y al aire', hasta='Desde dentro, los pasajeros', p=dict(fase='frustrada')),
        V_('vj_palabra', 'Se llama motor y al aire', dur=2.0, p=dict(texto='MOTOR Y AL AIRE', color=J.AMB, size=170)),
        B('lo describió después así', 'Los pilotos piden esperas', modo='oceano', avion=(0.1, 0.62, 0.8, 0.30), esc=0.9, inclin=-9,
          etiquetas=[(0.3, '«EN LÍNEA CON LOS PROCEDIMIENTOS»', (0.06, 0.10), J.CYAN)]),
        V_('jt_mallorca', 'Los pilotos piden esperas', hasta='Mientras el avión da vueltas', p=dict(fase='espera')),
        V_('ja_etiqueta', 'Ese día, además', dur=3.5, p=dict(texto='VOR DE CAPDEPERA · FUERA DE SERVICIO', color=J.AMB)),
        V_('vj_cabina', 'Mientras el avión da vueltas', hasta='Y unos minutos después llega', p=dict(alt=(5000, 5000), banco=(-20, -20), fuera_wo=0.0)),
        V_('ja_rotulo', 'Qué ha fallado', dur=4.2, p=dict(lineas=[('¿QUÉ HA FALLADO?', J.CYAN), ('¿QUÉ VELOCIDAD?', J.CYAN), ('¿CUÁNTA PISTA?', J.AMB)], y=260, size=100, stagger=0.9, fondo=False)),
        V_('jt_ala', 'Y unos minutos después llega', hasta='Abajo, los controladores avisan', p=dict(etapas=[(0, 0)], bloqueado=0.6, aviso='NO SE PUEDEN DESPLEGAR')),
        V_('ja_rotulo', 'La tripulación comunica', dur=3.4, p=dict(lineas=[('ALTA VELOCIDAD', J.RED), ('TOMA LARGA', J.AMB)], y=340, size=130, stagger=0.7)),
        V_('jt_pistas', 'Abajo, los controladores avisan', hasta='¿Se declaró una emergencia', p=dict(fase='oferta', bomberos=True)),
        V_('ja_rotulo', '¿Se declaró una emergencia', dur=4.5, p=dict(lineas=['¿EMERGENCIA FORMAL?', ('NO ESTÁ CLARO', J.AMB)], y=340, size=120, stagger=1.2)),
        V_('ja_rotulo', 'Y ahora te pregunto', dur=7.0, p=dict(lineas=['¿QUE TE LO EXPLIQUEN', ('O NO SABER NADA?', J.CYAN), ('EN LOS COMENTARIOS', J.AMB)], y=280, size=100, stagger=1.2)),
        # ================= CAP 3 · LA PISTA LARGA Y LA CORTA
        V_('ja_capitulo', 'Pero lo más raro', off=0.2, dur=2.0, p=dict(titulo='LA PISTA LARGA Y LA CORTA', sub='PUNTO DE RUTA 3 · PISTA')),
        V_('jt_pistas', 'El aeropuerto de Palma tiene', hasta='Pero los pilotos eligieron', p=dict(fase='oferta')),
        V_('jt_pistas', 'Pero los pilotos eligieron', hasta='Lo que sí sabemos', p=dict(fase='eleccion')),
        V_('ja_rotulo', 'Y aquí no vamos a inventarlo', dur=2.6, p=dict(lineas=[('NO SE HA EXPLICADO', J.AMB)], y=880, size=90, fondo=False)),
        V_('ja_informe', 'Lo que sí sabemos', hasta='A las diez y veintiocho',
           p=dict(cabecera='CÓMO SE DECIDE · AVERÍA DE FLAPS', filas=['Avería concreta', 'Peso real del avión', 'Viento', 'Estado de la pista'],
                  conclusion=['¿BASTAN 3.000 m?'], nota='Deducción del canal, no un dato publicado')),
        V_('jt_pistas', 'A las diez y veintiocho', hasta='El que no salió a su hora', p=dict(fase='aterriza', bomberos=True)),
        V_('ja_rotulo', 'Sin heridos', dur=3.4, p=dict(lineas=[('SIN HERIDOS', J.CYAN), ('≈15 MIN DE RETRASO', J.WHT)], y=330, size=120, stagger=0.8)),
        V_('ja_cifra', 'El que no salió a su hora', dur=4.8, p=dict(n=5, sufijo=' h 40 min', pie='RETRASO DEL VUELO DE VUELTA A LONDRES', size=220)),
        V_('ja_rotulo', '¿Y la causa del fallo?', dur=3.2, p=dict(lineas=['¿LA CAUSA?', ('NO SE HA HECHO PÚBLICA', J.AMB)], y=340, size=120, stagger=0.8)),
        # ================= CAP 4 · EL MISMO FALLO, OTRO FINAL
        V_('ja_capitulo', 'Ahora, la otra mitad', off=0.2, dur=2.2, p=dict(titulo='EL MISMO FALLO, OTRO FINAL', sub='PUNTO DE RUTA 4 · BARAJ')),
        V_('ja_telemetria', 'Veinte de agosto', dur=3.4, p=dict(fecha='20 AGO 2008 · MADRID-BARAJAS · MD-82', visor=True)),
        B('Un eme de ochenta', 'Es la misma pieza', modo='despegue', avion=(0.0, 0.62, 0.8, 0.50), esc=0.9, inclin=-6, sprite='a319',
          etiquetas=[(0.3, 'DESPEGUE · FLAPS Y SLATS SIN DESPLEGAR', (0.06, 0.10), J.RED)], rec='RECREACIÓN ESQUEMÁTICA · AVIÓN GENÉRICO'),
        V_('jt_ala', 'Es la misma pieza', hasta='La alarma que tenía que avisar', p=dict(etapas=[(0, 0)], bloqueado=1.5, aviso='SIN FLAPS AL DESPEGAR')),
        V_('vj_cabina', 'La alarma que tenía que avisar', hasta='El avión se levantó', p=dict(alt=(0, 30), fuera_wo=0.0)),
        V_('ja_rotulo', 'no sonó', dur=2.4, p=dict(lineas=[('LA ALARMA NO SONÓ', J.RED)], y=420, size=130)),
        V_('ja_cifra', 'Murieron ciento cincuenta', dur=4.0, p=dict(n=154, pie='VÍCTIMAS · 18 SUPERVIVIENTES')),
        V_('ja_dos_informes', 'En Palma, el sistema avisó', hasta='Pudieron elegir',
           p=dict(a=('PALMA · 2026', 'EL SISTEMA AVISÓ'), b=('BARAJAS · 2008', 'NADIE LO SUPO'))),
        V_('ja_rotulo', 'Pudieron elegir', dur=3.6, p=dict(lineas=[('VELOCIDAD', J.CYAN), ('PISTA', J.CYAN), ('MOMENTO', J.CYAN)], y=300, size=110, stagger=0.6)),
        V_('ja_rotulo', 'Un fallo que se detecta', dur=5.0, p=dict(lineas=['UN FALLO QUE SE DETECTA ES UN PROBLEMA', ('UN FALLO QUE NADIE VE ES UNA TRAMPA', J.RED)], y=360, size=90, stagger=2.0)),
        V_('ja_etiqueta', 'Si conoces a alguien', dur=5.0, p=dict(texto='MÁNDASELO A QUIEN LE DA MIEDO VOLAR', color=J.CYAN)),
        V_('ja_final', 'La historia completa del vuelo', dur=40, p=dict(destino='SPANAIR JK5022 · 2008')),
    ]
    on = t('Al final de este vídeo'); abre = t('En Palma, el sistema avisó')
    for e in ev:
        if e['tipo'] == 'cajanegra':
            e['p'] = dict(abre=abre - on, texto=('¿SUSTO O', 'TRAGEDIA?'), resuelto=('CAJA', 'ABIERTA')); e['dur'] = abre - on + 5.0
    for i, c in enumerate([e for e in ev if e['tipo'] == 'ja_capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], off=2.4, dur=4.5, p=dict(caps=CAPS, actual=i)))
    musica = [('Los flaps NO bajaron', 'gancho'), ('Fue el martes quince', 'tension'), ('Al final de este vídeo', 'misterio'),
              ('Un ala de avión comercial', 'tecnico'), ('Volvamos a la cabina', 'tension'), ('Abajo, los controladores avisan', 'alarma'),
              ('Y ahora te pregunto', 'relato'), ('Pero lo más raro', 'misterio'), ('A las diez y veintiocho', 'resolucion'),
              ('Ahora, la otra mitad', 'duelo'), ('En Palma, el sistema avisó', 'revelacion'), ('La historia completa del vuelo', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Los flaps NO bajaron') + 0.05, t('y eligieron la otra'), t('Y en la cabina, justo antes'), t('no sonó'), t('Murieron ciento cincuenta')]
    golpes += [t(e['en']) for e in ev if e['tipo'] == 'vj_palabra']
    return esc, ev, cues, sorted(set(golpes))
