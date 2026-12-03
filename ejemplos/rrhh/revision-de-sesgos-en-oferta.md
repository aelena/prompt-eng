# Revisión de sesgos en una oferta de empleo

**Técnicas:** reflection con rúbrica, cambios trazables · **Nivel:** inicial · **Ver:** [verificación y autocrítica](../../02-tecnicas/04-verificacion-y-autocritica.md)

## Objetivo

Detectar en una oferta de empleo el lenguaje que puede excluir candidaturas sin que esa sea la intención.

## Prompt

```text
<oferta>
{texto de la oferta}
</oferta>

Revisa la oferta con esta rúbrica. Para cada punto, cita la frase problemática, explica por qué
puede excluir a parte del público y propón una alternativa.

1. Lenguaje con marca de género ("el candidato ideal", adjetivos estereotipados).
2. Requisitos que no son necesarios para el puesto (años de experiencia inflados, titulaciones no
   imprescindibles).
3. Referencias a edad, directas o indirectas ("joven", "nativo digital", "recién titulado").
4. Expresiones que desaniman a quien no encaja en una cultura concreta ("ambiente de colegas",
   "disponibilidad total").
5. Requisitos de idioma o ubicación más estrictos de lo necesario.
6. Accesibilidad: ¿hay barreras para personas con discapacidad que no estén justificadas?

Después, devuelve la oferta reescrita con los cambios aplicados y una lista de los cambios hechos.
No cambies nada que no esté en la lista de problemas.
```

## Qué observar

- Pedir la cita y la alternativa permite aceptar o rechazar cada cambio uno a uno.
- "No cambies nada que no esté en la lista" evita que el modelo reescriba la oferta entera a su estilo.

## Variaciones

- Pásale la oferta generada con el [asistente de ofertas de empleo](asistente-ofertas-empleo.md).
