# ¿Fue el 29-N una elección crítica? Plan del estudio

Autor: Santos García Colmena
Versión 0.1, 30 de noviembre de 2026
Estado: plan previo al pre-registro. Todavía no hay código.

## 0. Cómo usar este documento

Este archivo es el punto de partida del proyecto. Lo he preparado para abrirlo en Claude Code y trabajar desde él. Recoge la pregunta de investigación, el marco teórico, las hipótesis, los datos, los métodos, las entregas y las reglas de trabajo.

Tres avisos para quien lo lea:

1. Las cifras de 2026 son del escrutinio provisional y vienen de un agregador, no de los ficheros oficiales. Sirven para orientar el diseño. Ninguna entra en el informe sin recalcularla desde la fuente oficial.
2. Cada fuente de datos lleva una marca: «comprobado» (he visto que existe y qué contiene) o «por comprobar» (lo recuerdo o lo deduzco, y hay que verificarlo al descargar).
3. Los métodos que todavía no conozco llevan la marca (nuevo). Están explicados en el glosario de la sección 15 y los iré aprendiendo con el máster.

Instrucciones para Claude Code en la primera sesión:

- Lee el documento entero antes de proponer nada.
- Guárdalo en el repositorio como `docs/PLAN.md`.
- Crea el `CLAUDE.md` del repositorio a partir de la sección 12, sin añadir reglas que no estén ahí.
- No escribas código de análisis hasta haberme hecho las preguntas de la sección 14.

## 1. Qué quiero hacer

Quiero hacer un estudio académico sobre las elecciones generales del 29 de noviembre de 2026, comparadas con las de 2023 y 2019, y publicarlo en GitHub por entregas. De momento es un proyecto de portfolio. Puede que lo convierta en mi TFM, así que lo planteo con el rigor de un trabajo académico desde el principio.

El proyecto tiene dos objetivos que van juntos:

- Responder a una pregunta de investigación sociológica con datos públicos y métodos reproducibles.
- Aplicar en él todo lo que vea en el máster, de punta a punta. Cada módulo tiene su parte en el estudio (sección 8). Iré aportando la documentación de cada módulo y el enfoque y las herramientas se basarán en ella.

Decisiones ya tomadas:

| Tema | Decisión |
|---|---|
| Carácter | Académico. Portfolio ahora, TFM por decidir |
| Publicación | Por entregas, cada una con su etiqueta de versión en git |
| Idioma | Español. Un README corto en inglés |
| Ámbito | Toda España. La Comunidad de Madrid sirve de muestra de desarrollo para probar el código rápido |
| Elecciones | Núcleo: noviembre de 2019, julio de 2023 y noviembre de 2026. Serie histórica 1977–2026 para dar contexto |
| Código | Lo escribo con Claude Code como guía. Las reglas están en la sección 12 |
| Tono | Neutral. El estudio describe y mide. No valora a ningún partido |

Mi punto de partida técnico a 30 de noviembre de 2026: he visto Python y Git, estoy con Python avanzado, y los siguientes módulos son APIs y Estadística. Vengo de Sociología. He trabajado con microdatos del CIS en SPSS, con tablas de contingencia, chi-cuadrado y V de Cramer.

## 2. Punto de partida: qué se sabe a 30 de noviembre de 2026

### 2.1 Resultados provisionales

Fuente: politicaelectoral.com, que recoge el escrutinio provisional del Ministerio del Interior. No es la fuente oficial. La página da el escrutinio por terminado, pero en otro punto habla del 99,99 % de las mesas.

| Candidatura | Votos 2026 | % válidos | Escaños 2026 | Escaños 2023 | Diferencia |
|---|---:|---:|---:|---:|---:|
| PP | 9.203.551 | 32,53 | 132 | 137 | −5 |
| PSOE | 8.168.941 | 28,88 | 116 | 121 | −5 |
| Vox | 4.555.225 | 16,10 | 52 | 33 | +19 |
| Sumar | 1.434.767 | 5,07 | 10 | 31 | −21 |
| ERC | 849.520 | 3,00 | 11 | 7 | +4 |
| EH Bildu | 514.281 | 1,82 | 7 | 6 | +1 |
| Junts | 428.895 | 1,52 | 5 | 7 | −2 |
| Adelante Andalucía | 541.427 | 1,91 | 4 | 0 | +4 |
| Compromís | 395.727 | 1,40 | 3 | 0 | +3 |
| BNG | 287.072 | 1,01 | 3 | 1 | +2 |
| PNV | 257.067 | 0,91 | 3 | 5 | −2 |
| CC | 129.066 | 0,46 | 2 | 1 | +1 |
| UPN | 118.540 | 0,42 | 2 | 1 | +1 |
| SALF | 462.618 | 1,64 | 0 | 0 | 0 |

Otros datos provisionales: 28.593.848 votantes, 28.290.539 votos válidos, 303.309 nulos y 359.232 en blanco. PP y Vox suman 184 escaños (170 en 2023). La mayoría absoluta son 176.

Aviso sobre las candidaturas: en 2023 varias fuerzas que ahora se presentan por separado iban dentro de Sumar (al menos Compromís). La comparación directa de siglas engaña. Hace falta una tabla de equivalencias (sección 6.2).

### 2.2 La participación hay que medirla siempre igual

El 79,52 % de 2026 sale de dividir los votantes entre los electores residentes en España (CER): 28.593.848 / 35.958.711. No incluye a los residentes en el extranjero (CERA), cuyo voto se cuenta en el escrutinio general.

Varios medios comparan ese 79,52 % con el 66,59 % de 2023 y hablan de casi 13 puntos de subida. Esa comparación mezcla dos definiciones, porque el 66,59 % de 2023 sí incluye el censo CERA. Con la misma definición (solo residentes en España), 2023 tuvo un 70,40 %. La subida comparable es de unos 9 puntos.

Sigue siendo la participación más alta desde 1982 (79,97 %) y, con los datos que recuerdo, el segundo mayor salto entre dos elecciones generales, por detrás del de 1979 a 1982. Las dos cosas las calculo yo en la entrega 1 con una sola definición para toda la serie.

Cuando se sume el CERA, la participación oficial de 2026 bajará varios puntos, porque el censo CERA es de 2.769.645 electores y vota una parte pequeña.

### 2.3 El electorado de 2026 no es el de 2023

Cifras del censo publicadas por el INE para el 29-N (comprobado en prensa, por comprobar en la fuente oficial): 38.728.356 electores, de los que 35.958.711 son residentes en España y 2.769.645 residentes en el extranjero. 1.615.127 residentes han cumplido 18 años desde julio de 2023.

Cuentas aproximadas con residentes en España. Las cifras de 2023 las pongo de memoria y hay que comprobarlas:

| Concepto | 2023 | 2026 | Cambio |
|---|---:|---:|---:|
| Electores residentes (CER) | 35,14 M | 35,96 M | +0,8 M |
| Votantes | 24,7 M | 28,6 M | +3,9 M |
| Abstención | 10,4 M | 7,4 M | −3,0 M |

Entre las dos elecciones han entrado en el censo los jóvenes que cumplieron 18 años y las personas nacionalizadas, y han salido los fallecidos y quienes emigraron. Las salidas se concentran en los mayores. Cualquier estimación de trasvases tiene que contar con estas altas y bajas.

En votos, y siempre con datos provisionales frente a los definitivos de 2023: PP sube alrededor de 1,0 millones, PSOE 0,35 millones, Vox 1,5 millones, y Sumar pierde 1,6 millones (parte de ellos están ahora en candidaturas que antes iban dentro). Con casi cuatro millones de votantes más, un partido puede ganar votos y perder porcentaje. El estudio trabaja con las dos magnitudes y dice siempre cuál usa.

### 2.4 Una primera lectura que cuestiona mi intuición

Mi intuición era que 2026 es un fenómeno muy volátil. Un cálculo orientativo con los porcentajes provisionales da una volatilidad agregada de Pedersen de unos 11 puntos, contando las escisiones de Sumar como partidos nuevos. Es un valor moderado. Las elecciones de 1982 y de 2015 quedaron muy por encima según la literatura.

Si se confirma, el 29-N combina una movilización excepcional con una volatilidad neta moderada. Eso cambia la pregunta: puede que lo que ha cambiado no sea tanto a quién vota la gente como quién vota. La volatilidad agregada es un saldo neto y puede esconder muchos movimientos individuales que se compensan. Por eso el estudio necesita estimar los flujos y no quedarse en los saldos.

### 2.5 Qué dicen las encuestas previas sobre los jóvenes

En los barómetros del CIS de 2025 y 2026 recogidos por la prensa, entre hombres de 18 a 24 años Vox tenía un 25,5 % y el PSOE un 13,4 %. Entre mujeres de esa edad, Vox un 12,3 % y el PSOE un 31,8 %. Son datos anteriores a la elección, de intención de voto, y están citados de segunda mano. Los compruebo con los microdatos.

## 3. Pregunta de investigación y marco teórico

### 3.1 La pregunta

Pregunta principal:

> ¿Fue el 29-N una elección crítica? ¿Están la edad, el género y la vivienda sustituyendo a la clase social, la religión y el territorio como divisiones que ordenan el voto en España?

Preguntas secundarias:

1. ¿De dónde salen los 3,9 millones de votantes nuevos y a quién han votado?
2. ¿El crecimiento de Vox se explica por movilización (abstencionistas y electores nuevos) o por conversión (votantes que venían de otros partidos)?
3. ¿Dónde ha ido el voto que pierde Sumar, y cuántos escaños cuesta al bloque de izquierda presentarse en más candidaturas?
4. ¿Hay una brecha de voto entre hombres y mujeres jóvenes mayor que en el resto de edades y mayor que en 2023?
5. ¿El cambio de voto está asociado a la situación de vivienda, una vez descontada la renta?
6. ¿Es 2026 excepcional dentro de la serie 1977–2026 o encaja en un ciclo?

### 3.2 El concepto central

V. O. Key (1955) llamó elección crítica a la que altera las lealtades de voto de forma brusca y duradera. Burnham (1970) añadió rasgos observables: alta participación, alta intensidad y aparición de temas nuevos que cortan a los partidos existentes. Dalton, Flanagan y Beck (1984) distinguieron dos salidas: realineamiento (el voto se reordena sobre divisiones nuevas) y desalineamiento (el voto se suelta de cualquier división estable y fluctúa).

La palabra «duradera» impone un límite que digo desde ahora. Una sola elección no puede probar que un cambio es duradero. Este estudio puede comprobar si se dan las condiciones necesarias de una elección crítica y si los datos son compatibles con un realineamiento. La confirmación depende de las elecciones siguientes.

La pregunta 2 tiene un antecedente clásico. El realineamiento del New Deal se discutió en estos mismos términos: Andersen (1979) defendió que se debió a la movilización de votantes nuevos, y Erikson y Tedin (1981) que se debió a la conversión de votantes antiguos. Es el mismo debate con datos de 2026.

### 3.3 Las perspectivas que compiten

| Perspectiva | Qué sostiene | Qué predice para 2026 | Referencias |
|---|---|---|---|
| Elección crítica y realineamiento | El voto se reordena de golpe sobre divisiones nuevas | Las variables nuevas explican el voto mejor que las viejas, y el cambio se concentra en grupos concretos | Key (1955), Burnham (1970), Dalton et al. (1984) |
| Desalineamiento | El voto se desliga de la estructura social | Ninguna variable social explica bien el voto. Mucho cambio individual sin patrón | Dalton et al. (1984) |
| Divisiones sociales (cleavages) | Clase, religión y centro-periferia estructuran los sistemas de partidos. Hoy se discute una división nueva ligada a la globalización | Las divisiones clásicas pierden peso. Gana peso el eje cultural | Lipset y Rokkan (1967), Kriesi et al. (2008), Hooghe y Marks (2018) |
| Generaciones políticas | Lo vivido entre los 17 y los 25 años marca el voto de una cohorte de forma duradera | Las cohortes que llegaron a la edad adulta con la crisis de vivienda votan distinto a las anteriores con la misma renta | Mannheim (1928), Franklin (2004) para la participación |
| Vivienda y propiedad | La posición en el mercado de vivienda genera preferencias políticas propias | Propietarios e inquilinos de la misma edad y renta votan distinto. El cambio es mayor donde más pesa el alquiler | Ansell (2014), Adler y Ansell (2020) |
| Brecha de género | Las mujeres se han movido a la izquierda de los hombres en las democracias ricas. Se discute si la brecha se abre entre los jóvenes | Brecha mayor entre menores de 30 que en el resto, y mayor que en 2023 | Inglehart y Norris (2000) |
| Geografía del descontento | Los territorios en declive votan contra el sistema establecido | El cambio se concentra en municipios que pierden población y servicios | Rodríguez-Pose (2018) |
| Castigo y partidos retadores | La corrupción y las crisis castigan a los partidos de gobierno y benefician a los que no han gobernado | Los votantes reactivados declaran más descontento y eligen partidos sin responsabilidad de gobierno | Anduiza et al. (2013), Hobolt y Tilley (2016), De Vries y Hobolt (2020) |
| Salida, voz y lealtad | Ante el descontento se puede abandonar (abstención), protestar (cambiar de voto) o seguir | Parte del voto perdido por la izquierda va a la abstención y no a otros partidos | Hirschman (1970) |

Sobre España hay literatura reciente que debo revisar antes de la entrega 4: Orriols y Cordero (2016) sobre la ruptura del bipartidismo en 2015, y Turnbull-Dugarte (2019) y Rama et al. (2021) sobre Vox. Pavía publica matrices de transferencia de voto con inferencia ecológica. No sé todavía qué se ha publicado sobre el 29-N. Hay que mirarlo antes de afirmar que algo es nuevo.

### 3.4 De los conceptos a las medidas

| Concepto | Indicador | Nivel | Fuente |
|---|---|---|---|
| Movilización | Cambio de participación sobre CER | Sección, provincia | Interior |
| Volatilidad neta | Índice de Pedersen, total y entre bloques | Provincia, nación | Interior |
| Volatilidad individual | Proporción de votantes que cambian de opción | Individuo, sección (estimada) | CIS, inferencia ecológica |
| Fragmentación | Número efectivo de partidos | Provincia, nación | Interior |
| Edad | Porcentaje de población por grupos de edad. Edad del entrevistado | Sección, individuo | INE, CIS |
| Género | Sexo del entrevistado. Interacción con la edad | Individuo | CIS |
| Vivienda | Porcentaje de hogares en alquiler, precio del alquiler y su evolución. Régimen de tenencia del entrevistado si se pregunta | Sección, municipio, individuo | Censo 2021, SERPAVI, CIS |
| Clase | Renta media y su distribución. Ocupación y clase subjetiva | Sección, individuo | Atlas de renta del INE, CIS |
| Religión | Religiosidad declarada | Individuo | CIS |
| Territorio | Comunidad, tamaño de municipio, evolución de la población | Municipio | INE |
| Descontento | Valoración de la situación política, principal problema del país, confianza | Individuo, serie mensual | CIS |
| Agenda de corrupción y vivienda | Porcentaje que los cita como problema, mes a mes | Serie mensual | Barómetros del CIS |
| Redes sociales | Medio por el que se informa, si el CIS lo pregunta | Individuo | CIS |

Las redes sociales solo entran por esta última vía. Los datos de las plataformas no son accesibles a un coste razonable. Si el CIS no lo pregunta en los estudios electorales, el factor queda fuera y el informe lo dice. En ningún caso se puede afirmar que las redes causan el voto.

### 3.5 Qué aporta el estudio

No prometo un hallazgo. Lo que puedo ofrecer es un diseño poco habitual en trabajos de este tipo:

1. Tres estimaciones independientes de los trasvases de voto (inferencia ecológica con secciones, encuesta preelectoral del CIS de 45.000 entrevistas y encuesta postelectoral), comparadas celda a celda.
2. Hipótesis registradas con fecha en git antes de mirar los datos por sección de 2026.
3. Una prueba directa de «divisiones viejas frente a nuevas» con el mismo modelo en tres elecciones.
4. Contrafactuales de escaños con la ley D'Hondt para separar el efecto de la movilización del de la fragmentación.
5. Un conjunto de datos armonizado por sección censal para 2019, 2023 y 2026, publicado en abierto.

## 4. Hipótesis

Cada hipótesis dice qué mido, qué resultado la apoya y cuál la refuta. Los umbrales son una propuesta. Los cierro en el pre-registro (entrega 0) y después no se tocan. Si cambio algo tras ver los datos, queda anotado en `docs/desviaciones.md`.

**H1. Movilización.** Más de la mitad del aumento neto de votos de Vox entre 2023 y 2026 procede de personas que no votaron en 2023 (abstencionistas y electores nuevos).
- Medida: matriz de transferencias 2023→2026 por tres vías (sección 7, bloque E).
- La apoya: proporción superior al 50 % en al menos dos de las tres fuentes, con intervalos que no incluyen el 50 %.
- La refuta: proporción inferior al 50 % en al menos dos fuentes.
- No concluyente: las fuentes discrepan. En ese caso informo del rango.

**H2. Participación y edad.** La participación subió más en las secciones con más población joven, con la participación de 2023 controlada.
- Medida: regresión del cambio de participación sobre el porcentaje de población de 18 a 34 años, con renta, tamaño de municipio y participación previa como controles.
- Dificultad: las secciones que ya votaban mucho en 2023 tienen menos margen de subida. Hay que modelarlo (transformación logit de la participación o control por el nivel inicial).
- La refuta: coeficiente nulo o negativo con un tamaño de efecto relevante.

**H3. La edad como división.** La asociación entre edad y voto es más fuerte en 2026 que en 2023 y en 2019.
- Medida: V de Cramer entre grupo de edad y voto en los tres estudios postelectorales del CIS, con su intervalo. Después, efectos marginales de la edad en un modelo logístico multinomial (nuevo).
- La apoya: V mayor en 2026, con intervalos que no se solapan con los de 2019.
- La refuta: V igual o menor.

**H4. Brecha de género entre los jóvenes.** Entre los menores de 30 años, la diferencia entre hombres y mujeres en el voto a Vox es mayor que en el resto de edades, y mayor que la de 2023.
- Medida: diferencia de proporciones con intervalo de confianza, y término de interacción sexo × edad en el modelo logístico.
- La refuta: brecha similar en todas las edades, o similar a la de 2023.

**H5. Vivienda.** Con la renta controlada, el voto cambia más donde pesa más el alquiler y donde más ha subido su precio. Entre los menores de 40 años, no ser propietario se asocia a un voto distinto al de los propietarios de su misma edad y renta.
- Medida territorial: regresión del cambio de voto por sección sobre el porcentaje de alquiler y la evolución del precio.
- Medida individual: solo si el CIS pregunta el régimen de tenencia. Si no, cruzo la edad del entrevistado con indicadores de vivienda de su provincia.
- La refuta: el efecto de la vivienda desaparece al controlar por renta y edad.

**H6. Descontento.** Quienes no votaron en 2023 y sí en 2026 declaran más descontento político que quienes votaron las dos veces, y eligen en mayor proporción partidos que no han gobernado.
- Medida: comparación de grupos en el postelectoral del CIS.
- Contraste territorial entre dos predicciones rivales: el cambio se concentra en municipios que pierden población (geografía del descontento) o en periferias metropolitanas con vivienda cara.

**H7. Izquierda.** La mayor parte del voto que pierde Sumar va a otras candidaturas de izquierda o a la abstención, y una parte menor va a partidos del otro bloque. Además, presentarse en más candidaturas reduce los escaños para los mismos votos.
- Medida: fila de Sumar en la matriz de transferencias. Simulación D'Hondt con las candidaturas agrupadas como en 2023.
- La refuta: la mayor parte del voto perdido cruza de bloque, o la simulación da una diferencia de escaños nula.

**H8. Divisiones viejas y nuevas.** La clase social y la religiosidad explican menos el voto en 2026 que en 2019. La edad, el sexo y la vivienda explican más.
- Medida: mismo modelo en 2019, 2023 y 2026, con la contribución de cada bloque de variables al ajuste. Prueba complementaria con aprendizaje automático (sección 7, bloque I).
- La refuta: contribuciones estables en las tres elecciones.

**H9. Excepcionalidad histórica.** El salto de participación de 2026 está entre los dos mayores de la serie 1977–2026. La volatilidad agregada no está entre las tres mayores.
- Esta hipótesis recoge la lectura de la sección 2.4. Si la volatilidad sí resulta de las más altas, mi lectura preliminar era incorrecta.

## 5. Diseño

El estudio trabaja en tres niveles. Cada uno responde a preguntas que los otros no pueden responder.

| Nivel | Unidad | Elecciones | Para qué sirve | Límite |
|---|---|---|---|---|
| Agregado | Provincia y nación | 1977–2026 | Índices, serie histórica, escaños | No dice nada de grupos sociales |
| Territorial | Sección censal (unas 36.000) | 2019-N, 2023, 2026 | Dónde cambia el voto y con qué perfil social | Falacia ecológica: un patrón entre secciones no prueba un patrón entre personas |
| Individual | Persona entrevistada | 2019-N, 2023, 2026 | Quién cambia, con qué edad, sexo y opiniones | Error de muestreo, recuerdo de voto sesgado, no llega al territorio pequeño |

La triangulación consiste en dar por sólida una conclusión solo cuando los niveles que pueden hablar de ella coinciden. Si no coinciden, el informe presenta las dos cifras y la discrepancia.

## 6. Datos

### 6.1 Inventario

| Fuente | Qué contiene | Nivel | Estado |
|---|---|---|---|
| Ministerio del Interior, área de descargas de infoelectoral | Resultados oficiales desde 1977. Ficheros de ancho fijo por mesa, municipio y ámbito superior | Mesa | Comprobado: `infoelectoral.interior.gob.es/es/elecciones-celebradas/area-de-descargas/`. Por comprobar: cuándo sube los definitivos de 2026 |
| Web oficial de resultados provisionales del 29-N | Escrutinio provisional | Mesa (si ofrece descarga) | Por comprobar: en elecciones anteriores ofrecía descarga por mesas |
| Paquete de R `infoelectoral` (rOpenSpain) | Descarga y lee los ficheros de Interior | Mesa | Comprobado. Sirve de referencia para validar mi lector en Python |
| INE, Atlas de Distribución de Renta de los Hogares | Renta media y mediana, distribución, indicadores demográficos | Sección | Comprobado: edición con datos de 2024 publicada el 19/10/2026. Por comprobar: indicadores disponibles por sección en esa edición |
| INE, Censo anual de población | Población por sexo, edad, nacionalidad, país de nacimiento, estudios | Sección (ámbito declarado) | Comprobado que la operación llega a sección. Por comprobar: qué tablas se descargan por sección y a qué fecha |
| INE, Censo de Población y Viviendas 2021 | Régimen de tenencia de la vivienda | Sección | Por comprobar: que el porcentaje de alquiler está publicado por sección |
| Ministerio de Vivienda, sistema de referencia del precio del alquiler (SERPAVI) | Precio del alquiler por metro cuadrado | Municipio, distrito y sección | Por comprobar: último año y formato de descarga |
| INE, cartografía de secciones censales | Contornos de las secciones de cada año | Sección | Por comprobar: años disponibles y formato |
| CIS, estudio 3584, preelectoral de 2026 | 45.000 entrevistas telefónicas del 7 de octubre al 7 de noviembre. Recuerdo de voto de 2023, sexo, edad, estudios, ocupación, clase subjetiva, ideología, religiosidad | Individuo, con provincia | Comprobado: avance de microdatos publicado el 23/11/2026 |
| CIS, estudio 3420, postelectoral de 2023 | Voto declarado en 2023 y variables sociales | Individuo | Comprobado que existe. Por comprobar: descarga de microdatos |
| CIS, postelectoral de noviembre de 2019 | Lo mismo para 2019 | Individuo | Por comprobar: número de estudio |
| CIS, postelectoral de 2026 | Voto declarado en 2026 y recuerdo de 2023 | Individuo | No existe todavía. Previsible en los primeros meses de 2027, sin fecha confirmada |
| CIS, barómetros mensuales 2023–2026 | Principales problemas del país, valoración política | Serie mensual | Por comprobar: serie descargable |
| Congreso de los Diputados, datos abiertos | Diarios de sesiones e intervenciones | Texto | Por comprobar: formato y cobertura de la legislatura 2023–2026 |

El lector de los ficheros de Interior es la primera pieza técnica. Los ficheros `.DAT` son de ancho fijo y su diseño de registro viene en un documento dentro de cada zip. Por lo que recuerdo, hay diez tipos de fichero (control, proceso, candidaturas, candidatos, datos de municipios, candidaturas de municipios, datos de ámbito superior, candidaturas de ámbito superior, datos de mesas y candidaturas de mesas). Las posiciones de cada campo se leen del documento oficial, no de mi memoria. La codificación de caracteres también hay que comprobarla.

### 6.2 Decisiones de tratamiento

Estas decisiones afectan a todos los resultados. Cada una queda escrita en `docs/decisiones.md` con su motivo.

1. **Participación.** Siempre votantes sobre electores residentes en España (CER). El CERA se analiza aparte. En los ficheros de Interior aparece con un código de municipio especial por provincia (por comprobar: 999).
2. **Equivalencias de candidaturas.** Una tabla hecha a mano y documentada que relaciona cada candidatura de cada elección con un partido, una familia y un antecesor. Sumar en 2023 era una coalición amplia y en 2026 varias de sus fuerzas van aparte. El índice de Pedersen cambia según se trate a las escisiones como partidos nuevos o como continuación. Calculo las dos versiones (Bartolini y Mair, 1990).
3. **Bloques.** La asignación de partidos a bloques no la decido yo. Sale de la posición media que los entrevistados del CIS dan a cada partido en la escala ideológica de 1 a 10. Los partidos de ámbito territorial se presentan también por separado.
4. **Armonización de secciones.** El seccionado cambia cada año (se parten y se fusionan secciones). Para comparar 2023 con 2026 necesito unidades estables. Regla base: emparejar por código, y agregar al distrito o al municipio las secciones que no casan o cuyo censo cambia más de un umbral por fijar. Alternativa (nuevo): repartir por superposición de los contornos de los dos años.
5. **Desfase de las covariables.** La tenencia de vivienda es de 2021 y la renta de 2024. El voto es de 2026. Lo declaro como límite y, donde hay serie, uso la evolución además del nivel.
6. **Ponderación del CIS.** La muestra del estudio 3584 tiene un mínimo de 300 entrevistas por provincia, así que no es proporcional. Todas las estimaciones nacionales usan el peso del fichero.
7. **Intención y recuerdo de voto.** La intención preelectoral no es el voto. El recuerdo de voto está sesgado: se declara menos abstención de la real y se tiende a recordar haber votado al ganador. Como comprobación de sensibilidad, repondero la muestra para que el recuerdo de voto de 2023 coincida con el resultado real (calibración o raking, nuevo) y comparo con y sin ese ajuste.
8. **Votos y porcentajes.** Con 3,9 millones de votantes más, cada tabla dice si usa votos, porcentaje sobre válidos o porcentaje sobre censo.

### 6.3 Modelo de datos

Un esquema en estrella, que es lo que veré en el módulo de SQL:

- Tabla de hechos `votos`: una fila por elección, unidad territorial y candidatura, con los votos.
- Tabla de hechos `participacion`: una fila por elección y unidad territorial, con censo, votantes, nulos y blancos.
- Dimensiones: `eleccion`, `territorio` (mesa, sección, distrito, municipio, provincia, comunidad), `candidatura` (con partido, familia, bloque y antecesor) e `indicadores_seccion` (renta, edad, vivienda, por año).

En el repositorio los datos procesados se guardan en Parquet. Para consultarlos con SQL en local uso el motor que marque el profesor del módulo. Si hace falta uno que funcione sin instalar servidor, DuckDB o SQLite.

### 6.4 Controles de calidad

Antes de analizar nada, los datos pasan estas comprobaciones automáticas:

- La suma de las mesas coincide con el total municipal de Interior, y la de municipios con el provincial.
- Votantes = votos a candidaturas + blancos + nulos, en cada mesa.
- Ningún porcentaje fuera de 0–100. Ninguna mesa con más votantes que censo sin explicación (hay casos legítimos, como interventores, que hay que documentar).
- Mi función D'Hondt reproduce los 350 escaños oficiales de cada elección.
- Los totales nacionales coinciden con los publicados en el BOE.
- Número de secciones sin emparejar entre años, y porcentaje de censo que representan.

## 7. Métodos

Cada bloque dice qué pregunta responde, con qué técnica y cómo se valida. Marco como «base» lo que hago seguro y como «ampliación» lo que depende del tiempo y de lo que vea en el máster.

### Bloque A. Índices agregados y serie histórica

- Pregunta: ¿es 2026 excepcional? (H9)
- Base: participación sobre CER, índice de Pedersen total y entre bloques, número efectivo de partidos de Laakso y Taagepera, desproporcionalidad de Gallagher. Por provincia y nación, de 1977 a 2026.
- Validación: comparar mis valores de elecciones pasadas con los publicados en la literatura.

### Bloque B. Ley D'Hondt y contrafactuales de escaños

- Pregunta: ¿cuántos escaños se explican por la fragmentación y cuántos por el cambio de voto? (H7)
- Base: una función propia que reparte escaños por circunscripción con la barrera del 3 %. Simulaciones: candidaturas agrupadas como en 2023, y resultado de 2026 con la participación de 2023 (usando la matriz del bloque E).
- Validación: reproducir los escaños oficiales de tres elecciones.
- Es la primera pieza de código que quiero escribir. Tiene funciones, bucles, pruebas y un resultado comprobable.

### Bloque C. Descripción y contrastes por sección

- Pregunta: ¿qué perfil tienen las secciones donde más cambia el voto y la participación? (H2, H5)
- Base: estadísticos descriptivos, correlaciones, comparación de medias, intervalos de confianza. Lo que veré en Estadística.
- Cuidado: con 36.000 secciones casi cualquier diferencia sale estadísticamente significativa. Informo tamaños de efecto e intervalos, no solo p-valores. Las secciones se ponderan por su censo.

### Bloque D. Regresión

- Pregunta: ¿qué variables se asocian al cambio de voto con las demás controladas? (H2, H5, H6)
- Base: regresión lineal del cambio de porcentaje sobre las características de la sección, con errores estándar agrupados por provincia.
- Ampliaciones (nuevo): regresión con efectos espaciales, porque las secciones vecinas se parecen y eso rompe el supuesto de independencia. Modelo multinivel (secciones dentro de municipios dentro de provincias). Tratamiento composicional de los porcentajes de voto, que suman 100 y por eso no son independientes entre sí.
- Validación: diagnóstico de residuos, mapa de residuos, misma regresión a nivel de municipio para ver si el resultado depende de la unidad elegida (problema de la unidad espacial modificable).

### Bloque E. Trasvases de voto

- Pregunta: ¿de dónde viene y adónde va cada voto? (H1, H7)
- Técnica (nuevo): inferencia ecológica. Estima la tabla de 2023 por 2026 (qué hicieron en 2026 los que votaron a cada opción en 2023) a partir de los resultados de las dos elecciones en miles de unidades pequeñas.
- Opciones de origen: PP, PSOE, Vox, Sumar, resto, abstención y altas del censo. Opciones de destino: las principales candidaturas de 2026, resto, abstención y bajas del censo.
- Tres vías que se comparan:
  1. Inferencia ecológica con secciones. Base: regresión de Goodman como referencia simple. Método principal: programación lineal bajo la hipótesis de homogeneidad (paquete `lphom` de R, de Pavía y Romero, versión 0.3.5-7, comprobado). Alternativa en Python: `PyEI` (versión 1.1.4, comprobado), con modelos bayesianos que tardan más con tantas unidades.
  2. Encuesta preelectoral del CIS (estudio 3584): recuerdo de voto de 2023 cruzado con intención de voto.
  3. Encuesta postelectoral del CIS, cuando salga: recuerdo de 2023 cruzado con voto declarado en 2026.
- Supuesto que hay que vigilar: la inferencia ecológica supone que los votantes de un partido se comportan de forma parecida en todas las secciones. Si en unas zonas los abstencionistas van a un partido y en otras a otro, la estimación se sesga. Mitigación: estimar por provincia o por tipo de sección (bloque F) y agregar después.
- Validación: aplicar el mismo método a 2019→2023 y comparar con el postelectoral de 2023, que ya existe. Si ahí falla, sé cuánto fiarme en 2026.
- Decisión abierta: `lphom` está en R, que no he usado. Opciones en la sección 14.

### Bloque F. Tipología de secciones

- Pregunta: ¿qué tipos de territorio hay y cómo votó cada uno?
- Base (lo veré en Minería): análisis de componentes principales para resumir las variables sociales y agrupamiento (clustering) para formar tipos de sección. Después, voto y cambio de voto por tipo.
- Validación: estabilidad de los grupos con distintas semillas y distinto número de grupos. Los grupos tienen que poder describirse en una frase.

### Bloque G. Análisis espacial

- Pregunta: ¿el cambio forma zonas continuas o está repartido? (H6)
- Técnica (nuevo): autocorrelación espacial global (I de Moran) y local (LISA), que localiza zonas donde las secciones vecinas cambian en el mismo sentido.
- Salida: mapas estáticos para el informe y un mapa interactivo.

### Bloque H. Análisis individual con el CIS

- Pregunta: ¿quién vota qué y quién ha cambiado? (H3, H4, H5, H6, H8)
- Paso 1, con lo que ya sé: tablas de contingencia ponderadas, chi-cuadrado y V de Cramer, replicadas igual en los tres estudios.
- Paso 2 (lo veré en Minería): regresión logística del voto a cada partido y de la participación, con efectos marginales. Interacción sexo × edad para la brecha de género.
- Paso 3, ampliación (nuevo): logística multinomial, y variables de contexto de la provincia del entrevistado (precio del alquiler) cruzadas con su edad.
- Edad, periodo y cohorte: con tres elecciones no se puede separar el efecto de tener 20 años del efecto de haber nacido en 2005. Lo digo como límite. Base: tabla de cohortes, que sigue a cada generación de una elección a la siguiente. Ampliación: series más largas de barómetros.
- La clase social se mide de dos formas, subjetiva y por ocupación, y se informa de las dos.

### Bloque I. Divisiones viejas frente a nuevas con aprendizaje automático

- Pregunta: ¿lo que explicaba el voto antes sigue explicándolo? (H8)
- Diseño: entreno un modelo con el cambio 2019→2023 por sección y le pido que prediga el cambio 2023→2026. Si acierta mucho menos que dentro de su propio periodo, las relaciones entre estructura social y voto han cambiado. Hago lo mismo con los datos individuales del CIS.
- Herramientas: las del módulo de Machine Learning (el dossier cita PyCaret, LIME, MLflow y H2O). La importancia de las variables se compara entre elecciones.
- Cuidado: si las secciones de entrenamiento y de prueba se reparten al azar, las vecinas se filtran información y el acierto sale inflado. La validación se hace por bloques geográficos (provincias enteras en prueba).
- Un modelo que predice bien no demuestra causas. Este bloque mide estabilidad de patrones, nada más.

### Bloque J. Agenda, calendario del cambio y redes

- Pregunta: ¿cuándo empezó el cambio y con qué temas coincide?
- Base: serie mensual del CIS con el porcentaje que cita la vivienda y la corrupción como problemas, 2023–2026. Serie de estimaciones de voto de las encuestas publicadas, para fechar cuándo empieza a moverse cada partido (series temporales, que veré en Minería).
- Ampliación con Text Mining: temas en los diarios de sesiones del Congreso durante la legislatura. Mide la agenda parlamentaria, no la opinión pública.
- Redes: la matriz de transferencias del bloque E es un grafo dirigido entre opciones de voto. Se puede medir qué opciones reciben y cuáles reparten. Otra red: provincias o municipios unidos por su parecido electoral, con detección de comunidades en 2023 y en 2026 para ver si el mapa se reorganiza.
- Coincidir en el tiempo no es causar. El informe usa «coincide con» y «se asocia a».

### Bloque K. Comprobaciones de sensibilidad

- Repetir los modelos principales con distintas decisiones razonables (unidad territorial, controles, ponderación, tratamiento de las escisiones) y enseñar cómo cambia el resultado. La versión completa se llama curva de especificación (nuevo; Simonsohn et al., 2020).
- Prueba placebo: los mismos modelos con una variable que no debería tener relación. Si sale efecto, el modelo recoge otra cosa.
- Todas las hipótesis se informan, salgan como salgan.

## 8. El máster de punta a punta

### 8.1 Regla general

Cada módulo del máster se aplica en el proyecto. Distingo dos tipos de aplicación:

- **Núcleo**: la pieza entra en el informe académico porque responde a una hipótesis.
- **Banco de pruebas**: la pieza usa los datos del proyecto para practicar lo que enseña el módulo, pero no hace falta para responder a la pregunta. Va en `practicas/` y lo digo así. No fuerzo una técnica dentro del estudio solo para decir que la he usado.

La tarea evaluable de cada módulo va primero y la hago por mi cuenta. El proyecto es donde afianzo lo aprendido.

### 8.2 Protocolo cuando empieza un módulo

1. Copio la documentación del módulo (apuntes, notebooks, enunciado de la tarea, transcripciones) en `material_master/<módulo>/`. Esa carpeta está fuera de git porque el material es de los profesores y el repositorio es público.
2. Claude Code la lee entera antes de proponer nada.
3. Escribimos la ficha del módulo en `docs/modulos/<módulo>.md`: qué enseña, con qué herramientas y convenciones, qué pide la tarea, qué pieza del estudio le corresponde.
4. La pieza se diseña primero con las herramientas y el enfoque del profesor. Lo que Claude Code proponga de más se marca como ampliación y se explica por qué merece la pena.
5. Al cerrar el módulo, apunto en `docs/mapa-de-aprendizaje.md` cada concepto visto y el archivo del repositorio donde lo he aplicado.

Si la documentación del módulo contradice este plan (otra herramienta, otro orden, otro enfoque), manda la documentación y se corrige el plan.

### 8.3 Módulo a módulo

La lista sale del dossier del máster y de lo que llevo visto en el campus. El orden real lo marca el campus.

| Módulo | Qué aplico en el estudio | Herramientas previstas en el máster | Ampliación posible | Tipo |
|---|---|---|---|---|
| Programación Python | Lector de los ficheros de Interior, funciones de índices, ley D'Hondt, CSV a Parquet | Python, Pandas, NumPy | Tests con pytest | Núcleo |
| Python avanzado | Organizar el código en módulos y funciones reutilizables. Lo que marque la documentación | Por ver | Validación de datos con pandera | Núcleo |
| Git y GitHub | Todo el flujo: ramas por entrega, etiquetas de versión, README, pre-registro con fecha | Git, GitHub, Markdown | Integración continua que pasa los tests en cada subida | Núcleo |
| APIs | Descarga de indicadores del INE por su API. Descarga automática de Interior y del CIS | Por ver | Publicar una API propia de consulta en Productivizar | Núcleo |
| Estadística | Bloques A, C y parte del D y del H: descriptiva, intervalos, contrastes, regresión | Por ver | Tamaños de efecto, remuestreo | Núcleo |
| Bases de datos SQL | Modelo en estrella de la sección 6.3. Vistas con los índices. Consultas con JOIN y GROUP BY | SQL (el dossier cita SQL Server) | DuckDB para que cualquiera lo reproduzca sin servidor | Núcleo |
| Bases de datos NoSQL | Guardar como documentos lo que tiene forma de documento: los libros de códigos del CIS (variables con sus categorías, distintas en cada estudio) y las intervenciones del Congreso con sus metadatos | MongoDB | Agregaciones para contar intervenciones por partido y tema | Núcleo si hago la parte de texto. Si no, banco de pruebas |
| Business Intelligence con Tableau | Panel público con la historia del estudio en pocas pantallas | Tableau | Publicación en Tableau Public | Núcleo (comunicación) |
| Tecnologías del Big Data | Todas las generales desde 1977 por mesa en un almacén en la nube. Consultas sobre la serie completa | Hadoop, Hive, BigQuery, Dataproc | Carga programada | Banco de pruebas. El volumen no lo exige y lo digo |
| Spark | Las mismas consultas con Spark SQL. Agrupamiento con MLlib. El grafo de parecido electoral con GraphFrames. Simulación de la noche electoral como flujo de mesas que llegan, para ver cuándo se estabiliza el resultado | Spark en Dataproc | Structured Streaming con las mesas en orden simulado | Banco de pruebas |
| Minería de Datos y Modelización Predictiva (obligatorio) | Depuración, regresión lineal y logística, series temporales, PCA, clustering, GIS: bloques D, E, F, G, H y J | Por ver | Inferencia ecológica, autocorrelación espacial | Núcleo |
| Machine Learning (obligatorio) | Bloque I: predicción del cambio de voto, explicabilidad, registro de experimentos | PyCaret, LIME, MLflow, H2O | Validación por bloques geográficos | Núcleo |
| Deep Learning y Agentes de IA (obligatorio) | Tres opciones, a decidir con la documentación: una red neuronal como comparación del modelo del bloque I con datos tabulares; un agente que responde preguntas sobre el estudio consultando su base de datos y enseñando la consulta que ha hecho; un agente que vigila la publicación de datos nuevos (Interior, CIS) y avisa | Keras, n8n | Aprendizaje por transferencia con ortofotos públicas de cada sección para predecir renta o voto. Es ambicioso y solo lo hago si el módulo lo facilita | Banco de pruebas, salvo que algún resultado merezca entrar |
| Text Mining | Temas y tono en los diarios de sesiones del Congreso, 2023–2026 | NLTK, spaCy, Gensim, Transformers | Comparar con la serie de problemas del CIS | Núcleo (bloque J, ampliación) |
| Redes Sociales y Big Data | Grafo de transferencias de voto. Red de parecido electoral entre territorios y sus comunidades | Por ver | Comparar comunidades de 2023 y 2026 | Núcleo (bloque J) |
| Visualización Avanzada | Mapas interactivos por sección, gráficos interactivos de la serie histórica, panel | Bokeh, Pygal, Dash, Plotly, Folium | Animación 1977–2026 | Núcleo (comunicación) |
| Productivizar un modelo | Ejecución de punta a punta con un comando, datos validados, modelo servido para consulta, panel desplegado | Por ver | Reejecución automática cuando salgan los datos definitivos | Núcleo (reproducibilidad) |
| Open Data | Publicar el conjunto de datos armonizado por sección con su ficha de documentación | Kaggle, APIs | Depósito con DOI | Núcleo (aportación de datos) |
| TFM | Si lo convierto: la memoria sale de `informe/` | Las del máster | | Por decidir |

Tres módulos son obligatorios para titular (Minería, Machine Learning y Deep Learning). Los dos primeros son núcleo del estudio. Si acabo usándolo como TFM, hay que hablar con coordinación de cómo encaja el tercero.

## 9. Entregas

Cada entrega se publica con una etiqueta de git y deja el README actualizado. Cada una tiene sentido sola, de modo que si el proyecto se para en cualquier punto, lo publicado está terminado. El orden puede cambiar según lleguen los módulos y los datos.

| Entrega | Contenido | Depende de | Hecho cuando |
|---|---|---|---|
| E0. Diseño y pre-registro | Repositorio, estructura, este plan, hipótesis con umbrales cerrados, plan de análisis, declaración de qué datos he visto ya | Nada | La etiqueta `v0-preregistro` está subida antes de abrir datos de 2026 por sección o microdatos de 2026 |
| E1. La foto del 29-N | Bloques A y B con datos nacionales y provinciales. Participación homogénea. Serie 1977–2026. Cuentas del electorado | Python, Git. Datos provisionales | Mi D'Hondt reproduce los escaños de tres elecciones. Los tests pasan. README con cuatro o cinco gráficos |
| E2. El mapa por secciones | Carga por mesa de 2019-N, 2023 y 2026. Armonización. Unión con INE. Bloque C y regresión base del D. Mapas | Estadística, SQL. Datos por mesa de 2026 | Controles de la sección 6.4 superados. Conjunto de datos armonizado guardado |
| E3. Las personas, primera parte | Bloque H, pasos 1 y 2, con el preelectoral de 2026 y los postelectorales de 2023 y 2019 | Estadística. Microdatos del CIS | Las mismas tablas replicadas en los tres estudios, con pesos |
| E4. Los flujos de voto | Bloque E completo y contrafactuales del bloque B | Minería. E2 y E3 | Validación 2019→2023 hecha. Tres matrices comparadas |
| E5. Las Españas electorales | Bloques F y G. Mapa interactivo | Minería, Visualización | Tipología estable y descrita |
| E6. Divisiones viejas y nuevas | Bloque I y paso 3 del H con el postelectoral de 2026 | Machine Learning. Postelectoral del CIS | H3, H4 y H8 contrastadas |
| E7. Agenda y redes | Bloque J | Text Mining, Redes, NoSQL | Series y grafo publicados |
| E8. Datos a escala | Histórico por mesa en la nube. Prácticas de Big Data y Spark | Big Data, Spark | Consultas reproducibles documentadas |
| E9. Informe, panel y datos abiertos | Informe académico, panel, conjunto de datos publicado, bloque K completo | Tableau, Productivizar, Open Data | Todo se regenera con un comando desde los datos originales |

La E0 corre prisa. El pre-registro solo vale si se hace antes de mirar los datos que contrastan las hipótesis. Tengo que declarar con exactitud lo que ya he visto: resultados provisionales nacionales y por partido, y cifras de encuestas publicadas en prensa. No he abierto datos por sección de 2026 ni microdatos de 2026.

La E1 conviene publicarla pronto, mientras el 29-N es actualidad.

Cada entrega termina con el bloque K aplicado a sus resultados principales, aunque sea en versión corta.

## 10. Repositorio

### 10.1 Estructura

```
estudio-29n/
├── README.md               pregunta, estado, hallazgos de cada entrega
├── README.en.md            resumen en inglés
├── CLAUDE.md               reglas de trabajo (sección 12 de este plan)
├── pyproject.toml          dependencias con versión exacta
├── docs/
│   ├── PLAN.md             este documento
│   ├── preregistro.md      hipótesis y plan de análisis cerrados
│   ├── decisiones.md       cada decisión metodológica y su motivo
│   ├── desviaciones.md     cambios respecto al pre-registro
│   ├── fuentes.md          de dónde sale cada dato, fecha de descarga, licencia
│   ├── mapa-de-aprendizaje.md
│   └── modulos/            una ficha por módulo del máster
├── material_master/        fuera de git
├── datos/
│   ├── originales/         descargas sin tocar, fuera de git si pesan
│   ├── intermedios/
│   └── procesados/         Parquet listos para analizar
├── src/estudio/
│   ├── descargar/          Interior, INE, CIS
│   ├── leer/               lector de ancho fijo, lector del CIS
│   ├── limpiar/            equivalencias, armonización de secciones
│   ├── validar/            controles de la sección 6.4
│   ├── indices/            Pedersen, número efectivo, Gallagher
│   ├── escanos/            D'Hondt y simulaciones
│   ├── modelos/            regresión, inferencia ecológica, aprendizaje automático
│   └── graficos/
├── notebooks/              uno por entrega, numerados, solo para explorar y enseñar
├── practicas/              banco de pruebas de cada módulo
├── sql/                    esquema y consultas
├── tests/
└── informe/
```

### 10.2 Convenciones

- Nombres de archivos, funciones y variables en castellano sin tildes ni ñ. Comentarios y textos en castellano con tildes.
- Código claro y comentado antes que abstracciones ingeniosas. Tengo que poder leerlo y explicarlo.
- La lógica va en `src/` con tests. Los notebooks llaman a esas funciones y no contienen lógica propia.
- Los datos originales no se modifican nunca. Cada descarga apunta en `docs/fuentes.md` la dirección, la fecha y un resumen del contenido.
- Todo número que aparezca en el README o en el informe lo genera un script. No se escribe a mano.
- Las rutas se escriben con `pathlib` y los archivos de texto en UTF-8, porque trabajo en Windows.
- Dependencias con versión exacta, comprobada en el registro de paquetes y publicada hace al menos dos semanas.

### 10.3 Lo que no entra en git

- `material_master/`: es de los profesores.
- Microdatos del CIS: se descargan con un script. Antes hay que leer sus condiciones de uso para saber si se pueden redistribuir.
- Ficheros originales grandes. Si pasan de lo que admite GitHub, script de descarga.
- Credenciales de cualquier servicio (la nube de Google en los módulos de Big Data). Nunca en el repositorio ni en un notebook.

### 10.4 Licencias y citas

Código con licencia abierta (por decidir, MIT como propuesta). Textos y gráficos con licencia Creative Commons de atribución. Cada fuente de datos se cita con su organismo, operación y fecha. Los estudios del CIS, con su número.

## 11. Rigor y límites

### 11.1 Objeciones a mi propio diseño

1. **Una elección no demuestra un realineamiento.** El concepto exige que el cambio dure. El estudio solo puede decir si 2026 cumple las condiciones necesarias.
2. **2023 puede ser una mala referencia.** Fue en julio, con circunstancias particulares de participación. Por eso el núcleo incluye 2019 y la serie histórica.
3. **La volatilidad neta parece moderada.** Mi intuición de partida («fenómeno muy volátil») puede no sostenerse en los datos agregados. H9 lo pone a prueba y H1 busca el movimiento debajo del saldo.
4. **La inferencia ecológica puede fallar.** Su supuesto de comportamiento homogéneo es fuerte. Por eso la valido con un periodo del que conozco la respuesta y la comparo con dos encuestas.
5. **Las encuestas también fallan.** El recuerdo de voto está sesgado, la intención no es el voto, y la prensa ha señalado desviaciones importantes de la estimación preelectoral del CIS respecto al resultado. Los microdatos sirven para estudiar diferencias entre grupos, con ese aviso.
6. **Edad y generación no se separan con tres elecciones.** Puedo describir cómo votan los jóvenes de 2026. No puedo afirmar que seguirán votando así.
7. **Las variables de vivienda son antiguas o gruesas.** La tenencia es de 2021. El precio del alquiler no mide el esfuerzo de cada hogar.
8. **Todo es observacional.** Ninguna técnica del plan permite afirmar causas. El informe no usa «provoca», «causa» ni «debido a» para relaciones estimadas.
9. **Las redes sociales casi no se pueden medir.** Es uno de los factores que yo creía importantes y probablemente quede fuera.
10. **El proyecto es grande para el tiempo que tengo.** Por eso cada entrega se sostiene sola y las ampliaciones están separadas de la base.

### 11.2 Reglas de redacción del informe

- El mismo vocabulario para todos los partidos. Sin adjetivos sobre ellos. Las familias de partidos se nombran con los términos de la literatura académica y se cita la fuente.
- Cada afirmación lleva al lado el dato, el intervalo y el nivel de análisis del que sale.
- Las frases sobre personas («los jóvenes votan...») solo se apoyan en datos individuales. Las frases sobre secciones se escriben como frases sobre secciones.
- Los resultados que contradicen mis hipótesis se presentan con el mismo detalle que los que las apoyan.
- El README declara que no tengo vinculación con ningún partido ni financiación.

### 11.3 Privacidad

Solo datos públicos y agregados, y microdatos anonimizados del CIS. No se intenta identificar a nadie. Las secciones muy pequeñas se tratan con cuidado en los mapas.

## 12. Cómo trabajo con Claude Code

Esta sección es la base del `CLAUDE.md` del repositorio.

### 12.1 Qué espero

Claude Code me ayuda a plantear cada parte y a escribir el código. Trabaja como guía: me propone los scripts y me pregunta qué quiero hacer y cómo lo quiero enfocar. Yo voy aprendiendo mientras lo construyo. Al terminar cada pieza tengo que ser capaz de explicarla.

### 12.2 Ciclo de trabajo para cada script

1. **Objetivo.** Una frase: qué entra, qué sale y a qué hipótesis o bloque sirve.
2. **Preguntas.** Claude Code me pregunta qué quiero conseguir, cómo lo haría yo y qué he visto en el máster que sirva. No escribe código antes de esto.
3. **Plan en castellano.** Los pasos del script escritos en frases, sin código. Lo corrijo o lo apruebo.
4. **Código por bloques pequeños.** Cada bloque con su explicación: qué hace cada línea, qué tipo de dato maneja y por qué se hace así. Donde yo pueda escribir el bloque, lo escribo yo y él lo revisa.
5. **Ejecución.** Lo ejecuto yo. Miramos juntos la salida y los errores.
6. **Comprobación de comprensión.** Explico con mis palabras qué hace el script, o hago un cambio pequeño sin ayuda. Si no puedo, se vuelve al paso 4.
7. **Test y commit.** Un test que compruebe el resultado contra algo conocido. Commit pequeño.

### 12.3 Cómo quiero las explicaciones

- Didácticas, paso a paso y técnicas. Las cosas como son, sin símiles ni analogías.
- Con un esquema cuando el concepto sea difícil de ver (flujo de datos, forma de una tabla antes y después).
- Con el nombre correcto de cada cosa y, la primera vez, su definición.
- Si un método es nuevo para mí, primero un ejemplo mínimo con diez filas inventadas y después los datos reales.

### 12.4 Relación con el máster

- Antes de diseñar una pieza, Claude Code lee `material_master/` y la ficha del módulo que corresponda.
- Primero las herramientas y el enfoque del profesor. Las propuestas adicionales se marcan como ampliación y se justifican.
- No me adelanta contenido de un módulo que todavía no he empezado, salvo que yo lo pida.
- Las tareas evaluables del máster no se hacen en este repositorio.

### 12.5 Reglas que no se negocian

- No se cambia una hipótesis, un umbral o una decisión de tratamiento después de ver los datos sin apuntarlo en `docs/desviaciones.md`.
- No se elimina ni se esconde un resultado porque contradiga lo esperado.
- No se afirma nada que no salga de un script del repositorio.
- No se quitan ni se relajan tests para que pasen.
- No se inventan datos ni referencias. Cada referencia bibliográfica se comprueba (autor, año, título, DOI) antes de entrar en el informe. Las de este plan están citadas de memoria.
- Lo que no se haya podido comprobar se dice así.
- Neutralidad en todos los textos (sección 11.2).
- Ninguna credencial en el repositorio. Si aparece una clave en un archivo o en la conversación, no se usa ni se repite.
- Nada de mi trabajo ni de terceros en este repositorio. Es público.

### 12.6 Git

- Una rama por pieza de trabajo, salida de `main`. Commits pequeños, en español y en imperativo.
- Antes de subir una rama y abrir un pull request, Claude Code me enseña el resumen y espera mi sí.
- No se fusiona sin que yo lo diga. No se fuerza nunca un push.
- Cada entrega se cierra con una etiqueta de versión.

### 12.7 Lo que Claude Code debe evitar

- Escribir un script entero sin haberme preguntado.
- Usar una librería o una técnica que yo no sepa explicar sin haberla explicado antes.
- Dar por bueno un resultado sin haberlo comparado con una cifra oficial o con un caso conocido.
- Ampliar el alcance por su cuenta. Las ideas nuevas se apuntan en `docs/ideas.md` y las decido yo.
- Adularme. Si un planteamiento mío es flojo, quiero que lo diga y que explique por qué.

## 13. Primeros pasos

**Sesión 1. Arranque.**
- Responder a las preguntas de la sección 14.
- Crear el repositorio, la estructura de carpetas, el entorno y el `CLAUDE.md`.
- Guardar este plan en `docs/PLAN.md`.

**Sesión 2. Pre-registro.**
- Cerrar los umbrales de las nueve hipótesis.
- Escribir `docs/preregistro.md` con la declaración de datos vistos.
- Subir la etiqueta `v0-preregistro`.

**Sesión 3. Primer script: descargar y leer 2023.**
- Descargar el zip de mesas de las generales de julio de 2023 del área de descargas de Interior.
- Leer el documento de diseño de registro que viene dentro.
- Escribir el lector de ancho fijo para los ficheros de mesas, empezando por la provincia de Madrid.
- Comprobar que la suma de mis mesas coincide con el total oficial.

**Sesión 4. Ley D'Hondt.**
- Escribir la función de reparto y sus tests.
- Reproducir los 350 escaños de 2023.

**Sesión 5. Índices.**
- Participación sobre CER, Pedersen, número efectivo de partidos y Gallagher para 2019 y 2023.
- Comparar con valores publicados.

**Sesión 6. Entrada de 2026.**
- Cargar los datos provisionales o definitivos de 2026, según lo que haya.
- Primeros gráficos y README de la E1.

## 14. Decisiones abiertas

Preguntas que Claude Code me tiene que hacer antes de empezar:

1. ¿Qué entorno uso: `uv` (lo tengo en otro proyecto) o lo que marque el máster? ¿Qué versión de Python tengo instalada? ¿PyCharm o VS Code?
2. ¿Nombre del repositorio? ¿Público desde la E0 (el pre-registro con fecha pública vale más) o privado hasta la E1?
3. ¿Comparo también con abril de 2019 y con 2016, o solo con noviembre de 2019?
4. Para la inferencia ecológica, ¿acepto un script corto en R, uso solo Python con `PyEI`, o intento programar yo el método de programación lineal en Python y validarlo contra el paquete de R?
5. ¿Unidad mínima de trabajo: sección o mesa?
6. ¿Formato del informe final: Markdown, Quarto o el que pida el máster para un TFM?
7. ¿Firmo el repositorio con mi nombre completo y lo enlazo desde LinkedIn desde la primera entrega?
8. ¿Qué documentación de los módulos ya vistos (Python, Git) copio en `material_master/` para que las primeras piezas sigan las convenciones de los profesores?

## 15. Glosario

Términos marcados como (nuevo) y algunos más, con su definición.

- **CER y CERA.** Censo de electores residentes en España y censo de electores residentes ausentes (en el extranjero).
- **Sección censal.** Unidad territorial más pequeña del censo. Suele tener entre 1.000 y 2.500 habitantes. Una sección tiene una o varias mesas electorales.
- **Volatilidad de Pedersen.** Mitad de la suma de los valores absolutos de los cambios de porcentaje de todos los partidos entre dos elecciones. Va de 0 a 100. Mide el cambio neto.
- **Número efectivo de partidos (Laakso y Taagepera).** Uno dividido entre la suma de los cuadrados de las proporciones de voto. Indica cuántos partidos de igual tamaño darían la misma fragmentación.
- **Índice de Gallagher.** Raíz cuadrada de la mitad de la suma de los cuadrados de las diferencias entre porcentaje de votos y porcentaje de escaños. Mide la desproporcionalidad.
- **Ley D'Hondt.** Reparto de escaños que divide los votos de cada candidatura entre 1, 2, 3... y asigna los escaños a los cocientes más altos. En el Congreso se aplica por provincia y con una barrera del 3 % de los votos válidos.
- **Falacia ecológica.** Error de atribuir a las personas una relación observada entre territorios (Robinson, 1950).
- **Inferencia ecológica.** Conjunto de métodos que estiman comportamientos de grupos de personas a partir de datos agregados por territorio, con supuestos explícitos.
- **Regresión de Goodman.** Método de inferencia ecológica más simple: una regresión lineal de los resultados de una elección sobre los de la anterior, por unidades. Puede dar proporciones imposibles (menores que 0 o mayores que 1).
- **Hipótesis de homogeneidad.** Supuesto de que los votantes de una opción se reparten igual en todas las unidades territoriales.
- **Programación lineal.** Técnica que busca los valores que minimizan una función lineal respetando unas restricciones lineales. Aquí, las proporciones de trasvase que menos error dejan, obligadas a estar entre 0 y 1 y a sumar 1.
- **Datos composicionales.** Datos que son partes de un total y suman una constante, como los porcentajes de voto. Si una parte sube, otra tiene que bajar, y eso altera las correlaciones.
- **Autocorrelación espacial.** Grado en que el valor de una unidad se parece al de sus vecinas. La I de Moran la mide para todo el mapa. LISA la mide alrededor de cada unidad.
- **Problema de la unidad espacial modificable.** Los resultados de un análisis territorial cambian según el tamaño y la forma de las unidades elegidas (Openshaw, 1984).
- **Modelo multinivel.** Regresión que tiene en cuenta que las observaciones están agrupadas (secciones en municipios, personas en provincias) y permite que parte del efecto varíe entre grupos.
- **Errores estándar agrupados.** Corrección de la incertidumbre de una regresión cuando las observaciones de un mismo grupo no son independientes.
- **Regresión logística.** Regresión para una variable de dos categorías (votó o no). La multinomial es su versión para más de dos categorías.
- **Efecto marginal.** Cambio en la probabilidad prevista cuando una variable cambia y las demás se mantienen.
- **V de Cramer.** Medida de asociación entre dos variables categóricas, de 0 a 1, derivada del chi-cuadrado. Ya la he usado.
- **Calibración o raking.** Ajuste de los pesos de una encuesta para que sus totales coincidan con cifras conocidas de la población.
- **Edad, periodo y cohorte.** Tres explicaciones de por qué un grupo vota distinto: por la edad que tiene, por el momento en que se le pregunta o por la generación a la que pertenece. Con pocas mediciones no se pueden separar.
- **Análisis de componentes principales.** Técnica que resume muchas variables correlacionadas en unas pocas combinaciones que conservan la mayor parte de la variación.
- **Clustering.** Técnicas que agrupan observaciones parecidas sin una etiqueta previa.
- **Validación cruzada por bloques geográficos.** Forma de evaluar un modelo dejando fuera territorios enteros, para que los datos de prueba no sean vecinos de los de entrenamiento.
- **Explicabilidad (LIME, SHAP).** Métodos que estiman cuánto contribuye cada variable a la predicción de un modelo.
- **Pre-registro.** Publicar con fecha las hipótesis y el plan de análisis antes de ver los datos.
- **Curva de especificación.** Presentación del resultado de un análisis bajo todas las combinaciones razonables de decisiones metodológicas.
- **Esquema en estrella.** Diseño de base de datos con una tabla central de medidas (hechos) rodeada de tablas que las describen (dimensiones).
- **Contrafactual.** Resultado simulado de lo que habría pasado si hubiera cambiado una condición y el resto no.

## 16. Referencias y fuentes

### 16.1 Bibliografía

Citada de memoria. Hay que comprobar cada referencia antes de usarla en el informe.

- Adler, D. y Ansell, B. (2020). Housing and populism. *West European Politics*.
- Aitchison, J. (1986). *The Statistical Analysis of Compositional Data*.
- Andersen, K. (1979). *The Creation of a Democratic Majority, 1928–1936*.
- Anduiza, E., Gallego, A. y Muñoz, J. (2013). Turning a blind eye: Experimental evidence of partisan bias in attitudes toward corruption. *Comparative Political Studies*.
- Ansell, B. (2014). The political economy of ownership: Housing markets and the welfare state. *American Political Science Review*.
- Anselin, L. (1995). Local indicators of spatial association (LISA). *Geographical Analysis*.
- Bartolini, S. y Mair, P. (1990). *Identity, Competition and Electoral Availability*.
- Burnham, W. D. (1970). *Critical Elections and the Mainsprings of American Politics*.
- Dalton, R., Flanagan, S. y Beck, P. (1984). *Electoral Change in Advanced Industrial Democracies: Realignment or Dealignment?*
- De Vries, C. y Hobolt, S. (2020). *Political Entrepreneurs: The Rise of Challenger Parties in Europe*.
- Erikson, R. y Tedin, K. (1981). The 1928–1936 partisan realignment: The case for the conversion hypothesis. *American Political Science Review*.
- Franklin, M. (2004). *Voter Turnout and the Dynamics of Electoral Competition in Established Democracies since 1945*.
- Gallagher, M. (1991). Proportionality, disproportionality and electoral systems. *Electoral Studies*.
- Goodman, L. (1953). Ecological regressions and behavior of individuals. *American Sociological Review*.
- Hirschman, A. (1970). *Exit, Voice, and Loyalty*.
- Hobolt, S. y Tilley, J. (2016). Fleeing the centre: The rise of challenger parties in the aftermath of the euro crisis. *West European Politics*.
- Hooghe, L. y Marks, G. (2018). Cleavage theory meets Europe's crises: Lipset, Rokkan, and the transnational cleavage. *Journal of European Public Policy*.
- Inglehart, R. y Norris, P. (2000). The developmental theory of the gender gap. *International Political Science Review*.
- Key, V. O. (1955). A theory of critical elections. *Journal of Politics*.
- King, G. (1997). *A Solution to the Ecological Inference Problem*.
- Kriesi, H. et al. (2008). *West European Politics in the Age of Globalization*.
- Laakso, M. y Taagepera, R. (1979). «Effective» number of parties. *Comparative Political Studies*.
- Lipset, S. M. y Rokkan, S. (1967). *Party Systems and Voter Alignments*.
- Mannheim, K. (1928). El problema de las generaciones.
- Openshaw, S. (1984). *The Modifiable Areal Unit Problem*.
- Orriols, L. y Cordero, G. (2016). The breakdown of the Spanish two-party system. *South European Society and Politics*.
- Pavía, J. M. y Romero, R. (2024). Improving estimates accuracy of voter transitions. Two new algorithms for ecological inference based on linear programming. *Sociological Methods & Research*. DOI 10.1177/00491241221092725.
- Pedersen, M. (1979). The dynamics of European party systems: Changing patterns of electoral volatility. *European Journal of Political Research*.
- Rama, J., Zanotti, L., Turnbull-Dugarte, S. y Santana, A. (2021). *VOX: The Rise of the Spanish Populist Radical Right*.
- Robinson, W. S. (1950). Ecological correlations and the behavior of individuals. *American Sociological Review*.
- Rodríguez-Pose, A. (2018). The revenge of the places that don't matter (and what to do about it). *Cambridge Journal of Regions, Economy and Society*.
- Rosen, O., Jiang, W., King, G. y Tanner, M. (2001). Bayesian and frequentist inference for ecological inference: The R×C case. *Statistica Neerlandica*.
- Simonsohn, U., Simmons, J. y Nelson, L. (2020). Specification curve analysis. *Nature Human Behaviour*.
- Turnbull-Dugarte, S. (2019). Explaining the end of Spanish exceptionalism and electoral support for Vox. *Research & Politics*.

### 16.2 Fuentes consultadas para este plan (30/11/2026)

- Resultados provisionales: https://www.politicaelectoral.com/es/espana/generales-2026/nacional
- Censo electoral del 29-N: https://www.moncloa.com/2026/10/22/elecciones-generales-29n-guia-censo-calendario-3453357
- Participación de 2023 sin CERA (70,40 %): https://maldita.es/malditobulo/20230728/bulo-participacion-elecciones-generales-2023/
- Comparación de participación en prensa: https://diariosocialista.net/2026/11/30/la-participacion-se-dispara-al-79-5-en-el-29n-la-mas-alta-desde-1982-y-casi-13-puntos-por-encima-de-2023/
- CIS, estudio 3584, microdatos: https://www.cis.es/es/w/avance-de-resultados-del-estudio-3584-preelectoral-elecciones-generales-2026-.-fichero-de-microdatos
- Ficha del estudio 3584 en prensa: https://theobjective.com/espana/2026-10-14/cis-macroencuesta-45000-entrevistas-elecciones-29n/
- CIS, estudio 3420, postelectoral de 2023: https://www.cis.es/en/surveys/barometro-de-septiembre-2023.-postelectoral-elecciones-generales-2023
- Voto joven según el CIS: https://www.democrata.es/elecciones-generales-espana/29n-voto-joven-cis/ y https://mapaelectoral.es/actualidad/mujeres-jovenes-voto-29n/
- Área de descargas de Interior: https://infoelectoral.interior.gob.es/es/elecciones-celebradas/area-de-descargas/
- Paquete `infoelectoral` de R: https://ropenspain.r-universe.dev/infoelectoral/doc/manual.html
- Atlas de renta del INE, edición 2024: https://ine.es/dyngs/Prensa/ADRH2024.htm
- Censo anual de población del INE: https://ine.es/dyngs/Prensa/CensoVar2025.htm
- Paquete `lphom`: https://cloud.r-project.org/web/packages/lphom/index.html
- Paquete `PyEI`: https://pypi.org/project/pyei
