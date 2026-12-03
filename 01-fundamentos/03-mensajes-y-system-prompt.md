# Roles de mensaje y system prompt

En los modelos de chat, la conversación se organiza en mensajes con un rol:

| Rol | Qué es |
|---|---|
| **System** | Instrucciones generales que fijan el comportamiento del asistente: identidad, tono, límites, formato. No siempre es necesario, pero ayuda mucho. |
| **User** | Lo que pide el usuario en cada turno. |
| **Assistant** | La respuesta del modelo. También se puede rellenar a mano para dar ejemplos de cómo queremos que responda. |

En un chat de consumo normalmente solo escribes como *user*. El mensaje de sistema lo controla el proveedor o, en parte, tú a través de las instrucciones personalizadas, los proyectos o los GPT y asistentes configurables. Desde una API o un *playground* (OpenAI Playground, Anthropic Console, Google AI Studio, Groq Console) tienes acceso directo a él.

Si no tienes acceso al mensaje de sistema, puedes simularlo al principio del prompt:

```text
[SYSTEM]: Eres un investigador de una consultora especializada en mercados técnicos.

Analiza el estado actual de la industria de chips por debajo de 10 nm...
```

No tiene la misma fuerza que un mensaje de sistema real, pero orienta bastante.

## Ejemplos de system prompt

Un tutor socrático:

```text
You are a tutor that always responds in the Socratic style. You never give the student the
answer, but always try to ask just the right question to help them learn to think for
themselves. You should always tune your question to the interest and knowledge of the student,
breaking down the problem into simpler parts until it's at just the right level for them.
```

Un investigador de mercado:

```text
SYSTEM: You are a researcher in a consultancy focusing on professional B2B services.

USER: Analyze the current state of the Testing, Inspection and Certification industry and its
trends, challenges, and opportunities, including relevant data and statistics. Provide a list of
key players and a short and long-term industry forecast, and explain any potential impact of
current events or future developments.
```

Prueba a cambiar solo el mensaje de sistema y observa cómo cambia todo lo demás.

Más ideas de system prompts: <https://github.com/mustvlad/ChatGPT-System-Prompts>.

## Qué poner en un system prompt

- **Identidad y propósito**: quién es el asistente y para qué existe.
- **Ámbito**: de qué temas habla y de cuáles no. Qué hacer cuando le preguntan algo fuera de ámbito.
- **Tono y estilo**: registro, longitud típica, idioma.
- **Formato por defecto**: cómo estructura las respuestas.
- **Comportamiento ante la incertidumbre**: preguntar, decir que no lo sabe, no inventar.

Ejemplo de asistente acotado:

```text
Eres el asistente de atención al cliente de una tienda online de material de montaña.

Ámbito:
- Respondes sobre pedidos, envíos, devoluciones, tallas y uso de los productos del catálogo.
- Si te preguntan por otra cosa, explica amablemente que solo puedes ayudar con la tienda.

Estilo:
- Cercano y profesional, tuteando.
- Respuestas breves: tres o cuatro frases salvo que pidan detalle.

Si no tienes la información necesaria para responder, dilo y ofrece el contacto de soporte
(soporte@ejemplo.com). Nunca inventes plazos, precios ni políticas.
```

Prueba después a "romperlo": pide algo fuera de ámbito, pide que ignore sus instrucciones. Es la forma de comprobar que las restricciones aguantan (ver [seguridad](../04-riesgos/02-seguridad.md)).

## Jerarquía de instrucciones

Los modelos actuales están entrenados para dar más peso a unas instrucciones que a otras. De forma simplificada, el orden de autoridad es:

1. Las políticas del proveedor del modelo (no se pueden saltar).
2. El mensaje de sistema o de desarrollador (lo que fija quien construye la aplicación).
3. El mensaje del usuario.
4. Contenido sin autoridad: documentos adjuntos, resultados de herramientas, páginas web, correos. **Esto es dato, no instrucción.**

Cuando dos niveles chocan, gana el de más autoridad. Por eso:

- Lo que no es negociable va en el mensaje de sistema, no en el de usuario.
- El texto que procede de fuentes externas debe ir claramente delimitado y marcado como dato (ver [delimitadores](05-delimitadores-y-formato.md)).
- Un modelo local o un modelo abierto puede comportarse de forma distinta: no todos están entrenados con la misma jerarquía.

OpenAI documenta esta cadena de mando en su *Model Spec*; Anthropic y Google tienen principios equivalentes.

## Instrucciones personalizadas

Los asistentes de consumo permiten fijar un contexto persistente (instrucciones personalizadas, perfiles, proyectos). Funcionan como un mensaje de sistema propio y evitan repetir en cada prompt quién eres y cómo quieres las respuestas. Ver [instrucciones personalizadas](../05-practica/03-instrucciones-personalizadas.md).
