# Análisis de causa raíz de una incidencia

**Técnicas:** framework estructurado (5 porqués), separar hechos de hipótesis · **Nivel:** intermedio · **Ver:** [razonamiento](../../02-tecnicas/03-razonamiento.md), [frameworks](../../03-patrones/01-frameworks.md)

## Objetivo

Ordenar la información de una incidencia operativa (partes, correos, registros) en un análisis de causa raíz que se pueda presentar.

## Prompt

```text
Eres responsable de mejora continua en una planta de envasado.

<informacion>
- Parte de turno: la línea 3 paró 4 h el martes por atasco en la etiquetadora.
- Mantenimiento: se cambió el rodillo de arrastre, estaba desgastado. Última sustitución hace
  14 meses; el fabricante recomienda 12.
- Correo de compras: el rodillo de repuesto llegó con dos semanas de retraso en enero, se
  aplazó el cambio programado.
- Registro: en las dos semanas previas hubo 9 microparadas de menos de 5 minutos en la
  etiquetadora, no se escalaron.
</informacion>

1. Separa en dos listas: hechos (lo que dice la información) e hipótesis (lo que deduces).
2. Aplica la técnica de los 5 porqués partiendo de "la línea 3 paró 4 horas". En cada nivel,
   indica qué hecho lo respalda o márcalo como hipótesis.
3. Identifica la causa raíz y distingue causas técnicas, de proceso y de organización.
4. Propón acciones correctoras (inmediatas) y preventivas (para que no se repita), con
   responsable sugerido.
5. Lista la información que falta para confirmar el análisis.
```

## Qué observar

- La separación entre hechos e hipótesis es la parte más útil: el modelo tiende a contar una historia coherente aunque falten datos.
- La causa raíz real aquí no es el rodillo sino el proceso (aplazar mantenimiento, no escalar microparadas). Comprueba si el modelo llega ahí.

## Variaciones

- Pide un diagrama de Ishikawa en texto o en Mermaid.
- Pide el informe en formato 8D.
