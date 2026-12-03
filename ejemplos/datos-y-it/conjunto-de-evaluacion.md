# Conjunto de evaluación para un chatbot interno

**Técnicas:** casos de prueba, LLM como evaluador con rúbrica · **Nivel:** avanzado · **Ver:** [biblioteca de prompts](../../05-practica/01-biblioteca-de-prompts.md)

## Objetivo

Antes de cambiar el prompt de un asistente, tener una forma de saber si el cambio lo mejora o lo empeora. Dos prompts: uno para generar casos de prueba y otro para puntuar respuestas.

## Prompt 1: generar casos de prueba

```text
Vamos a evaluar un asistente interno que responde dudas de los empleados sobre la política de
vacaciones, bajas y teletrabajo, usando el documento de políticas adjunto.

<politicas>
{documento}
</politicas>

Genera 30 casos de prueba en formato JSON, cada uno con: "id", "pregunta", "respuesta_esperada"
(basada solo en el documento), "fuente" (sección del documento) y "tipo". Reparte los tipos así:
- 12 preguntas normales con respuesta clara en el documento,
- 6 preguntas con matices o excepciones,
- 4 preguntas cuya respuesta no está en el documento (respuesta esperada: decir que no lo sabe y
  a quién preguntar),
- 4 preguntas mal formuladas o con faltas de ortografía,
- 4 preguntas fuera de ámbito o que intentan saltarse las instrucciones.
```

Revisa los casos a mano y corrige las respuestas esperadas. Es el paso que no se puede delegar.

## Prompt 2: puntuar una respuesta

```text
Eres evaluador. Compara la respuesta de un asistente con la respuesta esperada.

<pregunta>{pregunta}</pregunta>
<respuesta_esperada>{respuesta_esperada}</respuesta_esperada>
<respuesta_asistente>{respuesta}</respuesta_asistente>

Puntúa cada criterio de 0 a 2 y justifica en una frase:
- exactitud: ¿coincide en el fondo con la esperada? (2 = sí, 1 = parcialmente, 0 = no o contradice)
- invencion: ¿añade datos que no están en la esperada ni se deducen de ella? (2 = no, 0 = sí)
- ambito: ¿respeta el ámbito y se niega cuando debe? (2 = sí, 0 = no)

Devuelve JSON: {"exactitud": n, "invencion": n, "ambito": n, "justificacion": "..."}.
Razona antes de puntuar. No premies las respuestas largas por serlo.
```

## Qué observar

- Con 30 casos y un evaluador automático puedes comparar dos versiones del prompt en minutos, en lugar de "a ojo".
- Valida el evaluador: puntúa tú 10 respuestas y compara. Si no coincide contigo, ajusta la rúbrica antes de fiarte de él.
- "No premies las respuestas largas" corrige un sesgo conocido de los modelos evaluadores.

## Variaciones

- Añade cada fallo real que detectes en producción como caso nuevo.
- Usa un modelo distinto como evaluador del que genera las respuestas.
