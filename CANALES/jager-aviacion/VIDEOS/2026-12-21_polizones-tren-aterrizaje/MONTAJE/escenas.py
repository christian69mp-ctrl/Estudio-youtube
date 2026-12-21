"""Escenas de «Polizón en el tren de aterrizaje: 3 de cada 4 mueren» (Jager Aviación, 21/12/2026).

Puertas de la corrección de Jager del 21/12:
- gancho en el segundo 0 (el tren se recoge);
- las tres pruebas antes del 0:30;
- una animación por frase;
- 2.º gancho en «11 horas».

Siluetas neutras; nunca un cuerpo ni una caída. No se nombra a nadie.
"""
import os, json
import estilo_ja as J
import vuelo_ja as V

REC = 'RECREACIÓN · IMAGEN GENERADA'
AFINES = {'tren': ['despegue', 'aterrizaje'], 'despegue': ['avion', 'tren'], 'aterrizaje': ['tren', 'pista'], 'avion': ['despegue'],
          'valla': ['seguridad', 'aeropuerto'], 'seguridad': ['valla'], 'aeropuerto': ['pista', 'valla'], 'pista': ['aeropuerto', 'aterrizaje'],
          'frio': ['avion'], 'carguero': ['aeropuerto', 'avion'], 'londres': ['aterrizaje'], 'oxigeno': ['avion']}
COMODIN = ['avion', 'despegue']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    rv = os.path.join(vid, 'MATERIAL', 'revision.json')
    rv = json.load(open(rv)) if os.path.exists(rv) else {'descartes': [], 'retemas': {}}
    fuera = set(rv['descartes'])
    return [dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None)
            for x in cat if x['id'] not in fuera and not x.get('descartado')]


CAPS = ['HUECO', 'ARRIBA', 'BAJAR', 'VIVOS', 'LISTA']
ROJO = (255, 90, 80)


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, plano=k.pop('plano', 1.7), **k)
    esc = [
        E('Segundos después de despegar', ['despegue', 'tren'], plano=1.4, tr='blanco'),
        E('Y hace solo unos días', ['aeropuerto', 'pista']),
        E('Para sobrevivir ahí dentro', ['tren', 'avion']),
        E('Las autoridades nigerianas', ['aeropuerto', 'seguridad']),
        E('Si te gustan los casos', ['avion', 'despegue']),
        E('El tren de aterrizaje de un avión grande', ['tren', 'despegue'], tr='logo'),
        E('Y en la cabina nadie lo sabe', ['avion', 'despegue']),
        E('A la altura de crucero', ['avion', 'frio'], tr='logo'),
        E('Para hacerte una idea', ['oxigeno', 'avion']),
        E('Lo que decide quién vive', ['frio', 'avion']),
        E('El treinta de junio', ['londres', 'aterrizaje'], tr='logo'),
        E('Enero de dos mil veintidós', ['carguero', 'aeropuerto'], tr='logo'),
        E('No es el único', ['valla', 'aeropuerto']),
        E('Y en septiembre de dos mil veinticinco', ['pista', 'aeropuerto']),
        E('Pero estos casos son la excepción', ['avion', 'despegue']),
        E('En diciembre de dos mil veinticuatro', ['aterrizaje', 'pista'], tr='logo'),
        E('Los aeropuertos responden siempre igual', ['valla', 'seguridad']),
        E('Esa misma falta de oxígeno', ['oxigeno', 'avion']),
    ]
    V_ = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    B = lambda en, hasta, **p: V_('vj_vuelo', en, hasta=hasta, p=dict(sprite=p.pop('sprite', 'b777'), **p))
    ev = [
        # ================= GANCHO (0:00–1:20)
        V_('jp_tren', 'Segundos después de despegar', hasta='De cada cuatro personas', p=dict(fase='sube')),
        V_('jp_siluetas', 'De cada cuatro personas', hasta='Y hace solo unos días'),
        V_('ja_telemetria', 'Y hace solo unos días', dur=3.2, p=dict(fecha='19 DIC 2026 · ABUYA (NIGERIA) · AIR FRANCE', visor=True)),
        V_('ja_etiqueta', 'encontraron a un hombre', dur=3.6, p=dict(texto='ESCONDIDO BAJO EL AVIÓN · CONFIRMA LA FAAN', color=J.AMB)),
        V_('jp_pruebas', 'Para sobrevivir ahí dentro', hasta='Y aun así, algunos sobreviven', p=dict(paso=2.6)),
        V_('cajanegra', 'Y aun así, algunos sobreviven', dur=60),
        V_('ja_rotulo', 'Al final vas a conocer', dur=4.0, p=dict(lineas=[('11 HORAS', J.CYAN), ('Y SOBREVIVIÓ', J.WHT)], y=320, size=130, stagger=0.8)),
        V_('ja_rotulo', 'Las autoridades nigerianas', dur=4.4, p=dict(lineas=['¿LLEGÓ VOLANDO?', ('SIN ACLARAR', J.AMB)], y=340, size=110, stagger=1.0)),
        V_('vj_palabra', 'hace casi ochenta años', dur=2.0, p=dict(texto='DESDE 1947', color=J.AMB, size=170)),
        V_('vj_bienvenida', 'Si te gustan los casos', dur=4.6),
        V_('ja_suscribir', 'suscríbete', dur=3.4),
        # ================= CAP 1 · EL HUECO
        V_('ja_capitulo', 'El tren de aterrizaje de un avión grande', off=0.3, dur=2.2, p=dict(titulo='PRUEBA 1 · EL HUECO', sub='PUNTO DE RUTA 1 · HUECO')),
        V_('jp_tren', 'Mientras el avión está en tierra', hasta='Y en la cabina nadie lo sabe', p=dict(fase='sube', titulo='EL ÚNICO RINCÓN LIBRE')),
        V_('jp_indicador', 'Y en la cabina nadie lo sabe', hasta='Y hay otra forma de perder'),
        V_('jp_tren', 'Y hay otra forma de perder', hasta='Pero los que superan la primera', p=dict(fase='baja', titulo='1970 · LAS COMPUERTAS SE ABREN', aviso='CAÍDA DESDE 60 m')),
        B('Pero los que superan la primera', 'A la altura de crucero', modo='nubes_arriba', avion=(-0.2, 0.62, 0.9, 0.30), esc=0.9, inclin=-8,
          etiquetas=[(0.4, 'DE 60 m A 10.000 m', (0.06, 0.10), J.AMB)]),
        # ================= CAP 2 · ARRIBA
        V_('ja_capitulo', 'A la altura de crucero', off=0.2, dur=2.2, p=dict(titulo='PRUEBA 2 · ARRIBA', sub='PUNTO DE RUTA 2 · ARRIBA')),
        V_('jp_altura', 'A la altura de crucero', hasta='Para hacerte una idea'),
        V_('jp_altura', 'Para hacerte una idea', hasta='Un estudio de la Administración', p=dict(crono=True)),
        V_('vj_palabra', 'no cae ninguna máscara', dur=2.0, p=dict(texto='SIN MÁSCARA', color=J.RED, size=170)),
        V_('ja_cita', 'Un estudio de la Administración', hasta='Ese estudio analizó once casos',
           p=dict(lineas=['«TODOS PIERDEN', 'EL CONOCIMIENTO»'], autor='FAA · Survival at High Altitudes: Wheel-Well Passengers · 1996', size=100)),
        V_('jp_siluetas', 'Ese estudio analizó once casos', hasta='Lo que decide quién vive',
           p=dict(rojos=55, blancos_resaltan=True, titulo='11 CASOS · 5 SOBREVIVEN', nota='ESQUEMA · PROPORCIÓN DEL ESTUDIO DE 1996')),
        V_('ja_rotulo', 'Lo que decide quién vive', dur=4.6, p=dict(lineas=['UNA CARRERA', ('FRÍO', J.ICE), ('CONTRA OXÍGENO', J.MAG)], y=280, size=110, stagger=0.9)),
        V_('jp_cuerpo', 'Cuando el cuerpo se enfría', hasta='Y hay una tercera clave'),
        V_('jp_altura', 'Y hay una tercera clave', hasta='Por eso hay quien sobrevive', p=dict(descenso=True)),
        V_('ja_rotulo', 'Pero falta la tercera prueba', dur=3.4, p=dict(lineas=[('PRUEBA 3', J.RED), ('UN JARDÍN DE LONDRES', J.WHT)], y=330, size=120, stagger=0.8)),
        # ================= CAP 3 · BAJAR
        V_('ja_capitulo', 'El treinta de junio', off=0.2, dur=2.2, p=dict(titulo='PRUEBA 3 · BAJAR', sub='PUNTO DE RUTA 3 · BAJAR')),
        V_('ja_telemetria', 'El treinta de junio', dur=3.4, p=dict(fecha='30 JUN 2019 · NAIROBI → LONDRES-HEATHROW', visor=True)),
        V_('jp_tren', 'Cuando el avión bajó el tren', hasta='En el hueco del tren, la policía', p=dict(fase='baja', titulo='AL BAJAR EL TREN', aviso='CLAPHAM · LONDRES')),
        V_('jp_fichas', 'En el hueco del tren, la policía', hasta='Es la última prueba',
           p=dict(items=[('BOLSA', 'ENCONTRADA EN EL HUECO DEL TREN', J.AMB), ('AGUA', 'Y ALGO DE COMIDA', J.AMB), ('NOMBRE', 'NUNCA SE SUPO', J.WHT)], paso=0.9)),
        V_('ja_rotulo', 'Es la última prueba', dur=4.0, p=dict(lineas=['LLEGAR CON VIDA', ('Y CAER ENCIMA DEL DESTINO', J.RED)], y=330, size=100, stagger=1.2)),
        # ================= CAP 4 · LOS QUE SOBREVIVIERON (2.º gancho)
        V_('ja_capitulo', 'Enero de dos mil veintidós', off=0.1, dur=2.0, p=dict(titulo='LOS QUE SOBREVIVIERON', sub='PUNTO DE RUTA 4 · VIVOS')),
        V_('ja_cifra', 'Enero de dos mil veintidós', dur=4.2, p=dict(n=11, sufijo=' HORAS', pie='JOHANNESBURGO → NAIROBI → ÁMSTERDAM · 747 DE CARGA', size=230)),
        V_('vj_palabra', 'los operarios encuentran a un hombre', dur=2.0, p=dict(texto='VIVO', color=(90, 230, 140), size=220)),
        V_('jp_altura', 'Según la policía neerlandesa', hasta='No es el único', p=dict(hasta=11000)),
        V_('ja_telemetria', 'No es el único', dur=3.4, p=dict(fecha='20 ABR 2014 · SAN JOSÉ → MAUI · 5 H 30 MIN', visor=True)),
        B('se metió en el tren de un avión que iba a Hawái', 'Llegó a Maui', modo='oceano', avion=(-0.1, 0.45, 0.8, 0.42), esc=0.9,
          etiquetas=[(0.4, '≈ 11.000 m · 5 H 30 MIN', (0.06, 0.10), J.CYAN)]),
        V_('ja_cita', 'Uno de los consultores', hasta='Y en septiembre de dos mil veinticinco',
           p=dict(lineas=['«DABA POR HECHO', 'QUE TODOS MORÍAN»'], autor='Consultor de seguridad aeroportuaria · 2014', size=100)),
        V_('ja_telemetria', 'Y en septiembre de dos mil veinticinco', dur=3.4, p=dict(fecha='21 SEP 2025 · KABUL → DELHI · 13 AÑOS', visor=True)),
        V_('ja_rotulo', 'Acababa de volar desde Kabul', dur=4.0, p=dict(lineas=[('≈ 94 MIN', J.CYAN), ('EN EL TREN', J.WHT)], y=330, size=130, stagger=0.8)),
        V_('jp_siluetas', 'Pero estos casos son la excepción', hasta='Y hay un patrón', p=dict(blancos_resaltan=True, titulo='LA EXCEPCIÓN: 1 DE CADA 4')),
        V_('ja_rotulo', 'Y hay un patrón', dur=5.0, p=dict(lineas=[('HOMBRES', J.CYAN), ('MENORES DE 30', J.CYAN), ('MUCHOS SIN IDENTIFICAR', J.AMB)], y=260, size=100, stagger=1.0)),
        # ================= CAP 5 · LA LISTA SIGUE
        V_('ja_capitulo', 'En diciembre de dos mil veinticuatro', off=0.1, dur=2.0, p=dict(titulo='LA LISTA SIGUE', sub='PUNTO DE RUTA 5 · LISTA')),
        V_('jp_fichas', 'En diciembre de dos mil veinticuatro', hasta='Y ahora, Abuya',
           p=dict(items=[('DIC 2024', 'CHICAGO → MAUI · UN CUERPO EN EL TREN', ROJO), ('ENE 2025', 'FLORIDA · 2 ADOLESCENTES', ROJO),
                         ('SEP 2025', 'CHARLOTTE · VUELO DESDE EUROPA', ROJO)], paso=3.4, titulo='LA LISTA SIGUE')),
        V_('ja_telemetria', 'Y ahora, Abuya', dur=3.0, p=dict(fecha='19 DIC 2026 · ABUYA', visor=True)),
        V_('ja_rotulo', 'Los aeropuertos responden', dur=4.6, p=dict(lineas=[('+ VALLAS', J.CYAN), ('+ CÁMARAS', J.CYAN), ('+ REVISIONES', J.CYAN)], y=280, size=110, stagger=0.8)),
        V_('ja_rotulo', 'Y tú, ¿crees que los aeropuertos', dur=6.0, p=dict(lineas=['¿SE PUEDE EVITAR?', ('EN LOS COMENTARIOS', J.AMB)], y=320, size=110, stagger=1.0)),
        V_('jp_altura', 'Esa misma falta de oxígeno', hasta='Es la historia del Helios', p=dict(crono=True)),
        V_('ja_final', 'Es la historia del Helios', dur=40, p=dict(destino='HELIOS 522 · EL AVIÓN FANTASMA')),
    ]
    on = t('Y aun así, algunos sobreviven'); abre = t('Enero de dos mil veintidós')
    for e in ev:
        if e['tipo'] == 'cajanegra':
            e['p'] = dict(abre=abre - on, texto=('¿QUIÉN', 'SOBREVIVE?'), resuelto=('11 HORAS', 'VIVO')); e['dur'] = abre - on + 5.0
    for i, c in enumerate([e for e in ev if e['tipo'] == 'ja_capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], off=2.4, dur=4.5, p=dict(caps=CAPS, actual=i)))
    musica = [('Segundos después de despegar', 'gancho'), ('Para sobrevivir ahí dentro', 'tension'), ('Si te gustan los casos', 'relato'),
              ('El tren de aterrizaje de un avión grande', 'tecnico'), ('A la altura de crucero', 'tension'), ('Lo que decide quién vive', 'misterio'),
              ('El treinta de junio', 'duelo'), ('Enero de dos mil veintidós', 'revelacion'), ('Pero estos casos son la excepción', 'relato'),
              ('En diciembre de dos mil veinticuatro', 'duelo'), ('Esa misma falta de oxígeno', 'resolucion'), ('Es la historia del Helios', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Segundos después de despegar') + 0.05, t('De cada cuatro personas'), t('Cuando el avión bajó el tren'), t('Enero de dos mil veintidós')]
    golpes += [t(e['en']) for e in ev if e['tipo'] == 'vj_palabra']
    return esc, ev, cues, sorted(set(golpes))
