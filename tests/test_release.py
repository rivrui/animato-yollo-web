import unittest
import tomllib
from test_site import ROOT, Page


class Release(unittest.TestCase):
    def setUp(self):
        self.page = Page()
        self.page.feed((ROOT / "index.html").read_text())
        self.tags = self.page.tags

    def test_contact(self):
        links = [a["href"] for t,a in self.tags if t=="a" and not a["href"].startswith("#")]
        self.assertEqual(links, ["mailto:animatoyollo@gmail.com"])
        self.assertTrue(any(a.get("id")=="channels" and "hidden" in a for t,a in self.tags))

    def test_form_ready(self):
        forms = [a for t,a in self.tags if t=="form"]
        self.assertEqual(len(forms),1)
        self.assertEqual(forms[0].get("name"),"contacto")
        self.assertEqual(forms[0].get("method"),"POST")
        self.assertEqual(forms[0].get("data-netlify"),"true")
        self.assertEqual(forms[0].get("data-netlify-honeypot"),"bot-field")
        self.assertEqual(forms[0].get("action"),"/gracias.html")
        self.assertTrue(any(t=="input" and a.get("name")=="consentimiento" and "required" in a for t,a in self.tags))
        self.assertTrue(any(t=="button" and a.get("type")=="submit" and "disabled" not in a for t,a in self.tags))
        self.assertTrue(any("form-action 'self'" in a.get("content","") for t,a in self.tags))
        headers = tomllib.loads((ROOT/"netlify.toml").read_text())["headers"][0]["values"]
        self.assertIn("form-action 'self'", headers["Content-Security-Policy"])
        self.assertNotIn("unsafe-inline", headers["Content-Security-Policy"])
        self.assertTrue((ROOT/"gracias.html").is_file())

    def test_semantics(self):
        self.assertEqual(sum(t=="h1" for t,a in self.tags),1)
        self.assertEqual(self.tags[0][1]["lang"],"es-MX")
        self.assertEqual(sum("data-interest" in a for t,a in self.tags),12)
        self.assertEqual(sum(a.get("class")=="art" for t,a in self.tags),6)
        for t,a in self.tags:
            if t=="img":
                self.assertIn("alt",a)
                self.assertTrue((ROOT/a["src"]).is_file())

    def test_identity(self):
        colors = "verde verde verde azul morado naranja gris turquesa oro rosa rojo".split()
        images = [a for t,a in self.tags if t=="img" and a["src"].startswith("assets/brand/")]
        self.assertEqual([a["src"] for a in images], [f"assets/brand/{c}.webp" for c in colors])
        self.assertTrue(all(a["width"]==a["height"] for a in images))
        self.assertEqual(len(list((ROOT/"assets/brand").glob("*.webp"))),11)
        icon, = [a for t,a in self.tags if t=="link" and a.get("rel")=="icon"]
        self.assertEqual(icon["href"],"assets/brand/favicon.png")
        self.assertEqual((ROOT/icon["href"]).read_bytes()[16:24],bytes.fromhex("0000004000000040"))

    def test_editor_local(self):
        page = Page()
        page.feed((ROOT/"editor.html").read_text())
        for tag, attrs in page.tags:
            for key in ("src","href"):
                if key in attrs:
                    self.assertTrue((ROOT/attrs[key]).is_file())
        self.assertIn(("iframe","allow-same-origin"),[(t,a.get("sandbox")) for t,a in page.tags])
        self.assertFalse(any("editor" in a.get("src","") for t,a in self.tags))

    def test_service_order(self):
        names = [a["data-interest"] for _,a in self.tags if "data-interest" in a]
        self.assertEqual(names[4], "Optimización de Call Centers e Inteligencia de Datos")
        self.assertEqual(len(set(names)),12)
        self.assertEqual(self.page.options, ["Diagnóstico general",*names])

    def test_public_build(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        from shutil import copytree, copy2
        from tools.build_public import build
        config = tomllib.loads((ROOT/"netlify.toml").read_text())["build"]
        self.assertEqual(config["publish"], "dist")
        self.assertEqual(config["command"], "python3 tools/build_public.py")
        with TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            copytree(ROOT/"assets",root/"assets")
            static = {"index.html","styles.css","main.js"}
            for path in static:
                copy2(ROOT/path, root/path)
            expected = static | {str(p.relative_to(ROOT)) for p in (ROOT/"assets").rglob("*")
                                 if p.suffix in (".webp",".png")}
            for name in ["editor.html","docs/a.md","tests/a.py","entregables/a.zip",
                         "dist/editor.js","assets/privado.txt"]:
                (root/name).parent.mkdir(exist_ok=True)
                (root/name).touch()
            build(root)
            dist = root/"dist"
            self.assertEqual({str(p.relative_to(dist)) for p in dist.rglob("*") if p.is_file()},expected)
            for name in expected:
                self.assertEqual((dist/name).read_bytes(), (ROOT/name).read_bytes())
