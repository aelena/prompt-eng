# Pre-mortem de un proyecto

**Técnicas:** cambio de perspectiva, abogado del diablo, priorización · **Nivel:** inicial · **Ver:** [verificación y autocrítica](../../02-tecnicas/04-verificacion-y-autocritica.md)

## Objetivo

Imaginar que el proyecto ya ha fracasado y explicar por qué, para detectar riesgos antes de empezar. El planteamiento evita la tendencia (del modelo y nuestra) a ser optimistas con los planes.

## Prompt

```text
<proyecto>
Vamos a implantar un nuevo ERP en una empresa de 300 personas con tres sedes. Plazo: 9 meses.
Presupuesto: 600.000 euros. Equipo interno: 4 personas a media jornada más un integrador
externo. Arranque previsto el 1 de enero, coincidiendo con el cierre contable.
</proyecto>

Estamos a 1 de abril del año que viene. El proyecto ha fracasado: se ha retrasado, ha costado
mucho más de lo previsto y los usuarios lo rechazan.

1. Escribe la historia de cómo fracasó, mes a mes, de forma verosímil.
2. Extrae de esa historia las 8 causas del fracaso.
3. Para cada causa: probabilidad (baja/media/alta), impacto (bajo/medio/alto) y la señal de alerta
   temprana que nos permitiría detectarla.
4. Para las tres causas con más probabilidad e impacto, propón una medida preventiva concreta que
   podamos tomar este mes.
```

## Qué observar

- Narrar el fracaso produce riesgos más concretos que pedir "una lista de riesgos": la historia obliga a encadenar causas.
- Las señales de alerta temprana convierten el ejercicio en algo que se puede vigilar durante el proyecto.
- Fíjate si el modelo detecta el riesgo evidente del arranque en pleno cierre contable.

## Variaciones

- Repite el ejercicio desde tres puntos de vista: el director financiero, el integrador y un usuario de almacén.
