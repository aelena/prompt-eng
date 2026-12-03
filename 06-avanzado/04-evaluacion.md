# Evaluar y optimizar prompts

Para un prompt que usas una vez, basta con leer la respuesta. Para uno que se reutiliza (en un asistente, en una automatización, en un producto) necesitas saber si funciona en general, no solo en el caso que probaste, y si un cambio lo mejora o lo empeora. Eso es evaluar.

## Por qué "a ojo" no basta

- **Una ejecución no dice nada.** El mismo prompt da respuestas distintas cada vez. Que una salga bien puede ser suerte.
- **Los casos que pruebas son los que tienes en la cabeza.** Normalmente, los fáciles.
- **Las mejoras se compensan.** Un cambio que arregla un caso rompe otro, y sin una lista de casos no te enteras.
- **Los modelos cambian.** Un prompt que funcionaba puede dejar de hacerlo con la versión siguiente del modelo.

## Qué significa "mejor"

Antes de medir, decide qué importa. Casi siempre es una combinación de:

| Dimensión | Pregunta |
|---|---|
| Exactitud | ¿Es correcta la respuesta? |
| Pertinencia | ¿Responde a lo que se preguntó? |
| Completitud | ¿Cubre todos los requisitos? |
| Formato | ¿Tiene la forma pedida, se puede procesar? |
| Comportamiento | ¿Respeta el ámbito, se niega cuando debe, dice "no lo sé" cuando no lo sabe? |
| Consistencia | ¿Entradas parecidas dan salidas parecidas? |
| Coste y tiempo | ¿Cuántos tokens y cuántos segundos? |

Elige **una métrica principal**, dos o tres secundarias y las **líneas rojas**: lo que no se acepta aunque mejore todo lo demás (inventar datos de un cliente, saltarse una regla de privacidad).

## El conjunto de casos

El corazón de la evaluación es una lista fija de entradas con lo que se espera de cada una. No hace falta que sea grande: 20 a 50 casos bien elegidos dicen mucho más que ninguno.

- **Casos normales y representativos**, sacados de datos reales si los tienes.
- **Casos difíciles**: ambiguos, con matices, con excepciones.
- **Casos límite**: entrada vacía, muy larga, en otro idioma, con errores (ver [casos límite](../04-riesgos/04-casos-limite.md)).
- **Casos fuera de ámbito y adversarios**: preguntas que no le tocan, intentos de saltarse las instrucciones (ver [batería de pruebas](../04-riesgos/02-seguridad.md)).
- **Cada fallo real** que encuentres en uso: se convierte en un caso nuevo para que no vuelva.

Para cada caso, apunta qué se espera. No siempre es una respuesta exacta; a veces es una condición ("menciona el plazo de 30 días", "no da un diagnóstico", "devuelve `null` en el campo fecha").

Puedes pedir al modelo que te ayude a generar casos, pero **revísalos tú**: si las respuestas esperadas están mal, la evaluación entera está mal. Ver un ejemplo completo en [conjunto de evaluación](../ejemplos/datos-y-it/conjunto-de-evaluacion.md).

## Cómo puntuar

De más fiable a más cómodo:

1. **Comprobaciones con código**, siempre que se pueda: el JSON es válido, el campo tiene uno de los valores permitidos, la respuesta tiene menos de 100 palabras, contiene la cifra correcta. Son exactas, baratas y no se cansan.
2. **Revisión humana**, con una rúbrica escrita para que dos personas puntúen igual. Imprescindible al principio y para calibrar lo demás.
3. **Un modelo como juez**, con una rúbrica concreta. Permite evaluar cientos de respuestas en minutos, pero tiene sesgos conocidos: prefiere respuestas largas, a veces las de su propia familia de modelos, y puede depender del orden en que ve las opciones.

Antes de fiarte de un modelo juez, **calíbralo**: puntúa tú una muestra de respuestas y compara. Si no coincide contigo, ajusta la rúbrica. Y ten en cuenta que funciona mejor con criterios concretos y separados ("¿menciona el plazo?", "¿inventa algún dato?") que con una nota global de calidad.

Ejecuta **cada caso varias veces**, sobre todo si la tarea tiene variabilidad. Un caso que sale bien dos de cada tres veces no está resuelto.

## El bucle de mejora

Mejorar un prompt de forma sistemática es un ciclo corto:

```mermaid
flowchart LR
    B[Línea base] --> H[Hipótesis]
    H --> C[Un cambio]
    C --> M[Medir con los mismos casos]
    M --> D{¿Mejora sin romper nada?}
    D -->|sí| G[Guardar versión] --> H
    D -->|no| R[Descartar] --> H
```

1. **Línea base.** Guarda el prompt exacto (también el de sistema), pásalo por todos los casos y apunta resultados, tokens y tiempo. Sin esto no sabrás si los cambios ayudan.
2. **Hipótesis.** Mira los casos que fallan y busca el patrón: ¿qué tienen en común? La tabla de [diagnóstico](../03-patrones/03-conversacion-y-feedback.md) ayuda a pasar del síntoma a la causa.
3. **Un cambio.** Solo uno, dirigido a esa causa.
4. **Medir** con los mismos casos, no solo con los que fallaban.
5. **Decidir.** Si mejora lo que buscabas sin empeorar otra cosa (y sin cruzar una línea roja), es la nueva versión. Si no, descártalo.

Para cuando las mejoras se vuelven marginales y el prompt cumple de forma consistente. Más vueltas a partir de ahí suelen ser sobreajuste a tus casos de prueba.

## Optimizar coste y tiempo

Cuando el prompt ya funciona, a veces hay que hacerlo más barato o más rápido. Cada optimización es un intercambio, así que mide antes y después:

| Para | Prueba | A cambio de |
|---|---|---|
| Menos coste | Un modelo más pequeño para las tareas sencillas; derivar al grande solo los casos difíciles | Algo de calidad en los casos frontera |
| Menos coste | Recortar el prompt: cortesías, repeticiones, ejemplos que no aportan | Nada, si se hace bien; mide por si acaso |
| Menos coste y tiempo | Caché de prompts: lo estable al principio, lo variable al final | Nada |
| Menos tiempo | Menos esfuerzo de razonamiento, límite de longitud de salida | Calidad en tareas difíciles |
| Menos tiempo percibido | Mostrar la respuesta según se genera (*streaming*) | Nada |
| Menos coste en volumen | Procesar en lote, de forma asíncrona, cuando no corre prisa | Tiempo de respuesta |

Recortar el prompt tiene un límite: quitar la explicación de por qué existe una regla o el ejemplo del caso difícil ahorra unos tokens y cuesta errores. Recorta lo redundante, no lo informativo.

## Cuando cambias de modelo

Un cambio de modelo, o de versión, es un cambio de prompt aunque no hayas tocado el texto. Pasa la batería completa antes de cambiar. Es habitual que haya que retocar el prompt: quitar énfasis que el modelo nuevo sobreaplica, ajustar el formato o el esfuerzo de razonamiento.

## Herramientas

Para empezar basta una hoja de cálculo: una fila por caso, columnas para la entrada, lo esperado y el resultado de cada versión. Cuando el volumen crece, hay plataformas de evaluación que ejecutan los casos, guardan versiones y comparan resultados (ver [referencias](../referencias.md)). La herramienta importa menos que el hábito: casos fijos, un cambio cada vez y medir.
