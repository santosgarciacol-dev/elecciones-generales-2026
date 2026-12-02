# Fuentes

De dónde sale cada dato, cuándo se descargó y qué contiene. Los ficheros están en `datos/originales/`, fuera de git.

## Interior, resultados del Congreso de julio de 2023 por mesa

- Dirección: https://infoelectoral.interior.gob.es/estaticos/docxl/apliextr/02202307_MESA.zip (área de descargas de Infoelectoral: Congreso, julio 2023, nivel mesa). Descarga manual con el navegador: la web rechaza las peticiones automáticas.
- Descarga: 01/12/2026. Fichero `02202307_MESA.zip`, 4.578.794 bytes, SHA-256 `e78fc231326a03cf67bbec87b7100ea0c8c46859daa1b2a631c06daaaf1717f8`.
- Contenido: ficheros `01022307.DAT` a `10022307.DAT` en ancho fijo, con codificación ISO-8859-1, y el diseño de registro `FICHEROS.doc` / `FICHEROS.rtf` (de 2010, comprobado contra los datos de 2023: las longitudes de línea coinciden).
- Condiciones de uso (aviso legal de Infoelectoral, https://infoelectoral.interior.gob.es/es/aviso-legal/): reutilización permitida, incluso con modificación, citando «Origen de los datos: Ministerio del Interior», indicando la fecha de actualización si consta, sin desnaturalizar la información y sin sugerir que el Ministerio participa en el estudio o lo apoya.
- Comprobaciones: ver `notebooks/03_leer_mesas_2023.ipynb`. Discrepancia entre los ficheros de mesa y los totales oficiales en Toledo y Cantabria: ver `docs/decisiones.md` (01/12/2026).

## Interior, resultados del Congreso de noviembre de 2019 por mesa

- Dirección: https://infoelectoral.interior.gob.es/estaticos/docxl/apliextr/02201911_MESA.zip (área de descargas de Infoelectoral: Congreso, noviembre 2019, nivel mesa). Descarga con el navegador.
- Descarga: 02/12/2026. Fichero `02201911_MESA.zip`, 5.752.461 bytes, SHA-256 `e7b621f295d7bf79b794941d4f11e7bcf7bd971ecbd6eb21dd4269d59926e441`. Fecha de los ficheros en el servidor: 26/12/2019.
- Contenido: ficheros `01021911.DAT` a `10021911.DAT` y el mismo diseño de registro que 2023 (`FICHEROS.doc` / `FICHEROS.rtf`, de 2010).
- Condiciones de uso: las mismas que 2023 (aviso legal de Infoelectoral).
- Lectura con el lector de 2023: las longitudes de línea coinciden con el diseño de registro, 52 provincias, 350 escaños, 59.607 filas de mesa (52 del CERA) y 106 candidaturas.
- Comprobaciones (`tests/test_2019.py`): los votos de las mesas cuadran con los totales provinciales en todas las provincias y candidaturas; el censo de escrutinio difiere en 46 provincias (ver `docs/decisiones.md`, 02/12/2026); el reparto D'Hondt propio coincide con los escaños oficiales; el número efectivo de partidos y el índice de Gallagher nacionales coinciden con la serie de Gallagher (6,36, 6,07 y 4,68). Pendiente: comparar los totales con el BOE de 2019.

## BOE, resultados oficiales de las elecciones generales de 2023

- Resolución de 30 de agosto de 2023 de la Presidencia de la Junta Electoral Central, BOE núm. 209, de 1 de septiembre de 2023: https://www.boe.es/diario_boe/txt.php?id=BOE-A-2023-18907
- Corrección de errores: BOE-A-2023-19537 (14/09/2023), solo afecta a una cifra del Senado en Madrid.
- Consultada el 01/12/2026 para la comprobación 4 (Toledo y Cantabria).
- Consultada de nuevo el 02/12/2026 para los tests de índices: cuadro I (electores, votantes, votos válidos, a candidaturas, en blanco y nulos por provincia y total estatal; los electores incluyen el CERA) y cuadro II (votos y escaños por candidatura, total estatal; el PSC figura aparte del PSOE). El cuadro I está publicado como imagen en la versión de texto del BOE.

## Gallagher, «Election indices» (índices de desproporcionalidad y número efectivo de partidos)

- Autor: Michael Gallagher (Trinity College Dublin). Documento `ElectionIndices.pdf`, 61 páginas, creado el 18/01/2023 según los metadatos del propio PDF.
- Dirección original (ya no existe, da error 404 desde enero de 2024): https://www.tcd.ie/Political_Science/people/michael_gallagher/ElSystems/Docts/ElectionIndices.pdf
- Copia usada: Wayback Machine, captura del 04/05/2023: https://web.archive.org/web/20230504231304/https://www.tcd.ie/Political_Science/people/michael_gallagher/ElSystems/Docts/ElectionIndices.pdf
- Descarga: 02/12/2026. Fichero `datos/originales/referencias/ElectionIndices.pdf`, 358.404 bytes, SHA-256 `4da394677d3c9d1e0e8cc8e41e17f03ecb4464ff6d3b9ea602033c650e3f807b`. Es obra de un tercero: no se sube al repositorio.
- España (página 41 del PDF): índice de mínimos cuadrados (LSq), número efectivo de partidos electorales (Eff Nv) y parlamentarios (Eff Ns), de 1977 a noviembre de 2019. No incluye 2023 porque el documento es anterior a esas elecciones.
- Método: el documento remite al apéndice B de Gallagher y Mitchell (eds.), *The Politics of Electoral Systems* (Oxford University Press, 2008). Cuando el total de votos publicado no coincide con la suma de los partidos, usa la suma de los partidos. No dice cómo trata los votos en blanco ni las coaliciones; por comprobar antes de fijar la tolerancia de la comparación.
- Búsqueda de versiones posteriores (02/12/2026): no hay capturas del PDF después del 04/05/2023. La única otra copia encontrada (publicada por el medio Poder360 en julio de 2023) es el mismo fichero.
- Uso: comparación externa de los índices de noviembre de 2019 (sesión 5b) y de la serie histórica (H9). Para 2023 y 2026 no hay cifra de Gallagher publicada.

## CIS, estudio 3584. Preelectoral elecciones generales 2026

- Dirección: https://www.cis.es/documents/d/guest/MD3584-zip (enlazado desde la página «Avance de resultados del estudio 3584»).
- Descarga: 30/11/2026. Fichero `MD3584.zip`, 16.155.019 bytes, SHA-256 `141512b1263f4b2bc7ac687b8e210d0fe940146ff0c42c8d89ff94075bb5f5cb`.
- Contenido del ZIP: `codigo3584.pdf`, `DA3584` (datos en ancho fijo), `ES3584` (sintaxis de SPSS), `FT3584.pdf` (ficha técnica), `cues3584.pdf` (cuestionario), `3584.sav` (datos en SPSS), `3584_csv.zip` (datos en CSV).
- Leído hasta ahora: cuestionario, ficha técnica y sintaxis. Los ficheros de datos no se han abierto (ver `docs/preregistro.md`, sección 1).
- Ficha técnica: entrevista telefónica (CATI), 45.074 entrevistas realizadas, del 7 al 30 de octubre de 2026. Muestra no proporcional por provincia (mínimo 300). Pesos: `PESO`, `PESOCCAA` y `PESOPROV`, con ajuste por estudios.
- Uso y redistribución de los microdatos: por comprobar en las condiciones del CIS antes de publicar nada derivado.

## CIS, estudios 3420 (postelectoral 2023) y 3269 (postelectoral noviembre 2019)

- Cuestionarios y fichas técnicas leídos en la web del CIS el 30/11/2026 (sin descargar microdatos):
  - 3420: https://www.cis.es/estudios/barometro-de-septiembre-2023.-postelectoral-elecciones-generales-2023
  - 3269: https://www.cis.es/estudios/barometro-de-diciembre-2019.-postelectoral-elecciones-generales-2019
- 3420: entrevista telefónica (CATI), 10.101 entrevistas, del 1 al 12 de septiembre de 2023.
- 3269: entrevista personal en el domicilio (CAPI), 4.804 entrevistas, del 29 de noviembre al 19 de diciembre de 2019.
