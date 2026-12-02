# ¿Fue el 29-N una elección crítica?

Estudio académico de las elecciones generales del 29 de noviembre de 2026, comparadas con las de julio de 2023 y noviembre de 2019, con datos públicos, un diseño pre-registrado y métodos reproducibles.

Autor: Santos García Colmena

## Resumen

La literatura llama elección crítica a la que altera de forma brusca y duradera las lealtades de voto. El estudio contrasta diez hipótesis sobre el 29-N: la movilización, la edad y el género, la vivienda, el descontento, la recomposición de la izquierda, las divisiones viejas y nuevas del voto, la excepcionalidad histórica y la disponibilidad electoral de los jóvenes. Combina los resultados oficiales por mesa del Ministerio del Interior, indicadores del INE por sección censal y encuestas del CIS. Las hipótesis, sus medidas y sus reglas de decisión se publicaron antes de ver los datos que las contrastan.

## Estado

| Parte | Estado |
|---|---|
| Pre-registro de las hipótesis | Publicado (etiqueta `v0-preregistro`) |
| Lectura y comprobación de los resultados de 2019 y 2023 | Hecha, contrastada con el BOE |
| Reparto D'Hondt, índices y volatilidad 2019-2023 | Hecho, contrastado con el BOE y con las series de Gallagher y Emanuele |
| Validación de la inferencia ecológica con 2019→2023 | Hecha (pre-registro, sección 4, paso 2) |
| H10 (CIS 3584) | Contrastada |
| Resultados de 2026 | Pendiente de abrir los datos de Interior (regla de provisionales y definitivos en `docs/decisiones.md`) |
| Resto de hipótesis | Pendientes de los datos de 2026 y del postelectoral del CIS |

Los resultados disponibles están en el borrador del informe, [informe/borrador.md](informe/borrador.md), generado por los programas del repositorio. Ninguna cifra se escribe a mano.

## Documentación

| Documento | Contenido |
|---|---|
| [docs/preregistro.md](docs/preregistro.md) | Hipótesis, medidas y reglas de decisión fijadas antes de ver los datos |
| [docs/decisiones.md](docs/decisiones.md) | Cada decisión metodológica, con su fecha y su motivo |
| [docs/desviaciones.md](docs/desviaciones.md) | Cambios respecto al pre-registro |
| [docs/fuentes.md](docs/fuentes.md) | Procedencia, fecha de descarga, huella SHA-256 y condiciones de uso de cada fuente |
| [docs/PLAN.md](docs/PLAN.md) | Plan completo del estudio |
| [docs/guia_estilo.md](docs/guia_estilo.md) | Formato y estilo del informe |
| [docs/README.md](docs/README.md) | Índice del resto de documentos |

## Estructura del repositorio

```text
.
├── README.md                este documento
├── CITATION.cff             cómo citar el estudio
├── CLAUDE.md                reglas de trabajo del repositorio
├── pyproject.toml, uv.lock  entorno de Python con versiones exactas
├── .Renviron                librería de R del proyecto
├── datos/
│   ├── originales/          descargas sin modificar (fuera de git; ver docs/fuentes.md)
│   ├── equivalencias/       tablas hechas a mano (candidaturas equivalentes entre elecciones)
│   ├── intermedios/         ficheros de trabajo regenerables (fuera de git)
│   └── procesados/          resultados tabulares que usa el informe
├── docs/                    pre-registro, decisiones, desviaciones, fuentes, plan
├── informe/
│   ├── capitulos/           texto del informe por capítulos
│   ├── generado/            tablas y texto con cifras, escritos por programa
│   ├── figuras/             gráficos, generados por programa
│   └── borrador.md          informe montado (generado)
├── notebooks/               cuadernos de exploración, numerados por sesión
├── r/                       script de R para la inferencia ecológica (lphom)
├── src/estudio/
│   ├── leer/                lectores de Interior (ancho fijo) y del CIS
│   ├── validar/             comprobaciones de coherencia de los ficheros
│   ├── escanos/             reparto D'Hondt
│   ├── indices/             participación, número efectivo, Gallagher, Pedersen
│   ├── trasvases/           armonización de secciones e inferencia ecológica
│   ├── modelos/             contraste de hipótesis (H10)
│   ├── graficos/            gráficos del informe (matplotlib)
│   ├── informe/             generación y montaje del informe
│   └── reproducir.py        punto de entrada: reproduce todos los resultados
└── tests/                   pruebas automáticas contra cifras oficiales y casos conocidos
```

## Cómo reproducir los resultados

**Requisitos.**

- Python 3.12 con [uv](https://docs.astral.sh/uv/). Las versiones exactas de las librerías están en `pyproject.toml` y `uv.lock`.
- R 4.6.2 con el paquete `lphom` 0.3.5-7 (la versión fijada en el pre-registro), para la inferencia ecológica. La librería de R del proyecto se fija en `.Renviron`.
- Unos 20 GB de memoria libre para la inferencia ecológica de Madrid y Barcelona (si no los hay, el programa agrupa esas provincias por distrito censal y lo anota).

**Datos.** Los ficheros originales no están en el repositorio. `docs/fuentes.md` da para cada uno la dirección, la carpeta de destino dentro de `datos/originales/` y su huella SHA-256 para comprobar que es el mismo fichero.

**Pasos.**

```bash
uv sync                               # crea el entorno con las versiones exactas
uv run pytest                         # comprueba los datos y el código
uv run python -m estudio.reproducir   # calcula todos los resultados y monta el informe
```

Las pruebas que necesitan un fichero original que no está se saltan en lugar de fallar.

## Fuentes de datos y condiciones de uso

- **Ministerio del Interior** (resultados electorales): reutilización permitida citando «Origen de los datos: Ministerio del Interior».
- **Centro de Investigaciones Sociológicas** (microdatos de los estudios 3269, 3420 y 3584): reutilización permitida citando «Origen de los datos: Centro de Investigaciones Sociológicas» y la fecha de la última actualización.
- **BOE**, **Gallagher** y **Emanuele**, **Casal Bértoa** (*Who Governs*) y **Junta Electoral Central**: ver `docs/fuentes.md`.

Ninguna de estas instituciones participa en el estudio ni lo respalda.

## Cómo citar

Ver [CITATION.cff](CITATION.cff).

## Licencia

Pendiente de decidir.

## Declaración

No tengo vinculación con ningún partido político ni financiación para este estudio.
