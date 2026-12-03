# Prompts para generar imágenes

Los generadores de imagen actuales entienden frases completas, siguen instrucciones detalladas, escriben texto legible dentro de la imagen y permiten editar una imagen conversando. Las listas de palabras clave separadas por comas que se usaban hace unos años ya no hacen falta: describe la imagen como se la describirías a un fotógrafo o a un ilustrador.

## Las partes de un prompt de imagen

| Parte | Pregunta | Ejemplo |
|---|---|---|
| Sujeto | ¿Qué aparece? | Una panadera sacando pan del horno |
| Escenario | ¿Dónde y cuándo? | Obrador pequeño de pueblo, primera hora de la mañana |
| Estilo y medio | ¿Foto, ilustración, acuarela, 3D? | Fotografía documental |
| Composición | ¿Encuadre, punto de vista, plano? | Plano medio, ligeramente lateral, la panadera a la izquierda |
| Luz | ¿De dónde viene y cómo es? | Luz cálida del horno y luz fría de la ventana |
| Ambiente | ¿Qué debe transmitir? | Oficio, calma, madrugada |
| Detalles | ¿Qué tiene que estar sí o sí? ¿Formato? | Harina en el aire; formato horizontal 3:2 |

Juntas, en prosa:

```text
Fotografía documental de una panadera sacando hogazas del horno en un obrador pequeño de pueblo,
a primera hora de la mañana. Plano medio, ligeramente lateral, con la panadera a la izquierda y
el horno abierto a la derecha. La luz cálida del horno ilumina su cara y la harina suspendida en
el aire; por la ventana del fondo entra una luz azulada de amanecer. Ambiente tranquilo, de
oficio. Formato horizontal 3:2.
```

No hace falta rellenar todas las partes. Lo que no especificas, el generador lo decide, y a veces es justo lo que quieres. Pero si el resultado no te convence, la causa suele ser una parte que no dijiste.

## Consejos que funcionan

- **Describe lo que quieres, no lo que no quieres.** "Una calle vacía" funciona mejor que "una calle sin gente", que a veces trae gente. Algunas herramientas tienen un campo aparte para excluir elementos; úsalo para eso.
- **El texto dentro de la imagen, entre comillas** y con su ubicación: `un cartel en la puerta que dice "Abierto desde 1952"`. Revisa siempre la ortografía del resultado, sobre todo con tildes y eñes.
- **Formato desde el principio**: vertical para redes, horizontal para presentaciones, cuadrado para catálogos. Recortar después pierde la composición.
- **Para uso profesional, di el uso**: "imagen de cabecera para un artículo de blog, con espacio libre a la derecha para el titular".
- **Itera editando, no reescribiendo.** Si la imagen está casi bien, pide el cambio concreto ("la misma escena, pero de noche y con la persiana medio bajada") en lugar de empezar de cero. Igual que con el texto: un cambio cada vez.
- **Imágenes de referencia**: muchos generadores aceptan una imagen para tomar el estilo, la composición o un personaje. Di qué tomar de ella y qué no.

## Coherencia entre imágenes

Para una serie (un personaje que aparece en varias ilustraciones, un catálogo con el mismo estilo) define una vez la descripción fija y repítela igual en cada prompt:

```text
Estilo de la serie: ilustración plana, colores limitados a azul marino, mostaza y blanco roto,
trazo grueso, sin degradados, fondo liso.
Personaje: Lucía, mujer de unos 40 años, pelo corto rizado y gris, gafas redondas rojas,
chaqueta de punto mostaza.

Escena 3: Lucía explicando un gráfico a dos compañeros frente a una pizarra.
```

Si el generador permite imagen de referencia, usa la primera ilustración buena como referencia de las siguientes.

## Para qué sirve el modelo de texto

Un modelo de chat es un buen asistente para escribir prompts de imagen:

```text
Voy a generar la imagen principal de la página de inicio de una gestoría para autónomos en
Zaragoza. Quiero que transmita cercanía y orden, sin tópicos de banco de imágenes (nada de
apretones de manos ni gente sonriendo a cámara).

Propón tres prompts para un generador de imagen, cada uno con una idea visual distinta.
Para cada uno: el prompt completo en prosa y una línea sobre qué transmite.
```

## Derechos y responsabilidad

- **Estilos de artistas vivos.** Pedir "al estilo de" un ilustrador o fotógrafo concreto plantea problemas éticos y, cada vez más, legales, y muchos generadores lo bloquean. Describe las características del estilo que buscas (paleta, trazo, composición) en lugar del nombre.
- **Personas reales, marcas y obras protegidas.** No generes imágenes de personas reales identificables sin su permiso, ni uses logotipos o personajes de terceros.
- **Transparencia.** Las imágenes que parecen reales y muestran personas, lugares o hechos que no existieron deben identificarse como generadas por IA; en la Unión Europea es una obligación del Reglamento de IA. En comunicación de empresa, indícalo aunque no sea obligatorio.
- **Revisa el resultado como revisarías una foto de stock**: manos y dedos, texto, logotipos inventados, detalles que no cuadran con la realidad (un enchufe de otro país, una señal de tráfico que no existe en España).
