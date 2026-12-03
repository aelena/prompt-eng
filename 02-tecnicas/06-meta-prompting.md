# Meta-prompting

Usar el modelo para escribir, mejorar o analizar prompts. Los modelos actuales son buenos redactores de prompts, a menudo mejores que nosotros en el primer intento, porque son exhaustivos y no dan nada por sabido.

## Generar un prompt desde cero

```text
Quiero un prompt para que un asistente redacte ofertas de empleo para una empresa de software.
Antes de escribirlo, hazme las preguntas que necesites sobre el tono, el público, la estructura
de la oferta y lo que debe evitar. Cuando tengas la información, escribe el prompt completo con
secciones delimitadas.
```

El paso de las preguntas es lo que marca la diferencia: obliga a hacer explícito lo que tenías en la cabeza.

## Mejorar un prompt existente

```text
Este es un prompt que uso para resumir actas de reunión. Los resúmenes salen demasiado largos y a
veces mezclan decisiones con temas solo comentados.

<prompt_actual>
...
</prompt_actual>

Analiza por qué puede estar fallando y propón una versión mejorada. Explica cada cambio.
```

Da siempre el **síntoma** concreto. "Mejora este prompt" sin más produce cambios cosméticos.

## Ingeniería inversa

Dale al modelo un texto que te gusta y pídele el prompt que lo habría generado:

```text
Este es un texto que me gustaría poder reproducir con otros temas. Escribe el prompt que lo
habría generado: tono, estructura, longitud, audiencia y cualquier rasgo de estilo que observes.

<texto>
...
</texto>
```

## Reelaborar desde perspectivas distintas

```text
Reescribe este prompt para que la respuesta esté pensada para un director general. Después,
otra versión para un product manager, y otra para el cliente final.
```

Útil para ver qué asunciones del prompt original dependían de un público concreto.

## Flujo de trabajo recomendado

1. Escribe tú una primera versión, aunque sea tosca.
2. Pide al modelo que te haga preguntas y que la mejore.
3. Prueba la versión mejorada con varios casos reales.
4. Vuelve al modelo con los fallos concretos que veas.
5. Guarda la versión buena en tu [biblioteca de prompts](../05-practica/01-biblioteca-de-prompts.md).

## Errores comunes

- Aceptar el prompt generado sin probarlo. Un prompt largo y bien redactado no es necesariamente un prompt que funcione.
- Prompts inflados: el modelo tiende a añadir secciones, matices y advertencias que no hacen falta. Recorta.
- Pedir mejoras sin decir qué falla.

## Cuándo no usarlo

Para tareas de una sola vez y sencillas, escribir el prompt directamente es más rápido. El meta-prompting compensa cuando el prompt se va a reutilizar o cuando no consigues el resultado tras un par de intentos.

Algunas plataformas ofrecen generadores y mejoradores de prompts integrados (por ejemplo, en la consola de Anthropic o en el playground de OpenAI). Hacen esto mismo de forma guiada.
