# Correo de prospección personalizado

**Técnicas:** one-shot de voz de marca, palabras prohibidas, restricciones de longitud · **Nivel:** inicial · **Ver:** [zero, one y few-shot](../../02-tecnicas/01-zero-one-few-shot.md), [instrucciones personalizadas](../../05-practica/03-instrucciones-personalizadas.md)

## Objetivo

Escribir un primer correo a un cliente potencial que no suene a plantilla ni a texto generado.

## Prompt

```text
Escribe un correo de primer contacto para {nombre}, {cargo} en {empresa}.

<sobre_la_persona>
{lo relevante de su perfil profesional o de una noticia reciente de su empresa}
</sobre_la_persona>

<nuestra_oferta>
{qué hacemos y para quién, en dos frases}
</nuestra_oferta>

<ejemplo_de_nuestro_estilo>
Asunto: Vuestro nuevo almacén de Zaragoza

Hola, Marta:

Leí que abrís almacén en Zaragoza en septiembre. Cuando Logística Pérez hizo lo mismo el año
pasado, el cuello de botella fueron los primeros tres meses de inventario. Les ayudamos a
reducir las roturas de stock a la mitad.

¿Te encaja una llamada de 20 minutos la semana que viene para contarte cómo?

Un saludo,
Luis
</ejemplo_de_nuestro_estilo>

Requisitos:
- Mismo tono y estructura que el ejemplo: un hecho concreto sobre ellos, un caso nuestro
  relacionado, una pregunta.
- Menos de 90 palabras. Asunto de menos de 7 palabras, sin mayúsculas innecesarias.
- No uses: "espero que estés bien", "sinergia", "soluciones innovadoras", "líder del sector",
  "me pongo en contacto contigo", "no dudes en".
- Tutea.
```

## Qué observar

- El ejemplo enseña la estructura mejor que cualquier descripción. Prueba a quitarlo y compara.
- La lista de palabras prohibidas elimina las fórmulas que delatan un correo masivo.
- Si el hecho sobre la persona es flojo, el correo será flojo: el prompt no puede inventar relevancia.

## Variaciones

- Pide tres versiones con ángulos distintos (ahorro, riesgo, crecimiento) y elige.
- Pide el segundo correo de seguimiento, una semana después, sin repetir el primero.
