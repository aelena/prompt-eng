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
