# Triaje de tickets de soporte

**Técnicas:** few-shot, salida JSON, procesamiento en lote · **Nivel:** intermedio · **Ver:** [zero, one y few-shot](../../02-tecnicas/01-zero-one-few-shot.md), [salida estructurada](../../02-tecnicas/05-salida-estructurada.md)

## Objetivo

Clasificar tickets entrantes por categoría, prioridad y equipo, de forma consistente y procesable.

## Prompt

```text
Clasifica los tickets de soporte de una empresa de software de facturación.

<categorias>
- acceso: problemas de login, contraseñas, permisos
- facturacion: cobros, facturas, planes
- error: fallo del producto
- consulta: cómo hacer algo
- baja: quiere cancelar
</categorias>

<prioridad>
- alta: no puede trabajar, afecta a muchos usuarios, o riesgo de baja
- media: puede trabajar con dificultad
- baja: consulta sin urgencia
</prioridad>

<ejemplos>
Ticket: "No me deja entrar desde esta mañana y tengo que emitir 40 facturas hoy"
{"categoria": "acceso", "prioridad": "alta", "equipo": "soporte_n1", "motivo": "bloqueado con urgencia"}

Ticket: "¿Se puede poner el logo en las facturas?"
{"categoria": "consulta", "prioridad": "baja", "equipo": "soporte_n1", "motivo": "consulta de uso"}

Ticket: "Es la tercera vez que me cobráis dos veces. Si vuelve a pasar me voy"
{"categoria": "facturacion", "prioridad": "alta", "equipo": "facturacion", "motivo": "cobro duplicado recurrente y amenaza de baja"}
</ejemplos>

Clasifica cada ticket de la lista. Devuelve un array JSON, un objeto por ticket, en el mismo orden,
con el campo "id" añadido. Si un ticket encaja en dos categorías, elige la que determina quién
debe resolverlo.

<tickets>
{lista de tickets con id}
</tickets>
```

## Qué observar

- El tercer ejemplo enseña una regla que sería difícil de explicar: la amenaza de baja sube la prioridad aunque el problema sea de facturación.
- El campo "motivo" permite auditar las clasificaciones dudosas.
- Con lotes grandes, la calidad puede caer al final. Prueba lotes de 20 a 50.

## Variaciones

- Añade un campo "sentimiento" y "requiere_respuesta_personal" (sí/no).
- Mide: clasifica a mano 50 tickets y compara con el modelo para saber cuánto acierta.
