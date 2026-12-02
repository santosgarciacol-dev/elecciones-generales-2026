# Ideas

Propuestas que no están en el plan. Las decide Santos. Cada una dice de dónde sale, qué aportaría y su estado.

## 1. Probabilidad de votar a cada partido

- **De dónde sale:** la pregunta P6 del estudio 3584 del CIS (preelectoral de 2026) pide a cada entrevistado la probabilidad, de 0 a 10, de votar a cada partido (variables `PROBPARTIDOS_1`, `PROBPARTIDOS_2`…). En inglés se llama *propensity to vote* (PTV).
- **Qué aportaría:** mide cuántos partidos considera cada votante, no solo a cuál vota. Permite estimar la disponibilidad electoral (votantes que consideran más de un partido) y qué pares de partidos compiten por los mismos votantes. Puede servir para distinguir realineamiento de desalineamiento (plan, sección 3.3).
- **Límite:** por ahora solo está en el estudio de 2026. No se ha comprobado si los postelectorales de 2019, 2023 o 2026 la incluyen, así que no hay comparación en el tiempo.
- **Referencias:** citadas de memoria, por comprobar. Van der Eijk y Franklin sobre la medida; Bartolini y Mair (1990) sobre la disponibilidad electoral.
- **Estado:** aceptada el 30/11/2026. Entra como hipótesis H10 del pre-registro, centrada en si los jóvenes disponibles cruzan de bloque.

## 2. Índice de institucionalización del sistema de partidos (PSI)

- **De dónde sale:** Chiaramonte y Emanuele (2019), resumido en `docs/bibliografia_emanuele.md` (nota de lectura de la sesión de escritorio, 02/12/2026). Combina la volatilidad de tres elecciones seguidas en un solo índice, con un umbral de 85 para separar los sistemas institucionalizados de los que no lo están.
- **Qué aportaría:** pasar de una elección suelta a una secuencia, que es lo que exige la literatura para hablar de desinstitucionalización (y lo que el plan ya reconoce en la sección 3.2). Se podría calcular para 2023 y para 2026.
- **Límite:** necesita los datos de abril de 2019, que no están descargados. La fórmula exacta hay que leerla en el artículo antes de programarla.
- **Estado:** propuesta del 02/12/2026, pendiente de decisión.

## 3. Volatilidad de bloque y saliencia del bloque

- **De dónde sale:** Emanuele, Marino y Angelucci (2020), resumido en `docs/bibliografia_emanuele.md`. La volatilidad de bloque es el cambio neto entre bloques; la saliencia del bloque, la parte de la volatilidad total que pasa de un bloque a otro.
- **Qué aportaría:** desarrolla la medida «Pedersen total y entre bloques» que ya está en el plan (sección 3.4) y ayuda a separar realineamiento (cambio entre bloques) de recomposición de la oferta (cambio dentro de cada bloque). Un cálculo de comprobación de la otra sesión, con bloques provisionales, da 2,5 de 17,5 puntos entre bloques de 2019 a 2023.
- **Límite:** tiene que usar los bloques del pre-registro (sección 6.2.3 del plan), no los provisionales de esa comprobación.
- **Estado:** propuesta del 02/12/2026, pendiente de decisión.

## 4. Validación externa de la inferencia ecológica de 2023 a 2026

- **De dónde sale:** propuesta de la sesión de escritorio (02/12/2026), a partir de la pregunta de Santos sobre cómo poner a prueba el modelo con datos futuros. El plan (sección 3.5) ya habla de «tres estimaciones independientes de los trasvases, comparadas celda a celda», y H1 usa como fuentes la inferencia ecológica, el preelectoral 3584 y el postelectoral de 2026.
- **Qué aportaría:** comparar la matriz de `lphom` de 2023 a 2026 (por provincia y sumada) con dos encuestas independientes: el preelectoral 3584 (recuerdo de 2023 frente a intención de voto) y el postelectoral de 2026 del CIS, cuando se publique. Con las mismas medidas que en 2019→2023 (`docs/decisiones.md`, punto 7: media de las diferencias absolutas ponderada por el tamaño de cada fila, sin las bajas del censo, con la matriz completa y el resumen). Es la prueba de verdad del método en la elección que importa.
- **Qué habría que fijar antes de abrir los datos de 2026:** la correspondencia de categorías del 3584 y del postelectoral, el peso (el 3584 tiene `PESO`, `PESOCCAA` y `PESOPROV`) y que se publica salga como salga. Si se acepta, se deja escrito como entrada fechada en `docs/desviaciones.md` o como añadido al pre-registro antes de ver los datos.
- **Límite:** en parte ya está cubierta por H1, que compara las tres fuentes para una cantidad concreta (la ganancia de Vox desde la abstención). Esta idea compara la matriz entera.
- **Estado:** aceptada el 02/12/2026. Reglas fijadas en `docs/desviaciones.md` (entrada del 02/12/2026) antes de abrir los datos de 2026.

## 5. Robustez de la inferencia ecológica con datos provisionales frente a definitivos

- **De dónde sale:** propuesta de la sesión de escritorio (02/12/2026).
- **Qué aportaría:** si Interior publica provisionales por mesa (la web de 2026 tiene un apartado «Resultados de mesa», hoy vacío), estimar `lphom` de 2023 a 2026 con ellos, repetir con los definitivos e informar de las diferencias celda a celda. Mediría si se puede adelantar el análisis con provisionales sin cambiar las conclusiones.
- **Límite:** no es una validación del modelo, y así debe decirse: provisionales y definitivos apenas difieren (sobre todo por el voto exterior, que no tiene sección), así que la comparación mide robustez, no acierto. Si solo hay datos por municipio, habría que valorar si compensa hacerlo a ese nivel.
- **Estado:** propuesta del 02/12/2026, pendiente de decisión.

## 6. Comprobación de la inferencia ecológica con los algoritmos tslphom y nslphom

- **De dónde sale:** Pavía y Romero (2024, *Sociological Methods & Research*, 53(3), 1491-1533, https://doi.org/10.1177/00491241221092725) proponen dos algoritmos de programación lineal que, en casi 500 elecciones con matriz real conocida, son más precisos que el algoritmo de referencia de `lphom`. Están en el mismo paquete `lphom` (funciones `tslphom` y `nslphom`).
- **Qué aportaría:** repetir la estimación de 2019→2023 (y después la de 2023→2026) con esos algoritmos y comparar las matrices con las de `lphom`. Si coinciden, refuerza la estimación; si no, delimita su incertidumbre.
- **Límite:** el pre-registro fija `lphom` con la opción `raw`. Esto solo sería una comprobación de sensibilidad, que no cambia ningún veredicto. Habría que comprobar antes su consumo de memoria con las provincias grandes.
- **Estado:** propuesta del 02/12/2026, pendiente de decisión.

## Exploratorio realizado: convergencia territorial de la participación (02/12/2026)

- **De dónde sale.** Del mandato de Santos del 02/12/2026 (hacer el proyecto «lo más interesante posible y original»), aplicado con los provisionales por municipio. No estaba pre-registrado: va en el capítulo de análisis exploratorios.
- **Qué hace.** Compara la participación sobre el CER de cada municipio en 2023 (definitivos, sin CERA) y en 2026 (provisionales), por tramo de tamaño y por quintil de renta neta media por hogar del Atlas de renta del INE (2023). Código: `src/estudio/exploratorio/participacion_municipal.py`.
- **Primer resultado, provisional y descriptivo, sobre municipios:**
  - en 2023, los municipios pequeños votaban más (75,7 % por debajo de 1.000 habitantes, frente a 68,9 % entre 20.000 y 100.000);
  - en 2026, la participación se iguala en torno al 79-81 % en todos los tramos;
  - el salto crece con la renta media del municipio: +6,0 puntos en el quintil más bajo y +9,8 en el más alto.
- **Límite.** Son municipios, no personas (falacia ecológica). Los indicadores de renta son de 2023. Lo que diga de las personas solo puede venir del CIS.
- **Estado.** Hecho como exploratorio. Si Santos quiere convertirlo en contraste, tendría que pre-registrarse antes de los definitivos por sección.

## Exploratorios realizados el 03/12/2026 con los provisionales de 2026

Mandato de Santos: hacer los seis análisis propuestos («hasta acabar las 6, no me preguntes»). Ninguno estaba pre-registrado como contraste: van en el capítulo de exploratorios.

1. **Volatilidad entre bloques y saliencia de la división izquierda-derecha** (Bartolini y Mair, 1990; Emanuele, Marino y Angelucci, 2020). Código: `src/estudio/indices/bloques.py`.
   - Bloques de H7 del pre-registro. Para 2019, Cs y Navarra Suma a la derecha, con sensibilidad Cs fuera de los bloques.
   - **2023→2026: 5,32 de 10,23 puntos cruzan de bloque (saliencia 0,52).** La derecha pasa del 46,0 % al 51,3 %.
   - **2019→2023:** con Cs en la derecha, la saliencia es de 0,15. Con Cs fuera de los bloques, de 0,54. Esa conclusión depende de la asignación de Cs; la de 2023→2026, no.
2. **Institucionalización (PSI) e innovación** (Chiaramonte y Emanuele, 2019; Emanuele y Chiaramonte, 2018). Código: `src/estudio/indices/institucionalizacion.py`.
   - PSI de 2026: 92,3. Solo 2015 baja del umbral de 85 (84,9).
   - Innovación de 2026: 4,6 % (SALF, Adelante Andalucía y BNG cruzan el 1 %). En 2015 fue del 26,8 %.
3. **Provisional frente a definitivo en 2023.** Código: `src/estudio/exploratorio/provisional_definitivo_2023.py`.
   - Pedersen entre versiones: 0,05. Diferencia máxima: 0,02 puntos.
   - Un escaño de Madrid pasa del PSOE al PP con el voto exterior.
   - Implica que los veredictos provisionales de 2026 (H9, H7b) tienen margen de sobra. Algún escaño suelto puede cambiar.

## Exploratorio realizado: avance de H1 y H7a por municipios (03/12/2026)

- **De dónde sale.** Pieza 3 de los análisis con los provisionales. No está pre-registrado. El contraste de H1 y H7a sigue siendo por secciones y con los definitivos.
- **Qué hace.**
  - `lphom` 0.3.5-7 con `new_and_exit_voters = "raw"`, una estimación por provincia, y las matrices de votos se suman.
  - Unidades: 8.130 municipios.
  - Origen: julio de 2023, definitivos de mesa sumados por municipio, sin CERA.
  - Destino: noviembre de 2026, provisionales de la web de Interior por municipio, descargados el 02/12/2026.
  - Código: `src/estudio/trasvases/municipal_2023_2026.py`.
- **Tratamientos.**
  - Se quita el 25909 (censo 2026 = 0, mesa sin transmitir).
  - Usansolo (48916, segregado de Galdakao) se suma a Galdakao (48036).
  - En 2023, IZQUIERDA = Sumar. En 2026, IZQUIERDA = grupo B «SUMAR+NC» y PP = grupo B «PP+UPN». NC-bc y UPN de 2023 quedan en TERRITORIAL.
  - Ninguna provincia se agrupa.
- **Resultado, provisional y sin intervalos:**
  - H1: proporción de 0,69 (ganancia neta desde la no votación de 1.045.097 votos sobre un aumento neto de Vox de 1.521.112).
  - H7a: entre 0,37 (TERRITORIAL no cuenta como izquierda) y 0,80 (cuenta entera).
  - HETe mediano por provincia: 5,5.
- **Contraste con la encuesta.** La fuente 3584 da 0,37 para H1. La diferencia entre fuentes es justo lo que el pre-registro resuelve exigiendo dos fuentes coincidentes. La encuesta mide intención de voto en octubre de 2026; `lphom` mide saldos entre municipios con supuesto de homogeneidad.
- **Límites.**
  - Sin bootstrap.
  - Unidades grandes, con sesgo de agregación: Madrid y Barcelona son una unidad cada una.
  - Ceuta y Melilla tienen una sola unidad y su matriz está indeterminada.
  - TERRITORIAL mezcla grupos de H7.
  - Hay soluciones de esquina (IZQUIERDA→PSOE = 0 en varias provincias).
  - Es un análisis de municipios, no de personas.
- **Estado.** Hecho como exploratorio. No adelanta ningún veredicto.

## Exploratorio realizado: geografía del voto por municipio y distrito (03/12/2026)

- **Qué hace.** Cambio de 2023 a 2026 de la participación y del porcentaje de PP, PSOE, Vox, izquierda del PSOE y SALF, por municipio (8.130) y por distrito de las siete ciudades con distritos (92). Resúmenes por tamaño, renta, porcentaje de población de 65 y más años y porcentaje de población española. Mapas por municipio. Código: `src/estudio/exploratorio/geografia_voto.py`.
- **Primer resultado, provisional y sobre municipios:**
  - Vox sube en todos los tramos de tamaño (+3,8 puntos en el total ponderado), menos en las ciudades de más de 500.000 electores (+2,0) y en el quintil de renta más alto (+2,8);
  - la izquierda del PSOE baja en todos los tramos (−5,3);
  - en los municipios más envejecidos la participación apenas sube (+2,3).
- **Una pregunta abierta.** El cambio de participación por renta va en sentidos opuestos según la unidad. Entre municipios sube con la renta. Entre los distritos de las grandes ciudades, baja (+10,4 en los quintiles bajos frente a +7,5 en el alto). Es un ejemplo del problema de la unidad de análisis (MAUP; Openshaw, 1984, en la bibliografía del plan, por comprobar). Merece analizarse con las secciones definitivas.
- **Pendiente:** repetirlo con los definitivos y por sección. Buscar una tabla del INE con la edad año a año por municipio, para no estimar los 18-19 años.
