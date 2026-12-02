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

<!-- incluir: validacion_trasvases.md -->

## 3.4 Limitaciones de los datos

Pendiente de redacción a partir de `docs/decisiones.md` y `docs/desviaciones.md`.
