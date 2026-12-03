# Evaluación de proveedores con matriz ponderada

**Técnicas:** criterios explícitos, cálculo verificable, self-consistency · **Nivel:** intermedio · **Ver:** [razonamiento](../../02-tecnicas/03-razonamiento.md)

## Objetivo

Comparar ofertas de proveedores con criterios y pesos fijados de antemano, de forma que la recomendación sea trazable.

## Prompt

```text
Estamos eligiendo proveedor de transporte refrigerado.

<criterios>
Criterio                         | Peso
Precio por palé                  | 30 %
Cumplimiento de plazos (histórico)| 25 %
Cobertura geográfica             | 15 %
Trazabilidad de temperatura      | 20 %
Condiciones de pago              | 10 %
</criterios>

<ofertas>
{pega aquí las tres ofertas o sus datos clave}
</ofertas>

1. Puntúa cada proveedor de 1 a 5 en cada criterio. Justifica cada puntuación con el dato de la
   oferta en que te basas. Si falta el dato, puntúa 1 y escribe "dato no aportado".
2. Calcula la puntuación ponderada mostrando la operación.
3. Indica qué proveedor gana y si el resultado es robusto: ¿cambiaría si el precio pesara un 20 %
   y la trazabilidad un 30 %?
4. Lista los riesgos del ganador que conviene cubrir en el contrato.
```

## Qué observar

- Fijar pesos y escala antes evita que el modelo decida primero y justifique después.
- El análisis de sensibilidad del punto 3 muestra si la decisión depende de un peso discutible.
- Lánzalo dos o tres veces: si las puntuaciones bailan mucho, los datos de las ofertas no bastan para decidir.

## Variaciones

- Pide que proponga los criterios y pesos antes de darle las ofertas, y discútelos con él.
