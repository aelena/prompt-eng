# Delimitadores y formato

## Por qué delimitar

Los delimitadores indican al modelo qué partes del prompt son qué: instrucciones, contexto, datos, ejemplos. Sin ellos, el modelo puede confundir el texto a procesar con una instrucción, sobre todo en prompts largos.

Sirven para tres cosas:

1. **Claridad**: el modelo distingue sin esfuerzo cada parte.
2. **Seguridad**: el texto externo queda marcado como dato y no como orden (ver [seguridad](../04-riesgos/02-seguridad.md)).
3. **Mantenimiento**: tú localizas y cambias cada parte sin tocar el resto.

## Tipos de delimitadores

Cualquier convención sirve si es consistente: comillas, comillas triples, almohadillas, `<>`, guiones, etiquetas XML, cabeceras Markdown.

Comillas triples:

```text
Resume el texto delimitado por comillas triples en una sola frase.

"""
Texto a resumir...
"""
```

Etiquetas XML (las recomienda Anthropic y funcionan bien con todos los modelos actuales):

```text
<instrucciones>
Analiza la reseña y clasifica el sentimiento como POSITIVO, NEGATIVO o NEUTRO.
</instrucciones>

<reseña>
El producto llegó a tiempo y funciona bien, pero el embalaje estaba dañado.
</reseña>
```

Cabeceras Markdown (OpenAI recomienda Markdown para la estructura general y XML para los bloques de datos):

```text
# Rol
Eres un analista de producto.

# Instrucciones
- Clasifica cada reseña.
- Extrae los aspectos mencionados.

# Restricciones
- No inventes aspectos que no aparezcan en el texto.
```

## Anidar y referenciar

Las etiquetas se pueden anidar y se pueden citar por su nombre en las instrucciones:

```text
<documentos>
  <documento id="1" fuente="informe_2023.pdf">
  ...
  </documento>
  <documento id="2" fuente="informe_2024.pdf">
  ...
  </documento>
</documentos>

Compara las conclusiones de los documentos dentro de <documentos>. Cita el id del documento en
cada afirmación.
```

Los nombres de etiqueta no son mágicos: elige nombres que describan su contenido y úsalos siempre igual.

## Especificar el formato de salida

Pide el formato de forma explícita y, si importa, muestra un ejemplo:

```text
Extrae de la siguiente nota de reunión las fechas, las personas y las decisiones.

Devuelve el resultado con este formato exacto:

## Fechas
- ...

## Personas
- ...

## Decisiones
- ...
```

Para JSON:

```text
Devuelve únicamente un objeto JSON válido, sin texto antes ni después, con esta forma:
{"sentimiento": "positivo|negativo|neutro", "aspectos": ["..."], "puntuacion": 1-5}
```

Si trabajas desde una API, es mejor usar la salida estructurada del proveedor en lugar de confiar en el prompt (ver [salida estructurada](../02-tecnicas/05-salida-estructurada.md)).

## El formato del prompt influye en el de la respuesta

Si escribes el prompt en Markdown con muchas listas, la respuesta tenderá a venir en Markdown con muchas listas. Si quieres prosa, escribe el prompt en prosa. Es una forma sencilla de orientar el estilo sin decirlo.

## Orden de las partes

Dos recomendaciones prácticas:

- **Documentos largos arriba, pregunta abajo.** Con contextos largos, poner los datos primero y la pregunta o instrucción al final suele dar mejores resultados.
- **Lo fijo primero, lo variable después.** Si usas una API con caché de prompts, coloca al principio lo que no cambia (instrucciones, ejemplos) y al final lo que cambia en cada llamada (los datos). Así la parte fija se reutiliza de una llamada a otra y la petición sale más barata y más rápida.

```text
# Instrucciones          <- estático, se cachea
# Ejemplos               <- estático, se cachea
# Datos a procesar       <- variable, no se cachea
```
