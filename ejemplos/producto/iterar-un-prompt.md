# Iterar un prompt, versión a versión

**Técnicas:** diagnóstico síntoma, causa y arreglo; un cambio cada vez · **Nivel:** inicial · **Ver:** [conversación y feedback](../../03-patrones/03-conversacion-y-feedback.md)

## Objetivo

Ver cómo mejora un prompt con cambios pequeños y dirigidos, cada uno en respuesta a un fallo concreto de la versión anterior. El encargo: nombres para una aplicación nueva.

## Versión 1: solo la tarea

```text
Dame nombres para una aplicación de productividad.
```

**Síntoma:** nombres genéricos que podrían ser de cualquier aplicación (TaskPro, FocusFlow, SmartPlan). **Causa:** el modelo no sabe qué tiene de especial la aplicación. **Cambio:** añadir contexto.

## Versión 2: con contexto

```text
Dame nombres para una aplicación de productividad. La aplicación usa IA para organizar
automáticamente tus tareas según tu nivel de energía a lo largo del día y los huecos libres de
tu calendario.
```

**Síntoma:** mejores, pero aún con palabras gastadas ("smart", "AI", "flow") y sin criterio para elegir entre ellos. **Causa:** faltan público, tono y lo que hay que evitar. **Cambio:** añadir restricciones y pedir el porqué.

## Versión 3: con restricciones

```text
Propón 10 nombres originales y fáciles de recordar para una aplicación de productividad:
- Usa IA para organizar las tareas según el nivel de energía y el calendario.
- Público: profesionales de 25 a 40 años con agendas muy llenas.
- Tono de marca: moderno, inteligente, con un punto de humor.
- Evita palabras gastadas: "pro", "smart", "IA", "AI", "task", "flow", "focus".

Para cada nombre, explica en una frase por qué funciona.
```

**Síntoma:** buenos nombres, pero algunos largos o difíciles de pronunciar, y la presentación cambia de una ejecución a otra. **Causa:** no hay requisitos de forma ni formato fijo. **Cambio:** requisitos medibles y tabla.

## Versión 4: requisitos y formato

```text
Propón 10 nombres para una aplicación de productividad.

<contexto>
- Usa IA para organizar las tareas según el nivel de energía y el calendario.
- Público: profesionales de 25 a 40 años con agendas muy llenas.
- Tono de marca: moderno, inteligente, con un punto de humor.
- Se lanza en España y después en Latinoamérica y en mercados de habla inglesa.
</contexto>

<requisitos>
- Dos o tres sílabas como máximo.
- Fácil de escribir y de pronunciar en castellano y en inglés.
- Sin significados negativos evidentes en ninguno de los dos idiomas.
- Evita: "pro", "smart", "IA", "AI", "task", "flow", "focus".
</requisitos>

Devuelve una tabla con las columnas: nombre | cómo se pronuncia | por qué funciona | riesgo
(un posible problema del nombre).
```

## Qué observar

- Cada cambio responde a un síntoma de la versión anterior. Ningún cambio es "por si acaso".
- La columna "riesgo" obliga al modelo a ser crítico con sus propias propuestas.
- No se pide al modelo que compruebe si el dominio web está libre: no puede saberlo sin una herramienta de búsqueda y tendería a inventarlo. Esa comprobación se hace aparte.
- Guarda las cuatro versiones con su síntoma: es exactamente lo que interesa tener en la [biblioteca de prompts](../../05-practica/01-biblioteca-de-prompts.md).

## Variaciones

- Haz el mismo ejercicio con un prompt tuyo que no termine de funcionar: anota síntoma, causa y cambio en cada versión.
- Lanza la versión 4 tres veces y comprueba si los nombres se repiten. Si quieres más variedad, pide 30 y que elija los 10 mejores.
