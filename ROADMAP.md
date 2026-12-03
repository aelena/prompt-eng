# Hoja de ruta

## 0.1

Primera versión a partir de las diapositivas del curso de IA generativa (bloque de Prompt Engineering) y de los ejemplos de clase, enriquecida con material sobre jerarquía de instrucciones, delimitadores, salida estructurada, reflection, meta-prompting y modelos razonadores.

## 0.4 (actual)

- Página de entrada [Dónde estamos en 2026](donde-estamos-2026.md).
- Ejemplos de [agentes](ejemplos/agentes/encargo-a-un-agente.md): encargo, descripción de herramientas, podar un AGENTS.md, escribir una skill y delegar en un subagente.
- Ejemplos de [contexto](ejemplos/contexto/resumen-de-traspaso.md): resumen de traspaso, seleccionar y ordenar el contexto, y qué debe recordar un asistente.
- Notebooks de un [agente con herramientas](notebooks/05-agente-con-herramientas.ipynb) y de [contexto seleccionado](notebooks/06-contexto-seleccionado.ipynb).
- Licencia CC BY 4.0.

## 0.3

- [Notebooks](notebooks/README.md) ejecutables: salida estructurada con validación y reintentos, encadenamiento con comprobaciones, evaluación con modelo juez y su calibración, y RAG sencillo con citas. Salidas guardadas con `gpt-5.4-mini`, publicados en la web y con botón para abrirlos en Colab.
- [Edición en PDF](https://aelena.com/prompt-eng/descargas/prompt-engineering.pdf), generada con Pandoc y Typst en el mismo workflow que la web.

## 0.2

- Ejemplos para trece dominios de negocio.
- Material adaptado de *The Prompting Book*: casos límite y prompts defensivos, ámbito explícito, system prompts por capas, batería de pruebas, diagnóstico de respuestas, formas de encadenar, salida estructurada robusta, antipatrones, few-shot contrastivo y roles.
- Antipatrones de 2026: modelos razonadores, memoria, agentes y evaluación.
- Sección [6. Avanzado](06-avanzado/README.md): modelos razonadores, context engineering, agentes y herramientas, evaluación y optimización, imágenes y audio, generación de imagen.
- Revisión de la vigencia de las [técnicas discutidas](02-tecnicas/07-tecnicas-discutidas.md).
- Web con MkDocs Material en <https://aelena.com/prompt-eng/>.
- [Skill para agentes](skill/prompt-engineering/SKILL.md) con la guía destilada.

## Pendiente

### Ejemplos

- Más dominios: educación, sector público, sanidad, ingeniería, programación.
- Ejemplos para la sección avanzada que faltan: prompt de imagen, extracción de documentos escaneados.
- Resultados de ejemplo con modelos actuales para los ejemplos que solo tienen resultados de 2024.

### Edición bilingüe

- Edición en inglés con la misma estructura. El castellano manda: el contenido nuevo entra primero en castellano.
- Decidir la organización: ficheros `.en.md` junto a los `.md`, o carpeta `en/` con el mismo árbol, y el selector de idioma en la web.
