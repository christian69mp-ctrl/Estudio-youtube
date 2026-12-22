import shutil,os,json
S="/tmp/claude-0/s/239389360154/scratchpad"; D="/home/user/Estudio-youtube/CANALES/archivos-sagrados/VIDEOS/2026-12-22_objetos-sagrados"
os.makedirs(f"{D}/SHORTS",exist_ok=True); os.makedirs(f"{D}/MONTAJE",exist_ok=True)
for f in ["objetos_A_biblia-del-diablo.jpg","objetos_B_en-una-noche.jpg"]: shutil.copy(f"{S}/objetos/{f}",D)
for f in ["render.py","mini.py","pix.py","fichas.py"]: shutil.copy(f"{S}/objetos/{f}",f"{D}/MONTAJE/")
c=json.load(open(f"{S}/objetos/broll/credits.json"))
cred=", ".join(sorted(set(v[0] for v in c.values())))
A="APROBADO por delegación de Christian (D-ESTUDIO-036; decisión de Muse del 22/12: largo A con 6 Shorts)."
long=f"""FICHA DE PUBLICACIÓN · YOUTUBE (vídeo largo) · FICHA_VIGENTE
Proyecto: Archivos Sagrados — La Biblia del Diablo y otros 5 objetos sagrados imposibles
Preparada por Claude (chat Archivos Sagrados) el 22/12/2026. {A}

CANAL
- Archivos Sagrados · @Archivosagrados69

FECHA Y HORA DE PROGRAMACIÓN (Europe/Madrid)
- Martes 12-01-2027 a las 19:00 · PROGRAMADO. Ocupa el hueco del Sudario, que está aparcado; no pisa al papa (02/01), al Arca (05/01) ni al Grial (08/01). Sus 6 Shorts salen del 12 al 17/01 (carpetas 28–33).

ARCHIVO DE VÍDEO
- objetos_sagrados_montaje.mp4 · 16:9, 1920x1080, 4:54, 84 MB. Voz: José Bionada (ElevenLabs).
- Hay que descargarlo de ENLACE_MP4.txt ANTES DEL 29/12/2026, o pedir que se renueve el enlace.

MINIATURAS — «Probar y comparar»
- A: objetos_A_biblia-del-diablo.jpg — libro antiguo abierto, con el texto «BIBLIA DEL DIABLO».
- B: objetos_B_en-una-noche.jpg — libros y una vela en la oscuridad, con el texto «¿EN UNA NOCHE?».
- Son imágenes de recurso: no es el Codex Gigas real.

TÍTULO (copiar exacto)
La BIBLIA DEL DIABLO y otros 5 objetos sagrados imposibles

DESCRIPCIÓN (copiar exacta)
Un libro que, según la leyenda, se escribió en una noche con ayuda del diablo. Una lanza que Hitler mandó llevar de Viena a Núremberg. Un incensario de más de 50 kilos que vuela sobre los fieles. Una espada clavada en una roca desde el siglo XII. Un reloj con una leyenda cruel. Y un muñeco que abre la boca cada hora en la catedral de Burgos. En cada uno, separamos lo que se cuenta de lo que se sabe.

00:00 La Biblia del Diablo (Codex Gigas)
01:08 La lanza de Viena
01:48 El Botafumeiro
02:26 La espada de San Galgano
03:08 El reloj de Praga
03:46 El Papamoscas de Burgos
04:23 Lo que se cuenta y lo que se sabe

📜 Suscríbete a Archivos Sagrados.

Fuentes:
· Biblioteca Nacional de Suecia, historia del Codex Gigas: https://kb.se/in-english/the-codex-gigas/history-of-the-codex-gigas.html
· Holy Lance (Wikipedia): https://en.wikipedia.org/wiki/Holy_Lance
· Botafumeiro (Wikipedia): https://en.wikipedia.org/wiki/Botafumeiro
· Galgano Guidotti (Wikipedia): https://en.wikipedia.org/wiki/Galgano_Guidotti
· Prague.eu, el reloj astronómico: https://prague.eu/en/about-the-old-town-astronomical-clock/
· El Papamoscas (Wikipedia): https://es.wikipedia.org/wiki/Papamoscas_(Burgos)

Imágenes de vídeo: Pixabay ({cred}) y Pexels (catedral de Burgos: Julio Feliz, Klaus Ertel y Marta Fresneda Escultora). Son imágenes de recurso.

Vídeo divulgativo. Las leyendas se presentan como leyendas. La voz está generada con inteligencia artificial.

#BibliaDelDiablo #CodexGigas #ArchivosSagrados

ETIQUETAS (copiar exactas)
biblia del diablo, codex gigas, lanza de longinos, lanza del destino, botafumeiro, espada en la roca, san galgano, reloj astronomico de praga, papamoscas burgos, objetos misteriosos, archivos sagrados

CONTENIDO ALTERADO O SINTÉTICO / USO DE IA
- Sí (voz generada con IA).

AUDIENCIA
- No, no es contenido creado para niños.

IDIOMA
- Español (España).

PANTALLA FINAL
- Vídeo: el largo de Burgos («La cripta OCULTA que apareció en la CATEDRAL DE BURGOS») + botón Suscribirse.

COMENTARIO FIJADO (publicar y fijar a los 10 minutos de que sea público)
¿Cuál es el más increíble: el libro, la lanza, el incensario, la espada, el reloj o el muñeco? 👇

PUERTAS DE CALIDAD
1. Demanda (YouTube Data API, en castellano): Reloj de Praga, 5,09 M; Lanza, 3,57 M y 1,69 M; Botafumeiro, ~1 M; San Galgano, 420 K. Al Codex Gigas le faltan vídeos en castellano (en inglés llega a 5 M): hay hueco.
2. Una sola promesa: el título (la Biblia del Diablo + 5 objetos) y las miniaturas («BIBLIA DEL DIABLO» / «¿EN UNA NOCHE?»).
3. CTR: el objeto con más hueco va el primero, y el formato «El/La X que…» viene de la referencia @resultaaquee (hipótesis por probar).
4. Retención: el gancho del Codex en el segundo 0, la respuesta parcial antes del 0:35 (Bohemia, 1204–1230) y un objeto nuevo cada ~40 s; cada uno es un rehook.
5. Shorts: 6, uno por objeto (carpetas 28–33).
6. Verificación:
   - Codex: Biblioteca Nacional de Suecia (por el buscador). Lanza: traslado del 13/10/1938 a Núremberg, en tren especial custodiado por las SS (varias fuentes); datación de los siglos VII–VIII «según los análisis que se citan».
   - Botafumeiro: «más de 50 kg» (las fuentes dan 53–62 kg) y «más de 60 km/h» (cifra que se suele citar). Que se haya soltado va como «se cuenta».
   - San Galgano: Garlaschelli, 2001 (Wikipedia). Praga: Mikuláš de Kadaň, 1410; lo de Hanuš, como leyenda. Papamoscas: Wikipedia.
7. Paquete completo.
"""
open(f"{D}/FICHA_VIGENTE_YOUTUBE_objetos.txt","w").write(long)
sh=[("01_biblia-del-diablo","Martes 12-01-2027 a las 19:15","0:00–0:33","33,2","La BIBLIA DEL DIABLO: ¿escrita en una sola noche? #shorts","Según la leyenda, un monje escribió el Codex Gigas en una noche con ayuda del diablo, y por eso su retrato ocupa una página entera. El vídeo de los 6 objetos sagrados, en el canal.","https://kb.se/in-english/the-codex-gigas/history-of-the-codex-gigas.html","¿Leyenda o algo más? 👇","«BIBLIA DEL DIABLO» con, en ámbar, «¿Escrita en una noche?»"),
("02_la-lanza","Miércoles 13-01-2027 a las 13:00","1:08–1:48","40,6","La LANZA que Hitler se llevó de Viena en 1938 #shorts","El 13 de octubre de 1938, por orden de Hitler, la Lanza Sagrada de Viena viajó a Núremberg en un tren especial custodiado por las SS. La tradición la une a la lanza de la cruz; los análisis del metal que se citan la sitúan hacia los siglos VII–VIII. El vídeo completo, en el canal.","https://en.wikipedia.org/wiki/Holy_Lance","¿La de la cruz o una copia medieval? 👇","«LA LANZA» con, en ámbar, «Viena → Núremberg, 1938»"),
("03_botafumeiro","Jueves 14-01-2027 a las 13:00","1:48–2:26","37,7","El incensario de más de 50 KILOS que VUELA en Santiago #shorts","El Botafumeiro de la catedral de Santiago pesa más de 50 kilos vacío y, según las cifras que se suelen citar, supera los 60 km/h en su arco sobre el crucero. El vídeo completo, en el canal.","https://en.wikipedia.org/wiki/Botafumeiro","¿Lo has visto en directo? Sí o no 👇","«VUELA» con, en ámbar, «Más de 50 kilos sobre los fieles»"),
("04_la-espada","Viernes 15-01-2027 a las 13:00","2:26–3:08","41,6","La ESPADA que lleva 800 años clavada en una roca #shorts","No está en Inglaterra, sino en la Toscana: en Montesiepi asoma de una roca la espada de san Galgano. En 2001, un análisis vio el metal compatible con la época de la leyenda. El vídeo completo, en el canal.","https://en.wikipedia.org/wiki/Galgano_Guidotti","¿Milagro o truco medieval? 👇","«800 AÑOS» con, en ámbar, «Una espada clavada en una roca»"),
("05_el-reloj","Sábado 16-01-2027 a las 13:00","3:08–3:46","38,3","El RELOJ de Praga y la leyenda del maestro cegado #shorts","Según una leyenda popularizada en el siglo XIX, los concejales de Praga dejaron ciego al maestro Hanuš para que no hiciera otro reloj igual. La historia dice otra cosa. El vídeo completo, en el canal.","https://prague.eu/en/about-the-old-town-astronomical-clock/","¿Conocías la leyenda? Sí o no 👇","«¿LO CEGARON?» con, en ámbar, «El reloj de Praga y su leyenda»"),
("06_papamoscas","Domingo 17-01-2027 a las 13:00","3:46–4:23","36,7","El MUÑECO que abre la boca cada hora en la catedral de Burgos #shorts","A 15 metros de altura, el Papamoscas abre la boca y toca la campana a cada hora en punto; a mediodía, doce veces. Y bajo esa catedral apareció en 2026 una cripta. El vídeo completo, en el canal.","https://es.wikipedia.org/wiki/Papamoscas_(Burgos)","¿Lo has visto abrir la boca? Sí o no 👇","«CADA HORA» con, en ámbar, «El muñeco de la catedral de Burgos»")]
for suf,fecha,tramo,dur,tit,desc,src,com,gancho in sh:
    shutil.copy(f"{S}/shorts/portada_obj_short_{suf}.jpg",f"{D}/SHORTS/")
    t=f"""FICHA DE PUBLICACIÓN · YOUTUBE SHORT · FICHA_VIGENTE (de apoyo a «La BIBLIA DEL DIABLO y otros 5 objetos sagrados imposibles»)
Preparada por Claude (chat Archivos Sagrados) el 22/12/2026. {A}

CANAL
- Archivos Sagrados · @Archivosagrados69 (solo YouTube Shorts)

FECHA Y HORA (Europe/Madrid)
- {fecha} · PROGRAMADO.

ARCHIVO
- obj_short_{suf}.mp4 · 9:16, 1080x1920, {dur} s, con subtítulos quemados. Es el tramo {tramo} del largo, con la misma voz.
- Portada: portada_obj_short_{suf}.jpg.
- No activar los subtítulos automáticos de la app ni añadir música.

TÍTULO (copiar exacto)
{tit}

DESCRIPCIÓN (copiar exacta)
{desc}
Fuente: {src}
La voz está generada con IA; las imágenes son de recurso.
#ArchivosSagrados #curiosidades

VÍDEO RELACIONADO (enlace del Short)
- El largo «La BIBLIA DEL DIABLO y otros 5 objetos sagrados imposibles» (12/01).

CONTENIDO ALTERADO O SINTÉTICO: Sí (voz IA)
AUDIENCIA: No es para niños
IDIOMA: Español (España)

COMENTARIO FIJADO
{com}

GANCHO
- Primer fotograma: {gancho}. Patrón «El/La X que…» (hipótesis por probar, referencia @resultaaquee).
"""
    open(f"{D}/SHORTS/FICHA_VIGENTE_SHORT_{suf}.txt","w").write(t)
print("ok")
