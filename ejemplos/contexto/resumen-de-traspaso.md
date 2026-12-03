# Resumen de traspaso

**Técnicas:** compactar el contexto, notas fuera de la conversación, qué conservar y qué descartar · **Nivel:** intermedio · **Ver:** [context engineering](../../06-avanzado/02-context-engineering.md#conversaciones-y-tareas-largas), [conversación y feedback](../../03-patrones/03-conversacion-y-feedback.md)

## Objetivo

Una conversación larga o una sesión de trabajo con un agente acaba arrastrando intentos fallidos, instrucciones que cambiaron y detalles que ya no importan. Llega un momento en que conviene empezar de cero, pero sin perder lo que costó averiguar. Este ejemplo escribe el resumen que se pega en la conversación nueva (o se guarda en un fichero), y lo compara con el resumen que se pide sin pensar.

## Prompts

**1. El resumen de siempre**

```text
Resume la conversación.
```

**2. El resumen de traspaso**

```text
Vamos a seguir con este trabajo en una conversación nueva, que empezará sin nada de lo que
hemos hablado aquí. Escribe el resumen que voy a pegar al principio para que se pueda seguir
sin preguntarme nada que ya esté resuelto.

Incluye, en este orden:
1. Objetivo: qué estamos haciendo y para qué, en dos o tres líneas.
2. Estado: qué está hecho, qué está a medias y dónde exactamente se quedó.
3. Decisiones: cada decisión tomada, con su porqué. Si una decisión sustituyó a otra anterior,
   pon solo la vigente.
4. Datos y restricciones: cifras, nombres, plazos, formatos y requisitos que hay que respetar.
5. Preferencias mías que hayas descubierto por el camino (tono, formato, lo que no me gusta).
6. Lo que probamos y no funcionó, en una línea cada cosa, con el motivo. Solo si evita
   repetir el error.
7. Siguiente paso y preguntas abiertas.

No incluyas el desarrollo de la conversación, ni explicaciones de conceptos, ni los textos
completos que ya están en documentos. Si algo es un documento final, di dónde está en lugar
de copiarlo. Máximo 400 palabras.
```

**3. Para tareas de varios días: el fichero de notas**

```text
Actualiza el fichero de notas del proyecto (abajo) con lo de esta sesión. No lo reescribas:
modifica cada sección.

- Estado: sustitúyelo por el estado actual.
- Hecho: añade lo de hoy, con la fecha, una línea por cosa terminada.
- Decisiones: añade las nuevas con su porqué. No borres las antiguas salvo que una nueva las
  sustituya; en ese caso, indica que la antigua queda sustituida y por qué.
- Pendiente: quita lo que se ha hecho, añade lo nuevo y ordénalo por prioridad.
- Preguntas abiertas: quita las respondidas (y pasa la respuesta a Decisiones).

<notas>
{contenido actual del fichero}
</notas>
```

## Qué observar

- **"Resume la conversación"** produce una crónica: "primero hablamos de X, luego probamos Y...". Sirve para recordar, no para continuar. Le falta lo más útil (las decisiones con su porqué, el siguiente paso) y le sobra el relato.
- **Decirle para qué es el resumen** ("una conversación nueva que empezará sin nada") cambia lo que el modelo considera importante. Es la misma técnica de siempre: el propósito decide el contenido.
- **Solo la decisión vigente.** En una conversación larga se toman decisiones que luego se revocan. Si el resumen arrastra las dos, la conversación nueva puede seguir la vieja.
- **Los fallos, en una línea y con motivo.** Lo que se probó y no funcionó es valioso solo si evita repetirlo; el detalle del intento sobra.
- **Revisa el resumen antes de usarlo.** Es lo que la conversación nueva va a tomar como verdad: si el modelo resumió mal una decisión, el error se hereda.
- **El fichero de notas** (prompt 3) es la versión para trabajos largos: vive fuera de la conversación, se actualiza al final de cada sesión y se lee al empezar la siguiente. Lo mismo que haría una persona que retoma un trabajo el lunes. Los agentes de programación lo usan mucho; esta propia guía se escribió con uno.

## Variaciones

- Haz el traspaso, abre la conversación nueva con el resumen y pregúntale: "¿qué necesitarías saber para seguir que no esté aquí?". Lo que pida es lo que faltaba.
- Pide el resumen en un formato estructurado (JSON o secciones fijas) si lo va a leer un programa o un agente en lugar de una persona.
- En un asistente con compactación automática, pregunta al empezar a notarla qué recuerda de las decisiones tomadas. Si falta algo importante, es el momento de hacer un traspaso a mano.
