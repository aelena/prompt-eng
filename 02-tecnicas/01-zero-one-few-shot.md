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

## ¿Cuántos ejemplos?

Importa más que los ejemplos sean variados que el número. Como orientación:

| Tarea | Ejemplos | Comentario |
|---|---|---|
| Clasificación sencilla | 2 o 3 | Al menos uno por categoría |
| Formato complejo | 3 a 5 | Que se vean las variantes del formato |
| Estilo o tono con matices | 4 a 6 | Que cubran todo el abanico, no solo el caso típico |
| Casos raros | 1 o 2 | Además de los normales, no en lugar de ellos |

Si con seis ejemplos el modelo sigue sin entender el patrón, el problema rara vez se arregla con el séptimo: revisa si la instrucción es clara o si los ejemplos se contradicen.

## Ejemplos variados frente a ejemplos repetidos

Compara estos dos juegos de ejemplos para clasificar reseñas:

| Juego pobre | Juego útil |
|---|---|
| "Buen producto" → positiva | "Ha superado lo que esperaba" → positiva |
| "Buen servicio" → positiva | "Llegó roto" → negativa |
| "Buen precio" → positiva | "Cumple, sin más" → neutra |
| | "Muy buena calidad, pero carísimo" → mixta |

El juego pobre enseña una sola cosa: que "buen" significa positiva. El modelo aprenderá esa palabra, no el criterio. El útil marca las fronteras entre categorías e incluye el caso difícil (la reseña mixta), que es donde se equivocaría sin ejemplos.

## Ejemplos contrastivos: lo que sí y lo que no

A veces enseña más un ejemplo de lo que **no** quieres, junto al bueno. Es especialmente útil para juicios de estilo y calidad, donde la diferencia es difícil de describir con palabras.

```text
Escribe asuntos de correo claros y breves. Fíjate en la diferencia entre los buenos y los malos:

Bueno: Informe del tercer trimestre listo para revisar
Malo:  Oye, ya tengo lo del informe que hablamos

Bueno: Aprobar vacaciones antes del viernes
Malo:  Necesito que hagas una cosa, léelo porfa

Bueno: Reunión de seguimiento movida al jueves a las 16:00
Malo:  ¡¡¡Cambio de planes!!!

Escribe el asunto para este correo: pido a mi responsable que revise el borrador de una
propuesta comercial antes del martes.
```

Otro caso típico: mensajes de error en una aplicación.

```text
Reescribe mensajes de error para usuarios no técnicos.

Bueno: No hemos podido guardar los cambios. Revisa tu conexión y vuelve a intentarlo.
Malo:  Error 500: Internal Server Error

Bueno: La fecha de fin no puede ser anterior a la de inicio.
Malo:  Validación fallida en el campo fecha_fin

Bueno: El archivo pesa más de 10 MB. Prueba a comprimirlo o a subir uno más pequeño.
Malo:  Archivo inválido

Mensaje a reescribir: "Token expirado. Reautenticación requerida."
```

Dos cuidados:

- Que haya **más ejemplos buenos que malos**, y que el malo vaya siempre emparejado con su versión buena. Un ejemplo malo suelto también se puede imitar.
- Que el malo sea **un error realista**, el que el modelo cometería de verdad. Un ejemplo malo exagerado no enseña nada.

## Ejemplos de casos raros

Un prompt que funciona con los casos normales puede fallar con el primer dato real que no encaje. Si sabes cuáles son los casos raros de tu tarea, mete uno o dos entre los ejemplos.

Separar nombres y apellidos es buen ejemplo: los nombres españoles tienen dos apellidos, nombres compuestos, partículas y tratamientos.

```text
Separa el nombre completo en sus partes. Devuelve solo el JSON.

Entrada: Lucía Gómez Ruiz
Salida: {"tratamiento": null, "nombre": "Lucía", "apellido1": "Gómez", "apellido2": "Ruiz"}

Entrada: María del Carmen Fernández de la Fuente
Salida: {"tratamiento": null, "nombre": "María del Carmen", "apellido1": "Fernández de la Fuente", "apellido2": null}

Entrada: Dra. Ana Belén Ortiz-Sanz
Salida: {"tratamiento": "Dra.", "nombre": "Ana Belén", "apellido1": "Ortiz-Sanz", "apellido2": null}

Entrada: John Smith
Salida: {"tratamiento": null, "nombre": "John", "apellido1": "Smith", "apellido2": null}

Entrada: {nombre_completo}
Salida:
```

El segundo ejemplo muestra además una decisión que hay que tomar a propósito: "Fernández de la Fuente" puede ser un apellido compuesto o dos apellidos. Si tu caso no admite ambigüedad, dilo en la instrucción; si la admite, añade un campo `"dudoso": true` y revísalo a mano.

Lo mismo con datos poco precisos. Al extraer citas de mensajes:

```text
Extrae la cita del mensaje.

Mensaje: "Nos vemos mañana a las 15:00 en la sala B para el presupuesto."
Cita: {"fecha": "relativa: mañana", "hora": "15:00", "lugar": "sala B", "tema": "presupuesto"}

Mensaje: "¿Hablamos el lunes a primera hora? Te paso el enlace de Teams."
Cita: {"fecha": "relativa: lunes", "hora": "aprox. primera hora", "lugar": "Teams", "tema": null}

Mensaje: "A ver si quedamos un día de estos para lo de la feria."
Cita: {"fecha": null, "hora": null, "lugar": null, "tema": "feria"}

Mensaje: {mensaje}
Cita:
```

Sin el segundo y el tercer ejemplo, el modelo tiende a convertir "a primera hora" en "09:00" y "un día de estos" en una fecha concreta. Los ejemplos le enseñan a no inventar precisión que el texto no tiene.

## Ejemplos con razonamiento

Puedes mostrar no solo la respuesta, sino cómo se llega a ella. Sirve para tareas de criterio, en las que el porqué importa tanto como la etiqueta:

```text
Clasifica la prioridad de la incidencia y explica brevemente por qué.

Incidencia: "No puedo descargar la factura de marzo, la necesito para la declaración del viernes."
Razonamiento: Afecta a un solo usuario y hay alternativa (enviársela por correo), pero tiene un
plazo cercano.
Prioridad: MEDIA

Incidencia: "Desde esta mañana ningún comercial puede entrar en el CRM."
Razonamiento: Afecta a todo un equipo, bloquea el trabajo y no hay alternativa.
Prioridad: CRÍTICA

Incidencia: "Sería útil poder exportar el informe en Excel."
Razonamiento: Es una petición de mejora; no bloquea nada.
Prioridad: BAJA

Incidencia: {incidencia}
Razonamiento:
```

Con modelos pequeños o locales, este formato mejora mucho la consistencia. Con modelos razonadores, la parte de razonamiento de los ejemplos aporta menos (ya razonan por su cuenta), pero sigue sirviendo para que la explicación sea breve y auditable.

## Cuándo no usar few-shot

- En tareas de conocimiento general o sin formato especial: complicas el prompt y tardas más en escribirlo sin ganar nada.
- Si la tarea es demasiado compleja o no tienes ejemplos adecuados: unos ejemplos malos confunden más que ayudan.
- Con modelos razonadores, los ejemplos muy detallados de razonamiento paso a paso pueden limitar al modelo más que ayudarle. Ahí suele bastar con describir bien la tarea y dar ejemplos solo de la salida.
