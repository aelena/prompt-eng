# Podar un AGENTS.md

**Técnicas:** ficheros de instrucciones de proyecto, qué poner y qué no, revisión con el modelo · **Nivel:** intermedio · **Ver:** [agentes y herramientas](../../06-avanzado/03-agentes-y-herramientas.md#ficheros-de-instrucciones-del-proyecto), [instrucciones para un agente de código](../datos-y-it/instrucciones-para-agente-de-codigo.md)

## Objetivo

Los ficheros `AGENTS.md` (o `CLAUDE.md`, o el que use tu herramienta) tienden a crecer: cada vez que el agente se equivoca, alguien añade una línea. Al cabo de unos meses el fichero es largo, repite lo que el código ya dice, tiene reglas que se contradicen y alguna que ya no es cierta. Como el agente lo lee entero en cada sesión, todo eso es ruido en el contexto. Este ejemplo poda uno, primero con ayuda del modelo y después a mano.

## Prompts

**1. El fichero de partida**

```markdown
# AGENTS.md

Eres un experto desarrollador senior de Python con 20 años de experiencia. Escribe siempre
código limpio, mantenible y de alta calidad siguiendo las mejores prácticas.

## Proyecto
Este proyecto es una API hecha con FastAPI. Usa Python. El código está en la carpeta app/.
Los tests están en la carpeta tests/. Usamos PostgreSQL como base de datos.

## Reglas
- IMPORTANTE: ejecuta SIEMPRE los tests.
- Los tests se ejecutan con `python -m pytest tests/`.
- Usa type hints.
- Escribe docstrings en todas las funciones.
- No uses print, usa logging.
- MUY IMPORTANTE: no toques NUNCA la carpeta app/payments/.
- Usa Black para formatear.
- Los tests se lanzan con `uv run pytest`.
- Sé conciso en tus respuestas.
- Piensa paso a paso antes de escribir código.
- Fechas en UTC.
- No uses la librería requests, usa httpx.
- Si modificas un endpoint, actualiza la documentación de docs/api.md.
- Usa ruff para formatear.

## Notas
- El 3 de marzo hubo un problema en producción con las fechas, tener cuidado.
- La base de datos de desarrollo se levanta con docker compose up db.
- Juan es el responsable de pagos.
```

**2. Pedir la revisión al modelo**

```text
Este es el AGENTS.md de un proyecto. Un agente de programación lo lee entero al empezar cada
sesión, así que cada línea que sobra le resta atención a las que importan.

Revísalo y clasifica cada línea en una de estas categorías:
- MANTENER: el agente no puede deducirlo del código y le cambia el comportamiento.
- QUITAR, SE DEDUCE: el agente lo ve leyendo el repositorio (lenguaje, estructura obvia).
- QUITAR, NO AFECTA: no cambia lo que hace el agente (cortesías, rol genérico, "buenas prácticas").
- CONTRADICCIÓN: choca con otra línea. Di con cuál.
- REESCRIBIR: útil pero mal dicho (le falta el porqué, es ambiguo, usa énfasis en lugar de razón).

Para las de REESCRIBIR, propón el texto nuevo. Al final, el fichero resultante.
No inventes convenciones que no estén en el original: si falta algo importante, pregúntalo
en una lista aparte.

<agents_md>
{pegar el fichero}
</agents_md>
```

**3. El resultado, revisado a mano**

```markdown
# AGENTS.md

## Comandos
- Tests: `uv run pytest`. Ejecútalos antes de dar una tarea por terminada.
- Formato y lint: `uv run ruff check --fix && uv run ruff format`.
- Base de datos de desarrollo: `docker compose up db` (los tests de integración la necesitan).

## Convenciones
- Fechas siempre en UTC en base de datos y en la API. Hubo un incidente en producción por
  mezclar zonas horarias; la conversión a hora local la hace el cliente.
- Cliente HTTP: httpx, no requests (necesitamos llamadas asíncronas).
- Logging, no print: los logs se recogen en producción y los print se pierden.
- Si cambias un endpoint, actualiza `docs/api.md`; los equipos de la web y la app lo usan
  como contrato.

## Límites
- No modifiques nada en `app/payments/`: integra con la pasarela de pago y se certifica por
  separado. Si una tarea lo requiere, para y pregunta.
```

## Qué observar

- **De 30 líneas a 14**, y el agente sabe más que antes: cada regla lleva su porqué, que es lo que le permite aplicarla a casos nuevos.
- **Lo que se ha ido, y por qué:**
  - El rol ("experto senior con 20 años") y "código limpio y de alta calidad": no cambian nada en un modelo actual.
  - "Usa Python", "FastAPI", "los tests están en tests/": lo ve en el repositorio.
  - "Piensa paso a paso": innecesario con modelos razonadores, y "sé conciso" choca con pedir un informe útil al terminar.
  - Type hints y docstrings: si el código ya los usa, el agente los imita; si es una norma que se exige, mejor un linter que la compruebe.
  - "Juan es el responsable de pagos": información para personas, no para el agente.
- **Las contradicciones** eran dos: dos comandos distintos para los tests y dos formateadores (Black y ruff). Un agente ante una contradicción elige uno, y no sabes cuál. Hay que preguntar al equipo cuál vale, no dejar que lo decida el modelo.
- **"IMPORTANTE" y "NUNCA" en mayúsculas** se cambian por el motivo. Con modelos actuales, el énfasis tiende a sobreaplicarse; el motivo, en cambio, se generaliza bien.
- **La nota del 3 de marzo** era inútil ("tener cuidado"). Convertida en el porqué de la regla de fechas, sirve.
- El modelo ayuda con la clasificación, pero **la última palabra es tuya**: solo tú sabes cuál de los dos comandos de test es el bueno.

## Variaciones

- Pásale al modelo también el árbol de carpetas y el `pyproject.toml`, y pídele que marque las líneas que el agente ya podría deducir de ellos.
- Pide al agente, al final de una sesión en la que se equivocó, que proponga una línea para el `AGENTS.md` que habría evitado el error. Revísala antes de añadirla: muchas veces la respuesta correcta es arreglar el código o los tests, no añadir una regla.
- Programa una revisión trimestral del fichero, como harías con la documentación.
