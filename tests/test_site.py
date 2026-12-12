import unittest, pathlib
from html.parser import HTMLParser
ROOT=pathlib.Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self):
  super().__init__(); self.tags=[]; self.options=[]; self.in_option=False
 def handle_starttag(self,tag,attrs):
  self.tags.append((tag,dict(attrs)))
  if tag=="option":
   self.options.append("")
   self.in_option=True
 def handle_data(self,data):
  if self.in_option: self.options[-1]+=data
 def handle_endtag(self,tag):
  if tag=="option":
   self.in_option=False
   self.options[-1]=" ".join(self.options[-1].split())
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
  options=self.p.options
  for t,a in self.tags:
   if 'data-interest' in a: self.assertIn(a['data-interest'],options)
 def test_no_public_form(self):
  self.assertFalse(any(t=='form' for t,a in self.tags))
  self.assertFalse(any(t=='button' and a.get('type')=='submit' for t,a in self.tags))
  self.assertTrue(any(t=='select' and a.get('id')=='interest' and 'hidden' in a for t,a in self.tags))
 def test_viewport(self):
  self.assertTrue(any(t=='meta' and a.get('name')=='viewport' for t,a in self.tags))
if __name__=='__main__': unittest.main()
