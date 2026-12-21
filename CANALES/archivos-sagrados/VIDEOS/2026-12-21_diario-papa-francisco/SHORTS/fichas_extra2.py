import shutil,os
S="/tmp/claude-0/s/239389360154/scratchpad/shorts"; V="/home/user/Estudio-youtube/CANALES/archivos-sagrados/VIDEOS"
A="APROBADO por delegación de Christian (decisión de Muse del 21/12: 2–3 Shorts por largo, en días distintos)."
items=[
("2026-12-20_arca-noe","arca_short_03_tres-grietas","Jueves 07-01-2027 a las 13:00","dos días después del largo","44,2","3:29–4:13",
 "La madera del ARCA DE NOÉ tiene 3 grietas #shorts",
 "Un equipo de búsqueda dice que la madera sacada bajo la formación de Durupınar tiene unos 4.300 años. Pero el carbono 14 fecha el árbol y no su uso, no hay estudio revisado por otros científicos, y según Wood Central el abeto no crece en esa estepa. El vídeo completo, en el canal.",
 "https://www.newsweek.com/noahs-ark-hunters-say-lab-results-line-up-with-biblical-dates-12758131","arca de noe, carbono 14, durupinar, abeto, archivos sagrados",
 "¿Madera del arca o de otra historia? Elige 👇","«3 GRIETAS» con, en ámbar, «en la madera del ‹Arca de Noé›»","ARCA DE NOÉ: la madera de 4.300 años, ¿prueba o error?"),
("2026-12-20_santo-grial","grial_short_03_de-egipto","Domingo 10-01-2027 a las 13:00","dos días después del largo","27,5","4:06–4:33",
 "En 1322 un rey pidió el SANTO GRIAL… a Egipto #shorts",
 "En 1322, Jaime II de Aragón escribió al sultán de Egipto para pedirle el cáliz de la Última Cena. Si la copa llevaba siglos en el Pirineo, ¿por qué la buscaba allí? Dos historiadores proponen que la copa de Valencia pudo llegar desde Egipto. El vídeo completo, en el canal.",
 "https://dialnet.unirioja.es/descarga/articulo/8817608.pdf","santo grial, valencia, jaime ii, egipto, archivos sagrados",
 "¿Valencia o León? Elige 👇","«¿DE EGIPTO?» con, en ámbar, «Un rey de Aragón pidió el cáliz al sultán»","SANTO GRIAL: dos ciudades de España dicen tenerlo. ¿Cuál?")]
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
- Primer fotograma: {gancho}. Es un gancho distinto del de los otros Shorts del mismo largo.
"""
    p=f"{V}/{d}/SHORTS/FICHA_SHORT_{suf}.txt"; open(p,"w").write(t); print(p)
