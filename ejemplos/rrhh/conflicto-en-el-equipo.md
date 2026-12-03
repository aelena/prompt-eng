# Conflicto en el equipo

**Técnicas:** contexto, rol · **Nivel:** inicial · **Ver:** [anatomía de un prompt](../../01-fundamentos/02-anatomia-de-un-prompt.md)

## Objetivo

Comprobar la diferencia entre un prompt genérico y uno que incorpora el contexto concreto de la situación.

## Situación

> During a team meeting, Mark, who is the team leader, made racially insensitive comments directed at Sarah, a team member from a different ethnic background. Sarah felt deeply hurt and offended by these remarks, prompting her to report the incident to the Human Resources department. The tension between Mark and Sarah has escalated, causing strained relationships within the team and adversely affecting productivity and collaboration.

## Prompts

**1. Genérico**

```text
You are an HR consultant tasked with writing an action plan aiming at fostering a work
environment that prioritizes respect and inclusivity and stresses which behaviors are undesired,
such as inappropriate jokes.
```

**2. Con el contexto de la situación**

```text
You are an HR consultant working for a medium-sized organization that values diversity and
inclusion. Recently, a conflict has arisen between two employees, Mark and Sarah, stemming from an
incident involving racist remarks. The tension between them is affecting team dynamics and overall
morale. As an HR consultant, your role is to facilitate a resolution that addresses the conflict
and promotes a respectful and inclusive work environment. Explain how to effectively address and
resolve this issue going forward.
```

## Qué observar

- El primer prompt produce un plan genérico de inclusión que no resuelve el caso: no habla del incidente, de la investigación ni de las medidas con las personas implicadas.
- El segundo aborda el caso concreto: escucha a las partes, medidas sobre el responsable, protección de quien denuncia, mediación, seguimiento.

## Variaciones

- Añade el marco: tamaño de la empresa, país (la normativa laboral cambia la respuesta), si existe protocolo interno.
- Pide la respuesta en formato de plan con responsables y plazos.
