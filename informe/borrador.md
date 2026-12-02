# ¿Fue el 29-N una elección crítica?

## Participación, volatilidad y divisiones del voto en las elecciones generales de 2026, comparadas con las de 2019 y 2023

Autor: Santos García Colmena
Máster: por completar
Versión: borrador generado desde el repositorio (ver la etiqueta de versión en GitHub)

---

**Resumen.** Pendiente: se redacta al cerrar los resultados (250 palabras como máximo).

**Palabras clave:** elección crítica; volatilidad electoral; realineamiento; inferencia ecológica; elecciones generales; España.

**Abstract.** Pending.

**Keywords:** critical election; electoral volatility; realignment; ecological inference; general elections; Spain.


# 1. Introducción

## 1.1 Justificación

La literatura llama elección crítica a la que altera de forma brusca y duradera las lealtades de voto (Key, 1955). Este trabajo se pregunta si las elecciones generales del 29 de noviembre de 2026 cumplen las condiciones observables de una elección así. Usa datos oficiales del Ministerio del Interior y del INE y encuestas públicas del CIS, con un diseño pre-registrado antes de ver los resultados que contrastan las hipótesis.

## 1.2 Objetivos

1. Describir la participación, la fragmentación, la desproporcionalidad y la volatilidad del 29-N con una definición homogénea en toda la serie.
2. Estimar los trasvases de voto entre 2023 y 2026 y compararlos con encuestas independientes.
3. Contrastar si la edad, la vivienda y otras divisiones nuevas pesan más en el voto que la clase y la religión.
4. Valorar si el cambio se parece más a un realineamiento o a un desalineamiento.

## 1.3 Pregunta de investigación

¿Fue el 29-N una elección crítica?

## 1.4 Hipótesis

Las diez hipótesis están fijadas en el pre-registro (`docs/preregistro.md`, etiqueta `v0-preregistro`), con su medida y su regla de decisión.

| N.º | Enunciado corto | Datos |
|---|---|---|
| H1 | Más de la mitad del aumento neto de Vox procede de quienes no votaron en 2023 | Inferencia ecológica por sección; CIS 3584 y postelectoral de 2026 |
| H2 | La participación subió más en las secciones con más población de 18 a 34 años | Interior e INE, por sección |
| H3 | La asociación entre edad y voto es más fuerte en 2026 que en 2019 | Postelectorales del CIS |
| H4 | La brecha de género en el voto a Vox es mayor entre los menores de 30 años | Postelectorales del CIS; CIS 3584 |
| H5 | El voto cambia más en las secciones donde pesa más el alquiler | Interior, INE y Censo 2021 |
| H6 | Quienes vuelven a votar declaran más descontento y eligen más partidos que no han gobernado | Postelectoral del CIS de 2026 |
| H7 | El voto que pierde Sumar va sobre todo a la izquierda o a la abstención, y presentarse en más candidaturas reduce escaños | Inferencia ecológica; D'Hondt |
| H8 | La clase y la religión explican menos el voto en 2026 que en 2019; la edad, el sexo y la vivienda, más | CIS y secciones censales |
| H9 | El salto de participación está entre los dos mayores de la serie y la volatilidad no está entre las tres mayores | Interior, 1977-2026 |
| H10 | Los votantes de 18 a 29 años que dudan entre partidos cruzan de bloque más que los de 45 o más | CIS 3584 |


# 2. Marco teórico

Pendiente de redacción. Estructura prevista (`docs/guia_estilo.md`):

- 2.1 La elección crítica (Key, 1955; Burnham, 1970).
- 2.2 Realineamiento y desalineamiento (Dalton, Flanagan y Beck, 1984).
- 2.3 Volatilidad e institucionalización del sistema de partidos (Pedersen, 1979; Bartolini y Mair, 1990; Chiaramonte y Emanuele, 2017).
- 2.4 Divisiones sociales del voto.
- 2.5 Estudios sobre España.

Base de lectura: `docs/bibliografia_emanuele.md`. Cada referencia se comprueba (autor, año, título y DOI) antes de entrar en el texto.


# 3. Datos y método

## 3.1 Diseño

Estudio cuantitativo, comparativo y explicativo, con triangulación entre datos oficiales agregados (Ministerio del Interior, INE) y encuestas (CIS). Las hipótesis, las medidas y las reglas de decisión se fijaron en un pre-registro público antes de ver los datos que las contrastan (`docs/preregistro.md`). Cada decisión posterior está en `docs/decisiones.md`, y cada cambio respecto al pre-registro, en `docs/desviaciones.md`.

## 3.2 Fuentes

La procedencia, la fecha de descarga, la huella SHA-256 y las condiciones de uso de cada fuente están en `docs/fuentes.md`.

| Fuente | Periodo | Unidad | Uso |
|---|---|---|---|
| Ministerio del Interior, resultados por mesa | Noviembre de 2019 y julio de 2023 (2026 pendiente) | Mesa y sección | Índices, escaños y trasvases |
| BOE, resultados oficiales | 2019 y 2023 | Provincia y España | Comprobación |
| CIS 3269 y 3420 (postelectorales) | 2019 y 2023 | Individuo | H3, H4, H8a; validación de trasvases |
| CIS 3584 (preelectoral) | Octubre de 2026 | Individuo | H1, H4, H10 |
| Gallagher, serie de índices | 1977-2019 | España | Comprobación |
| Emanuele, serie de volatilidad | 1979-2023 | España | Comprobación |

## 3.3 Técnicas

- Participación sobre el censo de residentes en España (CER), número efectivo de partidos (Laakso y Taagepera, 1979), índice de Gallagher (1991) y volatilidad de Pedersen (1979) en dos versiones, con la descomposición de Chiaramonte y Emanuele (2017).
- Reparto de escaños por la ley D'Hondt (LOREG, art. 163), comprobado contra los escaños oficiales.
- Inferencia ecológica con `lphom` (Romero et al., 2020).
- Proporciones ponderadas con intervalos al 95 % por bootstrap (1.000 réplicas, con remuestreo dentro de cada provincia).

## Validación de la inferencia ecológica con noviembre de 2019 a julio de 2023

**Qué es y por qué se hace.** El pre-registro (sección 4, paso 2) obliga a aplicar el método de inferencia ecológica a 2019→2023 y compararlo con el postelectoral de 2023 del CIS antes de usarlo en 2023→2026, y a publicar el resultado salga como salga. La inferencia ecológica estima cuántos votantes de cada opción en 2019 votaron a cada opción en 2023 a partir de los resultados por sección, sin datos individuales.

**Método.** `lphom` 0.3.5-7 (Romero, Pavía, Martín y Romero, 2020), opción `new_and_exit_voters = "raw"`, con 35.323 unidades territoriales (secciones censales armonizadas entre las dos elecciones con un umbral de cambio de censo del 20 %). Se estima una matriz por provincia y se suman los votos estimados. En 2 provincias (08, 28) las unidades se agruparon por distrito censal por falta de memoria. Las decisiones están en `docs/decisiones.md` (02/12/2026).

**Comparación.** Para cada opción de 2019, el reparto de sus votantes en 2023 según `lphom` frente al declarado en el estudio 3420 del CIS (recuerdo de voto de 2019 y voto de 2023, ponderado con `PESO`). La columna de bajas del censo de `lphom` se quita, porque una encuesta no la observa, y sus filas se recalculan sin ella. Resumen fijado antes de ver los datos: media de las diferencias absolutas en puntos, ponderada por el tamaño de cada opción de 2019.

**Resultado.** La diferencia media es de 5,4 puntos con el umbral del 20 % y de 5,4 con el del 10 % (sensibilidad). El destino más frecuente de cada opción de 2019 es el mismo en las dos fuentes en 9 de las 10 opciones comparadas (Tabla 1 y las dos siguientes), y las mayores diferencias están en Otros en 2019 → Otros en 2023 (62,4 % según lphom frente a 25,2 % según el CIS); Abstención en 2019 → Abstención en 2023 (89,3 % según lphom frente a 53,1 % según el CIS); Cs en 2019 → PP en 2023 (85,1 % según lphom frente a 61,7 % según el CIS).

**Tabla 1**
*Transferencias de voto de noviembre de 2019 a julio de 2023 estimadas con lphom (porcentaje de cada opción de 2019)*

| 2019 \ 2023 | PP | PSOE | Vox | Izquierda del PSOE | Ámbito territorial | Otros | Blanco y nulo | Abstención | Bajas del censo |
|---|---|---|---|---|---|---|---|---|---|
| PP | 97,4 | 0,0 | 0,6 | 0,1 | 0,1 | 0,0 | 0,1 | 0,0 | 1,7 |
| PSOE | 0,8 | 88,2 | 1,3 | 1,0 | 0,4 | 0,4 | 1,7 | 4,5 | 1,7 |
| Vox | 29,8 | 0,1 | 65,8 | 0,1 | 0,7 | 0,3 | 0,8 | 0,8 | 1,6 |
| Izquierda del PSOE | 0,3 | 21,1 | 0,2 | 69,6 | 0,6 | 1,5 | 0,6 | 4,5 | 1,6 |
| Cs | 83,8 | 3,9 | 1,6 | 2,7 | 1,5 | 1,6 | 1,8 | 1,6 | 1,6 |
| Ámbito territorial | 5,1 | 10,1 | 1,4 | 6,9 | 61,0 | 1,9 | 1,6 | 10,5 | 1,4 |
| Otros | 0,4 | 11,7 | 3,6 | 2,5 | 1,0 | 61,3 | 0,9 | 16,9 | 1,8 |
| Blanco y nulo | 32,0 | 9,1 | 5,6 | 6,1 | 4,5 | 0,6 | 33,1 | 7,3 | 1,7 |
| Abstención | 1,6 | 4,4 | 2,8 | 0,3 | 0,4 | 0,6 | 0,5 | 87,8 | 1,7 |
| Nuevos electores | 26,8 | 15,6 | 13,7 | 9,3 | 2,9 | 1,9 | 1,5 | 28,2 | 0,0 |

Fuente: elaboración propia a partir de datos del Ministerio del Interior (resultados por mesa de noviembre de 2019 y julio de 2023) y del estudio 3420 del Centro de Investigaciones Sociológicas (actualización del 07-11-2023). Cada fila suma 100. La columna «Bajas del censo» recoge a los electores de 2019 que ya no están en el censo de 2023.

**Tabla 2**
*Transferencias de voto de noviembre de 2019 a julio de 2023 declaradas en el CIS 3420 (porcentaje de cada opción de 2019)*

| 2019 \ 2023 | PP | PSOE | Vox | Izquierda del PSOE | Ámbito territorial | Otros | Blanco y nulo | Abstención |
|---|---|---|---|---|---|---|---|---|
| PP | 81,4 | 2,2 | 10,1 | 0,3 | 0,2 | 0,4 | 0,4 | 4,8 |
| PSOE | 7,3 | 70,0 | 1,3 | 10,6 | 1,2 | 0,8 | 2,1 | 6,7 |
| Vox | 20,2 | 0,8 | 69,0 | 0,6 | 0,2 | 0,6 | 0,9 | 7,7 |
| Izquierda del PSOE | 1,1 | 23,8 | 1,0 | 65,2 | 1,9 | 1,6 | 0,8 | 4,6 |
| Cs | 61,7 | 9,5 | 7,8 | 3,7 | 0,0 | 2,1 | 4,0 | 11,1 |
| Ámbito territorial | 3,5 | 10,5 | 0,6 | 7,9 | 62,9 | 4,9 | 2,6 | 7,0 |
| Otros | 11,9 | 16,6 | 3,3 | 24,8 | 4,1 | 25,2 | 0,2 | 13,9 |
| Blanco y nulo | 15,8 | 11,4 | 2,2 | 7,5 | 0,7 | 5,7 | 40,0 | 16,6 |
| Abstención | 14,0 | 14,8 | 5,4 | 6,8 | 1,5 | 2,0 | 2,5 | 53,1 |
| Nuevos electores | 16,3 | 24,9 | 10,9 | 13,5 | 4,8 | 2,4 | 3,6 | 23,6 |

Fuente: elaboración propia a partir de datos del Ministerio del Interior (resultados por mesa de noviembre de 2019 y julio de 2023) y del estudio 3420 del Centro de Investigaciones Sociológicas (actualización del 07-11-2023). Cada fila suma 100. Entrevistas por fila (sin ponderar): Abstención 774, Blanco y nulo 137, Cs 521, Izquierda del PSOE 1.286, Nuevos electores 320, Otros 142, PP 1.472, PSOE 2.487, Ámbito territorial 702, Vox 451. Quedan fuera «no recuerda» y «no contesta».

**Tabla 3**
*Diferencia entre lphom y el CIS 3420 (puntos porcentuales; lphom menos CIS)*

| 2019 \ 2023 | PP | PSOE | Vox | Izquierda del PSOE | Ámbito territorial | Otros | Blanco y nulo | Abstención |
|---|---|---|---|---|---|---|---|---|
| PP | 17,8 | -2,2 | -9,6 | -0,2 | -0,2 | -0,4 | -0,4 | -4,8 |
| PSOE | -6,5 | 19,7 | -0,0 | -9,5 | -0,7 | -0,4 | -0,4 | -2,1 |
| Vox | 10,1 | -0,7 | -2,1 | -0,5 | 0,5 | -0,2 | -0,1 | -6,9 |
| Izquierda del PSOE | -0,7 | -2,4 | -0,8 | 5,5 | -1,3 | -0,1 | -0,2 | -0,0 |
| Cs | 23,4 | -5,6 | -6,1 | -1,0 | 1,5 | -0,5 | -2,2 | -9,5 |
| Ámbito territorial | 1,7 | -0,2 | 0,8 | -0,8 | -1,0 | -3,0 | -1,0 | 3,7 |
| Otros | -11,5 | -4,7 | 0,4 | -22,3 | -3,1 | 37,2 | 0,8 | 3,2 |
| Blanco y nulo | 16,7 | -2,2 | 3,5 | -1,3 | 3,9 | -5,0 | -6,4 | -9,2 |
| Abstención | -12,3 | -10,3 | -2,6 | -6,4 | -1,0 | -1,5 | -2,0 | 36,2 |
| Nuevos electores | 10,5 | -9,3 | 2,9 | -4,1 | -1,9 | -0,5 | -2,1 | 4,6 |

Fuente: elaboración propia a partir de datos del Ministerio del Interior (resultados por mesa de noviembre de 2019 y julio de 2023) y del estudio 3420 del Centro de Investigaciones Sociológicas (actualización del 07-11-2023).

**Gráfico 1**
*Diferencia entre lphom y el CIS 3420 en la matriz de transferencias (puntos porcentuales)*

![Diferencia entre lphom y el CIS](../figuras/diferencias_trasvases_2019_2023.png)

Fuente: elaboración propia a partir de datos del Ministerio del Interior (resultados por mesa de noviembre de 2019 y julio de 2023) y del estudio 3420 del Centro de Investigaciones Sociológicas (actualización del 07-11-2023). Rojo: lphom estima una transferencia mayor que la declarada en el CIS; azul: menor. Se etiquetan las celdas con 5 puntos o más.

**Lectura.** La comparación no mide el error de `lphom`, porque el CIS no es una referencia sin error. Los autores del método advierten que, por la poca fiabilidad de las respuestas retrospectivas, comparar sus estimaciones con encuestas no es una forma válida de validarlas (Romero et al., 2020). El recuerdo de voto acumula errores con el paso del tiempo y tiende a reconstruirse a partir de la intención de voto presente (Balaguer, 2010), y en 2023 el recuerdo de voto al PP y a Vox difiere de forma significativa de los resultados (Alaminos y Alaminos-Fernández, 2025). La diferencia observada es, por tanto, una discrepancia entre dos fuentes con errores distintos. Como medida interna, `lphom` da un índice de heterogeneidad (HETe) que resume cuánto se separan las secciones del supuesto de homogeneidad; su mediana entre provincias es 10,21. En la aplicación de los autores a la elección presidencial francesa de 2017, el HETe fue de 4,21 (Romero et al., 2020), lo que indica que en este caso el supuesto se cumple peor. Pavía y Romero (2024) proponen dos algoritmos más precisos que `lphom` en elecciones con matriz real conocida; el pre-registro fija `lphom`, y su uso como comprobación queda como posible ampliación.


## 3.4 Limitaciones de los datos

Pendiente de redacción a partir de `docs/decisiones.md` y `docs/desviaciones.md`.


# 4. El 29-N en cifras

Pendiente de los datos de 2026. La regla de uso de los resultados provisionales y definitivos está en `docs/decisiones.md` (02/12/2026). El capítulo parte de la línea de base de 2019 y 2023.

## Línea de base: noviembre de 2019 y julio de 2023

La participación sobre el censo de residentes en España (CER) pasa del 69,9 % en noviembre de 2019 al 70,4 % en julio de 2023 (Tabla 4). Con el voto exterior (CERA) incluido, las cifras oficiales son 66,2 % y 66,6 %: el CERA vota en una proporción mucho menor y reduce la participación total. Por eso el estudio usa una sola definición, sobre el CER, en toda la serie.

El número efectivo de partidos según los votos disminuye de 6,07 a 4,08, y según los escaños, de 4,68 a 3,44. El índice de desproporcionalidad de Gallagher pasa de 6,36 a 5,66. Las cifras de 2019 coinciden con las publicadas por Gallagher (6,36; 6,07 y 4,68).

**Tabla 4**
*Participación, fragmentación y desproporcionalidad. España, noviembre de 2019 y julio de 2023*

| Elección | Participación sobre el CER | Participación con CERA | Número efectivo (votos) | Número efectivo (escaños) | Índice de Gallagher |
|---|---|---|---|---|---|
| Noviembre de 2019 | 69,9 % | 66,2 % | 6,07 | 4,68 | 6,36 |
| Julio de 2023 | 70,4 % | 66,6 % | 4,08 | 3,44 | 5,66 |

Fuente: elaboración propia a partir de datos del Ministerio del Interior (resultados de noviembre de 2019 y julio de 2023). Número efectivo de partidos: Laakso y Taagepera (1979). Índice de Gallagher (1991). Porcentajes del número efectivo y de Gallagher sobre los votos a candidaturas; PSOE y PSC, y el resto de candidaturas con la misma cabecera nacional, se suman.

La volatilidad de Pedersen entre las dos elecciones es de 30,68 puntos en la versión A, que trata las coaliciones nuevas como partidos nuevos, y de 17,38 en la versión B, que trata fusiones y escisiones como continuación (Tabla 5). La regeneración, que recoge las candidaturas que entran o salen del sistema, es de 16,74 en la versión A y de 3,74 en la B: en la A, SUMAR cuenta como candidatura nueva y sus antecesoras de 2019, como salidas. Con el criterio de Emanuele en las tres candidaturas en que difiere del de este estudio, la regeneración (3,74) y la alteración (12,30) coinciden con las de su serie; la diferencia del total está en los partidos con menos del 1 % de los votos.

**Tabla 5**
*Volatilidad de Pedersen y sus componentes. Noviembre de 2019 a julio de 2023*

|  | Regeneración | Alteración | Otros | Total |
|---|---|---|---|---|
| Versión A (estricta) | 16,74 | 10,87 | 3,06 | 30,68 |
| Versión B (continuación) | 3,74 | 12,29 | 1,35 | 17,38 |
| Versión B con el criterio de Emanuele | 3,74 | 12,30 | 1,47 | 17,51 |
| Emanuele (actualización 2015-2026) | 3,75 | 12,30 | 1,05 | 17,10 |

Fuente: elaboración propia a partir de datos del Ministerio del Interior (resultados de noviembre de 2019 y julio de 2023). Componentes según Chiaramonte y Emanuele (2017), con su umbral del 1 % del voto nacional. Serie de Emanuele: actualización 2015-2026 de su base de datos (Emanuele, 2015). Tabla de equivalencias: `datos/equivalencias/candidaturas_2019_2023.csv`.

El Gráfico 2 muestra el cambio de cada grupo de candidaturas en la versión B.

**Gráfico 2**
*Cambio del porcentaje de voto por grupo de candidaturas (versión B), de noviembre de 2019 a julio de 2023*

![Cambio del porcentaje de voto por grupo](../figuras/cambio_partidos_2019_2023.png)

Fuente: elaboración propia a partir de datos del Ministerio del Interior (resultados de noviembre de 2019 y julio de 2023). Grupos con un cambio de al menos 0,5 puntos. SUMAR se compara con la suma de sus antecesoras de 2019.

La desproporcionalidad es mayor en las provincias con menos escaños (Gráfico 3): con un solo escaño, Ceuta y Melilla son los casos extremos.

**Gráfico 3**
*Índice de Gallagher por provincia según sus escaños, julio de 2023*

![Índice de Gallagher por provincia](../figuras/gallagher_provincias_2023.png)

Fuente: elaboración propia a partir de datos del Ministerio del Interior (resultados de noviembre de 2019 y julio de 2023).



# 5. Resultados

Un apartado por hipótesis, con la misma ficha: enunciado, regla pre-registrada, datos y nivel, resultado con su intervalo al 95 %, veredicto y sensibilidad. Estado a la fecha de esta versión: H10 contrastada; el resto, pendiente de los datos de 2026 (resultados por mesa y postelectoral del CIS).

## H10. Disponibilidad electoral de los jóvenes

**Enunciado.** Entre los votantes que consideran más de un partido, los de 18 a 29 años consideran partidos de bloques distintos en mayor proporción que los de 45 años o más.

**Regla pre-registrada.** Se apoya si la diferencia es de al menos 5 puntos con el intervalo al 95 % entero por encima de 0; se refuta si el límite superior del intervalo queda por debajo de 5 puntos; en otro caso, no concluyente.

**Datos y nivel.** Individual. Estudio 3584 del CIS, pregunta P6 (probabilidad de 0 a 10 de votar a PP, PSOE, Vox, Frente Amplio, Podemos y Se Acabó La Fiesta), con el peso `PESO`. Considerar un partido es darle 7 o más; disponible es considerar dos o más; cruzar de bloque es considerar al menos uno de izquierda (PSOE, Frente Amplio, Podemos) y uno de derecha (PP, Vox, Se Acabó La Fiesta). Intervalo por bootstrap con 1.000 réplicas remuestreando dentro de cada provincia.

**Resultado.** Entre los disponibles, cruza de bloque el 8,3 % de los de 18 a 29 años y el 5,9 % de los de 45 o más (Tabla 6). La diferencia es de +2,4 puntos, con un intervalo al 95 % de [0,8; 4,0]. La diferencia es positiva y su intervalo excluye el 0, pero el límite superior queda por debajo de los 5 puntos que exige la regla.

**Tabla 6**
*Disponibilidad y cruce de bloque por grupo de edad*

| Grupo de edad | Disponibles (sobre válidos) | Cruzan de bloque (sobre disponibles) | Disponibles (n sin ponderar) |
|---|---|---|---|
| 18 a 29 años | 49,4 % | 8,3 % | 2.566 |
| 45 años o más | 46,8 % | 5,9 % | 13.878 |

Fuente: elaboración propia a partir del estudio 3584 del Centro de Investigaciones Sociológicas (preelectoral de las elecciones generales de 2026). Porcentajes ponderados con `PESO`.

**Veredicto: refutada.**

**Sensibilidad.** Las comprobaciones previstas en el pre-registro se recogen en la Tabla 7. El veredicto cambia en: nota de 6 o más (no concluyente). En el resto se mantiene. La mayor diferencia entre los límites del intervalo de Wald (ampliación, con el tamaño efectivo de Kish) y los del bootstrap es de 0,4 puntos.

**Tabla 7**
*H10: diferencia entre grupos de edad y comprobaciones de sensibilidad*

| Especificación | Diferencia (puntos) | IC 95 % bootstrap | IC 95 % Wald (ampliación) | Veredicto según la regla |
|---|---|---|---|---|
| Principal (nota de 7 o más; 18-29 frente a 45 o más) | +2,4 | [0,8; 4,0] | [1,0; 3,8] | refutada |
| Nota de 6 o más | +4,3 | [2,6; 5,9] | [2,8; 5,8] | no concluyente |
| Nota de 8 o más | +1,0 | [-0,9; 3,0] | [-0,6; 2,6] | refutada |
| Con los partidos de ámbito territorial | +3,1 | [1,6; 4,7] | [1,7; 4,6] | refutada |
| 18-29 frente a 30 o más | +2,5 | [0,8; 4,0] | [1,1; 3,9] | refutada |

Fuente: elaboración propia a partir del estudio 3584 del Centro de Investigaciones Sociológicas (preelectoral de las elecciones generales de 2026). Diferencia: porcentaje que cruza de bloque entre los disponibles de 18 a 29 años menos el de los mayores.

**Gráfico 4**
*H10: diferencia entre grupos de edad con su intervalo al 95 % (bootstrap)*

![H10: diferencia con intervalo](../figuras/h10_intervalos.png)

Fuente: elaboración propia a partir del estudio 3584 del Centro de Investigaciones Sociológicas (preelectoral de las elecciones generales de 2026). La línea discontinua marca el umbral de 5 puntos de la regla pre-registrada.

**Lectura.** Entre quienes consideran más de un partido, la gran mayoría lo hace dentro de un mismo bloque, en todas las edades. El nivel de disponibilidad, que no decide el veredicto, es parecido en los dos grupos (49,4 % y 46,8 %). Según el propio pre-registro, refutar H10 es compatible con el realineamiento, pero no lo demuestra. Origen de los datos: Centro de Investigaciones Sociológicas.



# 6. Análisis exploratorios

Análisis no pre-registrados, presentados aparte y marcados como exploratorios. Pendiente.

# 7. Discusión

Pendiente de los resultados de 2026.

# 8. Conclusiones

Pendiente.

## 8.1 Limitaciones y futuras líneas de investigación

Pendiente.


# Bibliografía

Solo entran en el texto referencias comprobadas (autor, año, título, publicación y DOI) en catálogos o en las páginas de las editoriales. Las que dicen «DOI por comprobar» tienen comprobados el resto de datos.

- Alaminos, A. y Alaminos-Fernández, A. (2025). Recuerdo de voto y distorsiones analíticas: el caso español tras las elecciones generales de 2023. *Revista Española de Investigaciones Sociológicas*, (192), 27-46. https://doi.org/10.5477/cis/reis.192.27-46
- Balaguer, J. (2010). El recuerdo de voto en España. Un análisis del período 1996-2008. *Revista Internacional de Sociología*, 68(3), 637-677. https://doi.org/10.3989/ris.2008.10.17
- Bartolini, S. y Mair, P. (1990). *Identity, competition and electoral availability: The stabilisation of European electorates 1885-1985*. Cambridge University Press.
- Chiaramonte, A. y Emanuele, V. (2017). Party system volatility, regeneration and de-institutionalization in Western Europe (1945-2015). *Party Politics*, 23(4), 376-388. https://doi.org/10.1177/1354068815601330
- Gallagher, M. (1991). Proportionality, disproportionality and electoral systems. *Electoral Studies*, 10(1), 33-51. DOI por comprobar.
- Key, V. O., Jr. (1955). A theory of critical elections. *The Journal of Politics*, 17(1), 3-18. DOI por comprobar.
- Laakso, M. y Taagepera, R. (1979). «Effective» number of parties: A measure with application to West Europe. *Comparative Political Studies*, 12(1), 3-27. DOI por comprobar.
- Pavía, J. M. y Romero, R. (2024). Improving estimates accuracy of voter transitions. Two new algorithms for ecological inference based on linear programming. *Sociological Methods & Research*, 53(3), 1491-1533. https://doi.org/10.1177/00491241221092725
- Pedersen, M. N. (1979). The dynamics of European party systems: Changing patterns of electoral volatility. *European Journal of Political Research*, 7(1), 1-26. https://doi.org/10.1111/j.1475-6765.1979.tb01267.x
- Romero, R., Pavía, J. M., Martín, J. y Romero, G. (2020). Assessing uncertainty of voter transitions estimated from aggregated data. Application to the 2017 French presidential election. *Journal of Applied Statistics*, 47(13-15), 2711-2736. https://doi.org/10.1080/02664763.2020.1804842

Citadas en la estructura prevista y pendientes de comprobar antes de entrar en el texto: Burnham (1970); Dalton, Flanagan y Beck (1984).

## Fuentes de datos

- Casal Bértoa, F. (2026). *Database on WHO GOVERNS in Europe and beyond*. PSGo. https://whogoverns.eu
- Centro de Investigaciones Sociológicas. Estudios 3269, 3420 y 3584. Origen de los datos: Centro de Investigaciones Sociológicas (fechas de actualización en `docs/fuentes.md`).
- Emanuele, V. (2015). *Dataset of electoral volatility and its internal components in Western Europe (1945-2015)*. Italian Center for Electoral Studies. https://doi.org/10.7802/1112
- Gallagher, M. (2023). *Election indices dataset*. Trinity College Dublin.
- Junta Electoral Central. Resultados de las elecciones generales de noviembre de 2019 (BOE-A-2019-17344) y de julio de 2023 (BOE-A-2023-18907). Pactos de coalición electoral (copias en el Wayback Machine).
- Ministerio del Interior. Resultados electorales por mesa, Congreso de los Diputados, noviembre de 2019 y julio de 2023. Origen de los datos: Ministerio del Interior.


# Anexos

- Tabla de equivalencias de candidaturas de 2019 y 2023, con la fuente de cada asignación: `datos/equivalencias/candidaturas_2019_2023.csv`.
- Matrices de transferencias completas (lphom con los dos umbrales, CIS y diferencias): `datos/procesados/trasvases_2019_2023/`.
- Índices por provincia: `datos/procesados/indices_2019_2023/provincias.csv`.

## Anexo de reproducibilidad

Todas las cifras, tablas y gráficos del informe salen de los programas siguientes. El orden completo está en `estudio.reproducir`.

| Resultado | Programa | Fichero |
|---|---|---|
| Participación, fragmentación y desproporcionalidad (línea de base) | `estudio.indices.linea_base` | `datos/procesados/indices_2019_2023/nacional.csv` |
| Volatilidad de Pedersen y componentes | `estudio.indices.linea_base` | `datos/procesados/indices_2019_2023/volatilidad.csv` |
| H10 | `estudio.modelos.ejecutar_h10` | `datos/procesados/h10/resultados.csv` |
| Transferencias de voto 2019-2023 y comparación con el CIS | `estudio.trasvases.validacion_2019_2023` | `datos/procesados/trasvases_2019_2023/` |
| Gráficos | `estudio.graficos.figuras` | `informe/figuras/` |
| Texto y tablas de este informe | `estudio.informe.generar` | `informe/generado/` |

