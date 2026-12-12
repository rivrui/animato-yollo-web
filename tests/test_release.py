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

    def test_lock(self):
        self.assertEqual([a for t,a in self.tags if t=="form"], [{"inert":None}])
        self.assertTrue(any(t=="fieldset" and "disabled" in a for t,a in self.tags))
        self.assertTrue(any("form-action 'none'" in a.get("content","") for t,a in self.tags))
        headers = tomllib.loads((ROOT/"netlify.toml").read_text())["headers"][0]["values"]
        policy = headers["Content-Security-Policy"]
        self.assertIn("form-action 'none'",policy)
        self.assertNotIn("unsafe-inline",policy)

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
