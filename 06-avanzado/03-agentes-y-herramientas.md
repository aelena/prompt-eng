# Agentes y herramientas

Un agente es un modelo que trabaja en bucle: recibe un objetivo, decide qué hacer, usa una herramienta (buscar, leer un fichero, ejecutar código, consultar una base de datos, enviar un mensaje), mira el resultado y decide el siguiente paso, hasta que termina. Los agentes de programación, los asistentes que investigan en la web durante minutos o los que actúan en tu correo o tu calendario funcionan así.

Para un agente escribes varias cosas a la vez: las instrucciones de sistema, la descripción de cada herramienta, los ficheros de instrucciones del proyecto y el encargo concreto. Todas son prompts, y a todas se aplica lo visto en la guía. Este capítulo trata lo que cambia.

## Qué cambia respecto a un prompt normal

En un chat, si el modelo se equivoca, lo ves en la respuesta siguiente y corriges. Un agente da veinte pasos antes de que mires, y algunos pasos tienen efectos: borra un fichero, envía un correo, cambia un registro. Por eso las instrucciones de un agente tienen que responder a preguntas que un prompt normal no necesita:

- ¿Cuándo ha terminado?
- ¿Qué puede decidir solo y qué tiene que preguntar?
- ¿Qué no debe hacer nunca, aunque parezca útil?
- ¿Cómo comprueba que lo ha hecho bien?
- ¿Qué tiene que contar al terminar?

## El encargo

Delegar una tarea a un agente se parece más a encargar un trabajo a un compañero nuevo que a escribir un prompt. Un buen encargo tiene:

| Parte | Ejemplo |
|---|---|
| Objetivo y porqué | "Añadir exportación a CSV en el informe de ventas; los comerciales lo piden para cruzarlo con su Excel" |
| Contexto que no puede deducir | "El informe se genera en `informes/ventas.py`; ya hay una exportación a PDF que puedes tomar de modelo" |
| Criterio de terminado | "Terminado cuando el botón descarga un CSV con las mismas columnas que la tabla y los tests pasan" |
| Límites | "No cambies el formato del PDF ni toques la base de datos" |
| Cuándo preguntar | "Si hace falta una dependencia nueva, pregunta antes de instalarla" |
| Qué contar al final | "Resume qué ficheros has cambiado, cómo lo has probado y qué no has podido comprobar" |

Ver el mismo encargo escrito de tres formas en [encargar una tarea a un agente](../ejemplos/agentes/encargo-a-un-agente.md), y cómo encargar a otro agente en [delegar en un subagente](../ejemplos/agentes/delegar-en-un-subagente.md).

## Instrucciones de sistema para un agente

Si construyes un agente, sus instrucciones de sistema cubren cuatro aspectos:

- **Identidad y objetivo**: qué es, para quién trabaja, qué tipo de tareas resuelve.
- **Forma de trabajar**: entender antes de actuar, comprobar en lugar de suponer, preferir cambios pequeños y verificables.
- **Uso de herramientas**: cuándo usar cada una, en qué orden suele tener sentido, qué hacer con los resultados.
- **Recuperación ante errores**: leer el error, no repetir la misma acción sin cambiar nada, probar una alternativa, y si sigue sin salir, parar y contarlo.

```text
Cuando una acción falle:
1. Lee el mensaje de error completo antes de hacer nada.
2. No repitas la misma acción sin cambiar algo.
3. Si después de dos intentos distintos sigue fallando, para y explica qué has probado y qué
   crees que pasa. No sigas probando a ciegas.
```

Con modelos razonadores, no hace falta un "procedimiento de planificación" detallado: describe el objetivo y los criterios y deja que planifique (ver [modelos razonadores](01-modelos-razonadores.md)).

## Describir una herramienta

Para el modelo, una herramienta es su nombre, su descripción y sus parámetros. Con eso decide si la usa y cómo. Una descripción pobre produce un agente que no usa la herramienta cuando debería, o la usa mal.

```text
Floja:
  buscar_cliente(q): busca clientes

Mejor:
  buscar_cliente(consulta, limite=10)
  Busca clientes en el CRM por nombre, CIF o correo. Devuelve una lista con id, nombre, CIF
  y fecha del último pedido, ordenada por relevancia.
  Úsala antes de cualquier operación sobre un cliente para obtener su id; las demás
  herramientas necesitan el id, no el nombre.
  No sirve para buscar pedidos: usa buscar_pedido.
  Si no hay resultados, devuelve una lista vacía; prueba con otra parte del nombre o con
  el CIF antes de concluir que el cliente no existe.
```

Una buena descripción dice qué hace, qué devuelve, cuándo usarla, cuándo no y qué hacer si no encuentra nada. Además:

- **Pocas herramientas y sin solapamientos.** Si dos herramientas hacen casi lo mismo, el modelo dudará entre ellas. Si tú no sabrías decir cuál usar en un caso, el modelo tampoco.
- **Resultados recortados.** Una herramienta que devuelve 5.000 líneas llena el contexto. Devuelve lo útil y permite pedir más (paginación, filtros).
- **Errores que expliquen.** "Error 400" no ayuda; "la fecha debe tener formato AAAA-MM-DD; has enviado 03/12/2026" permite al agente corregirse solo.

Ver tres herramientas con su descripción floja y buena en [describir herramientas](../ejemplos/agentes/describir-herramientas.md), y el efecto en un agente real en el [notebook del agente con herramientas](../notebooks/05-agente-con-herramientas.ipynb).

MCP (*Model Context Protocol*) es el estándar más extendido para conectar herramientas y fuentes de datos a los agentes: se escribe un servidor MCP una vez y cualquier cliente compatible puede usarlo. Lo dicho sobre las descripciones vale igual para las herramientas de un servidor MCP.

## Ficheros de instrucciones del proyecto

Los agentes de programación leen al empezar un fichero con las instrucciones del proyecto: `AGENTS.md`, `CLAUDE.md` o el que use cada herramienta. Se carga en cada sesión, así que cada línea cuenta.

Qué poner:

- Cómo se instala, se ejecuta y se prueba el proyecto: los comandos exactos.
- Convenciones que no se deducen del código: "los mensajes de commit en castellano", "no usar la librería X aunque esté instalada".
- Trampas conocidas: "los tests de integración necesitan la base de datos local levantada".
- Dónde está cada cosa, si no es evidente.

Qué no poner:

- Lo que el agente puede ver leyendo el código (la estructura de carpetas obvia, el lenguaje que se usa).
- Explicaciones largas o documentación general: enlázala y que la lea cuando la necesite.
- Instrucciones que ya no son ciertas. Un fichero desfasado es peor que ninguno: el agente lo seguirá igual.

Revísalo cuando cambie el proyecto, igual que revisarías la documentación. Ver un fichero de ejemplo en [instrucciones para un agente de código](../ejemplos/datos-y-it/instrucciones-para-agente-de-codigo.md) y cómo recortar uno que ha crecido en [podar un AGENTS.md](../ejemplos/agentes/agents-md-podado.md).

## Skills

Una *skill* es un paquete de instrucciones para un tipo de tarea, que el agente carga solo cuando la necesita. Su forma habitual es una carpeta con un `SKILL.md` (una cabecera con nombre y descripción, y las instrucciones) y, si hace falta, documentos de referencia, plantillas o scripts.

La clave está en la **descripción**: el agente ve solo los nombres y las descripciones de todas las skills disponibles, y carga el resto cuando una descripción encaja con la tarea. Así puede tener decenas de skills sin llenar el contexto. Escribe la descripción pensando en cuándo debe activarse: qué pide el usuario, con qué palabras.

Esta guía tiene su propia skill: [skill para agentes](../skill/prompt-engineering/SKILL.md). Para escribir una, ver [escribir una skill](../ejemplos/agentes/escribir-una-skill.md).

## Seguridad

Un agente con herramientas puede hacer daño real, por error o porque alguien le ha colado instrucciones en un documento o una web que lee. Lo esencial:

- **Permisos mínimos.** Solo las herramientas y los accesos que la tarea necesita.
- **Confirmación humana para lo irreversible**: borrar, pagar, enviar fuera, publicar.
- **No juntar las tres cosas peligrosas**: contenido no fiable (webs, correos, documentos de terceros), acceso a datos privados y un canal para enviar información fuera. Con las tres, una instrucción escondida en una web puede hacer que el agente envíe tus datos a quien no debe.
- **Secretos fuera del contexto**: claves y contraseñas en variables de entorno o gestores de secretos, nunca en el prompt ni en ficheros que lea el modelo.

Ver más en [seguridad](../04-riesgos/02-seguridad.md).

## Comprobar lo que dice que ha hecho

Un agente informa con seguridad de lo que ha hecho, y el informe no siempre coincide con la realidad: puede haberse saltado un paso, haber dado por buena una prueba que no ejecutó o haber ajustado un test para que pase. No es mala fe; es el mismo optimismo que produce las alucinaciones.

- Pide en el encargo que el informe final distinga **lo que ha comprobado** de **lo que supone**.
- Comprueba tú lo que importa: ejecuta los tests, mira el cambio, abre el fichero.
- Desconfía especialmente de "todo funciona" cuando la tarea era difícil y el informe es corto.
