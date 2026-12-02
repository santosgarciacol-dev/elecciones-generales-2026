# Volatilidad de noviembre de 2019 a julio de 2023: análisis y cómo seguir

Nota de trabajo del 02/12/2026. La escribió una sesión de Claude Code (en la aplicación de escritorio) para la sesión de VS Code que lleva la sesión 5. **No es texto del informe.** Las cifras marcadas «cálculo de comprobación» salen de código ejecutado fuera del repositorio: antes de usarlas hay que reproducirlas con un script y un test (CLAUDE.md, sección 5).

## 1. Resumen

1. **Comprobado.** He recalculado las dos versiones con el código del repositorio y salen las mismas cifras: **30,68 (A)** y **17,51 (B)**.
2. **Hay con qué comparar.** Dos bases de datos académicas publican la volatilidad de España en 2023: **17,1** (Emanuele) y **17,0** (Casal Bértoa). Nuestra versión B queda a 0,4 y 0,5 puntos. Emanuele sigue la regla de fusiones y escisiones de Bartolini y Mair (1990), que equivale a nuestra versión B.
3. **Lectura sociológica.** Casi toda la volatilidad de 2019 a 2023 es **dentro de cada bloque**, no entre bloques. En un cálculo de comprobación, solo 2,5 de los 17,5 puntos de la versión B pasan de un bloque a otro. Para la pregunta del estudio (realineamiento o desalineamiento), 2023 parece una recomposición de la oferta dentro de cada bloque y no un cambio de lealtades entre bloques.
4. **Consecuencia para H9.** Las dos versiones pueden separarse mucho: en 2019→2023 la A casi dobla a la B. Con la regla de H9 («no concluyente si las versiones no coinciden»), esto puede pasar también en 2026 por la división de Sumar. Además, la serie 1977–2019 de la versión B se puede comprobar contra Emanuele elección a elección, pero la de la versión A no tiene ninguna fuente publicada.

## 2. Qué he comprobado

### 2.1 Recalculado con el código del repositorio

Usé `agregar_nacional`, `leer_equivalencias`, `votos_por_grupo` y `volatilidad_nacional` sobre los dos ZIP de Interior, con la tabla `datos/equivalencias/candidaturas_2019_2023.csv` tal como está. Resultado: A = 30,675 y B = 17,510.

### 2.2 Descomposición (cálculo de comprobación)

He separado la volatilidad en dos partes:

- **Entrada y salida:** grupos que existen solo en una de las dos elecciones.
- **Entre grupos estables:** grupos que existen en las dos.

Es la idea de Powell y Tucker (2014), con nuestro umbral del 0,1 % en lugar del suyo.

| Versión | Total | Entrada y salida | Entre grupos estables |
|---|---|---|---|
| A, estricta | 30,68 | 19,27 | 11,41 |
| B, continuación | 17,51 | 4,50 | 13,01 |

En la versión A, casi dos tercios del índice son **cambio de oferta**: etiquetas que aparecen y desaparecen, sobre todo SUMAR frente a sus seis antecesores. En la versión B, ese componente baja a 4,5 puntos (Cs y PRC no se presentan; FO y PDeCAT son nuevos) y el resto es cambio entre opciones que siguen existiendo.

Mayores cambios en la versión B, en puntos de porcentaje sobre votos a candidaturas:

| Grupo | Nov. 2019 | Jul. 2023 | Cambio |
|---|---|---|---|
| PP | 20,99 | 33,33 | +12,33 |
| Cs | 6,86 | 0,00 | −6,86 |
| PSOE | 28,25 | 31,94 | +3,69 |
| SUMAR (y antecesores) | 15,30 | 12,43 | −2,87 |
| VOX | 15,21 | 12,48 | −2,73 |
| ERC | 3,64 | 1,90 | −1,74 |

### 2.3 Volatilidad entre bloques (cálculo de comprobación, con bloques provisionales)

Bartolini y Mair (1990) separan la volatilidad total de la volatilidad entre bloques: el cambio neto de los bloques en conjunto. La he calculado sobre la versión B con unos bloques **provisionales, elegidos por mí solo para esta comprobación**:

- izquierda: PSOE, SUMAR, ERC, EH Bildu, BNG y CUP;
- derecha: PP, VOX, Cs y UPN;
- otros: el resto.

| Bloque | Nov. 2019 | Jul. 2023 |
|---|---|---|
| Izquierda | 49,88 | 48,68 |
| Derecha | 43,48 | 46,02 |
| Otros | 6,64 | 5,29 |

**Volatilidad entre bloques: 2,54**, frente a 17,51 de volatilidad total. El 85 % del cambio neto ocurre dentro de los bloques.

Estos bloques **no son los del pre-registro**. El estudio tiene que usar los grupos fijados en H7 (`docs/preregistro.md`) o los que se fijen para el bloque A del plan, documentados antes de calcular. Esta cifra solo sirve para ver el orden de magnitud.

## 3. Comparación con cifras publicadas

| Fuente | Volatilidad total, España 2023 | Componentes |
|---|---|---|
| Emanuele, actualización 2015–2026 | 17,1 | Regeneración 3,75; alteración 12,3; partidos <1 %: 1,05 |
| Casal Bértoa, Who Governs (2026) | 17,0 | No se publican |
| Nuestra versión B | 17,51 | Entrada y salida 4,50; estables 13,01 (umbral distinto, ver abajo) |
| Nuestra versión A | 30,68 | Entrada y salida 19,27; estables 11,41 |

**Cómo calcula Emanuele** (libro de códigos del 21/09/2026, sección «Methodological criteria» y nota sobre España):

- **Fusiones y escisiones**, siguiendo a Bartolini y Mair (1990: 311-312):
  - cuando dos o más partidos se fusionan, el nuevo se compara con la suma de los que se fusionan en la elección anterior;
  - cuando un partido se escinde, la suma de los partidos resultantes se compara con el original.
  
  Las dos operaciones cuentan como alteración, no como regeneración. **Es nuestra versión B.**
- **Escisiones:** solo cuentan como escisión las separaciones por decisión oficial de una minoría del partido. Si un dirigente expulsado o que se marcha funda un partido, ese partido es nuevo.
- **Umbral:** un partido entra o sale del sistema si cruza el 1 % nacional. Los partidos por debajo del 1 % en las dos elecciones van en un componente aparte.
- **España:** recalcula los porcentajes **sin los votos en blanco**. Es nuestra decisión 8 (base: votos a candidaturas).

**Posibles causas de la diferencia de 0,4 puntos con Emanuele** (sin comprobar):

1. **PDeCAT 2023.** Nosotros lo tratamos como nuevo. Con la regla de Bartolini y Mair sería una escisión de JxCAT-JUNTS, y se compararía JUNTS + PDeCAT 2023 con JxCAT-JUNTS 2019.
2. **Navarra Suma**, que nosotros asignamos entera a UPN.
3. **CCa y NC-bc.**
4. **Redondeo** y tratamiento de las candidaturas por debajo del 0,1 %.

**La serie histórica depende mucho de la regla.** En 1982, Emanuele da 43,8 y Casal Bértoa 19,7 para la misma elección. No he comprobado por qué, pero muestra que la posición de una elección en la serie (lo que mide H9) cambia con las decisiones sobre fusiones y partidos nuevos.

**Serie de Emanuele para España** (volatilidad total; el ranking es mío, a partir de sus cifras): 1982: 43,8 · 2015: 35,5 · abril 2019: 22,85 · **2023: 17,1** · 2011: 17,0 · 1986: 13,2 · 1979: 12,9 · 1993: 11,45 · noviembre 2019: 11,4 · 2004: 10,8 · 1989: 9,45 · 2000: 8,85 · 1996: 5,75 · 2016: 5,5 · 2008: 5,25. Con esta fuente, 2023 es la cuarta más alta, empatada en la práctica con 2011.

## 4. Lectura sociológica

### 4.1 Lo que separa A de B es una decisión teórica, no un error

El índice de Pedersen (1979) mide el cambio neto de porcentajes entre unidades que se comparan de una elección a otra. **Qué es una unidad** lo decide el investigador. La literatura ha separado dos fuentes de volatilidad:

- **Regeneración, o volatilidad de tipo A, o volatilidad extrasistema:** la que viene de partidos que entran y salen.
  - Chiaramonte y Emanuele (2017) la llaman regeneración.
  - Powell y Tucker (2014) la llaman de tipo A.
  - Mainwaring, Gervasoni y España-Nájera (2017) la llaman extrasistema.
- **Alteración, o volatilidad de tipo B, o volatilidad intrasistema:** la que viene de votantes que cambian entre partidos que siguen existiendo.

Nuestras versiones A y B no son exactamente esas categorías, pero se corresponden con ellas:

- **La versión A** trata como cambio de partido lo que en parte es un cambio de **oferta**: una coalición nueva que reúne a fuerzas que ya existían. Da una medida alta de la renovación de etiquetas.
- **La versión B** se acerca más al **cambio de los votantes entre alternativas estables**. Es la regla que usan Bartolini y Mair (1990) y Emanuele, y por eso **es la comparable con la literatura**.

Propuesta para la sesión 5 (la decide Santos):

- informar de las dos versiones, como ya pide el plan;
- presentar la B como la principal para comparar con otras elecciones y otros países;
- presentar la A como análisis de sensibilidad que mide la renovación de la oferta.

Si se cambia alguna regla de H9, hay que apuntarlo en `docs/desviaciones.md`.

### 4.2 2019→2023: recomposición dentro de los bloques

Con las cifras de la sección 2, el cambio de 2019 a 2023 se concentra en dos movimientos dentro de cada bloque:

- **Derecha:** desaparece Cs (−6,9) y sube el PP (+12,3). VOX baja 2,7.
- **Izquierda:** las candidaturas del espacio de Unidas Podemos y Más País se reúnen en SUMAR (−2,9 respecto a la suma de 2019) y sube el PSOE (+3,7).

La volatilidad entre bloques es pequeña (unos 2,5 puntos, con los bloques provisionales). Eso encaja con lo que describe la literatura española sobre la competición en dos bloques desde 2019:

- Simón (2020) analiza la elección de noviembre de 2019 en términos de lógica de dos bloques y polarización.
- Rodon y Rodríguez (2024) estudian 2023 con las palabras clave concentración del voto, voto estratégico y fragmentación.

De estos dos artículos solo he comprobado los datos bibliográficos y los resúmenes. No he leído el texto completo.

**Lo que no se puede concluir con estos datos:**

1. **La volatilidad neta esconde flujos brutos.** Un 17,5 puede ser la suma de muchos movimientos en sentidos opuestos. Saber quién se movió (votantes de Cs al PP, a la abstención o a VOX) necesita inferencia ecológica o encuestas, como en el bloque E del plan, H1 y H7a. El plan ya lo dice en la sección 2.4.
2. **Una parte del cambio es de oferta, no de demanda.** Cs no se presentó en 2023, así que sus votantes de 2019 tuvieron que elegir otra opción. Ese componente no mide lo mismo que un votante que cambia de partido pudiendo repetir. La versión B lo cuenta dentro de los 4,5 puntos de entrada y salida.
3. **Una elección no prueba un realineamiento.** Key (1955) exige que el cambio sea duradero (plan, sección 3.2). La comparación 2019→2023 sirve como **línea de base** para juzgar 2026: si en 2026 la volatilidad entre bloques sube mucho respecto a esta base, eso apunta a realineamiento; si sigue siendo sobre todo dentro de los bloques, apunta a recomposición de la oferta.

### 4.3 Qué implica para 2026 y para H9

- **La división de Sumar en 2026 es el caso simétrico de 2023.** En la versión A, las candidaturas que salen de SUMAR son partidos nuevos y la volatilidad subirá. En la B, se suman y se comparan con SUMAR 2023. La A y la B pueden volver a separarse mucho, y la regla de H9 daría «no concluyente».
- **Para la regla de Bartolini y Mair, importa cómo se hizo cada separación.** Solo cuenta como escisión si la decidió oficialmente una minoría del partido. Antes de abrir los datos de 2026, hay que documentar con fuentes cómo se produjo cada separación.
- **Serie 1977–2019, versión B:** se puede calcular con los ZIP de Interior y comprobar contra Emanuele elección a elección. Es un conjunto de tests externos muy bueno.
- **Serie 1977–2019, versión A:** no hay ninguna fuente publicada. Exige una tabla de equivalencias por cada par de elecciones (1982 con UCD y CDS, 1986 con Coalición Popular, 1989 con la refundación del PP, 2016 con Unidos Podemos…). Es mucho trabajo. Si no se hace, H9 en la versión A queda sin contrastar, y hay que decirlo en `docs/desviaciones.md` antes de ver 2026.

## 5. Cómo seguir: propuesta para la sesión de VS Code

En orden. Cada paso sigue el ciclo de CLAUDE.md: preguntas a Santos, plan en castellano, código por bloques, ejecución y test. Nada de esto amplía el plan sin que Santos lo decida.

1. **Registrar las fuentes externas.** Descargar con su huella SHA-256 en `datos/originales/referencias/` (son datos de terceros: no se suben a git) y apuntarlas en `docs/fuentes.md`:
   - Emanuele, datos 1945–2015: https://www.vincenzoemanuele.com/uploads/8/0/5/1/80519836/dataset_of_electoral_volatility_and_its_internal_components_in_western_europe__1945-2015_.xlsx
   - Emanuele, actualización 2015–2026: https://www.vincenzoemanuele.com/uploads/8/0/5/1/80519836/update_on_elections_2015-2026.xlsx
   - Emanuele, libro de códigos: https://www.vincenzoemanuele.com/uploads/8/0/5/1/80519836/codebook_and_dataset_information.pdf
   - Casal Bértoa, Who Governs: https://whogoverns.eu/wp-content/uploads/2026/01/Electoral-volatility-2026.xlsx

   Antes de publicar nada derivado, comprobar las condiciones de uso de cada una.
2. **Decidir la tolerancia antes de comparar.** Apuntar en `docs/decisiones.md` qué diferencia con Emanuele se acepta y por qué. Las reglas no son idénticas: umbral del 1 % frente al 0,1 %, PDeCAT, Navarra Suma. Después, un test: la versión B de 2023 dentro de esa tolerancia de 17,1.
3. **Opcional, con el sí de Santos: reproducir la regla de Emanuele.** Una variante que trate el PDeCAT como escisión de JxCAT y use el 1 % como umbral de entrada y salida, para ver si se llega a 17,1. Si se llega, queda demostrado que el código implementa bien la regla de Bartolini y Mair. Si no, se documenta la diferencia.
4. **Descomposición del índice.** Una función que devuelva el total, la parte de entrada y salida y la parte entre grupos estables. Encaja con la medida «Pedersen total y entre bloques» del plan (sección 3.4). Los bloques tienen que ser los fijados en el pre-registro, no los provisionales de esta nota.
5. **Comprobar con fuentes la composición de las coaliciones** marcadas «por comprobar» en la tabla (SUMAR, Navarra Suma, PDeCAT dentro de JxCAT). La fuente primaria son las candidaturas proclamadas que publica el BOE para cada elección.
6. **Serie histórica para H9.** Descargar los ZIP de Interior de 1977 a abril de 2019 y calcular la versión B de todas las elecciones, comprobando cada una contra Emanuele. Decidir con Santos qué se hace con la versión A de la serie (ver 4.3) y apuntarlo antes de abrir 2026.
7. **Comprobación de comprensión.** Santos tiene que poder explicar por qué A y B dan 30,7 y 17,5, y por qué la B es la comparable con la literatura.

## 6. Bibliografía comprobada el 02/12/2026

He comprobado autor, año, título, revista y DOI en catálogos y en las páginas de las editoriales. **No he leído el texto completo de ninguno.** Lo que digo del contenido sale de resúmenes, reseñas y del libro de códigos de Emanuele.

- Bartolini, S. y Mair, P. (1990). *Identity, Competition and Electoral Availability: The Stabilisation of European Electorates 1885–1985*. Cambridge: Cambridge University Press. Reimpresión en ECPR Press, 2007. Las páginas 311-312 (regla de fusiones y escisiones) las cita el libro de códigos de Emanuele; no las he visto en el libro.
- Casal Bértoa, F. (2026). *Database on WHO GOVERNS in Europe and beyond*, PSGo. https://whogoverns.eu (es la forma de cita que pide la propia web).
- Chiaramonte, A. y Emanuele, V. (2017). Party system volatility, regeneration and de-institutionalization in Western Europe (1945–2015). *Party Politics*, 23(4), 376–388. DOI 10.1177/1354068815601330.
- Dalton, R. J., Flanagan, S. C. y Beck, P. A. (eds.) (1984). *Electoral Change in Advanced Industrial Democracies: Realignment or Dealignment?* Princeton: Princeton University Press. Los catálogos dan 1984 y la editorial 1985: hay que decidir cuál citar.
- Emanuele, V. (2015). *Dataset of Electoral Volatility and its internal components in Western Europe (1945–2015)*. Roma: Italian Center for Electoral Studies. DOI 10.7802/1112. Actualización con las elecciones de 2015 a 2026 en la web del autor; libro de códigos del 21/09/2026.
- Key, V. O., Jr. (1955). A theory of critical elections. *The Journal of Politics*, 17(1), 3–18. DOI no encontrado; buscarlo en JSTOR o Crossref.
- Mainwaring, S., Gervasoni, C. y España-Nájera, A. (2017). Extra- and within-system electoral volatility. *Party Politics*, 23(6), 623–635. DOI 10.1177/1354068815625229.
- Orriols, L. y Cordero, G. (2016). The breakdown of the Spanish two-party system: The upsurge of Podemos and Ciudadanos in the 2015 general election. *South European Society and Politics*, 21(4), 469–492. DOI 10.1080/13608746.2016.1198454.
- Pedersen, M. N. (1979). The dynamics of European party systems: Changing patterns of electoral volatility. *European Journal of Political Research*, 7(1), 1–26. DOI 10.1111/j.1475-6765.1979.tb01267.x.
- Powell, E. N. y Tucker, J. A. (2014). Revisiting electoral volatility in post-communist countries: New data, new results and new approaches. *British Journal of Political Science*, 44(1), 123–147. DOI 10.1017/S0007123412000531. Hay una crítica a sus resultados empíricos (Crabtree y Golder, 2016, en la misma revista) que no afecta a la distinción entre tipos.
- Rodon, T. y Rodríguez, I. (2024). A bitter victory and a sweet defeat: The July 2023 Spanish general election. *South European Society and Politics*, 28(3), 335–357. DOI 10.1080/13608746.2024.2326300.
- Simón, P. (2020). Two-bloc logic, polarisation and coalition government: The November 2019 general election in Spain. *South European Society and Politics*, 25(3-4), 533–563. DOI 10.1080/13608746.2020.1857085.

**Correcciones para la bibliografía del plan (sección 16.1):** Pedersen, Bartolini y Mair, Dalton et al., Key y Orriols y Cordero ya están en ella citados de memoria. Con esta comprobación se pueden completar con los datos de arriba. Chiaramonte y Emanuele, Mainwaring et al., Powell y Tucker, Simón, Rodon y Rodríguez, Emanuele y Casal Bértoa serían referencias nuevas. Entran solo si Santos lo aprueba.
