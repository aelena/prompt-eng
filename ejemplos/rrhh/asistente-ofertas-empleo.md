# Asistente para redactar ofertas de empleo

**Técnicas:** asistente personalizado (GPT, Proyecto, Gem), interacción invertida, plantilla · **Nivel:** intermedio · **Ver:** [instrucciones personalizadas](../../05-practica/03-instrucciones-personalizadas.md)

## Objetivo

Crear sin programar un asistente que redacte ofertas de empleo y descripciones de puesto atractivas, con el tono y la estructura de la empresa.

## Configuración

Al crear el asistente, el propio constructor (GPT Builder en ChatGPT, por ejemplo) hace preguntas. Estas son las respuestas que se dieron en clase, en orden:

```text
Me gustaría tener un asistente que escribiera ofertas de trabajo y descripciones de puesto
perfectas y atractivas. Trabajo en una empresa del sector tecnología y software que busca perfiles
jóvenes y perfiles medios, y siempre tenemos distintas vacantes. El mercado está difícil para
encontrar a los mejores candidatos, así que necesitamos ofertas y descripciones atractivas e
interesantes. Nuestra retribución y condiciones están a la altura.
```

```text
Se trata casi siempre de vacantes en tecnología, gestión de proyectos, programación y cloud
computing. Estamos incorporando machine learning e inteligencia artificial. Necesitamos gente que
domine el inglés, con preferencia por entornos internacionales. El tono de las ofertas debería
transmitir energía y entusiasmo por la tecnología y las posibilidades que nos abre. Siendo
profesionales, queremos transmitir también un ambiente no tan serio, más moderno e informal, pero
que no dé vergüenza ajena, claro.
```

```text
Incluye siempre que trabajamos fundamentalmente en remoto y que hay gente de muchos sitios del
mundo. El horario también permite bastante flexibilidad para que puedas combinarlo sin problema
con tu rutina.
```

```text
Sí, puedes pedir aclaraciones cuando sea necesario para producir una excelente oferta.
```

```text
Mayormente profesional, pero está bien dar un toque más joven y fresco. Queremos transmitir la
impresión de una startup rápida y dinámica más que la de una consultora o un bufete de abogados
serios.
```

## Uso

```text
Crea una descripción de puesto para un ingeniero de software fullstack con experiencia en AWS y
Azure que quiera dar un salto en su carrera a proyectos más interesantes.
```

Después, añade una plantilla de estructura a las instrucciones del asistente:

```text
En cada oferta tiene que haber al menos tres partes. Una primera que describa la posición en
aproximadamente 100 palabras; una segunda con una lista de entre 7 y 10 responsabilidades del
puesto, y una tercera con una lista de 5 habilidades blandas y rasgos de personalidad que
buscamos. Finalmente, el requisito de idioma.
```

## Qué observar

- Las respuestas del constructor se convierten en las instrucciones del asistente. Léelas después: a veces el constructor resume y pierde matices.
- Añadir la plantilla de estructura hace que todas las ofertas sean comparables.
- Como documento de conocimiento se puede subir un libro o guía de redacción de ofertas, para que el asistente lo use como referencia de estilo.

## Variaciones

- Haz el mismo asistente como Proyecto en Claude o Gem en Gemini y compara.
- Intenta "romperlo": pídele algo que no sea una oferta de empleo. ¿Se mantiene en su ámbito?
