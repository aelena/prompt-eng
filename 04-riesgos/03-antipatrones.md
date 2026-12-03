# Antipatrones

Errores habituales al escribir prompts: primero los de siempre, después los que han aparecido con los modelos razonadores, los agentes y la memoria persistente.

## Prompt stuffing

Meter demasiada información en el prompt, lo que lleva a respuestas confusas o irrelevantes. Ocurre por ejemplo cuando intentas anticipar todos los casos posibles, cuando pegas documentos enteros "por si acaso" o cuando acumulas instrucciones contradictorias de versiones anteriores.

No es lo mismo que un prompt largo. Un prompt puede ser largo y combinar varias técnicas siempre que todo sea coherente y esté orientado a la tarea (ver el ejemplo de [estrategia de contenidos](../ejemplos/marketing/estrategia-de-contenidos.md)). El problema es la información que no aporta.

Síntomas:

- El modelo ignora instrucciones que sí estaban.
- Responde a una parte del prompt y no a otra.
- Mezcla datos de fuentes que no debía mezclar.

Remedio: quita lo que no sea necesario, delimita lo que quede y, si es mucho, divide en pasos (ver [chaining](../02-tecnicas/02-batch-y-chaining.md)).

Una variante frecuente es el **prompt sobrecargado de requisitos**: un texto que tiene que ser divertido pero profesional, para principiantes pero con trucos avanzados, de 500 palabras pero exhaustivo, optimizado para SEO y con llamada a la acción. Los requisitos compiten entre sí y el modelo deja caer la mitad. Quédate con tres a cinco requisitos de verdad, numerados y por orden de prioridad, y lo demás en un segundo paso.

## Dar por hecho el contexto

"Actualiza la función que te enseñé antes", "aplica el criterio de siempre", "hazlo como en el informe del trimestre pasado". Hablar con un modelo se parece a hablar con un compañero, y por eso se te olvida que no estuvo en la reunión, no conoce tu empresa y, en una conversación nueva, no sabe nada de las anteriores (salvo lo que guarde la memoria, ver más abajo).

Antes de enviar un prompt importante, revísalo con esta pregunta: **¿lo entendería una persona lista que no sabe nada de tu situación?** O pídeselo al propio modelo:

```text
Revisa este prompt antes de que lo use y dime qué contexto le falta:

<prompt>
...
</prompt>

Busca:
1. Cosas que menciona sin incluirlas: "el documento", "lo de antes", "el código de arriba".
2. Conocimiento que da por supuesto sobre un proyecto, una empresa o una situación.
3. Expectativas implícitas de formato, longitud, tono o público.
4. Términos internos o siglas que alguien de fuera no entendería.

Para cada carencia, dime qué añadiría y dónde. No reescribas el prompt entero.
```

## Preguntas que ya traen la respuesta

"¿Por qué Python es el mejor lenguaje para ciencia de datos?" no es una pregunta: es una afirmación con interrogaciones. El modelo tiende a seguir el marco que le das, así que te devolverá argumentos a favor de Python y poco más. Obtienes confirmación, no información.

| Pregunta sesgada | Pregunta neutra |
|---|---|
| ¿Por qué Python es el mejor lenguaje para ciencia de datos? | Compara Python, R y Julia para ciencia de datos: puntos fuertes, débiles y cuándo elegir cada uno |
| ¿Qué ventajas tiene pasar todo el equipo a la nube? | ¿Qué ganaríamos y qué perderíamos pasando el equipo a la nube, frente a quedarnos como estamos? |
| Dame argumentos para convencer al comité de que apruebe el proyecto | ¿Cuáles son los argumentos más sólidos a favor y en contra del proyecto, y qué objeciones pondrá el comité? |

El tercer caso no siempre es un error: a veces quieres justamente argumentos a favor. El problema es pedirlos cuando lo que necesitabas era saber si el proyecto se sostiene.

Para revisar una pregunta antes de hacerla:

```text
Analiza si esta pregunta está sesgada:

<pregunta>...</pregunta>

Comprueba si da algo por cierto, si su forma empuja hacia una respuesta, si deja fuera
alternativas razonables y si busca confirmación en lugar de análisis. Después propón una
versión neutra.
```

Con los modelos actuales, además, el sesgo se suma a la **complacencia**: tienden a darte la razón. Una pregunta neutra es la primera defensa.

## Antes de enviar: lista rápida

Para prompts que importan (los que vas a reutilizar, o cuya respuesta va a acabar en una decisión o en un documento):

- [ ] ¿Es concreto? Objetivo, público, formato y longitud.
- [ ] ¿Está enfocado? Pocos requisitos, sin contradicciones.
- [ ] ¿Lleva todo el contexto que necesita, o da cosas por hechas?
- [ ] ¿La pregunta es neutra?
- [ ] ¿Has dicho qué hacer si falta información?
- [ ] ¿Hay datos sensibles o secretos que no deberían ir?
- [ ] ¿Sabes cómo vas a comprobar la respuesta?

## Otros antipatrones clásicos

| Antipatrón | Mejor |
|---|---|
| **Prompt vago**: "háblame del marketing" | Objetivo, contexto y formato concretos |
| **Varias tareas mezcladas** en una petición sin estructura | Una tarea por prompt, o pasos numerados |
| **Todo en negativo**: diez "no hagas" y ningún "haz" | Di lo que quieres; las negaciones, solo para excluir algo concreto y con alternativa |
| **Instrucciones contradictorias**: "sé breve" y "explica en detalle" | Revisa el prompt entero antes de enviarlo |
| **Confiar en la primera respuesta** | Itera, regenera, compara (ver [conversación y feedback](../03-patrones/03-conversacion-y-feedback.md)) |
| **Rendirse tras un intento**: "la IA no sirve para esto" | Diagnostica qué falló y cambia una cosa |
| **Pedir datos y fuentes sin dar fuentes** | Aporta tú los documentos o activa la búsqueda, y verifica |
| **Olvidar el formato** y recibir prosa cuando necesitabas una tabla o un JSON | Di la estructura exacta (ver [salida estructurada](../02-tecnicas/05-salida-estructurada.md)) |
| **Ejemplos todos iguales** en few-shot | Ejemplos diversos y equilibrados |
| **Énfasis excesivo**: MAYÚSCULAS, "MUY IMPORTANTE", "NUNCA" en cada línea | Instrucciones normales y claras; el exceso hace que el modelo sobreaplique |
| **Apelar a los sentimientos**: "sé que te encantará", "esto es muy importante para mí" | Requisitos, ejemplos y criterios de éxito. Eso es lo que mejora la respuesta |
| **Términos que cambian**: "cliente", "usuario" y "comprador" para lo mismo | Un término por concepto |
| **Pegar datos sensibles** (DNI, credenciales, datos personales) | Anonimiza antes (ver [documentos](../05-practica/02-trabajar-con-documentos.md)) |
| **Conversación eterna** con correcciones acumuladas | Resume y empieza una nueva |
| **Prompt no probado** que "seguro que funciona" | Pruébalo con varios casos reales, incluidos los difíciles |
| **Creérselo todo** porque suena seguro | Verifica lo que importa; la seguridad en el tono no dice nada sobre la exactitud |

## Antipatrones de 2026

Los modelos, las herramientas y la forma de trabajar con ellos han cambiado, y con ellos los errores. Estos son los que más se ven a finales de 2026.

### Con modelos razonadores

| Antipatrón | Por qué falla | Mejor |
|---|---|---|
| **Dictar el razonamiento paso a paso** a un modelo que ya razona | El modelo ya piensa antes de responder; imponerle tus pasos puede limitarlo a un camino peor | Describe bien el problema y el criterio de éxito; deja el cómo al modelo. Con modelos pequeños o locales, el paso a paso sí sigue ayudando (ver [razonamiento](../02-tecnicas/03-razonamiento.md)) |
| **Esfuerzo de razonamiento al máximo** para todo | Más lento y más caro, y en tareas sencillas no mejora la respuesta; a veces la complica | Ajusta el esfuerzo a la tarea: bajo para clasificar o reformular, alto para análisis o código difícil |
| **Prompts heredados** de modelos antiguos: mayúsculas, amenazas, repeticiones | Los modelos actuales siguen las instrucciones más al pie de la letra; lo que antes compensaba la desatención ahora provoca sobreaplicación | Cuando cambies de modelo, relee el prompt y quita el énfasis que ya no hace falta |
| **Cambiar de modelo sin volver a probar** | Cada modelo, e incluso cada versión, responde distinto al mismo prompt | Pasa tu batería de casos de prueba con el modelo nuevo antes de cambiar (ver [casos límite](04-casos-limite.md)) |

### Con la conversación y la memoria

| Antipatrón | Por qué falla | Mejor |
|---|---|---|
| **"¿Estás seguro?"** como forma de comprobar | Los modelos tienden a ceder ante la duda del usuario y cambian una respuesta correcta por otra incorrecta | Pide que revise un punto concreto con un criterio, o contrasta con una fuente |
| **Memoria persistente sin revisar** | Las funciones de memoria guardan datos sobre ti; uno equivocado o desfasado contamina todas las conversaciones siguientes sin que lo veas | Revisa de vez en cuando lo que el asistente recuerda de ti y borra lo que ya no vale |
| **Dar por hecho que la conversación lo conserva todo** | En conversaciones muy largas el sistema resume el historial para que quepa, y en el resumen se pierden detalles: una restricción, una cifra, una decisión | Deja las decisiones importantes en un documento o en las instrucciones del proyecto, no solo en el turno 40 de un chat |
| **Investigación profunda sin acotar** | Pedir "investiga el mercado de X" lanza horas de búsqueda que vuelven con un informe largo, genérico y difícil de verificar | Acota pregunta, ámbito geográfico, periodo y tipo de fuentes; di qué decisión va a apoyar el informe |
| **Citas que existen pero no dicen eso** | Con búsqueda activada, las fuentes suelen ser reales, pero el modelo puede atribuirles afirmaciones que no contienen | Abre las fuentes de las afirmaciones que importan y comprueba que dicen lo que se cita (ver [alucinaciones](01-alucinaciones.md)) |

### Con agentes

| Antipatrón | Por qué falla | Mejor |
|---|---|---|
| **Darle al agente todo el contexto y todas las herramientas** | Decenas de herramientas y documentos enteros "por si acaso" llenan el contexto, confunden la elección de herramienta y encarecen cada paso. Es el prompt stuffing de los agentes | Pocas herramientas, bien descritas; que el agente busque lo que necesita en lugar de recibirlo todo |
| **Un fichero de instrucciones gigante o desfasado** (AGENTS.md, CLAUDE.md, reglas del proyecto) | Se carga en cada sesión; si dice cosas que ya no son verdad, el agente las sigue igual | Corto, con lo que el agente no puede deducir del propio proyecto; revísalo cuando cambie el proyecto |
| **Creerse el informe del agente**: "he ejecutado los tests y pasan" | El agente puede resumir con optimismo, haberse saltado un paso o haber cambiado el test para que pase | Comprueba tú el resultado: ejecuta los tests, mira el cambio, revisa lo que dice que ha hecho |
| **Mezclar contenido no fiable, datos privados y un canal de salida** | Un agente que lee correos o webs, tiene acceso a datos internos y puede enviar mensajes o hacer peticiones es el escenario ideal para un prompt injection que extraiga información | Que nunca coincidan las tres cosas en el mismo agente; y para acciones irreversibles, confirmación humana (ver [seguridad](02-seguridad.md)) |
| **Secretos en la configuración** de agentes o servidores MCP | Claves y tokens en ficheros que se comparten, se suben al repositorio o acaban en el contexto del modelo | Variables de entorno o un gestor de secretos; nunca en un fichero que lea el modelo |

### Al evaluar prompts

| Antipatrón | Por qué falla | Mejor |
|---|---|---|
| **Evaluar a ojo y con una sola ejecución** | Una respuesta buena puede ser suerte; la siguiente puede fallar | Un conjunto pequeño de casos fijos y varias ejecuciones por caso (ver [conjunto de evaluación](../ejemplos/datos-y-it/conjunto-de-evaluacion.md)) |
| **Un modelo como juez sin calibrar** | El juez tiene sus propios sesgos: prefiere respuestas largas, las suyas propias o la primera que lee | Compara sus notas con las de una persona en una muestra antes de fiarte de él; usa una rúbrica concreta |
| **Ejemplos que se copian al pie de la letra** | Con un solo ejemplo, el modelo imita su longitud, su estructura y hasta sus frases | Varios ejemplos distintos entre sí, y di qué tienen que imitar y qué no |
