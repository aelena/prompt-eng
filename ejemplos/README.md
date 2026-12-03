# Ejemplos

Prompts completos, organizados por dominio, listos para copiar y probar. Casi todos traen **variantes pensadas para compararse**: el aprendizaje está en ver qué cambia en la salida cuando cambia una sola cosa del prompt.

Cada ejemplo sigue la misma estructura: objetivo, prompts, qué observar y variaciones. En la cabecera se indican las técnicas que usa, el nivel y la sección de la guía que lo explica.

## Índice

| Dominio | Ejemplo | Técnicas | Nivel |
|---|---|---|---|
| Redacción | [Resumen de un libro](redaccion/resumen-de-libro.md) | Anatomía, seguimiento, system prompt | Inicial |
| Redacción | [Mensaje de error de impresión](redaccion/mensaje-de-error.md) | Condicionar la respuesta, rol | Inicial |
| Redacción | [Explicar según la audiencia](redaccion/explicar-segun-audiencia.md) | Audiencia, cuantificar | Inicial |
| Marketing | [Descripciones de producto en lote](marketing/descripciones-de-producto.md) | Batch, audiencia, restricciones | Inicial |
| Marketing | [Eslogan y declaración de misión](marketing/eslogan-y-mision.md) | System prompt, comparar modelos | Inicial |
| Marketing | [Estrategia de contenidos](marketing/estrategia-de-contenidos.md) | Prompt largo multitécnica | Intermedio |
| Negocio | [Investigación de un sector](negocio/investigacion-de-mercado.md) | System prompt, rol | Inicial |
| Negocio | [De un informe a un plan de negocio](negocio/consultora-chaining.md) | Chaining, documentos, DAFO | Intermedio |
| RR. HH. | [Conflicto en el equipo](rrhh/conflicto-en-el-equipo.md) | Contexto, rol | Inicial |
| RR. HH. | [Asistente para ofertas de empleo](rrhh/asistente-ofertas-empleo.md) | Asistente personalizado, plantilla | Intermedio |
| Producto | [Brainstorming de producto](producto/brainstorming-de-producto.md) | Prompting suave, contexto del problema | Inicial |
| Producto | [Escenarios de prueba para un e-commerce](producto/escenarios-de-prueba.md) | Rol, ejemplos, casos extremos | Intermedio |
| Atención al cliente | [Responder a una reseña negativa](atencion-al-cliente/resena-negativa.md) | Rol, contexto, objetivo doble | Inicial |
| Clasificación | [Ironía, sarcasmo y proverbios](clasificacion-y-extraccion/ironia-sarcasmo-proverbios.md) | Few-shot, batch | Inicial |
| Clasificación | [Sentimiento de reseñas](clasificacion-y-extraccion/sentimiento-de-resenas.md) | Self-consistency, salida JSON | Intermedio |
| Parámetros | [Keynote con los parámetros al extremo](parametros/keynote-con-parametros.md) | Temperature, top_p, penalizaciones | Intermedio |

Más prompts de ejemplo dentro de la propia guía:

- Frameworks CLEAR, SWOT, PAR, AIDA y STAR: [`03-patrones/01-frameworks.md`](../03-patrones/01-frameworks.md)
- Chain of thought, tree of thought y self-consistency: [`02-tecnicas/03-razonamiento.md`](../02-tecnicas/03-razonamiento.md)
- Self-assessment, reflection y chain of verification: [`02-tecnicas/04-verificacion-y-autocritica.md`](../02-tecnicas/04-verificacion-y-autocritica.md)
- Instrucciones personalizadas de estilo: [`05-practica/03-instrucciones-personalizadas.md`](../05-practica/03-instrucciones-personalizadas.md)

## Cómo sacarles partido

1. Lanza las variantes en orden, en la misma herramienta, y compara.
2. Repite en un segundo modelo.
3. Cambia una sola cosa cada vez.
4. Adapta el ejemplo a un caso real de tu trabajo y guárdalo en tu [biblioteca de prompts](../05-practica/01-biblioteca-de-prompts.md).

## Añadir un ejemplo

Copia [`_plantilla.md`](_plantilla.md) en la carpeta del dominio que corresponda (o crea una nueva) y añade la fila al índice.
