# Clasificar ironía, sarcasmo y proverbios

**Técnicas:** few-shot, batch · **Nivel:** inicial · **Ver:** [zero, one y few-shot](../../02-tecnicas/01-zero-one-few-shot.md)

## Objetivo

Enseñar con ejemplos una clasificación sutil que costaría mucho definir con palabras.

## Prompt

```text
Aquí hay unos ejemplos de frases sarcásticas, irónicas y proverbios:

aplaudo porque acabó, no porque me haya gustado // sarcasmo
Encuentro la televisión muy educativa. Cada vez que alguien la enciende, me voy a otra habitación a leer // ironía
No encuentres la falta, encuentra el remedio // proverbio
Si no tienes enemigos es que algo no has hecho bien // ironía
No soy grosero, solo digo lo que los demás piensan // sarcasmo
Bonita forma de contestar // ironía
Los sabios buscan la sabiduría; los necios creen haberla encontrado // proverbio
Ya te llamo yo si eso // ironía
Todos tienen derecho a ser estúpidos, pero tú estás abusando de ese privilegio // sarcasmo
Un hombre está dispuesto a creer aquello que le gustaría que fuera cierto // proverbio
Si no lees el periódico no estás informado. Si lo lees, estás desinformado // ironía
Algún pueblo se ha quedado sin tonto // sarcasmo
El que busca un amigo sin defectos se queda sin amigos // proverbio

Basándote en estos ejemplos, clasifica estas 5 frases. Simplemente repite la frase y comenta con
el mismo formato la clasificación.

La recompensa de una buena acción está en haberla hecho
No guardo rencor, pero tengo buena memoria
La persona que te pida que seas tú mismo no te podía haber dado peor consejo
Estoy seguro de que harás un gran trabajo
Qué gran día, parece un lunes cualquiera
```

## Qué observar

- El formato `frase // etiqueta` se respeta sin necesidad de describirlo.
- "Estoy seguro de que harás un gran trabajo" es ambigua sin contexto: puede ser sincera o sarcástica. Fíjate en cómo la resuelve el modelo y si lo señala.
- La frontera entre ironía y sarcasmo es discutible incluso entre personas. Si el modelo duda, los ejemplos probablemente también lo hacen.

## Variaciones

- Añade una cuarta categoría ("literal") con ejemplos y vuelve a clasificar.
- Pide una justificación breve de cada clasificación.
- Prueba con frases propuestas por otras personas.
- Lánzalo varias veces y mira en qué frases cambia la clasificación ([self-consistency](../../02-tecnicas/03-razonamiento.md)).
