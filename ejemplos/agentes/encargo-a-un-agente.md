# Encargar una tarea a un agente

**Técnicas:** objetivo y porqué, criterio de terminado, límites, cuándo preguntar, informe final · **Nivel:** intermedio · **Ver:** [agentes y herramientas](../../06-avanzado/03-agentes-y-herramientas.md#el-encargo)

## Objetivo

Comparar el mismo encargo escrito de tres formas y ver qué decide el agente por su cuenta en cada una. Sirve para cualquier agente: uno de programación, uno que investiga en la web o uno que trabaja con tus documentos. El ejemplo es de programación porque es donde más se usan hoy, pero las partes del encargo son las mismas.

## Prompts

**1. El encargo de pasillo**

```text
Añade exportación a Excel en el informe de ventas.
```

**2. Con objetivo y contexto**

```text
Añade exportación a Excel en el informe de ventas mensual. Los comerciales lo piden para cruzar
los datos con sus propias hojas de cálculo.

El informe se genera en informes/ventas.py. Ya hay una exportación a PDF en
informes/exportar_pdf.py que puedes tomar como modelo.
```

**3. El encargo completo**

```text
Objetivo: añadir exportación a Excel (.xlsx) en el informe de ventas mensual. Los comerciales
lo piden para cruzar los datos con sus propias hojas de cálculo, así que lo importante es que
los datos se puedan filtrar y sumar, no el aspecto.

Contexto:
- El informe se genera en informes/ventas.py.
- Ya hay una exportación a PDF en informes/exportar_pdf.py; sigue la misma estructura.
- Los importes se guardan en céntimos (enteros). En el Excel tienen que salir en euros, como
  número y no como texto, para que se puedan sumar.

Terminado cuando:
- En la pantalla del informe hay un botón "Descargar Excel" junto al de PDF.
- El fichero tiene una fila por línea de venta y las mismas columnas que la tabla de la pantalla.
- Hay un test que genera el Excel de un mes con datos de prueba y comprueba columnas y totales.
- Todos los tests pasan (pytest).

Límites:
- No cambies la exportación a PDF ni el diseño de la pantalla, salvo el botón nuevo.
- No toques la base de datos.
- Para generar el .xlsx usa openpyxl, que ya está instalada. Si crees que hace falta otra
  librería, pregunta antes de instalarla.

Para y pregunta si:
- Las columnas de la tabla y los datos disponibles no coinciden.
- Encuentras algo en el código actual que parece un error y afecta a los totales.

Al terminar, cuéntame: qué ficheros has cambiado, cómo lo has probado, y qué no has podido
comprobar. Separa lo que has comprobado de lo que supones.
```

## Qué observar

- **Con el encargo 1** el agente toma una decena de decisiones que no le has pedido: formato (.xls, .xlsx o .csv con otro nombre), columnas, importes en céntimos o en euros, si añade una librería, dónde pone el botón. Algunas acertará. Te enterarás de las que no cuando lo revises, o cuando un comercial te diga que no puede sumar la columna de importes.
- **El porqué cambia decisiones concretas.** "Para cruzarlo con sus hojas de cálculo" lleva a priorizar datos sumables sobre formato bonito sin decirlo explícitamente. Un agente que sabe para qué es algo resuelve mejor los casos que no previste.
- **El criterio de terminado** es lo que más se nota. Sin él, el agente decide cuándo ha acabado, y suele ser cuando el código compila. Con él, sabe qué comprobar antes de decir que ha terminado.
- **"Para y pregunta si"** convierte las dos situaciones donde más daño puede hacer (datos que no cuadran, un error previo en los totales) en una pregunta en lugar de una decisión silenciosa.
- **El informe final pedido** separa "he comprobado" de "supongo". Es la forma más barata de saber qué revisar tú.
- El encargo 3 es largo, y está bien. Escribirlo lleva cinco minutos; corregir lo que el agente decidió solo, bastante más.

## Variaciones

- Lanza el encargo 1 y, cuando termine, pídele que haga una lista de todas las decisiones que tomó sin que se las pidieras. Es un buen ejercicio para ver cuánto le dejaste decidir.
- Adapta la estructura a un agente de investigación: objetivo y para qué, qué fuentes valen y cuáles no, cuándo ha terminado (cuántas fuentes, qué preguntas debe responder), límites (presupuesto de búsquedas, nada de pago) y formato del informe.
- Convierte las partes fijas (cómo se prueba, qué librerías usar, qué no tocar) en el `AGENTS.md` del proyecto, y deja en el encargo solo lo específico de esta tarea. Ver [podar un AGENTS.md](agents-md-podado.md).
