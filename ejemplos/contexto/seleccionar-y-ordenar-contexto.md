# Seleccionar y ordenar el contexto

**Técnicas:** contexto mínimo suficiente, documentos delimitados con origen y fecha, lo estable arriba, la pregunta al final · **Nivel:** intermedio · **Ver:** [context engineering](../../06-avanzado/02-context-engineering.md), [notebook de contexto seleccionado](../../notebooks/06-contexto-seleccionado.ipynb)

## Objetivo

Con ventanas de contexto enormes, la tentación es pegarlo todo y que el modelo se apañe. Funciona más veces de las que debería, pero falla justo donde duele: cuando hay versiones antiguas de un documento, datos contradictorios o una pregunta que depende de un detalle concreto. Este ejemplo prepara el contexto de una misma consulta de tres formas.

## Prompts

Situación: en un departamento de compras, alguien pregunta por el límite de gasto que puede aprobar sin la firma de dirección. En la carpeta compartida hay 23 documentos: dos versiones de la política de compras (2024 y 2026), actas de comité, correos reenviados, plantillas y un manual de la herramienta de pedidos.

**1. Todo dentro**

```text
Te paso todos los documentos de la carpeta de Compras.

{los 23 documentos pegados uno detrás de otro}

¿Hasta qué importe puede aprobar una compra un responsable de departamento sin la firma de
dirección?
```

**2. Seleccionado**

```text
¿Hasta qué importe puede aprobar una compra un responsable de departamento sin la firma de
dirección?

{solo la política de compras de 2026 y el acta del comité que la aprobó}
```

**3. Seleccionado, ordenado y etiquetado**

```text
Respondes dudas sobre la normativa interna de Compras usando solo los documentos de abajo.
Si dos documentos se contradicen, manda el vigente más reciente; si no está claro cuál es,
dilo. Cita el documento del que sale cada dato.

<documentos>
<documento id="politica-2026" titulo="Política de compras" version="3.0" fecha="2026-03-01" estado="vigente">
...
</documento>
<documento id="acta-comite-2026-02" titulo="Acta del comité de dirección" fecha="2026-02-18">
...
</documento>
<documento id="politica-2024" titulo="Política de compras" version="2.1" fecha="2024-01-15" estado="sustituida por la 3.0">
...
</documento>
</documentos>

Pregunta: ¿hasta qué importe puede aprobar una compra un responsable de departamento sin la
firma de dirección?
```

## Qué observar

- **Con todo dentro**, la respuesta depende de qué versión de la política "pese" más en el contexto. Si la de 2024 dice 3.000 € y la de 2026 dice 5.000 €, el modelo puede dar cualquiera de las dos, mezclarlas o elegir la que aparece en un correo reenviado. Y cada consulta cuesta decenas de miles de tokens.
- **Seleccionado** acierta y es barato, pero ha perdido una cosa: si alguien pregunta "¿esto cambió?", ya no hay forma de saberlo.
- **Seleccionado y etiquetado** es el punto bueno: los documentos relevantes, y la versión antigua presente pero **marcada como sustituida**. El modelo puede responder "5.000 € desde marzo de 2026; antes eran 3.000 €" y citar las dos fuentes.
- **Los metadatos hacen el trabajo**: fecha, versión y estado en cada documento. Sin ellos, el modelo no tiene forma de saber cuál manda, y tú tampoco cuando revises la respuesta.
- **El orden**: instrucciones estables arriba, documentos en medio, la pregunta al final. Además de ayudar al modelo, permite reutilizar la parte estable con la caché de prompts.
- **La selección la puedes hacer tú** (en un chat, eligiendo qué adjuntas) **o un sistema de búsqueda** (en una aplicación, con RAG). El principio es el mismo: lo mínimo suficiente.

## Variaciones

- Haz la prueba de verdad con una carpeta tuya que tenga versiones antiguas de algún documento: pregunta lo mismo con todo dentro y con lo seleccionado, varias veces.
- Añade a la versión 3 un documento irrelevante pero parecido (la política de viajes, con sus propios límites de importe) y comprueba si el modelo los confunde.
- Pide al modelo que haga la selección: "De esta lista de documentos con su título, fecha y resumen de una línea, dime cuáles necesitas para responder a esta pregunta y por qué". Es un primer paso de búsqueda que puedes encadenar con la respuesta.
- El [notebook de contexto seleccionado](../../notebooks/06-contexto-seleccionado.ipynb) mide la diferencia en aciertos y en tokens con varias preguntas.
