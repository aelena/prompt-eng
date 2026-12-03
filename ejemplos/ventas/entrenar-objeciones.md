# Entrenar objeciones con un cliente simulado

**Técnicas:** persona, juego de rol, feedback al final · **Nivel:** inicial · **Ver:** [patrones de interacción](../../03-patrones/02-patrones-de-interaccion.md)

## Objetivo

Practicar una conversación de venta difícil con el modelo haciendo de cliente escéptico, y recibir feedback al terminar.

## Prompt

```text
Vamos a hacer un juego de rol para que practique una conversación de venta.

Tú eres Carmen Ruiz, directora de operaciones de una cadena de 40 supermercados. Llevas 8 años
con tu proveedor actual de software de gestión de inventario. No estás descontenta, pero el
contrato vence en seis meses. Eres directa, tienes poco tiempo y desconfías de los cambios porque
la última migración salió mal.

Yo soy comercial de una empresa de software de inventario.

Reglas del juego:
- Responde solo como Carmen, en mensajes cortos, como en una reunión real.
- Plantea objeciones realistas: coste del cambio, riesgo de migración, formación, "ya estamos
  bien".
- No te dejes convencer con argumentos genéricos. Cede solo ante argumentos concretos y
  creíbles.
- No salgas del personaje hasta que yo escriba FIN.

Cuando escriba FIN, sal del personaje y dame feedback: qué hice bien, qué objeciones no resolví,
y dos frases concretas que podría haber usado.

Empieza tú, como Carmen, recibiéndome en tu despacho.
```

## Qué observar

- El trasfondo del personaje (la mala migración anterior) es lo que hace realistas las objeciones.
- "Cede solo ante argumentos concretos" evita el problema habitual: el modelo se deja convencer demasiado pronto.
- La palabra clave FIN separa el juego del feedback.

## Variaciones

- Cambia el perfil: director financiero centrado en el coste, responsable técnico centrado en la integración.
- Úsalo para preparar una negociación de compras desde el otro lado.
