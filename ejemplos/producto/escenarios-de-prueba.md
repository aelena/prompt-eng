# Escenarios de prueba para un e-commerce

**Técnicas:** rol, ejemplos dentro del prompt, casos extremos · **Nivel:** intermedio · **Ver:** [zero, one y few-shot](../../02-tecnicas/01-zero-one-few-shot.md)

## Objetivo

Generar escenarios de prueba para las funcionalidades de búsqueda y pago de una tienda online, con atención a los casos extremos.

## Situación

En tu rol de creador de productos digitales, colaboras con los equipos de calidad para definir casos de prueba, escenarios y criterios de aceptación. Estás desarrollando una plataforma de comercio electrónico y debes garantizar pruebas sólidas de la búsqueda y los pagos. Algunos escenarios que ya conoces:

- Búsqueda de artículos agotados.
- Uso de caracteres especiales en la búsqueda.
- Aplicar varios cupones de descuento al pagar.
- Introducir datos de pago no válidos.

Reto: con esta información, escribe tú el prompt antes de mirar los de abajo.

## Prompts

**1. Con rol**

```text
Eres un creador de productos digitales que desarrolla una plataforma de comercio electrónico. Los
equipos de calidad definen los casos de prueba, los escenarios y los criterios de aceptación,
prestando especial atención a los casos extremos. Garantiza una cobertura adecuada, revisa los
resultados y coordina las correcciones y la repetición de las pruebas cuando sea necesario. Crea un
plan de pruebas y escenarios que garanticen pruebas sólidas de las nuevas funciones de búsqueda y
pago.
```

**2. Primera persona con ejemplos**

```text
Estoy desarrollando una plataforma de comercio electrónico y necesito garantizar pruebas sólidas
de la búsqueda y el pago. Quiero generar escenarios de prueba con varios casos extremos. Por
ejemplo, ¿qué casos extremos debo probar en la búsqueda de productos? Pueden incluir escenarios
como buscar un artículo agotado o usar caracteres especiales en la consulta. Además, ¿qué
escenarios debo cubrir en el proceso de pago? Por ejemplo, aplicar varios códigos de descuento o
introducir datos de pago no válidos.
```

**3. Con formato de salida para el equipo de QA**

```text
[prompt 2]

Devuelve los escenarios en una tabla con las columnas: ID, funcionalidad, escenario, datos de
entrada, resultado esperado, prioridad (alta/media/baja). Incluye al menos 10 escenarios por
funcionalidad y marca con (*) los que no derivan de mis ejemplos.
```

## Qué observar

- Los ejemplos del prompt 2 orientan el tipo de caso extremo que propone el modelo.
- La versión 3 produce algo directamente utilizable. La marca (*) ayuda a ver qué aporta el modelo más allá de lo que ya sabías.

## Variaciones

- Pide los escenarios en formato Gherkin (Given / When / Then).
- Pide después que revise la tabla buscando huecos de cobertura ([reflection](../../02-tecnicas/04-verificacion-y-autocritica.md)).
