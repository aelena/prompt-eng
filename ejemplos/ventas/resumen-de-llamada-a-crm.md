# Resumen de llamada comercial para el CRM

**Técnicas:** salida estructurada, extracción, no inventar compromisos · **Nivel:** intermedio · **Ver:** [salida estructurada](../../02-tecnicas/05-salida-estructurada.md)

## Objetivo

Convertir la transcripción de una llamada comercial en los campos del CRM y un correo de seguimiento.

## Prompt

```text
<transcripcion>
{transcripción de la llamada}
</transcripcion>

A partir de la transcripción, devuelve un JSON con estos campos:

{
  "resumen": "3 frases como máximo",
  "necesidades_detectadas": ["..."],
  "objeciones": ["..."],
  "presupuesto_mencionado": "cifra o null",
  "decisor": "nombre y cargo, o null si no se mencionó",
  "plazo_de_decision": "texto o null",
  "competidores_mencionados": ["..."],
  "proximos_pasos": [
    {"accion": "...", "responsable": "nosotros | cliente", "fecha": "AAAA-MM-DD o null"}
  ],
  "probabilidad_estimada": "baja | media | alta",
  "justificacion_probabilidad": "una frase"
}

Reglas:
- Incluye solo lo que se dijo en la llamada. Si algo no se mencionó, null o lista vacía.
- En "proximos_pasos", solo compromisos explícitos. No conviertas en compromiso un "ya lo
  veremos".

Después del JSON, separado por una línea con ---, escribe el correo de seguimiento al cliente:
breve, con los próximos pasos acordados y sin repetir toda la llamada.
```

## Qué observar

- La regla sobre compromisos explícitos es crítica: un CRM lleno de próximos pasos que nadie acordó es peor que uno vacío.
- La probabilidad con justificación permite revisar el criterio del modelo.
- Si la salida va directa al CRM por API, separa JSON y correo en dos llamadas.

## Variaciones

- Añade los campos reales de tu CRM con sus valores permitidos.
