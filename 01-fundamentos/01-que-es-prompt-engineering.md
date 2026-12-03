# Qué es el prompt engineering

> Prompt engineering es el arte de comunicarse con un modelo de lenguaje generativo.

Sacarle partido a un LLM requiere cuidar las instrucciones y la forma en que pedimos las tareas, y eso no siempre es sencillo ni evidente. Para cualquier cosa que vaya más allá de una pregunta suelta, merece la pena pensar el prompt aparte, redactarlo y probar variaciones.

En cierto modo es una forma de ajustar el comportamiento del modelo sin reentrenarlo y sin conocimientos técnicos: todo el ajuste ocurre en el texto que le damos.

## Tres ideas de partida

- **Es iterativo.** Es un proceso de prueba y error. Los modelos se actualizan constantemente, así que lo que funcionaba hace seis meses puede no funcionar igual hoy.
- **No hay balas de plata.** Ninguna técnica funciona en todas las situaciones. Cada una tiene su terreno.
- **Compensa.** Un prompt bien construido casi siempre mejora de forma notable lo que obtenemos del modelo.

El prompt engineering tiene técnicas, pero también tiene algo de oficio: requiere conocer las sutilezas del lenguaje, el dominio en el que trabajas y las capacidades y limitaciones del propio modelo. Los LLM no solo "memorizan" mucha información, también se adaptan a estilos de petición muy distintos aunque lo que pidamos en el fondo sea lo mismo.

## Para qué sirve dominarlo

- Mejorar la productividad.
- Mejorar la creatividad: explorar ideas, ángulos y alternativas.
- Simplificar u optimizar tareas complejas.
- Generar borradores y documentos en lugar de empezar desde cero.
- Analizar grandes cantidades de información.

## Prompting suave y prompting duro

Una distinción útil para decidir cuánto detalle poner:

| Estilo | Cuándo | Cómo |
|---|---|---|
| **Suave** (soft prompting) | Fase de exploración, lluvia de ideas, cuando quieres variedad | Explorar, experimentar, expandir. Prompts abiertos, poca restricción |
| **Duro** (hard prompting) | Tarea bien definida, resultados concretos, informes o cumplimiento normativo | Preciso, claro, consistente. Formato, longitud y criterios explícitos |

Lo habitual es empezar suave para abrir el espacio de ideas y pasar a duro cuando ya sabes qué quieres.

## Prompts, tokens y ventana de contexto

Tres conceptos que conviene tener presentes:

- **Prompt**: la instrucción o entrada de texto que guía al modelo. Puede ser una pregunta, un contexto, una tarea o todo a la vez.
- **Token**: la unidad básica que procesa el modelo. Puede ser una palabra, parte de una palabra o un signo. Se paga por tokens (de entrada y de salida) y el tiempo de generación crece con el número de tokens producidos.
- **Ventana de contexto**: el número máximo de tokens que el modelo puede manejar a la vez. **El prompt más la respuesta no pueden superar la ventana de contexto.**

El prompt se divide en tokens, los tokens se convierten en embeddings (vectores numéricos que capturan significado) y el modelo procesa esos embeddings para generar la respuesta.

Algunas consecuencias prácticas:

- Los tokenizadores están optimizados sobre todo para el inglés. El mismo texto en castellano suele ocupar más tokens, y en idiomas con menos corpus la diferencia es mayor.
- Las faltas de ortografía cambian los tokens, aunque el modelo suele entender el texto igualmente porque ha visto muchos errores parecidos durante el entrenamiento.
- Puedes ver cómo se tokeniza un texto en <https://tiktokenizer.vercel.app/>.

```text
Many words map to one token, but some don't: indivisible.
Many wrods map to one tken, but some dount: indibisible.
```

Prueba ambas frases en el tokenizador y compara.

## Herramientas habituales

- ChatGPT: <https://chatgpt.com/>
- Claude: <https://claude.ai/>
- Gemini: <https://gemini.google.com/>
- Perplexity: <https://www.perplexity.ai/>
- Mistral Le Chat: <https://chat.mistral.ai/>
- Groq (inferencia rápida de modelos abiertos): <https://groq.com/>

Prueba el mismo prompt en varios asistentes y compara. Prueba también a traducirlo al inglés y observa si mejora el resultado.

## Ejercicio

```text
Crea un listado exhaustivo en formato tabla de los distintos tipos de IA generativa que existen,
ordenados por su disponibilidad comercial, empezando por los ya disponibles comercialmente.
Ofrece en una segunda columna una muy breve descripción del tipo de IA generativa y, donde sea
posible, nombres de productos o proveedores líderes en cada categoría.
```

1. Lánzalo en dos asistentes distintos.
2. Haz una pregunta de seguimiento para mejorar el resultado (por ejemplo, pide una columna más o que reordene).
3. Repítelo en inglés.
