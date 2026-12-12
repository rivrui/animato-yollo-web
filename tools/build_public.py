"""Genera dist únicamente con los recursos del sitio estático."""
from pathlib import Path
from shutil import copy2, rmtree

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = (
    "index.html", "gracias.html", "styles.css", "main.js", "assets/brand/favicon.png",
    "assets/pulso.webp",
    *(f"assets/concepto-{i}.webp" for i in range(1, 7)),
    *(f"assets/brand/{color}.webp" for color in
      "verde azul morado naranja gris turquesa oro rosa rojo gris-negro negro".split()),
)


def build(root):
    out = root / "dist"
    for name in PUBLIC:
        source = root / name
        if not source.is_file() or source.resolve() != source:
            raise ValueError(f"Recurso público ausente o enlazado: {name}")
    if out.exists():
        rmtree(out)
    for name in PUBLIC:
        target = out / name
        target.parent.mkdir(parents=True, exist_ok=True)
        copy2(root / name, target)
    print(f"Distribución pública preparada con {len(PUBLIC)} archivos.")


if __name__ == "__main__":
    build(ROOT)
