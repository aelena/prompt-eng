# Antipatrones

Errores habituales al escribir prompts.

## Prompt stuffing

Meter demasiada información en el prompt, lo que lleva a respuestas confusas o irrelevantes. Ocurre por ejemplo cuando intentas anticipar todos los casos posibles, cuando pegas documentos enteros "por si acaso" o cuando acumulas instrucciones contradictorias de versiones anteriores.

No es lo mismo que un prompt largo. Un prompt puede ser largo y combinar varias técnicas siempre que todo sea coherente y esté orientado a la tarea (ver el ejemplo de [estrategia de contenidos](../ejemplos/marketing/estrategia-de-contenidos.md)). El problema es la información que no aporta.

Síntomas:

- El modelo ignora instrucciones que sí estaban.
- Responde a una parte del prompt y no a otra.
- Mezcla datos de fuentes que no debía mezclar.

Remedio: quita lo que no sea necesario, delimita lo que quede y, si es mucho, divide en pasos (ver [chaining](../02-tecnicas/02-batch-y-chaining.md)).

## Otros antipatrones

| Antipatrón | Mejor |
|---|---|
| **Prompt vago**: "háblame del marketing" | Objetivo, contexto y formato concretos |
| **Varias tareas mezcladas** en una petición sin estructura | Una tarea por prompt, o pasos numerados |
| **Todo en negativo**: diez "no hagas" y ningún "haz" | Di lo que quieres; las negaciones, solo para excluir algo concreto y con alternativa |
| **Instrucciones contradictorias**: "sé breve" y "explica en detalle" | Revisa el prompt entero antes de enviarlo |
| **Confiar en la primera respuesta** | Itera, regenera, compara |
| **Pedir datos y fuentes sin dar fuentes** | Aporta tú los documentos o activa la búsqueda, y verifica |
| **Ejemplos todos iguales** en few-shot | Ejemplos diversos y equilibrados |
| **Énfasis excesivo**: MAYÚSCULAS, "MUY IMPORTANTE", "NUNCA" en cada línea | Instrucciones normales y claras; el exceso hace que el modelo sobreaplique |
| **Términos que cambian**: "cliente", "usuario" y "comprador" para lo mismo | Un término por concepto |
| **Pegar datos sensibles** (DNI, credenciales, datos personales) | Anonimiza antes (ver [documentos](../05-practica/02-trabajar-con-documentos.md)) |
| **Conversación eterna** con correcciones acumuladas | Resume y empieza una nueva |
| **Prompt no probado** que "seguro que funciona" | Pruébalo con varios casos reales, incluidos los difíciles |
