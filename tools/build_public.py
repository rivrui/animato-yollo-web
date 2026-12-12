from pathlib import Path
from shutil import copy2, copytree, rmtree
root = Path(__file__).resolve().parents[1]
out = root / "dist"
if out.exists():
    rmtree(out)
out.mkdir()
for name in ("index.html", "styles.css", "main.js"):
    copy2(root / name, out / name)
copytree(root / "assets", out / "assets")
print("Distribución pública preparada; editor y documentación excluidos.")
