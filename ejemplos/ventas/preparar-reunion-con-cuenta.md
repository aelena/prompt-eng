# Preparar una reunión con una cuenta

**Técnicas:** investigación con búsqueda web, plantilla de briefing, marcar lo no verificado · **Nivel:** intermedio · **Ver:** [alucinaciones](../../04-riesgos/01-alucinaciones.md), [patrones de interacción](../../03-patrones/02-patrones-de-interaccion.md)

## Objetivo

Llegar a una primera reunión comercial sabiendo lo esencial de la empresa y de la persona, en una página. Requiere un asistente con búsqueda web o modo de investigación.

## Prompt

```text
Tengo una primera reunión comercial el jueves con {nombre y cargo} de {empresa}. Vendemos
{nuestro producto en una frase}.

Investiga en fuentes públicas y prepara un briefing de una página con esta estructura:

## La empresa
Sector, tamaño aproximado, sedes, resultados recientes si son públicos.

## Qué está pasando
Noticias de los últimos 12 meses: cambios de dirección, adquisiciones, expansión, recortes,
proyectos de transformación. Con fecha y enlace a la fuente.

## La persona
Trayectoria y responsabilidades según fuentes públicas profesionales. Nada personal.

## Posibles necesidades
Tres hipótesis de por qué nuestro producto podría interesarles, cada una apoyada en un hecho de
las secciones anteriores.

## Preguntas para la reunión
Cinco preguntas abiertas para validar o descartar esas hipótesis.

Reglas:
- Cada dato con su fuente. Si no encuentras fuente, no lo incluyas.
- Marca con [ANTIGUO] cualquier dato de más de 18 meses.
- Si no encuentras información suficiente sobre algo, dilo en lugar de rellenar.
```

## Qué observar

- Sin búsqueda web, el modelo responderá de memoria con datos desactualizados o inventados. Compruébalo lanzando el prompt con y sin búsqueda.
- La sección "posibles necesidades" obliga a conectar los hechos con tu producto: es lo que convierte una ficha en preparación comercial.
- "Nada personal" acota la investigación de la persona a lo profesional.

## Variaciones

- Añade lo que ya sabes de la cuenta (historial en el CRM) para que no lo repita y busque lo nuevo.
