# Análisis de escenarios

**Técnicas:** tree of thought, ramas explícitas, señales de seguimiento · **Nivel:** intermedio · **Ver:** [razonamiento](../../02-tecnicas/03-razonamiento.md)

## Objetivo

Explorar varios futuros posibles ante una decisión estratégica, en lugar de una única predicción.

## Prompt

```text
Somos una cadena de 25 gimnasios de gama media en España. Estamos decidiendo si abrir 10
gimnasios más en los próximos dos años.

Desarrolla tres escenarios a tres años vista:
- A: el mercado sigue creciendo como hasta ahora.
- B: los gimnasios de bajo coste capturan buena parte de nuestro segmento.
- C: una recesión reduce el gasto en ocio un 15 %.

Para cada escenario:
1. Cómo evoluciona: demanda, precios, competencia, costes.
2. Qué pasa si abrimos los 10 gimnasios y qué pasa si no abrimos ninguno.
3. Qué señales observables en los próximos 12 meses indicarían que vamos hacia ese escenario.

Después:
4. Evalúa cada opción (abrir 10, abrir 0, una opción intermedia que propongas) en los tres
   escenarios. Presenta una tabla opción por escenario con el resultado cualitativo.
5. Recomienda la opción más robusta, es decir, la que no es desastrosa en ningún escenario, y
   explica qué la haría cambiar.
```

## Qué observar

- La tabla opción por escenario es el corazón del análisis: hace visible qué decisión aguanta en todos los futuros.
- Pedir una opción intermedia suele producir la propuesta más útil (abrir por fases, con hitos de decisión).
- Las señales del punto 3 convierten el análisis en un cuadro de mando.

## Variaciones

- Deja que el modelo proponga los escenarios a partir de las dos incertidumbres principales que identifique.
- Lánzalo en un modelo razonador con esfuerzo alto y compáralo con uno rápido.
