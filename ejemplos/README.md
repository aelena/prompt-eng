# Ejemplos

Prompts completos, organizados por dominio, listos para copiar y probar. Casi todos traen **variantes pensadas para compararse**: el aprendizaje está en ver qué cambia en la salida cuando cambia una sola cosa del prompt.

Cada ejemplo sigue la misma estructura: objetivo, prompts, qué observar y variaciones. En la cabecera se indican las técnicas que usa, el nivel y la sección de la guía que lo explica.

La mayoría se probaron en 2024, sobre todo con GPT-4o; con modelos actuales los resultados serán distintos, normalmente mejores, pero las técnicas siguen valiendo. Los de agentes y contexto son de finales de 2026.

## Índice

### Redacción

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [Resumen de un libro](redaccion/resumen-de-libro.md) | Anatomía, seguimiento, system prompt | Inicial |
| [Mensaje de error de impresión](redaccion/mensaje-de-error.md) | Condicionar la respuesta, rol | Inicial |
| [Explicar según la audiencia](redaccion/explicar-segun-audiencia.md) | Audiencia, cuantificar | Inicial |

### Marketing

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [Descripciones de producto en lote](marketing/descripciones-de-producto.md) | Batch, audiencia, restricciones | Inicial |
| [Eslogan y declaración de misión](marketing/eslogan-y-mision.md) | System prompt, comparar modelos | Inicial |
| [Estrategia de contenidos](marketing/estrategia-de-contenidos.md) | Prompt largo multitécnica | Intermedio |

### Ventas

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [Correo de prospección personalizado](ventas/correo-de-prospeccion.md) | One-shot de estilo, palabras prohibidas | Inicial |
| [Entrenar objeciones con un cliente simulado](ventas/entrenar-objeciones.md) | Persona, juego de rol | Inicial |
| [Preparar una reunión con una cuenta](ventas/preparar-reunion-con-cuenta.md) | Búsqueda web, plantilla de briefing | Intermedio |
| [Resumen de llamada para el CRM](ventas/resumen-de-llamada-a-crm.md) | Salida estructurada, extracción | Intermedio |

### Finanzas

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [Análisis de desviaciones presupuestarias](finanzas/analisis-de-desviaciones.md) | Datos delimitados, no suponer causas | Intermedio |
| [Extracción de datos de facturas](finanzas/extraccion-de-facturas.md) | Salida estructurada, nulos, comprobaciones | Intermedio |
| [Revisión de hipótesis de un plan de negocio](finanzas/revision-de-plan-de-negocio.md) | Reflection con rúbrica, rol crítico | Intermedio |

### Legal y cumplimiento

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [Revisión de un contrato](legal/revision-de-contrato.md) | Citar antes de valorar, lista de comprobación | Intermedio |
| [Comparar versiones de un contrato](legal/comparar-versiones-de-contrato.md) | Chaining, documentos etiquetados | Intermedio |
| [Resumen normativo para no juristas](legal/resumen-normativo.md) | Fuente proporcionada, chain of verification | Intermedio |

### Estrategia y negocio

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [Investigación de un sector](negocio/investigacion-de-mercado.md) | System prompt, rol | Inicial |
| [Pre-mortem de un proyecto](negocio/pre-mortem.md) | Cambio de perspectiva, abogado del diablo | Inicial |
| [De un informe a un plan de negocio](negocio/consultora-chaining.md) | Chaining, documentos, DAFO | Intermedio |
| [Análisis de escenarios](negocio/analisis-de-escenarios.md) | Tree of thought | Intermedio |
| [Nota para el consejo a partir de varios documentos](negocio/memo-para-el-consejo.md) | Contexto largo, citas a la fuente | Avanzado |

### Operaciones

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [Redactar un procedimiento](operaciones/redactar-procedimiento.md) | Interacción invertida, plantilla | Inicial |
| [Análisis de causa raíz de una incidencia](operaciones/analisis-de-incidencia.md) | 5 porqués, hechos frente a hipótesis | Intermedio |
| [Evaluación de proveedores](operaciones/evaluacion-de-proveedores.md) | Matriz ponderada, sensibilidad | Intermedio |

### RR. HH.

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [Conflicto en el equipo](rrhh/conflicto-en-el-equipo.md) | Contexto, rol | Inicial |
| [Revisión de sesgos en una oferta](rrhh/revision-de-sesgos-en-oferta.md) | Reflection con rúbrica | Inicial |
| [Feedback de desempeño](rrhh/feedback-de-desempeno.md) | Tono, estructura, no inventar | Inicial |
| [Asistente para ofertas de empleo](rrhh/asistente-ofertas-empleo.md) | Asistente personalizado, plantilla | Intermedio |
| [Guía de entrevista estructurada](rrhh/guia-de-entrevista.md) | Plantilla, rúbricas | Intermedio |

### Producto

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [Brainstorming de producto](producto/brainstorming-de-producto.md) | Prompting suave, contexto del problema | Inicial |
| [Iterar un prompt, versión a versión](producto/iterar-un-prompt.md) | Diagnóstico síntoma, causa y arreglo | Inicial |
| [Escenarios de prueba para un e-commerce](producto/escenarios-de-prueba.md) | Rol, ejemplos, casos extremos | Intermedio |

### Atención al cliente

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [Responder a una reseña negativa](atencion-al-cliente/resena-negativa.md) | Rol, contexto, objetivo doble | Inicial |
| [Asistente con ámbito explícito](atencion-al-cliente/asistente-con-ambito.md) | Ámbito dentro, frontera y fuera | Intermedio |
| [Triaje de tickets de soporte](atencion-al-cliente/triaje-de-tickets.md) | Few-shot, JSON, lote | Intermedio |
| [Artículo de base de conocimiento](atencion-al-cliente/articulo-base-de-conocimiento.md) | Síntesis de fuentes, anonimización | Intermedio |
| [System prompt de un chatbot](atencion-al-cliente/system-prompt-chatbot.md) | Ámbito, escalado, pruebas de robustez | Avanzado |

### Datos e IT

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [De una pregunta de negocio a SQL](datos-y-it/consulta-sql.md) | Esquema como contexto, suposiciones | Intermedio |
| [Instrucciones para un agente de código](datos-y-it/instrucciones-para-agente-de-codigo.md) | AGENTS.md, explicar el porqué, límites | Avanzado |
| [Conjunto de evaluación para un chatbot](datos-y-it/conjunto-de-evaluacion.md) | Casos de prueba, LLM como evaluador | Avanzado |

### Clasificación y extracción

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [Ironía, sarcasmo y proverbios](clasificacion-y-extraccion/ironia-sarcasmo-proverbios.md) | Few-shot, batch | Inicial |
| [Sentimiento de reseñas](clasificacion-y-extraccion/sentimiento-de-resenas.md) | Self-consistency, salida JSON | Intermedio |
| [Extractor de contactos defensivo](clasificacion-y-extraccion/extractor-de-contactos.md) | Prompt defensivo, formato estable ante errores | Avanzado |

### Agentes

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [Encargar una tarea a un agente](agentes/encargo-a-un-agente.md) | Objetivo, criterio de terminado, límites, informe | Intermedio |
| [Podar un AGENTS.md](agentes/agents-md-podado.md) | Instrucciones de proyecto, revisión con el modelo | Intermedio |
| [Describir herramientas para un agente](agentes/describir-herramientas.md) | Descripciones, errores que explican, lo irreversible | Avanzado |
| [Escribir una skill](agentes/escribir-una-skill.md) | Descripción que activa, referencias a demanda | Avanzado |
| [Delegar en un subagente](agentes/delegar-en-un-subagente.md) | Contexto mínimo suficiente, formato de vuelta | Avanzado |

### Contexto

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [Resumen de traspaso](contexto/resumen-de-traspaso.md) | Compactar, notas fuera de la conversación | Intermedio |
| [Seleccionar y ordenar el contexto](contexto/seleccionar-y-ordenar-contexto.md) | Contexto mínimo, metadatos, orden | Intermedio |
| [Qué debe recordar un asistente](contexto/memoria-a-largo-plazo.md) | Memoria, criterios de estabilidad, privacidad | Avanzado |

### Parámetros

| Ejemplo | Técnicas | Nivel |
|---|---|---|
| [Keynote con los parámetros al extremo](parametros/keynote-con-parametros.md) | Temperature, top_p, penalizaciones | Intermedio |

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
