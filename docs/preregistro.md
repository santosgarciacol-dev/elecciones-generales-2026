# Pre-registro

Autor: Santos García Colmena
Fecha: 30 de noviembre de 2026
Versión: la que lleva la etiqueta `v0-preregistro` en git. La fecha válida del pre-registro es la de esa etiqueta en GitHub.

Este documento fija, antes de ver los datos que las contrastan, las hipótesis del estudio, cómo se mide cada una, qué resultado la apoya, cuál la refuta y qué decisiones de análisis se toman de antemano. Después de la etiqueta no se cambia. Cualquier cambio posterior se apunta en `docs/desviaciones.md` con su fecha y su motivo, y el informe lo menciona.

El marco teórico, los datos y los métodos están en `docs/PLAN.md` (secciones 3 a 7). Este documento no los repite. Solo cierra lo que el plan dejaba abierto.

## 1. Declaración de datos vistos

A la fecha de este documento he visto:

1. Los resultados provisionales nacionales del 29-N por candidatura (votos, porcentaje y escaños), en un agregador (politicaelectoral.com), no en los ficheros de Interior.
2. Los totales nacionales provisionales de votantes, válidos, nulos y blancos, y la participación sobre el censo de residentes en España (79,52 %).
3. Las cifras del censo electoral del 29-N publicadas en prensa.
4. La participación de 2023 sin el censo de residentes en el extranjero (70,40 %), en prensa.
5. Cifras de intención de voto por sexo y edad de barómetros del CIS de 2025 y 2026, citadas en prensa.
6. Del estudio 3584 del CIS (preelectoral de 2026): el 30/11/2026 descargué el fichero de microdatos `MD3584.zip` (SHA-256 `141512b1263f4b2bc7ac687b8e210d0fe940146ff0c42c8d89ff94075bb5f5cb`) solo para obtener el cuestionario, que la web del CIS no publica aparte. Del ZIP he extraído y leído únicamente el cuestionario (`cues3584.pdf`), la ficha técnica (`FT3584.pdf`) y el fichero de sintaxis de SPSS (`ES3584`), que define los nombres, posiciones y etiquetas de las variables y no contiene respuestas. No he abierto los ficheros de datos (`DA3584`, `3584.sav`, `3584_csv.zip`) ni el libro de códigos (`codigo3584.pdf`), ni ningún documento de resultados de la web del CIS.
7. Los resultados oficiales de elecciones generales anteriores, como cualquier lector de prensa.
8. Los cuestionarios y fichas técnicas de los postelectorales del CIS de 2019 (3269) y 2023 (3420), sin sus resultados ni sus microdatos.
9. La lista de indicadores que publican por territorio el INE, la Agencia Tributaria, el Catastro y el Ministerio de Vivienda (qué variables existen, a qué nivel y de qué años), sin analizar sus valores.

Con esos datos he hecho dos cálculos orientativos, descritos en la sección 2.4 del plan: una volatilidad de Pedersen nacional de unos 11 puntos, y la posición del salto de participación de 2026 en la serie histórica. Por eso H9 se declara como hipótesis ya explorada (sección 3, H9).

No he visto:

- Resultados de 2026 por provincia, municipio, sección o mesa.
- Los microdatos de ningún estudio del CIS de 2026.
- Los microdatos de los postelectorales de 2019 y 2023.
- Ningún cruce de resultados electorales con indicadores del INE.

## 2. Reglas comunes a todas las hipótesis

1. **Nivel de confianza.** Todos los intervalos son al 95 %.
2. **Tres resultados posibles.** Cada hipótesis acaba en «apoyada», «refutada» o «no concluyente». Se informa de las tres con el mismo detalle.
3. **Tamaño de efecto.** Donde hay umbral numérico, la hipótesis solo se apoya si la estimación llega al umbral y el intervalo excluye el valor nulo. Un efecto significativo por debajo del umbral cuenta como no concluyente, no como apoyo.
4. **Ponderación.** Todas las estimaciones con encuestas del CIS usan el peso del fichero. La recalibración por recuerdo de voto (plan, 6.2.7) se hace como comprobación de sensibilidad y no cambia el veredicto principal.
5. **Bootstrap.** Donde se indica, 1.000 réplicas, con remuestreo con reemplazo dentro de cada provincia (secciones en los datos territoriales, entrevistas en los del CIS). El intervalo son los percentiles 2,5 y 97,5. Semilla fija y anotada en el código.
6. **Unidades.** Los datos de Interior se cargan por mesa y se analizan por sección armonizada (`docs/decisiones.md`). Las regresiones territoriales se ponderan por el censo de la sección y usan errores estándar agrupados por provincia.
7. **Fuente de los votos.** Todas las cifras de 2026 que se usen para contrastar hipótesis salen de los ficheros oficiales de Interior. Si en el momento del análisis solo existe el escrutinio provisional, se usa y se repite el contraste con los definitivos cuando salgan.
8. **Categorías fijas.** Las categorías de las variables de las secciones 3 y 5 no se cambian después de ver los datos.

## 3. Hipótesis

### H1. Movilización

Más de la mitad del aumento neto de votos de Vox entre 2023 y 2026 procede de personas que no votaron en 2023.

- **Cantidad que se mide.** Ganancia neta de Vox desde la no votación = (votantes de 2023 que se abstuvieron, más altas del censo, que votan a Vox en 2026) − (votantes de Vox en 2023 que se abstienen en 2026 o son bajas del censo). Proporción = esa ganancia neta / (votos de Vox en 2026 − votos de Vox en 2023). La proporción puede salir mayor que 1 o negativa, y se informa tal cual.
- **Tres fuentes.**
  1. Inferencia ecológica por secciones con `lphom` (paquete de R, versión 0.3.5-7), opción `new_and_exit_voters = "raw"`. Intervalo por bootstrap (regla 2.5).
  2. Encuesta preelectoral del CIS, estudio 3584: recuerdo de voto de 2023 cruzado con intención de voto. Intervalo por bootstrap.
  3. Encuesta postelectoral del CIS de 2026: recuerdo de voto de 2023 cruzado con voto declarado. Intervalo por bootstrap.
- **La apoya:** proporción mayor de 0,5 en al menos dos fuentes, con intervalo entero por encima de 0,5.
- **La refuta:** proporción menor de 0,5 en al menos dos fuentes, con intervalo entero por debajo de 0,5.
- **No concluyente:** cualquier otro caso. Se informa del rango entre fuentes.
- **Si el postelectoral de 2026 no existe** al cerrar la entrega 4, el contraste se hace con las dos primeras fuentes, exigiendo que coincidan las dos, y se repite cuando salga.
- **Validación previa:** el mismo método aplicado a 2019→2023 se compara con el postelectoral de 2023. El resultado se publica antes del contraste de H1, salga como salga.

### H2. Participación y edad

La participación subió más en las secciones con más población de 18 a 34 años, con la participación de 2023 controlada.

- **Modelo.** Regresión lineal por sección. Variable dependiente: cambio de participación sobre el censo de residentes, en puntos, entre 2023 y 2026. Variable de interés: porcentaje de población de 18 a 34 años. Controles: participación de 2023, renta media por hogar, tamaño del municipio (en tramos).
- **Efecto.** Cambio de participación, en puntos, por cada 10 puntos más de población de 18 a 34 años.
- **La apoya:** efecto de al menos 0,5 puntos, con intervalo entero por encima de 0.
- **La refuta:** intervalo entero por debajo de 0,5.
- **No concluyente:** cualquier otro caso.
- **Sensibilidad:** la misma regresión con la participación en logit y con datos por municipio.

### H3. La edad como división

La asociación entre edad y voto es más fuerte en 2026 que en 2019.

- **Datos.** Postelectorales del CIS de noviembre de 2019, de 2023 y de 2026. Solo entrevistados que declaran haber votado a una candidatura.
- **Categorías de edad:** 18–29, 30–44, 45–64, 65 o más.
- **Categorías de voto:** PP, PSOE, Vox, espacio a la izquierda del PSOE (según la tabla de equivalencias de candidaturas), partidos de ámbito territorial, otros.
- **Medida.** V de Cramer ponderada en cada estudio. Diferencia V2026 − V2019 con intervalo por bootstrap.
- **La apoya:** diferencia de al menos 0,03, con intervalo entero por encima de 0.
- **La refuta:** límite superior del intervalo por debajo de 0,03.
- **No concluyente:** cualquier otro caso.
- La diferencia V2026 − V2023 se calcula igual y se informa, pero no decide el veredicto.

### H4. Brecha de género entre los jóvenes

Entre los menores de 30 años, la brecha entre hombres y mujeres en el voto a Vox es mayor que en el resto de edades, y mayor que la de 2023.

- **Brecha.** Porcentaje de voto a Vox de los hombres menos el de las mujeres, sobre quienes declaran haber votado a una candidatura.
- **Datos.** Postelectoral del CIS de 2026 (principal) y de 2023. El preelectoral 3584 se usa como fuente secundaria, con intención de voto.
- **Dos comparaciones.** (a) Brecha de los menores de 30 menos brecha de los de 30 o más, en 2026. (b) Brecha de los menores de 30 en 2026 menos la de 2023. Las dos con intervalo por bootstrap.
- **La apoya:** las dos diferencias son de al menos 5 puntos, con intervalo entero por encima de 0.
- **La refuta:** en alguna de las dos, el límite superior del intervalo queda por debajo de 5 puntos.
- **No concluyente:** cualquier otro caso.
- Complemento: término de interacción sexo × edad en la regresión logística del voto a Vox. Se informa, pero no decide el veredicto.

### H5. Vivienda

Con la renta controlada, el voto cambia más en las secciones donde pesa más el alquiler.

- **Variable dependiente.** Volatilidad de Pedersen por sección entre 2023 y 2026, con las escisiones de Sumar tratadas como continuación.
- **Variable de interés:** porcentaje de viviendas principales en alquiler (Censo 2021), que existe en todas las secciones.
- **Controles:** renta neta media por hogar (Atlas de renta del INE), porcentaje de población de 18 a 34 años, porcentaje de población extranjera (Censo anual del INE), tamaño del municipio y volatilidad 2019→2023 de la sección. El porcentaje de extranjeros se controla porque en las secciones con mucho alquiler suele haber más población extranjera, que no vota en las elecciones generales.
- **Efecto.** Cambio de la volatilidad, en puntos, por cada 10 puntos más de viviendas en alquiler.
- **La apoya:** efecto de al menos 0,5 puntos, con intervalo entero por encima de 0.
- **La refuta:** intervalo entero por debajo de 0,5.
- **No concluyente:** cualquier otro caso.
- **Precio del alquiler, análisis secundario.** Un segundo modelo añade el cambio del precio del alquiler (SERPAVI, periodo más largo disponible desde 2019). Solo usa las secciones que tienen ese dato (al menos 10 viviendas alquiladas), sobre todo urbanas. Se informa aparte y no decide el veredicto.
- **Parte individual**, solo si el postelectoral de 2026 pregunta el régimen de tenencia: entre los menores de 40 años, efecto marginal de no ser propietario sobre el voto a cada una de las cuatro candidaturas principales, con ingresos y edad controlados. La apoya algún efecto de al menos 5 puntos con intervalo que excluye 0. El preelectoral 3584 no lo pregunta. Si el postelectoral tampoco, esta parte no se hace y se dice.

### H6. Descontento

Quienes no votaron en 2023 y sí en 2026 declaran más descontento político que quienes votaron las dos veces, y eligen en mayor proporción partidos que no han gobernado.

- **Datos.** Postelectoral del CIS de 2026.
- **Grupos.** Reactivados: declaran no haber votado en 2023 (o no tenían edad) y haber votado en 2026. Repetidores: declaran haber votado en las dos.
- **Descontento.** Porcentaje que califica la situación política de «mala» o «muy mala». Si el postelectoral no hace esa pregunta, esta parte de H6 no se contrasta y se dice. No se sustituye por otra pregunta elegida después de ver el cuestionario.
- **Haber gobernado.** Un partido ha gobernado si tuvo al menos un ministerio en el Gobierno de España entre 1977 y 2026, solo o en coalición. Una candidatura de 2026 cuenta como de gobierno si alguno de sus componentes tuvo ministerio. Los gobiernos autonómicos no cuentan. La lista se comprueba en fuentes oficiales y se cierra en `docs/decisiones.md` antes de abrir los microdatos del postelectoral de 2026.
- **La apoya:** las dos diferencias (descontento, y voto a partidos que no han gobernado) son de al menos 5 puntos, con intervalo entero por encima de 0.
- **La refuta:** alguna de las dos tiene el límite superior del intervalo por debajo de 5 puntos.
- **No concluyente:** cualquier otro caso.
- El contraste territorial entre municipios que pierden población y periferias metropolitanas con vivienda cara es exploratorio y no tiene umbral.

### H7. Izquierda

La mayor parte del voto que pierde Sumar va a otras candidaturas de izquierda o a la abstención, y presentarse en más candidaturas reduce los escaños para los mismos votos. Las dos partes tienen veredicto propio (H7a y H7b).

- **Grupos de partidos para H7**, fijados antes de ver los datos:
  - Izquierda: PSOE, Sumar, Podemos y los demás partidos de la coalición Sumar de 2023, ERC, EH Bildu, BNG, Compromís, Adelante Andalucía y CUP.
  - Derecha: PP, Vox, SALF y UPN.
  - Ni uno ni otro: PNV, Junts, CC y el resto.
  - Como comprobación, se repite con los bloques que salgan de la regla de la sección 6.2.3 del plan.
- **Sumar en 2026:** la candidatura de 2026 que la tabla de equivalencias (plan, 6.2.2) designe como continuadora de Sumar. La tabla se cierra antes de abrir los datos de 2026 por sección.
- **H7a, adónde va el voto.** De los votantes de Sumar en 2023 que no votan a Sumar en 2026, proporción que va a otra candidatura de izquierda o a la abstención. Las bajas del censo (fallecidos y emigrados) no cuentan en el denominador, porque no eligen. Lo que va al grupo «ni uno ni otro» cuenta como salida del bloque. Fuente principal: inferencia ecológica, con intervalo por bootstrap. Las encuestas se informan al lado.
  - La apoya: proporción mayor de 0,5, con intervalo entero por encima de 0,5.
  - La refuta: intervalo entero por debajo de 0,5.
  - No concluyente: cualquier otro caso.
- **H7b, escaños.** Simulación D'Hondt, por provincia y con la barrera del 3 %, sumando los votos de 2026 de las candidaturas que en 2023 iban dentro de Sumar. La lista de esas candidaturas sale de la tabla de equivalencias.
  - La apoya: la izquierda obtiene al menos un escaño más con las candidaturas agrupadas.
  - La refuta: ningún escaño de diferencia.
  - La simulación es determinista y no lleva intervalo. Supone que todos los votos se habrían sumado, y el informe lo dice como límite.

### H8. Divisiones viejas y nuevas

La clase social y la religiosidad explican menos el voto en 2026 que en 2019. La edad, el sexo y la vivienda explican más.

Las encuestas de 2019 y 2023 no preguntan el régimen de tenencia de la vivienda, así que la vivienda no se puede medir como situación personal en las dos fechas. Se contrasta por dos vías, cada una con su veredicto: con personas, usando el mercado de vivienda de su provincia (H8a), y con secciones censales (H8b). Se aplica la regla de triangulación del plan (sección 5): la conclusión sobre la vivienda se da por sólida solo si H8a y H8b coinciden. Si no coinciden, se presentan las dos.

Reglas comunes a H8a y H8b:

- **Contribución de un bloque:** cuánto empeora el ajuste del modelo al quitar ese bloque (detalle en cada vía).
- **La apoya:** de 2019 a 2026, la contribución del bloque viejo baja al menos un 25 % y la del bloque nuevo sube al menos un 25 %.
- **La refuta:** las dos contribuciones cambian menos de un 10 % en valor absoluto.
- **No concluyente:** cualquier otro caso.
- **Bloque de estudios:** forma un bloque propio porque la literatura discute si es una división vieja o nueva. Su contribución se calcula y se informa, pero no cuenta para el veredicto.
- Los intervalos de las contribuciones se calculan por bootstrap y se informan.
- La contribución propia de la vivienda (dentro del bloque nuevo) se calcula e informa aparte en las dos vías.
- El bloque I del plan (aprendizaje automático) es una prueba complementaria y no decide el veredicto.

#### H8a. Con personas

- **Modelo.** Regresión logística multinomial del voto, con las categorías de voto de H3, en los postelectorales de 2019 y 2026 (2023 se informa). Errores estándar agrupados por provincia.
- **Bloque viejo:** ocupación, ingresos del hogar, clase subjetiva y confesión religiosa, con las definiciones de la sección 5.
- **Bloque nuevo:** edad, sexo, interacción sexo × edad y contexto de vivienda de la provincia del entrevistado: porcentaje de viviendas principales en alquiler (Censo 2021, el mismo valor en las dos fechas); precio medio del alquiler por metro cuadrado (SERPAVI) del último año disponible antes de cada elección; cambio de ese precio en los cuatro años anteriores; interacción de estas tres variables con el grupo de edad.
- **Contribución:** pseudo-R² de McFadden del modelo completo menos el del modelo sin el bloque.
- **Límites declarados:** el contexto provincial no es la situación personal del entrevistado. Con unas 50 provincias, la variable tiene poca variación, y el contraste tiene menos capacidad de detectar un efecto.
- **Por comprobar al abrir los microdatos:** que los ficheros de 2019 y 2023 incluyen la provincia del entrevistado (el del 3584 sí la incluye).
- Si el postelectoral de 2026 pregunta el régimen de tenencia, su asociación con el voto en 2026 se informa como análisis complementario. No entra en la comparación con 2019.

#### H8b. Con secciones censales

- **Unidades:** secciones armonizadas, ponderadas por su censo.
- **Modelos:** una regresión lineal por candidatura (PP, PSOE, Vox y espacio a la izquierda del PSOE), con su porcentaje de voto sobre el censo como variable dependiente, en 2019 y en 2026.
- **Bloque viejo:** renta neta media por hogar (Atlas de renta del INE, año de la elección o el más próximo) y composición por ocupación de la sección (porcentaje de ocupados en los grupos 1 a 3 y en el grupo 9 de la CNO; Censo anual, 2021 para 2019 y el año más reciente para 2026). La religiosidad no tiene medida por sección y no entra.
- **Bloque nuevo:** porcentaje de población de 18 a 34 años y porcentaje de viviendas principales en alquiler (Censo 2021).
- **Bloque de estudios:** porcentaje de población con estudios superiores (Censo).
- **Control fijo en todos los modelos:** porcentaje de población extranjera.
- **Contribución:** R² del modelo completo menos el R² del modelo sin el bloque, calculada para cada candidatura. Para el veredicto se usa la media de las cuatro.
- **Precio del alquiler:** se añade al bloque nuevo en un modelo secundario, solo con las secciones que tienen el dato. Se informa aparte y no decide el veredicto (igual que en H5).
- **Límite declarado:** habla de secciones, no de personas (falacia ecológica). Las variables del Censo 2021 se aplican a 2019, dos años antes de su medición.

### H9. Excepcionalidad histórica

Hipótesis ya explorada (sección 1). No es una predicción ciega.

El salto de participación de 2026 está entre los dos mayores de la serie 1977–2026, y la volatilidad agregada no está entre las tres mayores.

- **Participación:** votantes sobre censo de residentes en España, con la misma definición en toda la serie. Salto = diferencia en puntos con la elección anterior.
- **Volatilidad:** índice de Pedersen nacional, en dos versiones: escisiones como partidos nuevos y escisiones como continuación.
- **La apoya:** salto entre los dos mayores, y volatilidad fuera de las tres mayores en las dos versiones.
- **La refuta:** salto fuera de los dos mayores, o volatilidad entre las tres mayores en las dos versiones.
- **No concluyente:** las dos versiones de la volatilidad no coinciden.

### H10. Disponibilidad electoral de los jóvenes

Entre los votantes que consideran más de un partido, los de 18 a 29 años consideran partidos de bloques distintos en mayor proporción que los de 45 años o más.

Esta hipótesis no estaba en el plan (ver `docs/ideas.md`, idea 1). Contrasta dos perspectivas del plan (sección 3.3). Si el voto se ha realineado, el votante joven que duda lo hace entre partidos de un mismo bloque. Si se ha desalineado, duda entre bloques.

- **Datos.** Estudio 3584 del CIS (preelectoral de 2026), pregunta P6: probabilidad, de 0 a 10, de votar a cada partido. Todos los entrevistados, voten o no.
- **Partidos.** Los seis que se preguntan en toda España: PP, PSOE, Vox, Frente Amplio, Podemos y SALF. Los partidos regionales entran solo en la comprobación de sensibilidad.
- **Bloques, fijados antes de ver los datos.** Izquierda: PSOE, Frente Amplio y Podemos. Derecha: PP, Vox y SALF. Como comprobación, se repite con los bloques que salgan de la regla de la sección 6.2.3 del plan cuando haya datos de ubicación de los partidos.
- **Considerar un partido:** darle una nota de 7 o más. «No lo conoce» cuenta como no considerarlo. «No sabe» y «no contesta» se tratan como dato ausente para ese partido. Quien no puntúa ninguno de los seis queda fuera.
- **Disponible:** considera dos partidos o más.
- **Cruza de bloque:** entre los partidos que considera hay al menos uno de cada bloque.
- **Medida.** Entre los disponibles, porcentaje que cruza de bloque. Diferencia entre los de 18 a 29 años y los de 45 o más, con peso `PESO` e intervalo por bootstrap (regla 2.5).
- **La apoya:** diferencia de al menos 5 puntos, con intervalo entero por encima de 0.
- **La refuta:** límite superior del intervalo por debajo de 5 puntos.
- **No concluyente:** cualquier otro caso.
- **Lo que no decide el veredicto, pero se informa.** El porcentaje de disponibles en cada grupo de edad (el nivel). Se espera que sea mayor entre los jóvenes por el efecto de ciclo vital (la lealtad a un partido se refuerza con los años de votar), así que no distingue entre las dos perspectivas.
- **Supuesto declarado.** Que el ciclo vital explica el nivel de disponibilidad pero no la proporción de quienes cruzan de bloque es un razonamiento del autor, no un resultado comprobado de la literatura.
- **Interpretación.** Refutar H10 es compatible con el realineamiento, pero no lo demuestra.
- **Sensibilidad:** cortes de 6 y de 8, partidos regionales incluidos, y comparación de 18–29 con 30 o más.

## 4. Orden de los análisis

1. Controles de calidad de la sección 6.4 del plan.
2. Validación de la inferencia ecológica con 2019→2023.
3. Contraste de las hipótesis.
4. Comprobaciones de sensibilidad del bloque K.

Los análisis exploratorios que no están en este documento se presentan como exploratorios.

## 5. Variables individuales armonizadas

Definiciones comunes para los estudios del CIS de 2019 (3269), 2023 (3420) y 2026 (3584 y postelectoral). Comprobadas en los cuestionarios de 2019, 2023 y del 3584. El postelectoral de 2026 no existe todavía: si alguna pregunta cambia, la armonización se ajusta y se anota en `docs/desviaciones.md`.

### Ingresos del hogar: posición relativa

Los tramos no coinciden entre estudios y la inflación cambia el valor de los euros, así que se mide la posición del hogar frente a los demás de su mismo año.

1. En cada estudio, con el peso del fichero y sin contar «no sabe» y «no contesta», se calcula el porcentaje acumulado de entrevistados de cada tramo, de menor a mayor.
2. Cada tramo se asigna al tercio (bajo, medio, alto) en el que cae el punto medio de su porcentaje acumulado.
3. «No sabe» y «no contesta» forman una cuarta categoría, «no declara», para no perder esos casos.

Comprobación de sensibilidad: dos grupos con el corte de 1.800 €, el único común a los tres estudios.

### Ocupación

Variable común a los tres estudios, con la misma lógica que la variable `CNO11R` del estudio 3584:

- **Ocupados**, según los grandes grupos de la CNO-11, agrupados como en las tablas por sección del Censo anual del INE, para que coincidan con las medidas territoriales:
  - directores, profesionales y técnicos (grupos 1 a 3);
  - trabajadores cualificados y operarios (grupos 4 a 8);
  - ocupaciones elementales (grupo 9);
  - militares y otras ocupaciones (grupo 10 y «otra»).
- **No ocupados**, según la situación laboral: jubilado o pensionista; parado; estudiante; trabajo doméstico no remunerado; otra situación.

En 2019 se ignora la ocupación anterior de los no ocupados, porque 2023 y 2026 no la preguntan.

### Estudios

2019 y 2023 preguntan el nivel más alto «cursado» (terminado o no). 2026 pregunta el nivel «finalizado». Para reducir la diferencia se usan tres niveles:

- hasta secundaria de primera etapa (incluye sin estudios);
- secundaria de segunda etapa y formación profesional;
- universitarios.

«Otros estudios» y «no contesta» se tratan como dato ausente. **Límite declarado:** quien empezó la universidad sin terminarla cuenta como universitario en 2019 y 2023, pero no en 2026. Eso puede hacer que el peso de los estudios universitarios parezca menor en 2026 de lo que es.

### Clase subjetiva

Respuesta espontánea en los tres estudios, agrupada así:

- alta y media-alta;
- media-media;
- media-baja;
- trabajadora u obrera (incluye «proletariado»);
- baja (incluye «pobre», «infraclase», «los de abajo» y «excluidos»);
- no se ubica («gente común», «otra», «no cree en las clases»).

«No sabe» y «no contesta» se tratan como dato ausente.

### Religión

Confesión, con las seis categorías comunes a los tres estudios: católico practicante, católico no practicante, creyente de otra religión, agnóstico, indiferente o no creyente, ateo. La frecuencia de asistencia se añade como comprobación solo si el postelectoral de 2026 la pregunta.

### Modo de entrevista

2019 fue entrevista personal en el domicilio. 2023 y 2026, telefónica. Las diferencias entre 2019 y 2026 pueden deberse en parte al modo de entrevista. Se declara como límite de H3 y H8.
