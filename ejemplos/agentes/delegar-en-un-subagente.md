# Delegar en un subagente

**Técnicas:** subagentes, contexto mínimo suficiente, formato de vuelta, tareas en paralelo · **Nivel:** avanzado · **Ver:** [context engineering](../../06-avanzado/02-context-engineering.md#conversaciones-y-tareas-largas), [agentes y herramientas](../../06-avanzado/03-agentes-y-herramientas.md)

## Objetivo

Un agente principal puede repartir una tarea grande entre subagentes, cada uno con un contexto limpio. El subagente no ve nada de la conversación del principal: solo el encargo que le llega. Este ejemplo muestra ese encargo, que es un prompt escrito por un modelo para otro modelo, y cómo se escribe bien. Sirve tanto si lo escribes tú (al configurar un sistema de agentes) como si revisas lo que escribe tu agente.

## Prompts

Situación: un agente está preparando un informe sobre si la empresa debería cambiar de proveedor de facturación electrónica. Ha decidido lanzar tres subagentes en paralelo, uno por proveedor candidato.

**1. El encargo que escribe un agente con prisa**

```text
Investiga el proveedor Factunova.
```

**2. El encargo bien escrito**

```text
Estoy preparando un informe para decidir si cambiamos de proveedor de facturación electrónica.
Somos una distribuidora con 40 empleados y unas 1.200 facturas emitidas al mes, la mayoría a
otras empresas. Tú te encargas de un candidato: Factunova (nombre ficticio para el ejemplo). Otros dos agentes investigan los
otros candidatos con este mismo encargo, para que los resultados se puedan comparar.

Necesito saber, con la fuente de cada dato:
1. Si cumple ya los requisitos de la ley de facturación electrónica entre empresas en España
   (Ley Crea y Crece y su reglamento), o qué fecha dan para cumplirlos.
2. Precio para nuestro volumen (unas 1.200 facturas al mes), y qué está incluido.
3. Integración con nuestro ERP, que es Sage 200: si hay conector oficial, de terceros o nada.
4. Cualquier problema serio documentado en los últimos 12 meses (caídas largas, sanciones,
   quejas repetidas).

Fuentes: la web del proveedor y documentación oficial primero; foros y reseñas solo para el
punto 4, y márcalas como opinión. Si un dato no aparece, escribe "no encontrado"; no lo
estimes.

Devuélveme solo esto, sin introducción:

PROVEEDOR: Factunova
1. CUMPLIMIENTO: ... [fuente]
2. PRECIO: ... [fuente]
3. INTEGRACIÓN SAGE 200: ... [fuente]
4. PROBLEMAS: ... [fuente]
DUDAS: lo que no has podido confirmar y por qué.

Límite: unas 15 búsquedas. Si con eso no encuentras algo, para y dilo.
```

## Qué observar

- **El subagente no sabe nada.** "Investiga Factunova" no dice para qué ni para quién. El subagente devolverá una descripción general del proveedor, larga y genérica, y el agente principal tendrá que leer todo eso para sacar los tres datos que necesitaba (o volver a lanzar la búsqueda).
- **El contexto mínimo suficiente**: tamaño de la empresa, volumen, ERP, para qué es el informe. Ni la conversación entera del agente principal (llenaría el contexto del subagente) ni nada (le obliga a adivinar).
- **Decir que hay otros subagentes con el mismo encargo** explica por qué el formato debe ser exactamente ese: los tres resultados se van a comparar.
- **El formato de vuelta** es lo que más ahorra. El agente principal recibe tres bloques idénticos que puede juntar en una tabla, en lugar de tres redacciones distintas.
- **"No encontrado" en lugar de estimar**, y las dudas aparte. Un subagente que rellena huecos introduce errores que el agente principal no puede detectar, porque no ve las fuentes.
- **El límite de búsquedas** evita que un subagente se pierda durante media hora en un detalle.

## Variaciones

- Si usas un agente que crea subagentes (muchos agentes de programación e investigación lo hacen), pídele que te muestre los encargos que escribe antes de lanzarlos, y revísalos con esta lista: para qué es, contexto mínimo, qué devolver y en qué formato, qué hacer si no encuentra algo, límite.
- Añade a las instrucciones de tu agente principal una norma para delegar: "Cuando encargues una tarea a un subagente, incluye para qué es, el contexto que necesita, el formato exacto de la respuesta y qué hacer si no encuentra algo".
- Compara el coste: lanza la investigación de los tres proveedores en una sola conversación y con tres subagentes, y mira cuántos tokens consume el agente principal en cada caso.
