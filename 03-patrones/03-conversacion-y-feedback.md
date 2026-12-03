# Conversación y feedback

No te limites a preguntas sueltas: puedes mantener una conversación. Los modelos actuales sostienen mucho contexto antes de perder el hilo. Lo importante es tener claro a dónde quieres llevar la conversación y guiarla.

## Llevar la conversación

**Empieza con una indicación clara y concisa.** Un arranque enfocado define el propósito de la conversación y la mantiene en el rumbo.

**Pide que amplíe.** "Explícalo con más detalle", "profundiza en el punto 3", "dame ejemplos de...". Sirve para obtener más detalle o para entrar en temas relacionados que no habías pensado. También es el momento de aportar contexto o ejemplos adicionales.

**Cuida el tono y el lenguaje.** Sé preciso y usa el vocabulario técnico correcto. Un lenguaje claro, respetuoso y profesional da mejores resultados que uno vago o descuidado. Vigila también la ortografía y la sintaxis.

**Mantén el control.** Puedes decirle que reoriente sus respuestas, que sea más breve, que no explore un tema. Si la conversación se desvía, reconduce con una pregunta de seguimiento.

## Dar feedback al modelo

- Pide que aclare ambigüedades o detalle un punto: "¿puedes desarrollar el punto 2?".
- Pide perspectivas distintas: "reelabóralo desde el punto de vista del cliente", "hazlo de abogado del diablo", "busca los problemas de este enfoque".
- Sugiere un enfoque: histórico, científico, económico, filosófico.
- Corrige los errores factuales dando la fuente: un enlace, un adjunto, el texto copiado o simplemente diciéndoselo.
- Pide que reescriba en otro registro: más formal, más actual, más breve.
- Pide que señale las limitaciones de su respuesta o de su conocimiento.
- Pide que genere preguntas adicionales para profundizar en el tema.

Y cuando una respuesta sea buena, dilo y explica por qué: precisión, tono, estilo, originalidad. Ese feedback queda en el contexto y orienta las respuestas siguientes de la conversación.

## Cuándo empezar de cero

Las conversaciones largas acumulan ruido: intentos fallidos, correcciones, cambios de rumbo. Todo sigue en el contexto y sigue influyendo. Si notas que el modelo arrastra errores o mezcla instrucciones viejas con nuevas:

1. Pide un resumen del estado actual: "resume lo que hemos decidido hasta ahora y lo que queda pendiente".
2. Abre una conversación nueva.
3. Pega el resumen y continúa desde ahí.

Suele dar mejores resultados que seguir corrigiendo una conversación larga.

## Si la respuesta no convence: primero, lo barato

Cuando una respuesta no sirve, la tentación es reescribir el prompt entero. Antes, sube esta escalera de menos a más esfuerzo. Cada peldaño cuesta segundos y, además de arreglar, te dice algo sobre dónde está el problema:

| Paso | Qué haces | Si funciona, significa que... |
|---|---|---|
| 1. Regenerar | Pides otra respuesta al mismo prompt | El prompt estaba bien; fue mala suerte del muestreo |
| 2. Editar tu mensaje | Corriges el mensaje original en lugar de añadir "no, así no" debajo | El fallo era tu petición, y las correcciones acumuladas estaban estorbando |
| 3. Conversación nueva | Empiezas de cero con el mismo prompt | La conversación arrastraba ruido de intentos anteriores |
| 4. Otro modelo | Lanzas lo mismo en otro modelo, o en uno más capaz | La tarea pedía más capacidad, o ese modelo tiene un punto débil ahí |
| 5. Cambiar el prompt | Solo ahora: diagnostica y cambia una cosa | El problema es del prompt (ver la tabla siguiente) |

Dos consejos sobre esta escalera:

- **Regenera dos o tres veces, no diez.** Si después de tres intentos el fallo se repite, no es mala suerte: es el prompt o el modelo.
- **Si el prompt se va a reutilizar, no te quedes en el peldaño 1.** Que una regeneración salga bien no arregla el prompt: el fallo volverá en una de cada pocas ejecuciones. Para un prompt de un solo uso, en cambio, regenerar es a menudo la solución más rápida.

Si el problema se repite, el fallo está en el prompt. Toca diagnosticar.

## Diagnóstico: síntoma, causa y arreglo

La mayoría de las respuestas fallidas encajan en unos pocos síntomas, y cada síntoma suele tener una causa típica en el prompt:

| Síntoma | Causa probable | Arreglo |
|---|---|---|
| Demasiado larga | No hay límite de longitud | Fija palabras, frases o párrafos; di para qué se va a usar |
| Demasiado corta o superficial | No se pidió profundidad | Pide detalle, ejemplos o un número de puntos concreto |
| Se va del tema | Instrucción vaga o varias peticiones mezcladas | Concreta el objetivo; una petición por prompt |
| Formato equivocado | No se especificó | Da la estructura exacta o un ejemplo de salida |
| Tono equivocado | No se dijo la audiencia ni la relación | Indica quién lo lee y qué relación tienes con esa persona |
| Genérica, de manual | Falta contexto propio | Añade datos de tu caso: sector, cifras, restricciones, lo que ya has probado |
| Distinta cada vez | Sin ejemplos ni plantilla | Añade ejemplos (few-shot) o una plantilla fija |
| Ignora una instrucción | Instrucción enterrada o en conflicto con otra | Muévela a un sitio visible, quita la contradicción, explica el porqué |
| Inventa datos | Se pidieron datos sin dar la fuente | Aporta la fuente, permite "no lo sé", pide citas (ver [alucinaciones](../04-riesgos/01-alucinaciones.md)) |
| Responde a otra pregunta | Petición ambigua | Reformula, o pide que confirme lo que ha entendido antes de responder |
| Llena de advertencias y rodeos | Tema percibido como delicado sin contexto | Explica para qué lo necesitas y quién eres |

El arreglo de la primera columna casi nunca es "insistir": es dar al modelo la información que le faltaba para hacerlo bien.

## Iterar con método

**Un cambio cada vez.** Si cambias cinco cosas y mejora, no sabes cuál ayudó; si empeora, no sabes cuál estropeó. Una secuencia típica:

1. Añadir el límite de longitud.
2. Fijar el formato.
3. Añadir un ejemplo.
4. Ajustar el tono.

**Apunta lo que pruebas.** Cada versión, qué cambiaste y qué pasó. Parece excesivo hasta que vuelves al prompt tres semanas después (ver [biblioteca de prompts](../05-practica/01-biblioteca-de-prompts.md)).

**Pide ayuda al propio modelo.** Enséñale el prompt, la respuesta y lo que esperabas:

```text
Usé este prompt:
<prompt>...</prompt>

Obtuve esta respuesta:
<respuesta>...</respuesta>

Quería algo más [describe la diferencia: más concreto, más corto, con datos de mi sector...].
¿Qué cambiarías del prompt y por qué?
```

Ver más en [meta-prompting](../02-tecnicas/06-meta-prompting.md).

## Fallos típicos según la tarea

| Tarea | Cómo suele fallar | Qué suele arreglarlo |
|---|---|---|
| Redacción | Genérica, sin voz propia | Un ejemplo de tu estilo, palabras prohibidas, audiencia concreta |
| Código | No funciona en tu entorno, o funciona pero con mal diseño | Versiones y entorno exactos; restricciones de diseño y casos a cubrir |
| Análisis | Superficial, una lista de obviedades | Un marco de análisis (DAFO, causas raíz), varias perspectivas, una plantilla |
| Preguntas y respuestas | Demasiado escueta o demasiado larga, sin fuentes | Nivel de detalle, si quieres fuentes, qué hacer si no está seguro |

## Cuándo parar

Un prompt está listo cuando la salida cumple los requisitos de forma consistente en varias ejecuciones, los casos raros se tratan como esperas, el formato es fiable y las mejoras ya son marginales. Sigue iterando si la salida cambia mucho de una ejecución a otra, si algún requisito crítico falla o si solo lo has probado con dos o tres entradas.

Para un prompt de un solo uso, "bastante bueno" es suficiente. Para uno que se va a reutilizar, merece la pena una batería de casos de prueba (ver [casos límite](../04-riesgos/04-casos-limite.md)).

Ver una iteración completa, versión a versión, en [`ejemplos/producto/iterar-un-prompt.md`](../ejemplos/producto/iterar-un-prompt.md).
