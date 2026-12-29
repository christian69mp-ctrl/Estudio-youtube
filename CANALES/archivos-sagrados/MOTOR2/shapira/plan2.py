"""Plan del vídeo «El pergamino de MOISÉS que nadie creyó» (formato expediente reabierto, D-ESTUDIO-070) · v2 «tipo película».
Cada frase del guion (03_GUION.md) → 1-3 planos (imagen, movimiento, rótulo) + sonido + intención.
v2 (28/12, D-072…078): material real con licencia como base (facsímiles y grabados de 1883, notas de Shapira publicadas por
Dershowitz, estela de Mesha en el Louvre, LoC, CC0), relieve 3D real del mar Muerto, primer fotograma = la tira de la miniatura A,
estela movida detrás de la presentación de Shapira (audio reordenado sin regrabar) y frases nuevas en grupos «NUEVA_*»
que solo entran si su audio existe (pendientes de autorización).
Rótulos «SELLO:» = sello del expediente. «EXP:» = carpeta del expediente (stinger de marca si no lleva voz)."""
import os
from plan import *   # dur() y SUST

def P(img, mov, txt=''): return (img, mov, txt)
def _p(*planos): return [P(*x) for x in planos]

# ── Library of Congress (sin restricciones conocidas) y Cleveland Museum of Art (CC0) ──
QUM_CUEVAS = 'loc_2019704383_c.jpg'      # cueva 4 de Qumrán (Matson)
QUM_COLOR = 'loc_2019705556_c.jpg'       # cuevas de Qumrán, color (Matson)
QUM_RUINAS = 'loc_2019704381_c.jpg'      # excavación de Qumrán (Matson)
QUM_MAR = 'loc_2019704382_c.jpg'         # cuevas de Qumrán y el mar Muerto (Matson, 1958)
QUM_CUEVA_VISTA = 'loc_2019705557_c.jpg'  # vista desde una cueva de Qumrán (Matson, color)
MESHA = 'mesha_replica.jpg'              # réplica de la estela de Mesha, Museo de Palestina (Matson)
MOAB = 'cma_108942.jpg'                  # «The Dead Sea looking towards Moab», 1839 (Cleveland, CC0)
MOAB_MONTES = 'loc_2019712966_c.jpg'     # montes de Moab desde el monte de los Olivos (Matson)
MOAB_TARDE = 'loc_2019712959_c.jpg'      # luz de tarde sobre los montes de Moab (Matson)
MAR1898 = 'loc_2019700416_c.jpg'         # mar Muerto, 1898 (Matson)
MAR1898B = 'loc_2019700541_c.jpg'        # mar Muerto, 1898 (Matson)
BM = 'bm_c.jpg'                          # British Museum, fotocromo c. 1890 (LoC)
BM_ESTEREO = 'loc_2019637333_c.jpg'      # British Museum, estereoscopia (LoC)
BM_LECTURA = 'loc_2014650155_c.jpg'      # sala de lectura del British Museum, grabado c. 1890 (LoC)
BERLIN = 'berlin_c.jpg'                  # Museo de Berlín, fotocromo c. 1890 (LoC)
CALLE = 'calle_cristianos.jpg'           # calle de los Cristianos, Jerusalén (Matson)
MINARETE = 'loc_2019709883_c.jpg'        # minarete en la calle de los Cristianos (Matson)
JAFFA = 'jaffa_c.jpg'                    # Jerusalén, puerta de Jaffa, Bonfils c. 1870 (LoC)

# ── Wikimedia Commons (licencia y autor en shap/commons/meta.json → CREDITOS_IMAGEN.txt) ──
FACSIMIL = 'Shapira_facsimil.jpg'        # facsímil de Ginsburg, The Athenaeum, 8/09/1883 (DP)
PLIEGUE = 'graphic_pliegue.jpg'          # un pliegue del manuscrito, The Graphic, 1/09/1883 (DP)
TIRA_GRABADO = 'graphic_tira.jpg'        # una de las tiras de cuero, The Graphic, 1883 (DP)
WADI_GRABADO = 'graphic_wadi.jpg'        # el wadi donde se dijo que se encontró, The Graphic, 1883 (DP)
LITOGRAFIA = 'Dersh_litografia.jpg'      # litografía de Dangerfield para Ginsburg, 1883 (reprod. I. Dershowitz, CC BY 4.0)
GRAPHIC_E = 'Dersh_graphic.jpg'          # dibujos del fragmento E, The Graphic, 1883 (DP)
FOTO_TIRA = 'foto_tira1.jpg'             # fotografía de una tira (fragmento E) (reprod. I. Dershowitz, CC BY 4.0)
FOTO_TIRA2 = 'foto_tira2.jpg'            # fotografía de una tira (fragmento E) (reprod. I. Dershowitz, CC BY 4.0)
MARGEN_1883 = 'ganneau_margen.jpg'       # la teoría del margen, dibujo de Clermont-Ganneau, Revue bleue, 1883 (DP)
NOTAS1, NOTAS2, NOTAS3 = 'notas1.jpg', 'notas2.jpg', 'notas3.jpg'   # transcripción de Shapira (reprod. I. Dershowitz, CC BY 4.0)
REMBRANDT = 'rembrandt_moises.jpg'      # Rembrandt, Moisés con las tablas, 1659, Gemäldegalerie Berlín (DP)
RETRATO = 'Shapira_retrato.jpg'          # Moses Wilhelm Shapira (DP)
GINSBURG = 'Ginsburg_retrato.jpg'        # Christian D. Ginsburg (DP)
GANNEAU = 'Clermont_Ganneau.jpg'         # Charles Clermont-Ganneau (DP; 263 px, solo pequeño)
PUNCH = 'punch_cabecera.jpg'             # cabecera de Punch, 8/09/1883 (DP): SOLO la cabecera
MESHA_LOUVRE = 'Mesha_Louvre.jpg'        # estela de Mesha, Louvre AO 5066 (Mbzt, CC BY-SA 4.0)
MESHA_DET = 'Mesha_detalle.jpg'          # detalle de la inscripción (Mbzt, CC BY 3.0)
MESHA_LIDZ = 'Mesha_lidzbarski.jpg'      # dibujo de Lidzbarski, 1898: en sombra, los pedazos conservados (DP)
MESHA_SALA = 'Mesha_louvre2.jpg'         # la estela en su sala del Louvre (Abzeronow, CC BY 4.0)
MUJIB = 'Wadi_Mujib.jpg'                 # Wadi Mujib (Fallaner, CC BY-SA 4.0)
MUJIB_CANON = 'Wadi_Mujib_canon.jpg'     # cañón del Wadi Mujib (YousefTOmar, CC BY-SA 3.0)
MOABITICA = 'Moabitica_dibujos'          # sin archivo: sustituto
ALT_FALTA = {MOABITICA: ('DOC:moabitica', True, 'sin láminas de la cerámica: ficha con los datos de la compra')}
G1856 = QUM_CUEVAS; ESFINGE = MOAB       # nombres que usan render.py/fases.py del piloto (sin uso aquí)

VOZ_DIR = '/tmp/claude-0/s/239389360154/scratchpad/shap/voz'
# paralaje 2,5D (ESTUDIO/herramientas/acabado/parallax.py, máscara dibujada a mano; clips en shap/plx/) → archivo de origen (créditos y repeticiones)
PLX_SRC = {'rembrandt': REMBRANDT, 'mesha': MESHA_LOUVRE, 'mesha_sala': MESHA_SALA, 'moab': MOAB, 'canon': MUJIB_CANON, 'qumran': QUM_COLOR, 'berlin': BERLIN}
PLAN2 = {
'PROLOGO': [
 dict(sub='Estas tiras de cuero podrían ser las últimas palabras de Moisés. Y en 1883, nadie lo creyó.', voz='NUEVA_A', planos=_p(('PLX:rembrandt', 'plx'), (FOTO_TIRA, 'kb_in'), (TIRA_GRABADO, 'pan_r', 'SELLO:¿FALSO?')), sfx='riser', intencion='D-078: primer fotograma = la escena de la miniatura A (Moisés de Rembrandt, sin texto); Moisés y «nadie lo creyó» antes del 0:10.'),
 dict(sub='Londres, verano de 1883.', planos=_p(('PLX:rembrandt' if not os.path.exists(f'{VOZ_DIR}/NUEVA_A.wav') else FOTO_TIRA, 'plx'), (BM_ESTEREO, 'kb_in', 'LONDRES · 1883')), sfx='wind', intencion='Si no hay frase nueva, el vídeo abre igualmente en la tira.'),
 dict(sub='Hay cola en el Museo Británico.', planos=_p((BM, 'pan_r'), (BM_LECTURA, 'kb_in')), sfx='none', intencion='El museo real de la época.'),
 dict(sub='La gente viene a ver dos tiras de cuero oscuras, arrugadas, que huelen a asfalto.', planos=_p((PLIEGUE, 'kb_in'), (FOTO_TIRA2, 'pan_l'), (TIRA_GRABADO, 'kb_in')), sfx='paper', intencion='El objeto, en grabado y en foto.'),
 dict(sub='Su dueño dice que son el libro del Deuteronomio… escrito siglos antes que cualquier Biblia conocida.', planos=_p((GRAPHIC_E, 'kb_in'), (LITOGRAFIA, 'pan_r')), sfx='riser', intencion='La promesa del vendedor.'),
 dict(sub='Y pide por ellas un millón de libras.', planos=_p((FOTO_TIRA2, 'punch', '1.000.000 £')), sfx='silence+hit', intencion='El dato que asombra, sobre la tira.'),
 dict(sub='Seis semanas después, los expertos dicen que son falsas.', desde=1.36, texto='Los expertos dicen que son falsas.', planos=_p((FACSIMIL, 'punch', 'SELLO:FALSAS · 1883')), sfx='hit', intencion='v6.1 (panel v5): la toma grabada, recortada a «los expertos dicen que son falsas» (sin las «seis semanas», sin fuente).'),
 dict(sub='', planos=_p((PLIEGUE, 'kb_out', 'SELLO:1885 · SUBASTADAS POR UNAS 10 £')), sfx='none', intencion='v6.3 (panel v6.1): cumple la cifra de la miniatura. 1885, Sotheby\'s, comprador Quaritch; F1: 10 £ 5 s, F2: «10 guineas» → «unas 10 £».'),
 dict(sub='Y las tiras… desaparecen.', planos=_p(('ESQ_TIRAS15', 'desaparecen')), sfx='riser', intencion='El misterio: las 15 tiras se desvanecen una a una (RECONSTRUCCIÓN).'),
 dict(sub='Ciento treinta y ocho años más tarde, en 2021, un profesor de la Universidad de Potsdam dice que quizá se equivocaron.', planos=_p((NOTAS2, 'penumbra', '2021'), (NOTAS2, 'penumbra')), sfx='whoosh', intencion='Pista: unas notas en penumbra (no se explican hasta el 50 %).'),
 dict(corte=True, sub='Hoy hay expertos que dicen que podrían ser auténticas. Y otros, que son una falsificación.', planos=_p(('EXP_PAPEL', 'none', '¿FALSO O AUTÉNTICO?')), sfx='none', intencion='Las dos posturas desde el principio.'),
 dict(sub='Hoy reabrimos el caso, prueba a prueba, hasta lo que apareció en Berlín en 2021: las notas del propio Shapira. Y al final, decides tú.', voz='NUEVA_B', planos=_p(('EXP:1883 · EL CASO SHAPIRA', 'card')), sfx='hit', intencion='D-078 regla 5: qué gana quien se queda.'),
 dict(sub='Hoy reabrimos el expediente.', sustituida_por='NUEVA_B', planos=_p(('EXP:1883 · EL CASO SHAPIRA', 'card')), sfx='hit', intencion='Promesa del formato (versión grabada).'),
 dict(sub='', planos=_p(('LOGO', 'logo')), sfx='logo', intencion='Marca después del gancho.'),
],
'CAP1': [
 dict(sub='', planos=_p(('EXP:EL VENDEDOR', 'card')), sfx='hit', intencion='Carpeta 1.'),
 dict(sub='Se llama Moses Wilhelm Shapira.', planos=_p((RETRATO, 'kb_in', 'MOSES WILHELM SHAPIRA')), sfx='none', intencion='El protagonista, foto real.'),
 dict(corte=True, sub='Nace en 1830, en el Imperio ruso, en una familia judía.', planos=_p(('LINEA:shapira', 'linea')), sfx='none', intencion='Origen.'),
 dict(corte=True, sub='En 1856 viaja a Tierra Santa. Por el camino se convierte al cristianismo y añade a su nombre el de Wilhelm.', planos=_p(('MAPA:ruta_shapira', 'map')), sfx='whoosh', intencion='Viaje.'),
 dict(sub='En Jerusalén abre una tienda de antigüedades. Vende a viajeros, a coleccionistas… y a museos.', planos=_p((CALLE, 'tilt_d', 'CALLE DE LOS CRISTIANOS'), (MINARETE, 'kb_in')), sfx='none', intencion='La calle real de la tienda.'),
 dict(corte=True, sub='Agosto de 1868. En Dibón, al este del mar Muerto, un misionero anglicano, Frederick Klein, ve una gran piedra cubierta de letras.', planos=_p(('RELIEVE:dibon', 'map', 'DIBÓN · 1868')), sfx='wind', intencion='Por qué lo moabita valía oro: relieve 3D real.'),
 dict(sub='Es la estela de Mesha: un rey de Moab cuenta sus guerras contra Israel. Tiene unos dos mil ochocientos cincuenta años.', planos=_p(('RELIEVE:dibon', 'map', 'DIBÓN · 1868'), ('PLX:mesha_sala', 'plx', 'ESTELA DE MESHA§SELLO:POR QUÉ IMPORTA: lo «moabita» pasa a valer oro'), ('PLX:mesha', 'plx')), sfx='none', intencion='La pieza real (paralaje 2,5D) y la cartela puente: por qué importa al caso.'),
 dict(sub='Un arqueólogo del consulado francés en Jerusalén, Charles Clermont-Ganneau, consigue que le saquen un calco: un papel húmedo apretado contra las letras.', planos=_p((GANNEAU, 'kb_in', 'CLERMONT-GANNEAU'), ('ESQ_ESTELA', 'none')), sfx='paper', intencion='Presentar al antagonista.'),
 dict(sub='Al año siguiente, los beduinos de la zona calientan la piedra al fuego, le echan agua fría… y la rompen en pedazos.', planos=_p(('ESQ_ESTELA_ROTA', 'none')), sfx='silence+hit', intencion='La rotura (dibujo, sin personas).'),
 dict(corte=True, sub='Clermont-Ganneau recupera los trozos. Y con su calco, reconstruye el texto. Hoy está en el Louvre.', planos=_p((MESHA_LIDZ, 'tilt_d', 'EN SOMBRA, LOS PEDAZOS'), (MESHA_SALA, 'kb_in', 'LOUVRE · AO 5066')), sfx='none', intencion='Reconstrucción real (Lidzbarski, 1898) y la pieza hoy.'),
 dict(sub='Desde entonces, en Jerusalén, todo lo que parece moabita vale oro.', planos=_p((JAFFA, 'kb_in')), sfx='riser', intencion='El mercado.'),
 dict(sub='Y aquí aparece el primer problema del expediente.', planos=_p(('EXP_PAPEL', 'none', 'PRIMER PROBLEMA')), sfx='hit', intencion='Re-gancho.'),
 dict(sub='En 1873, el museo de Berlín le compra mil setecientas piezas de cerámica «moabita»: figuras, vasijas, inscripciones.', planos=_p(('PLX:berlin', 'plx', 'BERLÍN · 1873')), sfx='none', intencion='El museo que compró.'),
 dict(sub='Paga por ellas veintidós mil táleros. Una fortuna.', planos=_p(('DOC:moabitica', 'doc')), sfx='paper', intencion='Cifra.'),
 dict(sub='Y el mismo Clermont-Ganneau, el del calco de la estela, las examina.', planos=_p((GANNEAU, 'punch')), sfx='none', intencion='Vuelve el personaje.'),
 dict(sub='Y publica que son falsas. Todas.', planos=_p((BERLIN, 'freeze', 'SELLO:FALSO')), sfx='silence+hit', intencion='Golpe.'),
 dict(corte=True, sub='Señala a un artesano de Jerusalén, Salim al-Kari.', planos=_p((JAFFA, 'pan_l')), sfx='none', intencion='El sospechoso (sin cara).'),
 dict(sub='Shapira dice que él también fue engañado.', planos=_p((CALLE, 'kb_out')), sfx='none', intencion='Su versión.'),
 dict(sub='Pero desde ese día, su nombre queda marcado.', planos=_p((MINARETE, 'penumbra', 'SELLO:SOSPECHOSO')), sfx='hit', intencion='Marca.'),
],
'CAP2': [
 dict(sub='', planos=_p(('EXP:PRUEBA 1 · EL HALLAZGO', 'card')), sfx='hit', intencion='Carpeta 2.'),
 dict(sub='Diez años después, Shapira vuelve con algo mucho más grande.', planos=_p(('LINEA:1873-1883', 'linea')), sfx='riser', intencion='Tiempo.'),
 dict(sub='Quince tiras de cuero, plegadas, cubiertas de una capa negra y pegajosa.', planos=_p(('ESQ_TIRAS15', 'none', '15 TIRAS')), sfx='paper', intencion='Las 15, reconstruidas (RECREACIÓN).'),
 dict(sub='Cada una mide unos nueve centímetros por dieciocho.', planos=_p(('ESQ_TIRA', 'none', '9 × 18 cm')), sfx='none', intencion='Escala.'),
 dict(sub='Huelen a asfalto, o a especias de embalsamar. Y al limpiarlas sueltan una ceniza gris.', planos=_p((FOTO_TIRA, 'pan_r'), (PLIEGUE, 'kb_in', 'CENIZA · solo en algunas tiras, según los testigos')), sfx='none', intencion='Textura real; matiz de la ceniza.'),
 dict(sub='Su historia: unos beduinos las encontraron en una cueva junto al Wadi Mujib, el río Arnón de la Biblia, al este del mar Muerto.', planos=_p(('RELIEVE:mujib', 'map'), ('PLX:canon', 'plx')), sfx='wind', intencion='Relieve 3D real y el cañón hoy.'),
 dict(sub='El problema es cuándo.', planos=_p((WADI_GRABADO, 'kb_in', '¿CUÁNDO?')), sfx='hit', intencion='El wadi como se dibujó en 1883.'),
 dict(corte=True, sub='A un profesor alemán le escribe que fue en julio de 1878.', planos=_p(('DOC:version1', 'doc')), sfx='paper', intencion='Versión 1.'),
 dict(sub='A la sociedad británica de exploración de Palestina le dice que el hallazgo fue hacia 1865… y que él compró las tiras en el setenta y ocho.', planos=_p(('DOC:version2', 'doc')), sfx='paper', intencion='Versión 2.'),
 dict(sub='A otro le habla de una momia junto al rollo.', planos=_p(('DOC:version3', 'doc')), sfx='none', intencion='Versión 3.'),
 dict(sub='Versiones distintas según a quién se lo cuente.', planos=_p(('DOC:versiones', 'doc')), sfx='none', intencion='El vendedor.'),
 dict(sub='Sello del expediente: sin resolver.', planos=_p(('EXP_PAPEL', 'none', 'SELLO:SIN RESOLVER')), sfx='silence+hit', intencion='Sello.'),
],
'CAP3': [
 dict(sub='', planos=_p(('EXP:PRUEBA 2 · EL TEXTO', 'card')), sfx='hit', intencion='Carpeta 3.'),
 dict(sub='¿Y qué dicen las tiras?', planos=_p((FACSIMIL, 'kb_in')), sfx='none', intencion='Pregunta.'),
 dict(sub='Primero, situémonos: el Deuteronomio es el quinto libro de la Biblia, el último de la Torá. En él, Moisés, antes de morir, repite la ley a su pueblo.', planos=_p(('DOC:deuteronomio', 'doc'), ('PLX:moab', 'plx')), sfx='none', intencion='Contexto con respeto; Moab, donde la tradición sitúa esas palabras.'),
 dict(sub='Están escritas en hebreo antiguo, con unas letras parecidas a las de la estela de Mesha: la piedra del principio.', planos=_p((MESHA_DET, 'kb_in'), (GRAPHIC_E, 'pan_r')), sfx='none', intencion='Comparar escrituras: piedra y tira.'),
 dict(sub='Pero hay un detalle extraño: en 1997, el epigrafista francés André Lemaire señaló que esas letras no coinciden exactamente con ninguna escritura conocida.', planos=_p(('DOC:lemaire', 'doc')), sfx='paper', intencion='Matiz.'),
 dict(sub='Es un Deuteronomio… pero distinto.', planos=_p((LITOGRAFIA, 'pan_l')), sfx='none', intencion='Las tiras en color.'),
 dict(corte=True, sub='Moisés habla en primera persona.', planos=_p((PLIEGUE, 'kb_in')), sfx='none', intencion='Detalle.'),
 dict(sub='No hay leyes, salvo los Diez Mandamientos.', planos=_p(('ESQ_ROLLO', 'none')), sfx='none', intencion='Rollo genérico (RECREACIÓN).'),
 dict(sub='Y entre sus Diez Mandamientos aparece uno que no está entre los Diez de ninguna Biblia:', voz='NUEVA_D', planos=_p(('EXP_PAPEL', 'none', 'UN MANDAMIENTO DE MÁS')), sfx='silence+riser', intencion='Sustituye a la frase cortada (Levítico 19,17).'),
 dict(corte=True, sub='Y aparece un mandamiento que no está en ninguna Biblia:', planos=_p(('EXP_PAPEL', 'none', 'UN MANDAMIENTO DE MÁS')), sfx='silence+riser', intencion='Pausa antes de la revelación.'),
 dict(sub='«No odiarás a tu hermano en tu corazón: yo soy Dios, tu Dios».', planos=_p(('DOC:mandamiento', 'doc', 'la frase está en Levítico 19,17; no entre los Diez')), sfx='silence', intencion='La cita, en silencio.'),
 dict(corte=True, sub='Para un creyente, es un texto sagrado con una frase de más.', planos=_p((MOAB_TARDE, 'kb_in')), sfx='none', intencion='Capa 1: el texto (luz de tarde sobre Moab).'),
 dict(sub='Para un historiador, es una pregunta enorme: ¿existió una versión anterior del libro?', planos=_p((MAR1898, 'pan_r')), sfx='none', intencion='Capa 2: la historia.'),
 dict(sub='O, para un falsificador… la forma perfecta de llamar la atención.', planos=_p((FOTO_TIRA2, 'punch', 'SELLO:¿FALSO?')), sfx='hit', intencion='Duda.'),
],
'CAP4': [
 dict(sub='', planos=_p(('EXP:PRUEBA 3 · EL VEREDICTO DE 1883', 'card')), sfx='hit', intencion='Carpeta 4.'),
 dict(sub='Primero lo intenta en Berlín.', planos=_p(('MAPA:europa', 'map')), sfx='whoosh', intencion='Ruta.'),
 dict(sub='El diez de julio de 1883, un comité de expertos examina las tiras durante unos noventa minutos.', planos=_p((BERLIN, 'kb_in', '90 MINUTOS')), sfx='none', intencion='Berlín.'),
 dict(sub='Veredicto unánime: falsas.', planos=_p((BERLIN, 'freeze', 'SELLO:FALSO')), sfx='silence+hit', intencion='Sello.'),
 dict(sub='Shapira se va a Londres. Allí, el Museo Británico expone dos de las quince tiras… y llegan las colas.', planos=_p((BM_ESTEREO, 'kb_in'), (TIRA_GRABADO, 'pan_r', 'SELLO:2021 · LAS NOTAS DE SHAPIRA LO CUESTIONARÁN')), sfx='none', intencion='Londres. v6.3: re-gancho en pantalla hacia el payoff (CAP7: las notas de 2021).'),
 dict(sub='El museo encarga el examen a un especialista, Christian David Ginsburg.', planos=_p((GINSBURG, 'kb_in', 'CHRISTIAN D. GINSBURG')), sfx='none', intencion='El examinador, foto real.'),
 dict(sub='Y entonces llega a Londres un viejo conocido: Clermont-Ganneau.', planos=_p((GANNEAU, 'punch')), sfx='riser', intencion='Vuelve el antagonista.'),
 dict(sub='Ve las dos tiras expuestas el dieciocho de agosto. Tres días después las declara falsas.', planos=_p(('LINEA:agosto1883', 'linea')), sfx='hit', intencion='Fechas.'),
 dict(sub='Su teoría: el cuero se cortó de los márgenes de rollos de la Torá que el propio Shapira había vendido al museo.', planos=_p((MARGEN_1883, 'pan_r', 'según Clermont-Ganneau')), sfx='none', intencion='SU dibujo de 1883 (A: el rollo; B: las tiras sacadas del margen).'),
 dict(sub='El veintisiete de agosto, Ginsburg llega a la misma conclusión: falsificación.', planos=_p((GINSBURG, 'freeze', 'SELLO:FALSIFICACIÓN')), sfx='paper', intencion='Veredicto oficial.'),
 dict(sub='Ginsburg copia el texto y, en las semanas siguientes, lo publica con dibujos de las letras. Guarda ese detalle: dentro de un rato será lo único que nos quede.', voz='NUEVA_E', planos=_p((FACSIMIL, 'pan_r', 'THE ATHENAEUM · 8/09/1883'), (LITOGRAFIA, 'freeze', 'GUARDA ESTE DETALLE')), sfx='riser', intencion='Bucle abierto, con la cronología corregida.'),
 dict(corte=True, sub='Antes de dar su veredicto, Ginsburg copia y publica el texto de las tiras, con dibujos de las letras.', planos=_p((FACSIMIL, 'pan_r', 'THE ATHENAEUM · 8/09/1883')), sfx='none', intencion='El facsímil real.'),
 dict(corte=True, sub='Guarda ese detalle: dentro de un rato será lo único que nos quede.', planos=_p((LITOGRAFIA, 'freeze', 'GUARDA ESTE DETALLE')), sfx='riser', intencion='Bucle abierto.'),
 dict(sub='Un dato importante para el expediente: la teoría de los márgenes no se comprobó hasta 2022… y los márgenes resultaron demasiado cortos para sacar de ellos las tiras.', planos=_p(('ESQ_MARGEN', 'none', '2022')), sfx='hit', intencion='Contrapunto.'),
 dict(sub='Pero en 1883, nadie lo midió.', planos=_p((BM_LECTURA, 'kb_out')), sfx='none', intencion='Ironía.'),
 dict(sub='Sello del expediente: a favor de falso.', planos=_p(('EXP_PAPEL', 'none', 'SELLO:A FAVOR DE FALSO')), sfx='silence+hit', intencion='Sello.'),
 dict(sub='Si quieres saber cómo se reabrió este expediente, y abrir los siguientes con nosotros, suscríbete.', voz='NUEVA_C', planos=_p(('EXP_PAPEL', 'none', 'SUSCRÍBETE')), sfx='none', intencion='D-076: una sola petición, tras el veredicto de 1883.'),
],
'CAP5': [
 dict(sub='', planos=_p(('EXP:LA CAÍDA', 'card')), sfx='hit', intencion='Carpeta 5.'),
 dict(sub='La prensa se lanza sobre él.', planos=_p((PUNCH, 'kb_in', 'PUNCH · SEPTIEMBRE DE 1883')), sfx='paper', intencion='Solo la cabecera.'),
 dict(sub='Una revista satírica, Punch, lo dibuja con los estereotipos antisemitas de la época.', planos=_p(('DOC:punch', 'doc')), sfx='none', intencion='Contexto, sin reproducir la caricatura.'),
 dict(sub='Shapira deja Londres. Deja también las tiras.', planos=_p((BM, 'kb_out')), sfx='none', intencion='Abandono.'),
 dict(sub='El nueve de marzo de 1884 muere en un hotel de Rotterdam. Las fuentes lo describen como un suicidio.', planos=_p((RETRATO, 'penumbra', '1830 – 1884')), sfx='silence', intencion='Una frase, silencio; su retrato en penumbra, sin imagen del lugar.'),
 dict(sub='Lo entierran en la zona de pobres de un cementerio de la ciudad.', planos=_p((MOAB_TARDE, 'penumbra')), sfx='none', intencion='Respeto: luz de tarde en penumbra.'),
 dict(sub='Su mujer y sus dos hijas quedan en Jerusalén. Una de ellas firmará años después sus libros como Myriam Harry.', planos=_p((JAFFA, 'kb_out')), sfx='none', intencion='Jerusalén.'),
 dict(sub='Y las tiras… se subastan en 1885 por unas diez libras.', planos=_p(('DOC:subasta', 'doc')), sfx='paper', intencion='La caída del precio.'),
 dict(sub='Del millón… a diez libras.', planos=_p(('EXP_PAPEL', 'none', 'DE 1.000.000 £ A 10 £')), sfx='silence+hit', intencion='Golpe.'),
],
'CAP6': [
 dict(sub='', planos=_p(('EXP:PRUEBA 4 · LAS CUEVAS', 'card')), sfx='hit', intencion='Carpeta 6.'),
 dict(sub='Y aquí el caso parecía cerrado. Hasta que, sesenta y tres años después…', planos=_p(('LINEA:1884-1947', 'linea')), sfx='riser', intencion='Re-gancho a mitad del vídeo.'),
 dict(sub='1947.', planos=_p(('PLX:qumran', 'plx', '1947')), sfx='wind', intencion='Qumrán real.'),
 dict(sub='Junto al mar Muerto, unos beduinos entran en una cueva… y encuentran rollos antiguos con textos de la Biblia.', planos=_p((QUM_CUEVA_VISTA, 'kb_in'), (QUM_CUEVAS, 'pan_r')), sfx='none', intencion='Las cuevas.'),
 dict(sub='Son los manuscritos de Qumrán: el mayor hallazgo bíblico del siglo veinte.', planos=_p(('RELIEVE:qumran', 'map', 'QUMRÁN')), sfx='hit', intencion='Relieve 3D real.'),
 dict(corte=True, sub='Entre ellos hay unos doscientos textos de la Biblia.', planos=_p((QUM_RUINAS, 'pan_r', 'UNOS 200 TEXTOS BÍBLICOS')), sfx='none', intencion='Escala.'),
 dict(sub='Y uno de los libros más copiados es, precisamente, el Deuteronomio: treinta y tres copias. Solo los Salmos tienen más.', planos=_p(('DOC:qumran33', 'doc')), sfx='hit', intencion='El dato que reabre el caso.'),
 dict(sub='Copias del Deuteronomio, en cuero, guardadas durante siglos en cuevas junto al mar Muerto.', planos=_p((MAR1898B, 'kb_in')), sfx='none', intencion='El mar Muerto, 1898.'),
 dict(sub='Cuevas, beduinos, el desierto junto al mar Muerto, cuero antiguo…', planos=_p((QUM_MAR, 'pan_r'), (FOTO_TIRA2, 'kb_in')), sfx='none', intencion='Enumeración que vuelve a la tira.'),
 dict(sub='Es exactamente la historia que nadie quiso creer a Shapira.', planos=_p((TIRA_GRABADO, 'kb_in')), sfx='riser', intencion='Giro.'),
 dict(sub='De pronto, la pregunta vuelve: ¿y si sí era posible?', planos=_p(('EXP_PAPEL', 'none', '¿Y SI ERA POSIBLE?')), sfx='silence+hit', intencion='Pregunta.'),
 dict(corte=True, sub='En los años cincuenta, el profesor Menahem Mansoor pide reabrir el caso.', planos=_p(('DOC:reabrir', 'doc')), sfx='paper', intencion='Reapertura.'),
 dict(sub='En 1965, John Allegro, uno de los investigadores de los rollos de Qumrán, le dedica un libro entero.', planos=_p((QUM_RUINAS, 'kb_in', 'ALLEGRO · 1965')), sfx='none', intencion='Qumrán.'),
 dict(sub='Y en 2017, el investigador Shlomo Guil publica un artículo con un título sin rodeos: «El rollo de Shapira fue un auténtico manuscrito del mar Muerto».', planos=_p(('DOC:guil', 'doc')), sfx='paper', intencion='Postura.'),
 dict(sub='Sello del expediente: a favor de auténtico. O, al menos, ya no es imposible.', planos=_p(('EXP_PAPEL', 'none', 'SELLO:A FAVOR DE AUTÉNTICO')), sfx='silence+hit', intencion='Sello.'),
],
'CAP7': [
 dict(sub='', planos=_p(('EXP:PRUEBA 5 · BERLÍN, 2021', 'card')), sfx='hit', intencion='Carpeta 7: PAYOFF (después del 50 %).'),
 dict(sub='2021. Biblioteca Estatal de Berlín.', planos=_p(('MAPA:berlin', 'map', 'BERLÍN · 2021')), sfx='whoosh', intencion='Lugar.'),
 dict(sub='Idan Dershowitz, profesor de Biblia hebrea en la Universidad de Potsdam, revisa un volumen olvidado: el inventario de la colección de manuscritos hebreos reunida por Shapira.', planos=_p(('DOC:dershowitz', 'doc')), sfx='paper', intencion='Quién y dónde (sin foto de persona viva).'),
 dict(sub='Dentro aparecen tres páginas escritas por el propio Shapira.', planos=_p((NOTAS1, 'tilt_d', '3 PÁGINAS')), sfx='hit', intencion='EL documento real.'),
 dict(sub='Es su primera transcripción de las tiras.', planos=_p((NOTAS2, 'kb_in')), sfx='none', intencion='Página 2.'),
 dict(sub='Con tachones. Correcciones. Dudas.', planos=_p((NOTAS3, 'pan_r', 'TACHONES')), sfx='paper', intencion='Página 3: los tachones.'),
 dict(sub='Shapira se equivoca leyendo el texto… y luego lo corrige.', planos=_p((NOTAS1, 'kb_out')), sfx='none', intencion='Detalle.'),
 dict(sub='Para Dershowitz es una pista clave: un falsificador sabe lo que ha escrito.', planos=_p(('EXP_PAPEL', 'none', 'según I. Dershowitz')), sfx='none', intencion='Postura.'),
 dict(sub='Este hombre parece estar intentando entender un texto que no es suyo.', planos=_p((GRAPHIC_E, 'kb_in')), sfx='none', intencion='—'),
 dict(sub='Y va más allá: según él, el texto tiene rasgos de una versión del Deuteronomio anterior a la Biblia, que nadie en el siglo diecinueve sabía imitar.', planos=_p((LITOGRAFIA, 'kb_in')), sfx='none', intencion='—'),
 dict(sub='Lo publica en una revista académica alemana y en un libro: «La despedida de Moisés».', planos=_p(('DOC:valediction', 'doc')), sfx='paper', intencion='Fuente.'),
 dict(sub='Sello del expediente: a favor de auténtico.', planos=_p(('EXP_PAPEL', 'none', 'SELLO:A FAVOR DE AUTÉNTICO')), sfx='silence+hit', intencion='Sello.'),
],
'CAP8': [
 dict(sub='', planos=_p(('EXP:CONTRAPRUEBA · LOS CRÍTICOS', 'card')), sfx='hit', intencion='Carpeta 8.'),
 dict(sub='Pero el expediente no se cierra ahí.', planos=_p((GRAPHIC_E, 'kb_out')), sfx='riser', intencion='—'),
 dict(sub='Ese mismo año, dos especialistas, Ronald Hendel y Matthieu Richelle, publican la respuesta: «Las tiras de Shapira: el caso de la falsificación».', planos=_p(('DOC:hendel', 'doc')), sfx='paper', intencion='Fuente.'),
 dict(corte=True, sub='Según su artículo en la revista Biblical Archaeology Review, estos son sus argumentos:', planos=_p(('EXP_PAPEL', 'none', 'según Hendel y Richelle')), sfx='none', intencion='Atribución.'),
 dict(corte=True, sub='Las letras no tienen la forma ni la inclinación que deberían tener en esa época.', planos=_p((MESHA_DET, 'punch', '1 · LAS LETRAS')), sfx='hit', intencion='Argumento 1: letras de la época (estela).'),
 dict(corte=True, sub='Hay uniones entre letras… muy parecidas a las de la cerámica moabita falsa de 1873.', planos=_p((FACSIMIL, 'kb_in', '2 · LAS UNIONES')), sfx='hit', intencion='Argumento 2.'),
 dict(corte=True, sub='Y hay errores de ortografía y de gramática que, dicen, delatan la mano de un falsificador moderno.', planos=_p((PLIEGUE, 'punch', '3 · LA ORTOGRAFÍA')), sfx='hit', intencion='Argumento 3.'),
 dict(sub='Otro epigrafista, Christopher Rollston, mantiene también que son falsas.', planos=_p(('DOC:rollston', 'doc')), sfx='none', intencion='Postura.'),
 dict(corte=True, sub='Y recuerdan algo que pesa: el vendedor ya había vendido falsificaciones antes.', planos=_p((BERLIN, 'kb_out')), sfx='none', intencion='Antecedente.'),
 dict(sub='Sello del expediente: a favor de falso.', planos=_p(('EXP_PAPEL', 'none', 'SELLO:A FAVOR DE FALSO')), sfx='silence+hit', intencion='Sello.'),
],
'CAP9': [
 dict(sub='', planos=_p(('EXP:LA PRUEBA QUE FALTA', 'card')), sfx='hit', intencion='Carpeta 9.'),
 dict(sub='Entonces… ¿por qué no lo comprobamos y ya está?', planos=_p((FOTO_TIRA, 'kb_in')), sfx='silence', intencion='Pregunta.'),
 dict(sub='Porque las tiras no están.', planos=_p(('EXP_PAPEL', 'none', 'SELLO:DESAPARECIDAS')), sfx='hit', intencion='Golpe.'),
 dict(sub='En 1885 las compra un librero de Londres, Bernard Quaritch.', planos=_p(('LINEA:rastro1', 'linea')), sfx='paper', intencion='Rastro.'),
 dict(sub='En 1887 las anuncia por veinticinco libras.', planos=_p(('LINEA:rastro2', 'linea')), sfx='none', intencion='—'),
 dict(sub='En 1889, un médico las muestra en una conferencia en Inglaterra.', planos=_p(('LINEA:rastro3', 'linea')), sfx='none', intencion='—'),
 dict(sub='Y después… nada.', planos=_p((TIRA_GRABADO, 'fundido')), sfx='silence', intencion='Vacío: la tira se apaga (no negro).'),
 dict(sub='Durante años se dijo que ardieron en un incendio. Hoy se sabe que esa historia no es cierta.', hasta=3.62, texto='Durante años se dijo que ardieron en un incendio.', planos=_p(('EXP_PAPEL', 'none', '¿ARDIERON?|hay quien sostiene que no')), sfx='none', intencion='Mito desmontado.'),
 dict(sub='Sin las tiras no hay carbono catorce. No hay análisis del cuero. No hay forma de cerrar el caso.', planos=_p(('ESQ_TIRA', 'none', 'SIN CARBONO 14')), sfx='none', intencion='—'),
 dict(sub='Todo lo que tenemos son copias, dibujos y transcripciones de 1883.', planos=_p((FACSIMIL, 'kb_out'), (TIRA_GRABADO, 'kb_in')), sfx='none', intencion='Cierra el bucle de Ginsburg.'),
],
'CIERRE': [
 dict(sub='Así que este es el expediente.', planos=_p(('EXP:EL CASO SHAPIRA', 'card')), sfx='hit', intencion='Resumen.'),
 dict(sub='Un vendedor con antecedentes.', planos=_p((BERLIN, 'kb_in', 'SELLO:FALSO')), sfx='none', intencion='Repaso con sellos.'),
 dict(corte=True, sub='Una historia que cambia según a quién se la cuenta.', planos=_p(('DOC:versiones', 'doc')), sfx='none', intencion='—'),
 dict(corte=True, sub='Unos expertos que dijeron «falso» en pocas semanas.', planos=_p((GINSBURG, 'kb_out')), sfx='none', intencion='—'),
 dict(corte=True, sub='Unas cuevas que, sesenta años después, demostraron que esos hallazgos existen.', planos=_p((QUM_COLOR, 'kb_out', 'SELLO:AUTÉNTICO')), sfx='none', intencion='—'),
 dict(sub='Unas notas que parecen las de alguien que no entendía lo que leía.', planos=_p((NOTAS3, 'kb_in')), sfx='none', intencion='—'),
 dict(sub='Y unas letras que, para otros, delatan una falsificación.', planos=_p(('PLX:mesha', 'plx')), sfx='none', intencion='—'),
 dict(sub='Si un día aparecen las tiras, en algún desván o en alguna colección privada, sabremos si Moses Shapira fue un falsificador… o el hombre que encontró el Deuteronomio más antiguo y al que nadie creyó.', planos=_p((FOTO_TIRA2, 'kb_in'), (RETRATO, 'kb_in')), sfx='riser', intencion='Pregunta final.'),
 dict(sub='Mientras tanto, el expediente sigue abierto.', planos=_p(('EXP_PAPEL', 'none', 'SELLO:SIN RESOLVER')), sfx='silence+hit', intencion='Cierre.'),
 dict(sub='Tú tienes las pruebas. ¿Falso o auténtico? Déjalo en los comentarios.', planos=_p(('EXP_PAPEL', 'none', '¿FALSO O AUTÉNTICO?')), sfx='none', intencion='Pregunta para comentar (fijada).'),
 dict(sub='', planos=_p(('FINAL', 'end')), sfx='boom', intencion='Marca.'),
 dict(sub='', planos=_p(('CREDITOS', 'none')), sfx='none', intencion='Créditos.'),
],
}


# ── frases nuevas: solo entran si su audio existe; si existe, la frase a la que sustituyen sale ──
VOZ_DIR = '/tmp/claude-0/s/239389360154/scratchpad/shap/voz'
def activa(e):
    if e.get('corte'): return False   # cortes de montaje (revisión del 28/12): el audio de esa frase no se coloca
    if os.environ.get('REVISION') and e.get('voz', '').startswith('NUEVA'): return True   # copia de revisión: hueco marcado
    if os.environ.get('REVISION') and e.get('sustituida_por'): return False
    if e.get('voz', '').startswith('NUEVA') and not os.path.exists(f"{VOZ_DIR}/{e['voz']}.wav"): return False
    if e.get('sustituida_por') and os.path.exists(f"{VOZ_DIR}/{e['sustituida_por']}.wav"): return False
    return True
