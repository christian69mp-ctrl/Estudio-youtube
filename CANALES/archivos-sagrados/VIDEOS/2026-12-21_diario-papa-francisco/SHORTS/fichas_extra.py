import shutil,os
S="/tmp/claude-0/s/239389360154/scratchpad/shorts"; V="/home/user/Estudio-youtube/CANALES/archivos-sagrados/VIDEOS"
A="APROBADO por delegación de Christian (decisión de Muse del 21/12: 2–3 Shorts por largo, en días distintos)."
items=[
("2026-12-21_diario-papa-francisco","papa_short_02_ojos-de-fuego","Domingo 03-01-2027 a las 13:00","el día siguiente del largo (02/01)","42,5","2:36–3:18",
 "El papa Francisco escribió que vio al diablo TRES veces #shorts",
 "Dos como arzobispo y una como papa: unos «ojos llameantes, como destellos de fuego» en una capilla carmelita y, en 2018, después de volver de Chile, en una reunión. Lo dejó escrito en su diario, publicado el 24/11/2026. El vídeo completo, en el canal.",
 "https://en.wikipedia.org/wiki/The_Private_Diary_of_Pope_Francis","papa francisco, diablo, diario, vaticano, archivos sagrados",
 "¿Presencia real o crisis personal? Elige una 👇","«OJOS DE FUEGO» con, en ámbar, «Las 3 veces que el papa escribió que vio al diablo»","El DIARIO del PAPA FRANCISCO y el diablo: lo que escribió"),
("2026-12-21_diario-papa-francisco","papa_short_03_el-infierno","Lunes 04-01-2027 a las 13:00","dos días después del largo","22,5","3:18–3:40",
 "El papa Francisco escribió que vio la entrada del INFIERNO #shorts",
 "En su diario, publicado el 24/11/2026, Francisco describe que vio la entrada del infierno. Según EFE, en una entrada de junio de 2018 cuenta que se defendió sujetando el rosario. Su última anotación termina con una oración a la Virgen. El vídeo completo, en el canal.",
 "https://es.wikipedia.org/wiki/El_diario_%C3%ADntimo_del_papa_Francisco","papa francisco, infierno, diario, rosario, archivos sagrados",
 "¿Crees que lo vio de verdad? Sí o no 👇","«EL INFIERNO» con, en ámbar, «Lo que el papa Francisco escribió que vio»","El DIARIO del PAPA FRANCISCO y el diablo: lo que escribió"),
("2026-12-20_arca-noe","arca_short_02_lo-desmintio-el","Miércoles 06-01-2027 a las 13:00","el día siguiente del largo (05/01)","44,2","2:02–2:46",
 "Defendía que era el ARCA DE NOÉ… y acabó firmando que no #shorts",
 "En 1959, una foto aérea mostró una forma de barco cerca del Ararat: la formación de Durupınar. David Fasold la defendió en un libro, pero en 1996 firmó con el geólogo Lorence Collins que era natural. El vídeo completo, en el canal.",
 "https://en.wikipedia.org/wiki/Searches_for_Noah%27s_Ark","arca de noe, durupinar, ararat, fasold, archivos sagrados",
 "¿Barco o roca? Elige 👇","«LO DESMINTIÓ ÉL» con, en ámbar, «El mayor defensor del ‹arca› de Turquía»","ARCA DE NOÉ: la madera de 4.300 años, ¿prueba o error?"),
("2026-12-20_santo-grial","grial_short_02_la-muesca","Sábado 09-01-2027 a las 13:00","el día siguiente del largo (08/01)","50,6","3:15–4:06",
 "Una MUESCA iba a probar que el Santo Grial está en León #shorts",
 "En 2010, al desmontar el cáliz de doña Urraca, apareció una muesca: le faltaba una esquirla, como contaba uno de los textos árabes de «Los reyes del Grial». Pero el propio traductor y otros especialistas lo discuten. El vídeo completo, en el canal.",
 "https://en.wikipedia.org/wiki/Chalice_of_Do%C3%B1a_Urraca","santo grial, leon, caliz de doña urraca, muesca, archivos sagrados",
 "¿Prueba o casualidad? Elige 👇","«LA MUESCA» con, en ámbar, «¿La prueba del Grial de León?»","SANTO GRIAL: dos ciudades de España dicen tenerlo. ¿Cuál?")]
for d,n,fecha,rel,dur,tramo,tit,desc,src,tags,com,gancho,largo in items:
    shutil.copy(f"{S}/portada_{n}.jpg",f"{V}/{d}/SHORTS/")
    suf=n.split("_short_")[1]
    t=f"""FICHA DE PUBLICACIÓN · YOUTUBE SHORT (de apoyo a «{largo}»)
Preparada por Claude (chat Archivos Sagrados) el 21/12/2026. {A}

CANAL
- Archivos Sagrados · @Archivosagrados69 (solo YouTube Shorts)

FECHA Y HORA (Europe/Madrid)
- {fecha} · PROGRAMADO ({rel}).

ARCHIVO
- {n}.mp4 · 9:16, 1080x1920, {dur} s, con subtítulos quemados. Es el tramo {tramo} del largo, con la misma voz.
- Portada: portada_{n}.jpg.
- No activar los subtítulos automáticos de la app ni añadir música.

TÍTULO (copiar exacto)
{tit}

DESCRIPCIÓN (copiar exacta)
{desc}
Fuente: {src}
La voz está generada con IA; las imágenes son de recurso.
#ArchivosSagrados #misterio

VÍDEO RELACIONADO (enlace del Short)
- El largo «{largo}».

ETIQUETAS
{tags}

CONTENIDO ALTERADO O SINTÉTICO: Sí (voz IA)
AUDIENCIA: No es para niños
IDIOMA: Español (España)

COMENTARIO FIJADO
{com}

GANCHO
- Primer fotograma: {gancho}. Es un gancho distinto del Short 01 del mismo largo.
"""
    p=f"{V}/{d}/SHORTS/FICHA_SHORT_{suf}.txt"; open(p,"w").write(t); print(p)
