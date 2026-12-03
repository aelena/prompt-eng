# Notebooks

Ejemplos ejecutables en Python de seis técnicas de la guía. Cada notebook se puede leer tal cual, con las respuestas guardadas, o abrir en Colab con el botón de arriba y ejecutarlo.

| Notebook | Qué enseña | Capítulos relacionados |
|---|---|---|
| [Salida estructurada con validación y reintentos](01-salida-estructurada.ipynb) | Extraer datos a JSON, validarlos con código y devolver los errores al modelo para que los corrija | [Salida estructurada](../02-tecnicas/05-salida-estructurada.md) |
| [Una cadena de tres pasos con comprobaciones](02-encadenamiento.ipynb) | Extraer, redactar y revisar, con comprobaciones entre pasos | [Batch y chaining](../02-tecnicas/02-batch-y-chaining.md), [verificación](../02-tecnicas/04-verificacion-y-autocritica.md) |
| [Evaluar dos versiones de un prompt](03-evaluacion.ipynb) | Casos fijos, comprobaciones con código, un modelo como juez y por qué hay que calibrarlo | [Evaluar y optimizar](../06-avanzado/04-evaluacion.md) |
| [RAG sencillo: responder con tus documentos](04-rag-sencillo.ipynb) | Buscar fragmentos por significado, responder solo con ellos y citar | [Trabajar con documentos](../05-practica/02-trabajar-con-documentos.md), [context engineering](../06-avanzado/02-context-engineering.md) |
| [Un agente mínimo con herramientas](05-agente-con-herramientas.ipynb) | El bucle de un agente, descripciones de herramientas flojas y buenas, errores que explican, confirmación de lo irreversible en el código | [Agentes y herramientas](../06-avanzado/03-agentes-y-herramientas.md), [describir herramientas](../ejemplos/agentes/describir-herramientas.md) |
| [Todo el contexto o el contexto justo](06-contexto-seleccionado.ipynb) | Todos los documentos, los seleccionados o los seleccionados con metadatos: aciertos y tokens | [Context engineering](../06-avanzado/02-context-engineering.md), [seleccionar y ordenar el contexto](../ejemplos/contexto/seleccionar-y-ordenar-contexto.md) |

## Coste y clave

- **Leerlos no cuesta nada**: las respuestas que ves están guardadas en el notebook. Se generaron con `gpt-5.4-mini` en diciembre de 2026.
- **Ejecutarlos usa tu propia clave** de OpenAI o de cualquier proveedor compatible con su API. Los seis juntos cuestan unos céntimos con un modelo pequeño.
- **Gratis con un modelo local**: con [Ollama](https://ollama.com), define `OPENAI_BASE_URL=http://localhost:11434/v1` y `MODELO` con el modelo que tengas (y `MODELO_EMBEDDINGS`, por ejemplo `nomic-embed-text`, para los de RAG y contexto; para el del agente, un modelo que admita herramientas, como `qwen3` o `llama3.1`). Los modelos pequeños dan respuestas más flojas, y eso también es instructivo.

La clave no se escribe en el notebook: se lee de los *Secrets* de Colab, de la variable de entorno `OPENAI_API_KEY` o se pide al ejecutar, sin mostrarla. Si guardas un notebook con tus salidas, comprueba antes de compartirlo que no contiene datos tuyos.

## Ejecutarlos en local

```bash
pip install openai jupyter
export OPENAI_API_KEY=...   # en PowerShell: $env:OPENAI_API_KEY = "..."
jupyter notebook notebooks/
```
