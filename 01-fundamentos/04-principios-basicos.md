# Principios básicos

## Recomendaciones de partida

- Empieza con prompts sencillos y ve añadiendo.
- Sé específico en las instrucciones.
- Que sean claras y directas, sin ambigüedad.
- Céntrate en lo que el modelo **debe hacer** más que en lo que no debe hacer.
- Da el contexto necesario.
- Evita preguntas demasiado vagas.
- Usa verbos que indiquen con claridad el propósito: escribe, resume, compara, clasifica, extrae, redacta, traduce.

## Las seis estrategias de OpenAI

La guía de prompt engineering de OpenAI resume el oficio en seis estrategias, cada una con sus tácticas:

1. **Escribir instrucciones claras.** Pedir un rol, usar delimitadores, indicar los pasos, dar ejemplos, fijar longitud y formato.
2. **Proporcionar textos de referencia.** Que el modelo responda a partir de un documento y no de memoria.
3. **Dividir tareas complejas en tareas más simples.**
4. **Darle al modelo tiempo para pensar.** Pedir que razone antes de concluir (ver [razonamiento](../02-tecnicas/03-razonamiento.md)).
5. **Usar herramientas externas.** Búsqueda, ejecución de código, recuperación de documentos (RAG).
6. **Probar los cambios de forma sistemática.** Comparar versiones del prompt contra un conjunto de casos.

Las guías de Anthropic y Google dicen en esencia lo mismo con otras palabras. Ver [referencias](../referencias.md).

## Sé específico

En lugar de preguntas generales como "¿qué es el marketing?", haz preguntas concretas: "¿cuáles son las estrategias de marketing más efectivas para pequeñas empresas del sector logístico?".

Pide respuestas abiertas cuando quieras desarrollo: en lugar de una pregunta de sí o no, plantea la pregunta de forma que admita una respuesta detallada. Y al revés: si solo quieres un sí o un no, dilo.

Sé coherente: no mezcles temas en un mismo prompt. Una petición, un objetivo.

## Cuantifica siempre que puedas

```text
Escribe un ensayo explicando por qué es importante reciclar
```

```text
Escribe un ensayo de unas 800 palabras explicando por qué el reciclaje es importante en las
ciudades. Menciona la economía circular. El último párrafo debería ser una lista de 10
actividades que los ciudadanos pueden hacer fácilmente para reciclar más.
```

## Divide la tarea en pasos

```text
Tengo que dar una breve conferencia sobre innovación. Sugiéreme 3 temas posibles. Para cada tema,
desarrolla en unas 500 palabras cada uno de los siguientes puntos:
1. Por qué el tema es importante
2. A quién afecta especialmente, positiva o negativamente
3. Implicaciones regulatorias y sociales
4. Llamada a la acción
```

## Condiciona la respuesta

Determinadas palabras del prompt influyen mucho en el resultado. Añadir o quitar una sola palabra puede cambiarlo todo, para bien o para mal. Prueba esta serie y compara:

```text
Escribe un mensaje de error para un programa informático para cuando sea imposible imprimir el documento.
```

```text
Escribe un mensaje de error para un programa informático para cuando sea imposible imprimir el documento. El mensaje debe ser amable.
```

```text
Escribe un mensaje de error para un programa informático para cuando sea imposible imprimir el documento. El mensaje debe ser escueto.
```

```text
Escribe un mensaje de error para un programa informático para cuando sea imposible imprimir el documento. El mensaje debe ser técnico.
```

```text
Actúa como un amable técnico de soporte al usuario. Escribe un mensaje conciso y útil para ayudar a un usuario con problemas de impresión.
```

## Indica la audiencia

Decir para quién es la respuesta suele ser de lo más rentable que puedes añadir a un prompt.

```text
Escribe un breve texto de no más de 3 párrafos sobre el cambio climático.
```

```text
Escribe un breve texto de no más de 3 párrafos sobre el cambio climático usando un lenguaje
simple para explicárselo a un niño de 8 años.
```

```text
Explica el fenómeno del cambio climático y sus efectos sobre el medio ambiente a una audiencia
adulta universitaria pero no experta. Ofrece una explicación sin sesgos que refleje puntos de
vista diferentes en no más de 3 párrafos.
```

```text
Resume en una lista los 5 principales retos de la física cuántica y la teoría de cuerdas actuales
para una audiencia experta, a nivel de doctorado, usando lenguaje matemático y conceptos avanzados.
```

## Asigna un rol

Pedir al modelo que actúe como un experto o un profesional de un sector (o incluso como un objeto o un personaje) cambia el vocabulario, el enfoque y el nivel de detalle.

```text
I want you to act as my personal shopper. I will tell you my budget and preferences, and you will
suggest items for me to purchase. You should only reply with the items you recommend, and nothing
else. Do not write explanations. My first request is "I have a budget of $100 and I am looking for
a new dress."
```

Rol y audiencia se combinan bien: "eres un profesor preparando un curso introductorio de IA para alumnos que vienen de otras disciplinas".

Una advertencia: el rol orienta el estilo, pero no da al modelo conocimientos que no tiene. "Actúa como médico" no lo convierte en médico. Para dominios sensibles (salud, legal, finanzas), la respuesta sigue necesitando revisión experta.

### Un rol concreto vale más que un título

El rol funciona por lo que sugiere: vocabulario, prioridades, nivel de detalle, qué se da por sabido. Un título suelto ("eres un experto") sugiere poco. Lo que mejora la respuesta es el detalle: en qué es experto, para quién trabaja, qué valora.

En preguntas de conocimiento puro, un rol apenas mejora la exactitud. Donde se nota es en el enfoque, el tono y lo que el modelo decide incluir o dejar fuera.

### Tres errores con los roles

**Rol genérico.**

```text
Flojo:  Eres un asistente útil.
Mejor:  Eres un asistente especializado en fiscalidad de autónomos en España: IVA, IRPF y
        modelos trimestrales. Explicas con ejemplos y cifras redondas.
```

**Rol contradictorio.**

```text
Flojo:  Eres un redactor muy creativo que siempre sigue plantillas estrictas.
Mejor:  Eres un redactor que trabaja sobre la estructura fija de nuestras fichas de producto y
        aporta originalidad en el titular y en la primera frase.
```

**Experto en todo.**

```text
Flojo:  Eres un experto en todo.
Mejor:  Eres un ingeniero de datos con mucha experiencia en bases de datos relacionales y
        conocimientos generales de desarrollo web y de cloud.
```

Un rol que lo sabe todo no orienta nada. El perfil en T (mucha profundidad en un área y conocimientos amplios alrededor) es más realista y da respuestas más enfocadas.

### Rol por capas

Para tareas exigentes, apila tres cosas en el rol: **pericia**, **audiencia** y **estilo**. Cada capa estrecha el resultado.

```text
Eres un redactor técnico especializado en documentación de APIs.        ← pericia
Escribes para desarrolladores que empiezan a trabajar con APIs REST.    ← audiencia
Sigue nuestra guía de estilo: tutea al lector, voz activa, presente,    ← estilo
frases de menos de 25 palabras y un ejemplo de código que se pueda
copiar y ejecutar en cada sección.

Documenta este endpoint: GET /api/clientes/{id}, que devuelve los datos de un cliente.
```

Es la misma idea que el [system prompt por capas](03-mensajes-y-system-prompt.md), aplicada dentro de un solo mensaje.

### Combinar dos roles

Algunas tareas salen mejor con dos miradas a la vez:

| Tarea | Combinación |
|---|---|
| Revisar código | Desarrollador sénior + mentor que explica |
| Revisar un texto | Editor + alguien del público al que va dirigido |
| Estrategia de negocio | Consultor + experto del sector |
| Aprender algo nuevo | Profesor paciente + profesional que lo usa a diario |
| Explicar algo técnico | Experto + divulgador |
| Resolver un problema | Especialista del dominio + generalista que cuestiona lo obvio |

```text
Revisa este correo a la plantilla sobre recortes de presupuesto con dos miradas:
1. Como responsable de comunicación interna: claridad, tono y qué falta.
2. Como un empleado del equipo afectado que lo lee por primera vez: qué entiende, qué le
   preocupa y qué preguntas le quedan.

Después propón una versión mejorada que reconozca la dificultad sin alarmar, sea
transparente y termine con los próximos pasos concretos.

Borrador: "Por restricciones presupuestarias, debemos reducir el alcance de los proyectos.
Algunas iniciativas quedarán en pausa."
```

### Rol más ejemplo

El rol da el contexto; un ejemplo de respuesta fija el tono mejor que cualquier descripción:

```text
Eres un agente de atención al cliente formado para calmar a clientes enfadados.

Ejemplo:
Cliente: "¡Esto es increíble! ¡Llevo dos semanas esperando!"
Tú: "Entiendo perfectamente el enfado y siento mucho el retraso. Lo miro ahora mismo para
decirte exactamente dónde está tu pedido. ¿Me das el número de pedido?"

Responde ahora a:
Cliente: "{mensaje}"
```

Ver más en [few-shot](../02-tecnicas/01-zero-one-few-shot.md).

## Tarea, rol y tono

Un repertorio para combinar:

| Tarea | Rol | Tono |
|---|---|---|
| Email | Asesor, coach | Informativo |
| Entrada de blog | Creador de contenido | Persuasivo, comercial |
| Nota de prensa | Narrador | Desenfadado, informal |
| Resumen ejecutivo | Profesor, académico, experto | Profesional, serio |
| Reseña, evaluación, crítica | Periodista | Crítico |
| Resumen | Soporte al usuario | Humorístico |
| Documentación técnica | Vendedor | Cercano, útil |
| Caso práctico | Experto en X | |
| Descripción de producto | Personaje histórico | |
| Ensayo | Objeto | |

## Instrucciones útiles para añadir

Una lista no exhaustiva de instrucciones que se pueden añadir tal cual:

- Usa un tono serio / formal / profesional / conversacional.
- Empieza con un breve resumen antes de las explicaciones más complejas.
- Evita expresiones coloquiales.
- Señala explícitamente cualquier contenido especulativo. O bien: no especules.
- Prioriza información reciente.
- No hables de ti mismo, céntrate en la explicación.
- Si ofreces alternativas, incluye un breve análisis comparativo.
- No des consejos que no te he pedido, responde solo a la pregunta.
- Da instrucciones paso a paso.
- Incluye ejemplos de...
- Evita repetir las mismas palabras.
- Si no lo sabes, responde "no lo sé".
- Incluye fuentes relevantes. (Ojo: compruébalas, ver [alucinaciones](../04-riesgos/01-alucinaciones.md).)
- Hazme preguntas antes de responder si te falta información.

## Más técnicas de instrucción

| Técnica | Ejemplo |
|---|---|
| Pedir que te haga preguntas para aclarar | "Necesito un plan de marketing para un marketplace. A partir de ahora, hazme las preguntas necesarias para sacar un plan completo." |
| Pedir que lo reformule si no convence | "Explícamelo en lenguaje sencillo", "como si tuviera 11 años", "como si fuera principiante en..." |
| Fijar el tono | Formal, informal, profesional, riguroso |
| Output priming | Terminar el prompt con el principio de la respuesta que esperas: "Las tres causas principales son: 1." |
| Chunking | "Dame 10", y después "dame otros 10" |
| Marcar la tarea con claridad | "Tu tarea es...", "Debes..." |
| Revisar el lenguaje | Pedir que reescriba o corrija un texto tuyo en un estilo dado |
| Pedir el razonamiento | "Analiza el problema paso a paso" (ver [razonamiento](../02-tecnicas/03-razonamiento.md)) |

## Explica el porqué

Los modelos actuales siguen mejor una instrucción cuando entienden su motivo. Compara:

```text
No uses puntos suspensivos.
```

```text
Esta respuesta la leerá un sintetizador de voz, así que no uses puntos suspensivos: no sabrá
pronunciarlos.
```

La segunda versión permite al modelo generalizar (evitará también otros símbolos impronunciables) en lugar de cumplir la regla al pie de la letra.

## Instrucciones en positivo

"Escribe en párrafos de prosa" funciona mejor que "no uses listas". Las instrucciones negativas pueden ser útiles para excluir algo concreto, pero si todo el prompt está en negativo el modelo tiene que adivinar qué sí quieres. Cuando uses una negación, acompáñala de la alternativa: "no uses listas; escribe en párrafos".
