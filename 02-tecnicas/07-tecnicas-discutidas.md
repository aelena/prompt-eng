# Técnicas discutidas

Técnicas que circulan mucho y cuya eficacia es dudosa, depende mucho del modelo o ha cambiado con el tiempo. Conviene conocerlas para saber qué esperar de ellas.

## Emotion prompting

Añadir una carga emocional al prompt: "esto es muy importante para mi carrera", "respira hondo", "te daré una propina". Surgió de experimentos que medían si los LLM responden a estímulos emocionales o subjetivos, y algunos estudios con modelos de 2023 encontraron mejoras.

En la práctica:

- El efecto varía mucho según el modelo, la tarea y el estímulo concreto.
- En tareas técnicas o muy factuales, el lenguaje emocional puede restar claridad.
- Con los modelos actuales el efecto observado es pequeño o nulo.

Lo que sí funciona es la versión útil de la misma idea: **explicar por qué importa la tarea** y qué consecuencias tiene un error. Eso es contexto, no emoción, y el modelo lo aprovecha.

```text
Esto es muy importante para mí.                           <- poco efecto
Este informe lo leerá el comité de riesgos para decidir   <- contexto útil
si aprobamos el préstamo, así que señala cualquier dato
que no puedas confirmar.
```

## ¿Hay que ser educado con el modelo?

Se ha dicho tanto que no influye en absoluto como que sí. Algunos argumentos:

- Un LLM no tiene estados emocionales como los humanos: no pierde la concentración por un insulto ni se motiva con un cumplido.
- Pero se ha entrenado con muchísimos pares de pregunta y respuesta (foros, Stack Overflow...) donde las peticiones educadas y bien escritas suelen recibir respuestas más cuidadas. El modelo puede reproducir ese patrón por pura estadística.
- Hay estudios que comparan el efecto de la cortesía en varios idiomas, con resultados mixtos: la mala educación tiende a empeorar los resultados, pero el exceso de cortesía no los mejora.

Conclusión práctica: escribe como escribirías a un colega competente. Claro, preciso, respetuoso, sin adulación ni amenazas. Y cuando una respuesta te sorprenda para bien, dar ese feedback en la conversación ayuda a orientar las siguientes respuestas (ver [conversación y feedback](../03-patrones/03-conversacion-y-feedback.md)).

## Trucos de prompt de la época de GPT-3

Muchas recomendaciones que circulan nacieron con modelos mucho menos capaces:

| Truco | Hoy |
|---|---|
| Repetir una palabra clave varias veces para que el modelo "la vea" | Innecesario con modelos actuales; basta con decirlo una vez y con claridad |
| Usar sinónimos para no repetir palabras en el prompt | Contraproducente en prompts técnicos: usa siempre el mismo término para lo mismo |
| Escribir en mayúsculas o con "IMPORTANTE" para que obedezca | Los modelos actuales siguen bien las instrucciones normales; el énfasis excesivo hace que sobreapliquen la regla |
| "Let's think step by step" en todo | Útil en modelos sin razonamiento nativo; redundante en modelos razonadores (ver [modelos razonadores](../06-avanzado/01-modelos-razonadores.md)) |
| "Do not hallucinate" / "no te inventes nada" | Muy poco efecto por sí solo (ver [alucinaciones](../04-riesgos/01-alucinaciones.md)); funciona mejor dar fuentes y permitir decir "no lo sé" |

## Revisión a finales de 2026

Cómo han envejecido otras recomendaciones habituales, con los modelos de finales de 2026:

| Recomendación | Estado | Comentario |
|---|---|---|
| Asignar un rol ("actúa como...") | Vigente, con matices | Orienta enfoque, tono y nivel; apenas mejora la exactitud en preguntas de conocimiento. Mejor un rol concreto que un título (ver [principios básicos](../01-fundamentos/04-principios-basicos.md)) |
| Few-shot | Vigente | Sigue siendo la mejor forma de fijar formato y criterio. Con modelos razonadores, ejemplos de la salida y no del razonamiento |
| Delimitar con etiquetas XML | Vigente | Separa instrucciones de datos y ayuda contra la inyección de instrucciones |
| Explicar el porqué de las reglas | Más vigente que nunca | Los modelos actuales generalizan desde la razón |
| Dictar el razonamiento paso a paso | Caducado en modelos razonadores | Vigente en modelos pequeños o locales sin razonamiento |
| Tree of thought simulado en un prompt | Caducado en modelos razonadores | La exploración ocurre dentro del modelo |
| Self-consistency | Menos necesario | Útil cuando un error es caro; más barato y más fiable que antes con pocas muestras |
| Escribir el prompt en inglés para mejores resultados | Caducado en modelos grandes | Con los modelos grandes actuales, castellano e inglés rinden de forma parecida. Con modelos pequeños o locales, a veces el inglés sigue rindiendo mejor; pruébalo |
| "Prompts cortos funcionan mejor" | Matizado | Los modelos actuales manejan bien prompts largos y detallados. El problema no es la longitud, sino lo que no aporta |
| Temperatura 0 para respuestas idénticas | Matizado | Reduce la variación, pero no garantiza respuestas idénticas, y muchos modelos razonadores no permiten cambiarla |
| Empezar tú la respuesta del modelo (*prefill*) para forzar un formato | Matizado | No todos los modelos ni APIs actuales lo admiten; para formatos estrictos, mejor la [salida estructurada](05-salida-estructurada.md) |
| Repetir "¿estás seguro?" para que revise | Contraproducente | Tiende a cambiar respuestas correctas por complacencia (ver [antipatrones](../04-riesgos/03-antipatrones.md)) |

La regla general: lo que compensaba limitaciones del modelo (atención, razonamiento, seguimiento de instrucciones) ha ido caducando; lo que da información al modelo (contexto, criterios, ejemplos, estructura) sigue vigente.

## Los 26 principios

El artículo *Principled Instructions Are All You Need for Questioning LLaMA-1/2, GPT-3.5/4* (Bsharat, Myrzakhan y Shen, 2023) recopiló 26 principios de prompting y midió su efecto. Es una buena lista de comprobación, con la advertencia de que se midió con modelos de 2023 y algunos principios (la propina, el tono imperativo, las amenazas de penalización) responden a ese momento.
