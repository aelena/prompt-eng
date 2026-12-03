# Resumen normativo para no juristas

**Técnicas:** audiencia, fuente proporcionada, chain of verification, aviso obligatorio · **Nivel:** intermedio · **Ver:** [verificación y autocrítica](../../02-tecnicas/04-verificacion-y-autocritica.md)

## Objetivo

Explicar a un equipo de negocio qué le exige una norma (por ejemplo, el Reglamento de IA de la UE o el RGPD) sin que el modelo cite artículos que no existen.

## Prompt

```text
Vas a explicar una norma a un equipo de producto que no tiene formación jurídica.

<norma>
{pega aquí los artículos relevantes del texto oficial, por ejemplo del BOE o del DOUE}
</norma>

<nuestro_caso>
Estamos lanzando un asistente de IA que ayuda a los empleados de RR. HH. a preseleccionar
candidaturas.
</nuestro_caso>

1. Explica en un máximo de 300 palabras qué exige la norma en nuestro caso, en lenguaje llano.
2. Haz una lista de obligaciones concretas, cada una con el artículo del texto proporcionado que
   la establece. Cita solo artículos que estén en <norma>.
3. Lista lo que no puedes determinar con el texto proporcionado y que debería consultarse con el
   departamento jurídico.
4. Revisa tu respuesta: para cada artículo citado, comprueba que aparece en <norma> y que dice lo
   que afirmas. Corrige lo que no se sostenga.

Termina con esta frase literal: "Este resumen es orientativo y no constituye asesoramiento
jurídico."
```

## Qué observar

- Dar el texto de la norma, en lugar de confiar en la memoria del modelo, es lo que más reduce los artículos inventados.
- El paso 3 da al modelo una salida honesta para lo que no sabe.
- El paso 4 es una chain of verification dentro del mismo prompt.

## Variaciones

- Sin pegar la norma, compara el resultado: ¿cita artículos inexistentes o desactualizados?
- Pide una tabla de obligaciones con responsable y plazo para convertirla en plan de cumplimiento.
