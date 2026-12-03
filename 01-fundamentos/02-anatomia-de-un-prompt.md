# Anatomía de un prompt

Un prompt puede tener, aunque no siempre, cuatro partes principales:

1. **Tarea o instrucción**: lo que se espera que el modelo haga.
2. **Contexto** (opcional): información adicional que ayuda al modelo a entender mejor la tarea o a generar una respuesta más precisa.
3. **Datos de entrada**: los detalles concretos o la información que el modelo debe procesar o tener en cuenta.
4. **Indicador de salida**: cómo se espera que sea el resultado (tabla, nivel de detalle, resumen, longitud, formato).

A estas cuatro conviene añadir dos más, muy habituales en prompts profesionales:

5. **Ejemplos**: muestras de entrada y salida que enseñan el patrón mejor que cualquier descripción (ver [few-shot](../02-tecnicas/01-zero-one-few-shot.md)).
6. **Restricciones**: límites explícitos de lo que se puede o no se puede hacer (longitud, tono, temas excluidos, qué hacer si falta información).

La efectividad de un prompt depende en gran medida de la claridad y de la cantidad de información útil que demos al modelo.

## Un ejemplo con las cuatro partes

```text
Escribe un resumen del libro "1984", de George Orwell, donde describe una sociedad totalitaria y
distópica donde el "Gran Hermano" vigila y controla cada aspecto de la vida de las personas.
Enfócate en los temas de vigilancia, control gubernamental y resistencia individual. Por favor,
asegúrate de que el resumen no exceda de 300 palabras.
```

| Parte | En el ejemplo |
|---|---|
| Tarea | Escribe un resumen del libro "1984" |
| Contexto | Sociedad totalitaria y distópica, el Gran Hermano vigila y controla |
| Datos de entrada | Los temas: vigilancia, control gubernamental, resistencia individual |
| Indicador de salida | No más de 300 palabras |

## Comparar variantes

Lo instructivo es lanzar el mismo encargo con más o menos partes y comparar:

```text
Escribe un resumen del libro "1984"
```

```text
Escribe una sinopsis detallada del libro "1984" de George Orwell. Enfócate en los temas de
vigilancia, control gubernamental y resistencia individual. Al final de la sinopsis incluye las
principales tesis de la crítica literaria publicada sobre esta novela.
```

Y como seguimiento en la misma conversación:

```text
Ahonda en la perspectiva crítica. Por ejemplo, tanto por qué se considera una novela visionaria
como las críticas negativas.
```

Y una versión con rol en el mensaje de sistema (ver [roles de mensaje](03-mensajes-y-system-prompt.md)):

```text
SYSTEM: You are an English literature professor and literary critic.

USER: Write a long summary of 1984, by George Orwell. I am teaching a class on it and I need to
focus on the description of the totalitarian society where every aspect of people's lives is
monitored at all times. Focus on the topics of government surveillance and control, thought
control and individual resistance. Also include notes on the main critical studies on the novel.
```

Reto: haz lo mismo con tu novela favorita.

## Plantilla de referencia

Para prompts más largos, una estructura con secciones etiquetadas hace que cada parte sea fácil de localizar para el modelo y para ti cuando lo revises:

```text
<rol>
Eres ...
</rol>

<contexto>
Quién soy, para qué es esto, qué sabe ya el lector...
</contexto>

<tarea>
Qué tienes que hacer, en pasos si hace falta.
</tarea>

<datos>
El texto, la tabla o el documento a procesar.
</datos>

<restricciones>
- Longitud, tono, idioma.
- Qué evitar.
- Qué hacer si falta información: decirlo, no inventar.
</restricciones>

<formato_salida>
Cómo quiero la respuesta.
</formato_salida>
```

No hace falta usar siempre todas las secciones. Un buen prompt tiene las que la tarea necesita y ninguna más (ver [prompt stuffing](../04-riesgos/03-antipatrones.md)).

## Prompts como plantillas

En cuanto un prompt se reutiliza, conviene separar la parte fija de la variable con marcadores:

```text
Resume el siguiente {tipo_documento} para {audiencia} en no más de {n_palabras} palabras.
Enfócate en {temas}.

<documento>
{texto}
</documento>
```

Esto permite versionarlo, compartirlo y probar cambios de forma controlada. Ver [biblioteca de prompts](../05-practica/01-biblioteca-de-prompts.md).
