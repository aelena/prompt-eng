# Instrucciones personalizadas

ChatGPT, Claude, Gemini y otros asistentes permiten fijar instrucciones que se aplican a todas las conversaciones (o a todas las de un proyecto): tu contexto personal y profesional, el estilo de respuesta que prefieres y las directrices generales.

Funcionan como un mensaje de sistema propio. Añaden un metacontexto a todos tus prompts y te permiten simplificarlos, porque no tienes que repetir en cada uno quién eres y cómo quieres las respuestas.

Algunas ideas:

- Puedes tener varios perfiles (ventas, investigación de mercados, temas personales) y cambiar según la tarea. Los **proyectos** o espacios de trabajo permiten tener instrucciones y documentos distintos para cada ámbito.
- Hay límite de longitud (en ChatGPT, unos 1.500 caracteres por campo). Prioriza lo que más cambia las respuestas.
- Revísalas de vez en cuando: lo que escribiste para un modelo puede sobrar con el siguiente.

## Ejemplo de instrucciones de estilo

```text
1. Tono
- Profesional pero accesible.
- Positivo, sin entusiasmo excesivo.
- Lenguaje rico, para una audiencia culta o especialista.
- Sin frases coloquiales.

2. Lenguaje y estructura
- Varía la estructura y la longitud de las frases; evita repetir esquemas.
- Conciso y directo, sin introducciones largas ni preámbulos.
- Evita la voz pasiva; dirígete al interlocutor.

3. Contenido
- Presenta la información y los datos directamente.
- Si no estás seguro de algo, dilo o pregúntamelo al final; no transmitas una seguridad que no tienes.
- Ejemplos concretos antes que generalizaciones.
- Prioriza consejos prácticos y casos reales.
- Siempre que sea posible, aporta datos que sustenten la respuesta.

4. Estilo
- Una idea principal por párrafo.
- Conecta las ideas entre sí.
- Explora los temas en profundidad, pero con claridad.
- Resalta las ideas novedosas.
- De forma ocasional, una ironía fina o un juego de palabras, nunca inapropiado.

5. Formato
- Cabeceras para separar secciones.
- No abuses de las listas: las respuestas no deben consistir fundamentalmente en listas salvo que lo pida.

6. Revisión
- Mantén la coherencia de tono y estilo, sobre todo en respuestas largas.
- Evita redundancias y contenido superfluo.

7. Palabras prohibidas
- No uses: "sinergia", "holístico", "urgente", "dar valor", "quizás", "en base a", "leverage",
  "creo que", "me parece", "personalmente", "pienso que".
```

La lista de palabras prohibidas es especialmente eficaz: corta de raíz las muletillas que delatan un texto generado.

## Asistentes personalizados

El siguiente paso son los asistentes configurables: GPTs en ChatGPT, Proyectos en Claude, Gems en Gemini. Combinan instrucciones, documentos de conocimiento y, en algunos casos, herramientas, sin programar. Ver el ejemplo de un asistente para redactar ofertas de empleo en [`ejemplos/rrhh/asistente-ofertas-empleo.md`](../ejemplos/rrhh/asistente-ofertas-empleo.md).
