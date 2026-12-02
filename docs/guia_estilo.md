# Guía de estilo del informe

Reglas de formato, estructura y estilo del trabajo final. Decididas el 02/12/2026 por delegación de Santos («Decídelo tú todo como creas mejor»), solo para formato, estructura y estilo: no cambian el pre-registro, las hipótesis, los umbrales ni los métodos (`docs/decisiones.md`, entrada del 02/12/2026). Se basan en las convenciones académicas de un trabajo de Sociología (APA 7) adaptadas a un estudio pre-registrado y reproducible.

## 1. Estructura del informe

1. **Portada:** título, subtítulo, máster, curso, autor, tutor o tutora si lo hay, y fecha y etiqueta de versión del repositorio.
2. **Resumen** (250 palabras como máximo) con 5 o 6 palabras clave, y **Abstract** con *Keywords*.
3. **Índice general**, **índice de tablas** e **índice de gráficos**.
4. **1. Introducción:** justificación, objetivos numerados, pregunta de investigación y una **tabla con las diez hipótesis**: número, enunciado corto y fuente de datos.
5. **2. Marco teórico:**
   - elección crítica (Key, Burnham);
   - realineamiento y desalineamiento (Dalton et al.);
   - volatilidad e institucionalización del sistema de partidos (Pedersen; Bartolini y Mair; Chiaramonte y Emanuele);
   - cleavages (Lipset y Rokkan; Emanuele y coautores);
   - estudios sobre España.
   Todas las referencias se comprueban antes de entrar.
6. **3. Datos y método:**
   - diseño;
   - **tabla de fuentes** (fuente, periodo, unidad, n o número de unidades, condiciones de uso);
   - el pre-registro (fecha y enlace);
   - decisiones y desviaciones (resumen, con remisión a `docs/decisiones.md` y `docs/desviaciones.md`);
   - técnicas, con su **criterio de interpretación** escrito antes (por ejemplo, los tramos de la V de Cramer);
   - limitaciones de los datos.
7. **4. El 29-N en cifras:** capítulo descriptivo con participación, resultados, escaños, volatilidad y fragmentación, comparados con 2019 y 2023.
8. **5. Resultados**, un apartado por hipótesis, siempre con la misma ficha:
   1. enunciado;
   2. regla pre-registrada (apoya / refuta / no concluyente);
   3. datos y nivel de análisis (individuo, sección, provincia o nación);
   4. resultado: cifra con su intervalo al 95 %, en tabla o gráfico;
   5. **veredicto** en negrita;
   6. sensibilidad.
   Los resultados que refutan se presentan con el mismo detalle que los que apoyan.
9. **6. Análisis exploratorios**, separados y con la advertencia de que no estaban pre-registrados.
10. **7. Discusión:** qué dicen los veredictos sobre la pregunta (¿elección crítica? ¿realineamiento o desalineamiento?), su relación con la literatura y la triangulación entre fuentes (plan, sección 5).
11. **8. Conclusiones**, y **limitaciones y futuras líneas**, con viñetas para las líneas futuras.
12. **Bibliografía** en APA 7.
13. **Anexos:** tablas completas, matrices de trasvases, tabla de equivalencias de candidaturas, y un **anexo de reproducibilidad** con la versión del repositorio y qué script genera cada tabla y cada gráfico.

## 2. Estilo

- **Lengua:** castellano, en forma impersonal («se ha calculado», «se observa»).
- **Citas y bibliografía:** APA 7. Bibliografía por orden alfabético con sangría francesa y DOI cuando exista. Las fuentes de datos institucionales (Interior, INE, CIS, BOE) van en un apartado propio, «Fuentes de datos», después de la bibliografía.
- **Tablas y gráficos:** se sigue APA 7, .
  - **Encima:** «Tabla N» o «Gráfico N», con el título en la línea siguiente.
  - **Debajo:** «Fuente: elaboración propia a partir de [fuente oficial, año]», y una nota si hace falta.
  - Numeración independiente para tablas y para gráficos, y el texto remite a cada uno por su número.
- **Números:**
  - coma decimal y punto de millar (24.487.414);
  - porcentajes y puntos con **un decimal** (33,1 %; +12,3 puntos);
  - índices (Pedersen, Gallagher, número efectivo) con **dos decimales**;
  - V de Cramer, proporciones de 0 a 1 y coeficientes con **tres decimales**;
  - los intervalos, con los mismos decimales que la estimación: «0,214 [0,187; 0,241]».
- **Estadísticos en el texto:**
  - estimación e intervalo al 95 % primero;
  - el p-valor solo donde haya un contraste, con el formato «p < 0,001» o «p = 0,032»;
  - después, una frase que lea la magnitud con el criterio fijado en el método.
- **Neutralidad (plan, 11.2):**
  - mismo vocabulario para todos los partidos y ningún adjetivo sobre ellos;
  - palabras que no se usan: «hundimiento», «auge», «castigo», «crisis», «desintegración», «fractura»; en su lugar, «aumenta / disminuye X puntos», «pasa de A a B»;
  - nada de «provoca», «causa» o «debido a» en relaciones estimadas: se usa «se asocia a» o «coincide con»;
  - las frases sobre personas solo se apoyan en datos individuales.
- **Cada cifra del texto sale de un script**, y el anexo de reproducibilidad dice cuál.

## 3. Lo que queda abierto

- **Formato de salida** (Markdown, Quarto o la plantilla del máster): sigue sin decidir (`docs/decisiones.md`, decisión 6) porque depende de si el trabajo se convierte en TFM. Esta guía vale para cualquiera de los tres.
- **Extensión:** objetivo provisional de 12.000 a 15.000 palabras sin anexos. Hay que comprobarlo con la normativa de TFM del máster cuando se decida; no se ha comprobado.

