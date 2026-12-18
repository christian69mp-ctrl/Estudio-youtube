"""Base 16:9 del vertical «Aena NO dice qué se llevaron» (Jager Aviación, 18/12/2026). Solo lo que consta en las fuentes."""
import os, json
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja as T

AFINES = {'aeropuerto': ['datos'], 'datos': ['aeropuerto']}
COMODIN = ['aeropuerto']


def pool(vid):
    cat = json.load(open(os.path.join(vid, 'MATERIAL', 'catalogo.json')))
    return [dict(id=x['id'], temas=x['temas'], rec=None) for x in cat]


def construir(L):
    t = L.t
    esc = [dict(en='Aena NO dice', tema=['aeropuerto'], plano=1.4), dict(en='Los aeropuertos siguieron', tema=['aeropuerto'], plano=1.4),
           dict(en='Lo que sí sabemos', tema=['datos'], plano=1.4)]
    V_ = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    ev = [
        V_('vj_terminal', 'Aena NO dice', hasta='Los aeropuertos siguieron',
           p=dict(titulo='AENA · 14 DIC 2026', lineas=['ACCESO NO AUTORIZADO ........ AGENTE EXTERNO', 'REPOSITORIOS DOCUMENTALES ... FILTRACIÓN',
                                                      'COMUNICADO PÚBLICO .......... 16 DIC', 'OPERACIÓN DE AEROPUERTOS .... NORMAL'])),
        V_('vj_palabra', 'Aena NO dice', dur=2.2, p=dict(texto='AENA NO DICE QUÉ SE LLEVARON', color=J.RED, size=110)),
        V_('ja_rotulo', 'Los aeropuertos siguieron', dur=2.8, p=dict(lineas=[('AEROPUERTOS: NORMALIDAD', J.CYAN)], y=420, size=120)),
        V_('ja_informe', 'Pero el comunicado no dice', hasta='Lo que sí sabemos',
           p=dict(cabecera='COMUNICADO DE AENA · LO QUE NO DICE', filas=['¿Qué documentos? ......... NO CONSTA', '¿Cuántos afectados? ....... NO CONSTA',
                                                                         '¿Quién fue? .............. NO CONSTA'], conclusion=['SIN DETALLES'])),
        V_('ja_rotulo', 'Lo que sí sabemos', dur=8.5, p=dict(lineas=['AVISÓ A:', ('POLICÍA NACIONAL', J.CYAN), ('PROTECCIÓN DE DATOS', J.CYAN),
                                                                   ('CCN-CERT · OCC · CNPIC', J.CYAN)], y=200, size=110, stagger=1.2)),
        V_('ja_pregunta', '¿Tú crees que deberían', dur=3.0, p=dict(texto='¿DEBERÍAN DECIRLO?')),
        V_('jt_ala', 'En el siguiente vídeo', hasta=None, dur=6, p=dict(etapas=[(0, 0)], bloqueado=0.4, aviso='SIGUIENTE: LOS FLAPS NO BAJARON')),
    ]
    ev = [e for e in ev if not (e.get('hasta', 1) is None and e.pop('hasta') is None and False)]
    for e in ev:
        if e.get('hasta') is None:
            e.pop('hasta', None)
    cues = [(0.0, 'gancho'), (t('Pero el comunicado no dice'), 'misterio'), (t('En el siguiente vídeo'), 'final')]
    golpes = [0.05, t('Pero el comunicado no dice')]
    return esc, ev, cues, golpes
