"""Plan del vídeo «El pergamino de Moisés de Shapira» (formato expediente reabierto, D-ESTUDIO-070).
Cada frase del guion (03_GUION.md) → 1-2 planos elegidos a mano (imagen, movimiento, rótulo) + sonido + intención.
Rótulos que empiezan por «SELLO:» se dibujan como sello del expediente (A FAVOR DE FALSO / A FAVOR DE AUTÉNTICO / SIN RESOLVER).
Tarjetas «EXP:» son las carpetas del expediente (llevan el stinger de marca, como los capítulos del piloto)."""
from plan import *   # dur() y SUST (Pixabay; aquí casi no se usa)

def P(img, mov, txt=''): return (img, mov, txt)
def _p(*planos): return [P(*x) for x in planos]

# ── imágenes en disco (shap/img): Library of Congress (sin restricciones conocidas) y museos CC0 ──
QUM_CUEVAS = 'loc_2019704383_c.jpg'      # cuevas de Qumrán (Matson)
QUM_COLOR = 'loc_2019705556_c.jpg'       # cuevas de Qumrán, color (Matson)
QUM_RUINAS = 'loc_2019704381_c.jpg'      # excavación de Qumrán (Matson)
QUM_MAR = 'loc_2019704382_c.jpg'         # Qumrán y el mar Muerto (Matson)
ROLLO_COLOR = 'rollo_color.jpg'          # NO SE USA: la diapositiva lleva escrito «copyright Y. Yadin»
ROLLO_BN = 'rollo_bn.jpg'                # NO SE USA: la diapositiva lleva escrito «copyright Y. Yadin»
QUM_CUEVA_VISTA = 'loc_2019705557_c.jpg'  # vista desde una cueva de Qumrán hacia el mar Muerto (Matson, color)
MESHA = 'mesha_replica.jpg'              # réplica de la estela de Mesha, Jerusalén (Matson)
MOAB = 'cma_108942.jpg'                  # «The Dead Sea looking towards Moab», 1839 (Cleveland, CC0)
BM = 'bm_c.jpg'                          # British Museum, fotocromo c. 1890 (LoC)
BERLIN = 'berlin_c.jpg'                  # Museo de Berlín (Altes Museum), fotocromo c. 1890 (LoC)
CALLE = 'calle_cristianos.jpg'           # calle de los Cristianos, Jerusalén (Matson)
JAFFA = 'jaffa_c.jpg'                    # Jerusalén, interior de la puerta de Jaffa, Bonfils c. 1870 (LoC)

# ── de Wikimedia Commons (lista para Christian; si no llegan, se usa el sustituto de ALT_FALTA) ──
RETRATO = 'Shapira_retrato'              # foto de Moses Wilhelm Shapira (dominio público)
FACSIMIL = 'Shapira_facsimil'            # facsímil de las tiras publicado por Ginsburg, 1883 (dominio público)
GANNEAU = 'Clermont_Ganneau'             # retrato de Charles Clermont-Ganneau (dominio público)
GINSBURG = 'Ginsburg_retrato'            # retrato de Christian D. Ginsburg (dominio público)
MOABITICA = 'Moabitica_dibujos'          # láminas de la cerámica «moabita» (dominio público)
MESHA_LOUVRE = 'Mesha_Louvre'            # estela de Mesha en el Louvre (CC)
PUNCH = 'Punch_1883'                     # página de Punch, septiembre de 1883: SOLO cabecera/detalle (dominio público)
MUJIB = 'Wadi_Mujib'                     # foto del Wadi Mujib (CC)

ALT_FALTA = {
    RETRATO: ('EXP_SILUETA', False, 'sin foto de Shapira: carpeta del expediente con su ficha y sin cara'),
    FACSIMIL: ('DOC:tiras', True, 'sin facsímil: ficha del canal con la traducción del mandamiento'),
    GANNEAU: ('DOC:ganneau', True, 'sin retrato: ficha con su veredicto'),
    GINSBURG: ('DOC:ginsburg', True, 'sin retrato: ficha con su veredicto'),
    MOABITICA: (BERLIN, True, 'el museo de Berlín que compró la cerámica'),
    MESHA_LOUVRE: (MESHA, False, 'réplica de la estela de Mesha (Matson, LoC)'),
    PUNCH: ('DOC:punch', True, 'sin la página: ficha con la cita del título y su contexto'),
    MUJIB: (MOAB, True, 'el mar Muerto hacia Moab, litografía de 1839'),
}
G1856 = QUM_CUEVAS; ESFINGE = MOAB      # nombres que usan render.py/fases.py del piloto (sin uso aquí)

PLAN2 = {
'PROLOGO': [
 dict(sub='Londres, verano de 1883.', planos=_p((BM, 'kb_in', 'LONDRES · 1883')), sfx='wind', intencion='Situar: el museo real de la época.'),
 dict(sub='Hay cola en el Museo Británico.', planos=_p((BM, 'pan_r')), sfx='none', intencion='Expectación pública.'),
 dict(sub='La gente viene a ver dos tiras de cuero oscuras, arrugadas, que huelen a asfalto.', planos=_p((FACSIMIL, 'kb_in')), sfx='paper', intencion='El objeto: lo que vio la gente (facsímil de 1883).'),
 dict(sub='Su dueño dice que son el libro del Deuteronomio… escrito siglos antes que cualquier Biblia conocida.', planos=_p((RETRATO, 'plx')), sfx='riser', intencion='La promesa del vendedor.'),
 dict(sub='Y pide por ellas un millón de libras.', planos=_p(('DOC:precio', 'doc', '1.000.000 £')), sfx='silence+hit', intencion='El dato de impacto.'),
 dict(sub='Seis semanas después, los expertos dicen que son falsas.', planos=_p((FACSIMIL, 'punch', 'SELLO:FALSO')), sfx='hit', intencion='Primer sello: falso.'),
 dict(sub='Y las tiras… desaparecen.', planos=_p((FACSIMIL, 'kb_out')), sfx='riser', intencion='El misterio (la muerte de Shapira no va en el gancho).'),
 dict(sub='Ciento treinta y ocho años más tarde, en 2021, un profesor de la Universidad de Potsdam dice que quizá se equivocaron.', planos=_p(('LINEA:1883-2021', 'linea')), sfx='whoosh', intencion='Salto temporal y giro.'),
 dict(sub='Hoy hay expertos que dicen que podrían ser auténticas. Y otros, que son una falsificación.', planos=_p(('EXP_PAPEL', 'none', '¿FALSO O AUTÉNTICO?')), sfx='none', intencion='Las dos posturas desde el principio.'),
 dict(sub='Hoy reabrimos el expediente.', planos=_p(('EXP:EXPEDIENTE SHAPIRA · 1883', 'card')), sfx='hit', intencion='Promesa del formato.'),
 dict(sub='', planos=_p(('LOGO', 'logo')), sfx='logo', intencion='Marca después del gancho.'),
],
'ANTE': [
 dict(sub='', planos=_p(('EXP:ANTECEDENTE · LA PIEDRA DE MOAB', 'card')), sfx='hit', intencion='Carpeta 0.'),
 dict(sub='Para entender este caso hay que empezar quince años antes. Con una piedra.', planos=_p((MOAB, 'kb_in')), sfx='wind', intencion='Paisaje de Moab (litografía de 1839).'),
 dict(sub='Agosto de 1868. En Dibón, al este del mar Muerto, un misionero anglicano, Frederick Klein, ve una gran piedra cubierta de letras.', planos=_p(('MAPA:dibon', 'map', 'DIBÓN · 1868')), sfx='none', intencion='Dónde.'),
 dict(sub='Es la estela de Mesha: un rey de Moab cuenta sus guerras contra Israel. Tiene unos dos mil ochocientos cincuenta años.', planos=_p((MESHA_LOUVRE, 'kb_in', 'ESTELA DE MESHA'), ('DOC:mesha', 'doc')), sfx='none', intencion='La pieza real y su ficha.'),
 dict(sub='Francia, Gran Bretaña y Alemania se la disputan.', planos=_p(('MAPA:europa_mesha', 'map')), sfx='whoosh', intencion='La carrera de las potencias.'),
 dict(sub='Un arqueólogo del consulado francés en Jerusalén, Charles Clermont-Ganneau, consigue que le saquen un calco: un papel húmedo apretado contra las letras.', planos=_p((GANNEAU, 'kb_in', 'CLERMONT-GANNEAU'), ('ESQ_ESTELA', 'none')), sfx='paper', intencion='Presentar al personaje y el calco (dibujo propio).'),
 dict(sub='Al año siguiente, los beduinos de la zona calientan la piedra al fuego, le echan agua fría… y la rompen en pedazos.', planos=_p(('ESQ_ESTELA_ROTA', 'none')), sfx='silence+hit', intencion='La rotura: dibujo de la piedra que se parte, sin personas.'),
 dict(sub='Según las fuentes, para desafiar a las autoridades otomanas, que les presionaban para entregarla.', planos=_p(('DOC:otomanos', 'doc')), sfx='none', intencion='El motivo, con atribución.'),
 dict(sub='Clermont-Ganneau recupera los trozos. Y con su calco, reconstruye el texto. Hoy está en el Louvre.', planos=_p(('ESQ_ESTELA_REC', 'none'), (MESHA_LOUVRE, 'kb_out', 'LOUVRE · AO 5066')), sfx='none', intencion='Reconstrucción y la pieza hoy.'),
 dict(sub='Desde entonces, en Jerusalén, todo lo que parece moabita vale oro.', planos=_p((JAFFA, 'kb_in')), sfx='riser', intencion='El mercado (Jerusalén, Bonfils).'),
 dict(sub='Y aquí entra nuestro vendedor.', planos=_p((RETRATO, 'kb_in')), sfx='silence', intencion='Puente al capítulo 1.'),
],
'CAP1': [
 dict(sub='', planos=_p(('EXP:EL VENDEDOR', 'card')), sfx='hit', intencion='Carpeta 1.'),
 dict(sub='Se llama Moses Wilhelm Shapira.', planos=_p((RETRATO, 'kb_in', 'MOSES WILHELM SHAPIRA')), sfx='none', intencion='El protagonista.'),
 dict(sub='Nace en 1830, en el Imperio ruso, en una familia judía.', planos=_p(('LINEA:shapira', 'linea')), sfx='none', intencion='Origen.'),
 dict(sub='En 1856 viaja a Tierra Santa. Por el camino se convierte al cristianismo y añade a su nombre el de Wilhelm.', planos=_p(('MAPA:ruta_shapira', 'map')), sfx='whoosh', intencion='Viaje en el mapa.'),
 dict(sub='En Jerusalén abre una tienda de antigüedades. Vende a viajeros, a coleccionistas… y a museos.', planos=_p((CALLE, 'tilt_d', 'CALLE DE LOS CRISTIANOS')), sfx='none', intencion='La calle real de la tienda (foto de época).'),
 dict(sub='Y aquí aparece el primer problema del expediente.', planos=_p(('EXP_PAPEL', 'none', 'PRIMER PROBLEMA')), sfx='riser', intencion='Minibucle.'),
 dict(sub='En 1873, el museo de Berlín le compra mil setecientas piezas de cerámica «moabita»: figuras, vasijas, inscripciones.', planos=_p((BERLIN, 'kb_in', 'BERLÍN · 1873'), (MOABITICA, 'kb_in')), sfx='none', intencion='El museo que compró.'),
 dict(sub='Paga por ellas veintidós mil táleros. Una fortuna.', planos=_p(('DOC:moabitica', 'doc')), sfx='paper', intencion='Cifra.'),
 dict(sub='Y el mismo Clermont-Ganneau, el del calco de la estela, las examina.', planos=_p((GANNEAU, 'punch')), sfx='none', intencion='El antagonista.'),
 dict(sub='Y publica que son falsas. Todas.', planos=_p((MOABITICA, 'punch', 'SELLO:FALSO')), sfx='silence+hit', intencion='Golpe.'),
 dict(sub='Señala a un artesano de Jerusalén, Salim al-Kari.', planos=_p((JAFFA, 'pan_l')), sfx='none', intencion='El sospechoso (sin cara).'),
 dict(sub='Shapira dice que él también fue engañado.', planos=_p((RETRATO, 'kb_out')), sfx='none', intencion='Su versión.'),
 dict(sub='Pero desde ese día, su nombre queda marcado.', planos=_p((RETRATO, 'freeze', 'SELLO:SOSPECHOSO')), sfx='hit', intencion='Marca.'),
],
'CAP2': [
 dict(sub='', planos=_p(('EXP:PRUEBA 1 · EL HALLAZGO', 'card')), sfx='hit', intencion='Carpeta 2.'),
 dict(sub='Diez años después, Shapira vuelve con algo mucho más grande.', planos=_p(('LINEA:1873-1883', 'linea')), sfx='riser', intencion='Tiempo.'),
 dict(sub='Quince tiras de cuero, plegadas, cubiertas de una capa negra y pegajosa.', planos=_p((FACSIMIL, 'kb_in', '15 TIRAS')), sfx='paper', intencion='El objeto.'),
 dict(sub='Cada una mide unos nueve centímetros por dieciocho.', planos=_p(('ESQ_TIRA', 'none', '9 × 18 cm')), sfx='none', intencion='Escala: dibujo propio de una tira con reglas en centímetros (RECREACIÓN).'),
 dict(sub='Huelen a asfalto, o a especias de embalsamar. Y al limpiarlas sueltan una ceniza gris.', planos=_p(('ESQ_CUERO', 'none')), sfx='none', intencion='Textura: cuero oscuro y ceniza dibujados (RECREACIÓN).'),
 dict(sub='Su historia: unos beduinos las encontraron en una cueva junto al Wadi Mujib, el río Arnón de la Biblia, al este del mar Muerto.', planos=_p(('MAPA:mujib', 'map'), (MUJIB, 'kb_in')), sfx='wind', intencion='Lugar en el mapa y paisaje.'),
 dict(sub='El problema es cuándo.', planos=_p(('EXP_PAPEL', 'none', '¿CUÁNDO?')), sfx='hit', intencion='Pregunta.'),
 dict(sub='A un profesor alemán le escribe que fue en julio de 1878.', planos=_p(('DOC:version1', 'doc')), sfx='paper', intencion='Versión 1.'),
 dict(sub='A la sociedad británica de exploración de Palestina le dice que el hallazgo fue hacia 1865… y que él compró las tiras en el setenta y ocho.', planos=_p(('DOC:version2', 'doc')), sfx='paper', intencion='Versión 2.'),
 dict(sub='A otro le habla de una momia junto al rollo.', planos=_p(('DOC:version3', 'doc')), sfx='none', intencion='Versión 3.'),
 dict(sub='Versiones distintas según a quién se lo cuente.', planos=_p(('DOC:versiones', 'doc')), sfx='none', intencion='Comparar.'),
 dict(sub='Sello del expediente: sin resolver.', planos=_p(('EXP_PAPEL', 'none', 'SELLO:SIN RESOLVER')), sfx='silence+hit', intencion='Sello.'),
],
'CAP3': [
 dict(sub='', planos=_p(('EXP:PRUEBA 2 · EL TEXTO', 'card')), sfx='hit', intencion='Carpeta 3.'),
 dict(sub='¿Y qué dicen las tiras?', planos=_p((FACSIMIL, 'punch')), sfx='none', intencion='Pregunta.'),
 dict(sub='Primero, situémonos: el Deuteronomio es el quinto libro de la Biblia, el último de la Torá. En él, Moisés, antes de morir, repite la ley a su pueblo.', planos=_p(('DOC:deuteronomio', 'doc')), sfx='none', intencion='Contexto para el gran público, con respeto.'),
 dict(sub='Están escritas en hebreo antiguo, con unas letras parecidas a las de la estela de Mesha: la piedra del principio.', planos=_p((MESHA_LOUVRE, 'kb_in', 'ESTELA DE MESHA'), (MESHA, 'kb_in')), sfx='none', intencion='Comparar escrituras.'),
 dict(sub='Pero hay un detalle extraño: en 1997, el epigrafista francés André Lemaire señaló que esas letras no coinciden exactamente con ninguna escritura conocida.', planos=_p(('DOC:lemaire', 'doc')), sfx='paper', intencion='Matiz.'),
 dict(sub='Es un Deuteronomio… pero distinto.', planos=_p(('ESQ_ROLLO', 'none')), sfx='none', intencion='Rollo genérico dibujado (RECREACIÓN), sin decir que es este.'),
 dict(sub='Moisés habla en primera persona.', planos=_p((FACSIMIL, 'kb_in')), sfx='none', intencion='Detalle.'),
 dict(sub='No hay leyes, salvo los Diez Mandamientos.', planos=_p((FACSIMIL, 'kb_out')), sfx='none', intencion='Detalle.'),
 dict(sub='Y aparece un mandamiento que no está en ninguna Biblia:', planos=_p(('EXP_PAPEL', 'none', 'UN MANDAMIENTO DE MÁS')), sfx='silence+riser', intencion='Pausa antes de la revelación.'),
 dict(sub='«No odiarás a tu hermano en tu corazón: yo soy Dios, tu Dios».', planos=_p(('DOC:mandamiento', 'doc')), sfx='silence', intencion='La cita, en silencio y con respeto.'),
 dict(sub='Para un creyente, es un texto sagrado con una frase de más.', planos=_p(('ESQ_ROLLO', 'none')), sfx='none', intencion='Capa 1: el texto (rollo dibujado, otro encuadre).'),
 dict(sub='Para un historiador, es una pregunta enorme: ¿existió una versión anterior del libro?', planos=_p((QUM_MAR, 'kb_in')), sfx='none', intencion='Capa 3: la historia.'),
 dict(sub='O, para un falsificador… la forma perfecta de llamar la atención.', planos=_p((FACSIMIL, 'punch', 'SELLO:¿FALSO?')), sfx='hit', intencion='Duda.'),
],
'CAP4': [
 dict(sub='', planos=_p(('EXP:PRUEBA 3 · EL VEREDICTO DE 1883', 'card')), sfx='hit', intencion='Carpeta 4.'),
 dict(sub='Primero lo intenta en Berlín.', planos=_p(('MAPA:europa', 'map')), sfx='whoosh', intencion='Ruta.'),
 dict(sub='El diez de julio de 1883, un comité de expertos examina las tiras durante unos noventa minutos.', planos=_p((BERLIN, 'kb_in', '90 MINUTOS')), sfx='none', intencion='Berlín.'),
 dict(sub='Veredicto unánime: falsas.', planos=_p((BERLIN, 'freeze', 'SELLO:FALSO')), sfx='silence+hit', intencion='Sello.'),
 dict(sub='Shapira se va a Londres. Allí, el Museo Británico expone dos de las quince tiras… y llegan las colas.', planos=_p((BM, 'kb_in'), (FACSIMIL, 'kb_in')), sfx='none', intencion='Londres.'),
 dict(sub='El museo encarga el examen a un especialista, Christian David Ginsburg.', planos=_p((GINSBURG, 'kb_in', 'CHRISTIAN D. GINSBURG')), sfx='none', intencion='El examinador.'),
 dict(sub='Y entonces llega a Londres un viejo conocido: Clermont-Ganneau.', planos=_p((GANNEAU, 'punch')), sfx='riser', intencion='Vuelve el antagonista.'),
 dict(sub='Ve las dos tiras expuestas el dieciocho de agosto. Tres días después las declara falsas.', planos=_p(('LINEA:agosto1883', 'linea')), sfx='hit', intencion='Fechas.'),
 dict(sub='Su teoría: el cuero se cortó de los márgenes de rollos de la Torá que el propio Shapira había vendido al museo.', planos=_p(('ESQ_MARGEN', 'none', 'según Clermont-Ganneau')), sfx='none', intencion='Esquema propio: un rollo con el margen recortado (RECREACIÓN).'),
 dict(sub='El veintisiete de agosto, Ginsburg llega a la misma conclusión: falsificación.', planos=_p(('DOC:ginsburg', 'doc')), sfx='paper', intencion='Veredicto oficial.'),
 dict(sub='Antes de dar su veredicto, Ginsburg copia y publica el texto de las tiras, con dibujos de las letras.', planos=_p((FACSIMIL, 'pan_r')), sfx='none', intencion='El facsímil.'),
 dict(sub='Guarda ese detalle: dentro de un rato será lo único que nos quede.', planos=_p((FACSIMIL, 'freeze', 'GUARDA ESTE DETALLE')), sfx='riser', intencion='Minibucle.'),
 dict(sub='Un dato importante para el expediente: la teoría de los márgenes no se comprobó hasta 2022… y los márgenes resultaron demasiado cortos para sacar de ellos las tiras.', planos=_p(('ESQ_MARGEN', 'none', '2022')), sfx='hit', intencion='Contrapunto.'),
 dict(sub='Pero en 1883, nadie lo midió.', planos=_p((BM, 'kb_out')), sfx='none', intencion='Ironía.'),
 dict(sub='Sello del expediente: a favor de falso.', planos=_p(('EXP_PAPEL', 'none', 'SELLO:A FAVOR DE FALSO')), sfx='silence+hit', intencion='Sello.'),
],
'CAP5': [
 dict(sub='', planos=_p(('EXP:LA CAÍDA', 'card')), sfx='hit', intencion='Carpeta 5.'),
 dict(sub='La prensa se lanza sobre él.', planos=_p((PUNCH, 'kb_in', 'PUNCH · SEPTIEMBRE DE 1883')), sfx='paper', intencion='Clima de época: solo cabecera.'),
 dict(sub='Una revista satírica, Punch, lo dibuja con los estereotipos antisemitas de la época.', planos=_p(('DOC:punch', 'doc')), sfx='none', intencion='Contexto, sin reproducir la caricatura.'),
 dict(sub='Shapira deja Londres. Deja también las tiras.', planos=_p(('ESQ_CUERO', 'none')), sfx='none', intencion='Abandono.'),
 dict(sub='El nueve de marzo de 1884 muere en un hotel de Rotterdam. Las fuentes lo describen como un suicidio.', planos=_p(('NEGRO_SUAVE', 'none', '1830 – 1884')), sfx='silence', intencion='Una frase, silencio, sin imagen del lugar ni recreación.'),
 dict(sub='Lo entierran en la zona de pobres de un cementerio de la ciudad.', planos=_p(('NEGRO_SUAVE', 'none')), sfx='none', intencion='Respeto.'),
 dict(sub='Su mujer y sus dos hijas quedan en Jerusalén. Una de ellas firmará años después sus libros como Myriam Harry.', planos=_p((JAFFA, 'kb_out')), sfx='none', intencion='Jerusalén.'),
 dict(sub='Y las tiras… se subastan en 1885 por unas diez libras.', planos=_p(('DOC:subasta', 'doc')), sfx='paper', intencion='La caída del precio.'),
 dict(sub='Del millón… a diez libras.', planos=_p(('EXP_PAPEL', 'none', '1.000.000 £ → 10 £')), sfx='silence+hit', intencion='Golpe.'),
],
'CAP6': [
 dict(sub='', planos=_p(('EXP:PRUEBA 4 · LAS CUEVAS', 'card')), sfx='hit', intencion='Carpeta 6.'),
 dict(sub='Y aquí el caso parecía cerrado. Hasta que, sesenta y tres años después…', planos=_p(('LINEA:1884-1947', 'linea')), sfx='riser', intencion='Re-gancho a mitad del vídeo.'),
 dict(sub='1947.', planos=_p((QUM_COLOR, 'kb_in', '1947')), sfx='wind', intencion='Qumrán real.'),
 dict(sub='Junto al mar Muerto, unos beduinos entran en una cueva… y encuentran rollos antiguos con textos de la Biblia.', planos=_p((QUM_CUEVAS, 'kb_in'), ('ESQ_ROLLO', 'none')), sfx='none', intencion='Las cuevas y un rollo.'),
 dict(sub='Son los manuscritos de Qumrán: el mayor hallazgo bíblico del siglo veinte.', planos=_p(('MAPA:qumran', 'map', 'QUMRÁN')), sfx='hit', intencion='Lugar.'),
 dict(sub='Entre ellos hay unos doscientos textos de la Biblia.', planos=_p((QUM_RUINAS, 'pan_r', 'UNOS 200 TEXTOS BÍBLICOS')), sfx='none', intencion='Escala del hallazgo.'),
 dict(sub='Y uno de los libros más copiados es, precisamente, el Deuteronomio: treinta y tres copias. Solo los Salmos tienen más.', planos=_p(('DOC:qumran33', 'doc')), sfx='hit', intencion='El dato que reabre el caso.'),
 dict(sub='Copias del Deuteronomio, en cuero, guardadas durante siglos en cuevas junto al mar Muerto.', planos=_p((QUM_CUEVA_VISTA, 'kb_in')), sfx='none', intencion='La cueva real.'),
 dict(sub='Cuevas, beduinos, el desierto junto al mar Muerto, cuero antiguo…', planos=_p((QUM_MAR, 'pan_r')), sfx='none', intencion='Enumeración.'),
 dict(sub='Es exactamente la historia que nadie quiso creer a Shapira.', planos=_p((FACSIMIL, 'kb_in')), sfx='riser', intencion='Giro.'),
 dict(sub='De pronto, la pregunta vuelve: ¿y si sí era posible?', planos=_p(('EXP_PAPEL', 'none', '¿Y SI ERA POSIBLE?')), sfx='silence+hit', intencion='Pregunta.'),
 dict(sub='En los años cincuenta, el profesor Menahem Mansoor pide reabrir el caso.', planos=_p(('DOC:reabrir', 'doc')), sfx='paper', intencion='Reapertura.'),
 dict(sub='En 1965, John Allegro, uno de los investigadores de los rollos de Qumrán, le dedica un libro entero.', planos=_p((QUM_RUINAS, 'kb_in', 'ALLEGRO · 1965')), sfx='none', intencion='Qumrán.'),
 dict(sub='Y en 2017, el investigador Shlomo Guil publica un artículo con un título sin rodeos: «El rollo de Shapira fue un auténtico manuscrito del mar Muerto».', planos=_p(('DOC:guil', 'doc')), sfx='paper', intencion='Postura.'),
 dict(sub='Sello del expediente: a favor de auténtico. O, al menos, ya no es imposible.', planos=_p(('EXP_PAPEL', 'none', 'SELLO:A FAVOR DE AUTÉNTICO')), sfx='silence+hit', intencion='Sello.'),
],
'CAP7': [
 dict(sub='', planos=_p(('EXP:PRUEBA 5 · BERLÍN, 2021', 'card')), sfx='hit', intencion='Carpeta 7.'),
 dict(sub='2021. Biblioteca Estatal de Berlín.', planos=_p(('MAPA:berlin', 'map', 'BERLÍN · 2021')), sfx='whoosh', intencion='Lugar.'),
 dict(sub='Idan Dershowitz, profesor de Biblia hebrea en la Universidad de Potsdam, revisa un volumen olvidado: el inventario de la colección de manuscritos hebreos reunida por Shapira.', planos=_p(('DOC:dershowitz', 'doc')), sfx='paper', intencion='Quién y dónde (sin foto de persona viva).'),
 dict(sub='Dentro aparecen tres páginas escritas por el propio Shapira.', planos=_p(('ESQ_NOTAS', 'none', '3 PÁGINAS')), sfx='hit', intencion='Recreación de cuaderno con tachones (RECREACIÓN, no el original).'),
 dict(sub='Es su primera transcripción de las tiras.', planos=_p(('EXP_PAPEL', 'none', 'PRIMERA TRANSCRIPCIÓN')), sfx='none', intencion='—'),
 dict(sub='Con tachones. Correcciones. Dudas.', planos=_p(('ESQ_NOTAS', 'none', 'TACHONES')), sfx='paper', intencion='Ritmo.'),
 dict(sub='Shapira se equivoca leyendo el texto… y luego lo corrige.', planos=_p((FACSIMIL, 'kb_in')), sfx='none', intencion='—'),
 dict(sub='Para Dershowitz es una pista clave: un falsificador sabe lo que ha escrito.', planos=_p(('EXP_PAPEL', 'none', 'según I. Dershowitz')), sfx='none', intencion='Postura.'),
 dict(sub='Este hombre parece estar intentando entender un texto que no es suyo.', planos=_p((RETRATO, 'kb_in')), sfx='none', intencion='—'),
 dict(sub='Y va más allá: según él, el texto tiene rasgos de una versión del Deuteronomio anterior a la Biblia, que nadie en el siglo diecinueve sabía imitar.', planos=_p(('ESQ_ROLLO', 'none')), sfx='none', intencion='Rollo dibujado (RECREACIÓN).'),
 dict(sub='Lo publica en una revista académica alemana y en un libro: «La despedida de Moisés».', planos=_p(('DOC:valediction', 'doc')), sfx='paper', intencion='Fuente.'),
 dict(sub='Sello del expediente: a favor de auténtico.', planos=_p(('EXP_PAPEL', 'none', 'SELLO:A FAVOR DE AUTÉNTICO')), sfx='silence+hit', intencion='Sello.'),
],
'CAP8': [
 dict(sub='', planos=_p(('EXP:CONTRAPRUEBA · LOS CRÍTICOS', 'card')), sfx='hit', intencion='Carpeta 8.'),
 dict(sub='Pero el expediente no se cierra ahí.', planos=_p((FACSIMIL, 'kb_out')), sfx='riser', intencion='—'),
 dict(sub='Ese mismo año, dos especialistas, Ronald Hendel y Matthieu Richelle, publican la respuesta: «Las tiras de Shapira: el caso de la falsificación».', planos=_p(('DOC:hendel', 'doc')), sfx='paper', intencion='Fuente.'),
 dict(sub='Según su artículo en la revista Biblical Archaeology Review, estos son sus argumentos:', planos=_p(('EXP_PAPEL', 'none', 'según Hendel y Richelle')), sfx='none', intencion='—'),
 dict(sub='Las letras no tienen la forma ni la inclinación que deberían tener en esa época.', planos=_p((MESHA, 'punch', '1 · LAS LETRAS')), sfx='hit', intencion='Argumento 1.'),
 dict(sub='Hay uniones entre letras… muy parecidas a las de la cerámica moabita falsa de 1873.', planos=_p((MOABITICA, 'kb_in', '2 · LAS UNIONES')), sfx='hit', intencion='Argumento 2.'),
 dict(sub='Y hay errores de ortografía y de gramática que, dicen, delatan la mano de un falsificador moderno.', planos=_p((FACSIMIL, 'punch', '3 · LA ORTOGRAFÍA')), sfx='hit', intencion='Argumento 3.'),
 dict(sub='Otro epigrafista, Christopher Rollston, mantiene también que son falsas.', planos=_p(('DOC:rollston', 'doc')), sfx='none', intencion='Postura.'),
 dict(sub='Y recuerdan algo que pesa: el vendedor ya había vendido falsificaciones antes.', planos=_p(('DOC:moabitica', 'doc')), sfx='none', intencion='Antecedente.'),
 dict(sub='Sello del expediente: a favor de falso.', planos=_p(('EXP_PAPEL', 'none', 'SELLO:A FAVOR DE FALSO')), sfx='silence+hit', intencion='Sello.'),
],
'CAP9': [
 dict(sub='', planos=_p(('EXP:LA PRUEBA QUE FALTA', 'card')), sfx='hit', intencion='Carpeta 9.'),
 dict(sub='Entonces… ¿por qué no lo comprobamos y ya está?', planos=_p((FACSIMIL, 'kb_in')), sfx='silence', intencion='Pregunta.'),
 dict(sub='Porque las tiras no están.', planos=_p(('EXP_PAPEL', 'none', 'SELLO:DESAPARECIDAS')), sfx='hit', intencion='Golpe.'),
 dict(sub='En 1885 las compra un librero de Londres, Bernard Quaritch.', planos=_p(('LINEA:rastro1', 'linea')), sfx='paper', intencion='Rastro.'),
 dict(sub='En 1887 las anuncia por veinticinco libras.', planos=_p(('LINEA:rastro2', 'linea')), sfx='none', intencion='—'),
 dict(sub='En 1889, un médico las muestra en una conferencia en Inglaterra.', planos=_p(('LINEA:rastro3', 'linea')), sfx='none', intencion='—'),
 dict(sub='Y después… nada.', planos=_p(('NEGRO_SUAVE', 'none')), sfx='silence', intencion='Vacío.'),
 dict(sub='Durante años se dijo que ardieron en un incendio. Hoy se sabe que esa historia no es cierta.', planos=_p(('EXP_PAPEL', 'none', 'NO ARDIERON')), sfx='none', intencion='Mito desmontado.'),
 dict(sub='Sin las tiras no hay carbono catorce. No hay análisis del cuero. No hay forma de cerrar el caso.', planos=_p(('ESQ_TIRA', 'none', 'SIN CARBONO 14')), sfx='none', intencion='—'),
 dict(sub='Todo lo que tenemos son copias, dibujos y transcripciones de 1883.', planos=_p((FACSIMIL, 'kb_out')), sfx='none', intencion='Cierra el minibucle de Ginsburg.'),
],
'CIERRE': [
 dict(sub='Así que este es el expediente.', planos=_p(('EXP:EXPEDIENTE SHAPIRA', 'card')), sfx='hit', intencion='Resumen.'),
 dict(sub='Un vendedor con antecedentes.', planos=_p((BERLIN, 'kb_in', 'SELLO:FALSO')), sfx='none', intencion='Repaso con sellos.'),
 dict(sub='Una historia que cambia según a quién se la cuenta.', planos=_p(('DOC:versiones', 'doc')), sfx='none', intencion='—'),
 dict(sub='Unos expertos que dijeron «falso» en pocas semanas.', planos=_p((BM, 'kb_in')), sfx='none', intencion='—'),
 dict(sub='Unas cuevas que, sesenta años después, demostraron que esos hallazgos existen.', planos=_p((QUM_COLOR, 'kb_out', 'SELLO:AUTÉNTICO')), sfx='none', intencion='—'),
 dict(sub='Unas notas que parecen las de alguien que no entendía lo que leía.', planos=_p(('ESQ_NOTAS', 'none')), sfx='none', intencion='—'),
 dict(sub='Y unas letras que, para otros, delatan una falsificación.', planos=_p((MESHA, 'kb_in')), sfx='none', intencion='—'),
 dict(sub='Si un día aparecen las tiras, en algún desván o en alguna colección privada, sabremos si Moses Shapira fue un falsificador… o el hombre que encontró el Deuteronomio más antiguo y al que nadie creyó.', planos=_p((FACSIMIL, 'kb_in'), (RETRATO, 'kb_in')), sfx='riser', intencion='Pregunta final.'),
 dict(sub='Mientras tanto, el expediente sigue abierto.', planos=_p(('EXP_PAPEL', 'none', 'SELLO:SIN RESOLVER')), sfx='silence+hit', intencion='Cierre.'),
 dict(sub='Tú tienes las pruebas. ¿Falso o auténtico? Déjalo en los comentarios.', planos=_p(('EXP_PAPEL', 'none', '¿FALSO O AUTÉNTICO?')), sfx='none', intencion='Llamada a comentar.'),
 dict(sub='', planos=_p(('FINAL', 'end')), sfx='boom', intencion='Marca.'),
 dict(sub='', planos=_p(('CREDITOS', 'none')), sfx='none', intencion='Créditos.'),
],
}
