"""Guion visual plano a plano del piloto «Creyeron encontrar al hijo de RAMSÉS II… y era un toro» (doc 4).
Un solo fichero para dos usos: genera la tabla para Operaciones (python3 plan.py tabla) y alimenta el render (render.py).
Formato de cada plano: (subtítulo, imagen, movimiento, texto en pantalla, sonido)
  imagen:  archivo de img/ (real con licencia), «MAPA:…» (mapa propio), «CARD:…» (tarjeta de capítulo), «NEGRO», «3D:…» (escena de capas con cámara virtual)
  movimiento: kb_in (acercar), kb_out (alejar), pan_l, pan_r, plx (parallax 2,5D), punch (punch-in), tilt_d (bajar), shake (temblor), freeze (congelado)
  sonido: whoosh, hit (golpe grave), riser, silence (0,6 s de silencio antes), boom, paper, wind, drip (agua en la galería), none
Duración: la calcula render.py según el subtítulo (≈ 2,6 palabras/s, mínimo 2,4 s y máximo 4,8 s; los planos largos se parten en 2)."""

MASK = 'Funerary_mask_of_Khaemuaset-N_2291-IMG_2475-white.jpg'
MASK2 = 'Khaemwaset_Mask__cropped_.jpg'
TESORO = 'Khaemwaset_s_tomb_treasure__Serapeum_.jpg'
PECT1 = 'Pectoral-E_68-IMG_2496-white.jpg'
PECT2 = 'Falcon_pectoral-E_2988-IMG_2470-white.jpg'
AMUL = 'Ram-headed_falcon_amulet-E_80-IMG_2503-without_reflection-white.jpg'
SHABTI = 'Shabti_of_Khaemweset__Khamwaset__Kha-em-was___son_of_Ramesses_II._The_head_is_missing._Bla'
SER12, SER15, SER18, SER19 = ('By_ovedc_-_Serapeum_of_Saqqara_-_12.jpg', 'By_ovedc_-_Serapeum_of_Saqqara_-_15.jpg',
                              'By_ovedc_-_Serapeum_of_Saqqara_-_18.jpg', 'By_ovedc_-_Serapeum_of_Saqqara_-_19.jpg')
SER6 = 'Serapeum_in_Saqqara_6.jpg'
SERSARC = 'Sacrophag_in_the_Serapeum_without_cover.jpg'
SER9, SER11 = 'The_Serapeum_at_Saqqara__1550-30_BCE__9_.jpg', 'The_Serapeum_at_Saqqara__1550-30_BCE__11_.jpg'
SERGATE = 'Serapeum_gate.jpg'
G1856 = 'Serapeum_of_Saqqara__Greater_Vaults__1856.png'
RHONE = 'Serapeum_Map_ARTHUR_RHONÉ_Full.png'
OVMAP = 'Serapeum_of_Saqqara_Overview_Map.png'
STONES = 'Stones_piled_on_a_sacrophagus_in_the_Serapeum_of_Saqqara.png'
TOMBG = 'Pl._11_-_Shabitis_and_jewelry_from_isolated_tomb_G_of_the_Serapeum_of_Saqqa'
DIAG = 'Diagram_of_Isolated_Tomb_-_Serapeum_of_Saqqara.png'
APIS = 'Statue_of_Apis_651.jpg'
PROC = 'The_Procession_of_the_Bull_Apis_by_Frederick_Arthur_Bridgman__1879.jpg'
APISMOM = 'Louvre_relief_transporting_Apis_mummy_E_3887_mp3h8843__cropped_.jpg'
ESFINGE = 'Sphinx_de_Saqqara.jpg'
ESFINGES = 'Rank_of_sphinges_in_Louvre_museum_3.jpg'
SAQ1, SAQ2, SAQ3 = 'Saqqara__Egypt__50600793428_.jpg', 'Saqqara_pyramid_ver_2.jpg', 'Saqqara_BW_1.jpg'
SAQPD = 'S10.08_Sakkara__image_9639.jpg'
ROBERTS = 'Illustration_by_David_Roberts__digitally_enhanced_by_rawpixel-com_11.jpg'
BEIT = 'Beit_el-Wali_temple_relief_in_Nubia.jpg'
DAPUR = 'Ramses_II_besieging_the_Cheta_people_in_Dapur.jpg'
R2BM = 'Ramses_II_British_Museum.jpg'
R2LUX = 'Luxor_Museum_Statue_Ramses_II._02.jpg'
R2HEAD = 'Head_of_a_colossal_statue_of_Ramesses_II_King_of_Egypt_from_Abydos_1290-122'
R2TUYA = 'Ramesses_II_and_his_mother_Tuya.jpg'
ABY15 = 'Abydos_Tempelrelief_Ramses_II._15.JPG'
CART = 'Abydos_Tempelrelief_Ramses_II._28__Cartouches_.JPG'
JEROG = 'Ancient_Egypt_Hieroglyphic_Relief__28387995716_.jpg'
STELAE = 'Stèles_privées_du_Sérapéum_650.jpg'
KARNAK = 'Karnak_temple__Großer_Säulensaal_9509.JPG'
ABY16 = 'Abydos_Tempelrelief_Ramses_II._16.JPG'
PL3 = 'Pl._3_-_Scenes_from_isolated_tomb_D__Serapeum_of_Saqqara__upper_.png'
PL8 = 'Pl._8_-_scene_from_isolated_tomb_G__Serapeum_of_Saqqara__cropped_.png'
SAQA, SAQB, SAQC, SAQD = 'p4119150.jpg', 'p3326950.jpg', 'p1057174.jpg', 'p1344249.jpg'   # Pixabay, Saqqara (revisadas)
SENET = 'Senet'   # foto real de un tablero de senet de museo (pendiente de descargar; prefijo)

# (subtítulo, imagen, movimiento, texto en pantalla, sonido)
PLAN = {
'PROLOGO': [
    ('Lo encontraron con una máscara de oro.', MASK, 'kb_in', '', 'riser'),
    ('Era un toro.', APIS, 'punch', 'ERA UN TORO', 'silence+hit'),
    ('Saqqara, Egipto, 1852.', ROBERTS, 'pan_r', 'SAQQARA · 1852', 'wind'),
    ('Un arqueólogo francés vuela con pólvora una roca bajo tierra.', G1856, 'flash', '', 'boom'),
    ('Debajo, un ataúd que nadie había abierto en tres mil años.', STONES, 'kb_in', '3.000 AÑOS', 'hit'),
    ('Dentro, una momia con la cara cubierta de oro…', MASK2, 'plx', '', 'whoosh'),
    ('…y joyas con un nombre: Jaemuaset, hijo de Ramsés II.', PECT1, 'kb_in', 'JAEMUASET', 'hit'),
    ('El príncipe al que hoy llaman «el primer egiptólogo de la historia».', SHABTI, 'tilt_d', '«EL PRIMER EGIPTÓLOGO»', 'whoosh'),
    ('Pero bajo la máscara no había un hombre: había resina… y huesos de toro.', APISMOM, 'kb_in', '', 'silence+hit'),
    ('Ciento setenta y cuatro años después, a pocos kilómetros, un pozo de once metros.', 'MAPA:saqqara_zoom', 'map', '11 METROS', 'whoosh'),
    ('Sarcófagos de granito rosa. Su nombre grabado en la piedra.', 'ESQ:2', 'esq', '', 'hit'),
    ('Y una cámara sellada a la que nunca llegaron los ladrones.', 'ESQ:3', 'esq', 'SELLADA', 'drip'),
    ('Egipto lo llama su hallazgo más importante en décadas.', SAQ2, 'pan_l', '21 · 12 · 2026', 'whoosh'),
    ('Pero un egiptólogo ya dice que han leído mal el nombre.', ABY15, 'punch', '¿OTRO NOMBRE?', 'riser'),
    ('Entonces… ¿esta vez sí es él?', MASK, 'freeze', '¿ESTA VEZ SÍ?', 'silence+boom'),
    ('', 'LOGO', 'logo', '', 'logo'),
],
'CAP1': [
    ('', 'CARD:1 · LA ROCA', 'card', '', 'hit'),
    ('Para entender qué se ha encontrado, hay que volver al primer error.', ROBERTS, 'kb_out', '', 'wind'),
    ('Otoño de 1850. Auguste Mariette tiene veintinueve años y trabaja para el Louvre.', ESFINGES, 'pan_r', 'AUGUSTE MARIETTE · 1850', 'paper'),
    ('Le han enviado a Egipto a comprar manuscritos antiguos para el museo.', JEROG, 'kb_in', '', 'paper'),
    ('No consigue ni uno.', JEROG, 'punch', '', 'hit'),
    ('Un día, caminando por Saqqara, ve algo que asoma de la arena: la cabeza de una esfinge.', ESFINGE, 'plx', '', 'wind'),
    ('Se acuerda de un texto de Estrabón, un geógrafo griego de hace dos mil años.', 'DOC:estrabon', 'doc', 'ESTRABÓN · s. I a. C.', 'paper'),
    ('Hablaba de un templo en el desierto, con una avenida de esfinges que el viento iba enterrando.', ESFINGES, 'pan_l', '', 'wind'),
    ('Mariette se olvida de los manuscritos.', SAQPD, 'kb_in', '', 'none'),
    ('Contrata obreros y empieza a cavar.', SAQ3, 'pan_r', '', 'whoosh'),
    ('Saca una esfinge. Y otra. Y otra. Una tras otra…', ESFINGES, 'punch', '+300 ESFINGES', 'hit'),
    ('Hasta que la avenida le lleva bajo tierra.', SERGATE, 'tilt_d', '', 'riser'),
    ('Lo que encuentra es el Serapeo:', SER12, 'kb_in', 'EL SERAPEO', 'hit'),
    ('galerías talladas en la roca donde, durante más de mil años, los egipcios enterraron a unos animales muy especiales.', SER15, 'plx', '', 'drip'),
    ('Los toros Apis.', APIS, 'punch', 'APIS', 'silence+hit'),
    ('Para los egipcios, el Apis no era un toro cualquiera: era el dios Ptah hecho carne.', PL3, 'kb_out', '', 'whoosh'),
    ('Tenía que ser negro, con un triángulo blanco en la frente y señales concretas en el cuerpo.', PROC, 'pan_r', 'según Heródoto', 'none'),
    ('Cuando moría, lo embalsamaban durante unos setenta días, como a un faraón.', APISMOM, 'kb_in', '≈ 70 DÍAS', 'hit'),
    ('Y lo enterraban aquí.', SER18, 'tilt_d', '', 'drip'),
    ('Mariette va encontrando sarcófagos de granito de decenas de toneladas.', SERSARC, 'plx', 'DECENAS DE TONELADAS', 'hit'),
    ('Casi todos están abiertos. Saqueados hace siglos.', SER19, 'kb_in', '', 'none'),
    ('Hasta que, en una galería que se había derrumbado, le corta el paso una roca enorme.', G1856, 'kb_in', '', 'riser'),
    ('No hay manera de moverla.', G1856, 'punch', '', 'hit'),
    ('Usa explosivos.', G1856, 'flash', '', 'silence+boom'),
    ('Cuando el polvo se asienta, aparece un ataúd de madera, aplastado pero intacto.', STONES, 'kb_in', '', 'drip'),
    ('Y dentro, lo que parece un hombre.', MASK2, 'plx', '', 'riser'),
    ('Una máscara de oro. Amuletos. Joyas.', MASK, 'kb_in', '', 'hit'),
    ('Y en ellas, un nombre que se repite: Jaemuaset.', PECT1, 'pan_r', 'JAEMUASET', 'hit'),
    ('El hijo de Ramsés II. El príncipe que había construido aquellas mismas galerías.', R2BM, 'tilt_d', 'HIJO DE RAMSÉS II', 'whoosh'),
    ('Durante décadas, fue «la tumba del príncipe».', TESORO, 'kb_out', '', 'none'),
    ('Hasta que alguien miró con calma lo que había debajo de la máscara.', MASK2, 'punch', '', 'riser'),
    ('No era una momia. Era una masa de resina perfumada, con huesos dentro.', TOMBG, 'kb_in', 'RESINA', 'silence+hit'),
    ('Huesos desordenados. De toro.', APIS, 'punch', 'DE TORO', 'boom'),
    ('Los sacerdotes habían enterrado a un toro Apis con forma de hombre…', DIAG, 'plx', 'APIS XIV · según A. Dodson', 'whoosh'),
    ('…y lo habían cubierto con las joyas del príncipe.', DIAG, 'kb_out', '', 'whoosh'),
    ('Hoy los egiptólogos creen que aquella «momia» era el Apis número catorce del Serapeo.', DIAG, 'kb_in', '', 'none'),
    ('Quizá por eso llevaba sus joyas: el propio Jaemuaset presidió entierros de toros sagrados.', STELAE, 'pan_l', 'HIPÓTESIS', 'paper'),
    ('La máscara y las joyas acabaron en el Louvre.', PECT2, 'kb_in', 'MUSEO DEL LOUVRE', 'whoosh'),
    ('Los huesos se perdieron.', 'NEGRO', 'none', '', 'silence'),
    ('Y el hombre que había detrás de aquel nombre… seguía sin aparecer.', TESORO, 'kb_out', '', 'riser'),
],
'CAP2': [
    ('', 'CARD:2 · EL PRÍNCIPE QUE RESTAURABA PIRÁMIDES', 'card', '', 'hit'),
    ('¿Por qué importa tanto encontrarle?', R2HEAD, 'kb_in', '', 'none'),
    ('Porque Jaemuaset no fue un príncipe más.', R2LUX, 'plx', '', 'whoosh'),
    ('Nació hacia el 1281 antes de Cristo.', R2LUX, 'tilt_d', 'h. 1281 a. C.', 'hit'),
    ('Era el cuarto hijo de Ramsés II, el faraón de los colosos de piedra.', R2LUX, 'kb_in', '', 'whoosh'),
    ('Su madre era Isetnofret, una de las grandes esposas reales.', CART, 'kb_in', 'ISETNOFRET', 'whoosh'),
    ('Con unos cuatro años ya aparece en un relieve, montado en un carro de guerra junto a su padre.', BEIT, 'pan_r', 'BEIT EL-WALI', 'hit'),
    ('De niño y de joven acompañó a su padre en campañas famosas, como la de Kadesh, en Siria.', DAPUR, 'pan_l', 'KADESH', 'whoosh'),
    ('Los relieves le muestran llevando prisioneros ante los dioses.', ABY15, 'kb_in', '', 'none'),
    ('Ramsés II tuvo más de cien hijos. Y Jaemuaset era solo el cuarto varón.', R2BM, 'punch', '+100 HIJOS', 'hit'),
    ('Nada hacía pensar que algún día estaría a punto de ser faraón.', R2HEAD, 'kb_out', '', 'none'),
    ('Pero no le esperaba la guerra.', DAPUR, 'punch', '', 'hit'),
    ('Le esperaba Menfis, la ciudad más antigua de Egipto, con su necrópolis: Saqqara.', 'MAPA:menfis', 'map', 'MENFIS · SAQQARA', 'whoosh'),
    ('Allí se hizo sacerdote del dios Ptah.', KARNAK, 'tilt_d', 'SACERDOTE DE PTAH', 'none'),
    ('Y allí descubrió algo que para nosotros parece imposible.', SAQ1, 'kb_in', '', 'riser'),
    ('Para él, las pirámides ya eran ruinas.', SAQ2, 'punch', 'YA ERAN RUINAS', 'silence+hit'),
    ('Cuando Jaemuaset caminaba por Saqqara, la pirámide escalonada de Djoser tenía más de mil años.', SAQB, 'pan_r', '+1.000 AÑOS', 'wind'),
    ('Estaban medio enterradas, saqueadas, sin nombre.', SAQPD, 'kb_in', '', 'wind'),
    ('Nadie recordaba quién estaba dentro.', SAQ3, 'kb_out', '', 'none'),
    ('Y él decidió hacer algo que nadie había hecho: restaurarlas.', SHABTI, 'plx', 'RESTAURARLAS', 'hit'),
    ('En la cara sur de la pirámide del rey Unas grabó una inscripción.', 'DOC:unas', 'doc', 'PIRÁMIDE DE UNAS', 'paper'),
    ('Decía que el nombre del rey ya no se encontraba en su pirámide… y que el príncipe lo había devuelto.', JEROG, 'kb_in', '', 'paper'),
    ('Hizo lo mismo en la pirámide de Djoser, en la de Sahure, en la de Userkaf…', 'MAPA:piramides', 'map', 'DJOSER · SAHURE · USERKAF', 'whoosh'),
    ('Un día encontró entre escombros la estatua de un príncipe de la época de Keops, abandonada.', 'All_Gizah_Pyramids.jpg', 'pan_r', 'ÉPOCA DE KEOPS', 'none'),
    ('La rescató. La llevó a un templo.', KARNAK, 'kb_in', '', 'whoosh'),
    ('Y en su base mandó escribir por qué:', 'DOC:kawab', 'doc', '«AMABA LA ANTIGÜEDAD»', 'paper'),
    ('porque amaba la antigüedad y a los nobles que habían vivido antes que él.', 'DOC:kawab', 'doc', '', 'whoosh'),
    ('Hace tres mil doscientos años, un príncipe egipcio ya hacía de arqueólogo.', SHABTI, 'freeze', '3.200 AÑOS', 'silence+hit'),
    ('También reformó el Serapeo.', RHONE, 'kb_in', '', 'whoosh'),
    ('Diseñó la primera gran galería subterránea para que los toros Apis descansaran juntos.', OVMAP, 'plx', '', 'drip'),
    ('La misma galería donde, treinta siglos después, apareció su máscara.', MASK2, 'punch', '', 'hit'),
    ('Con los años subió hasta lo más alto: sumo sacerdote de Ptah.', KARNAK, 'kb_out', 'SUMO SACERDOTE', 'none'),
    ('Y después, príncipe heredero.', R2HEAD, 'punch', 'HEREDERO', 'hit'),
    ('Tenía casi sesenta años. El trono estaba a un paso.', R2LUX, 'kb_in', '', 'riser'),
    ('Pero murió antes que su padre.', 'NEGRO', 'none', '', 'silence+hit'),
    ('Ramsés II reinó tanto tiempo que vio morir a muchos de sus hijos.', R2TUYA, 'kb_out', '', 'none'),
    ('El que reinó fue su hermano pequeño, Merneptah.', ABY16, 'pan_l', 'MERNEPTAH', 'whoosh'),
    ('Y aquí viene lo extraño.', SAQ3, 'punch', '', 'riser'),
    ('El hombre que dedicó su vida a devolver el nombre a los muertos…', SAQA, 'kb_in', '', 'none'),
    ('desapareció sin dejar rastro de su propia tumba.', 'NEGRO', 'none', 'SIN TUMBA', 'silence+boom'),
],
'CAP3': [
    ('', 'CARD:3 · LA LEYENDA Y LA BÚSQUEDA', 'card', '', 'hit'),
    ('Mil años después de su muerte, los egipcios seguían contando historias de él.', PL8, 'kb_out', '', 'paper'),
    ('En ellas ya no es un sacerdote. Es Setne, un mago.', 'DOC:setne', 'doc', 'TRADICIÓN · CUENTO DEMÓTICO', 'riser'),
    ('Y la más famosa empieza así:', SER6, 'tilt_d', 'EL LIBRO DE THOT', 'drip'),
    ('Setne entra en una tumba antigua para robar un libro escrito por el dios Thot.', SER6, 'kb_in', '', 'whoosh'),
    ('Dentro le espera el fantasma de su dueño.', SER9, 'kb_in', '', 'riser'),
    ('Le reta a un juego de mesa. Setne pierde.', SENET, 'plx', '', 'hit'),
    ('Y a cada partida perdida, se hunde en el suelo: hasta las rodillas… hasta la cintura… hasta las orejas.', SENET, 'tilt_d', '', 'boom'),
    ('Escapa con el libro. Pero la maldición le persigue hasta que lo devuelve a la tumba.', SER11, 'kb_out', '', 'whoosh'),
    ('El hombre que restauró las tumbas de los demás…', SAQB, 'kb_in', '', 'none'),
    ('la leyenda lo convirtió en el que se atrevió a profanarlas.', SER19, 'punch', 'PROFANAR', 'hit'),
    ('Mientras tanto, la búsqueda real siguió.', 'MAPA:egipto_kv5', 'map', '', 'whoosh'),
    ('En 1995, en el Valle de los Reyes, el arqueólogo Kent Weeks descubrió las verdaderas dimensiones de la KV5:', 'MAPA:egipto_kv5', 'map', 'KV5 · 1995', 'hit'),
    ('la tumba de los hijos de Ramsés II.', 'MAPA:egipto_kv5', 'map', '', 'whoosh'),
    ('Más de cien pasillos y cámaras. La tumba más grande del valle.', 'DOC:kv5', 'doc', '+100 CÁMARAS', 'hit'),
    ('Pero de Jaemuaset, nada.', 'NEGRO', 'none', '', 'silence'),
    ('En Saqqara, la Universidad de Waseda, de Japón, lleva desde 1991 excavando…', SAQ1, 'pan_r', 'WASEDA · 1991', 'wind'),
    ('…un monumento con su nombre, en lo alto de una colina.', SAQ1, 'kb_in', '', 'whoosh'),
    ('En 2009, muy cerca, apareció un sarcófago de una noble llamada Isetnofret.', STONES, 'kb_in', '2009', 'hit'),
    ('Quizá su hija.', STONES, 'punch', 'HIPÓTESIS', 'none'),
    ('Pero él no estaba.', 'NEGRO', 'none', '', 'silence'),
    ('Hasta que, en 2020, un equipo egipcio empezó a cavar en un rincón casi olvidado del sur de Saqqara.', 'MAPA:saqqara_zoom', 'map', '2020', 'riser'),
],
'CAP4': [
    ('', 'CARD:4 · EL POZO', 'card', '', 'hit'),
    ('Saqqara es uno de los cementerios más antiguos del mundo.', SAQ1, 'kb_out', '', 'wind'),
    ('Durante tres mil años, reyes, sacerdotes, escribas y animales sagrados se enterraron en esta misma meseta.', SAQPD, 'pan_r', '3.000 AÑOS', 'wind'),
    ('Hay tantas tumbas, una encima de otra, que cada temporada aparece algo nuevo.', SAQ3, 'kb_in', '', 'none'),
    ('Pero casi todas fueron saqueadas en la Antigüedad.', SER19, 'kb_in', '', 'none'),
    ('Por eso, cuando algo aparece intacto, el mundo entero mira.', SAQC, 'punch', 'INTACTO', 'hit'),
    ('Tabbet el-Geish. Saqqara Sur.', 'MAPA:saqqara_zoom', 'map', 'TABBET EL-GEISH', 'whoosh'),
    ('Un equipo del Consejo Supremo de Antigüedades de Egipto y de la Universidad Misr de Ciencia y Tecnología.', 'DOC:equipo', 'doc', 'CSA + MUST', 'paper'),
    ('Cinco temporadas de excavación.', SAQ3, 'kb_in', '5 TEMPORADAS', 'hit'),
    ('Y, hace unos dos meses, la boca de un pozo.', 'ESQ:0', 'esq', '', 'riser'),
    ('Once metros hacia abajo.', 'ESQ:1', 'esq', '', 'drip'),
    ('Al fondo, una cámara.', 'ESQ:2', 'esq', '', 'silence+hit'),
    ('Y en ella, un sarcófago de granito rosa.', SERSARC, 'kb_in', 'GRANITO ROSA', 'hit'),
    ('Las inscripciones dan un nombre y unos títulos: la reina Isetnofret. La madre de Jaemuaset.', CART, 'kb_in', 'REINA ISETNOFRET', 'hit'),
    ('Justo al lado, al oeste, un segundo sarcófago de granito rosa, pintado por dentro y por fuera.', 'ESQ:2', 'esq', '', 'whoosh'),
    ('Y en él, el nombre del príncipe.', CART, 'punch', 'JAEMUASET', 'silence+hit'),
    ('Pero aún había más.', 'NEGRO', 'none', '', 'riser'),
    ('Una segunda cámara. Sellada.', 'ESQ:3', 'esq', 'SELLADA', 'boom'),
    ('A la que, según el equipo, nunca llegaron los saqueadores.', SER9, 'kb_in', 'según el equipo', 'none'),
    ('Dentro, otro sarcófago de piedra con su nombre y sus títulos.', 'ESQ:3', 'esq', '', 'hit'),
    ('Vasos canopos de alabastro, donde los egipcios guardaban las vísceras del difunto.', 'Canopic_jars.jpg', 'pan_r', 'VASOS CANOPOS', 'whoosh'),
    ('Amuletos de cornalina, turquesa y fayenza.', AMUL, 'kb_in', '', 'hit'),
    ('Una cámara que nadie toca en tres mil años es lo más raro que puede encontrar un arqueólogo en Saqqara.', SER6, 'kb_out', '', 'none'),
    ('Lo que hay dentro no ha pasado por las manos de ningún ladrón.', AMUL, 'punch', '', 'none'),
    ('El 21 de diciembre de 2026, el primer ministro de Egipto bajó a verlo en persona.', SAQ2, 'pan_l', '21 · 12 · 2026', 'hit'),
    ('El ministro de Turismo y Antigüedades lo anunció al mundo.', 'DOC:anuncio', 'doc', '', 'paper'),
    ('Y un responsable egipcio lo llegó a comparar con Tutankamón.', 'DOC:anuncio', 'punch', '«DESDE TUTANKAMÓN»', 'hit'),
    ('Ciento setenta y cuatro años después de aquella explosión en el Serapeo…', G1856, 'kb_out', '174 AÑOS', 'riser'),
    ('el nombre de Jaemuaset volvía a salir de la tierra.', ABY16, 'kb_in', '', 'hit'),
    ('Pero dos detalles no encajan.', 'NEGRO', 'none', '2 DETALLES', 'silence+boom'),
],
'CAP5': [
    ('', 'CARD:5 · ¿ESTA VEZ SÍ ES ÉL?', 'card', '', 'hit'),
    ('Primero: hay dos sarcófagos con su nombre.', 'ESQ:4', 'esq', '1 · DOS SARCÓFAGOS', 'hit'),
    ('¿Por qué un hombre iba a necesitar dos?', 'ESQ:4', 'esq', '', 'riser'),
    ('El propio ministro apunta una hipótesis: que el primero se hiciera cuando el príncipe aún era joven.', TOMBG, 'plx', 'HIPÓTESIS', 'none'),
    ('Pero es solo eso: una hipótesis, pendiente de estudio.', AMUL, 'kb_out', '', 'none'),
    ('Y segundo: un egiptólogo veterano, Mansour Boraik,', JEROG, 'kb_in', '2 · ¿OTRO PRÍNCIPE?', 'hit'),
    ('cree que el sarcófago que está junto al de la reina no es de Jaemuaset.', STELAE, 'pan_r', '', 'whoosh'),
    ('Que es de otro hijo de Isetnofret: el príncipe Ramsés, su hermano mayor.', R2HEAD, 'punch', 'PRÍNCIPE RAMSÉS', 'boom'),
    ('Y que las inscripciones no se leyeron con suficiente cuidado antes del anuncio.', JEROG, 'kb_in', 'según M. Boraik', 'paper'),
    ('El Consejo Supremo de Antigüedades lo dice claro: antes de sacar conclusiones, hay que terminar el análisis.', 'DOC:equipo', 'doc', '', 'none'),
    ('Cada inscripción se va a leer de nuevo, letra a letra.', ABY15, 'pan_r', '', 'paper'),
    ('Cada objeto se va a estudiar en el laboratorio.', AMUL, 'kb_in', '', 'none'),
    ('Así que esto es lo que sabemos.', 'CARD2:LO QUE SABEMOS', 'card', '', 'hit'),
    ('Hay un pozo, hay una reina y hay un nombre grabado en la piedra.', CART, 'kb_in', 'POZO · REINA · NOMBRE', 'hit'),
    ('Y esto es lo que no sabemos.', 'CARD2:LO QUE NO SABEMOS', 'card', '', 'hit'),
    ('Si dentro de los sarcófagos hay alguien. Egipto no lo ha dicho.', SERSARC, 'kb_in', '¿HAY ALGUIEN?', 'riser'),
    ('Si es su tumba original… o un escondite donde se reunió lo que quedaba de su entierro.', SER6, 'kb_out', '', 'none'),
    ('Y si el nombre es el suyo, o el de su hermano.', ABY16, 'punch', '', 'hit'),
    ('En 1852, el nombre del príncipe también estaba allí.', MASK, 'kb_in', '1852', 'riser'),
    ('Y debajo había un toro.', APIS, 'punch', '', 'silence+boom'),
    ('Hasta que se abran y se estudien, el primer egiptólogo de la historia sigue esperando…', SHABTI, 'kb_out', '', 'none'),
    ('…a que otros egiptólogos lo encuentren de verdad.', MASK, 'freeze', '', 'silence'),
],
'CIERRE': [
    ('Él pasó la vida devolviendo los nombres a los muertos.', SAQD, 'kb_out', '', 'none'),
    ('Tres mil años después, alguien intenta devolverle el suyo.', CART, 'kb_in', '', 'hit'),
    ('', 'FINAL', 'end', 'ARCHIVOS SAGRADOS', 'boom'),
    ('', 'CREDITOS', 'none', '', 'none'),
],
}

MUSICA = {'PROLOGO': 0, 'CAP1': 2, 'CAP2': 1, 'CAP3': 3, 'CAP4': 0, 'CAP5': 2, 'CIERRE': 1}   # tema de music.py por capítulo


def dur(sub, sfx=''):
    """ritmo de la voz futura (≈ 150 palabras por minuto) + 0,6 s de silencio antes de las revelaciones; si pasa de 4,8 s, render.py lo parte en dos planos"""
    if not sub: return 2.0
    w = len(sub.split()); return max(2.4, w / 2.5 + 0.35) + (0.6 if 'silence' in sfx else 0)


def tabla():
    t = 0.0; filas = ['| t | subtítulo (voz futura) | imagen | movimiento | texto en pantalla | sonido |', '|---|---|---|---|---|---|']
    for cap, planos in PLAN.items():
        filas.append(f'| **{cap}** | | | | | |')
        for sub, img, mov, txt, sfx in planos:
            d = dur(sub, sfx) * (1.6 if img.startswith(('LOGO', 'CARD', 'FINAL')) else 1)
            filas.append(f'| {int(t // 60)}:{int(t % 60):02d} | {sub} | {img.split(".")[0][:46]} | {mov} | {txt} | {sfx} |'); t += d
    filas.append(f'\nDuración estimada sin silencios añadidos: {int(t // 60)}:{int(t % 60):02d}')
    return '\n'.join(filas)


if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'tabla': print(tabla())

# Sustitutos de Pixabay (licencia de Pixabay, uso comercial permitido), revisados uno a uno: SOLO el lugar exacto.
# Se usan si la imagen de Wikimedia no está. Créditos en la descripción (pix_meta.json).
SUST = {
    SAQ1: 'p237873.jpg', SAQ2: 'p484.jpg', SAQ3: 'p4770056.jpg', SAQPD: 'p1958632.jpg', ROBERTS: 'p3327428.jpg',
    R2BM: 'p582002.jpg', R2LUX: 'p1955768.jpg', R2HEAD: 'p4283326.jpg', R2TUYA: 'p4283322.jpg',
    KARNAK: 'p4283327.jpg', 'All_Gizah_Pyramids.jpg': 'p2371501.jpg', PECT2: 'p5767708.jpg', JEROG: 'p3326900.jpg',
    SERGATE: 'p1886387.jpg',
}
# Planos extra de Saqqara para variar cuando se repite el mismo lugar
SAQ_EXTRA = ['p4796262.jpg', 'p3326950.jpg', 'p4119150.jpg', 'p5413054.jpg', 'p1057174.jpg', 'p1344249.jpg']
