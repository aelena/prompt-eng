# Describir herramientas para un agente

**Técnicas:** descripción de herramientas, cuándo usarla y cuándo no, errores que explican · **Nivel:** avanzado · **Ver:** [agentes y herramientas](../../06-avanzado/03-agentes-y-herramientas.md#describir-una-herramienta), [notebook del agente con herramientas](../../notebooks/05-agente-con-herramientas.ipynb)

## Objetivo

Un agente decide qué herramienta usar, cuándo y con qué parámetros leyendo solo su nombre, su descripción y su esquema. Este ejemplo muestra tres herramientas de un asistente de atención al cliente con una descripción floja y una buena, y el error típico que provoca cada versión floja.

## Prompts

Las definiciones van en el formato JSON de *function calling* que usan casi todas las APIs y los servidores MCP. Lo que importa es el texto de `description`.

**1. Descripciones flojas**

```json
[
  {
    "name": "buscar",
    "description": "Busca clientes",
    "parameters": {
      "type": "object",
      "properties": {"q": {"type": "string"}},
      "required": ["q"]
    }
  },
  {
    "name": "pedidos",
    "description": "Obtiene pedidos",
    "parameters": {
      "type": "object",
      "properties": {"cliente": {"type": "string"}},
      "required": ["cliente"]
    }
  },
  {
    "name": "devolucion",
    "description": "Crea una devolución",
    "parameters": {
      "type": "object",
      "properties": {"pedido": {"type": "string"}, "motivo": {"type": "string"}},
      "required": ["pedido"]
    }
  }
]
```

**2. Descripciones buenas**

```json
[
  {
    "name": "buscar_cliente",
    "description": "Busca clientes en el CRM por una parte del nombre, el CIF o el correo. Devuelve hasta 10 resultados con id, nombre, CIF y fecha del último pedido. Úsala siempre antes de consultar pedidos: las demás herramientas necesitan el id del cliente, no su nombre. La búsqueda es literal: si no hay resultados, prueba con una sola palabra del nombre o con el CIF antes de concluir que el cliente no existe.",
    "parameters": {
      "type": "object",
      "properties": {
        "consulta": {"type": "string", "description": "Parte del nombre, CIF o correo. Ejemplo: 'Ebro' o 'B50123456'."}
      },
      "required": ["consulta"]
    }
  },
  {
    "name": "pedidos_de_cliente",
    "description": "Lista los pedidos de un cliente, del más reciente al más antiguo, con número, fecha, importe en euros y estado (preparando, enviado, entregado, devuelto). Necesita el id que devuelve buscar_cliente. No sirve para buscar un pedido por su número: para eso, pregunta al usuario por el cliente.",
    "parameters": {
      "type": "object",
      "properties": {
        "id_cliente": {"type": "string", "description": "Id del cliente, por ejemplo 'C-0042'."},
        "limite": {"type": "integer", "description": "Cuántos pedidos devolver. Por defecto 5."}
      },
      "required": ["id_cliente"]
    }
  },
  {
    "name": "crear_devolucion",
    "description": "Abre una devolución de un pedido entregado. Es irreversible: genera la etiqueta de envío y avisa al almacén. Úsala solo cuando el usuario haya pedido expresamente la devolución y hayas confirmado con él el número de pedido. Solo admite pedidos en estado 'entregado' y con menos de 30 días desde la entrega; si no se cumple, devuelve un error que explica el motivo.",
    "parameters": {
      "type": "object",
      "properties": {
        "numero_pedido": {"type": "string", "description": "Número de pedido, formato PED-123456."},
        "motivo": {"type": "string", "enum": ["defectuoso", "no_conforme", "desistimiento"]}
      },
      "required": ["numero_pedido", "motivo"]
    }
  }
]
```

**3. Los mensajes de error, también**

```text
Flojo:
  Error 400

Bueno:
  No se puede crear la devolución: el pedido PED-557201 se entregó hace 41 días y el plazo es
  de 30. Si el producto es defectuoso, está en garantía: ofrece al cliente tramitarlo como
  garantía con el equipo de atención (no hay herramienta para eso).
```

## Qué observar

| Descripción floja | Error típico que provoca |
|---|---|
| `buscar`: "Busca clientes" | Busca "Talleres del Ebro", no encuentra "Talleres Ebro S.L." y concluye que el cliente no existe |
| `pedidos(cliente)` con un texto libre | Le pasa el nombre en lugar del id, o se salta `buscar` |
| `devolucion` sin condiciones | Abre la devolución en cuanto el cliente la menciona, sin confirmar el pedido, o la intenta con un pedido aún en camino |
| `Error 400` | Repite la misma llamada o se rinde sin explicar por qué |

- **Una buena descripción responde a cinco preguntas**: qué hace, qué devuelve, cuándo usarla, cuándo no, y qué hacer si no encuentra nada o falla.
- **Las dependencias entre herramientas se dicen**: "necesita el id que devuelve `buscar_cliente`". El modelo no las adivina.
- **Lo irreversible se marca como tal** en la descripción. Y además se controla en el código: la descripción reduce los errores, pero la confirmación humana para lo irreversible no debe depender de que el modelo la respete (ver el [notebook](../../notebooks/05-agente-con-herramientas.ipynb)).
- **Los `enum`** cierran los valores posibles: el modelo no puede inventar un motivo nuevo.
- **El error es un prompt más.** Lo lee el modelo, así que tiene que explicar qué ha pasado y qué hacer a continuación.

## Variaciones

- Pide a un modelo que revise tus descripciones: "Eres un agente que solo ve estas definiciones. Para cada herramienta, dime en qué situaciones dudarías entre usarla o no, y qué parámetro podrías rellenar mal."
- Añade una cuarta herramienta que se solape con una existente (por ejemplo `buscar_empresa`) y observa cómo el agente duda entre las dos. Luego fusiónalas.
- Escribe las descripciones en inglés y en castellano y compara: con modelos actuales, el idioma importa menos que la claridad.
