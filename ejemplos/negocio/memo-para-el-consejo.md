# Nota para el consejo a partir de varios documentos

**Técnicas:** contexto largo, documentos etiquetados, citas a la fuente · **Nivel:** avanzado · **Ver:** [delimitadores y formato](../../01-fundamentos/05-delimitadores-y-formato.md), [trabajar con documentos](../../05-practica/02-trabajar-con-documentos.md)

## Objetivo

Sintetizar varios documentos internos en una nota de dos páginas para el consejo, con cada afirmación trazable a su fuente.

## Prompt

```text
<documentos>
<documento id="D1" titulo="Cierre del tercer trimestre">{texto}</documento>
<documento id="D2" titulo="Informe de la consultora sobre el mercado">{texto}</documento>
<documento id="D3" titulo="Acta del comité de dirección de octubre">{texto}</documento>
<documento id="D4" titulo="Propuesta de inversión en la planta de Burgos">{texto}</documento>
</documentos>

Prepara una nota para el consejo de administración sobre si aprobar la inversión de D4.

Antes de redactar, dentro de <extractos>, copia literalmente los fragmentos de los documentos que
sean relevantes para la decisión, cada uno con el id de su documento.

Después, redacta la nota (máximo 900 palabras) con esta estructura:
1. Decisión que se pide al consejo, en una frase.
2. Contexto: situación financiera y de mercado.
3. La propuesta: qué, cuánto, cuándo, retorno esperado.
4. Riesgos y cómo se mitigan.
5. Puntos en que los documentos se contradicen o no dan información suficiente.
6. Recomendación.

Cada cifra y cada afirmación relevante debe llevar entre corchetes el id del documento, por
ejemplo [D1]. No uses información que no esté en los documentos.
```

## Qué observar

- Documentos arriba, petición abajo: con contextos largos, este orden da mejores resultados.
- El paso de extractos ancla la nota en el texto real. Compara las cifras de la nota con los extractos.
- El punto 5 es el más valioso para un consejo: lo que no cuadra entre áreas.

## Variaciones

- Pide una versión de una página para el presidente y la larga como anexo.
- Pide las cinco preguntas que probablemente hará el consejero más escéptico.
