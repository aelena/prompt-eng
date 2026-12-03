# Sentimiento de reseñas

**Técnicas:** zero-shot, formato de salida, self-consistency, salida estructurada · **Nivel:** intermedio · **Ver:** [razonamiento](../../02-tecnicas/03-razonamiento.md), [salida estructurada](../../02-tecnicas/05-salida-estructurada.md)

## Objetivo

Clasificar reseñas de producto de forma fiable y en un formato que pueda procesar un programa.

## Prompts

**1. Zero-shot**

```text
Este es el comentario de un usuario sobre un producto: "Estoy encantado con la calidad de este
producto y el servicio al cliente fue excepcional." Indica si el sentimiento del comentario es
positivo, negativo o neutro.
```

**2. Caso ambiguo con formato y razonamiento**

```text
Analiza el sentimiento de la siguiente reseña de producto y clasifícala como POSITIVA, NEGATIVA o
NEUTRA. Indica también una puntuación entre 1 y 5 estrellas. Ejemplo de respuesta: (NEUTRA, 2).
Proporciona una breve explicación de tu razonamiento.

Reseña: "El producto llegó a tiempo y funciona bien, pero el embalaje estaba dañado y el manual de
instrucciones era algo confuso. En general, cumple su función, aunque la experiencia de usuario
deja que desear."

Clasificación:
```

Lánzalo cinco veces (regenerando o en modelos distintos) y anota los resultados.

**3. Salida JSON**

```text
Analiza la reseña y devuelve únicamente un objeto JSON válido, sin texto antes ni después:

{
  "razonamiento": "una o dos frases",
  "sentimiento": "positivo | negativo | neutro",
  "aspectos": ["aspectos del producto mencionados explícitamente"],
  "puntuacion": 1-5,
  "resumen": "menos de 15 palabras"
}

<reseña>
El producto llegó rápido pero la calidad es mediocre para el precio.
</reseña>
```

## Qué observar

- El prompt 1 es trivial: no necesita más.
- En el 2, la puntuación varía más que la etiqueta entre ejecuciones. Es un caso frontera: si las respuestas no coinciden, la reseña merece revisión humana.
- En el 3, el campo `razonamiento` va primero a propósito: el modelo razona antes de decidir. Ponlo al final y compara.
- "Clasificación:" al final del prompt 2 es output priming: empuja al modelo a empezar directamente por la respuesta.

## Variaciones

- Añade tres ejemplos etiquetados (few-shot) con tu criterio para los casos mixtos.
- Procesa diez reseñas en lote y pide un JSON con una lista.
