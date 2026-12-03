# Feedback de desempeño a partir de notas sueltas

**Técnicas:** tono, audiencia, estructura, no inventar · **Nivel:** inicial · **Ver:** [principios básicos](../../01-fundamentos/04-principios-basicos.md)

## Objetivo

Convertir las notas de un responsable en un feedback de evaluación concreto, equilibrado y que se pueda entregar.

## Prompt

```text
Soy responsable de un equipo y tengo que preparar la evaluación anual de una persona. Estas son
mis notas, sin orden:

<notas>
- entrega siempre a tiempo, muy fiable
- en el proyecto de migración se encargó de todo el plan de pruebas, salió muy bien
- le cuesta decir que no, acaba con demasiadas cosas
- en reuniones con cliente habla poco aunque sabe mucho
- ha formado a los dos nuevos sin que se lo pidiera
- quiere ir hacia gestión de proyectos
</notas>

Redacta el feedback con esta estructura:
1. Lo que ha hecho especialmente bien este año (con los ejemplos de mis notas).
2. Dos áreas de mejora, formuladas como comportamientos concretos, no como rasgos de carácter.
3. Una propuesta de objetivos para el próximo año, conectada con su interés por la gestión de
   proyectos.

Tono: directo, cercano y respetuoso. Tutea. Sin frases hechas de evaluación ("sigue así", "tiene
mucho potencial"). Usa solo lo que está en mis notas; si algo necesita un ejemplo que no tengo,
déjalo marcado como [AÑADIR EJEMPLO].
```

## Qué observar

- "Comportamientos concretos, no rasgos de carácter": "le cuesta decir que no" se convierte en algo accionable como "acepta tareas sin revisar su carga".
- La marca [AÑADIR EJEMPLO] evita que el modelo invente situaciones que la persona sabría falsas.

## Variaciones

- Pide también una versión para la conversación en persona: cómo abrir, qué preguntar, cómo cerrar.
