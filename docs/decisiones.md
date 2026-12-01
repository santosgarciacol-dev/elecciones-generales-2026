# Decisiones

Cada decisión del proyecto con su fecha y su motivo. Las decisiones de tratamiento de datos de la sección 6.2 del plan se añadirán aquí cuando se cierren en el pre-registro.

## 30/11/2026. Decisiones abiertas de la sección 14 del plan

| N.º | Pregunta | Decisión | Motivo |
|---|---|---|---|
| 1 | Entorno | `uv` con Python 3.12. Editor: VS Code | `uv` ya está instalado y fija versiones exactas. Python 3.12 es la versión con más probabilidad de ser compatible con las librerías previstas (por comprobar al instalar cada una) |
| 2 | Nombre y visibilidad | Repositorio `elecciones-generales-2026`, público desde la E0 | El pre-registro con fecha pública puede comprobarlo cualquiera |
| 3 | Elecciones del núcleo | Noviembre de 2019, julio de 2023 y noviembre de 2026. Abril de 2019 y 2016 solo en la serie histórica | Menos seccionados y postelectorales que armonizar |
| 4 | Inferencia ecológica | Script corto en R con el paquete `lphom` | Es el método publicado, usado tal cual. Programarlo en Python queda como posible ampliación, validada contra `lphom` |
| 5 | Unidad mínima | Los datos se cargan y se guardan por mesa. El análisis se hace por sección | La mesa permite los controles de la sección 6.4. Los indicadores del INE están por sección |
| 6 | Formato del informe | Sin decidir. Las entregas van en Markdown. El formato del informe se elige cuando se decida si es TFM | No afecta a nada hasta la E9 |
| 7 | Firma | Nombre completo desde la E0. Enlace desde LinkedIn a partir de la E1 | La autoría da valor al pre-registro. El enlace espera a que haya resultados |
| 8 | Material del máster | Se copia en `material_master/` la documentación de Programación Python, Python avanzado, Estadística y los módulos siguientes según lleguen | Las piezas siguen primero las herramientas y convenciones de los profesores |

Nota: la sección 10.1 del plan llama `estudio-29n/` a la carpeta raíz. El nombre elegido es `elecciones-generales-2026`.

## 01/12/2026. Discrepancia entre los ficheros de mesa y los totales oficiales de 2023

**Qué se encontró.** En los resultados del Congreso de julio de 2023 de Interior (`02202307_MESA.zip`), la suma de las mesas (ficheros 09 y 10) coincide con los totales provinciales (ficheros 07 y 08) en 50 de las 52 circunscripciones. En dos no coincide:

- Toledo: los votos de 7 candidaturas, los blancos, los nulos y el total de votos a candidaturas (384.764 en las mesas frente a 384.589 en el total provincial, 175 votos de diferencia, un 0,05 %).
- Cantabria: los votos en blanco (4 de diferencia) y los nulos (12).

Los totales provinciales (07 y 08) coinciden con el resultado oficial publicado por la Junta Electoral Central en el BOE (BOE-A-2023-18907). Su única corrección posterior (BOE-A-2023-19537) afecta al Senado en Madrid, no a estas cifras. Los ficheros 09 y 10 son coherentes entre sí en las 60.366 mesas. No se sabe por qué difieren de los totales oficiales.

**Decisión.**

1. Escaños y totales oficiales: se usan los totales provinciales de los ficheros 07 y 08, que coinciden con el BOE.
2. Análisis por sección (H1, H2, H5, H8b, H9): se usan los datos de mesa tal como vienen, porque son la única fuente con ese detalle.
3. No se modifican las mesas para que cuadren con el total oficial: no se sabe en qué mesas está la diferencia.

**Motivo.** La diferencia es demasiado pequeña para alterar ningún resultado por sección, y excluir dos provincias enteras haría perder más información de la que protege. La discrepancia se informa en el notebook `notebooks/03_leer_mesas_2023.ipynb` y en el informe.

La misma comprobación se repetirá con 2019 y 2026.
