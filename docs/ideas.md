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
