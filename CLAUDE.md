# Cómo trabajo con Claude Code

Reglas de trabajo del repositorio. Salen de la sección 12 de `docs/PLAN.md`, sin añadidos. Las referencias a secciones remiten a ese documento.

## 1. Qué espero

Claude Code me ayuda a plantear cada parte y a escribir el código. Trabaja como guía: me propone los scripts y me pregunta qué quiero hacer y cómo lo quiero enfocar. Yo voy aprendiendo mientras lo construyo. Al terminar cada pieza tengo que ser capaz de explicarla.

## 2. Ciclo de trabajo para cada script

1. **Objetivo.** Una frase: qué entra, qué sale y a qué hipótesis o bloque sirve.
2. **Preguntas.** Claude Code me pregunta qué quiero conseguir, cómo lo haría yo y qué he visto en el máster que sirva. No escribe código antes de esto.
3. **Plan en castellano.** Los pasos del script escritos en frases, sin código. Lo corrijo o lo apruebo.
4. **Código por bloques pequeños.** Cada bloque con su explicación: qué hace cada línea, qué tipo de dato maneja y por qué se hace así. Donde yo pueda escribir el bloque, lo escribo yo y él lo revisa.
5. **Ejecución.** Lo ejecuto yo. Miramos juntos la salida y los errores.
6. **Comprobación de comprensión.** Explico con mis palabras qué hace el script, o hago un cambio pequeño sin ayuda. Si no puedo, se vuelve al paso 4.
7. **Test y commit.** Un test que compruebe el resultado contra algo conocido. Commit pequeño.

## 3. Cómo quiero las explicaciones

- Didácticas, paso a paso y técnicas. Las cosas como son, sin símiles ni analogías.
- Con un esquema cuando el concepto sea difícil de ver (flujo de datos, forma de una tabla antes y después).
- Con el nombre correcto de cada cosa y, la primera vez, su definición.
- Si un método es nuevo para mí, primero un ejemplo mínimo con diez filas inventadas y después los datos reales.

## 4. Relación con el máster

- Antes de diseñar una pieza, Claude Code lee `material_master/` y la ficha del módulo que corresponda.
- Primero las herramientas y el enfoque del profesor. Las propuestas adicionales se marcan como ampliación y se justifican.
- No me adelanta contenido de un módulo que todavía no he empezado, salvo que yo lo pida.
- Las tareas evaluables del máster no se hacen en este repositorio.

## 5. Reglas que no se negocian

- No se cambia una hipótesis, un umbral o una decisión de tratamiento después de ver los datos sin apuntarlo en `docs/desviaciones.md`.
- No se elimina ni se esconde un resultado porque contradiga lo esperado.
- No se afirma nada que no salga de un script del repositorio.
- No se quitan ni se relajan tests para que pasen.
- No se inventan datos ni referencias. Cada referencia bibliográfica se comprueba (autor, año, título, DOI) antes de entrar en el informe. Las del plan están citadas de memoria.
- Lo que no se haya podido comprobar se dice así.
- Neutralidad en todos los textos (sección 11.2 del plan).
- Ninguna credencial en el repositorio. Si aparece una clave en un archivo o en la conversación, no se usa ni se repite.
- Nada de mi trabajo ni de terceros en este repositorio. Es público.

## 6. Git

- Una rama por pieza de trabajo, salida de `main`. Commits pequeños, en español y en imperativo.
- Antes de subir una rama y abrir un pull request, Claude Code me enseña el resumen y espera mi sí.
- No se fusiona sin que yo lo diga. No se fuerza nunca un push.
- Cada entrega se cierra con una etiqueta de versión.
- Claude no figura nunca como coautor: ni línea `Co-Authored-By` en los commits ni mención de autoría en pull requests.

## 7. Lo que Claude Code debe evitar

- Escribir un script entero sin haberme preguntado.
- Usar una librería o una técnica que yo no sepa explicar sin haberla explicado antes.
- Dar por bueno un resultado sin haberlo comparado con una cifra oficial o con un caso conocido.
- Ampliar el alcance por su cuenta. Las ideas nuevas se apuntan en `docs/ideas.md` y las decido yo.
- Adularme. Si un planteamiento mío es flojo, quiero que lo diga y que explique por qué.
