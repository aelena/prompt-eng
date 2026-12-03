# Artículo de base de conocimiento a partir de tickets resueltos

**Técnicas:** síntesis de varias fuentes, plantilla, anonimización · **Nivel:** intermedio · **Ver:** [trabajar con documentos](../../05-practica/02-trabajar-con-documentos.md)

## Objetivo

Convertir varios tickets resueltos sobre el mismo problema en un artículo de ayuda que evite tickets futuros.

## Prompt

```text
<tickets_resueltos>
<ticket id="4521">
{conversación completa con la solución}
</ticket>
<ticket id="4588">
...
</ticket>
<ticket id="4602">
...
</ticket>
</tickets_resueltos>

Estos tickets tratan del mismo problema. Escribe un artículo para la base de conocimiento
pública con esta estructura:

# Título en forma de pregunta, como la escribiría un cliente
## Síntomas (cómo lo describe el cliente, con sus palabras)
## Causa (en una o dos frases, sin jerga interna)
## Solución (pasos numerados)
## Si no funciona (qué hacer y cómo contactar)

Reglas:
- Elimina cualquier dato personal: nombres, correos, teléfonos, números de cliente.
- Si los tickets dan soluciones distintas, incluye la que funcionó en más casos y menciona la
  alternativa.
- No incluyas pasos que solo pueda hacer el equipo de soporte.
- Al final, fuera del artículo, lista los ids de los tickets usados y cualquier contradicción
  entre ellos.
```

## Qué observar

- "Síntomas con las palabras del cliente" mejora que el artículo aparezca en las búsquedas de la ayuda.
- La lista de contradicciones fuera del artículo es para el equipo: suele destapar que cada agente resolvía el problema de una forma.

## Variaciones

- Pide también tres variantes del título para probar cuál busca la gente.
