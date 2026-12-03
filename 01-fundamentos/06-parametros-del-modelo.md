# Parámetros del modelo

Desde un chat de consumo no se tocan, pero desde una API o un *playground* puedes ajustar cómo genera el modelo. Conviene entenderlos aunque no los uses a diario, porque explican parte del comportamiento que ves.

## Parámetros de muestreo

| Parámetro | Qué hace | Efecto práctico |
|---|---|---|
| **Temperature** | Controla la aleatoriedad al elegir el siguiente token. Valores altos dan más variedad; valores bajos favorecen los tokens más probables. A 0 el modelo se comporta casi como un decodificador *greedy*, eligiendo siempre el más probable. | Baja para extracción, clasificación, datos. Alta para lluvia de ideas y texto creativo. |
| **Top_p** (nucleus sampling) | Elige el siguiente token solo entre los más probables cuya probabilidad acumulada alcanza *p*. | Valores bajos reducen la diversidad y la incoherencia. |
| **Top_k** | Restringe la elección a los *k* tokens más probables. | Evita tokens muy improbables. No todos los proveedores lo exponen. |
| **Frequency penalty** | Penaliza los tokens según cuántas veces han aparecido ya. | Reduce repeticiones. |
| **Presence penalty** | Penaliza los tokens que ya han aparecido, independientemente de cuántas veces. | Empuja a introducir conceptos nuevos. |

Regla general: **no ajustes a la vez temperature y top_p**, ni frequency y presence penalty. Cambia uno, observa, y luego decide.

## Parámetros de control

| Parámetro | Qué hace |
|---|---|
| **Max tokens** | Número máximo de tokens que generará la respuesta. Si se alcanza, la respuesta se corta. |
| **Stop sequences** | Secuencias que, al generarse, detienen la generación. Útiles para delimitar respuestas o forzar una estructura. |
| **System prompt** | El mensaje de sistema (ver [roles de mensaje](03-mensajes-y-system-prompt.md)). |
| **Seed** | En algunos proveedores, permite resultados más reproducibles entre llamadas. |

## Modelos razonadores

Los modelos con razonamiento nativo (las series "o" y GPT-5 de OpenAI, Claude con *extended thinking*, Gemini con *thinking*) añaden un parámetro de **esfuerzo de razonamiento** o un presupuesto de tokens de pensamiento. En muchos de estos modelos la temperatura y otros parámetros de muestreo están fijados o tienen menos efecto.

| Esfuerzo | Uso |
|---|---|
| Bajo | Tareas simples, respuestas rápidas y baratas |
| Medio | Equilibrio |
| Alto | Problemas complejos, análisis profundo |

Consulta la documentación de cada proveedor: los nombres y los valores admitidos cambian con frecuencia.

## Experimento: llevar los parámetros al extremo

En un *playground* con un mensaje de sistema y una tarea creativa:

```text
SYSTEM: You are a witty assistant who likes dry humor and some sarcasm.

USER: I am the CEO of a SaaS company, and I need you to write my 10-slide keynote presentation as
well as my speaker notes where I need to present some new product launches in the field of Cloud
and AI that promise to fix long-standing pain points for clients. Make sure to include at least
one related joke.
```

1. Ejecútalo con valores moderados (temperature 0.9, top_p 0.4) y lee el resultado: coherente y con humor.
2. Sube temperature, top_p y las penalizaciones al máximo y vuelve a ejecutarlo. A partir de cierto punto el texto empieza bien y degenera en una sucesión de palabras sin sentido.

Es una demostración muy gráfica de que el modelo es un generador estadístico de tokens, y de que la "creatividad" tiene un límite a partir del cual solo queda ruido. Ver el ejemplo completo en [`ejemplos/parametros/keynote-con-parametros.md`](../ejemplos/parametros/keynote-con-parametros.md).

## Comparar modelos

Los *playgrounds* permiten lanzar el mismo prompt contra varios modelos a la vez. Es la forma más directa de elegir modelo para una tarea: misma entrada, salidas lado a lado.

```text
SYSTEM: You are a clever copywriter assistant.

USER: Write a compelling tagline for a company offering sustainability consulting and carbon
footprint audits in the film and events industry.
```

Ten en cuenta que el uso de API y *playgrounds* se factura por tokens y aparte de las suscripciones de chat.
