"""Fail packaging for missing local assets, stale CSV exports or an incomplete place."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse,unquote
import csv
class LocalLinks(HTMLParser):
 def __init__(self,folder):
  super().__init__()
  self.folder=folder
  self.used=set()
 def handle_starttag(self,tag,attrs):
  for k,v in attrs:
   if k not in ['href','src']:continue
   u=urlparse(v)
   if u.scheme or not u.path:continue
   target=self.folder/unquote(u.path)
   assert target.is_file(),target
   self.used.add(target)
def check(folder):
 links=LocalLinks(folder)
 for name in ['Parking.html','Explore.html','Compare.html','Coverage.html']:
  links.feed((folder/name).read_text())
 for p in (folder/'Views').glob('*.jpg'):
  assert p in links.used,p
  assert p.read_bytes()[:2]==b'\xff\xd8',p
 for f in ['generated.csv','inventory.csv','walk.csv','parking.csv','destinations.csv','flags.txt']:
  assert Path(f).read_bytes()==(folder/f).read_bytes(),f
 for name in ['Start Here.md','Testing.md','Sources.md']:
  assert (folder/name).stat().st_size>200,name
 for name,n in [('generated',230),('destinations',132),('walk',12)]:
  assert len(list(csv.DictReader(open(folder/(name+'.csv')))))==n
 print('Checked',len(links.used),'local page targets and current inventory')
if __name__=='__main__':check(Path('release/1.31'))
