# Investigación de un sector

**Técnicas:** system prompt, rol, estructura de la petición · **Nivel:** inicial · **Ver:** [roles de mensaje](../../01-fundamentos/03-mensajes-y-system-prompt.md)

## Objetivo

Obtener un análisis sectorial estructurado y ver el efecto del rol en el mensaje de sistema.

## Prompts

**1. Sin rol**

```text
Analyze the current state of the Testing, Inspection and Certification industry and its trends,
challenges, and opportunities, including relevant data and statistics. Provide a list of key
players and a short and long-term industry forecast, and explain any potential impact of current
events or future developments.
```

**2. Con rol en el mensaje de sistema**

```text
SYSTEM: You are a researcher in a consultancy focusing on professional B2B services.

USER: [el mismo prompt]
```

**3. Otro sector, otro rol**

```text
[SYSTEM]: You are a researcher in a consultancy focusing on specialized technical markets.

Analyze the current state of the sub-10nm microchip industry and its trends, challenges, and
opportunities, including relevant data and statistics. Provide a list of key players and a short
and long-term industry forecast, and explain any potential impact of current events or future
developments.
```

## Qué observar

- La estructura de la petición (estado actual, tendencias, retos, oportunidades, actores, previsión, impacto) se traslada a la estructura de la respuesta.
- Los "datos y estadísticas" son el punto débil: sin búsqueda web ni documentos, el modelo puede dar cifras desactualizadas o inventadas. Verifícalas o activa la búsqueda.
- Se probó también con modelos abiertos (Llama 3 vía Replicate). Compara un modelo abierto con uno comercial.

## Variaciones

- Activa la búsqueda web o un modo de investigación profunda y compara.
- Añade "marca con [VERIFICAR] cada cifra que no proceda de una fuente que puedas citar".
- Pide la salida como informe ejecutivo de una página.
