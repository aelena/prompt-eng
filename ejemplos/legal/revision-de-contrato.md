# Revisión de un contrato contra una lista de cláusulas

**Técnicas:** citar antes de valorar, lista de comprobación, permitir "no aparece" · **Nivel:** intermedio · **Ver:** [trabajar con documentos](../../05-practica/02-trabajar-con-documentos.md), [alucinaciones](../../04-riesgos/01-alucinaciones.md)

## Objetivo

Hacer una primera pasada sobre un contrato de proveedor para detectar cláusulas ausentes o desfavorables. No sustituye la revisión de un abogado; la prepara.

## Prompt

```text
Eres asistente de un departamento jurídico de empresa. Revisas contratos de prestación de
servicios desde el punto de vista del cliente (nosotros).

<contrato>
{texto del contrato}
</contrato>

Para cada cláusula de la lista:
1. Copia literalmente el texto del contrato que la regula, con su número de cláusula.
2. Si no existe, escribe "NO APARECE".
3. Valora el riesgo para nosotros: bajo / medio / alto, y explica en una frase por qué.

Lista:
- Objeto y alcance del servicio
- Duración, renovación automática y preaviso
- Precio, revisión de precios y forma de pago
- Niveles de servicio y penalizaciones
- Limitación de responsabilidad
- Confidencialidad
- Protección de datos (encargo de tratamiento según RGPD)
- Propiedad intelectual de los entregables
- Resolución anticipada
- Ley aplicable y jurisdicción

Devuelve una tabla con las columnas: cláusula, texto citado, riesgo, motivo.
Después, lista las cinco cuestiones que conviene negociar, por orden de importancia.

No interpretes lo que el contrato no dice. Si una cláusula es ambigua, dilo.
```

## Qué observar

- Citar el texto literal primero obliga al modelo a anclarse en el documento. Comprueba que las citas existen y son exactas.
- "NO APARECE" es tan valioso como lo que sí aparece: una cláusula ausente suele ser el riesgo mayor.
- La valoración del riesgo depende del punto de vista. Prueba a cambiarlo a "desde el punto de vista del proveedor".

## Variaciones

- Añade vuestras posiciones estándar ("nuestra limitación de responsabilidad aceptable es...") y pide que compare.
- Para contratos largos, divide en dos pasos: primero extraer las cláusulas, después valorarlas.
