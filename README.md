# Prompt Engineering

<!-- badges-start -->
[![Web](https://img.shields.io/github/actions/workflow/status/aelena/prompt-eng/web.yml?branch=main&label=web&style=flat)](https://github.com/aelena/prompt-eng/actions/workflows/web.yml) [![Leer online](https://img.shields.io/badge/leer%20online-aelena.com%2Fprompt--eng-526CFE?style=flat&logo=materialformkdocs&logoColor=white)](https://aelena.com/prompt-eng/) [![PDF](https://img.shields.io/badge/PDF-descargar-B30B00?style=flat&logo=adobeacrobatreader&logoColor=white)](https://aelena.com/prompt-eng/descargas/prompt-engineering.pdf) [![Skill](https://img.shields.io/badge/agent%20skill-SKILL.md-D97757?style=flat&logo=claude&logoColor=white)](skill/prompt-engineering/SKILL.md) [![Licencia: CC BY 4.0](https://img.shields.io/badge/licencia-CC%20BY%204.0-EF9421?style=flat&logo=creativecommons&logoColor=white)](LICENSE) [![Idioma](https://img.shields.io/badge/idioma-castellano-C60B1E?style=flat)](#convenciones) [![Último commit](https://img.shields.io/github/last-commit/aelena/prompt-eng?style=flat&label=%C3%BAltimo%20cambio)](https://github.com/aelena/prompt-eng/commits/main)
<!-- badges-end -->

**Guía práctica de prompt engineering en castellano: fundamentos, técnicas, patrones, riesgos y una colección de prompts de ejemplo listos para probar.**

> Prompt engineering es el arte de comunicarse con un modelo de lenguaje generativo.

**¿Vienes con prisa o desde 2024?** Empieza por [Dónde estamos en 2026](donde-estamos-2026.md): qué ha cambiado, qué sigue igual y por dónde empezar según lo que hagas.

También se puede leer como web, con buscador: <https://aelena.com/prompt-eng/>, y descargar en [PDF](https://aelena.com/prompt-eng/descargas/prompt-engineering.pdf) para leerla sin conexión o imprimirla.

Esta guía nace del material de un curso de IA generativa y lo amplía con lo que hoy se considera buena práctica para trabajar con modelos de lenguaje, tanto desde un chat (ChatGPT, Claude, Gemini, Mistral...) como desde una API.

No hay trucos mágicos ni recetas que funcionen siempre. Escribir buenos prompts es un proceso iterativo de prueba y error, y los modelos cambian cada pocos meses: técnicas que eran imprescindibles dejan de serlo y aparecen otras. La guía intenta separar lo estable (claridad, contexto, ejemplos, estructura, verificación) de lo que depende del modelo concreto, y avisa cuando algo ha caducado.

## Para quién

- Profesionales de cualquier área que usan asistentes de IA a diario y quieren mejores resultados.
- Formadores que necesitan material y ejercicios para un curso.
- Desarrolladores que empiezan a integrar modelos de lenguaje en aplicaciones (las partes de salida estructurada, seguridad y versionado son para ellos).

No hace falta saber programar para seguir casi toda la guía.

## Contenido

### [1. Fundamentos](01-fundamentos/README.md)

1. [Qué es el prompt engineering](01-fundamentos/01-que-es-prompt-engineering.md): definición, para qué sirve, tokens y ventana de contexto
2. [Anatomía de un prompt](01-fundamentos/02-anatomia-de-un-prompt.md): tarea, contexto, datos, salida, ejemplos y restricciones
3. [Roles de mensaje y system prompt](01-fundamentos/03-mensajes-y-system-prompt.md): system, user, assistant, ámbito explícito, system prompt por capas y jerarquía de instrucciones
4. [Principios básicos](01-fundamentos/04-principios-basicos.md): especificidad, audiencia, rol, tono, cuantificar, dividir
5. [Delimitadores y formato](01-fundamentos/05-delimitadores-y-formato.md): XML, Markdown, formato de salida, orden de las partes
6. [Parámetros del modelo](01-fundamentos/06-parametros-del-modelo.md): temperature, top_p, penalizaciones, esfuerzo de razonamiento

### [2. Técnicas](02-tecnicas/README.md)

1. [Zero, one y few-shot](02-tecnicas/01-zero-one-few-shot.md)
2. [Batch y chaining](02-tecnicas/02-batch-y-chaining.md): secuencial, en paralelo, condicional e iterativa
3. [Razonamiento](02-tecnicas/03-razonamiento.md): chain of thought, tree of thought, self-consistency
4. [Verificación y autocrítica](02-tecnicas/04-verificacion-y-autocritica.md): self-assessment, reflection, chain of verification
5. [Salida estructurada](02-tecnicas/05-salida-estructurada.md): esquemas, nulos, listas, formato de error, JSON frente a YAML
6. [Meta-prompting](02-tecnicas/06-meta-prompting.md)
7. [Técnicas discutidas](02-tecnicas/07-tecnicas-discutidas.md): emotion prompting, cortesía, trucos que han caducado y qué sigue vigente en 2026

### [3. Patrones](03-patrones/README.md)

1. [Frameworks de prompting](03-patrones/01-frameworks.md): CLEAR, SWOT, PAR, AIDA, STAR
2. [Patrones de interacción](03-patrones/02-patrones-de-interaccion.md)
3. [Conversación y feedback](03-patrones/03-conversacion-y-feedback.md): llevar la conversación, diagnosticar respuestas fallidas e iterar con método

### [4. Riesgos](04-riesgos/README.md)

1. [Alucinaciones](04-riesgos/01-alucinaciones.md)
2. [Seguridad](04-riesgos/02-seguridad.md): prompt injection, leaking, jailbreak, red teaming y batería de pruebas
3. [Antipatrones](04-riesgos/03-antipatrones.md)
4. [Casos límite y prompts defensivos](04-riesgos/04-casos-limite.md): qué resuelve el prompt y qué el código

### [5. Práctica](05-practica/README.md)

1. [Tu biblioteca de prompts](05-practica/01-biblioteca-de-prompts.md)
2. [Trabajar con documentos](05-practica/02-trabajar-con-documentos.md)
3. [Instrucciones personalizadas](05-practica/03-instrucciones-personalizadas.md)

### [6. Avanzado](06-avanzado/README.md)

1. [Modelos razonadores](06-avanzado/01-modelos-razonadores.md): qué técnicas dejan de hacer falta y qué ayuda más que antes
2. [Context engineering](06-avanzado/02-context-engineering.md): qué entra en el contexto, RAG, tareas largas
3. [Agentes y herramientas](06-avanzado/03-agentes-y-herramientas.md): el encargo, describir herramientas, AGENTS.md, skills, seguridad
4. [Evaluar y optimizar](06-avanzado/04-evaluacion.md): conjunto de casos, modelo como juez, bucle de mejora
5. [Imágenes, documentos y audio](06-avanzado/05-multimodal.md)
6. [Generar imágenes](06-avanzado/06-generacion-de-imagen.md)

### [Ejemplos](ejemplos/README.md)

Cincuenta y dos prompts completos organizados por dominio (redacción, marketing, ventas, finanzas, legal, estrategia, operaciones, RR. HH., producto, atención al cliente, datos e IT, clasificación, agentes, contexto y parámetros), cada uno con variantes para comparar, qué observar y cómo seguir experimentando. Ver el [índice de ejemplos](ejemplos/README.md).

### [Notebooks](notebooks/README.md)

Seis ejemplos ejecutables en Python, con las respuestas guardadas para leerlos sin ejecutar nada y un botón para abrirlos en Colab: [salida estructurada con validación y reintentos](notebooks/01-salida-estructurada.ipynb), [una cadena de tres pasos con comprobaciones](notebooks/02-encadenamiento.ipynb), [evaluar dos versiones de un prompt con un modelo como juez](notebooks/03-evaluacion.ipynb), [RAG sencillo con citas](notebooks/04-rag-sencillo.ipynb), [un agente mínimo con herramientas](notebooks/05-agente-con-herramientas.ipynb) y [todo el contexto o el contexto justo](notebooks/06-contexto-seleccionado.ipynb). Para ejecutarlos hace falta una clave propia de un proveedor compatible con la API de OpenAI o un modelo local con Ollama, gratis. Ver [coste y clave](notebooks/README.md#coste-y-clave).

### [Referencias](referencias.md)

Guías oficiales de OpenAI, Anthropic y Google, cursos, artículos de referencia sobre cada técnica y herramientas.

## Estructura del proyecto

```text
prompt-eng/
├── README.md
├── donde-estamos-2026.md                   Qué ha cambiado y por dónde empezar
├── LICENSE                                 CC BY 4.0
├── ROADMAP.md                              Hoja de ruta y pendientes
├── referencias.md                          Guías, artículos y herramientas
├── skill/prompt-engineering/SKILL.md       La guía destilada como skill para agentes
├── mkdocs.yml                              Configuración de la web
├── scripts/
│   ├── web.py                              Prepara y construye la web
│   ├── pdf.py                              Genera la guía en PDF
│   └── requirements-web.txt
├── .github/workflows/web.yml               Publica la web y el PDF en GitHub Pages
│
├── 01-fundamentos/
│   ├── README.md
│   ├── 01-que-es-prompt-engineering.md
│   ├── 02-anatomia-de-un-prompt.md
│   ├── 03-mensajes-y-system-prompt.md
│   ├── 04-principios-basicos.md
│   ├── 05-delimitadores-y-formato.md
│   └── 06-parametros-del-modelo.md
│
├── 02-tecnicas/
│   ├── README.md
│   ├── 01-zero-one-few-shot.md
│   ├── 02-batch-y-chaining.md
│   ├── 03-razonamiento.md
│   ├── 04-verificacion-y-autocritica.md
│   ├── 05-salida-estructurada.md
│   ├── 06-meta-prompting.md
│   └── 07-tecnicas-discutidas.md
│
├── 03-patrones/
│   ├── README.md
│   ├── 01-frameworks.md
│   ├── 02-patrones-de-interaccion.md
│   └── 03-conversacion-y-feedback.md
│
├── 04-riesgos/
│   ├── README.md
│   ├── 01-alucinaciones.md
│   ├── 02-seguridad.md
│   ├── 03-antipatrones.md
│   └── 04-casos-limite.md
│
├── 05-practica/
│   ├── README.md
│   ├── 01-biblioteca-de-prompts.md
│   ├── 02-trabajar-con-documentos.md
│   └── 03-instrucciones-personalizadas.md
│
├── 06-avanzado/
│   ├── README.md
│   ├── 01-modelos-razonadores.md
│   ├── 02-context-engineering.md
│   ├── 03-agentes-y-herramientas.md
│   ├── 04-evaluacion.md
│   ├── 05-multimodal.md
│   └── 06-generacion-de-imagen.md
│
├── notebooks/                              Ejemplos ejecutables (Jupyter)
│   ├── README.md
│   ├── 01-salida-estructurada.ipynb
│   ├── 02-encadenamiento.ipynb
│   ├── 03-evaluacion.ipynb
│   ├── 04-rag-sencillo.ipynb
│   ├── 05-agente-con-herramientas.ipynb
│   └── 06-contexto-seleccionado.ipynb
│
└── ejemplos/
    ├── README.md                           Índice de ejemplos
    ├── _plantilla.md                       Plantilla para añadir ejemplos
    ├── redaccion/
    │   ├── explicar-segun-audiencia.md
    │   ├── mensaje-de-error.md
    │   └── resumen-de-libro.md
    ├── marketing/
    │   ├── descripciones-de-producto.md
    │   ├── eslogan-y-mision.md
    │   └── estrategia-de-contenidos.md
    ├── ventas/
    │   ├── correo-de-prospeccion.md
    │   ├── entrenar-objeciones.md
    │   ├── preparar-reunion-con-cuenta.md
    │   └── resumen-de-llamada-a-crm.md
    ├── finanzas/
    │   ├── analisis-de-desviaciones.md
    │   ├── extraccion-de-facturas.md
    │   └── revision-de-plan-de-negocio.md
    ├── legal/
    │   ├── comparar-versiones-de-contrato.md
    │   ├── resumen-normativo.md
    │   └── revision-de-contrato.md
    ├── negocio/
    │   ├── analisis-de-escenarios.md
    │   ├── consultora-chaining.md
    │   ├── investigacion-de-mercado.md
    │   ├── memo-para-el-consejo.md
    │   └── pre-mortem.md
    ├── operaciones/
    │   ├── analisis-de-incidencia.md
    │   ├── evaluacion-de-proveedores.md
    │   └── redactar-procedimiento.md
    ├── rrhh/
    │   ├── asistente-ofertas-empleo.md
    │   ├── conflicto-en-el-equipo.md
    │   ├── feedback-de-desempeno.md
    │   ├── guia-de-entrevista.md
    │   └── revision-de-sesgos-en-oferta.md
    ├── producto/
    │   ├── brainstorming-de-producto.md
    │   ├── escenarios-de-prueba.md
    │   └── iterar-un-prompt.md
    ├── atencion-al-cliente/
    │   ├── articulo-base-de-conocimiento.md
    │   ├── asistente-con-ambito.md
    │   ├── resena-negativa.md
    │   ├── system-prompt-chatbot.md
    │   └── triaje-de-tickets.md
    ├── datos-y-it/
    │   ├── conjunto-de-evaluacion.md
    │   ├── consulta-sql.md
    │   └── instrucciones-para-agente-de-codigo.md
    ├── clasificacion-y-extraccion/
    │   ├── extractor-de-contactos.md
    │   ├── ironia-sarcasmo-proverbios.md
    │   └── sentimiento-de-resenas.md
    ├── agentes/
    │   ├── agents-md-podado.md
    │   ├── delegar-en-un-subagente.md
    │   ├── describir-herramientas.md
    │   ├── encargo-a-un-agente.md
    │   └── escribir-una-skill.md
    ├── contexto/
    │   ├── memoria-a-largo-plazo.md
    │   ├── resumen-de-traspaso.md
    │   └── seleccionar-y-ordenar-contexto.md
    └── parametros/
        └── keynote-con-parametros.md
```

Las secciones numeradas se leen en orden; cada una tiene un `README.md` con su índice. Los ejemplos se organizan por dominio y enlazan a la sección de la guía que explica cada técnica.

## Por dónde empezar

**Si tienes una hora:**

1. Lee [Anatomía de un prompt](01-fundamentos/02-anatomia-de-un-prompt.md) y lanza las cuatro variantes del ejemplo de *1984*.
2. Haz los ejercicios de condicionar la respuesta y de audiencia de [Principios básicos](01-fundamentos/04-principios-basicos.md).
3. Prueba el [few-shot de ironía y sarcasmo](ejemplos/clasificacion-y-extraccion/ironia-sarcasmo-proverbios.md).

**Si vas a usarlo en serio:** recorre las secciones en orden y, antes de trabajar con datos reales, lee [Riesgos](04-riesgos/README.md).

**Si programas:** abre los [notebooks](notebooks/README.md) en Colab y cambia los prompts para ver qué pasa.

**Si trabajas con agentes:** [agentes y herramientas](06-avanzado/03-agentes-y-herramientas.md), los ejemplos de [agentes](ejemplos/agentes/encargo-a-un-agente.md) y [contexto](ejemplos/contexto/resumen-de-traspaso.md), y el [notebook del agente](notebooks/05-agente-con-herramientas.ipynb).

**Si buscas un prompt para algo concreto:** ve directamente a [Ejemplos](ejemplos/README.md) y a [Frameworks](03-patrones/01-frameworks.md).

## Cómo usar los ejemplos

Cada prompt está en un bloque de código para copiar y pegar. Casi todos traen variantes pensadas para compararse entre sí: el valor está en ver cómo cambia la salida cuando cambia una sola cosa del prompt.

Prueba el mismo prompt en dos o tres modelos distintos y guarda las respuestas. Es la forma más rápida de desarrollar intuición.

## Estado

Versión 0.4. Guía completa en castellano, con una sección avanzada sobre modelos razonadores, context engineering, agentes, evaluación y modelos multimodales, ejemplos prácticos de agentes y de contexto, y seis notebooks ejecutables. También en PDF. Próximos pasos: más dominios y edición en inglés. Ver la [hoja de ruta](ROADMAP.md).

## Skill para agentes

[`skill/prompt-engineering/SKILL.md`](skill/prompt-engineering/SKILL.md) destila la guía en reglas para un agente que escribe, revisa o depura prompts: modo de trabajo, anatomía, system prompts por capas, cuándo usar cada técnica, salida estructurada, qué resuelve el prompt y qué el código, diagnóstico, antipatrones, lista previa y cómo probar. Para el detalle enlaza a la web.

Sigue el formato abierto de Agent Skills. Para usarla con Claude Code, copia la carpeta `skill/prompt-engineering/` a `~/.claude/skills/` (para todos tus proyectos) o a `.claude/skills/` dentro de un proyecto. Otros agentes compatibles con skills la cargan de la misma forma desde su carpeta de skills.

## Web

La web se genera con [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) y se publica sola en GitHub Pages con cada push a `main`. El contenido sigue siendo el de las carpetas del repositorio: `scripts/web.py` lo copia a `docs/`, genera la navegación a partir de los títulos de cada fichero y lanza MkDocs. Un capítulo, un ejemplo o un notebook nuevo aparece en la web sin tocar la configuración. Los notebooks se muestran con sus salidas guardadas ([mkdocs-jupyter](https://github.com/danielfrg/mkdocs-jupyter)); la web no los ejecuta, así que construirla no necesita clave ni cuesta nada.

Para verla en local:

```bash
pip install -r scripts/requirements-web.txt
python scripts/web.py serve
```

## PDF

El mismo workflow genera la guía en PDF y la publica con la web, así que siempre coinciden. `scripts/pdf.py` junta los capítulos, los ejemplos, la página de notebooks y las referencias en el orden de la web, convierte los enlaces internos en enlaces dentro del PDF y lo compone con [Pandoc](https://pandoc.org) y [Typst](https://typst.app), ambos instalados con pip. Los diagramas aparecen como código Mermaid con un enlace a su versión dibujada en la web.

Para generarlo en local (queda en `descargas/`, que no se sube al repositorio):

```bash
pip install -r scripts/requirements-web.txt
python scripts/pdf.py
```

## Convenciones

- Castellano de España, tuteo.
- Sin rayas (em dash) en el texto.
- Los prompts se dejan en el idioma en que se probaron o en el que funcionan mejor; algunos están en inglés a propósito.
- Los resultados de ejemplo indican el modelo y el año con que se obtuvieron, también las salidas guardadas de los notebooks.

## Licencia

[![Licencia Creative Commons Reconocimiento 4.0](assets/cc-by.svg)](https://creativecommons.org/licenses/by/4.0/deed.es)

El contenido de esta guía (texto, ejemplos, notebooks y skill) se publica bajo la licencia [Creative Commons Reconocimiento 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es). Puedes copiarlo, adaptarlo y usarlo para cualquier fin, también comercial, siempre que cites la autoría y enlaces a la licencia, indicando si has hecho cambios. Texto legal completo en [LICENSE](LICENSE).

Forma sugerida de citarla: *Antonio Elena, Prompt Engineering: guía práctica en castellano, <https://aelena.com/prompt-eng/>, CC BY 4.0.*

## Autor

Antonio Elena · [github.com/aelena](https://github.com/aelena)
