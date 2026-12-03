# Escribir una skill

**Técnicas:** skills, descripción que activa, instrucciones con criterio, referencias que se cargan a demanda · **Nivel:** avanzado · **Ver:** [agentes y herramientas](../../06-avanzado/03-agentes-y-herramientas.md#skills), [la skill de esta guía](../../skill/prompt-engineering/SKILL.md)

## Objetivo

Una skill es un paquete de instrucciones que el agente carga solo cuando la tarea lo pide. Este ejemplo escribe una para preparar actas de reunión según las normas de una empresa: primero una versión que no funciona, luego la buena, y por qué la diferencia está casi toda en la descripción.

## Prompts

**1. Una skill que no se activa**

```markdown
---
name: actas
description: Skill de actas.
---

Eres un experto en redactar actas. Sigue estas instrucciones:
1. Lee la transcripción.
2. Escribe el acta.
3. Usa un formato profesional.
```

**2. La versión buena**

Estructura de la carpeta:

```text
actas-de-reunion/
├── SKILL.md
├── plantilla-acta.md
└── ejemplos/
    └── acta-comite-direccion.md
```

`SKILL.md`:

```markdown
---
name: actas-de-reunion
description: Prepara actas de reunión con el formato de la empresa a partir de una transcripción,
  notas sueltas o una grabación transcrita. Úsala cuando el usuario pida un acta, un resumen
  formal de una reunión, las decisiones y tareas de una reunión, o "pasar a limpio" unas notas
  de reunión. No la uses para resúmenes informales de una conversación de chat.
---

# Actas de reunión

Un acta sirve a dos públicos: quien no estuvo y necesita saber qué se decidió, y quien estuvo
y dentro de tres meses quiere comprobar qué se acordó y quién se comprometió a qué. Por eso
importa más la precisión que la redacción.

## Cómo hacerla
- Usa la estructura de `plantilla-acta.md`.
- Separa decisiones (acordadas por el grupo) de tareas (alguien se compromete a algo, con
  fecha) y de asuntos abiertos (se habló pero no se cerró). Es el error más común: presentar
  como decidido algo que quedó pendiente.
- Cada tarea lleva responsable y fecha. Si la transcripción no da fecha, pon "sin fecha" y
  añádelo a las preguntas para el usuario; no la inventes.
- Usa los nombres tal como aparecen. Si alguien solo aparece con el nombre de pila y hay dos
  personas que podrían ser, pregunta.
- No incluyas opiniones ni comentarios personales salvo que se recojan como posición de
  alguien en un desacuerdo.

## Antes de entregar
Comprueba que cada decisión y cada tarea del acta aparece en la fuente. Al final, en una lista
aparte, lo que no estaba claro y conviene confirmar.

Ver un acta de ejemplo con el nivel de detalle esperado en `ejemplos/acta-comite-direccion.md`.
```

## Qué observar

- **La descripción es lo único que el agente ve** de todas las skills disponibles hasta que decide cargar una. "Skill de actas" no dice cuándo usarla; el agente no la carga cuando le piden "pásame a limpio las notas de la reunión de ayer". La descripción buena da las frases con las que se pide la tarea y también cuándo **no** usarla.
- **El cuerpo explica para qué sirve un acta**, y de ahí se derivan las reglas. Con eso el agente resuelve casos que la skill no prevé, como una reunión sin decisiones.
- **Las reglas apuntan a los errores reales** (decisiones frente a asuntos abiertos, fechas inventadas), no a lo que el modelo ya hace bien ("formato profesional").
- **La plantilla y el ejemplo van en ficheros aparte**, y el agente los lee solo si los necesita. El `SKILL.md` se queda corto, y una skill puede llevar documentación extensa sin llenar el contexto.
- **Sin rol de "experto"**: las instrucciones hacen el trabajo.

## Variaciones

- Pide al agente que escriba la skill por ti a partir de tres actas buenas de tu empresa: "Analiza estas actas, deduce las normas que siguen y escribe una skill con su descripción". Después pruébala con una transcripción nueva y corrige.
- Prueba la descripción: escribe diez peticiones distintas (cinco que deberían activar la skill y cinco que no) y comprueba en cuáles la carga el agente.
- Añade un script a la skill (por ejemplo, uno que convierta el acta a .docx con el logotipo) y menciónalo en el `SKILL.md`: el agente lo ejecutará en lugar de intentar generar el fichero a mano.
- Mira cómo está hecha la [skill de esta guía](../../skill/prompt-engineering/SKILL.md): mismo formato, otro tema.
