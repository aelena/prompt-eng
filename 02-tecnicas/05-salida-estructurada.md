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

## Cómo describir el esquema en el prompt

Hay tres formas, de más informal a más estricta. Las tres funcionan con los modelos actuales; elige según quién vaya a leer y mantener el prompt.

**Un JSON de ejemplo con anotaciones.** La más legible para personas que no programan.

```text
{
  "titulo": "texto",
  "año": número entero entre 1000 y 2100,
  "generos": ["texto"],
  "valoracion": número de 0 a 5 o null
}
```

**Tipos al estilo TypeScript.** Muy compacta y precisa para campos opcionales (`?`) y valores cerrados (`|`).

```text
interface Libro {
  titulo: string;
  año: number;
  generos: string[];
  valoracion?: number;                 // de 0 a 5
  formato: "tapa dura" | "bolsillo" | "digital";
}
```

**JSON Schema.** La forma formal, con campos obligatorios, rangos y patrones. Es la que aceptan las APIs de salida estructurada, así que si vas a pasar a la API, empieza por aquí y usarás el mismo esquema en el prompt y en el código.

## Restringir los valores

Cuanto menos margen deje cada campo, menos variación habrá entre respuestas.

- **Categorías cerradas.** Enumera los valores permitidos: `"categoria": uno de "tecnico" | "negocio" | "creativo" | "personal"`. Un campo `"categoria": "texto"` producirá sinónimos, mayúsculas distintas y categorías nuevas.
- **Números con rango y tipo.** "Entero de 1 a 5" en lugar de "una puntuación".
- **Fechas y formatos normalizados.** "Fecha en formato AAAA-MM-DD", "teléfono con prefijo internacional, +34...".

## Datos que faltan: null o valor por defecto

Son dos decisiones distintas y conviene tomarlas a propósito:

- **null** cuando el dato debería venir del texto y no viene. Es la opción segura para extracción: impide que el modelo invente o estime. Prefiere `null` a una cadena vacía: el código distingue mejor "no hay dato" de "dato vacío".
- **Valor por defecto** cuando hay una respuesta razonable si el usuario no dice nada, típicamente en configuraciones:

```text
Extrae las preferencias del usuario. Si no menciona alguna, usa el valor por defecto:
{
  "tema": "claro" (por defecto) | "oscuro",
  "idioma": "es" (por defecto) | otro código ISO,
  "notificaciones": true (por defecto) | false,
  "tamaño_letra": 14 (por defecto) | número
}

Preferencias: "Prefiero el modo oscuro y la letra más grande, a 18."
```

## Listas

Las listas son donde más fallan las extracciones: elementos que faltan, elementos inventados, listas vacías mal representadas.

- **Longitud fija o variable.** Si quieres exactamente tres puntos, dilo. Si es variable, dilo también, y di qué devolver cuando no hay ninguno: `[]`, no `null` ni un elemento de relleno.
- **Un campo de recuento.** Añadir `"total": número` junto a la lista ayuda a detectar respuestas cortadas o incoherentes: si el total no coincide con la longitud de la lista, algo ha ido mal. No garantiza que no falte nada en el texto original, pero es una comprobación barata.
- **Una cita por elemento.** En extracciones, pedir el fragmento literal de cada elemento (`"cita": "..."`) permite comprobar en el código que cada elemento existe de verdad.

```text
Extrae todas las tareas acordadas en la reunión.
{
  "tareas": [
    {
      "tarea": "texto",
      "responsable": "nombre o null si no se asignó",
      "fecha_limite": "AAAA-MM-DD o null",
      "cita": "frase literal de la transcripción"
    }
  ],
  "total": número de tareas en la lista
}
Si no se acordó ninguna tarea, devuelve "tareas": [] y "total": 0.
```

## Formato de éxito y de error

Un programa que lee la respuesta necesita saber si la extracción salió bien sin tener que interpretar texto. Define las dos formas:

```text
Si puedes extraer los datos:
{"ok": true, "datos": {...}}

Si no puedes (texto vacío, ilegible o sin la información pedida):
{"ok": false, "error": "qué ha fallado", "datos_parciales": {...lo que sí se pudo extraer...}}
```

`datos_parciales` evita perder lo que sí se extrajo. Ver más en [casos límite y prompts defensivos](../04-riesgos/04-casos-limite.md).

## Formato según el caso

A veces la forma de la respuesta debe depender de lo que el modelo detecte. Por ejemplo, en un triaje de incidencias:

```text
Clasifica la incidencia según su gravedad y responde con la línea correspondiente:

- CRÍTICA (sistema caído, problema de seguridad, pérdida de datos):
  CRÍTICA | categoría | acción inmediata | a quién avisar
- ALTA (afecta a varios usuarios o a la facturación):
  ALTA | categoría | acción sugerida
- MEDIA (un usuario afectado, hay alternativa):
  MEDIA | categoría | acción sugerida
- BAJA (dudas, peticiones de mejora):
  BAJA | categoría

Incidencia: "No puedo entrar en la cuenta. He restablecido la contraseña dos veces y sigue dando
error. Todo mi equipo está bloqueado sin acceso al panel."
```

Funciona bien cuando lo lee una persona. Si lo lee un programa, es más robusto un único esquema JSON con un campo que discrimine (`"gravedad"`) y campos opcionales según el caso.

## Por qué falla el JSON y cómo arreglarlo

Los fallos de lectura más habituales son siempre los mismos:

| Fallo | Arreglo en el prompt | Arreglo en el código |
|---|---|---|
| El JSON viene dentro de un bloque de código Markdown o con texto alrededor | "Responde solo con el objeto JSON, sin texto antes ni después" | Quitar los marcadores de bloque y extraer desde la primera `{` |
| Coma después del último elemento | Mostrar un ejemplo válido | Un parser tolerante o una librería de reparación de JSON |
| Comillas o saltos de línea sin escapar dentro de un texto | Pedir que los textos citados se escapen correctamente | Ídem; o pedir citas cortas |
| Respuesta cortada a mitad | Pedir respuestas más compactas | Subir el límite de tokens de salida; detectar que el JSON no cierra y reintentar |
| Un campo con otro nombre o de otro tipo | Esquema con tipos y valores cerrados | Validar contra el esquema y reintentar pasando el error |

Con salida estructurada nativa de la API, los cuatro primeros desaparecen. Por eso es la opción preferible siempre que esté disponible.

Pedir al modelo que revise su propia salida antes de responder ("comprueba que todos los campos obligatorios están y que las fechas son válidas") reduce errores, pero no sustituye a la validación en el código: el modelo puede afirmar que lo ha comprobado y no haberlo hecho bien.

## Otros formatos

JSON no es la única opción:

| Formato | Úsalo cuando | Cuidado con |
|---|---|---|
| **JSON** | Lo va a leer un programa o una API | Sintaxis estricta; un fallo rompe todo |
| **YAML** | Lo va a leer o editar una persona; ficheros de configuración (Docker Compose, Kubernetes, GitHub Actions); necesitas comentarios | Es sensible a la sangría: un espacio de más cambia el significado |
| **XML** | Integración con sistemas antiguos o empresariales que lo exigen | Indica qué va en atributos y qué en elementos |
| **Plantilla de texto** con secciones o huecos | Informes, fichas o documentos estándar que leerá una persona | No es fácil de procesar con código |

Una plantilla con huecos es la forma más sencilla de conseguir documentos homogéneos sin JSON:

```text
Completa esta ficha para el producto descrito:

FICHA DE PRODUCTO
Nombre: ___
Eslogan: ___
Usuario objetivo: ___
Problema que resuelve: ___
Funciones clave:
  1. ___
  2. ___
  3. ___
Qué lo diferencia: ___

Producto: {descripción}
```
