# Desviaciones respecto al pre-registro

Cada cambio en hipótesis, umbrales, medidas o decisiones de tratamiento hecho después de la etiqueta `v0-preregistro`, con su fecha, qué cambia y por qué.

## 01/12/2026. Datos de mesa de 2023 que no cuadran con el total oficial

- **Qué cambia:** el pre-registro (sección 2) dice que se usan los datos oficiales de Interior. En Toledo y Cantabria, los ficheros de mesa de 2023 difieren ligeramente del resultado oficial del BOE: 175 votos a candidaturas en Toledo (un 0,05 %) y 16 votos entre blancos y nulos en Cantabria. Para los análisis por sección se usarán esos datos de mesa tal como vienen. Para escaños y totales, los totales provinciales, que sí coinciden con el BOE.
- **Por qué:** los datos de mesa son la única fuente con detalle por sección, y la diferencia es demasiado pequeña para alterar los resultados. No cambia ninguna hipótesis, umbral ni medida. Se apunta aquí porque es una decisión de tratamiento tomada después de ver los datos.
- **Detalle:** `docs/decisiones.md`, entrada del 01/12/2026.

## 02/12/2026. Añadido: validación externa de la inferencia ecológica de 2023 a 2026

- **Qué cambia:** se añade un análisis que el pre-registro no tenía como tal: comparar la matriz completa de transferencias de 2023 a 2026 estimada con `lphom` con dos encuestas independientes. Concreta lo que el plan anunciaba en la sección 3.5 («tres estimaciones independientes de los trasvases, comparadas celda a celda»). Es la idea 4 de `docs/ideas.md`, aceptada por Santos el 02/12/2026. No cambia ninguna hipótesis, umbral ni veredicto: H1 sigue igual.
- **Cuándo se fija:** antes de abrir ningún resultado de 2026 por provincia, municipio, sección o mesa, y antes de abrir los datos del 3584 y del postelectoral de 2026.
- **Reglas:**
  1. **Inferencia ecológica.** Las mismas que en 2019→2023 (`docs/decisiones.md`, entrada «Inferencia ecológica de noviembre de 2019 a julio de 2023: preparación», puntos 1 a 9): `lphom` 0.3.5-7 con `new_and_exit_voters = "raw"`, una estimación por provincia sumada después, secciones armonizadas entre 2023 y 2026 con el umbral del 20 % (sensibilidad con el 10 %) y agrupación por distrito censal solo si R se queda sin memoria, con el motivo anotado. Con los datos definitivos por mesa.
  2. **Categorías.** Las de H3: PP, PSOE, Vox, izquierda del PSOE, partidos de ámbito territorial, otros, en blanco y nulo, y abstención (más los nuevos electores en el origen). En 2023, izquierda del PSOE = Sumar. En 2026, las candidaturas que la tabla de equivalencias 2023-2026 (versión B) designe como continuadoras de Sumar de 2023; la tabla se cierra antes de abrir los datos de 2026 por sección, como ya exige H7. Ámbito territorial: la misma regla mecánica (candidatura que solo se presenta en una comunidad autónoma).
  3. **Encuestas.**
     - Preelectoral 3584: recuerdo de voto de 2023 frente a intención de voto directa en 2026. Las variables exactas se identifican en la sintaxis `ES3584` (ya leída) antes de abrir los datos y se apuntan en `docs/decisiones.md`.
     - Postelectoral del CIS de 2026: recuerdo de voto de 2023 frente a voto declarado en 2026.
     - Peso: `PESO` (nacional) en los dos, porque la comparación es nacional.
     - Tratamiento de respuestas: «no votó» = abstención; «no tenía edad» en 2023 = nuevos electores; «no recuerda», «no sabe», «no contesta» e indecisos quedan fuera; en el 3584, «no votará» = abstención.
  4. **Medida.** La misma que en 2019→2023: para cada opción de 2023, el reparto de sus votantes en 2026 según `lphom` frente al de cada encuesta; resumen = media de las diferencias absolutas en puntos, ponderada por el tamaño de cada opción de 2023. Las bajas del censo no se comparan (no aparecen en una encuesta). Sin umbral de aprobado.
  5. **Publicación.** Se publican la matriz completa de cada fuente, las diferencias y el resumen, salga como salga. Si el postelectoral de 2026 no se ha publicado al cerrar la entrega correspondiente, la comparación con él queda pendiente y se dice así.
- **Por qué:** la validación de 2019→2023 prueba el método en una elección anterior. Esta lo prueba en la elección que estudia el trabajo, con dos fuentes independientes, y con reglas cerradas antes de ver los datos para que el resultado no pueda influir en cómo se compara.

## 02/12/2026. H7b: tres variantes del perímetro de Unidad del Pueblo Canario

- **Qué cambia.** H7b se calcula con tres tratamientos de Unidad del Pueblo Canario (UPC), que incluye a Nueva Canarias (NC-bc). NC-bc se presentó sola en 2023 y no iba en Sumar:
  1. «entera»: UPC se suma entera;
  2. «sin_upc»: UPC no se suma;
  3. «menos_nc»: a UPC se le restan los votos de NC-bc de 2023 en Las Palmas (42.430) y Santa Cruz de Tenerife (3.165), con un mínimo de 0, y solo el resto se suma.
- **Veredicto.** Solo cuenta si las tres variantes coinciden. Si no, el veredicto es «no concluyente».
- **Cuándo se fija.** Después de ver el resultado provisional con UPC entera (0 escaños de diferencia). Por eso va aquí.
- **Resultado provisional.** Las tres variantes dan 0 escaños de diferencia para la izquierda: **refutada en las tres**. Agrupadas, las candidaturas de Sumar 2023 pasan de 13 a 14 escaños, pero el escaño sale de otro partido del grupo izquierda.
- **Por qué.**
  - La literatura avisa de que una coalición no suma los votos de sus miembros. Gago Rivas (2023, *Revista Internacional de Sociología*, 81(3), e235, doi:10.3989/ris.2023.81.3.22.00660, p. 3) estudia Unidos Podemos en 2016. Gschwend y Hooghe (2008, *European Journal of Political Research*, 47(5), 556-577, doi:10.1111/j.1475-6765.2008.00787.x, pp. 557-559) describen la deserción de los votantes de los socios pequeños. Benoit (2002, *Electoral Studies*, 21(1), 35-46, doi:10.1016/S0261-3794(00)00033-0; leído solo el resumen) muestra que, sin el efecto psicológico, el efecto mecánico se sobreestima.
  - Por tanto, H7b mide **solo el efecto mecánico de D'Hondt con los votos fijos**, una cota superior, y así se informará.
  - Las tres variantes evitan que el veredicto dependa de cómo se trata un socio que no estaba en el perímetro de 2023.

## 02/12/2026. Tabla de equivalencias de 2023 a 2026: comprobación con los pactos oficiales

- **Qué se ha hecho.** La tabla se cerró con la prensa porque no se podían leer los pactos oficiales. El 02/12/2026 se leyeron los pactos de coalición de la Junta Electoral Central, después de ver los datos provisionales. Están en `datos/originales/jec/pactos_coalicion_2026/`, con los firmantes en el LEEME.
- **Resultado.** **No hay que cambiar ninguna asignación.**
  - Frente Amplio: IU, Movimiento Sumar, Catalunya en Comú, Más Madrid, CHA, Izquierda Asturiana, Recortes Cero, Batzarre, Verdes Equo, Iniciativa del Pueblo Andaluz y Somos Partido Progresista. Podemos no firma.
  - Compromís: Front Valencià incluye a Podemos, EUPV, ERPV y Recortes Cero.
  - UPC: NC-bc, Podemos, Movimiento Sumar e IU Canaria.
  - La candidatura de Ceuta «PODEMOS (PAZ,CASA Y TRABAJO)» es de la agrupación de Podemos (lista de candidaturas de Interior).
  - La coalición ERC-EH Bildu es solo para el Senado: no hay EH Bildu-ERC al Congreso en Navarra. La regla de territorio no se llega a aplicar.
  - D21 incluye a Ciudadanos. Cs no se presentó en 2023, así que D21 sigue siendo nueva en las dos versiones.
- **Matiz que no cambia nada.** En la versión A, Frente Amplio continúa a SUMAR aunque incorpora a Recortes Cero, que en 2023 se presentó sola (0,03 % de los votos). Según la regla A de la tabla, eso no rompe la continuidad, y el efecto en Pedersen es despreciable.

## 03/12/2026. H2, sensibilidad municipal: estimación del grupo de 18 a 34 años

- **Qué cambia.** El pre-registro prevé repetir H2 por municipio como sensibilidad, pero el INE solo publica la edad por municipio en grupos de cinco años.
  - **Variable de interés:** el porcentaje de 18 a 34 años, estimado como la población de 20 a 34 más 2/5 de la de 15 a 19.
  - **Además se informa** el porcentaje de 20 a 34 años, que se mide sin estimar.
  - **Fuente:** INE, Censo anual de población a 1 de enero de 2026, operación 463.
- **Cuándo se fija.** Al construir la variable, mientras se calculaba la sensibilidad (03/12/2026). No se puede garantizar que fuera antes de ver el coeficiente: por eso se informan las dos.
- **Resultado (provisional, sobre municipios).**
  - 18 a 34 estimado: +1,57 puntos [0,39; 2,75] por cada 10 puntos más de población de 18 a 34 años. Con la regla de H2, «apoya».
  - 20 a 34 medido: +1,06 [−0,35; 2,47]. Con la regla de H2, «no concluyente».
  - **La sensibilidad no es robusta** a la definición del grupo de edad.
- **Lo que no cambia.** El veredicto de H2 se decide por sección con los resultados definitivos.
