# Instrucciones para un agente de código

**Técnicas:** fichero de instrucciones persistentes (AGENTS.md, CLAUDE.md), explicar el porqué, límites de actuación · **Nivel:** avanzado · **Ver:** [roles de mensaje y system prompt](../../01-fundamentos/03-mensajes-y-system-prompt.md), [principios básicos](../../01-fundamentos/04-principios-basicos.md)

## Objetivo

Los agentes de programación (Claude Code, Codex, Cursor, Copilot y otros) leen un fichero de instrucciones del repositorio al empezar cada sesión. Es un system prompt que vive con el código. Este ejemplo muestra uno para un proyecto pequeño.

## Fichero `AGENTS.md`

```markdown
# Proyecto: API de reservas

API REST en Python 3.12 con FastAPI y PostgreSQL. La usan la web y la app móvil.

## Cómo trabajar aquí
- Instalar: `uv sync`
- Tests: `uv run pytest`. Ejecútalos antes de dar una tarea por terminada.
- Formato y lint: `uv run ruff check --fix && uv run ruff format`

## Estructura
- `app/routes/`: endpoints. Sin lógica de negocio: delegan en `app/services/`.
- `app/services/`: lógica de negocio. Aquí van los tests unitarios.
- `app/db/`: modelos y migraciones (Alembic).

## Convenciones
- Fechas siempre en UTC en base de datos; la conversión a hora local la hace el cliente.
  Motivo: tenemos usuarios en Canarias y la península, y ya hubo un error por mezclar zonas.
- Los importes son enteros en céntimos. Nunca float: los redondeos generaron descuadres.
- Mensajes de error al usuario en castellano; logs en inglés.

## Límites
- No modifiques migraciones ya aplicadas: crea una nueva.
- No toques `app/payments/` sin pedirlo explícitamente: integra con la pasarela de pago y se
  certifica por separado.
- No añadas dependencias nuevas sin proponerlo antes.
- Pregunta antes de cualquier cambio que rompa la API pública.
```

## Qué observar

- Cada convención lleva su motivo. El agente generaliza mejor: si sabe por qué los importes van en céntimos, tampoco usará float en un cálculo nuevo.
- Los comandos exactos (tests, lint) son lo más útil: el agente puede comprobar su propio trabajo.
- Los límites son de actuación, no de estilo: qué no tocar y cuándo preguntar.
- Breve. Un fichero de instrucciones largo se convierte en ruido; mantén solo lo que el agente no puede deducir del código.

## Variaciones

- Pide al propio agente que proponga el fichero tras explorar el repositorio, y revísalo.
- Añade instrucciones por carpeta (un `AGENTS.md` en `app/payments/` con reglas específicas).
