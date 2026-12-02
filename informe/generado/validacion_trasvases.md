## Validación de la inferencia ecológica con noviembre de 2019 a julio de 2023

**Qué es y por qué se hace.** El pre-registro (sección 4, paso 2) obliga a aplicar el método de inferencia ecológica a 2019→2023 y compararlo con el postelectoral de 2023 del CIS antes de usarlo en 2023→2026, y a publicar el resultado salga como salga. La inferencia ecológica estima cuántos votantes de cada opción en 2019 votaron a cada opción en 2023 a partir de los resultados por sección, sin datos individuales.

**Método.** `lphom` 0.3.5-7 (Romero, Pavía, Martín y Romero, 2020), opción `new_and_exit_voters = "raw"`, con 35.323 unidades territoriales (secciones censales armonizadas entre las dos elecciones con un umbral de cambio de censo del 20 %). Se estima una matriz por provincia y se suman los votos estimados. En 2 provincias (08, 28) las unidades se agruparon por distrito censal por falta de memoria. Las decisiones están en `docs/decisiones.md` (02/12/2026).

**Comparación.** Para cada opción de 2019, el reparto de sus votantes en 2023 según `lphom` frente al declarado en el estudio 3420 del CIS (recuerdo de voto de 2019 y voto de 2023, ponderado con `PESO`). La columna de bajas del censo de `lphom` se quita, porque una encuesta no la observa, y sus filas se recalculan sin ella. Resumen fijado antes de ver los datos: media de las diferencias absolutas en puntos, ponderada por el tamaño de cada opción de 2019.

**Resultado.** La diferencia media es de 5,4 puntos con el umbral del 20 % y de 5,4 con el del 10 % (sensibilidad). El destino más frecuente de cada opción de 2019 es el mismo en las dos fuentes en 9 de las 10 opciones comparadas (Tabla @ y las dos siguientes), y las mayores diferencias están en Otros en 2019 → Otros en 2023 (62,4 % según lphom frente a 25,2 % según el CIS); Abstención en 2019 → Abstención en 2023 (89,3 % según lphom frente a 53,1 % según el CIS); Cs en 2019 → PP en 2023 (85,1 % según lphom frente a 61,7 % según el CIS).

**Tabla @**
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

**Tabla @**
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

**Tabla @**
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

**Gráfico @**
*Diferencia entre lphom y el CIS 3420 en la matriz de transferencias (puntos porcentuales)*

![Diferencia entre lphom y el CIS](../figuras/diferencias_trasvases_2019_2023.png)

Fuente: elaboración propia a partir de datos del Ministerio del Interior (resultados por mesa de noviembre de 2019 y julio de 2023) y del estudio 3420 del Centro de Investigaciones Sociológicas (actualización del 07-11-2023). Rojo: lphom estima una transferencia mayor que la declarada en el CIS; azul: menor. Se etiquetan las celdas con 5 puntos o más.

**Lectura.** La comparación no mide el error de `lphom`, porque el CIS no es una referencia sin error. Los autores del método advierten que, por la poca fiabilidad de las respuestas retrospectivas, comparar sus estimaciones con encuestas no es una forma válida de validarlas (Romero et al., 2020). El recuerdo de voto acumula errores con el paso del tiempo y tiende a reconstruirse a partir de la intención de voto presente (Balaguer, 2010), y en 2023 el recuerdo de voto al PP y a Vox difiere de forma significativa de los resultados (Alaminos y Alaminos-Fernández, 2025). La diferencia observada es, por tanto, una discrepancia entre dos fuentes con errores distintos. Como medida interna, `lphom` da un índice de heterogeneidad (HETe) que resume cuánto se separan las secciones del supuesto de homogeneidad; su mediana entre provincias es 10,21. En la aplicación de los autores a la elección presidencial francesa de 2017, el HETe fue de 4,21 (Romero et al., 2020), lo que indica que en este caso el supuesto se cumple peor. Pavía y Romero (2024) proponen dos algoritmos más precisos que `lphom` en elecciones con matriz real conocida; el pre-registro fija `lphom`, y su uso como comprobación queda como posible ampliación.
