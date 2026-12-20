"""Base 16:9 del vertical de apoyo «Spanair JK5022: los motores funcionaban y no subió» (20/12/2026).
Datos solo del informe CIAIAC A-032/2008 (ver ../2026-10-23_spanair-jk5022/INVESTIGACION.md). Sin morbo: no se muestra el accidente."""
import os, json
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja as T

AFINES = {'pista': ['aeropuerto'], 'aeropuerto': ['pista'], 'cabina': ['pista']}
COMODIN = ['pista']


def pool(vid):
    return [dict(id=x['id'], temas=x['temas'], rec=None) for x in json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))]


def construir(L):
    t = L.t
    esc = [dict(en='Los motores funcionaban', tema=['pista'], plano=1.4), dict(en='Veinte de agosto', tema=['aeropuerto'], plano=1.4),
           dict(en='Para eso existe una alarma', tema=['cabina'], plano=1.4), dict(en='Según el informe oficial', tema=['pista'], plano=1.4)]
    V_ = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    ev = [
        V_('jt_ala', 'Los motores funcionaban', hasta='Veinte de agosto', p=dict(etapas=[(0, 0)], bloqueado=0.3, aviso='FLAPS Y SLATS RECOGIDOS')),
        V_('vj_palabra', 'Los motores funcionaban', dur=2.6, p=dict(texto='MOTORES BIEN · NO SUBIÓ', color=J.RED, size=120)),
        V_('ja_telemetria', 'Veinte de agosto', dur=3.6, p=dict(fecha='20 AGO 2008 · MADRID-BARAJAS · JK5022', visor=True)),
        V_('ja_etiqueta', 'El vuelo jota ka', dur=4.4, p=dict(texto='MD-82 · RUMBO A GRAN CANARIA · 172 A BORDO', color=J.CYAN)),
        V_('jt_ala', 'Pero sus alas no estaban preparadas', hasta='Para eso existe una alarma', p=dict(etapas=[(0, 0)], bloqueado=2.0, aviso='LAS ALAS NO ESTABAN PREPARADAS')),
        V_('vj_cabina', 'Para eso existe una alarma', hasta='Según el informe oficial', p=dict(alt=(0, 40), fuera_wo=0.0)),
        V_('vj_palabra', 'Ese día, nunca sonó', dur=2.4, p=dict(texto='LA ALARMA NUNCA SONÓ', color=J.RED, size=140)),
        V_('ja_informe', 'Según el informe oficial', hasta='¿Cómo pudieron fallar',
           p=dict(cabecera='CIAIAC · INFORME A-032/2008', filas=['Despegue sin flaps ni slats', 'La alarma de configuración (TOWS) no avisó'],
                  conclusion=['ENTRADA EN PÉRDIDA', 'AL DESPEGAR'], nota='Sobrevivieron 18 de las 172 personas a bordo')),
        V_('ja_rotulo', '¿Cómo pudieron fallar', dur=6.0, p=dict(lineas=['¿EL ERROR Y LA ALARMA', ('A LA VEZ?', J.AMB), ('HISTORIA COMPLETA EN EL CANAL', J.CYAN)], y=280, size=100, stagger=1.0)),
    ]
    cues = [(0.0, 'gancho'), (t('Para eso existe una alarma'), 'alarma'), (t('¿Cómo pudieron fallar'), 'final')]
    golpes = [0.05, t('Ese día, nunca sonó')]
    return esc, ev, cues, golpes
