# Dónde estamos en 2026

Antes de entrar en la guía, una pausa para situarse. Esta guía nació en 2024, con el material de un curso de IA generativa, y en dos años el trabajo con modelos de lenguaje ha cambiado bastante. No tanto en lo esencial como en dónde está la dificultad.

## Lo que ha cambiado

- **Los trucos ya no hacen falta.** "Piensa paso a paso", prometer una propina, amenazar, repetir una instrucción en mayúsculas: los modelos actuales entienden la intención y razonan solos. Algunos de esos trucos hoy empeoran el resultado. Ver la [revisión de técnicas discutidas](02-tecnicas/07-tecnicas-discutidas.md).
- **Los modelos razonan.** Los modelos razonadores planifican y se corrigen antes de responder. Se les explica el objetivo y los criterios, no el procedimiento. Ver [modelos razonadores](06-avanzado/01-modelos-razonadores.md).
- **El prompt es una parte del contexto.** En un asistente con documentos, memoria y herramientas, la respuesta depende tanto de lo que hay alrededor del prompt como del prompt. Decidir qué entra y en qué orden es *context engineering*. Ver [context engineering](06-avanzado/02-context-engineering.md).
- **Los modelos trabajan solos.** Los agentes encadenan decenas de pasos, usan herramientas y actúan sobre ficheros, correos o bases de datos antes de que nadie mire. Un encargo ambiguo en un chat da una respuesta floja; el mismo encargo a un agente puede costar una tarde de trabajo deshecho. Ver [agentes y herramientas](06-avanzado/03-agentes-y-herramientas.md).
- **Las instrucciones viven en ficheros.** System prompts por capas, `AGENTS.md`, skills, instrucciones de proyecto: los prompts importantes ya no se escriben en una caja de chat sino que se versionan, se revisan y se mantienen como el código.
- **Hay que medir.** Un prompt que se reutiliza necesita casos de prueba, y un cambio de modelo es un cambio de prompt aunque no hayas tocado el texto. Ver [evaluar y optimizar](06-avanzado/04-evaluacion.md).
- **Imágenes, documentos y audio** son entrada habitual, y generar imágenes se hace con frases completas, no con listas de palabras clave. Ver [imágenes, documentos y audio](06-avanzado/05-multimodal.md).

## Lo que sigue igual

Casi todo lo que hace que un prompt funcione no ha cambiado, y probablemente no cambiará con el próximo modelo:

- **Decir qué quieres, para quién y para qué.** El modelo no lee la mente; lo que no dices, lo decide él. Ver [anatomía de un prompt](01-fundamentos/02-anatomia-de-un-prompt.md).
- **Dar el contexto que no puede deducir.** Ver [principios básicos](01-fundamentos/04-principios-basicos.md).
- **Separar instrucciones de datos.** Ver [delimitadores y formato](01-fundamentos/05-delimitadores-y-formato.md).
- **Enseñar con ejemplos** cuando el formato o el criterio son difíciles de describir. Ver [few-shot](02-tecnicas/01-zero-one-few-shot.md).
- **Pedir una salida que se pueda comprobar** y comprobarla con código. Ver [salida estructurada](02-tecnicas/05-salida-estructurada.md).
- **Desconfiar de lo que suena bien.** Los modelos se equivocan con la misma seguridad con la que aciertan. Ver [alucinaciones](04-riesgos/01-alucinaciones.md).

Lo que ha cambiado es la escala: esos mismos principios se aplican ahora a encargos de horas, a contextos de cientos de páginas y a sistemas que actúan solos. Un fallo de claridad que antes costaba un mensaje de corrección ahora puede costar mucho más.

## Por dónde empezar

**Si usas un asistente de chat en tu trabajo:** [anatomía de un prompt](01-fundamentos/02-anatomia-de-un-prompt.md), [principios básicos](01-fundamentos/04-principios-basicos.md), [conversación y feedback](03-patrones/03-conversacion-y-feedback.md) y [trabajar con documentos](05-practica/02-trabajar-con-documentos.md). Después, los [ejemplos](ejemplos/README.md) de tu área.

**Si construyes aplicaciones con modelos:** [system prompts por capas](01-fundamentos/03-mensajes-y-system-prompt.md), [salida estructurada](02-tecnicas/05-salida-estructurada.md), [casos límite](04-riesgos/04-casos-limite.md), [seguridad](04-riesgos/02-seguridad.md), [context engineering](06-avanzado/02-context-engineering.md) y [evaluar y optimizar](06-avanzado/04-evaluacion.md). Y los [notebooks](notebooks/README.md), para verlo funcionando.

**Si trabajas con agentes:** [agentes y herramientas](06-avanzado/03-agentes-y-herramientas.md), los ejemplos de [agentes](ejemplos/agentes/encargo-a-un-agente.md) y de [contexto](ejemplos/contexto/resumen-de-traspaso.md), y los notebooks del [agente con herramientas](notebooks/05-agente-con-herramientas.ipynb) y del [contexto seleccionado](notebooks/06-contexto-seleccionado.ipynb). Antes de dar acceso a nada importante, [seguridad](04-riesgos/02-seguridad.md) y los [antipatrones de 2026](04-riesgos/03-antipatrones.md#antipatrones-de-2026).

**Si vienes de 2024 y quieres saber qué ha caducado:** [técnicas discutidas](02-tecnicas/07-tecnicas-discutidas.md#revision-a-finales-de-2026) y [modelos razonadores](06-avanzado/01-modelos-razonadores.md).

## Una advertencia sobre esta guía

Los ejemplos de la guía se probaron sobre todo en 2024, con GPT-4o y otros modelos de entonces. Las técnicas siguen valiendo, pero los resultados con un modelo actual serán distintos, casi siempre mejores. Los notebooks y los ejemplos de agentes y contexto son de finales de 2026. Y esta página también caducará: si lees esto en 2028, desconfía de ella.
