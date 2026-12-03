# Redactar un procedimiento a partir de una explicación desordenada

**Técnicas:** interacción invertida, plantilla de salida · **Nivel:** inicial · **Ver:** [patrones de interacción](../../03-patrones/02-patrones-de-interaccion.md)

## Objetivo

Convertir lo que alguien sabe hacer, explicado de palabra o en notas sueltas, en un procedimiento operativo que otra persona pueda seguir.

## Prompt

```text
Quiero documentar un procedimiento de trabajo. Te lo voy a contar como me salga, desordenado.

Antes de redactar nada, hazme preguntas, de una en una, hasta que tengas claro:
- el objetivo del procedimiento y cuándo se aplica,
- quién lo hace y qué permisos o herramientas necesita,
- los pasos en orden, incluidos los que doy por obvios,
- qué puede salir mal en cada paso y qué hacer entonces,
- cómo se sabe que se ha hecho bien.

Cuando tengas suficiente información, dímelo y redacta el procedimiento con esta estructura:

1. Objetivo y alcance
2. Responsable
3. Requisitos previos
4. Pasos numerados (un verbo en imperativo al inicio de cada paso)
5. Incidencias habituales y cómo resolverlas
6. Comprobación final

Mi explicación: {pega aquí las notas o la transcripción}
```

## Qué observar

- Las preguntas sacan a la luz los pasos "obvios" que el experto omite y que son justo los que necesita quien empieza.
- Una pregunta cada vez hace la conversación manejable; si pides todas de golpe, salen veinte y se contestan mal.

## Variaciones

- Pide después una versión resumida en formato lista de comprobación para imprimir.
- Pide que señale los pasos que podrían automatizarse.
