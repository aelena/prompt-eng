# Estrategia de contenidos

**Técnicas:** prompt largo combinando rol, objetivo, audiencia, estructura, ejemplo de estilo y restricciones · **Nivel:** intermedio · **Ver:** [biblioteca de prompts](../../05-practica/01-biblioteca-de-prompts.md)

## Objetivo

Mostrar que un prompt puede ser largo y combinar varias técnicas sin caer en el [prompt stuffing](../../04-riesgos/03-antipatrones.md), siempre que todo esté orientado a la tarea.

## Prompt

```text
Acting as a content strategist, develop a 500-word content marketing strategy for a tech start-up
to increase brand awareness among tech enthusiasts. The strategy should start with the objectives
and then provide specific ideas for blog posts with captivating headlines, captions for viral
social media posts, and concepts for email newsletter blasts. Provide a short rationale for each
suggestion. Use this email subject line as an example of an upbeat and inviting style for the
whole strategy: "Your Gateway to Tech Excellence: [tech start-up's name]." The strategy should
identify opportunities to fill content gaps in this niche without including sales-focused content.
It should be informed by the content marketing of popular tech brands such as Google, Apple, and
Amazon. At the same time, do not mention these brands in the content itself. The content strategy
should avoid jargon while still being professional.
```

## Anatomía

| Elemento | En el prompt |
|---|---|
| Rol | Acting as a content strategist |
| Tarea y longitud | Develop a 500-word content marketing strategy |
| Objetivo y audiencia | Increase brand awareness among tech enthusiasts |
| Estructura | Objectives, then blog posts, social captions, newsletter concepts |
| Justificación | A short rationale for each suggestion |
| Ejemplo de estilo | The email subject line |
| Restricciones | No sales-focused content, don't mention the reference brands, no jargon |
| Referencias | Content marketing of Google, Apple, Amazon |

## Qué observar

- El ejemplo de estilo (una sola línea) influye en el tono de toda la respuesta.
- La restricción "inspírate en estas marcas pero no las menciones" es difícil: comprueba si la cumple.

## Variaciones

- Adáptalo a tu sector y a tu empresa.
- Conviértelo en plantilla con variables: `{rol}`, `{empresa}`, `{audiencia}`, `{n_palabras}`, `{ejemplo_estilo}`.
