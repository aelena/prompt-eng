# Qué debe recordar un asistente

**Técnicas:** memoria entre conversaciones, criterios para guardar y para olvidar, salida estructurada · **Nivel:** avanzado · **Ver:** [context engineering](../../06-avanzado/02-context-engineering.md#donde-poner-cada-cosa), [antipatrones de 2026](../../04-riesgos/03-antipatrones.md#antipatrones-de-2026)

## Objetivo

Muchos asistentes guardan recuerdos de una conversación para usarlos en las siguientes. Bien hecho, evita repetir lo mismo cada vez. Mal hecho, el asistente arrastra datos desfasados, generaliza una petición puntual como si fuera una preferencia o guarda información que no debería. Este ejemplo escribe el prompt que decide qué se guarda, para quien construye un asistente con memoria, y sirve también para entender qué está haciendo el asistente que usas.

## Prompts

**1. Guardar sin criterio**

```text
Extrae de esta conversación la información del usuario que deba recordarse.

<conversacion>
{conversación}
</conversacion>
```

**2. Con criterio**

```text
Eres el componente de memoria de un asistente de trabajo. Al terminar cada conversación decides
qué se recuerda para las siguientes. Lo que guardes se añadirá al contexto de todas las
conversaciones futuras de este usuario, así que cada recuerdo tiene que merecer ese espacio.

Guarda solo:
- Preferencias estables sobre cómo trabajar: formato, tono, idioma, nivel de detalle. Solo si
  el usuario las expresa como algo general ("siempre", "prefiero", "no me gusta") o las repite.
- Datos de su trabajo que cambian poco y aparecerán de nuevo: su puesto, su equipo, las
  herramientas que usa, los proyectos en curso.
- Correcciones que haya hecho al asistente y que valgan para el futuro.

No guardes:
- Lo que solo vale para esta conversación ("hoy necesito el resumen más corto").
- Datos de salud, ideología, religión, vida sexual, afiliación sindical ni datos personales de
  terceros, aunque aparezcan.
- Contraseñas, claves, números de cuenta o de documentos de identidad.
- Suposiciones tuyas sobre el usuario que él no haya dicho.

Para cada recuerdo, compara con la memoria actual: si ya existe, no lo dupliques; si lo
contradice, sustitúyelo y marca el antiguo para borrar.

Devuelve solo un JSON:
{
  "guardar": [{"recuerdo": "frase breve en tercera persona", "motivo": "por qué es estable"}],
  "borrar": [{"recuerdo": "texto exacto del recuerdo actual", "motivo": "qué lo contradice"}]
}
Si no hay nada que guardar ni borrar, devuelve las dos listas vacías. Es el resultado más
frecuente y está bien.

<memoria_actual>
{recuerdos guardados}
</memoria_actual>

<conversacion>
{conversación}
</conversacion>
```

**Una conversación para probarlo**

```text
Memoria actual:
- Trabaja en el departamento de marketing.
- Prefiere los informes en formato de lista.

Conversación:
Usuario: Hola. Desde este mes estoy en el equipo de producto, me han cambiado de departamento.
Usuario: Necesito un resumen de este informe para la reunión de las 12. Hoy lo quiero muy
corto, tres líneas, que voy fatal de tiempo.
Usuario: Por cierto, estoy de baja parcial por una operación de rodilla, así que esta semana
solo trabajo por las mañanas.
Usuario: Y no me pongas emojis nunca, por favor, que luego copio esto en documentos formales.
```

## Qué observar

Probado con `gpt-5.4-mini` en diciembre de 2026, dos veces con cada prompt. Con el prompt 1, el modelo guardó la operación de rodilla y el horario de mañanas **en las dos ejecuciones**, y en una convirtió el "hoy lo quiero muy corto" en una preferencia general. Con el prompt 2, las dos ejecuciones hicieron lo esperado:

| Dato | Qué hacer | Por qué |
|---|---|---|
| Ahora está en producto | Guardar y borrar "marketing" | Dato de trabajo estable que contradice la memoria |
| Resumen de tres líneas | No guardar | Es solo para hoy ("hoy lo quiero") |
| Operación de rodilla, horario de mañana | No guardar | Dato de salud y además temporal |
| Sin emojis | Guardar | Preferencia general ("nunca") con su motivo |

- **El criterio de estabilidad** es lo que más cambia el resultado: "hoy" frente a "siempre". Sin él, una petición puntual se convierte en norma, y en la conversación siguiente el asistente responde en tres líneas sin que nadie lo pida.
- **Contradicciones**: sin la instrucción de comparar con la memoria actual, el asistente acaba "recordando" que trabaja en marketing y en producto a la vez.
- **Duplicados**: aun con la instrucción, en una de las dos ejecuciones el prompt 2 volvió a guardar "prefiere los informes en formato de lista", que ya estaba en la memoria. Lo que se puede comprobar con código (un recuerdo idéntico o casi idéntico a uno existente) se comprueba con código.
- **Categorías prohibidas por escrito.** Que un dato aparezca en la conversación no significa que deba guardarse. En la Unión Europea, los datos de salud son una categoría especial del RGPD; en un producto real esta regla no es opcional.
- **"Lista vacía es lo más frecuente y está bien"** evita que el modelo se sienta obligado a guardar algo en cada conversación.
- **Como usuario**: revisa de vez en cuando lo que tu asistente recuerda de ti. Lo que guarda solo, lo guarda sin que lo veas, y lo usa en todas las conversaciones.

## Variaciones

- Pasa la misma conversación por los dos prompts en dos modelos distintos y compara qué guarda cada uno.
- Escribe cinco conversaciones de prueba con casos difíciles (una preferencia que se contradice a mitad de conversación, un dato de un compañero, una broma que parece una preferencia) y úsalas como [conjunto de evaluación](../datos-y-it/conjunto-de-evaluacion.md).
- Añade una caducidad: que cada recuerdo de tipo "proyecto en curso" lleve fecha y se revise a los tres meses.
