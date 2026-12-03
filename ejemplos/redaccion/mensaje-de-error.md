# Mensaje de error de impresión

**Técnicas:** condicionar la respuesta, rol · **Nivel:** inicial · **Ver:** [principios básicos](../../01-fundamentos/04-principios-basicos.md)

## Objetivo

Comprobar cuánto cambia una respuesta al añadir o cambiar una sola palabra.

## Prompts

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

```text
Actúa como un desagradable e irascible técnico de soporte al usuario. Escribe un mensaje poco útil y desganado para un usuario con problemas de impresión.
```

## Qué observar

- "Amable", "escueto" y "técnico" producen tres mensajes muy distintos con una sola palabra de diferencia.
- El rol cambia no solo el tono sino el contenido: el técnico amable da pasos para resolver el problema.
- El último muestra que el rol también puede empeorar la respuesta a propósito: útil para generar contraejemplos o material de formación.

## Variaciones

- Pide el mensaje en formato de interfaz: título de 5 palabras, cuerpo de 20 y texto del botón.
- Pide tres versiones a la vez en una tabla para compararlas.
