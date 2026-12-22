"""Escenas de «Aloha 243: el avión que perdió el techo en pleno vuelo» (Jager Aviación, 22/12/2026).

Fuente: NTSB AAR-89/03 (ver INVESTIGACION.md).

Fórmula del 22/12 (Muse):
- gancho de 10 palabras con la voz desde el fotograma 1 y el techo que se arranca en el segundo 1;
- un solo mundo continuo (ja7_mundo) con la cámara viajando, sin cortes bruscos;
- «pero / por eso»;
- segundo gancho (la pasajera que vio la grieta) con silencio después de la revelación;
- reenganche cada 60–90 s.
"""
import os, json
import estilo_ja as J

REC = 'RECREACIÓN · IMAGEN GENERADA'
AFINES = {'ventanilla': ['cabina', 'aterrizaje'], 'cabina': ['ventanilla'], 'aterrizaje': ['ventanilla'], 'plataforma': ['aterrizaje']}
COMODIN = ['ventanilla', 'cabina']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    rv = os.path.join(vid, 'MATERIAL', 'revision.json')
    rv = json.load(open(rv)) if os.path.exists(rv) else {'descartes': [], 'retemas': {}}
    fuera = set(rv['descartes'])
    return [dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), rec=REC if (x['tipo'] == 'ia' or x.get('sintetico')) else None)
            for x in cat if x['id'] not in fuera and not x.get('descartado')]


CAPS = ['ESTALLIDO', 'DESCENSO', 'MAUI', 'LA GRIETA', 'LA CAUSA']


def construir(L):
    t = L.t
    E = lambda en, tema, **k: dict(en=en, tema=tema, plano=k.pop('plano', 2.0), **k)
    esc = [E('A veinticuatro mil pies', ['ventanilla', 'cabina'], plano=2.0),
           E('Pero ahora viene lo que más pesa', ['cabina', 'ventanilla'])]
    V_ = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    M = lambda en, hasta, escena, cam, **p: V_('ja7_mundo', en, hasta=hasta, p=dict(escena=escena, cam=cam, **p))
    ev = [
        # ================= GANCHO: el techo se arranca en el segundo 1
        M('A veinticuatro mil pies', 'Noventa y cinco personas', 'estallido', ((1.5, 300, 40), (2.1, -250, 120)), t_estallido=1.2, off=-0.35),
        M('Noventa y cinco personas', 'El avión aterrizó trece', 'sin_techo', ((2.1, -250, 120), (1.5, 0, 40))),
        V_('ja_cifra', 'Noventa y cinco personas', dur=2.8, p=dict(n=95, prefijo='', sufijo=' A BORDO', pie='89 PASAJEROS · TRIPULACIÓN · 1 CONTROLADOR', size=150)),
        M('El avión aterrizó trece', 'Veintiocho de abril', 'sin_techo', ((1.5, 0, 40), (1.1, 0, 0)), rotulo='13 MINUTOS DESPUÉS'),
        V_('vj_palabra', 'Y nadie dijo nada', dur=2.0, p=dict(texto='NADIE DIJO NADA', color=J.AMB, size=150)),
        # ================= CONTEXTO (mismo mundo, antes del estallido)
        M('Veintiocho de abril', 'A la una y cuarenta y seis', 'crucero', ((0.7, 0, 0), (1.0, 100, 0)), alt=(0, 24000), alt_pie='HILO → HONOLULU · 28 ABR 1988'),
        # ================= CAP 1 · ESTALLIDO
        V_('ja_capitulo', 'A la una y cuarenta y seis', off=-0.1, dur=2.0, p=dict(titulo='EL ESTALLIDO', sub='13:46 · 24.000 PIES')),
        M('A la una y cuarenta y seis', 'La puerta de la cabina de vuelo', 'estallido', ((1.0, 100, 0), (1.8, -150, 60)),
          t_estallido=t('un estallido seco') - t('A la una y cuarenta y seis') + 0.3,
          alt=(24000, 24000)),
        M('La puerta de la cabina de vuelo', 'Se han soltado unos cinco', 'sin_techo', ((1.8, -150, 60), (2.6, -520, 100)),
          rotulo='«CIELO AZUL DONDE ESTABA EL TECHO»'),
        M('Se han soltado unos cinco', 'En la cabina, la señal', 'sin_techo', ((2.6, -520, 100), (1.6, -60, 40)), rotulo='≈ 5,5 METROS DE FUSELAJE'),
        M('En la cabina, la señal', 'Si te gusta entender', 'sin_techo', ((1.6, -60, 40), (2.2, -330, 80))),
        V_('ja_rotulo', 'Pero había tres azafatas', dur=4.0, p=dict(lineas=[('3 AZAFATAS DE PIE', J.AMB)], y=860, size=90, fondo=False)),
        V_('vj_bienvenida', 'Si te gusta entender', dur=4.6),
        V_('ja_suscribir', 'suscríbete', dur=3.4),
        # ================= CAP 2 · DESCENSO
        V_('ja_capitulo', 'El comandante toma los mandos', off=-0.1, dur=2.0, p=dict(titulo='EL DESCENSO', sub='MÁSCARAS · AEROFRENOS · 7700')),
        M('El comandante toma los mandos', 'A catorce mil pies', 'descenso', ((1.3, 0, 0), (1.0, 0, -40)), alt=(24000, 14000), alt_pie='BAJANDO · 4.100 FT/MIN'),
        V_('vj_palabra', 'siete siete cero cero', dur=2.2, p=dict(texto='7700', color=J.RED, size=230)),
        M('A catorce mil pies', 'Más abajo, el comandante', 'descenso', ((1.0, 0, -40), (0.9, 80, 0)), alt=(14000, 9000), alt_pie='TORRE DE MAUI'),
        # ================= CAP 3 · MAUI
        V_('ja_capitulo', 'Más abajo, el comandante', off=-0.1, dur=2.0, p=dict(titulo='MAUI', sub='FLAPS 5 · 170 NUDOS')),
        M('Más abajo, el comandante', 'A la una y cincuenta y ocho', 'aproximacion', ((0.9, 80, 0), (0.8, 0, 80)), alt=(9000, 1000), alt_pie='FLAPS 5 · 170 KT'),
        V_('ja_rotulo', 'Y los problemas no paran', dur=5.0, p=dict(lineas=['SIN LUZ DEL TREN DE MORRO', ('MOTOR IZQUIERDO PARADO', J.RED)], y=200, size=70, stagger=1.0, fondo=False)),
        M('A la una y cincuenta y ocho', 'Pero ahora viene lo que más', 'pista', ((0.8, 0, 200), (0.9, -200, 230)), rotulo='13:58 · KAHULUI'),
        # ================= CAP 4 · LA GRIETA (2.º gancho, con silencio después)
        V_('ja_capitulo', 'Pero ahora viene lo que más', off=-0.1, dur=2.2, p=dict(titulo='LA GRIETA', sub='ANTES DE DESPEGAR · HILO')),
        V_('ja7_grieta', 'Antes de despegar, en Hilo', hasta='¿Por qué había una grieta?', p=dict(titulo='UNA GRIETA EN UNA FILA DE REMACHES')),
        V_('vj_palabra', 'No se lo dijo a nadie', dur=2.6, p=dict(texto='NO SE LO DIJO A NADIE', color=J.RED, size=120)),
        # ================= CAP 5 · LA CAUSA
        V_('ja_capitulo', '¿Por qué había una grieta?', off=-0.1, dur=2.0, p=dict(titulo='LA CAUSA', sub='NTSB AAR-89/03')),
        V_('ja7_junta', 'Porque este avión era de', hasta='En este avión, ese pegado', p=dict(fase='respira')),
        V_('ja7_junta', 'En este avión, ese pegado', hasta='La ene te ese be concluyó', p=dict(fase='falla')),
        V_('ja_rotulo', 'La ene te ese be concluyó', hasta='Una grieta que alguien vio',
           p=dict(lineas=['CAUSA PROBABLE', ('EL MANTENIMIENTO NO LO DETECTÓ', J.AMB), ('LA FAA NO LO EVALUÓ BIEN', J.WHT)], y=300, size=90, stagger=1.2)),
        V_('ja_rotulo', 'Una grieta que alguien vio', dur=6.0,
           p=dict(lineas=['UNA GRIETA QUE ALGUIEN VIO', ('89.680 CICLOS', J.AMB), ('UN MANTENIMIENTO QUE NO LO DETECTÓ', J.AMB)], y=300, size=80, stagger=1.2)),
        V_('ja_final', 'Tres años antes, en Japón', dur=40, p=dict(destino='JAL 123')),
    ]
    for i, c in enumerate([e for e in ev if e['tipo'] == 'ja_capitulo']):
        ev.append(dict(tipo='progreso', en=c['en'], off=2.1, dur=3.6, p=dict(caps=CAPS, actual=i)))
    musica = [('A veinticuatro mil pies', 'gancho'), ('Veintiocho de abril', 'relato'), ('A la una y cuarenta y seis', 'alarma'),
              ('El comandante toma los mandos', 'tension'), ('Más abajo, el comandante', 'tension'), ('A la una y cincuenta y ocho', 'resolucion'),
              ('Pero ahora viene lo que más', 'misterio'), ('¿Por qué había una grieta?', 'tecnico'), ('Tres años antes, en Japón', 'final')]
    cues = sorted((t(en), m) for en, m in musica)
    golpes = [t('A veinticuatro mil pies') + 0.55, t('un estallido seco') + 0.3, t('No se lo dijo a nadie')]
    golpes += [t(e['en']) for e in ev if e['tipo'] == 'ja_capitulo']
    return esc, ev, cues, sorted(set(golpes))
