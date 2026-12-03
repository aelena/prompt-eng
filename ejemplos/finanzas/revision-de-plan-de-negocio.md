# Revisión de hipótesis de un plan de negocio

**Técnicas:** reflection con rúbrica, rol crítico · **Nivel:** intermedio · **Ver:** [verificación y autocrítica](../../02-tecnicas/04-verificacion-y-autocritica.md)

## Objetivo

Usar el modelo como un director financiero escéptico que revisa las hipótesis de un plan antes de que lo vea un comité de inversión.

## Prompt

```text
Actúa como director financiero con 20 años de experiencia evaluando planes de negocio para un
comité de inversión. Tu trabajo es encontrar debilidades, no animar.

<plan>
{pega aquí el plan o su resumen con las cifras clave}
</plan>

Revisa el plan contra esta rúbrica. Para cada punto: valoración (sólido / discutible / débil),
la cita del plan en que te basas y qué dato pedirías para quedarte tranquilo.

1. Crecimiento de ingresos: ¿es coherente con el tamaño del mercado y la capacidad comercial?
2. Precio y margen: ¿están justificados frente a la competencia?
3. Costes: ¿falta alguna partida típica del sector?
4. Capital circulante y caja: ¿se ha modelizado el plazo de cobro y pago?
5. Hipótesis implícitas: ¿qué se da por supuesto sin decirlo?
6. Escenario pesimista: ¿qué pasa si las ventas son un 30 % menores?

Termina con las tres preguntas más incómodas que haría el comité.
```

## Qué observar

- "Tu trabajo es encontrar debilidades, no animar" contrarresta la tendencia del modelo a ser complaciente.
- Pedir la cita del plan en cada punto evita críticas genéricas que valdrían para cualquier plan.
- El punto 5, hipótesis implícitas, suele ser el más valioso.

## Variaciones

- Lánzalo en una conversación nueva (o en otro modelo) distinta de la que redactó el plan, para que no defienda su propio trabajo.
- Pide después que reescriba las secciones débiles.
