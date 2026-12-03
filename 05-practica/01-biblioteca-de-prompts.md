# Tu biblioteca de prompts

Elaborar prompts efectivos lleva tiempo, experimentación y ensayo y error. Lo que funciona merece guardarse.

## Recomendaciones

- **Mantén una biblioteca** con los prompts que mejor te funcionan, a modo de base de conocimiento personal o de equipo.
- **Crea varias versiones** de cada prompt y pruébalas en distintos modelos y para distintos dominios (marketing, ventas, IT, finanzas...).
- **Guarda también las respuestas**, para poder comparar cuando cambies el prompt o el modelo.
- **Comparte** tus prompts y pide feedback.
- **Pide al modelo que reelabore el prompt** desde distintas perspectivas (director general, product manager, cliente, ventas).
- **Haz ingeniería inversa**: dale un texto que te gusta y pídele el prompt que lo habría generado (ver [meta-prompting](../02-tecnicas/06-meta-prompting.md)).

## Qué guardar de cada prompt

```markdown
## Resumen de acta de reunión

- Versión: 3
- Modelos probados: Claude, GPT, Gemini
- Funciona bien para: actas de hasta 2 horas, reuniones internas
- Falla con: reuniones con muchos participantes externos (confunde nombres)
- Último cambio: separar decisiones de temas comentados

### Prompt
...

### Ejemplo de salida buena
...
```

Lo más valioso es la sección de **dónde falla**. Es lo que te ahorra tiempo la próxima vez.

## Prompts como plantillas

Separa la parte fija de la variable con marcadores (ver [anatomía](../01-fundamentos/02-anatomia-de-un-prompt.md)):

```text
Actúa como {rol}. Escribe un {tipo_texto} de unas {n_palabras} palabras sobre {tema} para
{audiencia}. Tono {tono}.
```

Variables habituales:

- **De contexto**: rol, empresa, sector, audiencia.
- **De entrada**: el texto, el documento, la pregunta.
- **De configuración**: longitud, tono, idioma, formato.

## Versionar prompts

Cuando un prompt forma parte de una aplicación, trátalo como código:

- **Versiónalo**: cada cambio, una versión, con el motivo.
- **Pruébalo contra un conjunto fijo de casos** antes de cambiarlo: los típicos, los difíciles y los que fallaron alguna vez. Sin esto, arreglas un caso y rompes otro sin enterarte.
- **Etiqueta** qué versión está en producción y cuál en pruebas.
- **Guarda la configuración del modelo** junto al prompt (modelo, temperatura, esfuerzo de razonamiento): el mismo prompt con otro modelo es otro prompt.

Hay herramientas específicas para esto (registros de prompts como LangSmith, Langfuse o PromptLayer, y las consolas de los propios proveedores), pero un repositorio git con ficheros de texto y un fichero de casos de prueba ya cubre lo esencial.

## Un prompt largo bien hecho

No hay problema en meter tanto detalle como haga falta, siempre que sea coherente y esté orientado. Un prompt puede ser largo y combinar varias técnicas a la vez. Ver [`ejemplos/marketing/estrategia-de-contenidos.md`](../ejemplos/marketing/estrategia-de-contenidos.md): rol, objetivo, audiencia, estructura, ejemplo de estilo, restricciones y referencias en un solo prompt. Es el tipo de prompt que merece la pena crear y guardar.
