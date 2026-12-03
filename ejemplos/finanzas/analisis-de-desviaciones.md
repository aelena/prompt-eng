# Análisis de desviaciones presupuestarias

**Técnicas:** datos delimitados, razonamiento antes de concluir, audiencia ejecutiva · **Nivel:** intermedio · **Ver:** [delimitadores y formato](../../01-fundamentos/05-delimitadores-y-formato.md), [razonamiento](../../02-tecnicas/03-razonamiento.md)

## Objetivo

Pasar de una tabla de real frente a presupuesto a una explicación de **por qué** se mueven las cifras, lista para dirección. El modelo es bueno redactando; el riesgo está en que invente causas o haga mal las cuentas.

## Prompt

```text
Eres analista financiero de control de gestión en una empresa de distribución. Preparas el
comentario mensual de desviaciones para el comité de dirección.

<datos>
Partida              | Presupuesto | Real    | Mes anterior
Ventas               | 1.200.000   | 1.085.000 | 1.150.000
Coste de ventas      | 780.000     | 731.000   | 748.000
Personal             | 210.000     | 226.000   | 209.000
Transporte           | 64.000      | 79.500    | 66.000
Marketing            | 45.000      | 21.000    | 44.000
</datos>

<contexto>
- En marzo se perdió un cliente de la zona norte (unos 90.000 euros/mes).
- Subió el gasóleo un 12 % desde febrero.
- Se contrataron tres personas de almacén por adelantado para la campaña de verano.
- La campaña de marketing de primavera se retrasó a abril.
</contexto>

Tareas:
1. Calcula la desviación absoluta y porcentual de cada partida frente a presupuesto y frente al
   mes anterior. Muestra los cálculos en una tabla.
2. Para cada desviación superior al 5 %, explica la causa más probable usando solo el contexto.
   Si el contexto no explica una desviación, escribe "causa no identificada, revisar" en lugar de
   suponer.
3. Distingue entre desviaciones de calendario (se compensarán) y estructurales (no se compensarán).
4. Termina con un resumen ejecutivo de 5 líneas como máximo y las 2 preguntas que el comité
   debería hacer.
```

## Qué observar

- Comprueba las cuentas. Los modelos razonadores suelen acertar; los pequeños, no siempre. Si tu herramienta permite ejecutar código o usar la hoja de cálculo, pide que calcule con ella.
- La instrucción "causa no identificada, revisar" evita que el modelo rellene huecos con explicaciones plausibles.
- La distinción calendario/estructural es lo que convierte una lista de cifras en un análisis útil.

## Variaciones

- Adjunta el Excel real en lugar de la tabla.
- Pide el resumen en dos versiones: para dirección general y para el responsable de cada área.
