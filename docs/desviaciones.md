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
