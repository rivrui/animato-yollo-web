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
        self.assertEqual(sum("data-interest" in a for t,a in self.tags),11)
        self.assertEqual(sum(a.get("class")=="art" for t,a in self.tags),6)
        for t,a in self.tags:
            if t=="img":
                self.assertIn("alt",a)
                self.assertTrue((ROOT/a["src"]).is_file())
