# Imágenes, documentos y audio

Los modelos actuales no solo leen texto: entienden fotos, capturas de pantalla, documentos escaneados, gráficos y, muchos, también audio y vídeo. Las reglas del prompting siguen valiendo, con una diferencia: cuando le das texto, el modelo recibe exactamente lo que escribes; cuando le das una imagen, tiene que **interpretarla**, y tu prompt decide en qué se fija.

## El contexto decide qué se ve

Una foto de una grieta en una pared puede ser un problema estructural, una textura para un diseño o un detalle irrelevante del fondo. Tú lo sabes por el contexto; el modelo, no.

```text
Flojo:
¿Qué ves en esta imagen?

Mejor:
Es una captura del panel de ventas de nuestra tienda online, de esta mañana. Fíjate en:
1. El gráfico de conversión de arriba a la derecha: ¿hay alguna caída brusca?
2. Cualquier aviso o indicador en rojo.
3. Si algún dato parece anómalo comparado con el resto del panel.
No describas el diseño del panel.
```

Lo que hay que decir:

- **Qué es** la imagen: una factura, un plano, una captura de una aplicación, una foto de un producto dañado.
- **Para qué** la quieres: extraer datos, detectar un error, comparar, describir para alguien que no la ve.
- **En qué fijarse** y qué ignorar.
- **El formato** de la respuesta, igual que con texto.

## Documentos escaneados y fotos de documentos

Facturas, tiques, formularios, contratos escaneados, notas a mano. Es uno de los usos más rentables, y uno de los más propensos a errores silenciosos: el modelo lee "8" donde ponía "3" y lo devuelve con la misma seguridad.

```text
Es la foto de una factura de proveedor. Extrae los datos en este JSON:

{
  "proveedor": "texto",
  "cif": "texto o null",
  "fecha": "AAAA-MM-DD o null",
  "numero_factura": "texto o null",
  "lineas": [{"concepto": "texto", "importe": número}],
  "base_imponible": número o null,
  "iva": número o null,
  "total": número o null,
  "ilegible": ["partes que no se leen bien, con su ubicación"]
}

Si un dato no se lee con claridad, pon null y añádelo a "ilegible". No lo deduzcas ni lo
completes: prefiero un hueco a un dato equivocado.
```

Y en el código, las comprobaciones de siempre (ver [salida estructurada](../02-tecnicas/05-salida-estructurada.md)): que las líneas sumen la base, que base más IVA dé el total, que el CIF tenga un formato válido. Si no cuadra, a revisión humana.

## Capturas de pantalla

Para depurar un error, revisar una interfaz o documentar un proceso, una captura da más contexto que copiar el texto del error:

```text
Es una captura de la aplicación de gestión de pedidos, en la pantalla de alta de un pedido
nuevo, justo después de pulsar "Guardar". Nadie del equipo entiende el error.

1. Explica en lenguaje llano qué significa el mensaje de error.
2. Di qué campos del formulario parecen tener relación con el error y por qué.
3. Propón qué probar, de lo más probable a lo menos.
```

## Gráficos y tablas en imagen

Los modelos interpretan bien la tendencia y la forma de un gráfico, y peor los valores exactos. Si necesitas cifras, pide que las marque como aproximadas o, mejor, usa los datos de origen.

```text
Del gráfico adjunto, dime la tendencia general y los dos momentos de cambio más claros.
Si das valores numéricos, indica que son aproximados y leídos del gráfico.
```

## Varias imágenes

Cuando hay más de una imagen, nómbralas y di en qué orden van, igual que delimitas documentos de texto: "La imagen 1 es el estado antes de la reforma; la imagen 2, después". Para comparar, da los criterios ("compara iluminación, estado del suelo y humedades visibles") en lugar de un "compáralas" genérico.

## Límites que conviene conocer

Han mejorado mucho, pero siguen fallando más en:

- **Contar** muchos objetos parecidos.
- **Texto muy pequeño**, borroso o en ángulo, y la letra manuscrita difícil.
- **Relaciones espaciales precisas**: medidas, distancias, qué está exactamente encima de qué.
- **Detalles en imágenes grandes reducidas**: si lo importante es una zona, recórtala y envía esa zona.

Cuando el detalle importa, envía la imagen con buena resolución, recorta la parte relevante y pide que señale lo que no ve claro.

## Audio y vídeo

Los modelos que aceptan audio pueden transcribir, resumir, identificar quién habla o detectar el tono. Con vídeo, describir lo que ocurre y localizar momentos. Las mismas reglas: di qué es, para qué lo quieres y en qué fijarse.

```text
Es la grabación de una llamada de un cliente al servicio técnico. Quiero:
- un resumen de tres líneas del problema y de cómo terminó la llamada;
- los compromisos que adquirió el agente, con el minuto aproximado;
- si el cliente terminó satisfecho, insatisfecho o no se puede saber, y por qué.
No transcribas la llamada completa.
```

## Privacidad

Una imagen lleva más información de la que parece: caras, matrículas, nombres en documentos al fondo, la pantalla de otra aplicación, metadatos con la ubicación. Antes de subir una imagen a un servicio externo, aplica el mismo criterio que con un documento (ver [trabajar con documentos](../05-practica/02-trabajar-con-documentos.md)): recorta o tapa lo que no haga falta y no subas datos personales de terceros sin base para hacerlo.
