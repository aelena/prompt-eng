# Batch prompting y chaining

Dos formas opuestas de organizar el trabajo: meter muchas tareas en un prompt o repartir una tarea en muchos prompts.

## Batch prompting

Pasarle al modelo una lista de tareas o preguntas de una vez para que genere una respuesta para cada elemento.

```text
For each of the following create a short attractive product description:

- blue cotton t-shirt with a graphic print.
- pair of black leather boots with zippers.
- silver metal necklace with a pendant.
- wooden coffee table with a glass top.
- pink floral dress with ruffles.

Constraints: Make sure that the description is short and consists of a maximum of 50 words.
```

| A favor | En contra |
|---|---|
| Más rápido | Menos control sobre cada elemento |
| Facilita comparar salidas | Las respuestas tienden a parecerse entre sí |
| Más barato por elemento | Con listas largas, la calidad cae hacia el final |

Ahora añade audiencia, estilo y objetivo, y compara:

```text
For each of the following create a short attractive product description using cool and modern
language that appeals to well-off young urbanites:

- blue cotton t-shirt with a graphic print.
- pair of black leather boots with zippers.
- silver metal necklace with a pendant.
- wooden coffee table with a glass top.
- pink floral dress with ruffles.

Constraints: Make sure that the description is short, prompts the reader to action and consists
of a maximum of 50 words.
```

## Chaining o refinamiento

Dividir una tarea grande en varios prompts encadenados, donde cada uno trabaja sobre la salida del anterior. Así el modelo se centra en una sola cosa cada vez.

Este prompt lo pide todo de golpe:

```text
Create a marketing plan for a new brand of all-natural, vegan skincare products. In your plan,
include a detailed analysis of the target market, a competitive analysis of similar products, a
unique selling proposition (USP) for the brand, a list of marketing channels and tactics to be
used, a breakdown of a budget and timeline for the plan, and any additional considerations or
recommendations. Also, be sure to research and cite relevant industry statistics and trends to
support your plan, and use a professional and persuasive tone throughout. [...] Once the plan is
done, outline a few key people in an organization who will need to sign off on the plan and list
out each of their potential hesitations and concerns. For each concern, list at least 2 ways to
address them. Keep the plan to less than 500 words if possible.
```

Encadenado quedaría así:

1. Analiza el mercado objetivo de una marca nueva de cosmética vegana y natural.
2. Con ese análisis, haz un análisis competitivo de productos similares.
3. A partir de los dos anteriores, propón una propuesta de valor única.
4. Propón canales y tácticas de marketing coherentes con esa propuesta.
5. Desglosa presupuesto y calendario.
6. Identifica a las personas que tendrán que aprobar el plan, sus posibles objeciones y dos formas de responder a cada una.

Entre paso y paso, **revisa la salida** antes de seguir. Si un paso sale mal, lo corriges ahí y no arrastras el error.

## Por qué funciona el chaining

- Cada prompt es más simple, así que el modelo se equivoca menos.
- Puedes inspeccionar y corregir cada paso.
- Puedes usar un modelo o una configuración distinta en cada paso (barato para clasificar, potente para redactar).
- Es la base de casi cualquier flujo automatizado con LLM: clasificar, luego extraer, luego redactar, luego revisar.

## Formas de encadenar

No todas las cadenas son una línea recta. Hay cuatro formas básicas, y casi cualquier flujo es una combinación de ellas.

### Secuencial

Cada paso usa la salida del anterior, como una carrera de relevos.

```mermaid
flowchart LR
    A[Extraer] --> B[Transformar] --> C[Generar]
```

Es la más común y la más fácil de depurar. El ejemplo del plan de marketing de arriba es secuencial.

### En paralelo y después unir

Varios análisis independientes sobre la misma entrada, y un paso final que los combina.

```mermaid
flowchart LR
    E[Reseña] --> S[Sentimiento]
    E --> F[Aspectos mencionados]
    E --> P[Perfil del cliente]
    S --> U[Informe unificado]
    F --> U
    P --> U
```

Cada rama es un prompt sencillo y enfocado, y las ramas no se contaminan entre sí. Es más rápida que la secuencial si se ejecuta con código, porque las ramas pueden ir a la vez.

### Condicional

Un primer paso clasifica la entrada y, según el resultado, se sigue un camino u otro.

```mermaid
flowchart LR
    M[Mensaje del cliente] --> C{Clasificar}
    C -->|queja| Q[Analizar problema y gravedad] --> R1[Respuesta con solución]
    C -->|pregunta| P[Buscar en la base de conocimiento] --> R2[Respuesta informativa]
    C -->|otro| H[Pasar a una persona]
```

Permite que cada tipo de entrada tenga un prompt especializado en lugar de un prompt gigante que intente cubrir todos los casos. El clasificador puede ser un modelo pequeño y barato.

### Iterativa

Generar, evaluar contra unos criterios y mejorar, en bucle, hasta alcanzar un umbral o un número máximo de vueltas.

```mermaid
flowchart LR
    G[Generar] --> V[Evaluar con rúbrica]
    V -->|por debajo del umbral| M[Mejorar] --> V
    V -->|umbral alcanzado o 3 vueltas| F[Fin]
```

Es la versión encadenada de [reflection](04-verificacion-y-autocritica.md). Tres advertencias:

- **Pon siempre un límite** de vueltas. La mayor parte de la mejora ocurre en las dos primeras; después el texto da vueltas o empeora.
- **Un modelo que se evalúa a sí mismo tiende a ponerse buena nota.** La evaluación funciona mejor con una rúbrica concreta, en una llamada separada o con otro modelo.
- **La puntuación es una señal, no una verdad.** Que el evaluador pase de un 5 a un 8 no garantiza que el texto sea mejor para tu lector. Revisa el resultado final.

## Recetas habituales

| Receta | Pasos | Para |
|---|---|---|
| **Extraer, transformar, generar** | Sacar los datos en bruto, reorganizarlos para un público, redactar | Resúmenes, informes, reutilizar contenido para otro formato o público |
| **Analizar, planificar, ejecutar** | Entender la situación, proponer un plan, ejecutar un paso del plan | Cambios en código, planificación de proyectos, resolución de problemas |
| **Generar, criticar, mejorar** | Primera versión, crítica con criterios, reescritura centrada en lo peor valorado | Textos comerciales, correos, presentaciones |

En "analizar, planificar, ejecutar", detente después del plan y revísalo antes de ejecutar. Es el punto en que un error es más barato de corregir.

## Comprobar entre pasos

Si un paso produce algo malo, todos los siguientes trabajan sobre ello y el error se amplifica. Por eso, en cadenas automatizadas:

- **Valida las salidas intermedias**, sobre todo las estructuradas: que el JSON se pueda leer, que estén los campos obligatorios, que los valores tengan sentido.
- **Reintenta con el error.** Si la validación falla, vuelve a llamar al mismo paso diciéndole qué falló ("el campo `edad` debe ser un número; has devuelto un texto"). Suele bastar con un reintento.
- **Ten un plan B.** Si el paso complejo falla repetidamente, cae a una versión más simple (una extracción básica en lugar del análisis completo) y marca el resultado como parcial.
- **Guarda las salidas intermedias.** Cuando el resultado final sale mal, es la única forma de saber en qué paso se torció.

En un chat, la comprobación entre pasos eres tú: lee cada salida antes de pedir el siguiente paso.

## Velocidad, coste y fiabilidad

| Para ganar... | Haz esto |
|---|---|
| Velocidad | Ejecuta en paralelo los pasos independientes; usa modelos pequeños en los pasos simples |
| Coste | Modelos baratos para clasificar y extraer; límite de vueltas en los bucles; corta la cadena en cuanto tengas lo que necesitas |
| Fiabilidad | Validación entre pasos, reintentos, plan B y registro de lo que produce cada paso |

## ¿Sigue haciendo falta encadenar?

Con los modelos razonadores actuales, muchas tareas que antes necesitaban tres prompts salen bien en uno solo bien escrito: el modelo hace internamente buena parte de la descomposición. La recomendación práctica es **empezar con un solo prompt y encadenar cuando haga falta**, es decir, cuando:

- necesites revisar o validar un resultado intermedio antes de seguir,
- cada paso pida un modelo, una configuración o unas herramientas distintas,
- el prompt único falle de forma consistente en una parte concreta de la tarea,
- quieras poder depurar y mejorar cada parte por separado.

Y empieza por dos o tres pasos secuenciales. La mayoría de las tareas no necesitan arquitecturas más elaboradas.

## Chaining en una conversación

En un chat, el chaining se hace naturalmente turno a turno. Un ejemplo de flujo completo con documentos adjuntos (ver [`ejemplos/negocio/consultora-chaining.md`](../ejemplos/negocio/consultora-chaining.md)):

1. Adjunta un informe y pide los 10 principios de liderazgo que contiene.
2. Pide un artículo que combine esos principios con las tendencias del informe.
3. Adjunta una plantilla de Business Model Canvas y pide un modelo de negocio basado en lo anterior.
4. Acota el mercado y pide un DAFO.
5. Adjunta un segundo informe y pide que rehaga el DAFO con los nuevos datos y proponga nichos.

## Tips

- No te conformes con lo primero que saque el modelo. Haz pequeñas modificaciones y observa los cambios.
- Ten claro el objetivo final: ayuda a guiar cada paso.
- Combina un buen mensaje de sistema con el chaining para ir dando forma al resultado. Es especialmente útil en prompting exploratorio.
- Revisa siempre la salida de un paso antes de pasar al siguiente.
- Prueba a combinar respuestas de varios modelos.
