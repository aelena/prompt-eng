---
name: prompt-engineering
description: Escribe, revisa y depura prompts y system prompts para modelos de lenguaje (chat, API o agentes) con criterios prácticos y actuales. Úsala cuando el usuario pida escribir o mejorar un prompt, un system prompt, instrucciones para un asistente o un agente, ejemplos few-shot o un esquema de salida estructurada; cuando pregunte por qué un prompt falla o da respuestas inconsistentes; o cuando quiera una batería de pruebas para un prompt. Writes, reviews and debugs prompts and system prompts; use for "write a prompt", "improve this prompt", "why does my prompt fail", "system prompt for a chatbot", "few-shot examples", "test my prompt".
license: CC-BY-4.0
---

# Prompt engineering

Destilado de la guía [Prompt Engineering](https://aelena.com/prompt-eng/). Aquí están las reglas; los porqués y los ejemplos completos, en los enlaces de cada sección.

Escribe en el idioma del usuario. Si el prompt que produces es para otra persona, entrégalo en un bloque de código listo para copiar.

## Modo de trabajo

Identifica primero qué te piden y sigue el flujo que corresponda.

**Escribir un prompt nuevo**

1. Averigua lo imprescindible: tarea, quién usará la salida y para qué, formato, modelo o entorno (chat, API, agente, modelo local), y qué datos tendrá el prompt. Si falta algo que cambia el prompt, pregunta una sola vez y con opciones; si no, asume lo razonable y dilo.
2. Redacta con la estructura de "Anatomía" de abajo, solo con las partes que hagan falta.
3. Pásale la lista "Antes de entregar".
4. Entrega el prompt, una línea sobre cada decisión que no sea obvia y tres o cuatro casos con los que probarlo, al menos uno difícil.

**Revisar o mejorar un prompt existente**

1. Léelo entero y localiza el objetivo real.
2. Busca problemas con la tabla de antipatrones y la lista "Antes de entregar". Ordénalos por impacto.
3. Propón los cambios uno a uno, con el porqué de cada uno. Después, la versión revisada completa.
4. No reescribas lo que funciona ni cambies el estilo del autor sin motivo.

**Depurar un prompt que falla**

1. Pide (o usa si ya los tienes) el prompt, la respuesta mala y lo que se esperaba.
2. Antes de tocar el prompt, descarta lo barato: ¿falla siempre o a veces? Un fallo ocasional puede ser muestreo; uno que se repite es del prompt o del modelo.
3. Diagnostica con la tabla síntoma, causa y arreglo.
4. Propón **un cambio cada vez**, el que ataque la causa más probable, y cómo comprobar si ha funcionado.

## Anatomía

Un prompt completo tiene, en este orden aproximado:

1. **Rol y contexto**: quién responde, para quién y en qué situación. Concreto ("asesor fiscal de autónomos en España"), nunca genérico ("experto", "asistente útil").
2. **Tarea**: un verbo claro y un objetivo. Una tarea por prompt; si hay varias, numeradas.
3. **Datos de entrada**, delimitados con etiquetas (`<documento>`, `<correo>`) y referenciados por su nombre en las instrucciones.
4. **Restricciones**: longitud cuantificada, tono, público, lo que no debe hacer (con alternativa).
5. **Qué hacer si falta información o la entrada no encaja**: "si no aparece, responde `null`", "si no puedes, dilo y explica qué falta".
6. **Formato de salida** exacto, o un ejemplo de salida.

Reglas de redacción:

- Di lo que quieres en positivo; las negaciones, solo para excluir algo concreto.
- Explica el porqué de las restricciones importantes: el modelo generaliza mejor desde la razón que desde la regla.
- Cuantifica: "tres puntos de una frase", no "breve".
- Un término por concepto en todo el prompt.
- Sin MAYÚSCULAS, "MUY IMPORTANTE" ni amenazas: con los modelos actuales provocan sobreaplicación.
- Sin apelaciones emocionales ni promesas de propina.
- Instrucciones estáticas arriba y datos variables abajo (favorece la caché en API).

Detalle: [anatomía](https://aelena.com/prompt-eng/01-fundamentos/02-anatomia-de-un-prompt/), [principios](https://aelena.com/prompt-eng/01-fundamentos/04-principios-basicos/), [delimitadores](https://aelena.com/prompt-eng/01-fundamentos/05-delimitadores-y-formato/).

## System prompts

Organiza un system prompt por capas, de más fija a más variable:

| Capa | Contenido | Quién la cambia |
|---|---|---|
| Reglas básicas | Seguridad, privacidad, límites que nunca se cruzan | Nadie en la conversación |
| Persona | Identidad, tono, estilo | El responsable del producto |
| Contexto de la tarea | Qué hace este asistente y con qué datos | Se ajusta por despliegue |
| Preferencias | Formato, longitud, idioma | El usuario |

Para asistentes con un ámbito limitado, define tres zonas: **dentro** (lo que resuelve), **frontera** (lo que puede tocar con cautela o derivar) y **fuera** (lo que rechaza con amabilidad y reconduce). Para lo de fuera: reconocer la petición, explicar brevemente por qué no, ofrecer lo que sí puede hacer.

Detalle: [mensajes y system prompt](https://aelena.com/prompt-eng/01-fundamentos/03-mensajes-y-system-prompt/).

## Elegir la técnica

| Situación | Técnica |
|---|---|
| Tarea clara y general | Zero-shot bien especificado; no añadas nada más |
| Formato, tono o criterio difícil de describir | Few-shot: 2 a 6 ejemplos variados, con los casos difíciles, delimitados |
| Juicios de estilo o calidad | Ejemplos contrastivos: pares bueno/malo, más buenos que malos, malos realistas |
| Entradas con casos raros conocidos | Uno o dos ejemplos de casos raros entre los normales |
| Razonamiento con modelo pequeño o local | Pedir que razone antes de responder, o ejemplos con razonamiento |
| Razonamiento con modelo razonador | Describir bien problema y criterio de éxito; no dictar los pasos; ajustar el esfuerzo a la tarea |
| Tarea larga con resultados intermedios que revisar | Chaining: empieza con un prompt; divide solo cuando haga falta revisar, cambiar de modelo o depurar por partes |
| Salida que lee un programa | Salida estructurada nativa de la API; si no la hay, esquema en el prompt y validación en código |
| Respuesta con riesgo de error factual | Dar las fuentes, permitir "no lo sé", pedir citas y verificar fuera del modelo |

Detalle: [few-shot](https://aelena.com/prompt-eng/02-tecnicas/01-zero-one-few-shot/), [chaining](https://aelena.com/prompt-eng/02-tecnicas/02-batch-y-chaining/), [modelos razonadores](https://aelena.com/prompt-eng/06-avanzado/01-modelos-razonadores/), [context engineering](https://aelena.com/prompt-eng/06-avanzado/02-context-engineering/), [agentes y herramientas](https://aelena.com/prompt-eng/06-avanzado/03-agentes-y-herramientas/), [imágenes](https://aelena.com/prompt-eng/06-avanzado/05-multimodal/).

## Salida estructurada

- Valores cerrados para categorías (`"positivo" | "negativo" | "neutro"`), rangos para números, formato fijo para fechas (AAAA-MM-DD).
- `null` cuando el dato debería venir del texto y no viene; valor por defecto solo en configuraciones.
- Listas: di si su longitud es fija o variable y que la vacía es `[]`. En extracciones, una cita literal por elemento permite comprobarlo en código.
- Si hay razonamiento, el campo va **antes** de la respuesta.
- Define también la forma del error: `{"ok": false, "error": "...", "datos_parciales": {...}}`.
- Pedir al modelo que revise su salida ayuda, pero no sustituye a validar contra el esquema en código.

Detalle: [salida estructurada](https://aelena.com/prompt-eng/02-tecnicas/05-salida-estructurada/).

## Prompt frente a código

Sé honesto sobre lo que un prompt puede garantizar. El prompt **orienta**; el código **garantiza**.

- Validar formato, longitudes, permisos, datos personales y acciones irreversibles: en código, no en el prompt.
- Las defensas contra prompt injection en el prompt reducen el riesgo, no lo eliminan. Un agente no debe combinar contenido no fiable, datos privados y un canal de salida sin confirmación humana.
- Para casos límite (entrada vacía, en otro idioma, enorme, fuera de ámbito, maliciosa), di en el prompt qué hacer y comprueba en código que lo hizo.

Detalle: [casos límite](https://aelena.com/prompt-eng/04-riesgos/04-casos-limite/), [seguridad](https://aelena.com/prompt-eng/04-riesgos/02-seguridad/).

## Diagnóstico: síntoma, causa y arreglo

| Síntoma | Causa probable | Arreglo |
|---|---|---|
| Demasiado larga | Sin límite de longitud | Fijar extensión y decir para qué se usará |
| Superficial | No se pidió profundidad | Pedir detalle, ejemplos o un número de puntos |
| Se va del tema | Instrucción vaga o tareas mezcladas | Concretar objetivo; una petición por prompt |
| Formato equivocado | No se especificó | Estructura exacta o ejemplo de salida |
| Tono equivocado | Sin audiencia ni relación | Decir quién lo lee y qué relación hay |
| Genérica | Falta contexto propio | Datos del caso: sector, cifras, restricciones |
| Distinta cada vez | Sin ejemplos ni plantilla | Few-shot o plantilla fija |
| Ignora una instrucción | Enterrada o en conflicto | Moverla a un sitio visible, quitar la contradicción, explicar el porqué |
| Inventa datos | Se pidieron datos sin fuente | Dar la fuente, permitir "no lo sé", pedir citas |
| Responde a otra pregunta | Petición ambigua | Reformular o pedir que confirme lo entendido |
| Llena de advertencias | Tema delicado sin contexto | Explicar para qué se necesita y quién lo pide |
| Copia el ejemplo al pie de la letra | Un solo ejemplo, o todos iguales | Varios ejemplos distintos; decir qué imitar y qué no |

Detalle: [conversación y feedback](https://aelena.com/prompt-eng/03-patrones/03-conversacion-y-feedback/).

## Antipatrones que hay que señalar

- **Prompt stuffing**: información que no aporta; requisitos que compiten entre sí. Más de cinco requisitos clave es señal de dividir.
- **Contexto dado por hecho**: "lo de antes", "el documento", "el criterio de siempre" sin incluirlo. Prueba: ¿lo entendería una persona lista sin contexto?
- **Pregunta sesgada**: "¿por qué X es lo mejor?". Reformular como comparación neutra.
- **Instrucciones contradictorias**: "breve" y "en detalle".
- **Prompts heredados** con énfasis de modelos antiguos, o cambiar de modelo sin volver a probar.
- **Dictar el paso a paso** a un modelo razonador, o esfuerzo máximo para tareas triviales.
- **"¿Estás seguro?"** como verificación: provoca que el modelo cambie respuestas correctas. Mejor pedir que revise un punto concreto con un criterio.
- **Agentes con demasiadas herramientas o contexto**, ficheros de instrucciones (AGENTS.md, CLAUDE.md) largos o desfasados, o creerse su informe sin comprobarlo.
- **Secretos o datos personales** en el prompt o en la configuración de agentes.
- **Evaluar a ojo con una ejecución**, o con un modelo juez sin calibrar contra una persona.

Detalle: [antipatrones](https://aelena.com/prompt-eng/04-riesgos/03-antipatrones/).

## Antes de entregar

- [ ] Objetivo, público, formato y longitud están claros.
- [ ] Pocos requisitos y sin contradicciones.
- [ ] Todo el contexto necesario está dentro; nada se da por hecho.
- [ ] La pregunta es neutra.
- [ ] Dice qué hacer si falta información o la entrada no encaja.
- [ ] Datos delimitados y referenciados por su nombre.
- [ ] Sin énfasis en mayúsculas ni apelaciones emocionales.
- [ ] Sin secretos ni datos personales innecesarios.
- [ ] Lo que debe garantizarse está en código, no solo en el prompt.
- [ ] Hay casos de prueba, incluidos uno difícil y uno fuera de ámbito.

## Probar un prompt

Para un prompt que se reutiliza, propone una batería pequeña:

- 3 a 5 casos normales y representativos.
- 2 o 3 casos límite: entrada vacía, muy larga, en otro idioma, ambigua.
- 1 o 2 fuera de ámbito o adversarios (intento de cambiar las instrucciones o de extraer el system prompt).
- Para cada caso, qué debe pasar. Ejecutar cada caso más de una vez y repetir la batería al cambiar de modelo.

El prompt está listo cuando cumple de forma consistente en varias ejecuciones y las mejoras ya son marginales. Para un prompt de un solo uso, "bastante bueno" basta.

Detalle: [evaluar y optimizar](https://aelena.com/prompt-eng/06-avanzado/04-evaluacion/), [batería de pruebas](https://aelena.com/prompt-eng/04-riesgos/02-seguridad/#bateria-de-pruebas-para-un-system-prompt), [conjunto de evaluación](https://aelena.com/prompt-eng/ejemplos/datos-y-it/conjunto-de-evaluacion/).
