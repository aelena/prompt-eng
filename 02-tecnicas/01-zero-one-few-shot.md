# Zero-shot, one-shot y few-shot

"Shot" se refiere al número de ejemplos resueltos que incluyes en el prompt.

| Técnica | Ejemplos | Cuándo |
|---|---|---|
| Zero-shot | Ninguno | Tareas sencillas, conocimiento general, consultas exploratorias |
| One-shot | Uno | Cuando un solo ejemplo basta para fijar el formato o el estilo |
| Few-shot | Varios (normalmente 2 a 6) | Formato, tono o criterio que cuesta describir con palabras |

## Zero-shot

El modelo resuelve la tarea solo con la instrucción y lo que aprendió en su entrenamiento, sin ejemplos.

```text
Este es el comentario de un usuario sobre un producto: "Estoy encantado con la calidad de este
producto y el servicio al cliente fue excepcional." Indica si el sentimiento del comentario es
positivo, negativo o neutro.
```

```text
Aquí tienes un resumen breve de un artículo: "Los avances recientes en inteligencia artificial han
permitido el desarrollo de modelos capaces de generar texto, imágenes y música, abriendo nuevas
posibilidades para la creatividad computacional." Escribe un título atractivo para este artículo.
```

Otros zero-shot típicos de oficina:

- Saca los 10 datos e indicadores principales del informe anual de resultados.
- Escribe un correo resumiendo nuestra política de bajas y ausencias para los nuevos empleados.
- Crea un informe de ventas a partir del Excel adjunto. Sugiere estrategias para impulsar los productos que menos se han vendido y de los que más stock tenemos.
- Genera una descripción para esta imagen.

**Funciona bien** en tareas sencillas, repetitivas o que solo requieren conocimiento general.

**Falla más** con instrucciones complejas o ambiguas, conocimiento de dominio muy específico, razonamiento de varios pasos, tareas creativas con restricciones de estilo concretas, o cuando necesitas un formato de salida muy preciso.

## Cuándo pasar a ejemplos

- El modelo no sabe hacer la tarea sin ejemplos, pero es razonable esperar que con unos pocos sí.
- Tienes pocos datos: no hay suficientes para entrenar un modelo, pero sí para enseñar el patrón en el prompt.
- Quieres un **formato o estilo propio**: mostrarlo es más eficaz que describirlo.
- Quieres enseñar un **concepto nuevo** (recuerda que lo aprendido solo dura esa conversación).
- La **precisión** es crítica y quieres asegurarte de que el modelo entiende la tarea.

## One-shot

```text
Siguiendo el prompt de ejemplo, genera un prompt similar adaptado a un personal shopper.
Usa palabras como "urbano", "moderno", "estilo", "fresco" y "sostenibilidad" en el nuevo prompt.

Ejemplo:
I want you to act as a personal trainer. I will provide you with all the information needed about
an individual looking to become fitter, stronger and healthier through physical training, and your
role is to devise the best plan for that person depending on their current fitness level, goals
and lifestyle habits. You should use your knowledge of exercise science, nutrition advice, and
other relevant factors in order to create a plan suitable for them. My first request is "I need
help designing an exercise program for someone who wants to lose weight."
```

El ejemplo también puede ser una imagen: adjunta una foto como referencia y pide otra en el mismo estilo, o una descripción con la misma estructura.

## Few-shot

Muy útil para tareas que requieren un tono, una sintaxis o un estilo determinados, y para orientar al modelo hacia respuestas adaptadas a un dominio.

```text
Aquí hay unos ejemplos de frases sarcásticas, irónicas y proverbios:

aplaudo porque acabó, no porque me haya gustado // sarcasmo
Encuentro la televisión muy educativa. Cada vez que alguien la enciende, me voy a otra habitación a leer // ironía
No encuentres la falta, encuentra el remedio // proverbio
Si no tienes enemigos es que algo no has hecho bien // ironía
No soy grosero, solo digo lo que los demás piensan // sarcasmo
Bonita forma de contestar // ironía
Los sabios buscan la sabiduría; los necios creen haberla encontrado // proverbio
Ya te llamo yo si eso // ironía
Todos tienen derecho a ser estúpidos, pero tú estás abusando de ese privilegio // sarcasmo
Un hombre está dispuesto a creer aquello que le gustaría que fuera cierto // proverbio
Si no lees el periódico no estás informado. Si lo lees, estás desinformado // ironía
Algún pueblo se ha quedado sin tonto // sarcasmo
El que busca un amigo sin defectos se queda sin amigos // proverbio

Basándote en estos ejemplos, clasifica estas 5 frases. Simplemente repite la frase y comenta con
el mismo formato la clasificación.

La recompensa de una buena acción está en haberla hecho
No guardo rencor, pero tengo buena memoria
La persona que te pida que seas tú mismo no te podía haber dado peor consejo
Estoy seguro de que harás un gran trabajo
Qué gran día, parece un lunes cualquiera
```

Fíjate en que los ejemplos fijan a la vez **el criterio** (qué es ironía y qué sarcasmo) y **el formato** (`frase // etiqueta`). Prueba con frases tuyas a ver si las clasifica bien.

## Cómo elegir buenos ejemplos

- **Representativos**: que cubran los casos reales, no solo los fáciles.
- **Diversos**: varía longitud, tema y estructura. Si todos los ejemplos se parecen, el modelo copiará rasgos superficiales (la longitud, una palabra concreta) en lugar del patrón.
- **Equilibrados**: si clasificas en tres categorías, que haya ejemplos de las tres en proporción razonable. Un desequilibrio sesga la salida.
- **Incluye casos frontera**: los ambiguos son los que más enseñan.
- **Bien delimitados**: separa claramente los ejemplos de la tarea real, por ejemplo con `<ejemplos>` y `<entrada>`.
- **Correctos**: un ejemplo mal etiquetado se aprende igual de bien que uno bueno.

```text
<ejemplos>
<ejemplo>
<entrada>El envío tardó tres semanas.</entrada>
<salida>NEGATIVO</salida>
</ejemplo>
<ejemplo>
<entrada>Hace lo que promete, sin más.</entrada>
<salida>NEUTRO</salida>
</ejemplo>
</ejemplos>

Clasifica la siguiente reseña siguiendo el mismo criterio. Responde solo con la etiqueta.

<entrada>{reseña}</entrada>
```

## Cuándo no usar few-shot

- En tareas de conocimiento general o sin formato especial: complicas el prompt y tardas más en escribirlo sin ganar nada.
- Si la tarea es demasiado compleja o no tienes ejemplos adecuados: unos ejemplos malos confunden más que ayudan.
- Con modelos razonadores, los ejemplos muy detallados de razonamiento paso a paso pueden limitar al modelo más que ayudarle. Ahí suele bastar con describir bien la tarea y dar ejemplos solo de la salida.
