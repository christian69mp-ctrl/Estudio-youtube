# Fuentes de recursos libres y de noticias (abiertas en el entorno, 27/12/2026)

> Wikimedia (API y upload), Flickr y Openverse dan 429 a la IP compartida del entorno: NO usar desde los chats. Para imágenes de Commons, la descarga manual la hace Christian (listas en Drive).

## Imagen y vídeo con licencia apta para YouTube monetizado
| Fuente | Licencia | Cómo | Ideal para |
|---|---|---|---|
| Pixabay (API con PIXABAY_API_KEY) | Licencia de contenido de Pixabay | `pixabay.com/api/?key=…` y `/api/videos/`; descarga despacio (1 cada 5-10 s) | Lugares, objetos, b-roll |
| Met Museum Open Access | CC0 (solo `isPublicDomain=true`) | `collectionapi.metmuseum.org/public/collection/v1/objects/{ID}` (el /search da 410: IDs por búsqueda web); imagen en images/images2.metmuseum.org | Egipto, arte, historia (Archivos, Stickman) |
| Art Institute of Chicago | CC0 (`is_public_domain=true`) | `api.artic.edu/api/v1/artworks/search?q=…` + IIIF `www.artic.edu/iiif/2/{image_id}/full/1686,/0/default.jpg` | Arte y antigüedad |
| Cleveland Museum of Art | CC0 (`cc0=1`) | `openaccess-api.clevelandart.org/api/artworks/?q=…&cc0=1` → images.web.url (openaccess-cdn) | Egipto, medicina antigua |
| Library of Congress | Dominio público (mirar «Rights» en cada ficha) | `www.loc.gov/photos/?q=…&fo=json`, imágenes en tile.loc.gov | Fotos y grabados históricos (EE. UU. y mundo) |
| National Archives (EE. UU.) | Dominio público federal | `catalog.archives.gov/api/v2/records/search?q=…` | Aviación, sucesos de EE. UU. |
| NASA | Dominio público (sin logos) | images-api.nasa.gov | Espacio (Explica) |
| NTSB | Dominio público (informes y fotos oficiales) | www.ntsb.gov, data.ntsb.gov | Aviación |
| BOE, Ayto. de València, Moncloa, Transportes (CIAIAC) | Documentos oficiales: citar la fuente | Capturas con su fuente en pantalla solo si la voz los cita | HP, CM, Aviación |
| OpenStreetMap | ODbL, «© OpenStreetMap contributors» | tile.openstreetmap.org | Mapas de calle |
| Poly Haven, Kenney | CC0 | HDRI, texturas, modelos y audio | 3D y fondos |
| ESTUDIO/SFX_BANCO | Propio | 225 SFX (sin riser_ruido) | Sonido |

Pendiente de Christian (opcional): clave de Pexels. Hay que guardarla en Network secrets como «Authorization» con la clave sola, SIN «Bearer»; el formulario no lo permite.

## Noticias recientes (verificación y temas)
- Oficiales: www.policia.es (notas de prensa), www.guardiacivil.es, www.poderjudicial.es (CGPJ, comunicados), www.boe.es, www.lamoncloa.gob.es, www.transportes.gob.es (CIAIAC).
- Prensa: www.elindependiente.com, www.infobae.com (incluye teletipos de EFE), confilegal.com (judicial), www.eldiario.es.
- Aviación: avherald.com (incidentes al día), www.ntsb.gov, simpleflying.com (a veces no responde).
- Ciencia: www.eurekalert.org, www.sciencedaily.com, science.nasa.gov.
- Bloqueados por la herramienta (no pedir otra vez): efe.com, www.rtve.es, www.europapress.es, www.20minutos.es.
- Además: búsqueda web (WebSearch) para descubrir y competencia.py para medir la saturación.
