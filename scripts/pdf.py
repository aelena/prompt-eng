"""Genera la guía en PDF: descargas/prompt-engineering.pdf.

Uso:
    python scripts/pdf.py

Junta los .md en el orden de la web, ajusta los niveles de título y los
enlaces, y lo convierte con Pandoc a Typst y de Typst a PDF. Pandoc y Typst
se instalan con pip (ver scripts/requirements-web.txt), sin nada más.

Después, scripts/web.py copia descargas/ a la web, así que el PDF se publica
junto a ella: <https://aelena.com/prompt-eng/descargas/prompt-engineering.pdf>.
"""

import datetime
import posixpath
import re
import sys
from pathlib import Path

import pypandoc
import typst

sys.path.insert(0, str(Path(__file__).resolve().parent))
from web import DOMINIOS, RAIZ, SECCIONES, capitulos, titulo  # noqa: E402

SALIDA = RAIZ / "descargas"
PDF = SALIDA / "prompt-engineering.pdf"
WEB = "https://aelena.com/prompt-eng/"

ESTILO = r"""
#set page(
  paper: "a4",
  margin: (x: 2cm, y: 2.4cm),
  numbering: "1",
  header: context {
    if counter(page).get().first() > 2 {
      set text(8pt, fill: luma(120))
      [Prompt Engineering #h(1fr) aelena.com/prompt-eng]
    }
  },
)
#set text(font: ("Libertinus Serif",), size: 10.5pt, lang: "es", region: "es")
#set par(justify: true, leading: 0.62em)
#show raw: set text(font: ("DejaVu Sans Mono",), size: 7.8pt)
#show raw.where(block: true): it => block(
  fill: luma(246), stroke: 0.5pt + luma(215), inset: 8pt, radius: 3pt, width: 100%, it,
)
#show link: set text(fill: rgb("#3f51b5"))
#show heading: set text(fill: rgb("#1a237e"))
#show heading.where(level: 1): it => { pagebreak(weak: true); v(1.5cm); text(22pt, it); v(0.6cm) }
#show heading.where(level: 2): set text(15pt)
#show heading.where(level: 3): set text(12.5pt)
#set table(stroke: 0.5pt + luma(190), inset: 5pt)
#show table.cell.where(y: 0): set text(weight: "bold")
#show figure: set align(left)
#show table: set text(size: 9pt)
#show table: set par(justify: false)
#show quote: set text(style: "italic")
#show outline.entry.where(level: 1): set text(weight: "bold")
"""


def portada(version: str) -> str:
    fecha = datetime.date.today()
    meses = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
    return f"""
#page(numbering: none, header: none)[
  #v(5cm)
  #text(34pt, weight: "bold", fill: rgb("#1a237e"))[Prompt Engineering]
  #v(0.4cm)
  #text(15pt)[Guía práctica en castellano]
  #v(0.3cm)
  #line(length: 40%, stroke: 1.5pt + rgb("#3f51b5"))
  #v(0.3cm)
  #text(11pt)[Fundamentos, técnicas, patrones, riesgos y prompts de ejemplo]
  #v(1fr)
  #text(11pt)[Antonio Elena] \\
  #text(10pt, fill: luma(90))[Versión {version} · {meses[fecha.month - 1]} de {fecha.year}] \\
  #text(10pt)[#link("{WEB}")[aelena.com/prompt-eng]]
  #v(0.6cm)
  #grid(columns: (auto, 1fr), column-gutter: 0.4cm, align: horizon,
    link("https://creativecommons.org/licenses/by/4.0/deed.es")[#image("/assets/cc-by.svg", width: 2.2cm)],
    text(8pt, fill: luma(90))[Esta obra está bajo una licencia Creative Commons Reconocimiento 4.0 Internacional (CC BY 4.0). Puedes copiarla, adaptarla y usarla para cualquier fin citando la autoría.],
  )
]
#outline(title: [Contenido], depth: 2, indent: 1.2em)
"""


def version() -> str:
    for linea in (RAIZ / "ROADMAP.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"## ([\d.]+) \(actual\)", linea)
        if m:
            return m.group(1)
    return "?"


def ident(rel: str) -> str:
    return "f-" + re.sub(r"[^a-z0-9]+", "-", rel.lower().removesuffix(".md")).strip("-")


def url_web(rel: str) -> str:
    rel, _, ancla = rel.partition("#")
    if rel.endswith("README.md"):
        rel = rel[: -len("README.md")]
    elif rel.endswith((".md", ".ipynb")):
        rel = rel.rsplit(".", 1)[0] + "/"
    return WEB + rel + (f"#{ancla}" if ancla else "")


class Libro:
    def __init__(self) -> None:
        self.partes: list[str] = []
        self.incluidos: set[str] = set()

    def anadir(self, ruta: Path, desplazar: int, titulo_h1: str | None = None) -> None:
        self.partes.append((ruta, desplazar, titulo_h1))
        self.incluidos.add(ruta.relative_to(RAIZ).as_posix())

    def procesar(self, ruta: Path, desplazar: int, titulo_h1: str | None) -> str:
        rel = ruta.relative_to(RAIZ).as_posix()
        carpeta = posixpath.dirname(rel)
        salida, valla, primer_h1 = [], None, True

        def enlace(m: re.Match) -> str:
            destino = m.group(2)
            if re.match(r"[a-z]+:", destino):
                return m.group(0)
            if destino.startswith("#"):
                return f"{m.group(1)}(#{ident(rel)})"
            objetivo = posixpath.normpath(posixpath.join(carpeta, destino.split("#")[0]))
            if objetivo in self.incluidos:
                return f"{m.group(1)}(#{ident(objetivo)})"
            return f"{m.group(1)}({url_web(posixpath.normpath(posixpath.join(carpeta, destino)))})"

        for linea in ruta.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^(\s*)(`{3,}|~{3,})(.*)$", linea)
            if valla is None and m:
                valla = m.group(2)
                if m.group(3).strip() == "mermaid":
                    # El PDF no dibuja Mermaid: se deja el código, que en estos
                    # diagramas sencillos se lee bien, y el enlace al dibujo.
                    salida.append(f"*Diagrama (dibujado en la [versión web]({url_web(rel)})):*\n")
                    linea = linea.replace("mermaid", "text")
            elif valla is not None and m and m.group(2).startswith(valla[0]) and len(m.group(2)) >= len(valla) and not m.group(3).strip():
                valla = None
            elif valla is None:
                h = re.match(r"^(#{1,6}) (.*)$", linea)
                if h:
                    nivel = len(h.group(1))
                    texto = h.group(2)
                    if nivel == 1 and primer_h1:
                        primer_h1 = False
                        texto = f"{titulo_h1 or texto} {{#{ident(rel)}}}"
                    linea = "#" * min(nivel + desplazar, 6) + " " + texto
                linea = re.sub(r"(\[[^\]]*\])\(([^)\s]+)\)", enlace, linea)
            salida.append(linea)
        return "\n".join(salida)


def introduccion() -> str:
    # Del README, lo que va entre la cita inicial y el índice de contenidos.
    texto = (RAIZ / "README.md").read_text(encoding="utf-8")
    cuerpo = texto.split("<!-- badges-end -->", 1)[1].split("## Contenido", 1)[0]
    cuerpo = "\n".join(l for l in cuerpo.splitlines() if "se puede leer como web" not in l)
    return "# Introducción {#f-introduccion}\n" + cuerpo


def main() -> int:
    libro = Libro()
    libro.anadir(RAIZ / "donde-estamos-2026.md", 0)
    for seccion in SECCIONES:
        carpeta = RAIZ / seccion
        libro.anadir(carpeta / "README.md", 0)
        for capitulo in capitulos(carpeta):
            libro.anadir(capitulo, 1)

    ejemplos = RAIZ / "ejemplos"
    libro.anadir(ejemplos / "README.md", 0)
    carpetas = sorted((c for c in ejemplos.iterdir() if c.is_dir()),
                      key=lambda c: (list(DOMINIOS).index(c.name) if c.name in DOMINIOS else 99, c.name))
    dominios = []
    for carpeta in carpetas:
        nombre = DOMINIOS.get(carpeta.name, carpeta.name.replace("-", " ").capitalize())
        dominios.append((nombre, capitulos(carpeta)))
        for ejemplo in capitulos(carpeta):
            libro.anadir(ejemplo, 2)

    libro.anadir(RAIZ / "notebooks" / "README.md", 0)
    libro.anadir(RAIZ / "referencias.md", 0)

    # Los ejemplos llevan delante el nombre de su dominio como título de nivel 2.
    partes, i = [], 0
    for ruta, desplazar, h1 in libro.partes:
        if desplazar == 2:
            for nombre, lista in dominios:
                if lista and lista[0] == ruta:
                    partes.append(f"## {nombre}")
        partes.append(libro.procesar(ruta, desplazar, h1))
    markdown = introduccion() + "\n\n" + "\n\n".join(partes)

    SALIDA.mkdir(exist_ok=True)
    trabajo = SALIDA / "_fuente"
    trabajo.mkdir(exist_ok=True)
    (trabajo / "guia.md").write_text(markdown, encoding="utf-8", newline="\n")

    cuerpo = pypandoc.convert_text(markdown, "typst", format="commonmark_x-smart",
                                   extra_args=["--wrap=preserve"])
    # Pandoc escribe CRLF en Windows y Typst cuenta cada CR como un salto de línea
    # dentro de los bloques de código.
    cuerpo = cuerpo.replace("\r\n", "\n")
    # Pandoc centra las tablas; en un texto se leen mejor alineadas a la izquierda.
    cuerpo = cuerpo.replace("align(center)[#table(", "align(left)[#table(")
    typ = trabajo / "guia.typ"
    typ.write_text(ESTILO + portada(version()) + cuerpo, encoding="utf-8", newline="\n")
    typst.compile(str(typ), output=str(PDF), root=str(RAIZ))
    print(f"{PDF.relative_to(RAIZ)}: {PDF.stat().st_size // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
