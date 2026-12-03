# Alucinaciones

Se llama alucinación a una respuesta falsa, incorrecta o sin sentido generada por un LLM cuando carece de datos precisos o malinterpreta el contexto. Pueden tener todo el aspecto de ser ciertas, sobre todo si no eres experto en el tema: referencias bibliográficas inexistentes, jurisprudencia inventada, cifras plausibles pero falsas.

El término es algo exagerado. Se aplica a cualquier error del modelo y muchas veces no son más que generalizaciones, sesgos, conclusiones erróneas o un dato inventado. Pero en según qué dominios (salud, legal, finanzas) un solo dato inventado es grave.

## Por qué ocurren

Un LLM no es un ser inteligente sino un modelo estadístico entrenado para predecir el siguiente token más probable. Desde el punto de vista del modelo, una alucinación no se distingue de cualquier otra respuesta: es el texto más probable dado el contexto. Por eso las instrucciones del tipo "no te inventes nada" tienen un efecto muy limitado por sí solas.

Influyen:

- La cantidad y calidad de los datos de entrenamiento sobre ese tema.
- Preguntas sobre hechos muy concretos, poco frecuentes o posteriores a la fecha de corte del modelo.
- Prompts ambiguos que obligan al modelo a suponer.
- Parámetros de muestreo altos (temperatura, top_p): a partir de cierto punto el modelo produce directamente texto sin sentido (ver [parámetros](../01-fundamentos/06-parametros-del-modelo.md)).

Los modelos mejoran mucho de una generación a otra, pero las alucinaciones siguen siendo posibles. Hay clasificaciones públicas que las miden, como el *Hallucination Leaderboard* de Vectara.

## Cómo reducirlas

**En el prompt:**

- **Da la fuente.** Pide que responda a partir de un documento que le proporcionas, no de memoria, y que cite el fragmento en que se apoya.
- **Permite no saber.** "Si la información no está en el documento, di que no está". Sin esta salida, el modelo tiende a rellenar.
- **Pide citas antes de la respuesta.** "Primero extrae las frases del documento relevantes para la pregunta; después responde usando solo esas frases."
- **Acota y estructura la pregunta.** Menos ambigüedad, menos suposiciones.
- **Limita la longitud.** Las respuestas largas tienen más superficie para errores.
- **Usa ejemplos** (few-shot) que muestren el comportamiento correcto cuando falta información.
- **Pide verificación** con [chain of verification](../02-tecnicas/04-verificacion-y-autocritica.md) o una lista de hechos comprobables.

**En la configuración:**

- Temperatura baja para tareas factuales.
- Activar la búsqueda web o el acceso a documentos cuando la herramienta lo permita.

**En el sistema (aplicaciones):**

- RAG: recuperar documentos fiables e inyectarlos en el contexto, con referencias a la fuente. Productos como Perplexity funcionan así, y aun así no están exentos de errores.
- Capas de moderación o validación que revisen la salida antes de que llegue al usuario.
- Bucles de feedback y monitorización.
- Adaptación al dominio con datos específicos.

## La regla de oro

Usa los LLM como herramienta de apoyo, no como fuente definitiva. **Confía, pero verifica**, sobre todo en información crítica. Imagina a un analista financiero que usa un modelo para recomendar inversiones, o un uso médico o legal: ahí una alucinación erosiona la confianza y tiene consecuencias éticas y de responsabilidad.

## Ejercicio

```text
Dame cinco artículos académicos sobre el impacto de la IA generativa en la productividad de los
abogados, con autores, año y DOI.
```

Comprueba cada referencia. Después repite la pregunta añadiendo: "Si no estás seguro de que un artículo existe, no lo incluyas y dímelo". Compara.
