# Descripciones de producto en lote

**Técnicas:** batch prompting, audiencia, restricciones · **Nivel:** inicial · **Ver:** [batch y chaining](../../02-tecnicas/02-batch-y-chaining.md)

## Objetivo

Generar varias descripciones de producto de una vez y ver el efecto de definir audiencia, estilo y objetivo.

## Prompts

**1. Básico**

```text
For each of the following create a short attractive product description:

- blue cotton t-shirt with a graphic print.
- pair of black leather boots with zippers.
- silver metal necklace with a pendant.
- wooden coffee table with a glass top.
- pink floral dress with ruffles.

Constraints: Make sure that the description is short and consists of a maximum of 50 words.
```

**2. Con audiencia, estilo y llamada a la acción**

```text
For each of the following create a short attractive product description using cool and modern
language that appeals to well-off young urbanites:

- blue cotton t-shirt with a graphic print.
- pair of black leather boots with zippers.
- silver metal necklace with a pendant.
- wooden coffee table with a glass top.
- pink floral dress with ruffles.

Constraints: Make sure that the description is short, prompts the reader to action and consists
of a maximum of 50 words.
```

## Qué observar

- En el lote, las descripciones tienden a repetir estructura. Es el precio de la velocidad.
- La segunda versión cambia vocabulario y añade una invitación a comprar en cada descripción.
- Cuenta las palabras: los límites se suelen respetar de forma aproximada, no exacta.

## Variaciones

- Pide que cada descripción tenga una estructura distinta para combatir la repetición.
- Añade un ejemplo de descripción de tu marca (one-shot) para fijar la voz.
- Pide salida en tabla con columnas `producto | descripción | palabras`.
