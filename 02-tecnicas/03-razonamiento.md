# Técnicas de razonamiento

Técnicas para que el modelo razone mejor en problemas de varios pasos: chain of thought, tree of thought y self-consistency.

## Antes de nada: dos tipos de modelo

Hoy conviven dos familias de modelos y la técnica cambia según cuál uses.

| | Modelos sin razonamiento nativo | Modelos razonadores |
|---|---|---|
| Ejemplos | Modelos de chat clásicos, muchos modelos locales pequeños | Series "o" y GPT-5 de OpenAI, Claude con *extended thinking*, Gemini con *thinking* |
| Cómo razonan | Solo si se lo pides en el prompt | Razonan internamente antes de responder |
| Qué hacer | Pedir el razonamiento explícito ("analiza paso a paso") | Describir bien el problema y ajustar el esfuerzo de razonamiento; no hace falta guiarle paso a paso |

Con un modelo razonador, un prompt que le dicta cada paso del razonamiento suele rendir peor que una descripción clara del objetivo y de los criterios de éxito. Lo que sí sigue ayudando es pedir que **compruebe** su respuesta antes de terminar. Ver más en [prompting para modelos razonadores](../06-avanzado/01-modelos-razonadores.md).

## Chain of thought (CoT)

Pedir al modelo que detalle su razonamiento en pasos lógicos antes de llegar a la conclusión. Mejora los resultados en problemas que requieren varios pasos: cálculos, condiciones encadenadas, planificación.

La forma más simple es añadir "Analiza el problema paso a paso" o "Let's think step by step" al prompt.

### Ejemplo: planificar un itinerario

```text
Quiero visitar Roma, París y Berlín en una semana. ¿Cómo debería organizar mi itinerario?
Razona paso a paso antes de proponer el itinerario final.
```

En lugar de dar directamente un itinerario, el modelo aborda el problema por partes:

1. **Restricciones**: una semana, tres ciudades, unos dos días por ciudad.
2. **Logística**: vuelos Roma a París, París a Berlín, Berlín a casa; horarios y traslados al aeropuerto.
3. **Plan detallado**: salir el lunes a Roma, lunes y martes allí, miércoles a París hasta el jueves, viernes a Berlín, vuelta el domingo.
4. **Refinamiento**: comprobar el tiempo y los eventos de esas fechas, reservar hoteles céntricos.

Y al final da el itinerario, mostrando cómo ha llegado a él. Prueba el mismo prompt con y sin la instrucción de razonar y compara.

### Variantes prácticas

**CoT visible**, para aprender o depurar: pides los pasos y la respuesta final.

**CoT resumido**, para producto: pides que razone, pero que entregue solo la respuesta y una justificación breve de dos a cuatro puntos.

**CoT estructurado**, para poder extraer la respuesta automáticamente:

```text
Razona dentro de <razonamiento></razonamiento> y da la respuesta final dentro de
<respuesta></respuesta>.
```

El patrón que mejor funciona en producción: **razona, pero entrega una salida limpia**. Reduce ruido, variabilidad y el riesgo de que alguien copie un paso intermedio erróneo.

### Cuándo ayuda y cuándo no

Ayuda cuando hay varias condiciones, cuando hay que llevar la cuenta de algo (sumas, estados) o cuando el modelo tiende a responder por impulso.

No ayuda, o empeora, cuando la tarea es puramente creativa, cuando es trivial (añade coste sin aportar) o cuando el modelo es muy pequeño y su "razonamiento" inventado le confunde más.

Ten en cuenta que el razonamiento cuesta tokens: más largo, más caro y más lento.

## Tree of thought (ToT)

En lugar de un solo camino lineal de razonamiento, el modelo genera varias líneas de pensamiento, las evalúa, descarta las menos prometedoras y profundiza en las mejores. Como un árbol de decisión.

1. Genera varias ideas iniciales.
2. Evalúa cada una.
3. Descarta las peores.
4. Desarrolla las más prometedoras.

En un solo prompt se puede simular con un juego de roles:

```text
Imagine 3 different experts are answering this question. All experts will write down 1 step of
their thinking, then share it with the group. Then all experts will go on to the next step, etc.
If any expert realises they're wrong at any point then they leave.

Context: Bob was found in the library, bleeding from the head. At the moment, Alice the niece,
John the butler, the Vicar and the Milkman were in the house or very nearby.

Who attacked Bob, and with what?
```

```text
Using a tree of thought approach, solve the problem: find two numbers that add up to 20 and
multiply to give a number between 80 and 100.
```

Útil para decisiones estratégicas con varias opciones y consecuencias, para elegir entre alternativas de diseño o arquitectura, y para generar contenido jerárquico que parte de una idea central.

La versión completa de ToT no es un prompt sino un programa: varias llamadas al modelo que generan ramas, las puntúan y siguen las mejores. Con los modelos razonadores actuales, buena parte de esa exploración ocurre ya dentro del propio modelo.

## Self-consistency

Pedir al modelo varias respuestas independientes al mismo problema (o a variantes del prompt) y quedarse con la que más se repite. La idea: los razonamientos correctos, aunque sean distintos, tienden a converger en la misma respuesta; los erróneos se dispersan.

```text
Analiza el sentimiento de la siguiente reseña de producto y clasifícala como POSITIVA, NEGATIVA o
NEUTRA. Indica también una puntuación entre 1 y 5 estrellas. Ejemplo de respuesta: (NEUTRA, 2).
Proporciona una breve explicación de tu razonamiento.

Reseña: "El producto llegó a tiempo y funciona bien, pero el embalaje estaba dañado y el manual de
instrucciones era algo confuso. En general, cumple su función, aunque la experiencia de usuario
deja que desear."

Clasificación:
```

Lánzalo varias veces (o en varios modelos) y compara. Si las respuestas coinciden, puedes fiarte más; si divergen, el caso es ambiguo y merece revisión humana.

En un chat se hace regenerando la respuesta. Desde una API se hace pidiendo N respuestas con temperatura algo alta y votando.

Implica más coste. Úsala cuando acertar importa más que el gasto: clasificaciones con consecuencias, cálculos, decisiones.
