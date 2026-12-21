"""Escenas de «Qantas 32: le explotó un motor al A380 con 469 a bordo» (Jager Aviación, 21/12/2026).

Fuentes: Wikipedia (Qantas Flight 32) y resumen de la ATSB AO-2010-089 (ver INVESTIGACION.md).

Puertas de la corrección del 21/12:
- gancho en el segundo 0: el motor que revienta;
- pago parcial antes del 0:30 (todos bajaron sin un rasguño);
- una animación por frase y nada quieto más de 3-4 s;
- segundo gancho a mitad: el motor que no se apagaba.

Sin nombres de tripulantes ni audio real. El A380 dibujado es un esquema, no el avión real.
"""
import os, json
import estilo_ja as J

REC = 'RECREACIÓN · IMAGEN GENERADA'
AFINES = {'a380': ['ala', 'motor'], 'motor': ['a380', 'fabrica'], 'ala': ['a380', 'cielo'], 'cabina': ['cielo', 'a380'],
          'aeropuerto': ['pista', 'a380'], 'pista': ['aterrizaje', 'aeropuerto'], 'aterrizaje': ['pista', 'a380'],
          'bomberos': ['pista', 'aeropuerto'], 'islas': ['cielo', 'ala'], 'fabrica': ['motor'], 'escalera': ['aeropuerto', 'pista'],
          'cielo': ['ala', 'islas']}
COMODIN = ['a380', 'ala']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    rv = os.path.join(vid, 'MATERIAL', 'revision.json')
    rv = json.load(open(rv)) if os.path.exists(rv) else {'descartes': [], 'retemas': {}}
    fuera = set(rv['descartes'])
    return [dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None)
            for x in cat if x['id'] not in fuera and not x.get('descartado')]


CAPS = ['MOTOR 2', 'AVISOS', '100 M', 'MOTOR 1', 'TUBERÍA']
DANOS = [(0.0, 'FUGAS DE COMBUSTIBLE', (700, 700)), (0.0, 'UN SISTEMA HIDRÁULICO', (560, 760)), (0.0, 'SIN ANTIBLOQUEO', (480, 690)),
         (0.0, 'MOTOR 1 · MANDOS', (360, 655))]


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, plano=k.pop('plano', 1.7), **k)
    esc = [
        E('Cuatro minutos después de despegar', ['a380', 'motor'], plano=1.4, tr='blanco'),
        E('A bordo, cuatrocientas sesenta', ['a380', 'cabina']),
        E('Cuatro de noviembre', ['aeropuerto', 'a380']),
        E('Si te gusta entender', ['a380', 'cielo']),
        E('Eran las diez y un minuto', ['islas', 'ala'], tr='logo'),
        E('En el ala, la metralla', ['ala', 'motor']),
        E('Los aviones modernos avisan', ['cabina', 'cielo'], tr='logo'),
        E('Decidieron no tener prisa', ['cielo', 'islas']),
        E('Este es el número que más miedo', ['pista', 'aterrizaje'], tr='logo'),
        E('Bajaron el tren por gravedad', ['aterrizaje', 'pista']),
        E('Los pilotos cortaron los motores', ['motor', 'bomberos'], tr='logo'),
        E('Los bomberos rodearon el avión', ['bomberos', 'escalera']),
        E('La respuesta estaba en una pieza', ['fabrica', 'motor'], tr='logo'),
        E('Hubo que reparar o cambiar', ['a380', 'aeropuerto']),
        E('Aterrizar más rápido de lo normal', ['aterrizaje', 'pista']),
    ]
    V_ = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    dn = lambda *ts: [(tt, a, b) for tt, (_, a, b) in zip(ts, DANOS)]
    ev = [
        # ================= GANCHO (0–30 s)
        V_('jq_a380', 'Cuatro minutos después de despegar', off=-0.35, hasta='Y en la cabina empezaron',
           p=dict(estalla=1.4, titulo='4 MINUTOS DESPUÉS DE DESPEGAR')),
        V_('jq_avisos', 'Y en la cabina empezaron', hasta='A bordo, cuatrocientas', p=dict(hasta=80, titulo='MÁS DE 80 AVISOS')),
        V_('ja_cifra', 'A bordo, cuatrocientas', dur=3.0, p=dict(n=469, prefijo='', sufijo=' A BORDO', pie='440 PASAJEROS · 29 TRIPULANTES', size=170)),
        V_('ja_rotulo', 'Y todas iban a bajar', dur=3.2, p=dict(lineas=[('NINGÚN HERIDO', J.CYAN)], y=420, size=130)),
        V_('jq_pista', 'Pero antes, los pilotos', hasta='Y cuando por fin pararon',
           p=dict(peso='+50 T SOBRE EL PESO MÁXIMO DE ATERRIZAJE', frena=4.5, titulo='EL CÁLCULO DE ATERRIZAJE')),
        V_('jq_motor', 'Y cuando por fin pararon', hasta='Cuatro de noviembre', p=dict(titulo='MOTOR 1', sub='NO SE PODÍA APAGAR')),
        V_('ja_telemetria', 'Cuatro de noviembre', dur=3.6, p=dict(fecha='4 NOV 2010 · QANTAS 32 · LONDRES - SINGAPUR - SÍDNEY', visor=True)),
        V_('ja_rotulo', 'El A trescientos ochenta es', dur=4.2, p=dict(lineas=['AIRBUS A380', ('2 PISOS · 4 MOTORES', J.AMB)], y=340, size=120, stagger=0.8)),
        V_('cajanegra', 'Porque en este caso', dur=60),
        V_('vj_bienvenida', 'Si te gusta entender', dur=4.6),
        V_('ja_suscribir', 'suscríbete', dur=3.4),
        # ================= CAP 1 · EL ESTALLIDO
        V_('ja_capitulo', 'Eran las diez y un minuto', off=0.2, dur=2.2, p=dict(titulo='EL ESTALLIDO', sub='PUNTO DE RUTA 1 · MOTOR 2')),
        V_('jq_mapa', 'Eran las diez y un minuto', off=2.4, hasta='No contenida quiere decir', p=dict(fase='salida')),
        V_('jq_a380', 'No contenida quiere decir', hasta='Algunos restos cayeron', p=dict(estalla=0.6, titulo='FALLO NO CONTENIDO')),
        V_('ja_etiqueta', 'Algunos restos cayeron', dur=4.0, p=dict(texto='BATAM: RESTOS SOBRE UNA ESCUELA, CASAS Y UN COCHE', color=J.AMB)),
        V_('jq_a380', 'En el ala, la metralla', hasta='Y entonces, en la cabina',
           p=dict(estalla=-5.0, danos=dn(0.8, 3.2, 4.8, 6.4), titulo='LOS DAÑOS')),
        V_('vj_palabra', 'Contra una pantalla', dur=2.0, p=dict(texto='UNA PANTALLA', color=J.AMB, size=170)),
        # ================= CAP 2 · MÁS DE OCHENTA AVISOS
        V_('ja_capitulo', 'Los aviones modernos avisan', off=0.1, dur=2.2, p=dict(titulo='MÁS DE OCHENTA AVISOS', sub='PUNTO DE RUTA 2 · AVISOS')),
        V_('jq_avisos', 'Los aviones modernos avisan', off=2.3, hasta='Por casualidad', p=dict(hasta=80, titulo='CADA AVISO, SU LISTA DE PASOS')),
        V_('ja_rotulo', 'Atenderlos llevó', dur=3.0, p=dict(lineas=[('+1 HORA', J.AMB)], y=860, size=90, fondo=False)),
        V_('ja_rotulo', 'Por casualidad', hasta='Decidieron no tener prisa',
           p=dict(lineas=['5 PILOTOS', ('COMANDANTE · COPILOTO', J.WHT), ('RELEVO · 2 DE VERIFICACIÓN', J.AMB)], y=300, size=110, stagger=1.0)),
        V_('jq_mapa', 'Decidieron no tener prisa', hasta='Porque cada aviso', p=dict(fase='espera')),
        V_('ja_rotulo', 'Solo la primera valoración', dur=3.2, p=dict(lineas=[('50 MINUTOS', J.AMB)], y=860, size=90, fondo=False)),
        V_('jq_a380', 'Porque cada aviso', hasta='Iban a tener que aterrizar',
           p=dict(estalla=-5.0, danos=dn(0.0, 0.0, 0.0, 0.0)[1:3], titulo='¿CÓMO VAN A FRENAR?')),
        V_('vj_palabra', 'Iban a tener que aterrizar', dur=2.4, p=dict(texto='POR LOS PELOS', color=J.RED, size=170)),
        # ================= CAP 3 · CIEN METROS (2.º gancho, mitad)
        V_('ja_capitulo', 'Este es el número que más miedo', off=0.1, dur=2.2, p=dict(titulo='CIEN METROS', sub='PUNTO DE RUTA 3 · 100 M')),
        V_('ja_cifra', 'El avión iba a aterrizar', dur=4.0, p=dict(n=50, prefijo='+', sufijo=' T', pie='POR ENCIMA DEL PESO MÁXIMO DE ATERRIZAJE', size=200)),
        V_('jq_pista', 'El ordenador de cálculo', hasta='Bajaron el tren por gravedad', p=dict(peso='+50 T', frena=3.5, titulo='EL ORDENADOR: «ES POSIBLE»')),
        V_('jq_mapa', 'Bajaron el tren por gravedad', hasta='Llegaron unos treinta', p=dict(fase='vuelta')),
        V_('jq_pista', 'Llegaron unos treinta', hasta='Y al parar, la cabina',
           p=dict(peso='+50 T', velocidad='+35 NUDOS', ruedas=4.0, frena=4.0, titulo='SE DETUVO')),
        V_('ja_rotulo', 'Y al parar, la cabina', hasta='Y en ese momento',
           p=dict(lineas=['BATERÍAS', ('UNA SOLA RADIO', J.AMB)], y=340, size=120, stagger=1.0)),
        V_('vj_palabra', 'una última sorpresa', dur=2.0, p=dict(texto='SORPRESA', color=J.RED, size=190)),
        # ================= CAP 4 · EL MOTOR QUE NO SE APAGABA
        V_('ja_capitulo', 'Los pilotos cortaron los motores', off=0.1, dur=2.2, p=dict(titulo='EL MOTOR QUE NO SE APAGABA', sub='PUNTO DE RUTA 4 · MOTOR 1')),
        V_('jq_a380', 'Los pilotos cortaron los motores', off=2.3, hasta='Y había algo peor',
           p=dict(apagados=(2, 3, 4), gira=1, foco=1, titulo='TRES APAGADOS. UNO, NO')),
        V_('ja_etiqueta', 'Y había algo peor', dur=5.0, p=dict(texto='COMBUSTIBLE GOTEANDO · FRENOS CALIENTES', color=J.RED)),
        V_('ja_rotulo', 'Los bomberos rodearon', dur=3.4, p=dict(lineas=[('UNA SOLA ESCALERA', J.CYAN)], y=860, size=90, fondo=False)),
        V_('ja_cifra', 'Ningún herido', off=-1.6, dur=3.4, p=dict(n=0, prefijo='', sufijo=' HERIDOS', pie='469 PERSONAS A BORDO', size=170)),
        V_('jq_motor', 'El motor número uno siguió', hasta='Quedaba una pregunta', p=dict(espuma=2.0, apaga=5.0, titulo='MOTOR 1', sub='HORAS DESPUÉS · ESPUMA')),
        V_('ja_pregunta', 'Quedaba una pregunta', dur=3.6, p=dict(texto='¿POR QUÉ?')),
        # ================= CAP 5 · UNA TUBERÍA
        V_('ja_capitulo', 'La respuesta estaba en una pieza', off=0.1, dur=2.2, p=dict(titulo='UNA TUBERÍA', sub='PUNTO DE RUTA 5 · TUBERÍA')),
        V_('jq_tuberia', 'La respuesta estaba en una pieza', off=2.3, hasta='Con el tiempo, se abrió', p=dict(fase='corte')),
        V_('jq_tuberia', 'Con el tiempo, se abrió', hasta='dejó en tierra sus seis', p=dict(fase='grieta')),
        V_('ja_rotulo', 'dejó en tierra sus seis', hasta='Y la investigación australiana',
           p=dict(lineas=['6 A380 EN TIERRA', ('16 MOTORES', J.AMB)], y=320, size=120, stagger=1.2)),
        V_('ja_rotulo', 'Y la investigación australiana', dur=5.0, p=dict(lineas=['ATSB:', ('UN EQUIPO COMPETENTE', J.CYAN)], y=340, size=110, stagger=0.8)),
        V_('ja_rotulo', 'Otras aerolíneas', dur=3.4, p=dict(lineas=[('SINGAPORE AIRLINES · LUFTHANSA', J.WHT)], y=860, size=70, fondo=False)),
        V_('ja_cifra', 'noventa y cinco millones', dur=3.4, p=dict(n=95, prefijo='', sufijo=' M A$', pie='COMPENSACIÓN DE ROLLS-ROYCE A QANTAS', size=180)),
        V_('ja_rotulo', 'Y el avión, el mismo', dur=4.0, p=dict(lineas=['ABRIL 2012', ('VUELVE A VOLAR', J.CYAN)], y=340, size=120, stagger=0.8)),
        # ================= CIERRE
        V_('ja_final', 'Aterrizar más rápido de lo normal', dur=40, p=dict(destino='EASYJET')),
    ]
    on = t('Porque en este caso'); abre = t('Eran las diez y un minuto')
    for e in ev:
        if e['tipo'] == 'cajanegra':
            e['p'] = dict(abre=abre - on, texto=('¿QUÉ', 'PIEZA?'), resuelto=('UNA', 'TUBERÍA')); e['dur'] = abre - on + 4.0
    for i, c in enumerate([e for e in ev if e['tipo'] == 'ja_capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], off=2.4, dur=4.5, p=dict(caps=CAPS, actual=i)))
    musica = [('Cuatro minutos después de despegar', 'gancho'), ('Cuatro de noviembre', 'relato'), ('Eran las diez y un minuto', 'alarma'),
              ('Los aviones modernos avisan', 'tension'), ('Este es el número que más miedo', 'tension'), ('Llegaron unos treinta', 'alarma'),
              ('Los pilotos cortaron los motores', 'misterio'), ('La respuesta estaba en una pieza', 'tecnico'), ('dejó en tierra sus seis', 'resolucion'),
              ('Aterrizar más rápido de lo normal', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Cuatro minutos después de despegar') + 1.05, t('Y en la cabina empezaron'), t('Y cuando por fin pararon'),
              t('No contenida quiere decir') + 0.6, t('Llegaron unos treinta') + 4.0, t('Con el tiempo, se abrió') + 2.4]
    golpes += [t(e['en']) for e in ev if e['tipo'] == 'vj_palabra']
    return esc, ev, cues, sorted(set(golpes))
