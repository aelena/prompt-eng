# Eslogan y declaración de misión

**Técnicas:** system prompt, comparación de modelos · **Nivel:** inicial · **Ver:** [parámetros del modelo](../../01-fundamentos/06-parametros-del-modelo.md)

## Objetivo

Lanzar el mismo encargo creativo contra varios modelos y comparar.

## Prompts

```text
SYSTEM: You are a clever copywriter assistant.

USER: Write a compelling tagline for a company offering sustainability consulting and carbon
footprint audits in the film and events industry.
```

```text
Write a mission statement for a company offering sustainability consulting and carbon footprint
audits in the film and events industry.
```

Y cambiando el sector:

```text
Write a compelling tagline for a company offering sustainability consulting and carbon footprint
audits in the oil, gas and chemicals industry.
```

## Ejemplo de resultados (modelos de 2024)

| Modelo | Eslogan (petróleo, gas y química) |
|---|---|
| gpt-3.5-turbo-0125 | "Empowering the Energy Sector to Achieve Environmental Excellence with Our Sustainable Solutions" |
| gpt-3.5-turbo-16k | "Leading the Way to a Greener Future: Empowering the Oil, Gas, and Chemicals Industry to Minimize Carbon Footprints and Maximize Sustainability" |

## Qué observar

- Los dos eslóganes son demasiado largos para ser eslóganes y abusan de "empowering". Un prompt sin restricciones produce el texto más previsible.
- Repite hoy la prueba con modelos actuales y compara.

## Variaciones

- Añade restricciones: "máximo 6 palabras", "sin las palabras empower, sustainable ni future".
- Pide diez opciones y después que elija las tres mejores explicando por qué ([self-assessment](../../02-tecnicas/04-verificacion-y-autocritica.md)).
