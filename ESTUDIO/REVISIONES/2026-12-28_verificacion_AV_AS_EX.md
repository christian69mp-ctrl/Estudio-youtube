# Verificación de hechos · Aviación (Haneda JAL 516) · Archivos Sagrados (Shapira) · Explica (aviones y mapas)

Canal: Estudio | Proyecto: verificación de hechos de 3 guiones | Fase: revisión antes de entregar (28/12/2026)

Auditoría frase a frase contra fuentes primarias, con búsqueda web gratuita (D-ESTUDIO-080: nada de pago). No se ha tocado ningún archivo de los canales.

**Leyenda.** ✅ confirmado (fuente) · ⚠ impreciso o matizable (se da el texto alternativo) · ❌ la fuente dice otra cosa · ❓ no se ha podido comprobar o no consta en la fuente.
**Acción.** **R/C** = se arregla con rótulo o corte, sin regrabar · **REGRABAR** = hay que grabar la frase de nuevo · **TEXTO** = no hay audio todavía y basta con cambiar el texto.

**Límites de la red en esta sesión:** resuelven wikipedia.org, pubs.usgs.gov, raw.githubusercontent.com y el buscador. **No resuelven** idw-online.de, degruyter.com, dershowitz.net, dial.uclouvain.be (preprint de Hendel y Richelle) ni grupo.iberia.com. Lo que dependía de ellas se ha comprobado con el buscador o queda como ❓.

---

## Resumen: lo que hay que arreglar antes de entregar

| # | Vídeo | Frase | Problema | Acción |
|---|---|---|---|---|
| 1 | Explica | Todas las cifras de «cuánto engaña el mapa» (+1.801 km, 12.595, +155 / 2,7 %, +777, +38) | ❌ **Error de método en `calculos.py`:** la línea más corta se mide sobre el elipsoide WGS84 y la de rumbo fijo sobre una esfera. Con un solo modelo salen **+1.831 km (17,0 %)**, 12.624 km, **+170 km (3,0 %)**, **+801 km** y **+13 km** (Buenos Aires: la cifra cambia ×3). Además, el guion dice «nuestros cálculos usan la forma real de la Tierra», y la de rumbo fijo no la usa | TEXTO (sin audio aún) |
| 2 | Explica | «un mapa del mundo enorme: 21 hojas» | ⚠ Snyder (USGS) dice «21 sections»; Wikipedia («Mercator 1569 world map», citando a Imhof 2012) dice **18 hojas**, 202 × 124 cm. Hay discrepancia de fuentes | TEXTO: «un mapa enorme, de unos 2 metros por 1,3» |
| 3 | Explica | «Mercator calculó cuánto estirar en cada latitud» | ⚠ Snyder: Mercator «probablemente determinó el espaciado de forma gráfica»; las matemáticas son de **Edward Wright (1599)** | TEXTO |
| 4 | Explica | «Lo presentó en 1967 un alemán, Arno Peters» | ⚠ Snyder da 1967; Wikipedia: la ideó en 1967 y la **presentó en 1973** | TEXTO: «la ideó en 1967» |
| 5 | Archivos | «A un profesor alemán le escribe que fue en julio de 1878» | ❌ En la carta a Strack (9/05/1883) julio de 1878 es cuando **le contaron** el hallazgo, que fue «hace varios años». No contradice el «hacia 1865» de la PEF. Las versiones contradictorias de verdad son otras (Guthe, Conder) | REGRABAR, o cortar las 2 frases de las fechas y dejar «A otro le habla de una momia» + «Versiones distintas…» |
| 6 | Archivos | «Moisés habla en primera persona» | ❌ La fuente citada (F1) dice que los mandamientos van «en primera persona, **desde el punto de vista de la divinidad**». Además, en el Deuteronomio bíblico Moisés ya habla en primera persona: no es una diferencia | REGRABAR («Los Diez Mandamientos hablan siempre con la voz de Dios, en primera persona») o CORTAR |
| 7 | Archivos | «un mandamiento que no está en ninguna Biblia: “No odiarás a tu hermano en tu corazón”» | ❌ La frase **sí está en la Biblia: Levítico 19,17** («No aborrecerás a tu hermano en tu corazón»). Lo nuevo es que aparezca **entre los Diez Mandamientos** («a new line to the Ten Commandments», F1) | REGRABAR: «Y entre los Diez Mandamientos aparece uno que no está en ninguna Biblia». Mínimo: rótulo «Esta frase está en Levítico 19,17, pero no en los Diez Mandamientos» |
| 8 | Archivos | «Y al limpiarlas sueltan una ceniza gris» | ⚠ F1: algunas tiras tenían **encima una capa de ceniza gris**, que según Shapira se puso para absorber el aceite. No «al limpiarlas» | CORTAR (sin regrabar) |
| 9 | Aviación | «casi kilómetro y medio más» | ❌ Borrador JTSB: se para a **~1.740 m del punto de colisión** (PDF p. 117 impresa 104; también l. 834 y 3332 del texto). Es «casi dos kilómetros» / «más de kilómetro y medio» | REGRABAR la frase o rótulo «1,7 km» (el audio seguiría diciendo «casi 1,5») |
| 10 | Aviación | «A las 17:47:27 el Airbus toca la pista. Un segundo después choca» | ❌ Toma ~17:47:26 y colisión **17:47:27** (honbun, cronología p. 3) | Rótulo «17:47:26» sobre la toma (el audio dice «veintisiete»: lo ideal es regrabar «A las cinco, cuarenta y siete y veintiséis») |
| 11 | Aviación | «una controladora», «la sobrecargo jefe», «la tripulante… Lo decide ella» | ❓ **El borrador no da el sexo de nadie** (0 resultados de 女性/男性 en 265 páginas). Tampoco se ha encontrado en prensa. Por la regla §6 (no inventar), es un dato no comprobado | Decisión de Christian: aceptar el riesgo o regrabar con forma neutra («en la torre», «la jefa de cabina» → «el jefe de cabina»…). Ver detalle |
| 12 | Aviación | «El Dash ocho lleva cuarenta y un segundos parado en la pista» (justo después de 17:47:12) | ⚠ A las 17:47:12 lleva **26 s**; los 41 s son hasta el choque (17:46:46 → 17:47:27) | Rótulo «41 s parado hasta el choque», o regrabar «Cuando llegue el Airbus, llevará 41 segundos parado» |
| 13 | Aviación | «iluminado por sus propias luces» | ⚠ El borrador dice «灯火に照らし出された» (iluminado por luces), **sin decir de quién** | Riesgo bajo: se puede dejar. Si se regraba algo del bloque: «iluminado de golpe por las luces» |
| 14 | Aviación | «El izquierdo se para» | ⚠ El borrador no lo afirma: dice que los pilotos **no pudieron ver el estado de los motores** y que del derecho «no se sabe cuándo se paró». El LPSOV izquierdo apareció cerrado (indicio, no afirmación) | Regrabar «El izquierdo, no se sabe; el derecho sigue en marcha…» o dejar (riesgo bajo) |
| 15 | Archivos | «Seis semanas después, los expertos dicen que son falsas» | ❓ Ninguna fuente da «seis semanas». Cronología: Berlín 10/07, en Londres desde julio, Clermont-Ganneau 21/08, Ginsburg 27/08 | R/C: cortar «Seis semanas después,» no es posible; rótulo «AGOSTO DE 1883» |
| 16 | Explica | «Google Maps… lo llevas en el móvil… para mirar el mundo entero, engaña» | ⚠ Desde agosto de 2018, **Google Maps en ordenador** muestra un globo al alejarse. En el móvil sigue siendo plano según las fuentes de 2018 (estado actual ❓) | TEXTO: «En el móvil, Google Maps y OpenStreetMap usan…» |
| 17 | Explica | «¿por qué vamos tan al norte?… de Madrid a Tokio, la línea sube hasta el círculo polar» | ⚠ Correcto como geometría, pero **el Madrid-Tokio real no sobrevuela Rusia desde 2022**: Iberia va por el sur a la ida y por el norte (polar) a la vuelta | TEXTO o rótulo: «El vuelo real se desvía: desde 2022 las aerolíneas europeas no sobrevuelan Rusia» |

---

## 1 · Jager Aviación · Haneda JAL 516 / JA722A (2/01/2024)

**Audio: GRABADO entero** (`AUDIO/tiempos_voz.json`: 115 de 115 filas de `bloques_voz.json` con tiempos; voz Pepe García). Todo cambio de texto = **regrabar**; si no, rótulo o corte.

**Fuentes primarias (en el repo, `JTSB/`):** borrador de hechos 事実調査に関する報告書（案）, 17/12/2026 (`20261217-an01-honbun.pdf`, 265 pp.; citado por número de página impresa); resumen de 4 pp. (`20261217-gaiyouban.pdf`); aviso de la audiencia pública (`202612_ikenaircraft.pdf`). Web: <https://jtsb.mlit.go.jp/ikenair.html>. He leído el texto con `pdftotext` y la tabla 2-15-1 (p. 109) como imagen.

### H00 · Gancho
| Fila | Afirmación | Veredicto |
|---|---|---|
| 1-2 | Se para; fuego por las ventanillas | ✅ p. 86; fotos de pasajeros, figs. 2-15-4/5/6 |
| 3 | 379 personas, 42 niños, 8 bebés en brazos | ✅ p. 2: «客室乗務員９名及び乗客３６７名（うち、子供４２名、幼児８名）»; nota *5: 幼児 = ≤2 años en el regazo |
| 4-5 | 8 puertas; 5 no se pueden abrir | ✅ p. 131: se usaron L1, R1 y L4 (3 de 8) |
| 6 | Sin megafonía ni interfono; atrás no pueden hablar con los pilotos | ✅ p. 133: «いずれのシステムも作動していなかった» (PA, EVAC CMD); interfono no funcionaba (p. 134) |
| 7 | Unos 10 minutos después no quedaba nadie | ✅ Resumen p. 3: «機体停止から約１０分後に脱出完了» |
| 9 | Borrador publicado «hace solo dos semanas» | ✅ 17/12/2026; el vídeo sale el 01/01/2027 (15 días) |

### H01 · Contexto
| Fila | Afirmación | Veredicto |
|---|---|---|
| 13 | Casi las 18:00, de noche | ✅ colisión 17:47:27 (p. 3); vuelo nocturno según el borrador |
| 14 | Terremoto de Noto el día anterior; costa oeste | ✅ p. 2 (震災支援物資輸送, 01/01/2024) |
| 15 | Dash 8 de Guardacostas, turbohélice, 6 tripulantes | ✅ Resumen p. 1: DHC-8-315, «機長ほか乗組員５名計６名» |
| 16 | Ayuda a Niigata | ✅ p. 2 y resumen p. 3 |
| 17-18 | Avería del generador auxiliar; 40 min de retraso; salida de 16:45 a 17:25 | ✅ pp. 75-76 («ＡＰＵ ＧＥＮの不具合…１６時４５分から１７時２５分に変更»); resumen p. 3 «４０分遅れて» |
| 19-20 | A350 desde Sapporo; 367 pasajeros + 12 tripulantes | ✅ p. 2 (New Chitose); resumen: «機長ほか乗組員１１名及び乗客３６７名» |
| 21 | 3 pilotos: comandante instructor, copiloto en formación que vuela (PF), piloto de seguridad | ✅ p. 2 |
| 22 | «una controladora lleva cinco aviones» | ✅ 5 aviones (p. 92: «担当していた５機»). ❓ **sexo no consta** (ver resumen, #11) |
| 23-24 | Plan: aterriza el Airbus y despega el Dash 8 desde C5 | ✅ p. 92; resumen p. 3 ② |

### H02a / H02b · Cronología hasta el choque
| Fila | Afirmación | Veredicto |
|---|---|---|
| 27 | 17:44:56, autorización de aterrizaje en la 34R | ✅ p. 3 |
| 28 | 14 s después, primera llamada del Dash 8 | ✅ 17:45:10 (p. 3) |
| 29-30 | 17:45:14: «Buenas noches. Número uno. Ruede hasta el punto de espera de C5» | ✅ p. 3: «JA722A, Tokyo Tower, good evening, No.1, taxi to holding point C5.» |
| 32 | 4 s después el copiloto colaciona bien | ✅ 17:45:18, «To holding point C5, JA722A, No.1, thank you.»; colaciona el 副操縦員Ａ (p. 97) |
| 34-35 | Los dos pilotos la tomaron por autorización de entrar en pista; es uno de los 3 hechos «reconocidos» | ✅ 2.12.3.1 (p. 97): «機長Ａ及び副操縦員Ａは…誤認したものと認められる»; resumen p. 3 (3 認定) |
| 36-37 | El comandante declaró «line up and wait» y «cleared for take-off»; no constan ni en CVR ni en ATC | ✅ pp. 78-80 y p. 97 |
| 38-39 | 17:46:13 rebasa el punto de espera; Airbus a 2,5 NM y ~800 ft | ✅ p. 3 y p. 79 («約２.５nm、気圧高度約８００ft») |
| 40-42 | 7 s después, la pista en amarillo; sin alarma sonora; funcionaba; 68 s | ✅ 17:46:20-17:47:28 (pp. 178-181) = 68 s |
| 43-44 | La controladora no lo ve; había mirado antes para contestar a otro controlador; vio el giro hacia C5 y no lo siguió | ✅ pp. 94-98 |
| 45 | 107 avisos en un día de septiembre de 2024 | ✅ p. 180: 23/09/2024, «延べ１０７回» |
| 46 | 17:46:46 «se detiene justo en el centro de la pista» | ⚠ Es **sobre el eje** (中心線上), a 560 m del umbral. «En el centro» puede entenderse «a mitad de pista». Sin cambio de audio; en pantalla, «SOBRE EL EJE» |
| 48 | Los tres pilotos del Airbus miran y no ven nada | ✅ p. 86 |
| 49-50 | La anticolisión se confunde con las luces de eje; prueba con un avión del mismo tipo: «fundida» | ✅ p. 190: «滑走路中心線灯の光に溶け込んでいるように見え» (Chubu, 26-27/03/2025, «同型式機») |
| 51 | Lámpara de otro Dash 8, con menos uso: 9,7 cd frente a 400 cd | ✅ p. 188; resumen p. 4 |
| 52-55 | 17:47:12, controlador de Terminal (DF) por línea interna: «¿JAL516 qué pasa?»; nadie contesta; en la torre no entienden la pregunta | ✅ p. 94: «ＪＡＬ５１６（Ｂ機）どうなってますか？»; «問合せの意図が分からなかった» |
| 56 | «Lleva 41 s parado» | ⚠ ver resumen #12 |

### H03 · El choque
| Fila | Afirmación | Veredicto |
|---|---|---|
| 58-59 | Toca a las 17:47:27; 1 s después choca, a ~220 km/h | ❌ hora: toma **~17:47:26**, choque 17:47:27 (p. 3). ✅ velocidad: ~120 kt = 222 km/h (p. 86) |
| 60 | Vieron aparecer un avión pequeño «iluminado por sus propias luces» | ⚠ p. 86: «灯火に照らし出された小型の機体» (iluminado por luces, sin decir cuáles) |
| 61 | 5 de 6 muertos; el comandante sale por la escotilla superior con quemaduras | ✅ p. 80 («操縦室上部にある非常脱出口のハッチ»); p. 105 (熱傷) |
| 62 | «Sigue rodando casi kilómetro y medio más» | ❌ **~1.740 m** desde el punto de colisión (p. 104) |
| 63 | Se para a las 17:48:14 | ✅ p. 86 |

### H04a / H04b · Evacuación
| Fila | Afirmación | Veredicto |
|---|---|---|
| 68 | Cabina sin luz; «las pantallas no responden» | ✅ oscuridad (p. 132). ⚠ Algunas pantallas **sí se veían**; lo que no respondía era el ECAM («ＥＣＡＭを操作しても反応がなく»). Sin cambio; rótulo opcional «ECAM sin respuesta» |
| 69 | Lista en papel con linterna | ✅ p. 133 |
| 70-71 | Intenta apagar los dos motores; el izquierdo se para; el derecho no; no se sabe cuándo se detuvo | ✅ derecho (p. 113 y tabla 2-15-1: «右エンジン停止せず»). ⚠ **izquierdo: no consta** (resumen #14) |
| 72-73 | Humo blanco irritante desde el suelo, delante de las puertas del medio, desde que se para | ✅ p. 111: «Ｌ３ドア前方エリア…床下から刺激臭を伴う白煙», «機体停止直後から». ⚠ «delante de las puertas del medio» = delante de L3 |
| 74 | Resina de la fibra de carbono y líquido hidráulico | ✅ pp. 242-244 (resumen en `HECHOS_JTSB.md`, D) |
| 75-77 | PA, EVAC CMD e interfono, ninguno funcionaba; 9 TCP para 8 puertas | ✅ p. 133 (nota *55 sobre EVAC CMD); 9 TCP (p. 2) |
| 78-79 | Dos TCP van a la cabina; la puerta estaba arrancada; «¡Evacuación!» | ✅ p. 134: la TCP de L1 ve que la puerta de cabina «外れていた» y va con la sobrecargo; el comandante grita «緊急脱出、緊急脱出» |
| 82-84 | L2/R2 cerradas por el fuego de motores; L3-R4 por el incendio y las chispas | ✅ pp. 135-141 |
| 85-86 | 3:16 → L1, luego R1; normalmente ~2 min | ✅ p. 131 y p. 134 («おおむね２分», nota *57) |
| 87 | Toboganes casi planos por el morro hundido | ✅ p. 136 |
| 88-90 | ~340 por L1/R1; la mayoría con calma; compartimentos cerrados por la tripulación | ✅ p. 131 («約３４０名»), p. 134, p. 149 |
| 91-94 | Atrás no saben; megáfonos insuficientes; agachados esperando; extranjeros que no entienden | ✅ pp. 146-150; pruebas del megáfono pp. 194-200 |
| 95-97 | ~6 min: la sobrecargo va atrás con megáfono y linterna; ~140 pasajeros | ✅ p. 136; tabla 2-15-1: 17:54:30 (6:16), «後方の乗客(約140名)脱出開始» |
| 98-100 | 7:30: L4 la abre la TCP por decisión propia; los bomberos habían bajado el fuego | ✅ p. 141-143 («自らの判断によりＬ４ドアを開放することを決心»); tabla: 17:55:45 |
| 101-103 | Tobogán empinado; el único herido grave (costilla); ~30 personas | ✅ p. 105; p. 151 («約３０名») |
| 104-105 | 10:16: el comandante sale el último, por L4, tras ver fuego en el suelo junto a L3 | ✅ p. 112 y tabla (17:58:30) |
| 106 | 379 fuera; 1 grave y 4 leves | ✅ resumen p. 1 |
| (varias) | «la sobrecargo jefe», «la tripulante», «ella» | ❓ el borrador no da el sexo (先任客室乗務員, Ｌ４担当客室乗務員) |

### H05 · Fuera del avión
| Fila | Afirmación | Veredicto |
|---|---|---|
| 108 | Agua entre 4 y 5 min tras la orden | ✅ resumen p. 3 «出動指令から4～5分»; 4:38 y 4:50 (pp. 120-121) |
| 109 | Por el oeste, ya más de 100 pasajeros fuera | ✅ p. 150: «既に１００名以上の乗客が機外に出ており» |
| 110 | Fuego en cabina pasadas las 18:00; techo a las 18:10; cola ~50 min | ✅ p. 112 (18:02), pp. 112-113 |
| 112 | Punto de reunión a los ~35 min | ✅ p. 153: «約３５分後の１８時２２分頃» |
| 113 | Grupo de 18 por la puerta de atrás, guiado por 2 empleados de la aerolínea que iban de pasajeros | ✅ p. 151: «グループ社員２名», 地上係員 que viajaban por motivos privados |
| 114 | Confirmación a las 20:45, 3 h después | ✅ p. 155 |

### H06 / H07 · Cierre
| Fila | Afirmación | Veredicto |
|---|---|---|
| 115-116 | No busca culpables; el informe final tras la audiencia del 20 de enero | ✅ resumen p. 1; aviso: 令和９年１月２０日 |
| 117-118 | Abril de 2026: aviso a la autoridad sobre los megáfonos; ese mismo día, petición a las aerolíneas | ✅ p. 198 y resumen p. 2 (17/04/2026) |
| 119 | 8 puertas, 3 abiertas, una por decisión de una tripulante | ✅ (❓ sexo) |
| 120 | «379 personas que salieron sin poder escuchar a nadie» | ⚠ licencia retórica: la tripulación daba órdenes a gritos y la mayoría las siguió (p. 149). Alternativa si se regraba: «…sin megafonía ni interfono» |

---

## 2 · Archivos Sagrados · manuscritos de Shapira

**Audio: GRABADO** (v3, «el resto es la locución ya grabada»). Las 3 frases nuevas (gancho, cierre del gancho, suscripción) estaban pendientes; la del gancho ya está en `SUBTITULOS_es.srt`. Todas las frases marcadas abajo están en el `.srt` vigente salvo que se diga «cortada».

**Fuentes:** F1 Wikipedia «Shapira Scroll» (texto fuente leído vía `action=raw`) <https://en.wikipedia.org/wiki/Shapira_Scroll> · F2 «Moses Wilhelm Shapira» <https://en.wikipedia.org/wiki/Moses_Wilhelm_Shapira> · F10 «Mesha Stele» <https://en.wikipedia.org/wiki/Mesha_Stele> · F11 «Dead Sea Scrolls» <https://en.wikipedia.org/wiki/Dead_Sea_Scrolls> · BAR, «Image Details» de las páginas de Berlín <https://library.biblicalarchaeology.org/?p=123050> · nota de prensa de Potsdam (PDF) <https://www.juedischetheologie-unipotsdam.de/fileadmin/projects/juedische-theologie/images/derscho/Pressemitteilung_bearbeitet_Dershowitz_16.3.21dt-en.pdf> (vista en el buscador, no descargada) · Lemaire 1997, BAR 23/3 <https://www.baslibrary.org/biblical-archaeology-review/23/3/13> (citado por F1). Las fuentes primarias de 1883 (PEF Quarterly, Athenaeum) se han leído en las citas literales de F1.

### Gancho
| Afirmación | Veredicto | Acción |
|---|---|---|
| (nueva) «Estas tiras podrían ser las últimas palabras de Moisés» | ⚠ Dershowitz habla de un «discurso de despedida» (*valediction*) y de un libro «protobíblico», no de palabras de Moisés como persona histórica. Alternativa: «Estas tiras podrían ser la versión más antigua de la despedida de Moisés» | si ya está grabada, REGRABAR o aceptar como hipótesis marcada con «podrían» |
| Londres, verano de 1883; colas en el British Museum | ✅ F2: «The exhibition was attended by thousands» | — |
| Dos tiras expuestas; huelen a asfalto | ✅ F1: «exhibit two of the 15 strips»; «a faint odor of funeral spices or asphalt» | — |
| Pide un millón de libras | ✅ F1, F2 | — |
| «Seis semanas después, los expertos dicen que son falsas» | ❓ ninguna fuente da «seis semanas». Veredictos: Berlín 10/07; Clermont-Ganneau 21/08; Ginsburg 27/08 (F1) | rótulo «AGOSTO DE 1883» |
| «Y las tiras… desaparecen» | ⚠ comprimido: siguen localizadas hasta 1889 (F1). Se aclara después | — |
| 138 años después, en 2021, un profesor de Potsdam | ✅ 1883 + 138 = 2021; F3 | — |

### El vendedor y la estela de Mesha
| Afirmación | Veredicto |
|---|---|
| Nace en 1830 en el Imperio ruso, familia judía; 1856 a Tierra Santa; se convierte y añade Wilhelm | ✅ F2 (Kamenets-Podolski). Cortado en v3 |
| Agosto de 1868, Dibón, misionero anglicano Frederick Klein | ✅ F10 (alsaciano, anglicano). Cortado en v3 |
| Estela de Mesha, ~2.850 años | ✅ F10: «c. 840 BCE» → 2.866 años |
| Clermont-Ganneau, «arqueólogo del consulado francés», consigue un calco | ✅ F10 (lo hace Yacoub Caravacca por encargo suyo) |
| Al año siguiente la calientan, agua fría, la rompen | ✅ F10 (noviembre de 1869, Bani Hamida) |
| Clermont-Ganneau recupera los trozos; reconstruye con el calco; Louvre | ✅ F10 (613 de unas 1.000 letras en los trozos). Cortado en v3 |
| 1873: Berlín compra 1.700 piezas «moabitas» por 22.000 táleros | ✅ F2: «Berlin's Altes Museum bought 1700 artifacts for the cost of 22,000 thalers in 1873» |
| Clermont-Ganneau publica que son falsas; señala a Salim al-Kari | ✅ F2 (en *The Athenaeum*) |
| «un artesano de Jerusalén, Salim al-Kari» | ⚠ F2: «a Christian Arab painter and dragoman», el que hizo el calco de la estela y luego socio de Shapira. Rótulo posible: «SALIM AL-KARI · PINTOR Y GUÍA» |
| Shapira dice que él también fue engañado | ✅ F2: «placed the entire blame on Salim al-Kari… an innocent victim» |

### Prueba 1 · El hallazgo
| Afirmación | Veredicto | Acción |
|---|---|---|
| «Diez años después» (1873 → 1883) | ✅. Nota: Shapira ya enseñó copias en 1878 (Schlottmann las rechazó; F1). No es falso, pero el caso no empezó en 1883 | — |
| 15 tiras plegadas, capa negra pegajosa; ~9 × 18 cm | ✅ F1: «about 3.5 inches by 7 inches», «folded, not rolled», «dark glutinous matter» | — |
| Asfalto o especias de embalsamar | ✅ F1 | — |
| «Y al limpiarlas sueltan una ceniza gris» | ⚠ F1: «some had a layer of grey ash, which Shapira said had been applied to absorb the oil» | CORTAR |
| Wadi Mujib = Arnón | ✅ F1 | — |
| «A un profesor alemán le escribe que fue en julio de 1878» | ❌ La carta a Strack: «In July 1878 I met several Bedouins… **Several years ago** some Arabs… discovered…». Julio de 1878 es cuándo se enteró | REGRABAR o CORTAR |
| A la PEF, hallazgo hacia 1865 y compra en el 78 | ✅ F1: «About the year 1865…»; se enteró «in the middle of July 1878» | — |
| A otro le habla de una momia | ✅ F1 (Conder; también Guthe) | — |
| «Versiones distintas» | ✅ F1: «several different accounts… inconsistencies». Las contradicciones reales: a Guthe, que un tal Selim dejó una tira en su tienda; a Conder, una momia | Texto alternativo si se regraba: «A unos les cuenta que unos beduinos le hablaron en 1878 de un hallazgo antiguo. A otro, que un tal Selim dejó una tira en su tienda. A otro, que junto al rollo había una momia.» |

### Prueba 2 · El texto
| Afirmación | Veredicto | Acción |
|---|---|---|
| Deuteronomio: quinto libro, último de la Torá; Moisés repite la ley antes de morir | ✅ | — |
| Letras parecidas a las de la estela de Mesha | ✅ F1: «more closely resembles that of inscriptions like the Mesha Stele» | — |
| Lemaire (1997): no coinciden exactamente con ninguna escritura conocida | ✅ F1, cita de BAR 23/3: «the letter shapes do not correspond exactly to any known ancient West Semitic script» | — |
| «Moisés habla en primera persona» | ❌ F1: «renders [the ten commandments] consistently in the first-person, from the standpoint of the deity» | REGRABAR o CORTAR |
| No hay leyes, salvo los Diez Mandamientos | ✅ F1 | — |
| «Un mandamiento que no está en ninguna Biblia» | ❌ Levítico 19,17 | REGRABAR (o rótulo) |
| Traducción «No odiarás a tu hermano en tu corazón: yo soy Dios, tu Dios» | ✅ F1: «You shall not hate your brother in your heart: I am God, your god» | — |

### Prueba 3 · 1883
| Afirmación | Veredicto |
|---|---|
| Berlín, 10/07/1883, ~90 min, unánime | ✅ F1 (comité convocado por Lepsius en la Biblioteca Real) |
| Museo Británico: 2 de 15 tiras; colas | ✅ F1, F2 |
| Examen encargado a Christian David Ginsburg | ✅ F1 |
| Clermont-Ganneau ve las tiras el 18/08; las declara falsas el 21/08 | ✅ F1 (llega el 15) |
| Su teoría: márgenes de rollos de la Torá que Shapira había vendido al museo | ✅ F2. Matiz: F1 atribuye primero la idea de los rollos yemeníes a **Ginsburg**, y Clermont-Ganneau «later made the same assessment» |
| Ginsburg, 27/08: falsificación | ✅ F1 |
| «Antes de dar su veredicto, Ginsburg copia y publica el texto» | ⚠ F1: publicó transcripciones y facsímiles «over the following weeks» (y sus informes finales, en septiembre). Que todo saliera antes del 27/08 no está comprobado. Rótulo no necesario; si se regraba: «Mientras lo estudia, Ginsburg copia y publica el texto» |
| La teoría de los márgenes no se comprobó hasta 2022; márgenes demasiado cortos | ✅ F2, citando a M. Hamilton, *The Qumran Chronicle* 32 (2024) |

### La caída
| Afirmación | Veredicto |
|---|---|
| *Punch*, estereotipos antisemitas, septiembre de 1883 | ✅ F2 (cartoon «Mr. Sharp-Eye-Ra») |
| Deja Londres y las tiras | ⚠ deja Londres ✅ (F2). Sobre las tiras, F1: su viuda tenía al menos una parte en 1884. No es falso, pero no es exacto |
| 9/03/1884, hotel de Rotterdam; «las fuentes lo describen como un suicidio» | ✅ F1, F2 (Hotel Willemsbrug) |
| Zona de pobres de un cementerio de la ciudad | ✅ F2 (Crooswijk) |
| Mujer y dos hijas en Jerusalén; una firmará como Myriam Harry | ✅ F2 |
| Subasta de 1885 por unas 10 libras | ✅ F1 (Sotheby's, Quaritch, 10 £ 5 s); F2 «10 guineas» (10 £ 10 s). «Unas diez libras» cubre las dos |

### Prueba 4 · Qumrán
| Afirmación | Veredicto | Acción |
|---|---|---|
| 63 años después (1884 → 1947); beduinos, cueva, rollos bíblicos | ✅ F2 | — |
| «El mayor hallazgo bíblico del siglo XX» | ⚠ valoración, no dato. Aceptable | — |
| Unos 200 textos bíblicos | ⚠ F11: 235 en el cuerpo; «c. 200» y «some 215 … from Qumran» en las citas. Cortado en v3 | — |
| **Deuteronomio: 33 copias; solo los Salmos tienen más** | ⚠ F11 da Salmos 39 / Deuteronomio 33 para **todos** los manuscritos del mar Muerto (Qumrán y otros yacimientos). Otros recuentos dan unas **30** de Deuteronomio (y 34-36 de Salmos). **El orden (Salmos 1.º, Deuteronomio 2.º) se mantiene en todos los recuentos** ✅ | rótulo «SEGÚN EL RECUENTO, ENTRE 30 Y 33» o dejar «treinta y tres» con la fuente en la descripción |
| Copias en cuero guardadas en cuevas junto al mar Muerto | ✅ |  — |
| El parecido llevó a pedir la revisión | ✅ F2 |  — |
| Mansoor, años cincuenta | ✅ F1: 1956 (cortado en v3) | — |
| Allegro, 1965, libro entero; investigador de Qumrán | ✅ F1, F2: *The Shapira Affair* (Doubleday, 1965). Allegro estaba en el equipo internacional de los rollos | — |
| Guil, 2017, «El rollo de Shapira fue un auténtico manuscrito del mar Muerto» | ✅ F1: *PEQ* 149 (1): 6-27 | — |

### Prueba 5 · Dershowitz, 2021
| Afirmación | Veredicto |
|---|---|
| 2021, Biblioteca Estatal de Berlín; inventario de los manuscritos hebreos de Shapira | ✅ BAR, «Image Details»: «Handwritten Inventory of the Hebrew Manuscripts Collected by Shapira», Berlin State Library |
| Tres páginas de su transcripción preliminar, con correcciones | ✅ BAR (ibid.): «three pages of Shapira's preliminary transcription», con notas y correcciones |
| Profesor de Biblia hebrea en Potsdam | ✅ nota de prensa de Potsdam (18/03/2021; School of Jewish Theology) |
| «Un falsificador sabe lo que ha escrito… intenta entender un texto que no es suyo» | ✅ como postura de Dershowitz (Potsdam: el material sugiere que no las falsificó quien las encontró). ❓ el detalle «se equivoca leyendo y luego lo corrige» no se ha podido leer en el original (degruyter.com no resuelve) |
| Rasgos de un Deuteronomio anterior a la Biblia | ✅ como postura: título del libro, *A Proto-Biblical Book* |
| Revista académica alemana + libro «La despedida de Moisés» | ✅ *ZAW* 133 (1), 2021, pp. 1-22 (De Gruyter, Berlín); Mohr Siebeck, Tubinga, 2021 |

### Contraprueba
| Afirmación | Veredicto |
|---|---|
| Hendel y Richelle, mismo año, «The Shapira Scrolls: The Case for Forgery», BAR | ✅ BAR 47/4 (invierno de 2021), debate con Tabor (F1) |
| Tres argumentos (forma de las letras, ligaduras como la cerámica de 1873, errores de ortografía y gramática) | Cortados en v3. Comprobación parcial: el preprint (visto en el buscador) usa las ligaduras paralelas a la «Moabitica» como «mark of forgery» ✅; F1 recoge las faltas y la gramática como argumento central ✅; la «inclinación» ❓ |
| Rollston también sostiene la falsificación | ✅ F1 (blog «Déjà Vu All Over Again», 2021) |

### La prueba que falta
| Afirmación | Veredicto |
|---|---|
| 1885, las compra Bernard Quaritch | ✅ F1 |
| 1887, anunciadas por 25 £ | ✅ F1 |
| 1889, un médico las muestra en una conferencia en Inglaterra | ✅ F1: Dr. Philip Brookes Mason, Burton-on-Trent, 8/03/1889 |
| Se dijo que ardieron; hoy se sabe que no | ✅ F2: «it is now known that the strips were not destroyed by fire in 1899»; F1: la hipótesis de Crown (1970) se basa en una mala lectura |
| Sin tiras no hay carbono 14 | ✅ F1 |

---

## 3 · Jager Explica · por qué los aviones no van en línea recta

**Audio: NO grabado** (`AUDIO/bloques.json` vigente). Todo se arregla cambiando el texto.

**Método.** He repetido los cálculos por mi cuenta: pyproj (WGS84), shapely y Natural Earth 1:50 m (el mismo archivo que `calculos.py`), y coordenadas de aeropuerto (MAD 40,4936 / −3,5668; NRT 35,7647 / 140,386). Para la loxodrómica: fórmula sobre el elipsoide (latitud isométrica + arco de meridiano) y, aparte, todo sobre la esfera de radio medio, como control. Historia: Snyder, J. P. (1987), *Map Projections: A Working Manual*, USGS PP 1395, <https://pubs.usgs.gov/pp/1395/report.pdf> (descargado y leído con `pdftotext`); Wikipedia: «Mercator 1569 world map», «Gall–Peters projection», «Gnomonic projection», «Web Mercator projection».

### ❌ Cifras de las rutas: hay que rehacerlas
`calculos.py` mide la geodésica sobre **WGS84** (`Geod(ellps='WGS84')`) y la loxodrómica sobre **una esfera** (`R=6371.0088`). Al restarlas se mezcla la diferencia entre modelos con la diferencia entre rutas. Resultados (km):

| Ruta | Geodésica WGS84 | Loxodrómica en el guion (esfera) | Diferencia en el guion | **Loxodrómica WGS84** | **Diferencia coherente** | Control (todo en esfera) |
|---|---|---|---|---|---|---|
| Madrid-Tokio | 10.794 ✅ | 12.595 | +1.801 (16,7 %) | **12.624** | **+1.831 (17,0 %)** | +1.824 |
| Madrid-Nueva York | 5.775 | 5.931 | +155 (2,7 %) | **5.946** | **+170 (3,0 %)** | +170 |
| Madrid-Los Ángeles | 9.406 | 10.183 | +777 | **10.207** | **+801 (8,5 %)** | +798 |
| Madrid-Buenos Aires | 10.062 | 10.100 | +38 | **10.075** | **+13 (0,1 %)** | +13 |
| Madrid-Tenerife | 1.771 | 1.773 | +2 | 1.773 | +1-2 | +1 |

**Texto alternativo:** «Su “recta” sería unos 1.830 kilómetros más larga» · «Pero mide 12.624 kilómetros. Son 1.830 kilómetros de más. Un 17 %» · «Madrid-Nueva York: 170 kilómetros más. Un 3 %» · «Madrid-Los Ángeles: 800 kilómetros más» · «Madrid-Buenos Aires. Solo 13 kilómetros de diferencia» · Tenerife: «uno o dos kilómetros». Las cifras redondas («unos 1.800», «unos 1.830») protegen frente a la elección del punto exacto. **Hay que corregir también `calculos.py`** (loxodrómica elipsoidal) y los gráficos y rótulos que lleven 1.801 / 12.595 / 155 / 777 / 38, incluida la miniatura si usa la cifra.

### Resto de afirmaciones
| Afirmación | Veredicto |
|---|---|
| Madrid-Tokio por la línea más corta: 10.794 km | ✅ cálculo propio |
| Sale hacia el noreste | ✅ rumbo inicial 28,7° |
| Pasa a 5 km de Estocolmo | ✅ 5,3 km del centro (59,329 N; 18,069 E) |
| Sube hasta 68,6° N | ✅ 68,61° N, a 5.103 km de Madrid |
| Atraviesa Rusia, «roza China», llega a Japón | ✅ la geodésica entra y sale de China varias veces junto al Amur (p. ej., 53,1° N; 125,3° E) |
| La «recta» del mapa es la de rumbo fijo, casi exactamente al este | ✅ rumbo 92,4° |
| Hilo tenso = círculo máximo; meridiano y ecuador no se curvan en Mercator | ✅ (en la esfera; el guion aclara después lo del achatamiento) |
| El mapa «hace más de 450 años» | ✅ 1569 → 457 años |
| Antípoda de Madrid en Nueva Zelanda | ✅ (−40,42; 176,30), isla Norte |
| Groenlandia unos 2,2 M km² | ✅ 2.171.354 km² (Natural Earth, geodésico) |
| África unos 30 M km²; unas 14 veces | ✅ 29,9 M; ×13,8 |
| En Mercator Groenlandia ocupa «incluso más que toda África» | ✅ cálculo propio en Mercator: Groenlandia ×1,06 África (es justo; si cambia la fuente de contornos puede salir «más o menos igual». Alternativa más segura: «tanto como toda África») |
| EE. UU. + China + India caben en África y sobran unas 15 Españas | ✅ 21,98 M km²; resto 7,9 M = 15,6 Españas |
| Rusia en Mercator ×2,5 África; en realidad algo más de la mitad | ✅ ×2,47 y 0,57 |
| España en Mercator ×1,72 | ✅ (sec² 40,4° = 1,72) |
| Google Maps y OpenStreetMap usan una versión de Mercator, cortada a 85° | ✅ Web Mercator, 85,051° (Wikipedia «Web Mercator projection»). ⚠ en ordenador, Google Maps muestra un globo al alejarse desde agosto de 2018 (Engadget, <https://www.engadget.com/2018/08/03/google-maps-globe-mode/>; TechCrunch) |
| Mercator 1569, mapa enorme, «21 hojas», ~1,3 × 2 m | ✅ año, tamaño y título (Snyder p. 38: «21 sections totaling about 1.3 by 2 m»). ⚠ hojas: Wikipedia dice **18** (33 × 40 cm cada una; 202 × 124 cm) |
| Título: «para uso de navegantes» | ✅ «…ad Usum Navigantium…» |
| En Mercator, el rumbo fijo sale recto | ✅ Snyder: «Loxodromes (rhumb lines) are straight lines» |
| USGS: la loxodrómica «suele ser más larga» que el círculo máximo | ✅ Snyder: «is usually longer than the great circle path» |
| Mercator escribió en el mapa que aumentó los grados de latitud hacia cada polo | ✅ Snyder, cita de la cartela: «we have somewhat increased the degrees of latitude toward each pole» |
| «Mercator calculó cuánto estirar en cada latitud» | ⚠ Snyder: «probably determined the spacing graphically»; la tabla matemática es de Edward Wright (1599). Alternativa: «Mercator ajustó cuánto estirar en cada latitud. Las cuentas exactas las publicó treinta años después Edward Wright» |
| Factor de área: 1,7 en Madrid; más de 10 en Groenlandia | ✅ 1,72 y 10,47 (a 72° N) |
| Tissot, francés, siglo XIX | ✅ Snyder p. 20 (1859 y 1881) |
| Círculos de 500 km: 1,31 en Madrid; más de 3 en Groenlandia; casi 6 cerca del polo | ✅ sec φ: 1,31 (40,4°), 3,24 (72°), 5,76 (80°). ⚠ la indicatriz de Tissot es infinitesimal; los 500 km son nuestra visualización (correcto si no se dice que Tissot usara 500 km) |
| Los polos están en el infinito | ✅ Snyder |
| Rumbo fijo = más corta solo por el ecuador o de norte a sur | ✅ |
| Explicación de Buenos Aires («cruza el ecuador, donde el mapa casi no estira») | ⚠ simplificación aceptable. Con la cifra corregida (13 km) el ejemplo sale aún más claro |
| Mercator conserva ángulos y formas pequeñas | ✅ Snyder (conforme) |
| Peters, alemán, 1967, como una revolución | ✅ Snyder p. 76 («Arno Peters of Germany in 1967… presented as revolutionary»). ⚠ Wikipedia: ideada en 1967, **presentada en 1973** |
| Casi igual a mapas de 1855 y 1910 | ✅ Snyder: Gall (1855) y Behrmann (1910). Wikipedia: la de Peters es en la práctica **idéntica** a la de Gall |
| Gnomónica: todas las rutas más cortas son rectas | ✅ Snyder; Wikipedia «Gnomonic projection» |
| Se atribuye a Tales, mapas de estrellas, más de 2.500 años | ✅ Snyder p. 164: «used by Thales (636?-546? B.C.) of Miletus for star maps»; Wikipedia: «speculatively attributed». «Se atribuye» y «habría usado» es la forma correcta |
| No puede enseñar ni medio mundo | ✅ Snyder: no muestra un hemisferio entero |
| Del centro al ecuador, unos 21 km más que al polo | ✅ WGS84: 6.378,137 − 6.356,752 = 21,4 km |
| «Nuestros cálculos usan la forma real de la Tierra: la misma que usan los mapas web» | ❌ (1) la loxodrómica se calculó sobre una esfera (ver arriba); (2) Web Mercator **toma coordenadas WGS84 pero proyecta con fórmulas de esfera** (Wikipedia: «uses the spherical formulas»; EPSG: «spherical development of ellipsoidal coordinates»). Alternativa, tras corregir el cálculo: «Por eso nuestros cálculos usan la forma real de la Tierra, la del GPS» |
| «Ojo: esto es geometría… los vuelos reales se desvían por otros motivos» | ✅ correcto y necesario. Contexto comprobado: desde febrero de 2022 las aerolíneas de la UE no pueden usar el espacio aéreo ruso; Finnair calcula 2-4 h más a Japón y Corea (<https://www.finnair.com/es-en/bluewings/world-of-finnair/avoiding-russian-airspace--from-a-shortcut-to-a-detour-2553690>). Iberia (Madrid-Tokio desde 2023-2024) va **por el sur a la ida y por el norte a la vuelta**, por el cierre del espacio aéreo ruso (nota de Iberia del 18/12/2023 vista en el buscador; grupo.iberia.com no resuelve desde aquí) |
| Gancho «¿por qué vamos tan al norte?» | ⚠ Quien vuele hoy Madrid→Tokio con Iberia no irá por el norte. El gancho es genérico (FICHA), pero conviene un rótulo de 2-3 s en «Los vuelos reales se desvían»: «DESDE 2022, LAS AEROLÍNEAS EUROPEAS NO SOBREVUELAN RUSIA». Es geografía política, no aviación técnica: no rompe la separación de canales |

---

## Qué ha quedado sin comprobar (❓)
- Aviación: sexo de la controladora de la torre, de la sobrecargo jefe y de la TCP de L4 (el borrador no lo dice; búsqueda en prensa japonesa e inglesa sin resultado).
- Archivos: «seis semanas»; el detalle «Shapira se equivoca leyendo y luego lo corrige» en el artículo de *ZAW* (degruyter.com y dershowitz.net no resuelven); el argumento de la «inclinación» de las letras en Hendel y Richelle (preprint en dial.uclouvain.be, no resuelve).
- Explica: si la app móvil de Google Maps muestra hoy globo o Mercator al alejarse (las fuentes son de 2018).

## Archivos y cálculos de esta revisión
- Texto extraído del borrador de la JTSB: hecho en el entorno temporal de la sesión (no se sube; se regenera con `pdftotext -layout JTSB/20261217-an01-honbun.pdf`).
- Cálculos de Explica: pyproj 3 + shapely, Natural Earth 50 m; loxodrómica elipsoidal con latitud isométrica y arco de meridiano. Se pueden repetir con `calculos.py` cambiando `loxodromica()` por la versión elipsoidal.
