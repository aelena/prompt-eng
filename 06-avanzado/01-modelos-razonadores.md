# Prompting para modelos razonadores

Los modelos razonadores piensan antes de responder: generan un razonamiento interno, que a veces ves resumido y a veces no, y después la respuesta. Hoy son el modelo por defecto en casi todos los asistentes y APIs, y cambian qué técnicas de prompting merecen la pena.

Este capítulo amplía lo que se introdujo en [técnicas de razonamiento](../02-tecnicas/03-razonamiento.md) y en [parámetros del modelo](../01-fundamentos/06-parametros-del-modelo.md).

## Qué cambia

Con un modelo clásico, el prompt tenía que hacer parte del trabajo de pensar: pedir el razonamiento, dar los pasos, simular varias líneas de pensamiento. Un modelo razonador ya hace eso por su cuenta. Tu trabajo se desplaza de **cómo pensar** a **qué resolver y cómo saber que está bien resuelto**.

| Técnica clásica | Con un modelo razonador |
|---|---|
| "Piensa paso a paso" | Innecesario. No suele molestar, pero no aporta |
| Dictar los pasos del razonamiento | Suele empeorar: limita al modelo a tu camino, que puede no ser el mejor. Da el objetivo y los criterios |
| Tree of thought simulado con varios "expertos" | Innecesario; el modelo explora alternativas por dentro. Si quieres ver las alternativas, pídelas como parte de la salida |
| Self-consistency (varias respuestas y votar) | Menos necesario. Sigue teniendo sentido cuando un error es caro |
| Ejemplos few-shot con razonamiento detallado | Mejor ejemplos solo de la salida; el razonamiento de los ejemplos puede encorsetar el suyo |
| Repetir la instrucción importante | Innecesario; siguen las instrucciones con más fidelidad |
| Pedir que revise su respuesta | **Sigue ayudando**, sobre todo si das criterios concretos para revisar |

## Qué sigue ayudando, y más que antes

Un modelo que razona bien sobre un problema mal planteado llega con mucha seguridad a una respuesta equivocada. Por eso importa todavía más:

- **El objetivo de verdad**, no solo la tarea: para qué se usará la respuesta y qué decisión apoya.
- **Los criterios de éxito**: cómo sabrías que la respuesta es buena. Es lo que el modelo usará para comprobarse.
- **Las restricciones reales**: presupuesto, plazos, normativa, lo que ya se ha descartado y por qué.
- **El contexto completo**: datos, documentos, el estado actual. El modelo no puede razonar sobre lo que no ve.
- **El formato de salida**: el razonamiento es suyo; la forma de la respuesta la decides tú.

Compara:

```text
Piensa paso a paso. Primero analiza los costes, después los riesgos, luego compara las dos
opciones con una tabla de pros y contras y finalmente da una recomendación.
¿Abrimos la delegación en Valencia o en Málaga?
```

```text
Tenemos que decidir dónde abrir la segunda delegación comercial: Valencia o Málaga.

Contexto:
- Somos una empresa de software para despachos profesionales, 40 empleados, sede en Madrid.
- La delegación tendrá 6 comerciales y 2 técnicos de implantación.
- Presupuesto del primer año: 450.000 €, incluido el local.
- El 60 % de nuestros clientes potenciales nuevos está en Levante y Andalucía.
- Descartamos Barcelona porque ya tenemos un distribuidor allí.

Una buena recomendación:
- dice qué ciudad y por qué, en un párrafo;
- explica qué tendría que ser cierto para que la otra opción fuera mejor;
- señala los dos datos que más cambiarían la decisión y que no tenemos.

Responde en menos de 300 palabras.
```

El segundo no dice cómo pensar. Dice qué se decide, con qué datos y cómo se reconoce una buena respuesta. El modelo hará su propio análisis de costes y riesgos, y probablemente alguno que no se te había ocurrido.

## El esfuerzo de razonamiento

Los modelos razonadores tienen un control de cuánto piensan: un nivel de esfuerzo (bajo, medio, alto), un presupuesto de tokens de pensamiento o un modo adaptativo en el que el modelo decide. Los nombres y los valores cambian entre proveedores y versiones, así que consulta la documentación del que uses.

| Tarea | Esfuerzo |
|---|---|
| Clasificar, extraer, reformular, traducir, responder preguntas sencillas | Bajo, o sin razonamiento |
| Redactar con criterio, resumir documentos largos, revisar un texto | Medio |
| Análisis con muchas variables, planificación, código difícil, matemáticas, depurar | Alto |

Más esfuerzo es más tiempo y más coste, y en tareas sencillas no mejora la respuesta: a veces la complica, porque el modelo le da demasiadas vueltas a algo obvio. En un chat, elegir el modo "rápido" o el "de pensar" es esta misma decisión.

Si ajustas el esfuerzo desde el prompt (algunos modelos responden a "piensa a fondo antes de responder" o "responde rápido, no hace falta pensar mucho"), hazlo de forma general. Lo que funciona es decir **cuánto importa** la tarea, no **cómo** pensarla.

## El razonamiento visible

Muchos asistentes enseñan el razonamiento, completo o resumido. Es útil, con dos cautelas:

- **Sirve para depurar el prompt.** Si el razonamiento muestra que el modelo entendió otra cosa, que se le escapó una restricción o que dio por hecho un dato, ya sabes qué falta en el prompt.
- **No es una explicación fiable de la respuesta.** El razonamiento mostrado no siempre refleja lo que de verdad determinó la respuesta, y a veces es un resumen hecho por otro modelo. No lo uses como justificación ante terceros; si necesitas una justificación, pídela como parte de la respuesta y compruébala.

No pidas al modelo que copie su razonamiento en la respuesta "para verlo": pagas el pensamiento dos veces y la respuesta se alarga. Si necesitas trazabilidad, pide una justificación breve de dos o tres puntos.

## Con herramientas y en agentes

Los modelos razonadores actuales pueden pensar entre una llamada a una herramienta y la siguiente: buscan, leen el resultado, razonan sobre él y deciden el siguiente paso. Para aprovecharlo:

- Describe qué cuenta como **terminado**: "cuando los tests pasen", "cuando tengas tres fuentes que coincidan".
- Pide que **compruebe** con las herramientas en lugar de suponer: "verifica ejecutando el código", "contrasta la cifra con el informe".
- Pon **límites**: número de búsquedas, de intentos o de tiempo.

Ver más en [agentes y herramientas](03-agentes-y-herramientas.md).

## Y los modelos pequeños o locales

No todos los modelos son razonadores. Muchos modelos locales y modelos pequeños baratos no razonan por su cuenta, y con ellos las técnicas clásicas siguen funcionando: pedir el razonamiento antes de la respuesta, ejemplos con razonamiento, dividir en pasos. Hay también modelos abiertos con modo de razonamiento; con esos, aplica lo de este capítulo.

Una regla práctica para saber en qué caso estás: lanza la misma pregunta difícil con "razona paso a paso antes de responder" y sin ello. Si la diferencia es grande, trata al modelo como clásico.

## Resumen

1. Dedica el prompt al problema: objetivo, contexto, restricciones, criterios de éxito y formato.
2. No dictes los pasos del razonamiento.
3. Ajusta el esfuerzo a la tarea; el máximo no es el mejor por defecto.
4. Pide que se compruebe contra criterios o con herramientas.
5. Lee el razonamiento para depurar tu prompt, no como prueba de que la respuesta es correcta.
