# Resumen de un libro

**Técnicas:** anatomía del prompt, seguimiento, system prompt · **Nivel:** inicial · **Ver:** [anatomía de un prompt](../../01-fundamentos/02-anatomia-de-un-prompt.md)

## Objetivo

Ver cómo cambia la respuesta al añadir, una a una, las partes de un prompt: tarea, contexto, datos de entrada, indicador de salida y rol.

## Prompts

**1. Solo la tarea**

```text
Escribe un resumen del libro "1984"
```

**2. Tarea, contexto, foco y longitud**

```text
Escribe un resumen del libro "1984", de George Orwell, donde describe una sociedad totalitaria y
distópica donde el "Gran Hermano" vigila y controla cada aspecto de la vida de las personas.
Enfócate en los temas de vigilancia, control gubernamental y resistencia individual. Por favor,
asegúrate de que el resumen no exceda de 300 palabras.
```

**3. Sinopsis con crítica literaria**

```text
Escribe una sinopsis detallada del libro "1984" de George Orwell. Enfócate en los temas de
vigilancia, control gubernamental y resistencia individual. Al final de la sinopsis incluye las
principales tesis de la crítica literaria publicada sobre esta novela.
```

Seguimiento en la misma conversación:

```text
Ahonda en la perspectiva crítica. Por ejemplo, tanto por qué se considera una novela visionaria
como las críticas negativas.
```

**4. Con rol y propósito**

```text
SYSTEM: You are an English literature professor and literary critic.

USER: Write a long summary of 1984, by George Orwell. I am teaching a class on it and I need to
focus on the description of the totalitarian society where every aspect of people's lives is
monitored at all times. Focus on the topics of government surveillance and control, thought
control and individual resistance. Also include notes on the main critical studies on the novel.
```

## Qué observar

- La versión 1 da un resumen genérico de longitud arbitraria.
- La 2 se ajusta a los temas y a la longitud.
- La 3 añade una capa de análisis que no aparece si no se pide.
- La 4 cambia el registro: vocabulario académico, estructura de clase, referencias críticas. Comprueba que esas referencias existen (ver [alucinaciones](../../04-riesgos/01-alucinaciones.md)).

## Variaciones

- Repítelo con tu novela favorita.
- Cambia la audiencia: para un club de lectura, para alumnos de 4.º de ESO, para alguien que no lo va a leer y quiere saber de qué va.
