# Patrones de interacción

Un catálogo de patrones de prompt reutilizables, en la línea del catálogo de White et al. (*A Prompt Pattern Catalog to Enhance Prompt Engineering with ChatGPT*, 2023). Igual que los patrones de diseño en software, dan nombre a soluciones que se repiten.

Los patrones se combinan entre sí. "Eres un profesor preparando un curso introductorio de IA para alumnos que vienen de otras disciplinas" combina *persona* y *audiencia*.

## Catálogo

| Patrón (EN) | Patrón | Ejemplo |
|---|---|---|
| Question Refinement | Refinamiento de preguntas | ¿Cómo puedo mejorar mi pregunta sobre historia medieval para obtener mejores resultados? |
| Persona | Persona o rol | Actúa como un entrenador personal y dame consejos para mejorar mi rutina de ejercicios. |
| Audience Persona | Persona de audiencia | Escribe un artículo sobre inteligencia artificial adecuado para estudiantes de secundaria. |
| Flipped Interaction | Interacción invertida | Quiero preparar un plan de marketing. Hazme preguntas, una a una, hasta tener lo necesario para escribirlo. |
| Cognitive Verifier | Verificador cognitivo | Antes de responder, descompón mi pregunta en preguntas más pequeñas, respóndelas y combina las respuestas. |
| Fact Check List | Lista de comprobación de hechos | Al final de tu respuesta, enumera los hechos en los que se apoya para que pueda comprobarlos. |
| Alternative Approaches | Enfoques alternativos | Propón tres métodos distintos para aprender un idioma nuevo y compara sus pros y contras. |
| Semantic Filter | Filtro semántico | Filtra este texto y quédate solo con lo relativo a los beneficios de la meditación. |
| Visualization Generator | Generación de visualizaciones | Genera un diagrama en Mermaid con el flujo de este proceso. |
| Game Play | Juego | Crea un juego de preguntas y respuestas sobre geografía de España. Hazme una pregunta cada vez. |
| Ask for Input | Solicitud de entrada | Vas a ayudarme a resumir artículos. Cuando estés listo, pídeme el primero. |
| Outline Expansion | Expansión de esquemas | Expande este esquema sobre la revolución industrial con más detalle, punto por punto. |
| Template | Plantilla | Rellena esta plantilla respetando los marcadores: `NOMBRE`, `CARGO`, `RESUMEN (50 palabras)`. |
| Meta Language Creation | Creación de metalenguaje | A partir de ahora, cuando escriba "→ X", significa "tradúcelo al inglés formal". |
| Refusal Breaker | Reformulación tras rechazo | Si no puedes responder a algo, explica por qué y sugiere una forma de reformular la pregunta que sí puedas responder. |
| Tail Generation | Generación de cola | Al final de cada respuesta, pregúntame si quiero profundizar en algún punto. |
| Context Manager | Gestor de contexto | En esta conversación sobre viajes espaciales, ten en cuenta solo los datos que te he dado; ignora lo dicho antes sobre aviación. |
| Infinite Generation | Generación infinita | Genera nombres para empresas tecnológicas, de cinco en cinco, hasta que te diga que pares. |
| Reflection | Reflexión | Cuando respondas, explica el razonamiento y las suposiciones que has hecho. |

## Los más rentables

Si solo vas a usar unos pocos:

**Interacción invertida.** El modelo te entrevista antes de responder. Es la forma más rápida de pasar de una petición vaga a un buen resultado, porque te obliga a dar el contexto que no sabías que faltaba.

```text
Necesito un plan de marketing para una startup que es un marketplace de productos artesanales.
A partir de ahora, hazme las preguntas necesarias, de una en una, para sacar un plan completo.
Cuando tengas suficiente información, escríbelo.
```

**Persona más audiencia.** Fija vocabulario, enfoque y nivel de una vez.

**Lista de comprobación de hechos.** Convierte una respuesta opaca en una lista de afirmaciones verificables. Imprescindible si la respuesta va a acabar en un documento.

**Plantilla.** Cuando el resultado tiene que encajar en un formato existente (una ficha, un informe tipo, una oferta de empleo con secciones fijas).
