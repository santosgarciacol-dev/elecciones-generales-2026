# Fuentes

De dónde sale cada dato, cuándo se descargó y qué contiene. Los ficheros están en `datos/originales/`, fuera de git.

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
