# Brainstorming de producto

**Técnicas:** contexto del problema, prompting suave, preguntas abiertas · **Nivel:** inicial · **Ver:** [qué es el prompt engineering](../../01-fundamentos/01-que-es-prompt-engineering.md)

## Objetivo

Usar el modelo como compañero de lluvia de ideas para producto, UX, estrategia y hoja de ruta. Todos los prompts siguen el mismo esquema: quién soy, qué problema tengo, qué sé ya, qué busco.

## Prompts

**Equipos remotos**

```text
Como creador de productos digitales, mi objetivo es resolver el problema de la comunicación y la
colaboración ineficientes dentro de los equipos remotos. Muchos equipos remotos tienen
dificultades para comunicarse de manera efectiva, compartir información y colaborar en proyectos,
lo que lleva a una disminución de la productividad y a una falta de cohesión. Los puntos débiles
incluyen la dificultad para coordinar diferentes zonas horarias, canales de comunicación
fragmentados y la ausencia de una plataforma centralizada para la colaboración. Busco ideas sobre
cómo abordar estos retos y crear un producto digital que promueva una comunicación fluida, una
colaboración eficiente y una mayor productividad. ¿Cómo puedo desarrollar una solución que fomente
la comunicación efectiva, permita la colaboración en tiempo real y supere las barreras del trabajo
remoto?
```

**Reacción de usuarios a una función**

```text
Estoy desarrollando una aplicación de banca móvil y quiero asegurarme de que la experiencia de
usuario sea intuitiva y fácil. He implementado una nueva función que permite a los usuarios
categorizar sus transacciones para gestionar mejor sus finanzas. Sin embargo, no estoy seguro de
cómo responderán. ¿Cómo podría reaccionar un usuario a la nueva función de categorización? Busco
posibles reacciones, sugerencias de mejora y cualquier punto débil que los usuarios puedan
encontrar.
```

**Público senior**

```text
Soy un creador de productos digitales que busca satisfacer las necesidades de personas de más de
60 años que se manejan bien con la tecnología y quieren usarla para mejorar su vida diaria. Este
público busca conectarse con sus seres queridos, acceder a información y participar en
actividades. Buscan soluciones digitales fáciles de usar que aborden sus retos específicos, como
interfaces intuitivas, funciones de accesibilidad y contenido personalizado. ¿Cómo puedo
desarrollar productos digitales que les permitan mantenerse conectados, acceder a información,
dedicarse a sus aficiones y llevar una vida plena a través de la tecnología?
```

**Priorizar la hoja de ruta**

```text
Estoy creando un software de gestión de proyectos y he esbozado varias funcionalidades para la
hoja de ruta. Quiero priorizar las que aportan más valor a los usuarios y tienen más impacto en su
productividad. Teniendo en cuenta las necesidades de los usuarios, la dinámica del mercado y las
tendencias del sector, ¿cómo priorizarías las funcionalidades? ¿Cuáles tendrían más valor e
impacto? ¿Hay alguna tecnología emergente o cambio de mercado que deba tener en cuenta?
```

**Comprar o construir**

```text
Estoy en un punto de decisión crítico en el desarrollo de mi producto digital: integrar un
servicio de terceros para una funcionalidad clave o construirla internamente. Teniendo en cuenta
el coste, el tiempo de salida al mercado, la escalabilidad y la experiencia de usuario, ¿cuáles
son las implicaciones de cada decisión? ¿Qué riesgos y beneficios tiene cada opción?
```

## Qué observar

- Son prompts "suaves": abren el espacio de ideas. Las respuestas serán amplias y algo genéricas.
- El siguiente paso es endurecer: elige una idea y pide detalle, criterios, un plan.

## Variaciones

- En "priorizar la hoja de ruta", pega tu lista real de funcionalidades y pide una matriz valor/esfuerzo.
- En "comprar o construir", usa [tree of thought](../../02-tecnicas/03-razonamiento.md) para explorar las dos ramas antes de recomendar.
- Usa la [interacción invertida](../../03-patrones/02-patrones-de-interaccion.md): que el modelo te entreviste antes de proponer ideas.
