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
- Comprobaciones (`tests/test_2019.py`): los votos de las mesas cuadran con los totales provinciales en todas las provincias y candidaturas; el censo de escrutinio difiere en 46 provincias (ver `docs/decisiones.md`, 02/12/2026); el reparto D'Hondt propio coincide con los escaños oficiales; el número efectivo de partidos y el índice de Gallagher nacionales coinciden con la serie de Gallagher (6,36, 6,07 y 4,68). Los totales nacionales y de Toledo, Navarra y Badajoz, y los votos y escaños por candidatura, coinciden con el BOE de 2019 (entrada siguiente).

## BOE, resultados oficiales de las elecciones generales de noviembre de 2019

- Resolución de 29 de noviembre de 2019 de la Presidencia de la Junta Electoral Central, BOE núm. 289, de 2 de diciembre de 2019: https://www.boe.es/diario_boe/txt.php?id=BOE-A-2019-17344 (cuadros publicados como imagen en la versión de texto; PDF: https://www.boe.es/boe/dias/2019/12/02/pdfs/BOE-A-2019-17344.pdf).
- Corrección de errores: BOE-A-2019-18147 (Resolución de 17 de diciembre de 2019, BOE núm. 303, de 18 de diciembre): https://www.boe.es/diario_boe/txt.php?id=BOE-A-2019-18147. En Zaragoza, 23.196 votos atribuidos a Más País-Equo eran de la coalición Más País-Chunta Aragonesista-Equo; Más País-Equo pasa de 353.541 a 330.345 votos en el total estatal, con los mismos 2 escaños. El cuadro I no cambia.
- Consultada el 02/12/2026 para los tests de `tests/test_2019.py`: cuadro I (total estatal y Toledo, Navarra y Badajoz) y cuadro II (votos y escaños por candidatura, total estatal; el PSC y PP-FORO figuran aparte del PSOE y del PP). Los ficheros de Interior ya recogen la corrección.

## BOE, resultados oficiales de las elecciones generales de 2023

- Resolución de 30 de agosto de 2023 de la Presidencia de la Junta Electoral Central, BOE núm. 209, de 1 de septiembre de 2023: https://www.boe.es/diario_boe/txt.php?id=BOE-A-2023-18907
- Corrección de errores: BOE-A-2023-19537 (14/09/2023), solo afecta a una cifra del Senado en Madrid.
- Consultada el 01/12/2026 para la comprobación 4 (Toledo y Cantabria).
- Consultada de nuevo el 02/12/2026 para los tests de índices: cuadro I (electores, votantes, votos válidos, a candidaturas, en blanco y nulos por provincia y total estatal; los electores incluyen el CERA) y cuadro II (votos y escaños por candidatura, total estatal; el PSC figura aparte del PSOE). El cuadro I está publicado como imagen en la versión de texto del BOE.

## Junta Electoral Central, pactos de coalición (noviembre de 2019 y julio de 2023)

- Documentos: escritos de constitución de coalición electoral (formularios escaneados con sello de registro y firma de cada partido), publicados por la JEC en «Coaliciones electorales válidamente constituidas». Se consultan para la composición de las coaliciones de `datos/equivalencias/candidaturas_2019_2023.csv`.
- La web de la JEC rechaza las consultas automáticas. Se leyeron el 02/12/2026 en las copias del archivo de internet (Wayback Machine). Las citas son transcripciones de escaneos.
  - Lista de coaliciones de noviembre de 2019: http://web.archive.org/web/20191002232058/http://www.juntaelectoralcentral.es/cs/jec/elecciones/coalicionesJECGenerales
  - Lista de julio de 2023: http://web.archive.org/web/20230619070447/http://www.juntaelectoralcentral.es/cs/jec/elecciones/coalicionesJECGenerales
  - Cada pacto: `https://app.juntaelectoralcentral.es/svtjec/descargarFichero?tipo=tipoCoalicion&codigoCoalicion=<código>`. Códigos usados: 2019: Unidas Podemos 32389, ERC-Sobiranistes 32424 (y 2729 de abril), JxCAT-JUNTS 32427, En Comú Podem 32440, CCa-NC 32442, En Común-UP 32444, Más País-Equo 32446, Més Compromís 32447; 2023: Junts 34037, Sumar 34041, PDeCAT-Espai CiU 69071.
  - Navarra Suma (pacto ante la Junta Electoral Provincial de Navarra): http://web.archive.org/web/20201127100729/http://www.juntaelectoralcentral.es/cs/jec/documentos/JEPNavarra-COALICION%20NAVARRA%20SUMA.pdf
- Límites: del pacto de Unidas Podemos 2019 solo se leyeron las dos primeras páginas. La separación del PDeCAT y Junts en 2020 no tiene documento oficial: consta en prensa (eldiario.es, 31/08/2020, https://www.eldiario.es/catalunya/puigdemont-da-baja-pdecat-confirma-ruptura-espacio-posconvergente_1_6191053.html). Las siglas exactas de la papeleta (candidaturas proclamadas en el BOE) no se han comprobado.

## Gallagher, «Election indices» (índices de desproporcionalidad y número efectivo de partidos)

- Autor: Michael Gallagher (Trinity College Dublin). Documento `ElectionIndices.pdf`, 61 páginas, creado el 18/01/2023 según los metadatos del propio PDF.
- Dirección original (ya no existe, da error 404 desde enero de 2024): https://www.tcd.ie/Political_Science/people/michael_gallagher/ElSystems/Docts/ElectionIndices.pdf
- Copia usada: Wayback Machine, captura del 04/05/2023: https://web.archive.org/web/20230504231304/https://www.tcd.ie/Political_Science/people/michael_gallagher/ElSystems/Docts/ElectionIndices.pdf
- Descarga: 02/12/2026. Fichero `datos/originales/referencias/ElectionIndices.pdf`, 358.404 bytes, SHA-256 `4da394677d3c9d1e0e8cc8e41e17f03ecb4464ff6d3b9ea602033c650e3f807b`. Es obra de un tercero: no se sube al repositorio.
- España (página 41 del PDF): índice de mínimos cuadrados (LSq), número efectivo de partidos electorales (Eff Nv) y parlamentarios (Eff Ns), de 1977 a noviembre de 2019. No incluye 2023 porque el documento es anterior a esas elecciones.
- Método: el documento remite al apéndice B de Gallagher y Mitchell (eds.), *The Politics of Electoral Systems* (Oxford University Press, 2008). Cuando el total de votos publicado no coincide con la suma de los partidos, usa la suma de los partidos. No dice cómo trata los votos en blanco ni las coaliciones; por comprobar antes de fijar la tolerancia de la comparación.
- Búsqueda de versiones posteriores (02/12/2026): no hay capturas del PDF después del 04/05/2023. La única otra copia encontrada (publicada por el medio Poder360 en julio de 2023) es el mismo fichero.
- Uso: comparación externa de los índices de noviembre de 2019 (sesión 5b) y de la serie histórica (H9). Para 2023 y 2026 no hay cifra de Gallagher publicada.

## Emanuele, volatilidad electoral y sus componentes (Europa occidental)

- Datos: Vincenzo Emanuele (Luiss, Roma), *Dataset of Electoral Volatility and its internal components in Western Europe (1945-2015)* y su actualización con las elecciones de 2015 a 2026. Cita que pide el autor: Emanuele, V. (2015), *Dataset of Electoral Volatility and its internal components in Western Europe (1945-2015)*, Rome: Italian Center for Electoral Studies, http://dx.doi.org/10.7802/1112
- Descarga: 02/12/2026, desde la web del autor, en `datos/originales/referencias/` (datos de un tercero: no se suben al repositorio):
  - `emanuele_dataset_1945-2015.xlsx`: https://www.vincenzoemanuele.com/uploads/8/0/5/1/80519836/dataset_of_electoral_volatility_and_its_internal_components_in_western_europe__1945-2015_.xlsx (29.816 bytes, SHA-256 `9b7836e0881b84faa1c84a92bbcd6c19e051e6d4bfd0c8f991d03fc706d687fe`).
  - `emanuele_update_2015-2026.xlsx`: https://www.vincenzoemanuele.com/uploads/8/0/5/1/80519836/update_on_elections_2015-2026.xlsx (12.456 bytes, SHA-256 `b8d55accd198e1e2f7f5653c187b71e44d5a5e63e2b06c95a6b9ea21bda791aa`).
  - `emanuele_codebook.pdf`: https://www.vincenzoemanuele.com/uploads/8/0/5/1/80519836/codebook_and_dataset_information.pdf (libro de códigos del 21/09/2026; 246.405 bytes, SHA-256 `0eaa425cd158fd9292edcbf6b72436a3ee690e08b994f3e27e4ac2a38834d3c2`).
- Contenido para España: volatilidad total (TV) y sus componentes de 1979 a 2023. Julio de 2023: regeneración (RegV) 3,75, alteración (AltV) 12,3, partidos por debajo del 1 % (OthV) 1,05, total 17,1. Noviembre de 2019: total 11,4.
- Método (libro de códigos): fusiones y escisiones según Bartolini y Mair (1990: 311-312), que cuentan como alteración; solo son escisiones las separaciones por decisión oficial de una minoría del partido. Un partido entra o sale del sistema al cruzar el 1 % nacional (regeneración); los que están por debajo del 1 % en las dos elecciones van aparte (OthV), comparados uno a uno hasta el 0,1 %. En España, los porcentajes se recalculan sin los votos en blanco. Las notas de España solo detallan casos de 1982, 1986 y 1989.
- Condiciones de uso: el libro de códigos solo pide la cita. Por comprobar en la web del autor antes de publicar datos derivados.

## Casal Bértoa, *Who Governs*: volatilidad electoral

- Datos: Casal Bértoa, F. (2026), *Database on WHO GOVERNS in Europe and beyond*, PSGo, https://whogoverns.eu. Fichero `datos/originales/referencias/whogoverns_electoral_volatility_2026.xlsx`, descargado el 02/12/2026 de https://whogoverns.eu/wp-content/uploads/2026/01/Electoral-volatility-2026.xlsx (24.936 bytes, SHA-256 `8add7d84745417d69378575f7a0a76a5f843722f118ba659b14b1d0e89b59ccb`). Dato de un tercero: no se sube al repositorio.
- Contenido para España (filas «Spain III»): volatilidad total de 1982 a 2023. Julio de 2023: 17,0. Noviembre de 2019: 10,7.
- Método y condiciones de uso: no leídos todavía.

## CIS, estudio 3584. Preelectoral elecciones generales 2026

- Dirección: https://www.cis.es/documents/d/guest/MD3584-zip (enlazado desde la página «Avance de resultados del estudio 3584»).
- Descarga: 30/11/2026. Fichero `MD3584.zip`, 16.155.019 bytes, SHA-256 `141512b1263f4b2bc7ac687b8e210d0fe940146ff0c42c8d89ff94075bb5f5cb`.
- Contenido del ZIP: `codigo3584.pdf`, `DA3584` (datos en ancho fijo), `ES3584` (sintaxis de SPSS), `FT3584.pdf` (ficha técnica), `cues3584.pdf` (cuestionario), `3584.sav` (datos en SPSS), `3584_csv.zip` (datos en CSV).
- Leído hasta el 30/11/2026: cuestionario, ficha técnica y sintaxis (ver `docs/preregistro.md`, sección 1). El 02/12/2026 se abrió el fichero de datos `DA3584` para contrastar H10, leyendo solo provincia, edad, peso y la pregunta P6 (`src/estudio/leer/cis.py`, `leer_3584`). Variables y reglas fijadas antes de abrirlo: `docs/decisiones.md`, entrada «H10: detalles de cálculo».
- Ficha técnica: entrevista telefónica (CATI), 45.074 entrevistas realizadas, del 7 al 30 de octubre de 2026. Muestra no proporcional por provincia (mínimo 300). Pesos: `PESO`, `PESOCCAA` y `PESOPROV`, con ajuste por estudios.
- Uso y redistribución de los microdatos: condiciones generales de reutilización del CIS (ver la entrada siguiente).

## CIS, estudios 3420 (postelectoral 2023) y 3269 (postelectoral noviembre 2019)

- Cuestionarios y fichas técnicas leídos en la web del CIS el 30/11/2026 (sin descargar microdatos):
  - 3420: https://www.cis.es/estudios/barometro-de-septiembre-2023.-postelectoral-elecciones-generales-2023
  - 3269: https://www.cis.es/estudios/barometro-de-diciembre-2019.-postelectoral-elecciones-generales-2019
- 3420: entrevista telefónica (CATI), 10.101 entrevistas, del 1 al 12 de septiembre de 2023.
- 3269: entrevista personal en el domicilio (CAPI), 4.804 entrevistas, del 29 de noviembre al 19 de diciembre de 2019.
- Microdatos descargados el 02/12/2026 con el navegador (el CIS pide un formulario con datos del solicitante, que rellenó Santos), en `datos/originales/cis/`, fuera de git. Cada carpeta tiene un `LEEME.md` con la URL, las variables y sus categorías.
  - 3420: `MD3420.zip`, 4.810.509 bytes, SHA-256 `26c06cd379b1742da029845effdeaf1ed8eccba14734b177e13c9b860c3dbb2b`. Última actualización según el CIS: 07-11-2023. Pesos: `PESO` y `PESOCCAA`; no hay peso provincial.
  - 3269: `MD3269.zip`, 1.649.928 bytes, SHA-256 `13402e9f94487d5f5af3bb2e4239a70739c164c464be0749dcd31929fe1d40f6`. Última actualización: por confirmar en la web del CIS (las fechas internas del ZIP son de 2020). Peso: `PESO`; no hay `PESOCCAA` ni peso provincial.
- Abiertos: del 3420, los datos de las variables de la validación de 2019→2023 (provincia, voto de 2023, recuerdo de 2019 y peso; `src/estudio/leer/cis.py`). Del 3269, solo la sintaxis, el cuestionario y la ficha técnica.
- Condiciones de uso (Condiciones de reutilización de datos del CIS, https://www.cis.es/es/condiciones-reutilizaci%C3%B3n-datos-del-cis, consultadas el 02/12/2026): reutilización libre, comercial y no comercial, incluidos los datos en bruto, citando «Origen de los datos: Centro de Investigaciones Sociológicas» y la fecha de la última actualización, sin desnaturalizar la información y sin sugerir que el CIS apoya el uso. Cita literal en `datos/originales/cis/3420/LEEME.md`.

## Interior, resultados provisionales de 2023 (copias del Wayback Machine)

- 18 respuestas JSON de la web de resultados provisionales `resultados.generales23j.es` (ya cerrada), recuperadas el 02/12/2026 del archivo de internet sin modificar, en `datos/originales/interior/congreso_202307_provisional_wayback/`. `MANIFIESTO.tsv` da la URL original, la de la captura, la fecha, los bytes y el SHA-256 de cada fichero.
- Solo el total nacional está al 100 % escrutado (`getScopeDataTopPartidosGanadores`, nivel 1, con 103 candidaturas). No hay ninguna provincia completa. Varios ficheros están comprimidos (gzip o brotli; ver `LEEME.md`).
- Uso: probar el lector de los provisionales de 2026 contra los definitivos de 2023 (solo a nivel nacional).

## Interior, resultados provisionales de 2026

- Respuestas JSON de la web oficial de resultados (https://resultados.29neleccionesgenerales.es), descargadas sin modificar el 02/12/2026 entre las 21:33:58 y las 21:34:30 UTC con el navegador, por la sesión de escritorio con autorización de Santos. Carpeta `datos/originales/interior/congreso_202611_provisional/` (fuera de git): paquete original `provisionales_2026_paquete.json` (111.412.605 bytes, SHA-256 `506c2aa10035eff2919be04b52b277d49860aa3e62383278ddaeed819b16b41b`), las respuestas separadas en `json/` y `MANIFIESTO.tsv` con la URL, la hora, el tamaño y el SHA-256 de cada una.
- Contenido: lista de candidaturas sin votos; España, 19 comunidades y 52 provincias; municipios de cada provincia; distritos de siete municipios. Sin voto exterior (CERA). Escrutinio provisional final: 99,99 % de las mesas (`docs/decisiones.md`, 02/12/2026).
- Uso: según la regla de provisionales y definitivos (`docs/decisiones.md`), con la etiqueta «provisional». Condiciones: «Origen de los datos: Ministerio del Interior».

## BOE, candidaturas proclamadas de 2026

- BOE-A-2026-23103 (BOE de 3 de noviembre de 2026), candidaturas proclamadas para las elecciones al Congreso de los Diputados y al Senado convocadas por el Real Decreto 806/2026: https://www.boe.es/buscar/doc.php?id=BOE-A-2026-23103. Consultado el 02/12/2026 para la tabla de equivalencias de 2023 a 2026 (534 candidaturas proclamadas al Congreso y 21 no proclamadas).

## Prensa, coaliciones de las elecciones de 2026

- Composición de las coaliciones registradas ante la Junta Electoral Central, según EFE y Europa Press (17 y 18/10/2026), consultada el 02/12/2026 porque los pactos oficiales no se pudieron leer: https://www.infobae.com/espana/agencias/2026/10/17/nueve-coaliciones-se-registran-ante-la-jec-para-las-elecciones-del-29n/ ; https://www.galiciapress.es/articulo/politica/2026-10-17/6055565-registradas-jec-nueve-coaliciones-electorales-congreso-tres-senado-cuatro-autonomicas ; https://www.democrata.es/politica/nueve-coaliciones-se-inscriben-en-la-jec-para-las-generales-dos-al-congreso-tres-al-senado-y-cuatro-autonomicas/
- Frente Amplio como relevo de Sumar: https://www.elsaltodiario.com/partidos-politicos/nuevo-sumar-se-llamara-frente-amplio-espera-presentar-candidato-tres-semanas (25/09/2026). La CUP no se presenta: https://www.democrata.es/politica/ampliacion-la-militancia-de-la-cup-avala-no-concurrir-al-29n-con-un-68-9-de-apoyos/
- Son fuentes secundarias. Pendiente: comprobarlas con los pactos oficiales de la JEC.

## Interior, estructura de la web de resultados de 2026 (sin resultados)

- Web oficial: https://resultados.29neleccionesgenerales.es. Guardados el 02/12/2026 en `datos/originales/interior/congreso_202611_estructura/`: la configuración (`2026_getConfig.json`) y la lista de territorios (`2026_getNomenclator_v14.json`, 15.328.873 bytes, SHA-256 `a6693fcca226fd8d6ad9a0173032bc5874a2b549c06914b57e253191e951fb4b`). Ninguno contiene votos, escaños ni escrutinio.
- El nomenclátor se guardó desde el navegador con el texto ya descomprimido: el contenido es el que sirve la web, pero los bytes pueden no coincidir con la respuesta original.
- La web rechaza las consultas automáticas (403); desde el navegador funciona. El área de descargas de Infoelectoral todavía no tiene las generales de 2026 (comprobado el 02/12/2026).

## INE, Censo anual de población, 1 de enero de 2026: población por municipio y edad

- **Tablas:** «Población por sexo y edad (grupos quinquenales)» de la operación 463, una por provincia (69097 a 69297, 69345 y 65042).
- **Descarga:** 03/12/2026, con la API Tempus3 del INE (`servicios.ine.es/wstempus/js/ES/DATOS_TABLA/{tabla}`).
- **Carpeta:** `datos/originales/ine/padron_municipal_edad/`. URL, bytes y SHA-256 de cada fichero en su LEEME.
- **Uso:** variable de interés de la sensibilidad municipal de H2.
- **Condiciones de uso del INE:** el texto exacto, por comprobar.

## INE, cartografía digitalizada de secciones censales a 1 de enero de 2025

- **Fichero:** https://www.ine.es/prodyser/cartografia/seccionado_2025.zip, 60.298.555 bytes, SHA-256 `55c9da7e34d3bb3cb725400c35b58e72f4db2ea8321ef91237a89e708d2dbcc4`. Descargado el 03/12/2026.
- **Ubicación:** `datos/originales/cartografia/`, con LEEME.
- **Por qué esta:** la del Censo 2021 (`Cartografia_secc.zip`) da 404.
- **Uso:** mapas exploratorios, con contornos municipales obtenidos uniendo las secciones de cada municipio.

## INE, Atlas de Distribución de Renta de los Hogares, edición de 2024 (datos de 2015 a 2024)

- **Ficheros:** tablas 30824 (renta) y 30832 (demográficos), descargadas el 02/12/2026.
- **Ubicación:** `datos/originales/ine/adrh_2024/`. URL, bytes y SHA-256 en su LEEME.
