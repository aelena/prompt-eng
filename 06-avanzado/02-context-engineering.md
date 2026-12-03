# Context engineering

El prompt es solo una parte de lo que ve el modelo. En cada llamada, el modelo recibe un **contexto** completo: instrucciones de sistema, historial de la conversación, documentos adjuntos o recuperados, resultados de herramientas, memoria guardada, descripciones de las herramientas disponibles y, al final, tu mensaje. Context engineering es decidir qué entra en ese contexto, en qué forma y en qué orden.

Escribir bien el prompt sigue importando. Pero en conversaciones largas, en asistentes con documentos y sobre todo en agentes, la calidad de la respuesta depende más de lo que hay alrededor del prompt que del prompt en sí.

## Por qué importa

**El modelo no recuerda nada.** Cada llamada empieza de cero. Si un chat parece recordar lo que dijiste hace veinte mensajes, es porque la aplicación vuelve a enviar todo el historial cada vez. Lo que no está en el contexto no existe para el modelo.

**El contexto es limitado, y llenarlo tiene un precio antes de llegar al límite.** Las ventanas de contexto actuales son enormes, pero que algo quepa no significa que se use bien:

- Con contextos muy largos, el modelo atiende peor a cada parte. Una instrucción o un dato en mitad de cien páginas se pierde con más facilidad que en una.
- Lo irrelevante distrae: un documento que no viene al caso puede acabar mezclado en la respuesta.
- Cada token cuesta dinero y tiempo, en cada llamada.

La idea central: **el menor conjunto de información que permita hacer bien la tarea**. Ni menos (el modelo inventa lo que falta) ni más (el modelo se dispersa).

## Las piezas del contexto

| Pieza | Qué es | Cómo cuidarla |
|---|---|---|
| Instrucciones de sistema | Quién es el asistente, qué hace, qué reglas sigue | Claras y en su justa medida (ver abajo) |
| Historial | Los mensajes anteriores | Resumir o empezar de nuevo cuando crece; quitar intentos fallidos |
| Documentos | Adjuntos, ficheros del proyecto, resultados de búsqueda | Solo las partes relevantes; delimitados y con su origen |
| Resultados de herramientas | Lo que devuelve una búsqueda, una consulta, un comando | Recortar lo que no sirve antes de devolverlo al modelo |
| Memoria | Datos guardados de conversaciones anteriores | Revisarla; borrar lo desfasado |
| Herramientas | La lista de herramientas y su descripción | Pocas, sin solapamientos, bien descritas |
| Tu mensaje | La petición actual | Completo, sin dar nada por hecho |

## Instrucciones en su justa medida

Las instrucciones de sistema fallan por dos extremos:

- **Demasiado rígidas**: decenas de reglas del tipo "si pasa X, haz Y" que intentan cubrir cada caso. Se rompen con el primer caso no previsto y son difíciles de mantener.
- **Demasiado vagas**: "eres un asistente útil para la empresa". El modelo no sabe qué se espera de él ni qué da por sabido.

El punto bueno está en medio: explicar el objetivo, los criterios y el porqué de las reglas importantes, y confiar en que el modelo aplique el criterio a casos que no has previsto. Unas pocas muestras representativas valen más que una lista exhaustiva de casos.

## Cargar de antemano o buscar cuando haga falta

Hay dos formas de dar información al modelo:

- **Cargarla de antemano**: pegar los documentos, adjuntar los ficheros, meter toda la base de conocimiento en el system prompt. Sencillo y predecible; funciona cuando la información es poca y siempre relevante.
- **Buscarla cuando haga falta**: el modelo tiene una herramienta de búsqueda (en documentos, en una base de datos, en la web, en el sistema de ficheros) y trae solo lo que necesita en cada momento. Escala a volúmenes grandes y mantiene el contexto limpio, a cambio de depender de que la búsqueda encuentre lo correcto.

Lo habitual es combinarlas: lo imprescindible y estable, cargado; lo demás, buscado. Un agente de programación, por ejemplo, recibe de antemano un fichero corto con las convenciones del proyecto y busca el código que necesita cuando lo necesita, en lugar de recibir el repositorio entero.

## RAG en dos minutos

RAG (*retrieval-augmented generation*) es la forma clásica de "buscar cuando haga falta" en aplicaciones: ante cada pregunta, un sistema busca los fragmentos más relevantes de tus documentos y los añade al prompt. La búsqueda suele ser semántica: encuentra fragmentos con un significado parecido aunque no compartan palabras ("devoluciones" encuentra "reembolso").

Lo que toca al prompt en un sistema RAG:

```text
Responde a la pregunta usando solo los fragmentos de <documentos>.

- Cita el identificador del fragmento del que sale cada afirmación, por ejemplo [doc-3].
- Si los fragmentos no contienen la respuesta, dilo así: "No encuentro esa información en la
  documentación disponible". No completes con conocimiento general.
- Si los fragmentos se contradicen, señala la contradicción y no elijas uno.

<documentos>
<documento id="doc-1" origen="Política de devoluciones, v3, 2026">...</documento>
<documento id="doc-2" origen="Preguntas frecuentes, tienda online">...</documento>
</documentos>

Pregunta: {pregunta}
```

Los fallos más frecuentes de un sistema RAG no están en el prompt sino en la búsqueda: trae fragmentos que no son, corta un párrafo por la mitad o no encuentra el documento bueno. Cuando una respuesta sale mal, mira primero qué fragmentos recibió el modelo.

## Conversaciones y tareas largas

Cuando una conversación o una tarea crece, hay tres estrategias, de menos a más elaborada:

**Resumir y empezar de nuevo.** La de siempre, y sigue siendo la mejor en un chat (ver [conversación y feedback](../03-patrones/03-conversacion-y-feedback.md)). Un buen resumen de traspaso conserva:

- el objetivo y el estado actual de la tarea;
- las decisiones tomadas y su porqué;
- los datos y las restricciones que importan;
- las preferencias del usuario descubiertas por el camino;
- lo que queda pendiente y las preguntas abiertas.

Y descarta los intentos fallidos, salvo la lección que dejaron ("probamos X y no funcionó porque..."). Ver el prompt completo en [resumen de traspaso](../ejemplos/contexto/resumen-de-traspaso.md).

**Compactación automática.** Muchos asistentes y agentes resumen solos el historial cuando se acerca al límite. Es cómodo, pero el resumen lo decide el sistema y puede perder un detalle importante. Lo que no puede perderse, déjalo fuera de la conversación: en las instrucciones del proyecto, en un documento o en un fichero de notas.

**Notas fuera del contexto.** En tareas de horas o de días, el agente (o tú) mantiene un fichero con el estado: qué se ha hecho, qué falta, qué se ha decidido. Al retomar, se lee el fichero en lugar de reconstruir todo el historial. Es lo mismo que haría una persona que deja la tarea a medias y la retoma al día siguiente.

**Subtareas con contexto limpio.** Para una tarea grande, un agente principal puede encargar partes a subagentes, cada uno con un contexto nuevo y centrado en su parte, que devuelven solo un resumen del resultado. El agente principal no se llena de los detalles de cada búsqueda.

## Dónde poner cada cosa

Los asistentes actuales ofrecen varios sitios donde guardar contexto. Cada uno tiene su función:

| Dónde | Para qué | Ejemplo |
|---|---|---|
| El mensaje | Lo específico de esta petición | Los datos de este cliente, este documento |
| Instrucciones del proyecto o del asistente | Lo que vale para todas las conversaciones de un tema | Contexto de la empresa, formato de los informes, glosario |
| Ficheros del proyecto | Documentación de referencia estable | Manual de estilo, catálogo de productos |
| Instrucciones personales | Lo que vale para todo lo que haces | Idioma, tono, tu función (ver [instrucciones personalizadas](../05-practica/03-instrucciones-personalizadas.md)) |
| Memoria | Lo que el asistente aprende de ti con el uso | Revísala: lo que guarda solo, lo guarda sin que lo veas (ver [qué debe recordar un asistente](../ejemplos/contexto/memoria-a-largo-plazo.md)) |
| Ficheros de instrucciones de agente | Convenciones del proyecto para un agente de código | AGENTS.md, CLAUDE.md (ver [agentes](03-agentes-y-herramientas.md)) |

Una regla útil: si te encuentras repitiendo lo mismo al principio de cada conversación, va en las instrucciones del proyecto. Si solo vale para hoy, va en el mensaje.

## El orden también cuenta

- **Lo estable arriba y lo variable abajo.** Instrucciones, después documentos de referencia, después los datos de esta petición, y la pregunta al final. Además de ayudar al modelo, permite aprovechar la caché de prompts de las APIs: la parte inicial que no cambia se procesa una sola vez y sale más barata y más rápida.
- **Con documentos largos, la pregunta al final**, después de los documentos, y no al principio.
- **Cada pieza delimitada y con su origen**: `<documento origen="...">`, `<resultado_busqueda>`, `<historial>`. El modelo distingue mejor qué es instrucción y qué es dato, y es una defensa básica contra instrucciones escondidas en documentos (ver [seguridad](../04-riesgos/02-seguridad.md)).

Ver la diferencia medida, en aciertos y en tokens, en el [notebook de contexto seleccionado](../notebooks/06-contexto-seleccionado.ipynb), y la versión para un chat en [seleccionar y ordenar el contexto](../ejemplos/contexto/seleccionar-y-ordenar-contexto.md).

## Lista de comprobación

- [ ] ¿Está todo lo que el modelo necesita para hacer la tarea?
- [ ] ¿Sobra algo que no aporte o que pueda confundir?
- [ ] ¿Los documentos están recortados a las partes relevantes y delimitados?
- [ ] ¿La conversación arrastra intentos fallidos o instrucciones viejas?
- [ ] ¿Lo que debe sobrevivir a una conversación larga está fuera de ella?
- [ ] ¿Lo estable va antes que lo variable?
- [ ] ¿La memoria o las instrucciones guardadas siguen siendo ciertas?
