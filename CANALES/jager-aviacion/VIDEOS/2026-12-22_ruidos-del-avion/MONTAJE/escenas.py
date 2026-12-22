"""Escenas de «Por qué el avión hace ese ruido (5 sonidos explicados)» (Jager Aviación, 22/12/2026).

Fuentes: NTSB DCA12IA096 (JetBlue 194), AIR-26-04 (pistas mojadas) y AAR-07/06 (Southwest 1248). Ver INVESTIGACION.md.

Puertas:
- gancho en el segundo 0: el chirrido y la llamada a cabina (frase comprobable en el informe);
- pago antes del 0:30 (qué pieza es y que hay cinco sonidos);
- una animación por frase;
- llamada a suscribirse en el pico de interés (D-ESTUDIO-038), nunca al principio.

Sin audio real del vuelo ni del avión: la onda es un esquema y va rotulada como tal.
"""
import os, json
import estilo_ja as J

REC = 'RECREACIÓN · IMAGEN GENERADA'
AFINES = {'despegue': ['plataforma', 'cabina'], 'plataforma': ['despegue', 'ventanilla'], 'cabina': ['ventanilla', 'despegue'],
          'ventanilla': ['cabina', 'flaps'], 'flaps': ['ventanilla', 'aterrizaje'], 'aterrizaje': ['lluvia', 'reversas'],
          'lluvia': ['aterrizaje'], 'reversas': ['motor', 'aterrizaje'], 'motor': ['reversas', 'despegue'], 'sonido': ['cabina']}
COMODIN = ['despegue', 'plataforma']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    rv = os.path.join(vid, 'MATERIAL', 'revision.json')
    rv = json.load(open(rv)) if os.path.exists(rv) else {'descartes': [], 'retemas': {}}
    fuera = set(rv['descartes'])
    return [dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None)
            for x in cat if x['id'] not in fuera and not x.get('descartado')]


CAPS = ['LADRIDO', 'GOLPE', 'ZUMBIDO', 'LLUVIA', 'RUGIDO']


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, plano=k.pop('plano', 1.7), **k)
    esc = [
        E('Nada más despegar', ['cabina', 'despegue'], plano=1.4, tr='blanco'),
        E('Ese día no era un ruido normal', ['despegue', 'plataforma']),
        E('Diecisiete de junio', ['plataforma', 'despegue']),
        E('Primer sonido', ['cabina', 'ventanilla'], tr='logo'),
        E('Casi siempre es normal', ['ventanilla', 'despegue']),
        E('Segundo sonido', ['despegue', 'ventanilla'], tr='logo'),
        E('Tercer sonido', ['flaps', 'ventanilla'], tr='logo'),
        E('Los pilotos recuperaron', ['aterrizaje', 'plataforma']),
        E('Y aquí está lo más llamativo', ['plataforma', 'cabina']),
        E('Cuarto sonido', ['lluvia', 'aterrizaje'], tr='logo'),
        E('Quinto sonido', ['reversas', 'aterrizaje'], tr='logo'),
        E('Así que la próxima vez', ['ventanilla', 'aterrizaje']),
    ]
    V_ = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    ev = [
        # ================= GANCHO
        V_('jr_onda', 'Nada más despegar', off=-0.35, hasta='El comandante pensó', p=dict(texto='UN CHIRRIDO MUY FUERTE')),
        V_('ja_etiqueta', 'El comandante pensó', dur=3.6, p=dict(texto='NTSB: «A LOUD SCREECHING SOUND»', color=J.AMB)),
        V_('vj_palabra', 'como un perro ladrando', dur=2.2, p=dict(texto='¿UN PERRO?', color=J.AMB, size=200)),
        V_('jr_hidraulica', 'Ese día no era un ruido normal', hasta='Y casi todos los sonidos', p=dict(estado='falla', titulo='EL PRINCIPIO DE UNA CADENA')),
        V_('ja_rotulo', 'Hoy vamos con cinco', dur=4.6,
           p=dict(lineas=['5 SONIDOS', ('LADRIDO · GOLPE · ZUMBIDO', J.WHT), ('LLUVIA · RUGIDO', J.AMB)], y=300, size=110, stagger=0.7)),
        V_('ja_telemetria', 'Diecisiete de junio', dur=4.0, p=dict(fecha='17 JUN 2012 · JETBLUE 194 · AIRBUS A320 · LAS VEGAS - NUEVA YORK', visor=True)),
        # ================= 1 · LADRIDO
        V_('ja_capitulo', 'Primer sonido', off=-0.1, dur=2.2, p=dict(titulo='EL LADRIDO', sub='SONIDO 1 · LA PTU')),
        V_('jr_hidraulica', 'El A trescientos veinte tiene tres', dur=6.0, p=dict(estado='normal')),
        V_('jr_hidraulica', 'Entre el verde y el amarillo', dur=7.0, p=dict(estado='ptu')),
        V_('jr_onda', 'Arranca, iguala la presión', hasta='Casi siempre es normal', p=dict(texto='ARRANCA · IGUALA · SE PARA')),
        V_('vj_palabra', 'Trabajaba a tope', dur=2.0, p=dict(texto='A TOPE', color=J.RED, size=220)),
        V_('vj_bienvenida', 'Si te gusta entender', dur=4.6),
        V_('ja_suscribir', 'suscríbete', dur=3.4),
        # ================= 2 · GOLPE
        V_('ja_capitulo', 'Segundo sonido', off=-0.1, dur=2.2, p=dict(titulo='EL GOLPE', sub='SONIDO 2 · EL TREN')),
        V_('jp_tren', 'Pocos segundos después', dur=6.5, p=dict(fase='sube', silueta=False, espacio=False,
                                                                                         titulo='EL TREN SE RECOGE')),
        V_('jr_hidraulica', 'En el vuelo ciento noventa', dur=5.0, p=dict(estado='falla', titulo='MIENTRAS SE RECOGÍA EL TREN')),
        V_('ja_etiqueta', 'Se había roto un latiguillo', dur=4.4, p=dict(texto='NTSB: FALLÓ EL LATIGUILLO DE RETRACCIÓN DE UNA COMPUERTA', color=J.RED)),
        V_('jr_hidraulica', 'Con el verde vacío', hasta='Y por diseño', p=dict(estado='falla', titulo='LA BOMBA DEL LADRIDO, A TOPE')),
        V_('jq_avisos', 'Y por diseño', hasta='Tercer sonido', p=dict(hasta=12, titulo='AVISOS RETENIDOS HASTA 1.500 FT')),
        # ================= 3 · ZUMBIDO
        V_('ja_capitulo', 'Tercer sonido', off=-0.1, dur=2.2, p=dict(titulo='EL ZUMBIDO', sub='SONIDO 3 · FLAPS Y SLATS')),
        V_('jr_alas', 'Son los flaps y los slats', dur=6.0),
        V_('jr_alas', 'Y ahí estaba el problema', dur=7.0, p=dict(atasco=True, titulo='JETBLUE 194')),
        V_('ja_cifra', 'Aterrizaron tres horas', dur=3.4, p=dict(n=0, prefijo='', sufijo=' HERIDOS', pie='3 H 35 MIN DESPUÉS · 149 PASAJEROS · 5 TRIPULANTES', size=170)),
        V_('ja_rotulo', 'Y aquí está lo más llamativo', hasta='Cuarto sonido',
           p=dict(lineas=['EL ARREGLO YA EXISTÍA', ('NO ESTABA INSTALADO', J.RED)], y=320, size=100, stagger=1.2)),
        # ================= 4 · LLUVIA (2.º gancho)
        V_('ja_capitulo', 'Cuarto sonido', off=-0.1, dur=2.2, p=dict(titulo='LA LLUVIA', sub='SONIDO 4 · ATERRIZAR EN MOJADO')),
        V_('ja_cifra', 'revisó once salidas de pista', dur=3.6, p=dict(n=11, prefijo='', sufijo=' SALIDAS DE PISTA', pie='PISTAS MOJADAS · 2008–2022 · NTSB', size=150)),
        V_('jr_pista', 'En todas hubo errores', dur=6.0, p=dict(fase='largo')),
        V_('jr_pista', 'Y hay otro detalle', dur=6.0, p=dict(fase='zona', titulo='TOCAR EN SU SITIO')),
        # ================= 5 · RUGIDO
        V_('ja_capitulo', 'Quinto sonido', off=-0.1, dur=2.2, p=dict(titulo='EL RUGIDO', sub='SONIDO 5 · LAS REVERSAS')),
        V_('jr_reversas', 'Son las reversas', hasta='Ocho de diciembre'),
        V_('jr_midway', 'Ocho de diciembre', dur=6.0),
        V_('ja_etiqueta', 'La investigación concluyó', dur=5.0, p=dict(texto='NTSB: NO USARON A TIEMPO LAS REVERSAS', color=J.AMB)),
        V_('ja_rotulo', 'Así que la próxima vez', dur=5.0,
           p=dict(lineas=['LADRIDO · GOLPE · ZUMBIDO', ('LLUVIA · RUGIDO', J.AMB)], y=320, size=100, stagger=0.8)),
        # ================= CIERRE
        V_('ja_final', 'Y si quieres ver cómo se aterriza', dur=40, p=dict(destino='EASYJET')),
    ]
    for i, c in enumerate([e for e in ev if e['tipo'] == 'ja_capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], off=2.3, dur=4.0, p=dict(caps=CAPS, actual=i)))
    musica = [('Nada más despegar', 'gancho'), ('Diecisiete de junio', 'relato'), ('Primer sonido', 'tecnico'), ('Segundo sonido', 'tension'),
              ('Con el verde vacío', 'alarma'), ('Tercer sonido', 'tecnico'), ('Los pilotos recuperaron', 'resolucion'),
              ('Cuarto sonido', 'misterio'), ('Quinto sonido', 'tension'), ('Ocho de diciembre', 'duelo'), ('Así que la próxima vez', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Nada más despegar') + 0.2, t('Pocos segundos después') + 2.6, t('Ocho de diciembre') + 3.0]
    golpes += [t(e['en']) for e in ev if e['tipo'] in ('vj_palabra', 'ja_capitulo')]
    return esc, ev, cues, sorted(set(golpes))
