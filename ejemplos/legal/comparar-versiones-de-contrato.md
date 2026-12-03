# Comparar dos versiones de un contrato

**Técnicas:** chaining, documentos etiquetados, foco en lo material · **Nivel:** intermedio · **Ver:** [batch y chaining](../../02-tecnicas/02-batch-y-chaining.md)

## Objetivo

Recibir una contrapropuesta y saber en cinco minutos qué ha cambiado y qué importa, sin perderse en cambios de redacción.

## Prompts

**Paso 1. Inventario de cambios**

```text
<version id="v1" origen="nuestra propuesta">
{texto}
</version>

<version id="v2" origen="contrapropuesta del proveedor">
{texto}
</version>

Lista todos los cambios de v1 a v2, cláusula por cláusula. Para cada uno: número de cláusula,
texto en v1, texto en v2, tipo de cambio (añadido / eliminado / modificado). Incluye también los
cambios de redacción, pero márcalos como "forma".
```

**Paso 2. Lo que importa**

```text
De la lista anterior, descarta los cambios de forma. Para los cambios de fondo:
- explica en lenguaje llano qué significan en la práctica para nosotros,
- valora si nos favorecen, nos perjudican o son neutros,
- propón una respuesta: aceptar, rechazar o contrapropuesta con texto concreto.

Ordena de mayor a menor impacto.
```

## Qué observar

- Separar inventario y valoración reduce los cambios que se escapan: en un solo paso el modelo tiende a resumir y saltarse cosas.
- Si tienes la herramienta de comparar documentos de Word, úsala para el paso 1 y pega el resultado: es más fiable que el modelo para detectar diferencias literales.

## Variaciones

- Pide un correo para el proveedor con vuestra posición sobre los tres cambios principales.
