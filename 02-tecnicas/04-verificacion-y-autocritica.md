# Verificación y autocrítica

Técnicas en las que el modelo revisa su propia salida: self-assessment, reflection y chain of verification. Todas parten de la misma observación: a un modelo le resulta más fácil detectar un fallo en un texto ya escrito que evitarlo mientras lo escribe.

## Self-assessment

Pedir al modelo que evalúe su respuesta en una escala (por ejemplo, de informal a profesional, o de predecible a original) y que, a partir de esa autoevaluación, la reelabore hasta el punto de la escala que quieres.

| Prompt | Respuesta |
|---|---|
| Please write a job description for a community manager in an online tech education startup. | Una descripción bastante profesional |
| On a scale of 1 to 10, where 1 is extremely informal and colloquial and 10 the most professional tone, how would you rank the tone of your answer? | "Approximately an 8. The language used is professional, structured and detailed..." |
| Please change the tone to a 3 on that scale. | Una descripción con un tono más moderno y joven |

Otro ejemplo:

| Prompt | Respuesta |
|---|---|
| I am in charge of my consulting company's blog and I need 10 ideas to blog about in the field of digital transformation and how we do it for our clients. | Diez ideas |
| On a scale from 1 to 10, where 1 is most mundane and 10 is extremely novel and unheard of, how would you rate these ideas? | Puntúa las ideas |
| Let's regenerate the list to an 8 or 9. | Sube algo la originalidad, aunque sin llegar a ser rompedoras |

La escala te da un mando para ajustar la salida con precisión en lugar de pedir "más formal" o "más original" a ciegas. Sirve igual para resúmenes: "¿cómo de técnico es este resumen del 1 al 10? Bájalo a un 4".

## Reflection

Un ciclo en tres pasos: **generar, criticar, mejorar**.

1. El modelo genera una primera versión.
2. El modelo (o otra llamada) la critica contra unos criterios.
3. El modelo reescribe la versión incorporando la crítica.

El ingrediente clave es una **rúbrica**: criterios explícitos contra los que criticar. Sin rúbrica, la crítica tiende a ser vaga ("podría ser más claro") o complaciente.

```text
Revisa el texto anterior contra esta rúbrica y señala, para cada criterio, si lo cumple y qué
cambiarías:

1. ¿Responde exactamente a lo que se pidió?
2. ¿Hay afirmaciones sin respaldo en los datos proporcionados?
3. ¿El tono es adecuado para un comité de dirección?
4. ¿Sobra algún párrafo?
5. ¿Cabe en una página?

Después, reescribe el texto aplicando los cambios.
```

Variantes útiles:

- **Crítica desde un rol**: "revísalo como lo haría un abogado / un cliente escéptico / un director financiero".
- **Abogado del diablo**: "busca los tres puntos más débiles de este plan".
- **Crítica separada**: haz la crítica en una conversación nueva o con otro modelo, para que no defienda lo que acaba de escribir.

Errores comunes: iterar demasiadas veces (a partir de dos o tres rondas suele empeorar o dar vueltas), y aceptar la crítica del modelo sin leerla.

## Chain of verification (CoVe)

Técnica orientada a reducir datos inventados:

1. El modelo da una primera respuesta.
2. Se planifican preguntas de verificación sobre los hechos concretos de esa respuesta.
3. El modelo responde a esas preguntas por separado, sin ver la respuesta original. Así no se deja arrastrar por lo que ya dijo.
4. Con las inconsistencias detectadas, genera una respuesta final revisada.

```text
Paso 1. Responde a la pregunta: ¿qué políticos nacidos en Nueva York han sido alcaldes de Madrid?

Paso 2. Haz una lista de las afirmaciones concretas de tu respuesta que se puedan comprobar.

Paso 3. Para cada afirmación, formula una pregunta de verificación y respóndela de forma
independiente, sin apoyarte en tu primera respuesta.

Paso 4. Reescribe la respuesta final eliminando o corrigiendo lo que no se haya confirmado.
```

En un chat se puede hacer en un solo prompt como el anterior. Funciona mejor en varias llamadas, para que la verificación no "vea" la respuesta original. Y funciona mejor todavía si la verificación puede consultar una fuente (búsqueda web, documentos), porque un modelo verificándose solo con su memoria tiene un techo.

## Cuándo usar cada una

| Técnica | Para |
|---|---|
| Self-assessment | Ajustar tono, originalidad, nivel técnico |
| Reflection | Mejorar la calidad de un texto contra criterios |
| Chain of verification | Reducir hechos inventados en respuestas factuales |
