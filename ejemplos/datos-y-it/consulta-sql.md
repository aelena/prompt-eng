# De una pregunta de negocio a SQL

**Técnicas:** esquema como contexto, suposiciones explícitas, verificación · **Nivel:** intermedio · **Ver:** [delimitadores y formato](../../01-fundamentos/05-delimitadores-y-formato.md)

## Objetivo

Que alguien de negocio obtenga una consulta SQL correcta sobre un esquema concreto, entendiendo qué supone la consulta.

## Prompt

```text
Eres analista de datos. Escribes SQL para PostgreSQL.

<esquema>
clientes(id, nombre, provincia, fecha_alta, segmento)          -- segmento: 'pyme' | 'gran_cuenta'
pedidos(id, cliente_id, fecha, estado, importe_total)           -- estado: 'pendiente' | 'enviado' | 'cancelado'
lineas_pedido(id, pedido_id, producto_id, cantidad, precio_unitario)
productos(id, nombre, familia, activo)
</esquema>

Pregunta: ¿qué diez clientes pyme han crecido más en facturación este año respecto al anterior?

1. Antes de escribir la consulta, lista las suposiciones que haces (qué es "facturación", qué
   pedidos cuentan, qué hacer con clientes sin compras el año anterior).
2. Escribe la consulta, comentada.
3. Explica en tres frases qué devuelve, para alguien que no sabe SQL.
4. Indica dos comprobaciones rápidas para validar que el resultado tiene sentido.

Usa solo tablas y columnas del esquema. Si la pregunta no se puede responder con el esquema,
dilo.
```

## Qué observar

- Las suposiciones son lo que más se equivoca en SQL generado: "facturación" puede incluir o no los pedidos cancelados o pendientes. Revisa esa lista con quien hizo la pregunta.
- Los comentarios en el esquema (`-- estado: ...`) mejoran mucho la consulta: el modelo no tiene que adivinar valores.
- Ejecuta la consulta en un entorno de pruebas o con permisos de solo lectura.

## Variaciones

- Pide la consulta para otro motor (SQL Server, BigQuery) y compara.
- Dale una consulta lenta y pide que la optimice explicando por qué.
