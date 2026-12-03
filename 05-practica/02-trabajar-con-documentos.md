# Trabajar con documentos adjuntos

La mayoría de asistentes permiten adjuntar documentos (PDF, Word, Excel, imágenes) para complementar o ampliar el conocimiento del modelo. Es la forma más sencilla de reducir alucinaciones y de trabajar con información propia.

## Recomendaciones

- **Elimina datos sensibles** antes de subir nada: DNI, credenciales, datos personales en general. Revisa también la política de uso de datos del servicio y la de tu empresa.
- **Formatos sencillos funcionan mejor.** Para información textual pura, Markdown y JSON van muy bien. Un PDF escaneado o con maquetación compleja se lee peor.
- **Consolida.** Si tienes datos de varios orígenes, unirlos en un único documento con una estructura clara (cabeceras, secciones) ayuda al modelo a relacionar la información y a hacer referencias cruzadas.
- **Quita lo que no haga falta**, para no gastar contexto ni distraer al modelo.
- **No le pidas datos o fuentes que no estén en el documento.** El modelo tiende a dar información falsa con apariencia creíble. Verifica siempre con tus propios datos.
- **Asegúrate de que los documentos están relacionados.** Combinar documentos sin relación lleva a respuestas confusas.

## Cómo preguntar sobre un documento

```text
<documento>
{contenido}
</documento>

Responde a la pregunta usando solo la información del documento. Antes de responder, cita
literalmente las frases del documento en las que te basas. Si la respuesta no está en el
documento, dilo.

Pregunta: {pregunta}
```

Con documentos largos:

- Pon el documento arriba y la pregunta abajo.
- Si son varios, etiqueta cada uno con un identificador y su origen, y pide que cite el identificador.
- Pide primero la extracción de lo relevante y después la respuesta, en dos pasos.

## Flujos encadenados con documentos

Un patrón muy productivo en un chat: ir añadiendo documentos a lo largo de la conversación para que cada uno enriquezca el resultado anterior. Ver el ejemplo completo en [`ejemplos/negocio/consultora-chaining.md`](../ejemplos/negocio/consultora-chaining.md).
