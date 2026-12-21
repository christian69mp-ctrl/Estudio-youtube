"""Escenas de «Learjet de Florida: la cola se rompió en el aire» (Jager Aviación, 21/12/2026).

Fuente: informe preliminar de la NTSB ERA27MA026.

Puertas de la corrección de Jager del 21/12:
- gancho en el segundo 0 (la pieza de la cola que se separa);
- pago antes del 0:30;
- una animación por frase;
- segundo gancho en el mayday.

No se nombra a nadie y no se usa el audio de radio. El avión es genérico: no es el real.
"""
import os, json
import estilo_ja as J
import vuelo_ja as V

REC = 'RECREACIÓN · IMAGEN GENERADA'
AFINES = {'jet': ['tormenta', 'cabina'], 'tormenta': ['lluvia', 'jet'], 'lluvia': ['tormenta'], 'control': ['cabina', 'informe'],
          'cabina': ['control', 'lluvia'], 'florida': ['tormenta'], 'emergencia': ['florida'], 'informe': ['control']}
COMODIN = ['tormenta', 'jet']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    rv = os.path.join(vid, 'MATERIAL', 'revision.json')
    rv = json.load(open(rv)) if os.path.exists(rv) else {'descartes': [], 'retemas': {}}
    fuera = set(rv['descartes'])
    return [dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None)
            for x in cat if x['id'] not in fuera and not x.get('descartado')]


CAPS = ['TORM', 'HIELO', 'MAYDAY', 'PIEZAS', 'FDR']


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, plano=k.pop('plano', 1.7), **k)
    esc = [
        E('Este trozo de la cola', ['tormenta', 'jet'], plano=1.4, tr='blanco'),
        E('Nueve personas a bordo', ['tormenta', 'lluvia']),
        E('Uno de noviembre', ['florida', 'jet']),
        E('El dieciséis de diciembre', ['informe', 'control']),
        E('Si te gusta entender', ['jet', 'tormenta']),
        E('El vuelo salió de', ['jet', 'tormenta'], tr='logo'),
        E('La respuesta desde la cabina', ['cabina', 'lluvia']),
        E('«Estamos cogiendo algo de hielo', ['cabina', 'lluvia'], tr='logo'),
        E('Veintinueve segundos después', ['tormenta', 'control']),
        E('Los vídeos grabados desde tierra', ['florida', 'emergencia']),
        E('Los investigadores encontraron', ['florida', 'informe'], tr='logo'),
        E('Lo que sí se sabe', ['jet', 'tormenta']),
        E('El avión salió de fábrica', ['cabina', 'informe'], tr='logo'),
        E('Repasemos lo que dice', ['informe', 'tormenta']),
    ]
    V_ = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    B = lambda en, hasta, **p: V_('vj_vuelo', en, hasta=hasta, p=dict(sprite=p.pop('sprite', 'lj60'), **p))
    ev = [
        # ================= GANCHO
        V_('jl_cola', 'Este trozo de la cola', off=-0.4, hasta='Y en el último segundo', p=dict(separa=1.0, aviso='APARECIÓ A 6 KM DEL IMPACTO')),
        V_('ja_cifra', 'Y en el último segundo', dur=4.6, p=dict(n=50000, prefijo='+', sufijo=' PIES/MIN', pie='CÁLCULO DE LA NTSB · ÚLTIMO DATO ADS-B', size=170)),
        V_('jl_meteo', 'Nueve personas a bordo', hasta='Uno de noviembre', p=dict(texto='LES HABÍAN AVISADO')),
        V_('jl_grabadoras', 'porque la grabadora que guarda', hasta='Uno de noviembre', p=dict(titulo='LA GRABADORA DE DATOS')),
        V_('jl_florida', 'Uno de noviembre', hasta='El dieciséis de diciembre', p=dict(fase='ruta')),
        V_('ja_rotulo', 'Murieron los nueve ocupantes', dur=3.4, p=dict(lineas=[('9 A BORDO', J.RED), ('2 PILOTOS · 7 PASAJEROS', J.WHT)], y=320, size=110, stagger=0.8)),
        V_('ja_telemetria', 'El dieciséis de diciembre', dur=3.6, p=dict(fecha='16 DIC 2026 · NTSB · INFORME PRELIMINAR ERA27MA026', visor=True)),
        V_('ja_rotulo', 'Sin inventar la causa', dur=3.0, p=dict(lineas=[('SIN INVENTAR LA CAUSA', J.AMB)], y=420, size=110)),
        V_('cajanegra', 'Pero primero hay que mirar', dur=60),
        V_('jl_meteo', 'Pero primero hay que mirar', hasta='Si te gusta entender'),
        V_('vj_bienvenida', 'Si te gusta entender', dur=4.6),
        V_('ja_suscribir', 'suscríbete', dur=3.4),
        # ================= CAP 1 · TORMENTA
        V_('ja_capitulo', 'El vuelo salió de', off=0.3, dur=2.2, p=dict(titulo='UNA TORMENTA DE 100 MILLAS', sub='PUNTO DE RUTA 1 · TORM')),
        V_('jl_florida', 'Hacia las doce y cuarto', hasta='A las doce y treinta y dos', p=dict(fase='ruta')),
        V_('jl_florida', 'A las doce y treinta y dos', hasta='La respuesta desde la cabina', p=dict(fase='aviso')),
        V_('ja_etiqueta', 'tiene muy mala pinta', dur=4.0, p=dict(texto='CONTROL: «THAT TURN TO FREEPORT LOOKS PRETTY NASTY»', color=J.RED)),
        V_('ja_cita', 'La respuesta desde la cabina', dur=3.6, p=dict(lineas=['«WE\'RE GOING', 'TO LOOK AT IT»'], autor='Copiloto · 12:32 · NTSB', size=100)),
        V_('ja_altimetro', 'El avión volaba a cuarenta', dur=4.0, p=dict(a=41000, b=35000, unidad='FT', paso=1000, escala=0.03)),
        V_('jl_meteo', 'Y a las doce y treinta y nueve', hasta='Hasta aquí, todo parece', p=dict(texto='12:40 · 70 MILLAS DE PRECIPITACIÓN')),
        V_('ja_rotulo', 'Hasta aquí, todo parece', dur=4.0, p=dict(lineas=['12:44', ('LA PRIMERA SEÑAL', J.AMB)], y=340, size=120, stagger=0.8)),
        # ================= CAP 2 · HIELO
        V_('ja_capitulo', '«Estamos cogiendo algo de hielo', off=0.2, dur=2.2, p=dict(titulo='HIELO A 35.000 PIES', sub='PUNTO DE RUTA 2 · HIELO')),
        V_('vj_cabina', '«Estamos cogiendo algo de hielo', hasta='A las doce y cuarenta y seis', p=dict(alt=(35000, 35000), fuera_wo=0.3)),
        V_('ja_etiqueta', 'Menos cuarenta y seis grados', dur=3.6, p=dict(texto='−46 °C · HIELO CLARO, LIGERO', color=J.ICE)),
        V_('vj_cabina', 'A las doce y cuarenta y seis', hasta='A las doce y cuarenta y siete', p=dict(alt=(35000, 35300), banco=(-6, 8), fuera_wo=0.2)),
        V_('ja_rotulo', 'El controlador consultó a otro vuelo', dur=3.0, p=dict(lineas=[('SIN RESPUESTA', J.AMB)], y=860, size=90, fondo=False)),
        V_('jl_caida', 'A las doce y cuarenta y siete', hasta='Veintinueve segundos después'),
        # ================= CAP 3 · MAYDAY (2.º gancho)
        V_('ja_capitulo', 'Veintinueve segundos después', off=0.1, dur=2.0, p=dict(titulo='MAYDAY', sub='PUNTO DE RUTA 3 · MAYDAY')),
        V_('vj_palabra', 'Mayday, mayday', dur=2.2, p=dict(texto='MAYDAY', color=J.RED, size=230)),
        V_('ja_telemetria', 'Mayday, mayday', off=2.2, dur=3.0, p=dict(fecha='12:48:29 · −8.000 → −10.000 FT/MIN', visor=True)),
        V_('vj_cabina', 'Diez segundos después, otra llamada', hasta='A las doce y cuarenta y nueve y tres', p=dict(alt=(30000, 22000), banco=(10, 40), fuera_wo=0.5, alarma=0.3, alarma_txt='OVERSPEED')),
        V_('ja_cifra', 'y bajaba a veinte mil', dur=3.6, p=dict(n=20000, sufijo=' FT/MIN', pie='12:48:39 · SOBREVELOCIDAD', size=180)),
        V_('vj_cabina', 'A las doce y cuarenta y nueve y tres', hasta='El último dato del radar', p=dict(alt=(15000, 6000), banco=(40, 60), fuera_wo=0.6)),
        V_('ja_etiqueta', 'inclinado sesenta grados', dur=3.4, p=dict(texto='12:49:03 · ALABEO DE 60°', color=J.RED)),
        V_('jl_caida', 'El último dato del radar', hasta='Los vídeos grabados desde tierra'),
        V_('jl_florida', 'Los vídeos grabados desde tierra', hasta='Pero lo más inquietante', p=dict(fase='final')),
        V_('ja_rotulo', 'En tierra, dos personas', dur=3.0, p=dict(lineas=[('2 HERIDOS LEVES EN TIERRA', J.AMB)], y=860, size=80, fondo=False)),
        V_('vj_palabra', 'Estaba a kilómetros de allí', dur=2.0, p=dict(texto='A KILÓMETROS', color=J.AMB, size=170)),
        # ================= CAP 4 · PIEZAS
        V_('ja_capitulo', 'Los investigadores encontraron', off=0.2, dur=2.2, p=dict(titulo='PIEZAS A KILÓMETROS', sub='PUNTO DE RUTA 4 · PIEZAS')),
        V_('jl_piezas', 'Los investigadores encontraron', hasta='El timón de profundidad es la superficie'),
        V_('jl_cola', 'El timón de profundidad es la superficie', hasta='Lo que el informe no dice', p=dict(separa=4.0, aviso='SE SEPARÓ EN EL AIRE')),
        V_('ja_etiqueta', 'Así lo dijo ya en noviembre', dur=4.0, p=dict(texto='T. CHAPMAN (NTSB), 3 NOV: «PARTE DE LA COLA SE SOLTÓ ANTES DEL IMPACTO»', color=J.CYAN)),
        V_('ja_dos_informes', 'Lo que el informe no dice', hasta='Lo que sí se sabe',
           p=dict(a=('HIPÓTESIS A', 'SE ROMPE → CAE'), b=('HIPÓTESIS B', 'CAE → SE ROMPE'))),
        V_('ja_rotulo', 'Y el preliminar no elige', dur=3.0, p=dict(lineas=[('EL INFORME NO ELIGE', J.AMB)], y=860, size=80, fondo=False)),
        B('Lo que sí se sabe', 'Y para responder a esa pregunta', modo='bajo_nubes', avion=(-0.2, 0.30, 1.1, 0.75), esc=0.8, inclin=18, vel=2200,
          etiquetas=[(0.4, 'VELOCIDAD MÁXIMA DE DISEÑO', (0.06, 0.10), J.RED)], rec='RECREACIÓN · AVIÓN GENÉRICO, NO EL REAL'),
        V_('vj_palabra', 'Por eso la palabra sobrevelocidad', dur=2.4, p=dict(texto='SOBREVELOCIDAD', color=J.RED, size=160)),
        # ================= CAP 5 · LA GRABADORA QUE NO ESTABA
        V_('ja_capitulo', 'El avión salió de fábrica', off=0.2, dur=2.2, p=dict(titulo='LA GRABADORA QUE NO ESTABA', sub='PUNTO DE RUTA 5 · FDR')),
        V_('jl_grabadoras', 'El avión salió de fábrica', hasta='Sin datos de vuelo'),
        V_('ja_rotulo', 'Y aquí no lo vamos a suponer', dur=3.0, p=dict(lineas=[('SIN SUPOSICIONES', J.AMB)], y=860, size=80, fondo=False)),
        V_('ja_rotulo', 'Sin datos de vuelo', dur=5.0, p=dict(lineas=[('ADS-B', J.CYAN), ('RADIO', J.CYAN), ('VÍDEOS', J.CYAN)], y=300, size=120, stagger=0.8)),
        V_('ja_rotulo', 'Y el informe final', dur=3.6, p=dict(lineas=['INFORME FINAL', ('12–24 MESES', J.AMB)], y=340, size=120, stagger=0.8)),
        # ================= CIERRE
        V_('jp_fichas', 'Repasemos lo que dice', hasta='¿Qué crees que pasó primero',
           p=dict(items=[('12:32', 'AVISO DE TORMENTA · 100 MILLAS', J.AMB), ('12:44', 'HIELO LIGERO · −46 °C', J.ICE), ('12:47', 'TURBULENCIA · ±700 FT', J.AMB),
                         ('12:48:29', 'MAYDAY', J.RED), ('12:49:42', '325 FT · ÚLTIMO DATO', J.RED)], paso=3.6, titulo='LO QUE DICE EL INFORME')),
        V_('ja_rotulo', '¿Qué crees que pasó primero', dur=6.0, p=dict(lineas=['¿ROTURA O CAÍDA?', ('EN LOS COMENTARIOS', J.AMB)], y=320, size=110, stagger=1.0)),
        V_('jm_mapa', 'Un avión sin grabadora de datos', hasta='Es el eme hache', p=dict(fase='arcos', n=7, titulo='LAS DOS GRABADORAS, EN EL FONDO DEL MAR')),
        V_('ja_final', 'Es el eme hache', dur=40, p=dict(destino='MH370')),
    ]
    on = t('Pero primero hay que mirar'); abre = t('El avión salió de fábrica')
    for e in ev:
        if e['tipo'] == 'cajanegra':
            e['p'] = dict(abre=abre - on, texto=('¿CÓMO', 'CAYÓ?'), resuelto=('SIN', 'DATOS')); e['dur'] = abre - on + 5.0
    for i, c in enumerate([e for e in ev if e['tipo'] == 'ja_capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], off=2.4, dur=4.5, p=dict(caps=CAPS, actual=i)))
    musica = [('Este trozo de la cola', 'gancho'), ('Uno de noviembre', 'relato'), ('El vuelo salió de', 'tension'),
              ('«Estamos cogiendo algo de hielo', 'misterio'), ('Veintinueve segundos después', 'alarma'), ('Los vídeos grabados desde tierra', 'duelo'),
              ('Los investigadores encontraron', 'tecnico'), ('El avión salió de fábrica', 'misterio'), ('Repasemos lo que dice', 'resolucion'),
              ('Un avión sin grabadora de datos', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('Este trozo de la cola') + 0.9, t('Y en el último segundo'), t('Mayday, mayday'), t('Diez segundos después, otra llamada')]
    golpes += [t(e['en']) for e in ev if e['tipo'] == 'vj_palabra']
    return esc, ev, cues, sorted(set(golpes))
