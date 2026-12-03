# Frameworks de prompting

Estructuras conocidas, muchas heredadas de la consultoría, el marketing o las entrevistas, que sirven como esqueleto para un prompt o como formato para la respuesta. Se usan de dos maneras:

1. **Para construir el prompt**: rellenas cada elemento del framework con tu situación.
2. **Para estructurar la respuesta**: le pides al modelo que responda siguiendo el framework.

Todas se parecen bastante entre sí. Lo valioso no es el acrónimo sino que te obligan a dar contexto, objetivo y resultado esperado.

## CLEAR (Challenge, Limitation, Effect, Action, Result)

Para prompts detallados de resolución de problemas que contemplen los cinco elementos.

```text
We face declining user engagement (challenge), due to limitations in our current marketing
platforms (limitation), so our retention is going down (effect). What upgrades can we do to our
platform (action), so that engagement will grow (result)?
```

Mejorado, pidiendo además que la respuesta use el framework:

```text
We face declining user engagement, due to limitations in our current marketing platforms, so our
retention is going down. What upgrades can we do to our platform, so that engagement will grow?
Use the CLEAR prompting framework to elaborate your response. Be specific. Include possible
products we could incorporate to execute on the strategy you will propose.
```

## SWOT / DAFO (Strengths, Weaknesses, Opportunities, Threats)

Analizar situaciones o decisiones con el formato del DAFO.

```text
Analiza a una persona joven que quiere avanzar en el campo de la inteligencia artificial.
Considera como fortalezas sus habilidades, experiencia o formación previa; como debilidades, los
huecos en el CV; las oportunidades de desarrollo profesional, y las posibles amenazas en el
mercado actual.
```

Si no sabes cómo plantearlo, pídeselo al modelo:

```text
Dame un ejemplo de prompt en español que se ajuste al framework SWOT para analizar la apertura de
una cafetería de especialidad.
```

## PAR (Problem, Action, Result)

Describir un problema y pedir una acción para obtener un resultado concreto. Útil en resolución de problemas.

```text
Ante el problema de una alta rotación del personal (problema), ¿cómo introducir un programa de
compromiso del empleado (acción) para mejorar rápidamente la retención del talento (resultado)?
```

Con más detalle:

```text
Ante el problema de una alta rotación del personal, dame un plan para implementar un programa de
compromiso del empleado que mejore la retención del talento rápidamente y con un coste reducido.
Usa la técnica PAR (Problem, Action, Result) para estructurar la respuesta.
```

## AIDA (Attention, Interest, Desire, Action)

El clásico del copywriting: captar la atención, despertar el interés, crear el deseo y cerrar con una llamada a la acción.

```text
Crea un anuncio que llame la atención con alguna cifra sorprendente sobre el porcentaje de
proyectos que tienen sobrecostes (atención), enganche al lector con una historia relacionada
(interés), despierte el deseo con la lista de características innovadoras de un producto de
gestión de proyectos (deseo) e incluya una llamada a la acción con una oferta del 50 % por tiempo
limitado (acción).
```

Versión más trabajada:

```text
Crea material promocional que llame la atención de clientes corporativos del sector IT destacando
alguna cifra sorprendente sobre el porcentaje de proyectos que tienen sobrecostes y problemas de
plazos. Engancha al lector con un par de casos reales y su impacto en la estrategia y el negocio.
Despierta el interés con la lista de características innovadoras de un producto de gestión de
proyectos IT y termina con una llamada a la acción: una oferta del 50 % por tiempo limitado y
soporte de consultoría con descuento durante 3 meses. Usa un lenguaje profesional y corporativo.
```

Ojo con las "cifras sorprendentes": el modelo puede inventarlas. Dale tú la cifra con su fuente o pide que marque las cifras a verificar.

## STAR (Situation, Task, Action, Result)

Describir una situación, una tarea, las acciones y el resultado. Es el mismo método que se usa en entrevistas por competencias.

```text
In a mature and declining B2B market (situation), I need to maintain sales volumes (task), so what
are 10 possible initiatives and strategies (actions) that would allow me to retain the majority of
our customer base (result)?
```

Con más detalle y un seguimiento:

```text
In a mature and declining B2B professional services market, I need to maintain sales volumes, so
what are the battle-tested initiatives and strategies that would allow me to retain the majority
of our customer base? I am interested in the particularities of the North American market. Order
the initiatives starting with the cheapest and fastest to implement.
```

```text
Great. Expand on the first five and present the results in tabular format.
```

## Otros frameworks

Hay decenas de acrónimos con la misma idea: RTF (Role, Task, Format), CO-STAR (Context, Objective, Style, Tone, Audience, Response), RISEN (Role, Instructions, Steps, End goal, Narrowing), CRISPE... No hace falta memorizarlos. Si un prompt tiene rol, contexto, tarea, audiencia, restricciones y formato de salida, cubre lo que cualquiera de ellos pide.

## Reto

Con lo visto, escribe un prompt con estructura PAR o STAR para un problema real de tu trabajo. Prueba después a pedir la misma respuesta sin framework y compara.
