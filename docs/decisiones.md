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

## 02/12/2026. Reparto de escaños por la ley D'Hondt

El reparto se programa en `src/estudio/escanos/dhondt.py` siguiendo el artículo 163 de la LOREG (texto consolidado del BOE, consultado el 02/12/2026):

- Barrera del 3 % sobre los votos válidos de la circunscripción (votos a candidaturas más votos en blanco, art. 96.5). La comparación se hace con números enteros para que el 3 % justo cuente como dentro («al menos el 3 por 100»).
- Empate de cocientes: el escaño va a la candidatura con más votos totales (art. 163.1.d).
- Ceuta y Melilla: la ley elige a la candidatura más votada (art. 163.2). Con un solo escaño, D'Hondt da el mismo resultado, así que se usa la misma función.
- Los datos de entrada son los totales provinciales oficiales (ficheros 07 y 08), según la decisión del 01/12/2026.

**Decisión.** Si dos candidaturas empatan en cociente y en votos totales por el último escaño, la función se detiene con un error en lugar de asignar el escaño.

**Motivo.** En ese caso la ley manda un sorteo (art. 163.1.d), que un programa no puede sustituir. Detenerse evita dar como resultado un reparto que la ley no establece. En julio de 2023 no se da ningún empate de este tipo: el reparto calculado coincide con los escaños oficiales en las 52 provincias (`tests/test_dhondt.py`). Si apareciera en una simulación, se informará del empate en lugar de resolverlo.

## 02/12/2026. Cálculo de los índices de participación, número efectivo y Gallagher

Funciones en `src/estudio/indices/` (`basicos.py` con las fórmulas y `por_territorio.py` con su aplicación a las tablas de Interior).

**Decisiones.**

1. **Participación sobre el CER.** Se calcula con los totales oficiales de cada provincia (fichero 07, que incluyen el CERA) menos las filas del CERA del fichero 09. Así se respeta la decisión del 01/12/2026 de usar los totales provinciales oficiales. Votantes = votos en blanco + nulos + votos a candidaturas.
2. **Base de los porcentajes del número efectivo y de Gallagher:** la suma de los votos a candidaturas, sin votos en blanco. Es el criterio que describe Gallagher en las notas de su serie de índices (`docs/fuentes.md`), con la que se compararán los resultados de noviembre de 2019.
3. **Total de España:** cada candidatura se suma a su cabecera nacional (campo del fichero 03). El PSC y el resto de federaciones socialistas cuentan como PSOE; las listas territoriales de SUMAR, como SUMAR. El BOE da el PSC aparte del PSOE; el resto de cifras por candidatura coincide con el BOE (`tests/test_indices.py`).
4. **Escaños:** los oficiales del fichero 08, que coinciden con el reparto D'Hondt propio en las 52 provincias.
5. **Divisiones entre 0:** las funciones no las evitan. Un censo de 0 o una lista vacía son errores en los datos y deben detener el cálculo, no producir un 0.

**Motivo.** Los criterios 2 y 3 hacen comparables las cifras propias con la serie de Gallagher y con la literatura, que tratan a PSOE y PSC como un solo partido. Para 2023 no hay cifra publicada de Gallagher: los índices se comprueban con casos de resultado conocido y con Toledo calculado a mano.

## 02/12/2026. Censo de los ficheros de mesa de noviembre de 2019

Al pasar a noviembre de 2019 las comprobaciones de 2023 (`tests/test_2019.py`):

- Los votos (por candidatura, en blanco y nulos) de las mesas coinciden con los totales provinciales en las 52 provincias.
- El censo de escrutinio de las mesas difiere del total provincial (fichero 07) en 46 provincias. En total, 37.002.468 electores en las mesas frente a 37.001.379 en los totales provinciales: 1.089 de diferencia (un 0,003 %). Las mayores, Navarra (+570) y Badajoz (−145). No se sabe a qué se debe.

**Decisión.** La misma que para 2023 (entrada del 01/12/2026): el censo y los votantes de la participación salen de los totales provinciales del fichero 07, menos las filas del CERA del fichero 09. Los análisis por sección usan el censo de las mesas tal como viene, sin corregirlo.

**Motivo.** Es la regla ya fijada para 2023, aplicada igual a 2019. Calculada con el censo de las mesas, la participación sin CERA de cada provincia cambiaría como mucho 0,08 puntos (Navarra).

## 02/12/2026. Tabla de equivalencias de candidaturas y volatilidad de Pedersen (noviembre de 2019 a julio de 2023)

Tabla hecha a mano en `datos/equivalencias/candidaturas_2019_2023.csv`: una fila por candidatura nacional (código de cabecera nacional) con el 0,1 % de los votos o más en alguna de las dos elecciones, y una nota que justifica cada asignación. Cálculo en `src/estudio/indices/volatilidad.py`.

**Decisiones.**

1. **Dos versiones** (sección 6.2 del plan):
   - A, estricta: una candidatura solo continúa a otra si es el mismo partido o la misma coalición, aunque cambie el nombre. Las coaliciones nuevas son partidos nuevos.
   - B, continuación: una candidatura continúa a todas las de la elección anterior cuyos partidos contiene, y se suman sus votos.
2. **SUMAR 2023.** A: partido nuevo. B: continúa la suma de Unidas Podemos, En Comú Podem, En Común-Unidas Podemos, Más País-Equo, Más País y Més Compromís.
3. **CCa y NC-bc 2023.** A: nuevos. B: su suma continúa la coalición CCa-PNC-NC de 2019.
4. **Navarra Suma 2019** (coalición de UPN, PP y Cs). A: desaparece y UPN 2023 es nuevo. B: se asigna entera a UPN. Exagera la caída de UPN, porque en 2023 el PP se presenta aparte, pero no hay forma limpia de repartir los votos de la coalición entre sus partidos.
5. **PDeCAT 2023:** nuevo en las dos versiones (en 2019 iba dentro de JxCAT-JUNTS: es una escisión, no una suma).
6. **Cs y PRC:** no se presentan en 2023, desaparecen en las dos versiones.
7. **Candidaturas con menos del 0,1 % en las dos elecciones:** no entran en la tabla y cuentan como nuevas o desaparecidas. Suman menos del 1 % de los votos en cada elección.
8. **Base de los porcentajes:** votos a candidaturas, como en el número efectivo y Gallagher.

**Resultado.** Volatilidad nacional de noviembre de 2019 a julio de 2023: 30,68 (A) y 17,51 (B).

**Pendiente.** La composición de las coaliciones (SUMAR, Navarra Suma, PDeCAT en JxCAT) está anotada de conocimiento general y marcada en la tabla como «por comprobar con fuente antes del informe». La referencia Bartolini y Mair (1990) del plan está citada de memoria. No hay cifra publicada comprobada de Pedersen entre estas dos elecciones con las que comparar.

## 02/12/2026. Comparación de la volatilidad de 2019 a 2023 con Emanuele

Fuentes en `docs/fuentes.md` (Emanuele y *Who Governs*). Función nueva `descomponer_volatilidad` en `src/estudio/indices/volatilidad.py`, que divide Pedersen en los tres componentes de Emanuele con su umbral del 1 % del voto nacional: regeneración (partidos que entran o salen del sistema), alteración (partidos por encima del 1 % en las dos elecciones) y otros (por debajo del 1 % en las dos).

**Resultado.** Versión B de noviembre de 2019 a julio de 2023:

| | Regeneración | Alteración | Otros | Total |
|---|---|---|---|---|
| Emanuele | 3,75 | 12,3 | 1,05 | 17,1 |
| Este estudio | 3,74 | 12,30 | 1,47 | 17,51 |

Regeneración y alteración coinciden: la tabla de equivalencias trata SUMAR, Cs, CCa, NC-bc y Navarra Suma de forma compatible con la regla de Bartolini y Mair que aplica Emanuele. La diferencia está en «otros». Unos 0,76 puntos vienen de 86 candidaturas con menos del 0,1 % en las dos elecciones, que este estudio cuenta como nuevas o desaparecidas. Emanuele dice que compara los partidos «hasta el 0,1 %»; no detalla cómo trata los que quedan por debajo.

**Decisiones.**

1. **Tolerancias del test** (`tests/test_volatilidad.py`): 0,05 en regeneración y alteración, que es el paso de redondeo con el que publica Emanuele; 0,5 en el total, por la diferencia de método en los partidos pequeños.
2. **Las tolerancias se fijaron conociendo ya el total publicado** (17,1, citado en `docs/nota_volatilidad_2019_2023.md` antes de este paso). Se justifican por la precisión de la fuente y por la diferencia de método, no por la diferencia observada. Se apunta aquí para que quede claro.
3. **La tabla de equivalencias no se cambia.** Tratar el PDeCAT como escisión de Junts (17,38) o quitar Navarra Suma de UPN (17,72) no acerca el resultado de forma que justifique cambiar decisiones ya tomadas.
4. ***Who Governs* (17,0) queda como fuente sin test:** no se ha leído su método.

**Pendiente.** La serie de Emanuele permite comprobar la versión B elección a elección desde 1979 (H9). Abril de 2019 a noviembre de 2019 (Emanuele: 11,4) necesita los datos de abril de 2019.

## 02/12/2026. Serie histórica de la volatilidad para H9

Decisión tomada antes de abrir ningún dato de 2026.

**Decisión.** La serie de Pedersen de 1977 a 2026 se calcula en las dos versiones que pide el pre-registro (H9), con tablas de equivalencias propias:

1. Una tabla por cada par de elecciones consecutivas, con el mismo formato que `datos/equivalencias/candidaturas_2019_2023.csv`: cada fila lleva su grupo en la versión A (estricta) y en la versión B (continuación), y una nota con la fuente de cada asignación.
2. Los votos salen de los totales provinciales oficiales de Interior (ficheros 07 y 08), que bastan para Pedersen aunque no haya datos por mesa en las elecciones antiguas. El formato de cada ZIP se comprueba antes de usarlo.
3. La versión B se compara elección a elección con la serie de Emanuele, con el mismo criterio que en la entrada anterior (regeneración y alteración a 0,05; total a 0,5). Cada diferencia mayor se investiga y se documenta.
4. La versión A no tiene serie publicada con la que compararla. Se comprueba solo por coherencia interna, y así se declarará en el informe.
5. No se usa la serie publicada de Emanuele en lugar de la propia: su umbral del 1 % y sus decisiones caso a caso no coinciden del todo con las de este estudio.

**Motivo.** Es la regla del pre-registro, sin cambios. Las tablas de equivalencias hacen falta igualmente para la versión B, y la columna de la versión A solo añade una decisión por fila.

**Calendario.** Es trabajo de varias sesiones. Se planifica como bloque aparte, después de cargar los datos de 2026: la serie solo hace falta para el veredicto de H9.

## 02/12/2026. Composición de las coaliciones y el PDeCAT en la versión B

La composición de las coaliciones de la tabla de equivalencias (`datos/equivalencias/candidaturas_2019_2023.csv`) se ha comprobado con los pactos de coalición presentados ante la Junta Electoral Central (`docs/fuentes.md`). Las notas de la tabla citan ahora esa fuente en lugar de «por comprobar».

**Correcciones de las notas, sin efecto en las cifras:**

- Navarra Suma 2019 es formalmente una coalición de UPN y Cs. El PP no firma el pacto: entra en la lista porque UPN le cede los puestos 3 y 5 al Congreso.
- CCa-PNC-NC 2019 la firman Coalición Canaria y Nueva Canarias. El PNC iba aliado con CCa, pero no firma.
- La etiqueta «MÁS PAÍS» de 2019 es la coalición Más País-Equo con otra denominación en algunas provincias.

**Decisión sobre el PDeCAT.** El pacto de 2019 muestra que JxCAT-JUNTS era una coalición del PDeCAT y Junts per Catalunya. En 2023 se presentan por separado (JUNTS y PDeCAT-E-CiU): es una escisión. El pre-registro (H9) define la versión B como «escisiones como continuación». Por eso, en la versión B, JUNTS y PDeCAT-E-CiU de 2023 continúan juntas a JxCAT-JUNTS de 2019. En la versión A, PDeCAT-E-CiU es un partido nuevo.

Esto **sustituye** el punto 5 de la entrada «Tabla de equivalencias de candidaturas y volatilidad de Pedersen», que trataba el PDeCAT como nuevo también en la versión B. Aquel punto contradecía la letra del pre-registro. Se corrige antes de abrir los datos de 2026, porque es la misma regla que se aplicará a la división de Sumar.

**Resultado nuevo.** Versión B: 17,38 (antes 17,51). Versión A: 30,68, sin cambios. Las cifras de `docs/nota_volatilidad_2019_2023.md` son anteriores a esta corrección.

**Comparación con Emanuele.** Emanuele solo cuenta como escisión la que decide formalmente una minoría dentro del partido. La separación de 2020 fue por bajas individuales, así que para él el PDeCAT es un partido nuevo. Con nuestra regla, la alteración queda en 12,23, a 0,07 de su 12,3. Las tolerancias no se cambian. El test de comparación aplica el criterio de Emanuele solo en ese caso (`CRITERIO_EMANUELE_2023` en `tests/test_volatilidad.py`) para comparar lo mismo con lo mismo, y con él sigue dando 3,74 y 12,30.

## 02/12/2026. Regla de resultados provisionales y definitivos de 2026

Decisión tomada antes de abrir ningún resultado de 2026 por provincia, municipio, sección o mesa (pre-registro, sección 1).

**Contexto.** Interior publica los resultados provisionales de la noche electoral en la web oficial de resultados, como respuestas JSON sin documentar, con detalle hasta el municipio y el distrito municipal, sin secciones ni mesas y sin el voto exterior (CERA). Cada cifra viene en pareja: provisional (`pro`) y definitiva (`def`). Los ficheros para medios acreditados piden credenciales y su formato no es público. Los definitivos por mesa llegan después, en el área de descargas de Infoelectoral, en el mismo formato que 2019 y 2023.

**Decisiones.**

1. **Qué se usa de los provisionales.** Los JSON provinciales de la web oficial de Interior, en su campo provisional (`pro`). Con ellos se calculan para la entrega E1: la participación sobre el CER; el número efectivo de partidos, el índice de Gallagher y la volatilidad de Pedersen, nacional y por provincia; y los escaños, marcados como provisionales.
2. **Cómo se guardan.** Sin modificar, en `datos/originales/interior/congreso_202611_provisional/`, con la fecha y hora de descarga y la huella SHA-256 de cada fichero. Una sola descarga, con el escrutinio al 100 %, apuntada en `docs/fuentes.md`. La descarga necesita el permiso expreso de Santos.
3. **Etiqueta.** Cada tabla, gráfico y cifra derivada de los provisionales dice «provisional» y la fecha de descarga.
4. **Hipótesis.**
   - H9 se puede calcular con los provisionales, pero se informa como veredicto provisional. El veredicto que cuenta es el que sale de los definitivos.
   - Las hipótesis por sección (H1, H2, H5, H8b) solo se contrastan con los definitivos por mesa. No se calculan con provisionales.
5. **Definitivos.** La fuente definitiva es el ZIP de mesas de Interior, leído con el mismo lector que 2019 y 2023. Cuando se publique:
   - se recalcula todo;
   - un test compara provisionales y definitivos provincia a provincia, y cada diferencia se documenta;
   - si algún veredicto cambia, el informe lo dice y explica el cambio; no se esconde ninguna de las dos versiones.
   - El campo definitivo (`def`) de los JSON solo sirve como comprobación cruzada.
6. **Voto exterior.** Los provisionales no lo incluyen. No afecta a la participación sobre el CER, que ya lo excluye. Los escaños provisionales pueden cambiar con él, y así se dirá. Si el censo de los provisionales no coincide con el CER de los definitivos, la diferencia se documenta.

**Motivo.** Permite publicar la E1 con los primeros datos sin que la elección de la versión de los datos pueda depender del resultado: qué se calcula con cada versión y qué veredicto cuenta quedan fijados antes de verlos.

## 02/12/2026. Inferencia ecológica de noviembre de 2019 a julio de 2023: preparación

Decisiones tomadas antes de ejecutar la inferencia ecológica y antes de abrir los microdatos del CIS 3420. Es el paso 2 del orden de análisis del pre-registro (validación con 2019→2023, que se publica salga como salga).

**Entorno.** R 4.6.2 (instalado con winget desde CRAN) y `lphom` 0.3.5-7 con `lpSolve` 5.6.23, la versión fijada en el pre-registro. La librería de R del proyecto está fuera de `AppData`, en `~/.local/share/R/win-library/4.6`, fijada en el fichero `.Renviron` del repositorio.

**Armonización de secciones** (plan, sección 6.2.4):

1. Diagnóstico previo, solo con el censo: 36.034 secciones están en las dos elecciones, 268 solo en 2019 y 426 solo en 2023. Entre las emparejadas, el censo cambia más de un 10 % en el 9,9 % y más de un 20 % en el 3,5 %.
2. **Umbral: 20 %.** Una sección es unidad propia si existe en las dos elecciones y su censo cambia un 20 % o menos. Una sección partida o fusionada suele cambiar entre un 30 % y un 50 %; el crecimiento normal en cuatro años, no. El 10 % se calcula como sensibilidad.
3. Las secciones que no cumplen se agrupan en una unidad «resto del distrito» (provincia, municipio y distrito censal). Si esa unidad tampoco cumple el umbral, el resto se agrupa al municipio.
4. El CERA queda fuera: no es un territorio con secciones.

**Categorías de la matriz de transferencias** (las de H3 en el pre-registro, más Cs):

- 2019: PP, PSOE, Vox, izquierda del PSOE, Cs, partidos de ámbito territorial, otros, en blanco y nulo, y abstención.
- 2023: PP, PSOE, Vox, izquierda del PSOE, partidos de ámbito territorial, otros, en blanco y nulo, y abstención. Cs no se presentó.
- Izquierda del PSOE: las candidaturas con grupo SUMAR en la versión B de la tabla de equivalencias.
- Ámbito territorial: regla mecánica, para no decidir partido a partido. Es territorial la candidatura (por su cabecera nacional) que solo se presenta en provincias de una comunidad autónoma y no está en otra categoría.
- Abstención: censo de la unidad menos votantes.

**Método.** `lphom` con `new_and_exit_voters = "raw"`, la opción del pre-registro, que absorbe los cambios de censo entre las dos elecciones.

**Añadido el mismo día, antes de ejecutar la inferencia completa y de abrir las respuestas del CIS 3420:**

5. **Paso 4 de la armonización.** Un resto de municipio que solo existe en una de las dos elecciones (por ejemplo, una sección nueva de 2023 en un municipio cuyas secciones de 2019 eran todas unidad propia) no se puede comparar. En ese caso, todas las secciones del municipio forman una sola unidad. Resultado con el 20 %: 35.323 unidades iguales en las dos elecciones (34.474 secciones propias, 363 restos de distrito y 486 municipios o restos de municipio), con el 94,7 % del censo en secciones propias. 438 restos de municipio siguen cambiando más del 20 %; la regla no sube por encima del municipio y se dejan así. Con el 10 %: 34.649 unidades y el 90,4 % del censo en secciones propias.
6. **Dos filas nuevas en la tabla de equivalencias:** Más País-Chunta Aragonesista-Equo (Zaragoza, 23.196 votos) y Chunta Aragonesista (2.000 votos) de 2019, con grupo B = SUMAR. Sus partidos firman el pacto de SUMAR en 2023, y la regla de la versión B los incluye aunque estén por debajo del 0,1 %. Pedersen B no cambia (17,38): ese voto pasa de contar como desaparecido a contar dentro de SUMAR, que también baja.
   - Al añadirlas, el test contra Emanuele falló por 0,003 en la alteración (12,35 frente a 12,3 ± 0,05). Emanuele compara los partidos «hasta el 0,1 %» y no empareja estas dos candidaturas. El test aplica su criterio solo a esas dos filas (`CRITERIO_EMANUELE_2019`), como ya hacía con el PDeCAT. La tolerancia no cambia. Se apunta que el ajuste se hizo después de ver el fallo, justificado por el método documentado de Emanuele.
   - **Pendiente:** Més Esquerra (Baleares 2019, 18.295 votos) parece una coalición con Més per Mallorca, que firma SUMAR en 2023, pero su composición no está comprobada con un pacto. Mientras tanto queda como TERRITORIAL.
7. **Comparación con el CIS 3420.** Para cada opción de 2019, el reparto de sus votantes en 2023 según `lphom` frente al reparto según el CIS. Resumen: media de las diferencias absolutas en puntos, ponderada por el tamaño de cada opción de 2019. Se informa de la matriz completa y del resumen, sin umbral de aprobado: el pre-registro pide comparar y publicar, salga como salga.
8. **Correspondencia del CIS.** Recuerdo de 2019 (`RECUERDO`) y voto de 2023 (`RECUERDO1`), con el peso nacional `PESO`.
   - 2019: PP (2), PSOE (1), Vox (3), izquierda del PSOE (4 UP, 903 En Comú Podem, 1202 En Común-UP, 7 Más País, 1001 Més Compromís), Cs (5), territoriales (901 ERC, 902 JxCat, 904 CUP, 1601 PNV, 1602 EH Bildu, 1501 Na+, 501 CCa-NC, 1201 BNG, 601 PRC, 202 Teruel Existe), otros (6 PACMA, 8995), blanco y nulo (8996, 9977), abstención (9997), nuevos electores (9995 no tenía edad, 9996 no tenía derecho).
   - 2023: PP (2), PSOE (1), Vox (3), izquierda del PSOE (21 Sumar), territoriales (901, 902, 1602, 1601, 1201, 503, 1501), otros (6, 8995), blanco y nulo (8996, 9977), abstención (9997).
   - Fuera: no recuerda (9998) y no contesta (9999) en cualquiera de las dos preguntas.
   - Las bajas del censo (fallecidos y emigrados) no aparecen en una encuesta. Esa columna de `lphom` no se compara: sus filas se recalculan sin ella.
9. **Estimación por provincia.** `lphom` no puede estimar las 35.323 unidades de España a la vez: construye una matriz completa que pediría unos 753 GB de memoria. Se estima una matriz por provincia, con sus unidades armonizadas, y las 52 matrices de votos (`VTM.complete.votes`) se suman para obtener la de España, de la que salen las proporciones por fila. El pre-registro dice «inferencia ecológica por secciones con `lphom`», sin precisar si es nacional o provincial; esto no lo contradice. Además relaja el supuesto de homogeneidad: cada provincia tiene su propia matriz. Si una provincia no cabe en memoria, solo en ella las unidades se agrupan por distrito censal (provincia, municipio y distrito), y se informa de qué provincias son. Decisión tomada al encontrar el límite de memoria, antes de ver ningún resultado de la inferencia.

## 02/12/2026. H10: detalles de cálculo fijados antes de abrir los datos del 3584

Santos pidió seguir sin preguntas y documentarlo todo. Estas decisiones concretan lo que el pre-registro (H10) deja abierto. Se toman leyendo solo la sintaxis `ES3584`, antes de abrir las respuestas.

1. **Variables** (posiciones de `ES3584`): P6 en `PROBPARTIDOS_1` a `PROBPARTIDOS_26` (posiciones 60 a 111, dos cifras cada una); edad en `EDADEXACTA` (32-34); provincia en `PROV` (18-19); peso `PESO` (402-409, cinco decimales). Códigos de P6: 0 a 10 nota; 97 «no conoce»; 98 «no sabe»; 99 «no contesta»; 96 «no procede» (partido que no se pregunta en la comunidad del entrevistado).
2. **Seis partidos de la medida principal:** PP (1), PSOE (2), Vox (3), Frente Amplio (4), Podemos (5) y Se Acabó La Fiesta (6).
3. **«Quien no puntúa ninguno de los seis queda fuera»:** queda fuera quien no tiene en ninguno de los seis una nota de 0 a 10 ni «no conoce». Es decir, quien solo tiene «no sabe», «no contesta» o «no procede».
4. **Grupos de edad:** 18 a 29 años y 45 o más, por la edad exacta. Sensibilidad: 18 a 29 frente a 30 o más.
5. **Proporciones ponderadas:** suma de `PESO` de quienes cruzan entre suma de `PESO` de los disponibles de cada grupo.
6. **Bootstrap** (regla 2.5): 1.000 réplicas; en cada una se remuestrean con reemplazo las entrevistas dentro de cada provincia, conservando el número de entrevistas de cada provincia; se recalcula la diferencia ponderada; el intervalo son los percentiles 2,5 y 97,5. Semilla 20261129, anotada en el código.
7. **Sensibilidad con los partidos regionales.** Se asignan a los grupos de H7, fijados en el pre-registro: izquierda, además de los tres nacionales, Adelante Andalucía, CHA, MÉS, Més per Menorca (estos tres firmaron el pacto de Sumar en 2023), ERC, CUP, Compromís, BNG y EH Bildu; derecha, además de los tres nacionales, UPN; ni uno ni otro, CCa, Nueva Canarias, PRC, UPL, Soria Ya!, Por Ávila, Teruel Existe, Junts, Geroa Bai y EAJ-PNV. Los de «ni uno ni otro» cuentan para estar disponible, pero cruzar de bloque sigue siendo considerar al menos un partido de izquierda y uno de derecha, como en la medida principal.
8. **Ampliación marcada (no decide el veredicto):** junto al intervalo bootstrap se calcula el intervalo de Wald para una diferencia de proporciones (tema 5 de Fundamentos de Estadística), con el tamaño efectivo de Kish de cada grupo, para comparar los dos métodos.

## 02/12/2026. Formato y estilo del informe (decisión delegada)

Santos delegó en la sesión de escritorio las decisiones de formato, estructura y estilo del trabajo final («Decídelo tú todo como creas mejor», 02/12/2026). La delegación no cubre el pre-registro, las hipótesis, los umbrales ni los métodos. Las reglas están en `docs/guia_estilo.md`: estructura en ocho capítulos más anexos, ficha fija por hipótesis (enunciado, regla, datos, cifra con intervalo al 95 %, veredicto y sensibilidad), APA 7, coma decimal, decimales por tipo de cifra, vocabulario neutral y anexo de reproducibilidad. Siguen abiertos el formato de salida (decisión 6 de la sesión 1) y la extensión, que depende de la normativa del máster (no comprobada).

## 02/12/2026. Tabla de equivalencias de 2023 a 2026, cerrada antes de leer los votos de 2026

Tomada en ausencia de Santos, que pidió seguir sin preguntas y buscar la mejor solución analítica. Se cierra **antes de leer ningún voto de 2026**, como exige H7 del pre-registro. Para cerrarla solo se ha usado información previa a la elección: la lista de candidaturas de la web de resultados (sin votos), el BOE de candidaturas proclamadas (BOE-A-2026-23103) y la composición de las coaliciones según la prensa (EFE y Europa Press), porque los pactos oficiales de la Junta Electoral Central no se pudieron leer (su web bloquea las consultas automáticas y el Wayback Machine estaba fuera de servicio). Fichero: `datos/equivalencias/candidaturas_2023_2026.csv`.

**Reglas.**

1. **Versión A, «escisiones como partidos nuevos»** (pre-registro, H9): una candidatura continúa a otra si contiene las mismas candidaturas de 2023, aunque cambie de nombre o se le sumen partidos que en 2023 no tuvieron candidatura propia. Cuando una candidatura de 2023 se divide, la parte principal la continúa y las que se separan son nuevas.
2. **Versión B, «escisiones como continuación»** (regla de Bartolini y Mair que aplica Emanuele): las candidaturas de 2026 que salen de una de 2023 la continúan juntas (escisión), y una candidatura de 2026 que reúne partidos de varias candidaturas de 2023 las continúa a todas (fusión).
3. **Regla de territorio.** Un socio de coalición solo une grupos si su partido tuvo candidatura propia, o formaba parte de otra, en esa misma provincia en 2023. Evita fusiones sin contenido: por ejemplo, EH Bildu-ERC en Navarra no une a ERC con EH Bildu, porque ERC no se presentó en Navarra en 2023.
4. Las candidaturas que no están en la tabla cuentan como nuevas o desaparecidas.

**Consecuencias principales.**

- **SUMAR 2023.** A: la continúa Frente Amplio, presentado como su relevo; Podemos, Compromís-Front Valencià, Unidad del Pueblo Canario (UPC) y Drago son nuevos. B: un solo grupo (SUMAR+NC) con Frente Amplio, Podemos, Compromís-Front Valencià, UPC y Drago en 2026, y SUMAR, NC-bc y Recortes Cero en 2023 (NC-bc entra porque forma UPC con Podemos, Sumar e IU).
- **PP y UPN.** En 2026 se presentan juntos en Navarra (UPN-PP). A: UPN-PP es nueva y UPN desaparece. B: PP y UPN forman un solo grupo en las dos elecciones.
- **H7.** La continuadora de Sumar es Frente Amplio (grupo A). Las candidaturas de 2026 que en 2023 iban dentro de Sumar (simulación de H7b) son Frente Amplio, Podemos, Compromís-Front Valencià, UPC y Drago. UPC incluye a NC-bc, que no iba en Sumar en 2023: es un límite que se dirá al informar de H7b.
- **Desaparecen** en las dos versiones: PDeCAT y la CUP, que no se presentan. **Nuevas** en las dos: SALF y D21.

**Pendiente de comprobar con los pactos oficiales** cuando se puedan leer: la composición de Frente Amplio y sus marcas territoriales, de Compromís-Front Valencià y de UPC, y si la candidatura de Ceuta «PODEMOS (PAZ,CASA Y TRABAJO)» es de Podemos. Si algún pacto contradice la tabla, el cambio irá a `docs/desviaciones.md`, porque se habrá hecho después de ver los datos.

## 02/12/2026. Provisionales de 2026: escrutinio del 99,99 %

La regla de provisionales pedía descargar con el escrutinio al 100 %. El escrutinio provisional terminó en el 99,99 % de las mesas (61.031 de 61.033; envío 144, 30/11/2026 02:12 UTC): no llega al 100 % en Lleida (99,82 %) y Sevilla (99,96 %). Es el máximo que publicó Interior, y se usa así. La diferencia que queda la corregirán los definitivos.

## 02/12/2026. Serie histórica de H9: participación sobre el CER y tratamiento de 1977 y 1982

Decisión tomada con una revisión de la literatura y de los ficheros de Interior. Completa la entrada «Serie histórica de la volatilidad para H9» y no cambia la regla del pre-registro.

**Participación sobre el CER (duda A).**

1. **El CERA va separado en los ficheros de Interior desde 1986.**
   - En el fichero 09 aparece como municipio 999 (FICHEROS.doc, posiciones 14-16).
   - Comprobado en los ZIP descargados: 1977 y 1979 no traen filas de mesa; 1982 trae mesas sin filas CERA; desde 1986, 52 filas CERA en cada elección.
   - El origen es la LOREG de 1985, que escruta el voto CERA aparte (Álvarez Vélez y Corres-Illera, 2024, *Revista de Derecho Político*, 120, 181-208, doi:10.5944/rdp.120.2024.41766, p. 188).
   - Interior da sus cifras desde 1986 (García-Guereta, 2017, *Las elecciones generales en España 1977-2016*, Ministerio del Interior, NIPO 126-17-028-1, pp. 16-18).
2. **Definición principal:** votantes / CER, con CER = censo de escrutinio sin las filas CERA. Desde 1986 se calcula así.
3. **1977, 1979 y 1982:** se usa el censo de escrutinio municipal (fichero 05) y se declara el límite.
   - En 1979 y 1982, los inscritos en el censo especial de residentes ausentes (RD 3341/1977) están censados en un municipio y no se pueden separar.
   - En esas tres elecciones la suma de municipios no casa con el total oficial (diferencias de entre −84.000 y +77.000 electores).
   - Ese tramo se marca en el gráfico y la tabla como de definición distinta.
   - No se restan cifras del INE: el INE solo publica el censo de residentes y no residentes desde 2002, con referencia anual y no por elección.
   - No se ha encontrado literatura académica que construya una serie homogénea sobre el CER desde 1977. Interior (2017, p. 48) usa el censo total.
4. **H9 se contrasta sobre la serie que empieza en 1986** (definición homogénea). La serie desde 1977 se informa como sensibilidad. El veredicto solo se da por sólido si las dos dan el mismo resultado.

**Volatilidad (duda B).**

5. **1977 sale del ranking:** no tiene una elección anterior comparable. Así lo hacen Emanuele (la serie española empieza en 1979) y Casal Bértoa. Linz y Montero (1999, *The Party Systems of Spain*, Instituto Juan March, Working Paper 1999/138, tabla 6) calculan 1979-1977 = 9,9.
6. **1982 en la versión B:** el CDS es un partido nuevo, porque no hubo una escisión formal de UCD (libro de códigos de Emanuele, nota sobre España), y CD continúa en AP-PDP. Con eso, 1982 queda en torno a 43-46, como en Linz y Montero (42,8) y Emanuele (43,8).
7. **El 19,7 que da Who Governs para 1982 no se usa como referencia.** Su regla de sucesión no está documentada y ninguna regla habitual lo reproduce.
8. **La serie propia se contrasta con Emanuele elección a elección.** Toda diferencia de más de 1,5 puntos se explica.
9. **Se publica una tabla de sensibilidad:** el puesto de 2026 en el ranking según la versión A, la versión B, la serie de Emanuele y las variantes de 1982.

**Referencias** (comprobadas por la sesión de escritorio el 02/12/2026; el informe completo, con lo leído entero y lo leído solo en resumen, está en el historial de la sesión):
- García-Guereta (2017).
- Álvarez Vélez y Corres-Illera (2024).
- Montero, J. R. (1984), *REIS*, 28, 223-242.
- Font Fàbregas, J. (1995), *REIS*, 71-72, 11-37.
- Linz y Montero (1999).
- Libro de códigos de Emanuele (21/09/2026).

## 02/12/2026. H1, fuente encuesta: variables del 3584, fijadas antes de cruzarlas

Concreta la fuente 2 de H1 (pre-registro: «recuerdo de voto de 2023 cruzado con intención de voto») y la regla 3 de la validación externa (`docs/desviaciones.md`). Se fija leyendo solo la sintaxis `ES3584`, antes de cruzar las respuestas.

1. **Variables.**
   - `RECUERDO` (posiciones 390-393, «Participación + Recuerdo de voto en las elecciones generales de julio de 2023»): 3 = Vox; 9997 = no votó; 9995 = no tenía edad.
   - `INTENCIONG` (posiciones 48-51, «Intención de voto en las elecciones generales de 2026»): 3 = Vox; 9997 = no votaría.
   - `PESO` (402-409) y `PROV` (18-19).
2. **Categorías.**
   - Origen: Vox 2023; no votante 2023 (no votó + no tenía edad, que son las altas del censo); resto de opciones 2023.
   - Destino: Vox 2026; no votaría; resto de opciones 2026.
   - **Fuera:** no recuerda, no sabe, no contesta, no tenía derecho a voto, «no sabe todavía» y las respuestas genéricas «algún partido de izquierdas / de derechas» (8993, 8994).
   - Las bajas del censo no aparecen en una encuesta.
3. **Medida (la del pre-registro, con proporciones ponderadas de la muestra válida):**
   - ganancia neta desde la no votación = % (no votante 2023 → Vox 2026) − % (Vox 2023 → no votaría);
   - proporción = esa ganancia / (% Vox 2026 − % Vox 2023).
   - Se informa tal cual, aunque salga mayor que 1 o negativa.
4. **Intervalo.** Bootstrap con la regla de H10: 1.000 réplicas, remuestreo dentro de cada provincia y semilla 20261129, percentiles 2,5 y 97,5.
5. **Veredicto.** Esta fuente sola no decide H1: el pre-registro exige dos fuentes. Mientras no haya inferencia ecológica por secciones (definitivos por mesa) ni postelectoral de 2026, se informa como resultado parcial.

## 02/12/2026. Serie histórica de la volatilidad de 1977 a 2023: tablas de equivalencias y comparación con Emanuele

Hecho en ausencia de Santos, a petición suya, sin preguntas intermedias. Completa las entradas «Serie histórica de la volatilidad para H9» y «Serie histórica de H9: participación sobre el CER y tratamiento de 1977 y 1982». No cambia ninguna regla del pre-registro.

**Ficheros.**

- Catorce tablas nuevas en `datos/equivalencias/`, con el formato de `candidaturas_2019_2023.csv`: de `candidaturas_1977_1979.csv` a `candidaturas_2015_2016.csv`, más `candidaturas_2016_2019abr.csv` y `candidaturas_2019abr_2019nov.csv`. En la tabla que ya existía, «2019» es noviembre; en los nombres nuevos se distingue `2019abr` y `2019nov`.
- Cálculo: `src/estudio/indices/serie_historica.py`. Salida: `datos/procesados/serie_historica/volatilidad.csv` (par, elección, versión, regeneración, alteración, otros, total). Incluye la fila de 2023-2026, leída de `datos/procesados/provisional_2026/volatilidad_2023_2026.csv` (provisional).
- Tests: `tests/test_serie_historica.py`.

**Contenido de las tablas.** Una fila por candidatura nacional (cabecera nacional de Interior) con el 0,1 % o más en su elección. Se añade también la candidatura de la otra elección aunque quede por debajo del 0,1 % cuando es el mismo partido o hace falta para la versión B; la nota lo dice. Cada fila lleva su justificación. Lo anotado de conocimiento general sin comprobar con una fuente lleva «Por comprobar» en la nota (unas 180 filas, sobre todo de 1977 a 1989).

**Reglas.**

1. **Versión A (estricta).** Una candidatura continúa a la anterior si es el mismo partido o la misma coalición, aunque cambie el nombre o se le sumen partidos que no tuvieron candidatura propia con el 0,1 % en la elección anterior (regla de la tabla de 2023 a 2026). Una coalición o confluencia nueva que une dos o más candidaturas anteriores es nueva. Si una candidatura se divide, la parte principal la continúa y la que se separa es nueva. Cuando un partido se disuelve dentro de otro que conserva su nombre (absorción: PSP y PSPV en el PSOE en 1978, PTE-UC en el PSOE en 1991), continúa el tronco.
2. **Versión B (continuación).** Regla ya fijada: una candidatura continúa a todas las de la elección anterior cuyos partidos contiene (fusión), y las candidaturas que salen de una anterior la continúan juntas (escisión). Con los criterios del libro de códigos de Emanuele: solo cuentan las escisiones por decisión oficial de una minoría o de un partido de la coalición, y el partido creado por un dirigente que sale o es expulsado es nuevo.
3. **Simplificaciones.** Un socio menor de una coalición territorial no une grupos cuando eso solo cambia centésimas o encadenaría grupos sin relación: NC en la lista del PSOE en Las Palmas (2015 y 2016), Cs en Navarra Suma, EU y ERC en la coalición del PSM (2004). Cada caso está en su nota.

**Casos conflictivos.**

| Par | Caso | A | B |
|---|---|---|---|
| 1977-1979 | PSP-US y PSPV → PSOE | desaparecen (absorción) | se suman al PSOE, con el PSA-PA (iba en Unidad Socialista) |
| 1977-1979 | PDPC y UDC-IDCC → CiU | CiU nueva | CiU continúa su suma |
| 1977-1979 | AP → CD; AN18 → UN; ESB y ANV → HB | continúan CD y UN; HB nueva | continúan; HB suma ESB y ANV |
| 1979-1982 | UCD y CDS | CDS nuevo | CDS nuevo (sin escisión formal; Emanuele) |
| 1979-1982 | CD → AP-PDP | continúa | continúa |
| 1982-1986 | PCE → IU | continúa (los socios no tenían candidatura propia) | continúa |
| 1982-1986 | UCD | desaparece | desaparece (se disuelve sin escisión) |
| 1982-1986 | MUC y PRD | nuevos | nuevos (Emanuele) |
| 1986-1989 | CP → PP | continúa | continúa |
| 1986-1989 | EA | nueva | escisión del PNV (Emanuele) |
| 1986-1989 | PCPE | nuevo | escisión de IU |
| 1989-1993 | EE → PSE-EE; PTE-UC → PSOE | desaparecen | se suman al PSOE |
| 1989-1993 | AIC → CC | continúa | continúa |
| 1996-2000 | IC-V | nueva | escisión de IU |
| 1996-2000 | PSOE-Progresistas | continúa el PSOE | continúa el PSOE |
| 2000-2004 | Nafarroa Bai | nueva | grupo con PNV y EA |
| 2004-2008 | UPyD | nuevo | nuevo (fundado por dirigentes que salen de otros partidos) |
| 2004-2008 | NC | nueva | escisión de CC |
| 2008-2011 | Amaiur y Geroa Bai | nuevas | continúan Nafarroa Bai, EA y Aralar |
| 2008-2011 | FAC | nuevo | nuevo (dirigente que sale del PP) |
| 2011-2015 | CiU → DL y Unió | DL continúa; Unió nueva | DL y Unió continúan CiU (Unió sale por decisión de sus órganos) |
| 2011-2015 | Amaiur → EH Bildu | continúa | continúa |
| 2011-2015 | Podemos, Cs, Vox | nuevos | nuevos |
| 2011-2015 | En Comú Podem, Compromís-Podemos, En Marea | nuevas | continúan IU-LV, Equo y Compromís-Q (fusión) |
| 2015-2016 | Unidos Podemos | nueva | continúa Podemos e IU-UPeC |
| 2016-2019A | Compromís sale de A la valenciana; En Marea se divide | continúan Compromís y Podemos-EU | un grupo con Unidas Podemos (escisión) |
| 2016-2019A | Navarra Suma | nueva | continúa el PP (UPN iba en la lista del PP en 2016) |
| 2019A-2019N | Más País-Equo y Més Compromís | Más País nueva; Més Compromís continúa Compromís | continúan Unidas Podemos (Equo, que firmó Unidas Podemos en abril, firma Más País-Equo) |
| 2019A-2019N | CCa-PNC-NC | nueva | suma CCa-PNC y NCa |

**Resultado.** B_resto es la versión B con las candidaturas que no están en la tabla juntas en un grupo residual, como hace Emanuele. Solo sirve para la comparación.

| Elección | A | B | Emanuele | B − Emanuele | B_resto |
|---|---|---|---|---|---|
| 1979 | 16,43 | 8,76 | 12,9 | −4,14 | 7,87 |
| 1982 | 44,83 | 44,65 | 43,8 | +0,85 | 43,89 |
| 1986 | 14,03 | 13,88 | 13,2 | +0,68 | 13,58 |
| 1989 | 9,73 | 9,44 | 9,45 | −0,01 | 9,14 |
| 1993 | 13,77 | 12,97 | 11,45 | +1,52 | 12,26 |
| 1996 | 7,04 | 6,42 | 5,75 | +0,67 | 5,47 |
| 2000 | 10,69 | 10,17 | 8,85 | +1,32 | 9,37 |
| 2004 | 12,59 | 12,46 | 10,8 | +1,66 | 11,18 |
| 2008 | 6,18 | 6,03 | 5,25 | +0,78 | 5,00 |
| 2011 | 17,99 | 17,12 | 17,0 | +0,12 | 16,55 |
| 2015 | 37,85 | 32,84 | 35,5 | −2,66 | 32,50 |
| 2016 | 19,46 | 5,87 | 5,5 | +0,37 | 5,57 |
| 2019A | 23,44 | 22,96 | 22,85 | +0,11 | 22,59 |
| 2019N | 13,32 | 11,95 | 11,4 | +0,55 | 11,20 |
| 2023 | 30,68 | 17,38 | 17,1 | +0,28 | 16,70 |
| 2026 (provisional) | 12,70 | 10,23 | — | — | — |

1977-1979 se calcula, pero no entra en el ranking (entrada anterior, punto 5).

**Diferencias de más de 1,5 puntos con Emanuele.** Las cuatro son excepciones explícitas en el test. El test aplica el criterio de Emanuele sin tocar la tabla y comprueba que con él la diferencia baja de 1,5; otro test comprueba que sin él sigue por encima, para que la excepción no se quede de más.

- **1979 (−4,14).** Este estudio suma PSP-US y PSPV al PSOE (el PSP se integra en el PSOE en 1978: fusión) y pone el PSA-PA en ese grupo, porque en 1977 iba en Unidad Socialista. Emanuele no hace esa suma: con PSP-US y PSPV como desaparecidos y el PSA-PA como nuevo, la versión B da 11,69. El resto se atribuye a los datos de 1977: Emanuele usa Nohlen y Stöver, que pueden agrupar de otra forma las candidaturas de 1977. Ninguna combinación probada reproduce a la vez sus tres componentes (3,65 / 4,4 / 4,85).
- **1993 (+1,52) y 2004 (+1,66).** La diferencia está en «otros»: este estudio cuenta como nuevas o desaparecidas las candidaturas de menos del 0,1 %, y Emanuele las junta en una categoría residual. Con su criterio, 12,26 y 11,18. Regeneración y alteración quedan cerca de las suyas (2004: 1,20 y 8,85, frente a 1,2 y 8,7).
- **2015 (−2,66).** Por la regla de fusión, En Comú Podem, Compromís-Podemos y En Marea continúan IU-LV (ICV, EUiA y EU iban en ella), Equo y Compromís-Q. Emanuele compara IU-LV solo con IU-UPeC, Equo con En Comú Podem y Compromís-Q con Compromís-Podemos, y trata En Marea como nueva. Con su criterio, 36,16 (componentes 19,05 / 15,12 / 1,99, frente a sus 19,0 / 14,85 / 1,65). La tabla no se cambia: la regla de fusión es la que ya se aplicó a SUMAR en 2023 y en la tabla de 2023 a 2026, y se mantiene en toda la serie.

**Efecto en H9 (orientativo; el veredicto se da en el informe).** Las tres mayores de la versión A son 1982, 2015 y 2023; las de la versión B, 1982, 2015 y 2019A. 2026 (provisional) queda fuera de las tres mayores en las dos versiones, y también en la serie de Emanuele. Ninguna de las cuatro excepciones cambia esos puestos.

**Pendiente.**

- Comprobar con fuente las filas marcadas «Por comprobar». Las que más pesan en la cifra: la composición de Unidad Socialista, EC-FED y FDI (1977); la presencia del PAR y de UV en las listas de AP (1982) y del PAR en las del PP (1996 y 2011); IC-V dentro de IU (1996 y 2004); Nafarroa Bai (2004); las confluencias de 2015, y Equo en Unidas Podemos (abril de 2019). Si un pacto contradice la tabla, el cambio va a `docs/desviaciones.md`.
- La regla de la versión A se ha aplicado par a par; conviene revisarla junto con la tabla de 2019 a 2023, donde Navarra Suma y CCa-PNC-NC se trataron con la misma lógica.
- La fila de 2023-2026 es provisional; se recalculará con los definitivos.
