"""Prepara y construye la web de la guía con MkDocs Material.

Uso:
    python scripts/web.py            # prepara docs/ y mkdocs.gen.yml
    python scripts/web.py serve      # además, lanza el servidor local
    python scripts/web.py build      # además, construye la web en site/

El contenido vive en la raíz del repositorio para que se lea bien en GitHub.
MkDocs necesita una carpeta aparte, así que este script copia los .md a docs/
y genera la navegación a partir de los títulos (# ...) de cada fichero,
también de los notebooks (su primera celda de texto).
Al añadir un capítulo o un ejemplo no hay que tocar nada: entra solo.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DOCS = RAIZ / "docs"
CONFIG = RAIZ / "mkdocs.gen.yml"

SECCIONES = ["01-fundamentos", "02-tecnicas", "03-patrones", "04-riesgos", "05-practica", "06-avanzado"]
FICHEROS_RAIZ = ["README.md", "donde-estamos-2026.md", "referencias.md", "ROADMAP.md"]

# Nombre visible y orden de los dominios de ejemplos. Un dominio nuevo que no
# esté aquí aparece al final con el nombre de su carpeta.
DOMINIOS = {
    "redaccion": "Redacción",
    "marketing": "Marketing",
    "ventas": "Ventas",
    "finanzas": "Finanzas",
    "legal": "Legal y cumplimiento",
    "negocio": "Estrategia y negocio",
    "operaciones": "Operaciones",
    "rrhh": "RR. HH.",
    "producto": "Producto",
    "atencion-al-cliente": "Atención al cliente",
    "datos-y-it": "Datos e IT",
    "clasificacion-y-extraccion": "Clasificación y extracción",
    "agentes": "Agentes",
    "contexto": "Contexto",
    "parametros": "Parámetros",
}


def titulo(ruta: Path) -> str:
    if ruta.suffix == ".ipynb":
        celdas = json.loads(ruta.read_text(encoding="utf-8"))["cells"]
        texto = "\n".join("".join(c["source"]) for c in celdas if c["cell_type"] == "markdown")
    else:
        texto = ruta.read_text(encoding="utf-8")
    for linea in texto.splitlines():
        if linea.startswith("# "):
            return linea[2:].strip()
    return ruta.stem


def comillas(texto: str) -> str:
    return '"' + texto.replace("\\", "\\\\").replace('"', '\\"') + '"'


def entrada(ruta: Path, sangria: int) -> str:
    rel = ruta.relative_to(RAIZ).as_posix()
    return " " * sangria + f"- {comillas(titulo(ruta))}: {rel}"


def capitulos(carpeta: Path, patron: str = "*.md") -> list[Path]:
    return sorted(p for p in carpeta.glob(patron) if p.name != "README.md" and not p.name.startswith("_"))


def copiar() -> None:
    # Copia sobre lo que haya y luego borra lo que sobre, en lugar de borrar docs/
    # entero: en carpetas sincronizadas (OneDrive, Dropbox) borrar y recrear de
    # golpe falla a menudo por bloqueos.
    DOCS.mkdir(exist_ok=True)
    for nombre in FICHEROS_RAIZ:
        shutil.copy2(RAIZ / nombre, DOCS / nombre)
    for carpeta in SECCIONES + ["ejemplos", "notebooks", "skill", "assets"]:
        shutil.copytree(RAIZ / carpeta, DOCS / carpeta, dirs_exist_ok=True)
    # El PDF, si se ha generado antes con scripts/pdf.py.
    pdf = RAIZ / "descargas" / "prompt-engineering.pdf"
    if pdf.exists():
        (DOCS / "descargas").mkdir(exist_ok=True)
        shutil.copy2(pdf, DOCS / "descargas" / pdf.name)

    for destino in sorted(DOCS.rglob("*"), reverse=True):
        origen = RAIZ / destino.relative_to(DOCS)
        if origen.exists():
            continue
        try:
            destino.rmdir() if destino.is_dir() else destino.unlink()
        except OSError:
            print(f"Aviso: no se pudo borrar {destino}")


def navegacion() -> list[str]:
    nav = ["nav:", entrada(RAIZ / "README.md", 2), entrada(RAIZ / "donde-estamos-2026.md", 2)]

    for seccion in SECCIONES:
        carpeta = RAIZ / seccion
        nav.append(f"  - {comillas(titulo(carpeta / 'README.md'))}:")
        nav.append(f"    - {seccion}/README.md")
        nav += [entrada(p, 4) for p in capitulos(carpeta)]

    ejemplos = RAIZ / "ejemplos"
    nav.append(f"  - {comillas(titulo(ejemplos / 'README.md'))}:")
    nav.append("    - ejemplos/README.md")
    carpetas = [c for c in ejemplos.iterdir() if c.is_dir()]
    orden = list(DOMINIOS)
    carpetas.sort(key=lambda c: (orden.index(c.name) if c.name in orden else len(orden), c.name))
    for carpeta in carpetas:
        nombre = DOMINIOS.get(carpeta.name, carpeta.name.replace("-", " ").capitalize())
        nav.append(f"    - {comillas(nombre)}:")
        nav += [entrada(p, 6) for p in capitulos(carpeta)]

    nav.append(f"  - {comillas(titulo(RAIZ / 'notebooks' / 'README.md'))}:")
    nav.append("    - notebooks/README.md")
    nav += [entrada(p, 4) for p in capitulos(RAIZ / "notebooks", "*.ipynb")]

    nav.append(f"  - {comillas('Skill para agentes')}: skill/prompt-engineering/SKILL.md")
    nav.append(entrada(RAIZ / "referencias.md", 2))
    nav.append(entrada(RAIZ / "ROADMAP.md", 2))
    return nav


def main() -> int:
    copiar()
    lineas = [
        "# Generado por scripts/web.py. No editar: se sobrescribe en cada ejecución.",
        "INHERIT: mkdocs.yml",
        "",
        *navegacion(),
    ]
    CONFIG.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(f"docs/ y {CONFIG.name} preparados.")

    if len(sys.argv) > 1 and sys.argv[1] in ("serve", "build"):
        orden = [sys.executable, "-m", "mkdocs", sys.argv[1], "-f", str(CONFIG), *sys.argv[2:]]
        return subprocess.call(orden, cwd=RAIZ)
    return 0


if __name__ == "__main__":
    sys.exit(main())
