# Salida estructurada

Cuando la respuesta del modelo la va a leer un programa y no una persona, necesitas que tenga una forma exacta: un JSON con unos campos, una lista con unas etiquetas, una tabla con unas columnas.

## Por qué

- Un texto libre hay que interpretarlo; un JSON se lee directamente.
- Puedes validar la salida: si falta un campo o un valor no es válido, lo sabes.
- Permite encadenar pasos (ver [chaining](02-batch-y-chaining.md)) sin intervención humana.

## Desde el prompt

Desde un chat, o con modelos que no ofrecen salida estructurada, se pide en el prompt:

```text
Analiza la siguiente reseña y devuelve únicamente un objeto JSON válido, sin texto antes ni
después, con estos campos:

- "sentimiento": uno de "positivo", "negativo", "neutro"
- "aspectos": lista de aspectos del producto mencionados (envío, calidad, precio...)
- "puntuacion": entero de 1 a 5
- "resumen": una frase de menos de 15 palabras

<reseña>
El producto llegó rápido pero la calidad es mediocre para el precio.
</reseña>
```

Respuesta esperada:

```json
{
  "sentimiento": "neutro",
  "aspectos": ["envío", "calidad", "precio"],
  "puntuacion": 3,
  "resumen": "Entrega rápida pero relación calidad-precio mejorable"
}
```

Mejora la fiabilidad si:

- Das un ejemplo de salida completo (one-shot de formato).
- Enumeras los valores permitidos para cada campo.
- Dices qué hacer cuando falta información: `null`, cadena vacía, o un valor como `"desconocido"`.

Aun así, desde el prompt no hay garantía: a veces el modelo añade texto, cierra mal un corchete o se inventa un campo.

## Desde la API

Los principales proveedores ofrecen **salida estructurada** nativa: le pasas un esquema (JSON Schema, o una clase Pydantic o Zod a través del SDK) y el proveedor garantiza que la respuesta lo cumple. Es preferible siempre que esté disponible.

Las descripciones del esquema importan tanto como el prompt. Compara:

```python
class Reseña(BaseModel):
    sentimiento: str
    puntuacion: int
```

```python
class Reseña(BaseModel):
    sentimiento: Literal["positivo", "negativo", "neutro"] = Field(
        description="Sentimiento global de la reseña, no de un aspecto aislado")
    puntuacion: int = Field(ge=1, le=5,
        description="Puntuación que daría el cliente, de 1 (muy mala) a 5 (excelente)")
    aspectos: list[str] = Field(
        description="Aspectos mencionados explícitamente. No incluyas aspectos deducidos")
```

El segundo esquema es en sí mismo un prompt: tipos restringidos, rangos y una descripción que fija el criterio.

## Cuándo usarla

| Usa salida estructurada | No hace falta |
|---|---|
| Extracción de datos de documentos | Texto para que lo lea una persona |
| Clasificación con etiquetas fijas | Lluvia de ideas |
| Respuestas que alimentan otro paso o una base de datos | Respuestas conversacionales |
| Llamadas a herramientas | |

## Combinar con otras técnicas

- **Con few-shot**: ejemplos de entrada y su JSON de salida enseñan el criterio además del formato.
- **Con razonamiento**: añade un campo `"razonamiento"` **antes** de los campos de respuesta. El modelo genera en orden, así que razonará antes de decidir. Si lo pones después, solo justificará lo que ya decidió.

```json
{
  "razonamiento": "...",
  "sentimiento": "...",
  "puntuacion": 0
}
```
