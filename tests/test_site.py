import unittest, pathlib, re
from html.parser import HTMLParser
ROOT=pathlib.Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self):
  super().__init__(); self.tags=[]
 def handle_starttag(self,tag,attrs): self.tags.append((tag,dict(attrs)))
class Site(unittest.TestCase):
 def setUp(self):
  self.p=Page(); self.p.feed((ROOT/'index.html').read_text()); self.tags=self.p.tags
 def test_anchors(self):
  ids=[a['id'] for t,a in self.tags if 'id' in a]
  self.assertEqual(len(ids),len(set(ids)))
  for t,a in self.tags:
   if a.get('href','').startswith('#'): self.assertIn(a['href'][1:],ids)
 def test_assets(self):
  for t,a in self.tags:
   if t=='script' and 'src' in a: self.assertTrue((ROOT/a['src']).is_file())
   if t=='link' and a.get('rel')=='stylesheet': self.assertTrue((ROOT/a['href']).is_file())
 def test_interests(self):
  options=re.findall(r'<option>(.*?)</option>',(ROOT/'index.html').read_text())
  for t,a in self.tags:
   if 'data-interest' in a: self.assertIn(a['data-interest'],options)
 def test_form_disabled(self):
  self.assertTrue(any(t=='button' and a.get('type')=='submit' and 'disabled' in a for t,a in self.tags))
 def test_viewport(self):
  self.assertTrue(any(t=='meta' and a.get('name')=='viewport' for t,a in self.tags))
if __name__=='__main__': unittest.main()
