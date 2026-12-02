## H7b. Escaños de la izquierda con las candidaturas agrupadas

**Datos provisionales.** Las cifras de 2026 de este apartado salen del escrutinio provisional y se recalcularán con los definitivos por mesa (regla de `docs/decisiones.md`, 02/12/2026).

**Enunciado.** Presentarse en más candidaturas reduce los escaños de la izquierda para los mismos votos.

**Regla pre-registrada.** Simulación D'Hondt por provincia, con la barrera del 3 %, sumando los votos de 2026 de las candidaturas que en 2023 iban dentro de Sumar. Se apoya si la izquierda obtiene al menos un escaño más agrupada; se refuta si no hay ningún escaño de diferencia. Determinista, sin intervalo.

**Datos y nivel.** Provincia. Candidaturas de 2026 que en 2023 iban dentro de Sumar, según la tabla de equivalencias cerrada antes de leer los votos: Frente Amplio, Podemos, Compromís: Front Valencià, Unidad del Pueblo Canario (UPC) y Drago Canarias. UPC incluye a Nueva Canarias, que en 2023 no iba en Sumar; por eso se calculan tres perímetros (`docs/desviaciones.md`, 02/12/2026).

**Resultado.** Ver Tabla @.

**Tabla @**
*H7b: escaños con las candidaturas separadas y agrupadas*

| Perímetro | Escaños izquierda (separadas) | Escaños izquierda (agrupadas) | Diferencia | Escaños Sumar 2023 (separadas) | Escaños Sumar 2023 (agrupadas) | Veredicto |
|---|---|---|---|---|---|---|
| UPC entera | 154 | 154 | 0 | 13 | 14 | refutada |
| Sin UPC | 154 | 154 | 0 | 13 | 14 | refutada |
| UPC menos el voto de NC-bc de 2023 | 154 | 154 | 0 | 13 | 14 | refutada |

Fuente: elaboración propia a partir de datos del Ministerio del Interior (resultados provisionales del 29-N, escrutinio del 99,99 % de las mesas, sin voto exterior, descargados el 02/12/2026; definitivos de 2019 y 2023).

**Veredicto (provisional): refutada.**

**Lectura.** Agrupadas, las candidaturas de Sumar 2023 ganarían un escaño, pero ese escaño lo pierde otro partido del grupo izquierda, de modo que el total del grupo no cambia. La simulación mide solo el efecto mecánico con los votos fijos: supone que todos los votos se habrían sumado, y la literatura muestra que una coalición no suma los votos de sus miembros (Gago Rivas, 2023; Gschwend y Hooghe, 2008). Es, por tanto, una cota superior del efecto.
