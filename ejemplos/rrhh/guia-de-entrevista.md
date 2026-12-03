# Guía de entrevista estructurada

**Técnicas:** plantilla, rúbricas de puntuación, criterios explícitos · **Nivel:** intermedio · **Ver:** [anatomía de un prompt](../../01-fundamentos/02-anatomia-de-un-prompt.md)

## Objetivo

Preparar una entrevista por competencias en la que todos los entrevistadores pregunten lo mismo y puntúen con el mismo criterio.

## Prompt

```text
Eres especialista en selección por competencias.

<puesto>
{descripción del puesto o la oferta}
</puesto>

<competencias>
1. Orientación al cliente
2. Resolución de problemas
3. Trabajo en equipo
4. {competencia técnica específica}
</competencias>

Para cada competencia:
- Dos preguntas de comportamiento (formato "cuéntame una situación en la que...").
- Repreguntas para profundizar si la respuesta es vaga.
- Una rúbrica de puntuación de 1 a 4 con la descripción de cómo suena una respuesta de cada
  nivel. Que la diferencia entre niveles sea observable, no "bien" frente a "muy bien".

Reglas:
- Ninguna pregunta sobre edad, estado civil, hijos, salud, religión, origen o cualquier otro dato
  que no deba usarse en una selección.
- Duración total de la entrevista: 45 minutos. Indica el tiempo por bloque.
```

## Qué observar

- Las rúbricas con niveles observables son la parte más valiosa: reducen la subjetividad entre entrevistadores.
- La regla de preguntas prohibidas actúa como filtro; revisa igualmente el resultado.

## Variaciones

- Pide un caso práctico de 15 minutos para la competencia técnica, con su solución de referencia.
- Pide la hoja de puntuación en formato tabla para imprimir.
