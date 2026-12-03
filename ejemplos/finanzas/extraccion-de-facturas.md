# Extracción de datos de facturas

**Técnicas:** salida estructurada, valores nulos explícitos, campos de comprobación · **Nivel:** intermedio · **Ver:** [salida estructurada](../../02-tecnicas/05-salida-estructurada.md)

## Objetivo

Convertir facturas (PDF, foto o texto) en JSON para cargarlas en un ERP, sin que el modelo invente los datos que no encuentra.

## Prompt

```text
Extrae los datos de la factura adjunta y devuelve únicamente un objeto JSON válido con esta
estructura. No añadas texto antes ni después.

{
  "proveedor": {"nombre": "", "nif": ""},
  "numero_factura": "",
  "fecha_emision": "AAAA-MM-DD",
  "fecha_vencimiento": "AAAA-MM-DD o null",
  "lineas": [
    {"descripcion": "", "cantidad": 0, "precio_unitario": 0.0, "importe": 0.0}
  ],
  "base_imponible": 0.0,
  "tipo_iva": 0,
  "cuota_iva": 0.0,
  "total": 0.0,
  "moneda": "EUR",
  "comprobaciones": {
    "suma_lineas_igual_base": true,
    "base_mas_iva_igual_total": true
  },
  "campos_dudosos": []
}

Reglas:
- Si un dato no aparece en la factura, usa null. No lo deduzcas ni lo inventes.
- Los importes, como números con punto decimal, sin símbolo de moneda.
- Rellena "comprobaciones" haciendo tú las sumas.
- En "campos_dudosos", lista los campos que hayas leído con dificultad (texto borroso, cifras
  ambiguas) para que una persona los revise.
```

## Qué observar

- `null` frente a inventar: sin esa regla, el modelo tiende a rellenar la fecha de vencimiento o el NIF con algo plausible.
- Los campos `comprobaciones` y `campos_dudosos` convierten la extracción en algo auditable: el sistema puede mandar a revisión humana solo las facturas que fallan.
- Desde una API, usa la salida estructurada nativa con este mismo esquema.

## Variaciones

- Procesa varias facturas en lote y devuelve una lista.
- Añade dos facturas de ejemplo ya extraídas (few-shot) si tus proveedores usan formatos raros.
